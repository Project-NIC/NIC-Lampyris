/* What the tower has to count, and on purpose far more than that:
   base_frame: one look of a radar in the base, up to n points: into metres, off with what is behind a
   partition, every point against every other into clusters, the middles of them;
   track_frame: the tracking that TI's radar does by itself (TIDUE71D, 2.3.3.2), as if the tower had to do
   it: every point against every person, an extended Kalman filter of nine states for each;
   light: the photodiode's looks at the plain bits of a suit, 16 a bit, into bits at eight places. */
typedef float f;
typedef unsigned u;
#define PI 3.14159265f
static inline f fsqrt(f x) { f r; __asm__("vsqrt.f32 %0, %1" : "=t"(r) : "t"(x)); return r; }
static inline f fsin(f x) {
  if (x > PI / 2) x = PI - x;
  if (x < -PI / 2) x = -PI - x;
  f s = x * x;
  return x * (1.0f + s * (-0.16666667f + s * (0.0083333f + s * -0.000198412f)));
}
static inline f fcos(f x) { return fsin(x < 0 ? x + PI / 2 : PI / 2 - x); }
static inline f fabs_(f x) { return x < 0 ? -x : x; }
static inline f fatan2(f y, f x) {
  f a = fabs_(x) > fabs_(y) ? fabs_(y) / fabs_(x) : fabs_(x) / (fabs_(y) + 1e-9f);
  f s = a * a, r = ((-0.0464964749f * s + 0.15931422f) * s - 0.327622764f) * s * a + a;
  if (fabs_(y) > fabs_(x)) r = PI / 2 - r;
  if (x < 0) r = PI - r;
  return y < 0 ? -r : r;
}

struct cloud { f *r, *az, *el, *v, *x, *y, *z; int *label, *queue; const f *wall; f *cx, *cy, *cz; };

int base_frame(struct cloud *c, int n) {
  int m = 0, k = 0;
  for (int i = 0; i < n; i++) {                     /* a point in metres, unless a partition is nearer */
    f r = c->r[i], az = c->az[i], el = c->el[i], h = r * fcos(el);
    int w = (int)((az + PI) * (1000.0f / (2 * PI)));
    if (r > c->wall[w < 0 ? 0 : w > 999 ? 999 : w]) continue;
    c->x[m] = h * fsin(az); c->y[m] = h * fcos(az); c->z[m] = r * fsin(el); c->label[m++] = -1;
  }
  for (int i = 0; i < m; i++) {                     /* DBSCAN by brute force: everybody with everybody */
    if (c->label[i] >= 0) continue;
    int head = 0, tail = 0;
    f sx = 0, sy = 0, sz = 0;
    c->queue[tail++] = i; c->label[i] = k;
    while (head < tail) {
      int p = c->queue[head++];
      f x = c->x[p], y = c->y[p], z = c->z[p];
      sx += x; sy += y; sz += z;
      for (int j = 0; j < m; j++) {
        f dx = c->x[j] - x, dy = c->y[j] - y, dz = c->z[j] - z;
        if (dx * dx + dy * dy + 0.25f * dz * dz < 0.16f && c->label[j] < 0) { c->label[j] = k; c->queue[tail++] = j; }
      }
    }
    if (tail > 4 && k < 64) { f q = 1.0f / tail; c->cx[k] = sx * q; c->cy[k] = sy * q; c->cz[k] = sz * q; k++; }
  }
  return k;
}

struct person { f s[9], P[81], S[16], h[4], H[36], sum[4]; int hits; };

static inline void multiply(f *o, const f *a, const f *b, int n, int m, int p) {
  for (int i = 0; i < n; i++)
    for (int j = 0; j < p; j++) { f t = 0; for (int q = 0; q < m; q++) t += a[i * m + q] * b[q * p + j]; o[i * p + j] = t; }
}
static inline void multiplyT(f *o, const f *a, const f *b, int n, int m, int p) { /* a times b turned */
  for (int i = 0; i < n; i++)
    for (int j = 0; j < p; j++) { f t = 0; for (int q = 0; q < m; q++) t += a[i * m + q] * b[j * m + q]; o[i * p + j] = t; }
}
static inline void invert4(f *a, f *o) {
  for (int i = 0; i < 16; i++) o[i] = i % 5 == 0;
  for (int i = 0; i < 4; i++) {
    f q = 1.0f / a[i * 5];
    for (int j = 0; j < 4; j++) { a[i * 4 + j] *= q; o[i * 4 + j] *= q; }
    for (int r = 0; r < 4; r++) if (r != i) {
      f t = a[r * 4 + i];
      for (int j = 0; j < 4; j++) { a[r * 4 + j] -= t * a[i * 4 + j]; o[r * 4 + j] -= t * o[i * 4 + j]; }
    }
  }
}

int track_frame(struct cloud *c, int n, struct person *w, int people, f dt, f *room) {
  f *F = room, *A = room + 81, *B = room + 162, *K = room + 243, *R = room + 280;
  for (int t = 0; t < people; t++) {                /* where each will be, and what the radar would see */
    struct person *p = &w[t];
    for (int i = 0; i < 81; i++) F[i] = i % 10 == 0;
    for (int i = 0; i < 3; i++) { F[i * 9 + i + 3] = dt; F[i * 9 + i + 6] = 0.5f * dt * dt; F[(i + 3) * 9 + i + 6] = dt; }
    multiply(A, F, p->s, 9, 9, 1);
    for (int i = 0; i < 9; i++) p->s[i] = A[i];
    multiply(A, F, p->P, 9, 9, 9);
    multiplyT(p->P, A, F, 9, 9, 9);
    for (int i = 0; i < 9; i++) p->P[i * 10] += 0.01f;
    f x = p->s[0], y = p->s[1], z = p->s[2], g = x * x + y * y, h = fsqrt(g), r = fsqrt(g + z * z), q = 1.0f / r;
    p->h[0] = r; p->h[1] = fatan2(x, y); p->h[2] = fatan2(z, h);
    p->h[3] = (x * p->s[3] + y * p->s[4] + z * p->s[5]) * q;
    for (int i = 0; i < 36; i++) p->H[i] = 0;
    p->H[0] = x * q; p->H[1] = y * q; p->H[2] = z * q;
    p->H[9] = y / g; p->H[10] = -x / g;
    p->H[18] = -x * z * q * q / h; p->H[19] = -y * z * q * q / h; p->H[20] = h * q * q;
    for (int i = 0; i < 3; i++) { p->H[27 + i] = (p->s[3 + i] - p->h[3] * p->s[i] * q) * q; p->H[30 + i] = p->s[i] * q; }
    multiply(A, p->H, p->P, 4, 9, 9);
    multiplyT(R, A, p->H, 4, 9, 4);
    R[0] += 0.02f; R[5] += 0.003f; R[10] += 0.003f; R[15] += 0.05f;
    invert4(R, p->S);
    p->hits = 0;
    for (int i = 0; i < 4; i++) p->sum[i] = 0;
  }
  int free = 0;
  for (int i = 0; i < n; i++) {                     /* every point belongs to the person it fits best */
    f best = 12.0f; int who = -1; f d[4], e[4] = {0, 0, 0, 0};
    for (int t = 0; t < people; t++) {
      const struct person *p = &w[t];
      d[0] = c->r[i] - p->h[0]; d[1] = c->az[i] - p->h[1]; d[2] = c->el[i] - p->h[2]; d[3] = c->v[i] - p->h[3];
      f m = 0;
      for (int a = 0; a < 4; a++) { f s = 0; for (int b = 0; b < 4; b++) s += p->S[a * 4 + b] * d[b]; m += s * d[a]; }
      if (m < best) { best = m; who = t; for (int a = 0; a < 4; a++) e[a] = d[a]; }
    }
    if (who < 0) { free++; continue; }
    w[who].hits++;
    for (int a = 0; a < 4; a++) w[who].sum[a] += e[a];
  }
  for (int t = 0; t < people; t++) {                /* and corrects where he is */
    struct person *p = &w[t];
    if (!p->hits) continue;
    f q = 1.0f / p->hits, e[4];
    for (int a = 0; a < 4; a++) e[a] = p->sum[a] * q;
    multiplyT(A, p->P, p->H, 9, 9, 4);
    multiply(K, A, p->S, 9, 4, 4);
    multiply(B, K, e, 9, 4, 1);
    for (int i = 0; i < 9; i++) p->s[i] += B[i];
    multiply(A, K, p->H, 9, 4, 9);
    for (int i = 0; i < 81; i++) A[i] = (i % 10 == 0) - A[i];
    multiply(B, A, p->P, 9, 9, 9);
    for (int i = 0; i < 81; i++) p->P[i] = B[i];
  }
  return free;
}

/* the sum of a bit's 16 looks, slid by 2: eight places of the bit; a one is nearer to the lightest of late than
   to the darkest */
int light(const short *s, int n, int *power, u *bits) {
  int S = 0, top = 1, low = 0;
  for (int i = 0; i + 2 <= n; i += 2) {
    S += s[i] + s[i + 1];
    if (i >= 16) S -= s[i - 16] + s[i - 15];
    power[(i >> 1) & 2047] = S;
    low = S < low ? S : low + ((S - low) >> 8);
    top = S > top ? S : top - ((top - low) >> 8);
    u at = (i >> 1) & 7;
    bits[at] = bits[at] << 1 | (S > (top + low) >> 1);
  }
  return top;
}
