/* One part of the body: all its sensors at once, a wire each: 27 on two ports, up to 32 with five on a third. Each port is copied into
   a line of its own 24 times a bit without the program; this goes through every window, whether something shines or not, and always takes
   the same time. A sensor gives 0 in the light. A window has 168 looks: a dark bit, five of the code, a dark bit. */
typedef unsigned u;
typedef unsigned short h;
/* the five of port A, PA1, 6, 7, 11, 12, go where port B has no sensor: to its bits 3, 9, 13, 11, 14 */
#define MORE(x) (((x) & 0x1002) << 2 | ((x) & 0x40) << 3 | ((x) & 0x80) << 6 | ((x) & 0x800))
#define LOOK(i) (~(a[i] | (u)(c ? b[i] | MORE(c[i]) : b[i]) << 16))
enum { WINDOW = 168, FROM = 35, LAST = 70, TO = 218, BITS = 8 };
/* looks: a shorter flash at the beginning was none; from one rise to the other a person has 62 to 83, a device 84 to
   106; the whole code 105 to 150 (reader.py) */
enum { FLASH = 8, NEAR = 62, SPLIT = 84, FAR = 107, SHORT = 105, LONG = 151 };

/* the wires whose number, a digit in each word, is so large at least */
static u least(const u *n, u than) {
  u more = 0, same = ~0u;
  for (int b = BITS - 1; b >= 0; b--)
    if (than >> b & 1) same &= n[b];
    else more |= same & n[b], same &= ~n[b];
  return more | same;
}

static void less(const u *a, const u *b, u *out) { /* a - b in every wire */
  for (u k = 0, borrow = 0; k < BITS; k++) {
    u x = a[k] ^ b[k];
    out[k] = x ^ borrow, borrow = (~a[k] & b[k]) | (~x & borrow);
  }
}

static void note(u *when, u wires, u look) { /* at which look it happened to these wires */
  for (u k = 0; k < BITS; k++, look >>= 1) when[k] = look & 1 ? when[k] | wires : when[k] & ~wires;
}

/* The bits are not looked at where they should be, for the sensor moves the edges. Two flashes are looked for, and the
   time from the rise of the first to the rise of the second tells who it was. A wire is a bit of a word, so one step
   does for all the wires: `wait` are those that wait for the first flash, `one` those in it, `gap` those behind it,
   `two` those in the second, `past` those behind that. An edge that no code can have at that time is a jerk of the
   wire. out has two words for every window: the wires that see a person, and those that see a device. */
static inline __attribute__((always_inline)) int all(const h *a, const h *b, const h *c, int windows, u *out) {
  int found = 0;
  for (int w = 0; w < windows; w++, a += WINDOW, b += WINDOW, c += c ? WINDOW : 0, out += 2) {
    u l0 = LOOK(FROM - 4), l1 = LOOK(FROM - 3), l2 = LOOK(FROM - 2), l3 = LOOK(FROM - 1);
    u was = 0, wait = 0, one = 0, gap = 0, two = 0, past = 0, done = 0, t[BITS];
    u rise[BITS] = {0}, again[BITS] = {0}, last[BITS] = {0};
    for (int i = FROM; i < TO; i++) {
      u in = LOOK(i);
      u x = l0 ^ l1, s1 = x ^ l2, c1 = (l0 & l1) | (l2 & x), y = s1 ^ l3, c2 = (s1 & l3) | (in & y);
      u lit = (c1 & c2) | ((c1 | c2) & (y ^ in)); /* at least three of the last five looks */
      l0 = l1, l1 = l2, l2 = l3, l3 = in;
      u edge = lit ^ was;
      was = lit;
      if (i == FROM) { wait = ~lit; continue; }
      if (i == LAST) wait = 0;
      if (i >= LAST && !(one | gap | two | past)) break; /* nobody is in a code any more */
      if (!edge) continue;
      u first = wait & edge, off = one & edge, up = gap & edge, end = two & edge, back = past & edge;
      if (off | up | back) {
        u now[BITS];
        for (int k = 0; k < BITS; k++) now[k] = i >> k & 1 ? ~0u : 0;
        less(now, rise, t);
      }
      if (off) {
        u none = off & ~least(t, FLASH);
        one ^= off, gap |= off ^ none, wait |= i < LAST ? none : 0;
      }
      if (up) {
        u second = up & least(t, NEAR);
        gap ^= up, one |= up ^ second, second &= ~least(t, FAR), two |= second, note(again, second, i);
      }
      if (back) {
        u jerk = back & ~least(t, SHORT);
        past ^= back, two |= jerk, done |= back ^ jerk;
      }
      if (end) two ^= end, past |= end, note(last, end, i);
      if (first) wait ^= first, one |= first, note(rise, first, i);
    }
    out[0] = out[1] = 0;
    if (!(done |= past)) continue;
    less(last, rise, t);
    done &= least(t, SHORT) & ~least(t, LONG);
    less(again, rise, t);
    u device = least(t, SPLIT);
    out[0] = done & ~device, out[1] = done & device;
    found += (out[0] | out[1]) != 0;
  }
  return found;
}

int part(const h *a, const h *b, int windows, u *out) { return all(a, b, 0, windows, out); }
int part32(const h *a, const h *b, const h *c, int windows, u *out) { return all(a, b, c, windows, out); }
