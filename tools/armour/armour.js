// Rigid plates fitted to a body: the body is measured round an axis, the measure is smoothed into a
// shell that nowhere cuts into it, and the shell gets a thickness and a rolled rim.
import * as THREE from 'three';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const rad = (d) => (d * Math.PI) / 180;
const lerp = (a, b, t) => a + (b - a) * t;
export const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export const bump = (x, w) => Math.exp(-(x * x) / (w * w));
// the difference of two angles, -pi..pi
export const dAng = (a, b) => Math.atan2(Math.sin(a - b), Math.cos(a - b));

// ---------- how far the body reaches from an axis ----------

// frame: { A, d, s, f } with d along the axis, s where theta = 0, f where theta = 90 deg
export function frameOf(A, B, front) {
  const d = B.clone().sub(A); const L = d.length(); d.normalize();
  const f = front.clone().addScaledVector(d, -front.dot(d)).normalize();
  const s = new THREE.Vector3().crossVectors(d, f).normalize();
  return { A: A.clone(), d, s, f, L };
}

export function radialMap(H, fr, o) {
  const nT = o.nTheta || 72, nL = o.nLen || 56;
  const t0 = o.from, t1 = o.to; // metres along the axis
  const raw = new Float32Array(nT * nL).fill(-1);
  const set = new Set(o.pieces), minW = o.minW ?? 0.4;
  const ok = new Uint8Array(H.n);
  for (let v = 0; v < H.n; v++) ok[v] = H.pieceWeight(v, set) >= minW ? 1 : 0;
  const a = V(), b = V(), c = V(), p = V(), q = V();
  const put = (pt) => {
    q.copy(pt).sub(fr.A);
    const t = q.dot(fr.d);
    const x = q.dot(fr.s), y = q.dot(fr.f);
    const r = Math.hypot(x, y);
    if (o.rmax && r > o.rmax) return;
    const th = Math.atan2(y, x);
    const i = Math.round(((th < 0 ? th + 2 * Math.PI : th) / (2 * Math.PI)) * nT) % nT;
    const j = Math.round(((t - t0) / (t1 - t0)) * (nL - 1));
    if (j < 0 || j >= nL) return;
    if (r > raw[j * nT + i]) raw[j * nT + i] = r;
  };
  const tr = H.tris.body, n = 5, src = o.pos || H.rest;
  for (let k = 0; k < tr.length; k += 3) {
    if (!ok[tr[k]] || !ok[tr[k + 1]] || !ok[tr[k + 2]]) continue;
    a.fromArray(src, tr[k] * 3);
    if (o.near && a.distanceTo(o.near.C) > o.near.r) continue;
    b.fromArray(src, tr[k + 1] * 3); c.fromArray(src, tr[k + 2] * 3);
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n - i; j++) {
      const u = i / n, w = j / n;
      p.set(0, 0, 0).addScaledVector(a, 1 - u - w).addScaledVector(b, u).addScaledVector(c, w);
      put(p);
    }
  }
  // fill what no point fell into
  for (let pass = 0; pass < 80; pass++) {
    let holes = 0;
    const next = raw.slice();
    for (let j = 0; j < nL; j++) for (let i = 0; i < nT; i++) {
      if (raw[j * nT + i] >= 0) continue;
      let s = 0, cnt = 0;
      for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const jj = j + dj; if (jj < 0 || jj >= nL) continue;
        const val = raw[jj * nT + (i + di + nT) % nT];
        if (val >= 0) { s += val; cnt++; }
      }
      if (cnt) next[j * nT + i] = s / cnt; else holes++;
    }
    raw.set(next);
    if (!holes) break;
  }
  for (let k = 0; k < raw.length; k++) if (raw[k] < 0) raw[k] = 0;
  const blur = (src, sT, sL) => {
    const tmp = new Float32Array(src.length), out = new Float32Array(src.length);
    const kern = (s) => { const r = Math.max(1, Math.ceil(s * 3)); const k = []; let sum = 0; for (let i = -r; i <= r; i++) { const w = Math.exp(-(i * i) / (2 * s * s)); k.push(w); sum += w; } return { r, k: k.map((w) => w / sum) }; };
    const kt = kern(sT), kl = kern(sL);
    for (let j = 0; j < nL; j++) for (let i = 0; i < nT; i++) {
      let s = 0;
      for (let d = -kt.r; d <= kt.r; d++) s += kt.k[d + kt.r] * src[j * nT + (i + d + nT * 8) % nT];
      tmp[j * nT + i] = s;
    }
    for (let j = 0; j < nL; j++) for (let i = 0; i < nT; i++) {
      let s = 0;
      for (let d = -kl.r; d <= kl.r; d++) s += kl.k[d + kl.r] * tmp[Math.min(nL - 1, Math.max(0, j + d)) * nT + i];
      out[j * nT + i] = s;
    }
    return out;
  };
  // smooth, but never inside the body
  const s1 = blur(raw, o.smoothT ?? 3, o.smoothL ?? 2.5);
  for (let k = 0; k < raw.length; k++) s1[k] = Math.max(s1[k], raw[k]);
  const map = blur(s1, o.smooth2T ?? 1.6, o.smooth2L ?? 1.4);
  const R = (theta, t) => {
    let x = ((theta / (2 * Math.PI)) % 1 + 1) % 1 * nT;
    let y = Math.min(nL - 1.001, Math.max(0, ((t - t0) / (t1 - t0)) * (nL - 1)));
    const i0 = Math.floor(x) % nT, i1 = (i0 + 1) % nT, j0 = Math.floor(y), j1 = j0 + 1;
    const fx = x - Math.floor(x), fy = y - j0;
    return lerp(lerp(map[j0 * nT + i0], map[j0 * nT + i1], fx), lerp(map[j1 * nT + i0], map[j1 * nT + i1], fx), fy);
  };
  const point = (theta, t, extra = 0) => {
    const r = R(theta, t) + extra;
    const c2 = fr.A.clone().addScaledVector(fr.d, t);
    return { p: c2.clone().addScaledVector(fr.s, Math.cos(theta) * r).addScaledVector(fr.f, Math.sin(theta) * r), c: c2 };
  };
  return { R, point };
}

// ---------- a shell with a thickness ----------

// fn(u, v) -> { p, c }: p a point of the inner side, c a point inside the body
export function shell(fn, nu, nv, wrap, o) {
  const thick = o.thick, band = o.band ?? thick, bead = o.bead ?? 0;
  const cols = wrap ? nu : nu + 1;
  const P = [], N = [];
  const e = 1e-4;
  for (let j = 0; j <= nv; j++) {
    const rowP = [], rowN = [];
    for (let i = 0; i < cols; i++) {
      const u = i / nu, v = j / nv;
      const { p, c } = fn(u, v);
      const du = fn(u + e, v).p.sub(fn(u - e, v).p);
      const dv = fn(u, Math.min(1, v + e)).p.sub(fn(u, Math.max(0, v - e)).p);
      const n = du.cross(dv);
      if (!(n.lengthSq() > 1e-18)) n.copy(p).sub(c); // at a pole: straight out
      n.normalize();
      if (o.closedTop && j === nv) n.copy(p).sub(c).normalize(); // the pole of a cap
      if (n.dot(p.clone().sub(c)) < 0) n.negate();
      if (o.radial) n.copy(p).sub(c).normalize(); // where the surface lies nearly along the way out, its own normal jumps
      rowP.push(p); rowN.push(n);
    }
    P.push(rowP); N.push(rowN);
  }
  const rows = P.length, far = Math.max(3.2 * band, 0.02); // the rim is told apart up to 2 cm at the least
  const dist = (i, j) => {
    const walk = (di, dj) => {
      let s = 0, ii = i, jj = j;
      for (;;) {
        const ni = ii + di, nj = jj + dj;
        if (nj < 0) return s;
        if (nj >= rows) return o.closedTop ? Infinity : s;
        if (!wrap && (ni < 0 || ni >= cols)) return s;
        s += P[jj][(ii + cols) % cols].distanceTo(P[nj][(ni + cols) % cols]);
        if (s > far) return s;
        ii = ni; jj = nj;
      }
    };
    let d = Math.min(walk(0, 1), walk(0, -1));
    if (!wrap) d = Math.min(d, walk(1, 0), walk(-1, 0));
    return d;
  };
  const rim = [], tone = [];
  const O = P.map((row, j) => row.map((p, i) => {
    const d = dist(i, j);
    rim.push(d);
    const k = Math.min(1, d / band);
    let h = thick * Math.sqrt(1 - (1 - k) * (1 - k));
    if (o.relief) {
      const q = o.relief(i / nu, j / nv, p), e2 = Math.min(1, Math.max(0, d - 0.3 * band) / (1.6 * band));
      h = Math.max(0.0015, h + q.h * e2); tone.push(q.t);
    }
    if (bead) h += bead * bump(d - 0.9 * band, 0.75 * band) * Math.min(1, d / (0.3 * band));
    return p.clone().addScaledVector(N[j][i], Math.max(h, 0.0004));
  }));
  const pos = [], idx = [];
  const grid = (G, flip) => {
    const base = pos.length / 3;
    for (const row of G) for (const p of row) pos.push(p.x, p.y, p.z);
    const nuu = wrap ? cols : cols - 1;
    for (let j = 0; j < rows - 1; j++) for (let i = 0; i < nuu; i++) {
      const a = base + j * cols + i, b = base + j * cols + (i + 1) % cols, c = base + (j + 1) * cols + i, d = base + (j + 1) * cols + (i + 1) % cols;
      if (flip) idx.push(a, d, b, a, c, d); else idx.push(a, b, d, a, d, c);
    }
  };
  grid(O, false);
  const nOuter = pos.length / 3;
  grid(P, true);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  g.userData.nOuter = nOuter;
  if (o.relief) {
    // base, panel, dark, accent: mixed into a colour for every point; the inner side is dark
    const T = shell.tones, col = new Float32Array(pos.length);
    for (let i = 0; i < nOuter; i++) for (let c = 0; c < 3; c++) { let s = 0; for (let k = 0; k < 4; k++) s += tone[i][k] * T[k][c]; col[i * 3 + c] = s; }
    for (let i = nOuter; i < pos.length / 3; i++) for (let c = 0; c < 3; c++) col[i * 3 + c] = T[2][c];
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  }
  g.userData.rim = rim; // how far every point of the outer side is from the rim
  return g;
}

// after a plate is moved to its bone: the points of its outer side, for the labels
export function outerOf(g) {
  const a = g.getAttribute('position').array, n = g.userData.nOuter;
  const c = V();
  for (let i = 0; i < n; i++) c.add(V(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]));
  return { centre: c.multiplyScalar(1 / n), outer: Array.from(a.subarray(0, n * 3)) };
}


// ---------- how far the body reaches from a point: for the caps over the joints ----------

// C the middle, a the pole of the cap, r0 where the azimuth is 0. The directions are laid on a flat
// square grid (the polar angle is the distance from its middle), so the pole is a point like any other.
export function capMap(H, C, a, r0, o) {
  const n = o.n || 72, lim = o.polLimit || rad(125);
  const e1 = r0.clone().addScaledVector(a, -r0.dot(a)).normalize();
  const e2 = new THREE.Vector3().crossVectors(a, e1).normalize();
  const raw = new Float32Array(n * n).fill(-1);
  const set = new Set(o.pieces), minW = o.minW ?? 0.5, src = o.pos || H.rest;
  const ok = new Uint8Array(H.n);
  for (let v = 0; v < H.n; v++) ok[v] = H.pieceWeight(v, set) >= minW ? 1 : 0;
  const A = V(), B = V(), Cc = V(), p = V();
  const tr = H.tris.body, m = 5;
  for (let k = 0; k < tr.length; k += 3) {
    if (!ok[tr[k]] || !ok[tr[k + 1]] || !ok[tr[k + 2]]) continue;
    A.fromArray(src, tr[k] * 3);
    if (A.distanceTo(C) > o.rmax + 0.05) continue;
    B.fromArray(src, tr[k + 1] * 3); Cc.fromArray(src, tr[k + 2] * 3);
    for (let i = 0; i <= m; i++) for (let j = 0; j <= m - i; j++) {
      const u = i / m, w = j / m;
      p.set(0, 0, 0).addScaledVector(A, 1 - u - w).addScaledVector(B, u).addScaledVector(Cc, w).sub(C);
      const r = p.length();
      if (r > o.rmax || r < 1e-6) continue;
      const pol = Math.acos(Math.max(-1, Math.min(1, p.dot(a) / r)));
      if (pol > lim) continue;
      const az = Math.atan2(p.dot(e2), p.dot(e1));
      const ix = Math.round(((pol * Math.cos(az)) / lim * 0.5 + 0.5) * (n - 1)), iy = Math.round(((pol * Math.sin(az)) / lim * 0.5 + 0.5) * (n - 1));
      if (r > raw[iy * n + ix]) raw[iy * n + ix] = r;
    }
  }
  for (let pass = 0; pass < 120; pass++) {
    let holes = 0;
    const next = raw.slice();
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      if (raw[j * n + i] >= 0) continue;
      let sm = 0, cnt = 0;
      for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const ii = i + di, jj = j + dj; if (ii < 0 || ii >= n || jj < 0 || jj >= n) continue;
        const val = raw[jj * n + ii];
        if (val >= 0) { sm += val; cnt++; }
      }
      if (cnt) next[j * n + i] = sm / cnt; else holes++;
    }
    raw.set(next);
    if (!holes) break;
  }
  for (let k = 0; k < raw.length; k++) if (raw[k] < 0) raw[k] = 0;
  const blur = (srcA, sg) => {
    const tmp = new Float32Array(srcA.length), out = new Float32Array(srcA.length);
    const r = Math.max(1, Math.ceil(sg * 3)); const kk = []; let sum = 0;
    for (let i = -r; i <= r; i++) { const w = Math.exp(-(i * i) / (2 * sg * sg)); kk.push(w); sum += w; }
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      let sm = 0;
      for (let d = -r; d <= r; d++) sm += kk[d + r] / sum * srcA[j * n + Math.min(n - 1, Math.max(0, i + d))];
      tmp[j * n + i] = sm;
    }
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      let sm = 0;
      for (let d = -r; d <= r; d++) sm += kk[d + r] / sum * tmp[Math.min(n - 1, Math.max(0, j + d)) * n + i];
      out[j * n + i] = sm;
    }
    return out;
  };
  const s1 = blur(raw, o.smooth ?? 3.2);
  for (let k = 0; k < raw.length; k++) s1[k] = Math.max(s1[k], raw[k]);
  const map = blur(s1, o.smooth2 ?? 2.0);
  const R = (az, pol) => {
    const x = Math.min(n - 1.001, Math.max(0, ((pol * Math.cos(az)) / lim * 0.5 + 0.5) * (n - 1)));
    const y = Math.min(n - 1.001, Math.max(0, ((pol * Math.sin(az)) / lim * 0.5 + 0.5) * (n - 1)));
    const i0 = Math.floor(x), j0 = Math.floor(y), fx = x - i0, fy = y - j0;
    return lerp(lerp(map[j0 * n + i0], map[j0 * n + i0 + 1], fx), lerp(map[(j0 + 1) * n + i0], map[(j0 + 1) * n + i0 + 1], fx), fy);
  };
  const point = (az, pol, extra = 0) => {
    const r = R(az, pol) + extra;
    const dir = a.clone().multiplyScalar(Math.cos(pol)).addScaledVector(e1, Math.sin(pol) * Math.cos(az)).addScaledVector(e2, Math.sin(pol) * Math.sin(az));
    return { p: C.clone().addScaledVector(dir, r), c: C.clone() };
  };
  return { R, point };
}
