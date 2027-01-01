// The styled look: flat facets, raised panels, grooves and one thin line of colour, laid over the same sixteen pieces.
import * as THREE from 'three';
import { frameOf, radialMap, capMap, shell, sstep, bump, dAng } from '/armour.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z), rad = (d) => (d * Math.PI) / 180, X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1);
const clamp01 = (x) => Math.min(1, Math.max(0, x));

// a line through given points, its corners a little rounded
export function pl(pts, r = 0) {
  const f = (x) => {
    if (x <= pts[0][0]) return pts[0][1];
    for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) { const [a, b] = [pts[i - 1], pts[i]]; return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]); }
    return pts[pts.length - 1][1];
  };
  return r ? (x) => (f(x - r) + 2 * f(x - r / 2) + 2 * f(x) + 2 * f(x + r / 2) + f(x + r)) / 8 : f;
}
const segD = (x, y, a, b) => { const ex = b[0] - a[0], ey = b[1] - a[1], wx = x - a[0], wy = y - a[1]; const t = clamp01((wx * ex + wy * ey) / (ex * ex + ey * ey || 1)); return Math.hypot(wx - ex * t, wy - ey * t); };
function sd(pts, x, y) { // positive inside
  let d = Infinity, c = false;
  for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
    d = Math.min(d, segD(x, y, pts[i], pts[j]));
    if ((pts[i][1] > y) !== (pts[j][1] > y) && x < ((pts[j][0] - pts[i][0]) * (y - pts[i][1])) / (pts[j][1] - pts[i][1]) + pts[i][0]) c = !c;
  }
  return c ? d : -d;
}
export const mood = { calm: false };
// list: { p: polygon, h, b: bevel, tone } or { g: line, w, h: depth } or { l: line, w, tone }; in metres
export function relief(list, x, y) {
  let h = 0; const t = [1, 0, 0, 0]; // base, panel, dark, accent
  const mix = (k, a) => { for (let i = 0; i < 4; i++) t[i] *= 1 - a; t[k] += a; };
  for (let e of list) {
    if (mood.calm && !e.seam) { if (e.l || e.g) continue; e = { ...e, h: e.h > 0.0105 ? e.h * 0.85 : e.h * 0.55, b: (e.b ?? 0.007) * 1.5, tone: undefined }; }
    if (e.p) {
      const d = sd(e.p, x, y), b = e.b ?? 0.007;
      if (d <= 0) continue;
      h += e.h * clamp01(d / b);
      if (e.tone !== undefined) mix(e.tone, sstep(b * 0.75, b * 0.75 + 0.0016, d));
    } else {
      const L = e.g || e.l; let d = Infinity;
      for (let i = 1; i < L.length; i++) d = Math.min(d, segD(x, y, L[i - 1], L[i]));
      if (e.g) { const k = 1 - sstep(e.w * 0.45, e.w, d); h -= e.h * k; if (e.dark !== 0) mix(2, k); }
      else mix(e.tone ?? 3, 1 - sstep(e.w - 0.0008, e.w + 0.0008, d));
    }
  }
  return { h, t };
}
// a round limb made of flats: how much further than the circle
const facet = (deg, n, off, k) => { const st = 360 / n; let d = ((deg - off) % st + st) % st; d = Math.min(d, st - d); d = Math.min(d, st / 2 - 3.2); return (mood.calm ? 0.35 : 1) * k * (1 / Math.cos(rad(d)) - 1); };

const G = { thick: 0.008, band: 0.004, bead: 0 };

export function limbS(H, P, a, b, o) {
  const fr = frameOf(H.joint(a), H.joint(b), Z);
  const map = radialMap(H, fr, { from: -0.12 * fr.L, to: 1.12 * fr.L, pieces: o.pieces, rmax: o.rmax, minW: 0.35, smoothT: 5, smoothL: 5, smooth2T: 3, smooth2L: 3 });
  const L = fr.L, sg = o.side === 'L' ? 1 : -1, f0 = -67, f1 = 247;
  const p0 = pl(o.p0, 5), p1 = pl(o.p1, 5);
  const at = (u, v) => { const phi = f0 + u * (f1 - f0); return { phi, t: L * THREE.MathUtils.lerp(p0(phi), p1(phi), v) }; };
  const fn = (u, v) => {
    const { phi, t } = at(u, v), th = rad(90 + sg * phi);
    let extra = o.gap + facet(phi, o.n, o.off, map.R(th, t) + 0.01);
    if (o.keel) extra += o.keel * bump(phi, 14);
    if (o.flare1) extra += o.flare1 * sstep(0.80, 1, v);
    if (o.flare0) extra += o.flare0 * sstep(0.20, 0, v);
    return map.point(th, t, extra);
  };
  const g = shell(fn, 230, o.nv || 170, false, { ...G, relief: (u, v) => { const { phi, t } = at(u, v); return relief(o.list, rad(phi) * o.r, t); }, scaleY: L });
  g.applyMatrix4(P.rigid(o.bone));
  return g;
}

export function trunkS(H, P, o) {
  const fr = { A: V(0, o.y0, o.zc), d: Y.clone(), s: X.clone(), f: Z.clone(), L: o.y1 - o.y0 };
  const map = radialMap(H, fr, { from: 0, to: fr.L, pieces: ['chest', 'belly', 'hips', 'shoulderL', 'shoulderR', 'neck'], minW: 0.5,
    nTheta: 144, nLen: 120, smoothT: 9, smoothL: 9, smooth2T: 6, smooth2L: 6 });
  const mid = o.middle ?? (o.front ? 90 : 270), half = pl(o.half, 0.012);
  const top = pl(o.top, 0.04), bot = pl(o.bottom, 0.04);
  const fn = (u, v) => {
    const q = 2 * u - 1, y = THREE.MathUtils.lerp(bot(Math.abs(q)), top(Math.abs(q)), v);
    const w = half(y), th = rad(mid + (o.front ? -1 : 1) * q * w);
    return map.point(th, y - o.y0, o.gap + (o.more ? o.more(Math.abs(q * w), y) : 0));
  };
  const g = shell(fn, 330, 210, false, { ...G, relief: (u, v, p) => relief(o.list, Math.abs(p.x), p.y) });
  g.applyMatrix4(P.rigid('spine02'));
  return g;
}

export function lowerS(H, P, o) {
  const fr = { A: V(0, o.y0, o.zc), d: Y.clone(), s: X.clone(), f: Z.clone(), L: o.y1 - o.y0 };
  const map = radialMap(H, fr, { from: 0, to: fr.L, pieces: ['belly', 'hips', 'chest', 'thighL', 'thighR'], minW: 0.5, nTheta: 144, nLen: 120, smoothT: 11, smoothL: 8, smooth2T: 6, smooth2L: 5 });
  const mid = o.front ? 90 : 270, top = pl(o.top, 0.03), bot = pl(o.bottom, 0.03);
  const fn = (u, v) => {
    const q = 2 * u - 1, y = THREE.MathUtils.lerp(bot(Math.abs(q)), top(Math.abs(q)), v);
    return map.point(rad(mid + (o.front ? -1 : 1) * q * o.half), y - o.y0, THREE.MathUtils.lerp(0.007, 0.003, v));
  };
  const g = shell(fn, 330, 200, false, { ...G, thick: 0.007, relief: (u, v, p) => relief(o.list, Math.abs(p.x), p.y) });
  g.applyMatrix4(P.rigid('root'));
  return g;
}

export function capS(H, P, o) {
  const map = capMap(H, o.C, o.a, o.r0, { pos: P.pos, pieces: o.pieces, rmax: o.rmax, smooth: 5, smooth2: 3 });
  const deg = (az) => { let d = (az * 180) / Math.PI; d = ((d + 180) % 360 + 360) % 360 - 180; return Math.abs(d); };
  const pm = pl(o.edge, 4);
  const fn = (u, v) => {
    const az = u * 2 * Math.PI, pol = Math.max(0.0005, v) * rad(pm(deg(az)));
    return map.point(az, pol, o.gap + (o.more ? o.more(pol * Math.sin(az), pol * Math.cos(az)) : 0));
  };
  return shell((u, v) => fn(u, 1 - v), 260, 130, true, { thick: 0.006, band: 0.004, bead: 0, closedTop: true, radial: true,
    relief: (u, v) => { const az = u * 2 * Math.PI, pol = Math.max(0.0005, 1 - v) * rad(pm(deg(az))); return relief(o.list, Math.abs(pol * Math.sin(az)) * o.r, pol * Math.cos(az) * o.r); } });
}

export function collarS(H, P, o) {
  const M4 = P.rigid('spine01'), C = o.C.clone().applyMatrix4(M4), rot = new THREE.Matrix3().setFromMatrix4(M4);
  const map = capMap(H, C, Y.clone().applyMatrix3(rot).normalize(), Z.clone().applyMatrix3(rot).normalize(),
    { pos: P.pos, pieces: ['chest', 'neck', 'shoulderL', 'shoulderR'], rmax: 0.30, polLimit: rad(100), smooth: 4.5, smooth2: 3 });
  const inn = pl(o.inner, 5), out = pl(o.outer, 4);
  const fold = (d) => o.back ? 180 - Math.abs(d) : Math.abs(d);
  const at = (u, v) => { const az = o.span[0] + u * (o.span[1] - o.span[0]); const d = Math.abs(((az + 180) % 360 + 360) % 360 - 180); return { az, d, pol: THREE.MathUtils.lerp(inn(d), out(d), v) }; };
  const fn = (u, v) => { const { az, pol } = at(u, v); return map.point(rad(az), rad(pol), o.gap); };
  return shell(fn, 260, 90, false, { ...G, thick: 0.008, radial: true, relief: (u, v) => { const { d, pol } = at(u, v); return relief(o.list, rad(fold(d)) * o.r, rad(pol) * o.r); } });
}

export function neckS(H, P, o) {
  const A = o.C.clone().addScaledVector(o.d, o.from - 0.02);
  const fr = frameOf(A, A.clone().addScaledVector(o.d, o.to - o.from + 0.04), Z);
  const map = radialMap(H, fr, { pos: P.pos, from: 0, to: fr.L, pieces: ['neck', 'head', 'chest', 'shoulderL', 'shoulderR'], minW: 0.5, rmax: 0.078, near: { C: o.C, r: 0.3 }, nTheta: 64, nLen: 26, smoothT: 4, smoothL: 3 });
  const fn = (u, v) => { const th = u * 2 * Math.PI, a = Math.abs(dAng(th, Math.PI / 2)) * 180 / Math.PI;
    const t = THREE.MathUtils.lerp(0.02 + pl(o.low, 5)(a), fr.L - 0.02, v); return map.point(th, t, THREE.MathUtils.lerp(0.012, 0.007, v) + facet(a, 8, 0, 0.055)); };
  return shell(fn, 260, 80, true, { ...G, thick: 0.005, relief: (u, v) => { const a = Math.abs(dAng(u * 2 * Math.PI, Math.PI / 2)); return relief(o.list, a * 0.06, v * (fr.L - 0.04)); } });
}

export function handS(H, P, s, o) {
  const w = H.joint('wrist.' + s), k = H.joint('finger3-1.' + s), t1 = H.joint('finger1-1.' + s);
  const d = k.clone().sub(w); const L = d.length(); d.normalize();
  const thumb = t1.clone().sub(w); thumb.addScaledVector(d, -thumb.dot(d)).normalize();
  const dorsal = s === 'R' ? new THREE.Vector3().crossVectors(d, thumb) : new THREE.Vector3().crossVectors(thumb, d); dorsal.normalize();
  const fr = { A: w.clone(), d, f: dorsal, s: new THREE.Vector3().crossVectors(d, dorsal).normalize(), L };
  const map = radialMap(H, fr, { from: -0.03, to: L + 0.03, pieces: ['hand' + s, 'forearm' + s], minW: 0.5, rmax: 0.07, nTheta: 48, nLen: 32, smoothT: 3, smoothL: 3 });
  const p0 = pl([[0, 0.0], [45, 0.06], [80, 0.20]], 5), p1 = pl([[0, 1.10], [35, 1.04], [80, 0.80]], 5);
  const at = (u, v) => { const phi = (2 * u - 1) * 80, a = Math.abs(phi); return { phi, a, t: L * THREE.MathUtils.lerp(p0(a), p1(a), v) }; };
  const fn = (u, v) => { const { phi, t } = at(u, v); return map.point(rad(90 + phi), t, 0.005 + facet(phi, 6, 0, 0.030)); };
  const g = shell(fn, 130, 130, false, { ...G, thick: 0.006, relief: (u, v) => { const { a, t } = at(u, v); return relief(o.list, rad(a) * 0.035, t); } });
  g.applyMatrix4(P.rigid('wrist.' + s));
  return g;
}

export function helmetS(H, P, o) {
  const j = H.joint('head'), box = new THREE.Box3(), p = V();
  for (let i = 0; i < H.n; i++) if (H.piece[i] === 'head') { p.fromArray(H.rest, i * 3); if (p.y > j.y + 0.085) box.expandByPoint(p); }
  const c0 = box.getCenter(V()), s = box.getSize(V());
  const ry = 0.132, c = V(0, box.max.y - 0.118, c0.z - 0.004), rx = s.x / 2 + 0.017, rz = s.z / 2 + 0.019;
  const ext = pl(o.edge, 3.5);
  const at = (u, v) => { const az = u * 2 * Math.PI, a = Math.abs(dAng(az, 0)) * 180 / Math.PI; return { az, a, pol: Math.max(0.0005, v) * rad(ext(a)) }; };
  const fn = (u, v) => {
    const { az, a, pol } = at(u, v);
    let hr, y;
    if (pol <= Math.PI / 2) { hr = Math.pow(Math.sin(pol), 0.94); y = ry * Math.cos(pol); } else { const d = pol - Math.PI / 2; hr = 1 - 0.10 * d * d; y = -ry * d; }
    // flats round the head, a longer nape and a brow that juts a little
    let k = 1 + 0.55 * facet(a, 8, 0, 1) * sstep(0.25, 0.9, Math.sin(Math.min(pol, Math.PI / 2)));
    k += 0.05 * bump(a - 180, 55) * sstep(rad(30), rad(95), pol) + 0.045 * bump(a, 40) * sstep(0.72, 1, v);
    return { p: V(c.x + rx * k * hr * Math.sin(az), c.y + y, c.z + rz * k * hr * Math.cos(az)), c: V(c.x, c.y + Math.min(0, y), c.z) };
  };
  const rel = (u, v, q) => {
    const x = Math.abs(q.x - c.x), y = q.y - c.y, z = q.z - c.z;
    const arc = Math.atan2(z, Math.max(y, -0.02 + 0 * y)) * 0.12;             // along the crown: + to the face, in metres
    const A = relief(o.crown, x, Math.atan2(z, y) * 0.12), B = relief(o.sideList, z, y);
    return x > 0.062 ? B : A;
  };
  const g = shell((u, v) => fn(u, 1 - v), 420, 230, true, { ...G, closedTop: true, relief: (u, v, q) => rel(u, 1 - v, q) });
  g.applyMatrix4(P.rigid('head'));
  return { g, top: V(0, c.y + ry, c.z).applyMatrix4(P.rigid('head')), c, rx, ry, rz };
}

// a classic high laced boot: a round toe, a thick sole with lugs, laces up the front; and the strap over its instep
export function bootS(H, P, side, o) {
  const foot = new Set(['foot' + side]), pts = [];
  for (let i = 0; i < 13380; i++) if (H.pieceWeight(i, foot) > 0.6) pts.push(V().fromArray(H.rest, i * 3));
  pts.sort((a, b) => a.z - b.z);
  const mean = (arr) => arr.reduce((s, q) => s.add(q), V()).multiplyScalar(1 / arr.length), k = Math.max(3, Math.round(pts.length * 0.06));
  const A = mean(pts.slice(0, k)), B = mean(pts.slice(-k)), sole = Math.min(...pts.map((q) => q.y));
  A.y = B.y = sole;
  const d = B.clone().sub(A), L = d.length(); d.normalize();
  const s = new THREE.Vector3().crossVectors(d, Y).normalize(), n = 40, t0 = -0.022, t1 = L + 0.016;
  let lo = new Array(n).fill(Infinity), hi = new Array(n).fill(-Infinity), up = new Array(n).fill(0);
  for (const q of pts) {
    const w = q.clone().sub(A), i = Math.min(n - 1, Math.max(0, Math.round((w.dot(d) - t0) / (t1 - t0) * (n - 1)))), x = w.dot(s);
    for (let j = Math.max(0, i - 3); j <= Math.min(n - 1, i + 3); j++) { lo[j] = Math.min(lo[j], x); hi[j] = Math.max(hi[j], x); up[j] = Math.max(up[j], Math.min(w.y, 0.095)); }
  }
  const blur = (a) => a.map((_, i) => { let v = 0, c = 0; for (let j = -5; j <= 5; j++) { const w = Math.exp(-j * j / 12); v += w * a[Math.min(n - 1, Math.max(0, i + j))]; c += w; } return v / c; });
  lo = blur(lo); hi = blur(hi); up = blur(up.map((h, i) => Math.max(h, i > n * 0.6 ? 0.052 : 0)));
  const val = (a, t) => { const x = Math.min(n - 1.001, Math.max(0, (t - t0) / (t1 - t0) * (n - 1))), i = Math.floor(x); return a[i] + (a[i + 1] - a[i]) * (x - i); };
  const round = (x, r, e) => Math.pow(Math.max(0, 1 - Math.pow(1 - clamp01(x / r), e)), 1 / e);
  const a = -0.036, b = L + 0.030;
  const capAt = (t) => round(t - a, 0.044, 2.2) * round(b - t, 0.066, 2.1);
  const at = (psi, t, more) => { // psi: 0 one side, 90 the top, 180 the other
    const cap = Math.max(0.0005, capAt(t)), c = (val(lo, t) + val(hi, t)) / 2, hw = ((val(hi, t) - val(lo, t)) / 2 + 0.005 + more) * cap, h = (val(up, t) + 0.007 + more) * round(cap, 1, 1.5);
    const cs = Math.cos(psi), sn = Math.sin(psi), x = Math.sign(cs) * Math.pow(Math.abs(cs), 0.80) * hw, y = sn >= 0 ? Math.pow(sn, 0.80) * h : 0.004 * sn;
    const m = A.clone().addScaledVector(d, t).addScaledVector(s, c); m.y = sole + 0.014;
    return { p: A.clone().addScaledVector(d, t).addScaledVector(s, c + x).add(V(0, y + 0.004, 0)), c: m };
  };
  const BF = P.rigid('foot.' + side), BS = P.rigid('lowerleg01.' + side), under = [];
  const lt = (h) => ({ h, t: [0.12, 0, 0.88, 0] });
  const seam = (list) => (x, y) => { let h = 0; for (const e of list) for (let i = 1; i < e.length; i++) h = Math.min(h, -0.0016 * (1 - sstep(0.0008, 0.0024, segD(x, y, e[i - 1], e[i])))); return lt(h + 0.0006); };
  const upSeams = seam([[[0, L * 0.80], [0.030, L * 0.79], [0.09, L * 0.70]], [[0.020, L * 0.66], [0.024, L * 0.42], [0.022, L * 0.30]], [[0.090, L * 0.24], [0.070, L * 0.20], [0.052, L * 0.08], [0.050, -0.02]]]);
  const upper = shell((u, v) => at(u * 2 * Math.PI, THREE.MathUtils.lerp(a, b, v), 0), 200, 200, true, { thick: 0.002, band: 0.003, closedTop: true, radial: true,
    relief: (u, v) => { const q = Math.abs(dAng(u * 2 * Math.PI, Math.PI / 2)); return upSeams(q * 0.052, THREE.MathUtils.lerp(a, b, v)); } });
  upper.applyMatrix4(BF); under.push(upper);
  const kn = H.joint('lowerleg01.' + side), an = H.joint('foot.' + side), f2 = frameOf(kn, an, Z);
  const m2 = radialMap(H, f2, { from: f2.L * 0.55, to: f2.L * 1.12, pieces: ['shin' + side, 'foot' + side], minW: 0.5, rmax: 0.075, smoothT: 6, smoothL: 5, smooth2T: 4, smooth2L: 4 });
  const shaft = shell((u, v) => m2.point(u * 2 * Math.PI, f2.L * THREE.MathUtils.lerp(0.62, 1.08, v), 0.010), 140, 90, true, { thick: 0.003, band: 0.003, relief: (u, v) => {
    const q = Math.abs(dAng(u * 2 * Math.PI, Math.PI / 2)); return seam([[[0.022, 0], [0.022, 1]]])(q * 0.045, v); } });
  shaft.applyMatrix4(BS); under.push(shaft);
  // the sole: a thick welt round the last, lugs along its edge, a heel
  { const M = 420, rows = [], pos = [], idx = [];
    const outline = (u, out) => { const back = u < 0.5, w = back ? u * 2 : 2 - u * 2, ph = Math.PI * w, t = (a + b) / 2 - Math.cos(ph) * (b - a) / 2; // both sides from the heel to the toe
      const c = (val(lo, t) + val(hi, t)) / 2, hw = (val(hi, t) - val(lo, t)) / 2 + 0.006, sg = back ? 1 : -1, cap = Math.max(0, capAt(t));
      const nx = Math.sin(ph) > 0.0 ? 1 : 0; return { t: t - Math.cos(ph) * out, x: c + sg * (hw * cap + out * Math.min(1, cap * 1.6)), w: t, nx }; };
    const lug = (t) => ((t / 0.017) % 1 + 1) % 1 < 0.42 ? 1 : 0, arch = (t) => sstep(L * 0.27, L * 0.30, t) * (1 - sstep(L * 0.44, L * 0.52, t));
    const lay = [[-0.030, () => 0.012], [0.0035, () => 0.012], [0.0050, () => 0.008], [0.0050, () => 0.001], [0.0036, () => -0.001], [0.0036, (t) => -0.006], [0.0050, (t) => -0.007], [0.0046, (t) => -0.0235 + 0.009 * arch(t) + 0.0075 * lug(t)], [-0.028, (t) => -0.0235 + 0.009 * arch(t) + 0.004]];
    for (const [out, y] of lay) { for (let i = 0; i < M; i++) { const q = outline(i / M, out), p = A.clone().addScaledVector(d, q.t).addScaledVector(s, q.x); p.y = sole + y(q.w); pos.push(p.x, p.y, p.z); } }
    for (let r = 0; r < lay.length - 1; r++) for (let i = 0; i < M; i++) { const e = r * M + i, f = r * M + (i + 1) % M; idx.push(e, f, f + M, e, f + M, e + M); }
    let g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g = g.toNonIndexed(); g.computeVertexNormals();
    const cl = new Float32Array(g.getAttribute('position').count * 3).fill(0.0028); g.setAttribute('color', new THREE.Float32BufferAttribute(cl, 3));
    g.applyMatrix4(BF); under.push(g); }
  // laces: rows of eyelets up the instep and the front of the shaft, crossed
  { const rows = [];
    for (const t of [0.665, 0.605, 0.545, 0.485, 0.425]) rows.push((x) => at(rad(90 - x * 21), L * t, 0.006).p.applyMatrix4(BF));
    for (const t of [0.965, 0.925, 0.885, 0.845, 0.805, 0.765]) rows.push((x) => m2.point(rad(90 + x * 25), f2.L * t, 0.0165).p.applyMatrix4(BS));
    const sg = rows[0](1).x - rows[0](-1).x, s2 = rows[5](1).x - rows[5](-1).x, fl = Math.sign(sg) === Math.sign(s2) ? 1 : -1;
    const pt = (r, x) => { const i = Math.min(rows.length - 2, Math.floor(r)), f = r - i, g2 = (j) => rows[j](j >= 5 ? x * fl : x); return g2(i).lerp(g2(i + 1), f); };
    const tube = (fn) => { const q = []; for (let i = 0; i <= 14; i++) q.push(fn(i / 14)); const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q), 28, 0.0019, 7); const cl = new Float32Array(g.getAttribute('position').count * 3).fill(0.035); g.setAttribute('color', new THREE.Float32BufferAttribute(cl, 3)); under.push(g); };
    tube((x) => pt(0, 2 * x - 1));
    for (let r = 0; r < rows.length - 1; r++) for (const z of [1, -1]) tube((x) => pt(r + x, z * (1 - 2 * x)));
    for (let r = 0; r < rows.length; r++) for (const z of [1, -1]) { const g = new THREE.SphereGeometry(0.0033, 10, 8); g.translate(...pt(Math.min(r, rows.length - 1.0001), z).toArray()); const cl = new Float32Array(g.getAttribute('position').count * 3).fill(0.16); g.setAttribute('color', new THREE.Float32BufferAttribute(cl, 3)); under.push(g); } }
  // the piece of the suit: a strap over the instep with a flat case on its top
  const c0 = L * 0.545, W2 = pl([[0, 0.021], [30, 0.021], [44, 0.012], [90, 0.011]], 4);
  const w = (u, v) => { const phi = (2 * u - 1) * 88, q = Math.abs(phi); return { phi, q, t: c0 + (0.030 * Math.max(0, q - 30) / 60) * -1 + (2 * v - 1) * W2(q) }; };
  const piece = shell((u, v) => { const { phi, t } = w(u, v); return at(rad(90 + phi), t, 0.009); }, 200, 90, false,
    { ...G, thick: 0.004, band: 0.003, radial: true, relief: (u, v) => { const { q, t } = w(u, v); return relief(o.list, rad(q) * 0.052, t - c0); } });
  piece.applyMatrix4(BF);
  return { under, piece, L };
}
