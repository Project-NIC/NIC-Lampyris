// The suit of Lampyris on a human figure: the body is cut into the pieces that move together and the
// plates of the armour are fitted on them. Draws the pictures, counts what the plates cover, places
// the sensors. Nothing here decides the shape of a plate.
import * as THREE from 'three';
import { RoomEnvironment } from '/node_modules/three/examples/jsm/environments/RoomEnvironment.js';
import { loadHuman, poseHuman, vertexNormals, meshOf } from '/human.js';
import { styled } from '/look.js';
import { frameOf, radialMap, capMap, shell, outerOf, sstep, bump, dAng } from '/armour.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const rad = (d) => (d * Math.PI) / 180;
const Q = (ax, deg) => new THREE.Quaternion().setFromAxisAngle(ax.clone().normalize(), rad(deg));
const X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1);

const PIECE_COLOURS = {
  head: 0xd9a066, neck: 0xb5651d, chest: 0x4f81bd, belly: 0x9bbb59, hips: 0x8064a2,
  shoulderL: 0xf79646, shoulderR: 0xf79646, upperarmL: 0xc0504d, upperarmR: 0xc0504d,
  forearmL: 0x4bacc6, forearmR: 0x4bacc6, handL: 0x7f7f7f, handR: 0x7f7f7f,
  thighL: 0x1f497d, thighR: 0x1f497d, shinL: 0x77933c, shinR: 0x77933c, footL: 0x604a7b, footR: 0x604a7b,
};

export function poses(name, ready) {
  if (ready && ready[name]) {
    const o = {};
    for (const [k, q] of Object.entries(ready[name])) o[k] = new THREE.Quaternion(q[0], q[1], q[2], q[3]);
    return o;
  }
  // standing at ease: the arms lowered, the elbows a little bent
  return {
    'upperarm01.L': Q(Z, -31), 'upperarm01.R': Q(Z, 31),
    'lowerarm01.L': Q(X, -12), 'lowerarm01.R': Q(X, -12),
  };
}

// ---------- the plates, as a knight's armour: rigid, each fixed to one bone ----------

function limbPlate(H, P, a, b, o) {
  const fr = frameOf(H.joint(a), H.joint(b), Z);
  const map = radialMap(H, fr, { from: -0.12 * fr.L, to: 1.12 * fr.L, pieces: o.pieces, rmax: o.rmax, minW: 0.35 });
  const L = fr.L, front = rad(90), outer = o.side === 'L' ? rad(180) : 0;
  const fn = (u, v) => {
    const th = o.open ? outer + (2 * u - 1) * rad(180 - o.open / 2) : o.half ? rad(o.half === 'F' ? 90 : 270) + (2 * u - 1) * rad(86) : u * 2 * Math.PI;
    const cf = Math.cos(dAng(th, front)), co = Math.cos(dAng(th, outer));
    const t0 = L * (o.t0 + (o.t0f || 0) * cf + (o.t0o || 0) * co);
    const t1 = L * (o.t1 + (o.t1f || 0) * cf + (o.t1o || 0) * co + (o.arch1 || 0) * Math.cos(2 * dAng(th, front)));
    const t = THREE.MathUtils.lerp(t0, t1, v);
    let extra = o.gap;
    if (o.keel) extra += o.keel * bump(dAng(th, front), rad(13));
    if (o.flare1) extra += o.flare1 * Math.pow(sstep(0.72, 1, v), 2);
    if (o.flare0) extra += o.flare0 * Math.pow(sstep(0.28, 0, v), 2);
    return map.point(th, t, extra);
  };
  const g = shell(fn, o.half ? 56 : 96, 44, !o.half && !o.open, { thick: o.thick, band: o.band, bead: o.bead });
  g.applyMatrix4(P.rigid(o.bone));
  return g;
}

function trunkPlate(H, P, o) {
  const zc = o.zc;
  const fr = { A: V(0, o.y0, zc), d: Y.clone(), s: X.clone(), f: Z.clone(), L: o.y1 - o.y0 };
  const map = radialMap(H, fr, { from: 0, to: fr.L, pieces: ['chest', 'belly', 'hips', 'shoulderL', 'shoulderR', 'neck'], minW: 0.5,
    nTheta: 96, nLen: 64, smoothT: 5, smoothL: 4, smooth2T: 2.5, smooth2L: 2 });
  const mid = rad(o.front ? 90 : 270);
  const fn = (u, v) => {
    const q = 2 * u - 1;
    const top = o.top - o.scoop * (1 - sstep(0.18, 0.80, Math.abs(q))) - 0.030 * Math.pow(sstep(0.62, 1, Math.abs(q)), 2);
    const bottom = o.bottom - o.point * (1 - q * q);
    const y = THREE.MathUtils.lerp(bottom, top, v);
    // the armholes: the plate is narrower above the armpits
    let w = THREE.MathUtils.lerp(o.half, o.halfTop, sstep(o.armpit - 0.07, o.armpit + 0.06, y));
    w *= 1 - 0.10 * Math.pow(sstep(0.86, 1, v), 2) - 0.05 * Math.pow(sstep(0.10, 0, v), 2); // round corners
    const th = mid + (o.front ? -1 : 1) * q * rad(w);
    let extra = o.gap;
    if (o.ridge) extra += o.ridge * bump(q * w, 7) * sstep(0, 0.25, v) * (1 - sstep(0.62, 0.92, v));
    if (o.belly) extra += o.belly * bump(v - 0.32, 0.30) * bump(q, 0.75);
    if (o.flare) extra += o.flare * Math.pow(sstep(0.16, 0, v), 2);
    return map.point(th, y - o.y0, extra);
  };
  const g = shell(fn, 110, 80, false, { thick: o.thick, band: o.band, bead: o.bead });
  g.applyMatrix4(P.rigid('spine02'));
  return g;
}

function helmetPlate(H, P, o) {
  // measured on the head at rest: its skull above the brows
  const j = H.joint('head');
  const box = new THREE.Box3(), p = V();
  for (let i = 0; i < H.n; i++) if (H.piece[i] === 'head') {
    p.fromArray(H.rest, i * 3);
    if (p.y > j.y + 0.085) box.expandByPoint(p);
  }
  const c0 = box.getCenter(V()), s = box.getSize(V());
  const ry = 0.118 + 0.014;
  const c = V(0, box.max.y - 0.118, c0.z - 0.002);
  const rx = s.x / 2 + 0.016, rz = s.z / 2 + 0.018;
  const fn = (u, v) => {
    const az = u * 2 * Math.PI; // 0 = the face
    const a0 = dAng(az, 0);
    const face = Math.exp(-Math.pow(a0 / rad(o.faceWidth), 4));
    const nape = bump(Math.abs(a0) - Math.PI, rad(60));
    const ext = rad(THREE.MathUtils.lerp(o.side + o.napeMore * nape - (o.ear || 0) * bump(Math.abs(a0) - rad(98), rad(24)), o.face, face));
    const pol = Math.max(0.0005, v) * ext;
    let hr, y;
    if (pol <= Math.PI / 2) { hr = Math.sin(pol); y = ry * Math.cos(pol); }
    else { const d = pol - Math.PI / 2; hr = 1 - o.taper * d * d; y = -ry * d; } // straight down over the ears and the cheeks
    const comb = o.comb * bump(Math.sin(Math.min(pol, Math.PI / 2)) * Math.sin(az), 0.12) * sstep(0, 0.2, v);
    hr += o.flare * Math.pow(sstep(0.80, 1, v), 2) * nape;
    const k = 1 + comb;
    return { p: V(c.x + rx * k * hr * Math.sin(az), c.y + y * (pol <= Math.PI / 2 ? k : 1), c.z + rz * k * hr * Math.cos(az)), c: V(c.x, c.y + Math.min(0, y), c.z) };
  };
  const g = shell((u, v) => fn(u, 1 - v), 144, 80, true, { thick: o.thick, band: o.band, bead: o.bead, closedTop: true });
  g.applyMatrix4(P.rigid('head'));
  return { g, top: V(0, c.y + ry, c.z).applyMatrix4(P.rigid('head')), c, rx, ry, rz };
}

// a plain shoe over the bare foot
function shoe(H, P, side) {
  const set = new Set(['foot' + side]);
  const pts = [];
  for (let i = 0; i < 13380; i++) if (H.pieceWeight(i, set) > 0.6) pts.push(V().fromArray(H.rest, i * 3));
  pts.sort((a, b) => a.z - b.z);
  const mean = (arr) => arr.reduce((s, q) => s.add(q), V()).multiplyScalar(1 / arr.length);
  const k = Math.max(3, Math.round(pts.length * 0.06));
  const heel = mean(pts.slice(0, k)), toe = mean(pts.slice(-k));
  const ymin = Math.min(...pts.map((q) => q.y));
  heel.y = ymin + 0.034; toe.y = ymin + 0.024;
  const fr = frameOf(heel, toe, Y);
  const map = radialMap(H, fr, { from: -0.03, to: fr.L + 0.03, pieces: ['foot' + side], minW: 0.5, rmax: 0.12, smoothT: 4.5, smoothL: 4 });
  const a = -0.022, b = fr.L + 0.022;
  const fn = (u, v) => {
    const th = u * 2 * Math.PI, t = THREE.MathUtils.lerp(a, b, v);
    const cap = Math.sqrt(Math.max(0, 1 - Math.pow(1 - Math.min(1, (t - a) / 0.045), 2))) * Math.sqrt(Math.max(0, 1 - Math.pow(1 - Math.min(1, (b - t) / 0.05), 2)));
    const r = (map.R(th, t) + 0.005) * Math.max(0.02, cap);
    const c = fr.A.clone().addScaledVector(fr.d, t);
    return { p: c.clone().addScaledVector(fr.s, Math.cos(th) * r).addScaledVector(fr.f, Math.sin(th) * r), c };
  };
  const g = shell(fn, 64, 48, true, { thick: 0.002, band: 0.002, closedTop: true });
  g.applyMatrix4(P.rigid('foot.' + side));
  // the plate over the instep and the toes: the upper side of the shoe
  const top = (u, v) => {
    const th = rad(90) + (2 * u - 1) * rad(104), t = THREE.MathUtils.lerp(0.30 * fr.L, b - 0.004, v);
    const cap = Math.sqrt(Math.max(0, 1 - Math.pow(1 - Math.min(1, (b - t) / 0.05), 2)));
    const r = (map.R(th, t) + 0.011) * Math.max(0.03, cap);
    const c = fr.A.clone().addScaledVector(fr.d, t);
    return { p: c.clone().addScaledVector(fr.s, Math.cos(th) * r).addScaledVector(fr.f, Math.sin(th) * r), c };
  };
  const instep = shell(top, 56, 44, false, { thick: 0.008, band: 0.009, bead: 0.003, closedTop: true });
  instep.applyMatrix4(P.rigid('foot.' + side));
  return { shoe: g, instep };
}

// ---------- the second variant: pieces over the joints too ----------

function capPlate(H, P, o) {
  const map = capMap(H, o.C, o.a, o.r0, { pos: P.pos, pieces: o.pieces, rmax: o.rmax });
  const fn = (u, v) => {
    const az = u * 2 * Math.PI, pol = Math.max(0.0005, v) * o.polMax(az);
    return map.point(az, pol, o.gap + (o.keel ? o.keel * bump(Math.sin(pol) * Math.sin(az), 0.16) : 0));
  };
  return shell((u, v) => fn(u, 1 - v), 96, 48, true, { thick: o.thick, band: o.band, bead: o.bead, closedTop: true });
}

function collar(H, P, o) {
  const M4 = P.rigid('spine01');
  const C = o.C.clone().applyMatrix4(M4);
  const rot = new THREE.Matrix3().setFromMatrix4(M4);
  const map = capMap(H, C, Y.clone().applyMatrix3(rot).normalize(), Z.clone().applyMatrix3(rot).normalize(),
    { pos: P.pos, pieces: ['chest', 'neck', 'shoulderL', 'shoulderR'], rmax: 0.30, polLimit: rad(95), nAz: 96 });
  const whole = !o.span;
  const fn = (u, v) => {
    const az = whole ? u * 2 * Math.PI : rad(o.span[0] + u * (o.span[1] - o.span[0]));
    const front = Math.pow(Math.max(0, Math.cos(az)), 2), back = Math.pow(Math.max(0, -Math.cos(az)), 2), side = Math.pow(Math.sin(az), 2);
    const polMax = rad(o.front * front + o.back * back + o.side * side);
    return map.point(az, THREE.MathUtils.lerp(rad(o.inner), polMax, v), o.gap);
  };
  return shell(fn, whole ? 128 : 72, 40, whole, { thick: o.thick, band: o.band, bead: o.bead });
}

function lowerMap(H, o) {
  const fr = { A: V(0, o.y0, o.zc), d: Y.clone(), s: X.clone(), f: Z.clone(), L: o.y1 - o.y0 };
  return radialMap(H, fr, { from: 0, to: fr.L, pieces: ['belly', 'hips', 'chest', 'thighL', 'thighR'], minW: 0.5,
    nTheta: 96, nLen: 64, smoothT: 6.5, smoothL: 3.5, smooth2T: 3, smooth2L: 2 });
}

// one band of the lower trunk: its top lies under the piece above it, its bottom over the one below
function lowerTrunk(H, P, map, o) {
  const mid = rad(o.mid ?? (o.front ? 90 : 270)), dir = o.mid !== undefined ? 1 : (o.front ? -1 : 1);
  const fn = (u, v) => {
    const q = 2 * u - 1;
    const y = THREE.MathUtils.lerp(o.bottom(q), o.top(q), v);
    const w = o.half * (1 - 0.05 * Math.pow(sstep(0.85, 1, v), 2) - 0.05 * Math.pow(sstep(0.15, 0, v), 2));
    const th = mid + dir * q * rad(w);
    let extra = THREE.MathUtils.lerp(o.gapBot, o.gapTop, v);
    if (o.ridge) extra += o.ridge * bump(q * w, 7);
    return map.point(th, y - o.y0, extra);
  };
  const g = shell(fn, o.cols || 110, o.rows || 30, false, { thick: o.thick, band: o.band, bead: o.bead });
  g.applyMatrix4(P.rigid(o.bone));
  return g;
}

// a narrow piece round a limb as it stands now: a whole ring, or a part of one round the direction ref
function ring(H, P, o) {
  const A = o.C.clone().addScaledVector(o.d, o.from - 0.02);
  const fr = frameOf(A, A.clone().addScaledVector(o.d, o.to - o.from + 0.04), o.ref);
  const map = radialMap(H, fr, { pos: P.pos, from: 0, to: fr.L, pieces: o.pieces, minW: 0.5, rmax: o.rmax, near: { C: o.C, r: 0.3 },
    nTheta: 64, nLen: 26, smoothT: o.smoothT ?? 3.5, smoothL: 2.5 });
  const full = o.half >= 180;
  const fn = (u, v) => {
    let half = o.half;
    if (o.round) half *= 1 - o.round * Math.pow(sstep(0.55, 1, v), 2);
    const th = full ? u * 2 * Math.PI : rad(90) + (2 * u - 1) * rad(half);
    return map.point(th, 0.02 + v * (fr.L - 0.04), THREE.MathUtils.lerp(o.gap0, o.gap1, v));
  };
  return shell(fn, full ? 96 : 64, o.rows || 22, full, { thick: o.thick, band: o.band, bead: o.bead });
}

function handPlate(H, P, s, K) {
  const w = H.joint('wrist.' + s), k = H.joint('finger3-1.' + s), t1 = H.joint('finger1-1.' + s);
  const d = k.clone().sub(w); const L = d.length(); d.normalize();
  const thumb = t1.clone().sub(w); thumb.addScaledVector(d, -thumb.dot(d)).normalize();
  const dorsal = s === 'R' ? new THREE.Vector3().crossVectors(d, thumb) : new THREE.Vector3().crossVectors(thumb, d);
  dorsal.normalize();
  const fr = { A: w.clone(), d, f: dorsal, s: new THREE.Vector3().crossVectors(d, dorsal).normalize(), L };
  const map = radialMap(H, fr, { from: -0.03, to: L + 0.03, pieces: ['hand' + s, 'forearm' + s], minW: 0.5, rmax: 0.07, nTheta: 48, nLen: 32, smoothT: 2.5, smoothL: 2 });
  const fn = (u, v) => map.point(rad(90) + (2 * u - 1) * rad(84), THREE.MathUtils.lerp(0.06 * L, 1.03 * L, v), K.gap - 0.001);
  const g = shell(fn, 48, 36, false, { thick: 0.008, band: 0.009, bead: 0.003 });
  g.applyMatrix4(P.rigid('wrist.' + s));
  return g;
}

export async function buildFigure(H, pose, M, o = {}) {
  const g = new THREE.Group();
  const P = poseHuman(H, pose);
  const nor = vertexNormals(P.pos, H.tris.body, H.n);
  const anchors = {};
  const add = (geo, mat) => { const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; m.userData.isPlate = mat === M.plate || mat === M.plate2; g.add(m); return m; };
  const full = o.variant >= 2, gear = o.variant >= 3, sam = o.variant === 4, clam = o.variant === 5, sty = o.variant === 7, big = o.variant === 6 || sty;
  const ex = new Set(o.extras || []); // which more pieces the version of large pieces has
  // which of the seven parts of the body a piece belongs to
  const partOf = (name) => {
    const s = name.slice(-1);
    if (/^(upper|fore|shoulder|sode|elbow|wrist|hand)/.test(name)) return 'arm' + s;
    if (/^(thigh|shin|knee|ankle|hip|instep|skirtS)/.test(name)) return 'leg' + s;
    if (/^(chest|belly|groin|skirtF|lowF|flank|waist)/.test(name) || name === 'collar') return 'chest';
    if (/^(back|loins|seat|skirtB|lowB)/.test(name) || name === 'collarB' || (big && name === 'neck')) return 'back';
    if (/^(shikoro|brim)/.test(name)) return 'helmet';
    return name; // helmet, collar, neck
  };

  // the player's own gloves: the hand a little thicker and dark
  const gl = new Set(['handL', 'handR']), bpos = o.gloves ? P.pos.slice() : P.pos;
  if (o.gloves) for (let i = 0; i < H.n; i++) { const w = sstep(0.35, 0.65, H.pieceWeight(i, gl)); for (let c = 0; c < 3; c++) bpos[i * 3 + c] += nor[i * 3 + c] * 0.0022 * w; }
  const body = meshOf(bpos, nor, H.tris.body);
  if (o.pieces) {
    const col = new Float32Array(H.n * 3), c = new THREE.Color();
    for (let i = 0; i < H.n; i++) { c.setHex(PIECE_COLOURS[H.piece[i]] ?? 0xcccccc); c.toArray(col, i * 3); }
    body.setAttribute('color', new THREE.BufferAttribute(col, 3));
    add(body, M.pieces);
  } else {
    const skin = new Set(['head', 'handL', 'handR']);
    const gd = new THREE.Color(0x15171a), col = new Float32Array(H.n * 3), a = new THREE.Color(0xc4cad2), b = new THREE.Color(o.under || 0x77818f), c = new THREE.Color();
    for (let i = 0; i < H.n; i++) { c.copy(b).lerp(a, sstep(0.35, 0.65, H.pieceWeight(i, skin))); if (o.gloves) c.lerp(gd, sstep(0.35, 0.65, H.pieceWeight(i, gl))); c.toArray(col, i * 3); }
    body.setAttribute('color', new THREE.BufferAttribute(col, 3));
    add(body, M.pieces);
  }
  add(meshOf(P.pos, vertexNormals(P.pos, H.tris.eyes, H.n), H.tris.eyes), M.skin);

  if (sty) {
    const lin = (h) => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
    shell.tones = (o.colours || ['#262b32', '#3d4651', '#0e1013', '#b4f000']).map(lin);
    const put = (name, geo, carry) => { if ((o.skip || []).includes(name)) return; if (carry === 'boot') { for (const q of geo) add(q, M.leather).userData.isPlate = false; return; } const m = add(geo, M.styled); m.userData.isPlate = true; m.userData[carry ? 'carries' : 'isPiece'] = true; m.userData.part = partOf(name); m.userData.name = name; if (name !== 'helmet') anchors[name] = outerOf(geo); };
    const hel = styled(H, P, put, o.calm, o.parted);
    anchors.helmet = { centre: hel.top };
  } else if (o.plates !== false) {
    const K = gear ? { gap: 0.006, thick: 0.008, band: 0.005, bead: 0 } : { gap: 0.006, thick: 0.010, band: 0.011, bead: 0.0035 };
    const put = (name, geo) => { const m = add(geo, M.plate); m.userData.isPiece = true; m.userData.part = partOf(name); m.userData.name = name; anchors[name] = outerOf(geo); };
    const limbPlate0 = limbPlate;
    for (const s of ['L', 'R']) {
      const putLimb = (name, a, b, o2) => {
        if (big) return put(name, limbPlate0(H, P, a, b, { ...o2, open: 46 }));
        if (!clam) return put(name, limbPlate0(H, P, a, b, o2));
        put(name.slice(0, -1) + 'F' + s, limbPlate0(H, P, a, b, { ...o2, half: 'F' }));
        put(name.slice(0, -1) + 'B' + s, limbPlate0(H, P, a, b, { ...o2, half: 'B' }));
        anchors[name] = anchors[name.slice(0, -1) + 'F' + s];
      };
      // where a joint folds, the plate is cut shorter: the elbow to the front, the knee to the back
      putLimb('upper' + s, 'upperarm01.' + s, 'lowerarm01.' + s, { ...K, side: s, bone: 'upperarm01.' + s,
        pieces: ['upperarm' + s, 'forearm' + s, 'shoulder' + s], rmax: 0.10, t0: 0.34, t0o: -0.13, t1: 0.82, t1f: -0.05 });
      putLimb('fore' + s, 'lowerarm01.' + s, 'wrist.' + s, { ...K, side: s, bone: 'lowerarm01.' + s,
        pieces: ['forearm' + s, 'upperarm' + s, 'hand' + s], rmax: 0.09, t0: 0.18, t0f: 0.05, t1: 0.90, flare1: 0.006, flare0: 0.004 });
      putLimb('thigh' + s, 'upperleg01.' + s, 'lowerleg01.' + s, { ...K, side: s, bone: 'upperleg01.' + s,
        pieces: ['thigh' + s, 'shin' + s], rmax: 0.16, t0: full ? 0.225 : 0.27, t0o: full ? -0.085 : -0.13, t0f: 0.02, t1: 0.84, t1f: 0.04, keel: gear ? 0 : 0.004 });
      putLimb('shin' + s, 'lowerleg01.' + s, 'foot.' + s, { ...K, side: s, bone: 'lowerleg01.' + s,
        pieces: ['shin' + s, 'thigh' + s, 'foot' + s], rmax: 0.11, t0: 0.15, t0f: -0.05, t1: 0.885, arch1: -0.028, keel: gear ? 0 : 0.005, flare1: 0.005 });
    }
    // the trunk
    let zc = 0, cnt = 0;
    for (let i = 0; i < H.n; i++) if (H.piece[i] === 'chest') { zc += H.rest[i * 3 + 2]; cnt++; }
    zc /= cnt;
    const yS = H.joint('upperarm01.L').y, yW = H.joint('spine03').y, yN = H.joint('neck01').y;
    const T = { ...K, zc, y0: yW - 0.25, y1: yN + 0.08, armpit: yS - 0.085 };
    const v2 = full;
    put('chest', trunkPlate(H, P, { ...T, front: true, top: yS + 0.012, scoop: 0.050, scoopW: 0.50, bottom: v2 ? yW + 0.020 : yW - 0.050, point: v2 ? 0.020 : 0.030,
      half: 86, halfTop: 60, ridge: gear ? 0 : 0.007, belly: gear ? 0.004 : 0.008, flare: 0.006 }));
    put('back', trunkPlate(H, P, { ...T, front: false, top: yS + 0.035, scoop: 0.020, scoopW: 0.40, bottom: v2 ? yW + 0.020 : yW - 0.050, point: 0.0,
      half: 86, halfTop: 62, flare: 0.006 }));
    // a knight's helmet down to the jaw, or a light one cut high over the ears
    const hel = gear
      ? helmetPlate(H, P, { ...K, thick: 0.009, face: 77, side: 109, napeMore: 13, ear: 0, faceWidth: 43, comb: 0, flare: 0, taper: 0.06 })
      : helmetPlate(H, P, { ...K, thick: 0.011, face: 58, side: 136, napeMore: 6, faceWidth: 40, comb: 0.035, flare: 0.10, taper: 0.10 });
    { const m = add(hel.g, M.plate); m.userData.isPiece = true; m.userData.part = 'helmet'; m.userData.name = 'helmet'; }
    anchors.helmet = { centre: hel.top };
    // a piece of several bands that hang on one another: one piece, the first band stands for it
    const hang = (name, geos) => geos.forEach((geo, k) => {
      const m = add(geo, M.plate); m.userData.part = partOf(name); m.userData.name = name;
      if (k === 0) m.userData.isPiece = true; else m.userData.carries = true;
      if (k === Math.floor(geos.length / 2)) anchors[name] = outerOf(geo);
    });
    if (sam) {
      // from the samurai's helmet: bands hung from its rim over the neck, and a short peak over the brow
      const hm = P.rigid('head'), c = hel.c, ry = hel.ry;
      const rimY = (az) => -ry * rad(109 + 13 * bump(Math.abs(dAng(az, 0)) - Math.PI, rad(60)) - 90);
      const bands = [];
      for (let k = 0; k < 3; k++) {
        const fn = (u, v) => {
          const az = rad(64 + u * 232);
          const yt = rimY(az) + 0.010 - k * 0.031, y = c.y + THREE.MathUtils.lerp(yt - 0.041, yt, v);
          const f = THREE.MathUtils.lerp(1.04 + 0.11 * k + 0.14, 1.04 + 0.11 * k, v);
          return { p: V(c.x + hel.rx * f * Math.sin(az), y, c.z + hel.rz * f * Math.cos(az)), c: V(c.x, y, c.z) };
        };
        const geo = shell(fn, 120, 14, false, { thick: 0.005, band: 0.004, bead: 0 });
        geo.applyMatrix4(hm); bands.push(geo);
      }
      hang('shikoro', bands);
      const peak = (u, v) => {
        const az = rad(-44 + u * 88), sp = Math.sin(rad(77)), cp = Math.cos(rad(77));
        const e = V(c.x + hel.rx * sp * Math.sin(az), c.y + ry * cp, c.z + hel.rz * sp * Math.cos(az));
        const d = V(Math.sin(az) * 0.9, -0.42, Math.cos(az) * 0.9).normalize();
        return { p: e.addScaledVector(d, 0.004 + v * 0.034), c: V(c.x, c.y - 0.2, c.z) };
      };
      const pk = shell(peak, 48, 10, false, { thick: 0.004, band: 0.004, bead: 0 });
      pk.applyMatrix4(hm);
      const m = add(pk, M.plate); m.userData.part = 'helmet'; m.userData.carries = true; m.userData.name = 'brim';
    } else if (gear) {
      // what an airsoft helmet has: a rail on each side and a plate in front
      const hm = P.rigid('head');
      const box = (w, h, d, x, y, z, rx, ry) => {
        const b = new THREE.BoxGeometry(w, h, d);
        b.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, 0)));
        b.applyMatrix4(new THREE.Matrix4().makeTranslation(x, y, z));
        b.applyMatrix4(hm);
        const m = add(b, M.plate2); m.userData.isPlate = true;
      };
      for (const sg of [1, -1]) box(0.009, 0.017, 0.100, sg * (hel.rx + 0.006), hel.c.y + 0.006, hel.c.z - 0.012, 0, 0);
      box(0.044, 0.036, 0.008, 0, hel.c.y + hel.ry * Math.cos(rad(41)) + 0.010, hel.c.z + hel.rz * Math.sin(rad(41)) + 0.010, -0.72, 0);
    }
    const feet = {};
    for (const s of ['L', 'R']) { feet[s] = shoe(H, P, s); add(feet[s].shoe, M.shoe); }

    if (full) {
      const C2 = { ...K, gap: gear ? 0.019 : 0.023 };                    // a cap over the ends of the plates beside it
      const Lm = gear ? { thick: 0.005, band: 0.004, bead: 0 } : { thick: 0.006, band: 0.006, bead: 0.002 };   // a small piece
      const put2 = (name, geo) => { const m = add(geo, gear ? M.plate : M.plate2); m.userData.isPiece = true; m.userData.part = partOf(name); m.userData.name = name; anchors[name] = outerOf(geo); };
      const rot = (bone) => new THREE.Matrix3().setFromMatrix4(P.rigid(bone));
      const along = (az, across, limb) => rad(across + (limb - across) * Math.pow(Math.cos(az), 2));
      const keelOf = (az, pol, k) => k * bump(Math.sin(pol) * Math.sin(az), 0.16);  // a ridge along the limb
      for (const s of ['L', 'R']) {
        const out = V(s === 'L' ? 1 : -1, 0, 0).applyMatrix3(rot('spine01')).normalize();
        const up = Y.clone().applyMatrix3(rot('spine01')).normalize();
        const sh = P.jointNow('upperarm01.' + s), el = P.jointNow('lowerarm01.' + s), wr = P.jointNow('wrist.' + s);
        const hip = P.jointNow('upperleg01.' + s), kn = P.jointNow('lowerleg01.' + s), an = P.jointNow('foot.' + s);
        // the shoulder: longer down the arm and to the front and the back, shorter to the neck
        if (sam) {
          const armD = el.clone().sub(sh).normalize();
          const outArm = out.clone().addScaledVector(armD, -out.dot(armD)).normalize();
          const geos = [];
          for (let k = 0; k < 5; k++) geos.push(ring(H, P, { ...Lm, thick: 0.006, C: sh, d: armD, from: -0.052 + k * 0.060, to: -0.052 + k * 0.060 + 0.073, ref: outArm, half: 80,
            pieces: ['upperarm' + s, 'shoulder' + s], rmax: 0.115, gap0: 0.029, gap1: 0.039, smoothT: 9, rows: 16 }));
          hang('sode' + s, geos);
        } else
        put2('shoulder' + s, capPlate(H, P, { ...C2, C: sh.clone().addScaledVector(up, 0.006), a: out.clone().multiplyScalar(0.72).addScaledVector(up, 0.69).normalize(),
          r0: el.clone().sub(sh), pieces: ['shoulder' + s, 'upperarm' + s, 'chest', 'neck'], rmax: 0.17,
          polMax: (az) => rad(102 * Math.pow(Math.sin(az), 2) + (Math.cos(az) > 0 ? 76 : 60) * Math.pow(Math.cos(az), 2)) }));

        // a joint that folds: a cap outside, three small pieces inside
        const joint = (name, J, A1, A2, ref, refW, pieces, o2) => {
          const dUp = A1.clone().sub(J).normalize(), dDn = A2.clone().sub(J).normalize();
          const a = dUp.clone().add(dDn).negate().addScaledVector(ref, refW).normalize();   // the outside of the bend
          put2(name + s, capPlate(H, P, { ...C2, C: J, a, r0: dDn, pieces, rmax: o2.rmax, keel: o2.keel, polMax: (az) => along(az, o2.across, o2.limb) }));
          const inner = a.clone().negate(), dM = dDn.clone().sub(dUp).normalize();
          const R = { ...Lm, pieces, rmax: o2.rmax * 0.8, ref: inner, half: o2.inner };
          const e = o2.reach, w = o2.reach * 0.36;
          if (clam || big) return;
          put2(name + 'InA' + s, ring(H, P, { ...R, C: J, d: dUp.clone().negate(), from: -e, to: -w * 0.72, gap0: 0.019, gap1: 0.004 }));
          put2(name + 'InC' + s, ring(H, P, { ...R, C: J, d: dDn, from: w * 0.72, to: e, gap0: 0.004, gap1: 0.019 }));
          put2(name + 'InB' + s, ring(H, P, { ...R, C: J, d: dM, from: -w, to: w, gap0: 0.0135, gap1: 0.0135 }));
        };
        joint('elbow', el, sh, wr, Z.clone().negate().applyMatrix3(rot('upperarm01.' + s)).addScaledVector(out, 0.7), 0.35,
          ['upperarm' + s, 'forearm' + s], { rmax: 0.12, across: 108, limb: 64, inner: 76, reach: 0.076, keel: gear ? 0 : 0.004 });
        joint('knee', kn, hip, an, Z.clone().applyMatrix3(rot('upperleg01.' + s)), 0.6,
          ['thigh' + s, 'shin' + s], { rmax: 0.14, across: 106, limb: 62, inner: 74, reach: 0.096, keel: gear ? 0 : 0.005 });

        // the wrist and the ankle: a ring each, wider towards the plate above it
        const fore = wr.clone().sub(el).normalize(), shin = an.clone().sub(kn).normalize();
        if (!clam && !big) put2('wrist' + s, ring(H, P, { ...Lm, C: wr, d: fore, from: -0.040, to: 0.012, ref: Z, half: 180, pieces: ['forearm' + s, 'hand' + s], rmax: 0.06, gap0: 0.020, gap1: 0.007 }));
        if (!clam && !big) put2('ankle' + s, ring(H, P, { ...Lm, C: an, d: shin, from: -0.066, to: 0.004, ref: Z, half: 180, pieces: ['shin' + s, 'foot' + s], rmax: 0.075, gap0: 0.020, gap1: 0.008 }));
        // the hip: a plate hung over the fold between the trunk and the thigh, to the front and the side
        const frontLeg = Z.clone().applyMatrix3(rot('upperleg01.' + s)), thighD = kn.clone().sub(hip).normalize();
        const outLeg = new THREE.Vector3().crossVectors(frontLeg, thighD).multiplyScalar(s === 'L' ? -1 : 1).normalize();
        if (!sam && (!big || ex.has('hip'))) put2('hip' + s, ring(H, P, { ...Lm, thick: 0.007, band: 0.007, C: hip, d: thighD, from: -0.034, to: 0.118, ref: frontLeg.clone().addScaledVector(outLeg, 1.25), half: 62, round: 0.28,
          pieces: ['thigh' + s, 'hips', 'belly'], rmax: 0.19, gap0: 0.017, gap1: 0.021, rows: 40, smoothT: 4.5 }));
        if (!big || ex.has('hand')) put2('hand' + s, handPlate(H, P, s, K));
        if (!big || ex.has('instep')) put2('instep' + s, feet[s].instep);
      }
      // the neck: a ring round it, and the collar over the collarbones
      const n0 = P.jointNow('neck01'), n1 = P.jointNow('head');
      if (!big || ex.has('neck')) put2('neck', ring(H, P, { ...Lm, C: n0.clone().lerp(n1, 0.55), d: n1.clone().sub(n0).normalize(), from: gear ? -0.046 : -0.034, to: gear ? 0.028 : 0.020, ref: Z, half: 180,
        pieces: ['neck', 'head', 'chest', 'shoulderL', 'shoulderR'], rmax: 0.078, gap0: 0.011, gap1: 0.006 }));
      if (gear) {
        // the collar is the top of the chest plate in front and of the back plate behind, parted over the shoulders
        const Cc = { ...C2, gap: 0.017, C: V(0, yS - 0.06, zc), inner: 27, front: 60, side: 70, back: 60 };
        for (const [name, span, part] of [['collar', [-86, 86], 'chest'], ['collarB', [94, 266], 'back']]) {
          const geo = collar(H, P, { ...Cc, span });
          const m = add(geo, M.plate); m.userData.part = part; m.userData.isPiece = false; m.userData.carries = true; m.userData.name = name; anchors[name] = outerOf(geo);
        }
      } else put2('collar', collar(H, P, { ...C2, C: V(0, yS - 0.06, zc), inner: 27, front: 60, side: 70, back: 60 }));

      // the trunk below the ribs, split where it bends: two bands over the belly and the loins, then the pelvis
      let zh = 0, nh = 0, yCr = Infinity;
      for (let i = 0; i < 13380; i++) {
        if (H.piece[i] === 'hips') { zh += H.rest[i * 3 + 2]; nh++; }
        if (Math.abs(H.rest[i * 3]) < 0.012 && H.rest[i * 3 + 1] > yW - 0.45 && (H.piece[i] === 'hips' || H.piece[i].startsWith('thigh'))) yCr = Math.min(yCr, H.rest[i * 3 + 1]);
      }
      zh /= nh;
      const yHip = H.joint('upperleg01.L').y;
      const y0 = yCr - 0.08, map = lowerMap(H, { zc: (zc + zh) / 2, y0, y1: yW + 0.09 });
      const B = { ...Lm, thick: 0.005, band: 0.005, y0, half: 88, gapTop: 0.003, gapBot: 0.012 };
      const dip = (q) => 1 - q * q;
      // the front
      const f0 = (q) => yW + 0.020 - 0.020 * dip(q);            // where the breastplate ends
      const f1 = (q) => yW - 0.040 - 0.016 * dip(q), f2 = (q) => yW - 0.092 - 0.012 * dip(q);
      if (big) {
        // two large pieces: the front from the ribs to the groin, the back from the ribs over the seat
        put2('lowF', lowerTrunk(H, P, map, { ...B, front: true, bone: 'root', thick: 0.007, band: 0.007, gapTop: 0.003, gapBot: 0.006, rows: 70,
          top: (q) => f0(q) + 0.014, bottom: (q) => yCr + 0.018 + (yHip + 0.035 - yCr - 0.018) * Math.pow(Math.abs(q), 1.3) }));
        put2('lowB', lowerTrunk(H, P, map, { ...B, front: false, bone: 'root', thick: 0.007, band: 0.007, gapTop: 0.003, gapBot: 0.006, rows: 70,
          top: () => yW + 0.034, bottom: (q) => yCr - 0.020 + (yHip + 0.005 - yCr + 0.020) * Math.pow(Math.abs(q), 2.4) }));
      }
      if (!big) put2('belly', lowerTrunk(H, P, map, { ...B, front: true, bone: 'spine03', ridge: gear ? 0 : 0.004, top: (q) => f0(q) + 0.014, bottom: f1 }));
      if (!big) put2('belly2', lowerTrunk(H, P, map, { ...B, front: true, bone: 'spine05', ridge: gear ? 0 : 0.004, top: (q) => f1(q) + 0.014, bottom: f2 }));
      if (sam) {
        // from the samurai's armour: six plates of four bands hung round the waist over the hips and the top of the thighs
        const yT = yW - 0.092 + 0.012, yB = yCr - 0.040, h = (yT - yB) / 4;
        for (const [name, mid] of [['skirtFL', 60], ['skirtFR', 120], ['skirtSL', 0], ['skirtSR', 180], ['skirtBL', 300], ['skirtBR', 240]]) {
          const geos = [];
          for (let k = 0; k < 4; k++) {
            const top = yT - k * h, bot = top - h - (k < 3 ? 0.012 : 0);
            geos.push(lowerTrunk(H, P, map, { ...B, mid, half: 27, bone: 'root', cols: 40, rows: 14, gapTop: 0.006 + k * 0.008, gapBot: 0.006 + k * 0.008 + 0.013,
              top: () => top, bottom: (q) => bot + (k === 3 ? 0.022 * Math.pow(q, 4) : 0) }));
          }
          hang(name, geos);
        }
      } else if (!big) put2('groin', lowerTrunk(H, P, map, { ...B, front: true, bone: 'root', thick: 0.007, band: 0.007, gapBot: 0.006, rows: 44,
        top: (q) => f2(q) + 0.014, bottom: (q) => yCr + 0.018 + (yHip + 0.035 - yCr - 0.018) * Math.pow(Math.abs(q), 1.3) }));
      // the back
      const b1 = () => yW - 0.040, b2 = () => yW - 0.092;
      if (!big) put2('loins', lowerTrunk(H, P, map, { ...B, front: false, bone: 'spine03', top: () => yW + 0.034, bottom: b1 }));
      if (!big) put2('loins2', lowerTrunk(H, P, map, { ...B, front: false, bone: 'spine05', top: () => b1() + 0.014, bottom: b2 }));
      if (!sam && !big) put2('seat', lowerTrunk(H, P, map, { ...B, front: false, bone: 'root', thick: 0.007, band: 0.007, gapBot: 0.006, rows: 50,
        top: () => b2() + 0.014, bottom: (q) => yCr - 0.020 + (yHip + 0.005 - yCr + 0.020) * Math.pow(Math.abs(q), 2.4) }));
    }
  }
  if (big) for (const m of g.children) if (/^(shoulder|elbow|knee)[LR]$/.test(m.userData.name || '')) { m.userData.isPiece = false; m.userData.carries = true; }
  // which board reads a piece, and how many sensors that group has: only rigid plates carry electronics
  const egroup = (name) => {
    const sd = name.slice(-1);
    if (big) { const part = partOf(name); return ['helmet', 'chest', 'back', 'armL', 'armR', 'legL', 'legR'].includes(part) ? [part, 16] : null; }
    if (name === 'helmet' || name === 'brim') return ['helmet', 16];
    if (name === 'chest' || name === 'collar') return ['chest', 16];
    if (name === 'back' || name === 'collarB') return ['back', 16];
    if (/^(fore|elbow)[LR]$/.test(name)) return ['fore' + sd, o.min && !o.keepUpper ? 16 : 8];
    if (/^(upper|sode|shoulder)[LR]$/.test(name)) return ['upper' + sd, 8];
    if (/^thigh[LR]$/.test(name)) return ['thigh' + sd, o.min && !o.keepShin ? 16 : 8];
    if (/^(shin|knee)[LR]$/.test(name)) return ['shin' + sd, 8];
    return null;
  };
  if (o.min) {
    // the least: only the plates that have electronics, and the belt with the cells
    const keep = (name) => /^(helmet|chest|collar|back|collarB|loins2)$/.test(name) || /^(fore|elbow|thigh)[LR]$/.test(name)
      || (o.keepUpper && /^(upper|sode)[LR]$/.test(name)) || (o.keepShin && /^(shin|knee)[LR]$/.test(name));
    for (const m of g.children.filter((m2) => m2.userData.name && !keep(m2.userData.name))) g.remove(m);
  }
  if (o.wiring) for (const m of g.children) if (m.userData.name && !egroup(m.userData.name)) { m.material = M.passive; m.userData.passive = true; }

  if (o.sensors) {
    const groups = {}, want = {};
    if (!o.wiring) for (const k of ['helmet', 'chest', 'back', 'armL', 'armR', 'legL', 'legR']) { groups[k] = []; want[k] = o.sensors.each; }
    for (const m of g.children) {
      if (!m.userData.isPiece && (!m.userData.carries || o.sensors.plates)) continue; // plates: none on the caps and the collar
      const eg = o.wiring ? egroup(m.userData.name || '') : null;
      if (o.wiring && !eg) continue;
      const pos = m.geometry.getAttribute('position').array, nr = m.geometry.getAttribute('normal').array, rim = m.geometry.userData.rim, n = m.geometry.userData.nOuter;
      for (let i = 0; i < n; i += 2) {
        if (rim[i] < o.sensors.rim) continue;
        // which way is out: from the inner side of the plate to its outer side
        const q = { name: m.userData.name, p: V(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]), n: V(pos[i * 3] - pos[(n + i) * 3], pos[i * 3 + 1] - pos[(n + i) * 3 + 1], pos[i * 3 + 2] - pos[(n + i) * 3 + 2]).normalize() };
        let part = m.userData.part;
        if (o.perPiece) {
          // every piece has its own count of sensors; what is fixed on a piece counts with it
          const key = (m.userData.name || '').replace(/^shoulder/, 'upper').replace(/^elbow/, 'fore').replace(/^knee/, 'shin').replace(/^collarB$/, 'back').replace(/^collar$/, 'chest').replace(/^brim$/, 'helmet');
          const base = /^(upper|fore|hand|thigh|shin)[LR]$/.test(key) ? key.slice(0, -1) : key;
          if (o.perPiece[base] === undefined) continue;
          part = key; want[key] = o.perPiece[base]; groups[key] = groups[key] || [];
        } else
        if (eg) { part = eg[0]; want[part] = eg[1]; groups[part] = groups[part] || []; }
        else if (part === 'collar' || part === 'neck') part = q.n.z >= 0 ? 'chest' : 'back';
        if (groups[part]) groups[part].push(q);
      }
    }
    const ball = new THREE.SphereGeometry(o.sensors.size, 16, 12);
    let total = 0;
    const reach = {}, reachPart = {}, allSensors = [];
    for (const [part, cand] of Object.entries(groups)) {
      if (!cand.length) continue;
      // the first one on top, each next one as far from all the chosen as can be
      let first = 0;
      for (let i = 1; i < cand.length; i++) if (cand[i].p.y > cand[first].p.y) first = i;
      const chosen = [first];
      const dmin = cand.map((q) => q.p.distanceTo(cand[first].p));
      while (chosen.length < want[part]) {
        let best = 0;
        for (let i = 1; i < cand.length; i++) if (dmin[i] > dmin[best]) best = i;
        chosen.push(best);
        for (let i = 0; i < cand.length; i++) dmin[i] = Math.min(dmin[i], cand[i].p.distanceTo(cand[best].p));
      }
      if (o.sensors.plates) {
        // spread evenly: each one to the middle of what is nearest to it, a few times over
        for (let pass = 0; pass < 15; pass++) {
          const sum = chosen.map(() => V(0, 0, 0)), many = chosen.map(() => 0);
          for (const q of cand) {
            let b = 0;
            for (let k = 1; k < chosen.length; k++) if (q.p.distanceToSquared(cand[chosen[k]].p) < q.p.distanceToSquared(cand[chosen[b]].p)) b = k;
            sum[b].add(q.p); many[b]++;
          }
          for (let k = 0; k < chosen.length; k++) {
            if (!many[k]) continue;
            const c = sum[k].multiplyScalar(1 / many[k]);
            let b = 0;
            for (let i = 1; i < cand.length; i++) if (cand[i].p.distanceToSquared(c) < cand[b].p.distanceToSquared(c)) b = i;
            chosen[k] = b;
          }
        }
      }
      // of the plates' surface, how much has a sensor within the radius of the gun's weak cone at so many metres
      for (const d of [0.5, 1, 1.5, 2, 3]) {
        const r = d * Math.tan(rad(o.sensors.cone || 3.5));
        let hit = 0; for (let i = 0; i < cand.length; i++) if (dmin[i] <= r) hit++;
        reach[d] = reach[d] || [0, 0]; reach[d][0] += hit; reach[d][1] += cand.length;
        (reachPart[part] = reachPart[part] || {})[d] = hit / cand.length;
      }
      let near = Infinity;
      for (let a = 0; a < chosen.length; a++) for (let b = a + 1; b < chosen.length; b++) near = Math.min(near, cand[chosen[a]].p.distanceTo(cand[chosen[b]].p));
      for (const i of chosen) {
        allSensors.push(cand[i].p);
        const m = new THREE.Mesh(ball, o.reachMap ? M.sensorDark : M.sensor);
        m.position.copy(cand[i].p).addScaledVector(cand[i].n, o.sensors.size * (o.sensors.plates ? -0.45 : 0.15));
        m.userData.isPlate = true; m.userData.sensor = true;
        g.add(m); total++;
      }
      const owner = (nm) => (nm || '').replace(/^shoulder/, 'upper').replace(/^elbow/, 'fore').replace(/^knee/, 'shin').replace(/^collarB$/, 'back').replace(/^collar$/, 'chest').replace(/^brim$/, 'helmet');
      const tally = {};
      for (const i of chosen) tally[owner(cand[i].name)] = (tally[owner(cand[i].name)] || 0) + 1;
      console.log('SENSORS ' + part + ' ' + chosen.length + ' nearest two ' + (near * 100).toFixed(1) + ' cm ' + JSON.stringify(tally));
    }
    if (o.reachMap) {
      // every plate coloured by the distance from which the gun's weak cone, round a shot that lands there, reaches a sensor
      const t = Math.tan(rad(o.sensors.cone || 3.5));
      const bands = [[1.0, 0x3fae5a], [1.5, 0xe6c435], [2.0, 0xf08a2e], [Infinity, 0xd6453d]];
      const c = new THREE.Color();
      for (const m of g.children) {
        if (!m.userData.isPiece && !m.userData.carries) continue;
        const pos = m.geometry.getAttribute('position').array, n = pos.length / 3, col = new Float32Array(n * 3);
        for (let i = 0; i < n; i++) {
          let d2 = Infinity;
          for (const q of allSensors) { const dx = pos[i * 3] - q.x, dy = pos[i * 3 + 1] - q.y, dz = pos[i * 3 + 2] - q.z; const dd = dx * dx + dy * dy + dz * dz; if (dd < d2) d2 = dd; }
          const need = Math.sqrt(d2) / t;
          c.setHex(bands.find((b) => need <= b[0])[1]); c.toArray(col, i * 3);
        }
        m.geometry.setAttribute('color', new THREE.BufferAttribute(col, 3));
        m.material = M.reach;
      }
    }
    console.log('SENSORS total ' + total);
    console.log('REACH ' + JSON.stringify(Object.fromEntries(Object.entries(reach).map(([d, v]) => [d, +(v[0] / v[1]).toFixed(3)]))));
    console.log('REACHPART ' + JSON.stringify(Object.fromEntries(Object.entries(reachPart).map(([p2, v]) => [p2, Object.fromEntries(Object.entries(v).map(([d, x]) => [d, +x.toFixed(2)]))]))));
  }

  if (o.wiring) {
    // where the boards sit and how the cables run: a star from the main unit on the back, as the base has it
    const byName = {};
    g.children.forEach((m) => { if (m.userData.name) (byName[m.userData.name] = byName[m.userData.name] || []).push(m); });
    const spot = (names, T, pref, lift = 0.012) => {
      let best = null, bd = Infinity;
      for (const name of [].concat(names)) {
        for (const m of byName[name] || []) {
          const pos = m.geometry.getAttribute('position').array, nr = m.geometry.getAttribute('normal').array, n = m.geometry.userData.nOuter, rim = m.geometry.userData.rim;
          for (let i = 0; i < n; i++) {
            let nx = pos[i * 3] - pos[(n + i) * 3], ny = pos[i * 3 + 1] - pos[(n + i) * 3 + 1], nz = pos[i * 3 + 2] - pos[(n + i) * 3 + 2];
            const nl = Math.hypot(nx, ny, nz) || 1; nx /= nl; ny /= nl; nz /= nl;
            if (pref && (nx * pref.x + ny * pref.y + nz * pref.z) / pref.length() < 0.45) continue;
            if (rim[i] < 0.010) continue;
            const d = (pos[i * 3] - T.x) ** 2 + (pos[i * 3 + 1] - T.y) ** 2 + (pos[i * 3 + 2] - T.z) ** 2;
            if (d < bd) { bd = d; best = { s: V(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]), n: V(nx, ny, nz) }; }
          }
        }
        if (best) break;
      }
      if (!best) return null;
      return { s: best.s, n: best.n, p: best.s.clone().addScaledVector(best.n, lift) };
    };
    const over = (mesh) => { mesh.castShadow = true; mesh.userData.overlay = true; g.add(mesh); return mesh; };
    const boxAt = (sp, w, h, d, mat) => {
      const z = sp.n.clone().normalize();
      let x = new THREE.Vector3().crossVectors(Y, z); if (x.lengthSq() < 1e-6) x = X.clone(); x.normalize();
      const y = new THREE.Vector3().crossVectors(z, x);
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
      m.applyMatrix4(new THREE.Matrix4().makeBasis(x, y, z).setPosition(sp.s.clone().addScaledVector(z, d / 2 + 0.001)));
      over(m);
      return sp.s.clone().addScaledVector(z, d + 0.006);
    };
    let cables = 0, plugs = 0;
    const cable = (pts, mat, ends = 'both', r = 0.0045) => {
      const q = pts.filter(Boolean);
      over(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q, false, 'centripetal'), 90, r, 8), mat));
      cables++;
      const at = ends === 'both' ? [q[0], q[q.length - 1]] : ends === 'first' ? [q[0]] : [q[q.length - 1]];
      for (const e of at) { const c = new THREE.Mesh(new THREE.SphereGeometry(r * 1.9, 12, 10), M.plug); c.position.copy(e); over(c); plugs++; }
    };
    // in the least version a cable is fixed to its plate and has its one connector at the other end
    const e1 = (o.min || big) ? 'first' : 'both', e2 = (o.min || big) ? 'last' : 'both';
    const J = (b) => P.jointNow(b);
    const S = (names, T, pref) => { const sp = spot(names, T, pref, 0.017); return sp && sp.p; };
    const backD = V(0, 0, -1), frontD = V(0, 0, 1), upD = V(0, 1, 0);
    const yS = J('upperarm01.L').y, yW = J('spine03').y, head = J('head');
    const mainSp = spot('back', V(0, yS - 0.075, -0.4), backD, 0);
    const main = boxAt(mainSp, 0.115, 0.085, 0.022, M.board);
    anchors.mainUnit = { centre: main };
    const helSp = spot('helmet', V(0, head.y + 0.085, -0.4), backD, 0);
    const helB = boxAt(helSp, 0.05, 0.035, 0.012, M.board); anchors.boardHelmet = { centre: helB };
    const cheSp = spot('chest', V(0, yS - 0.13, 0.4), frontD, 0);
    const cheB = boxAt(cheSp, 0.05, 0.035, 0.012, M.board); anchors.boardChest = { centre: cheB };
    const celSp = spot(['loins2', 'loins', 'lowB'], V(0, yW - 0.07, -0.4), backD, 0);
    const cel = boxAt(celSp, 0.15, 0.04, 0.03, M.cells); anchors.cells = { centre: cel };
    // to the helmet up the neck, to the chest over the left shoulder, to the cells straight down
    const nk = J('neck01').lerp(head, 0.55);
    cable([main, S('collarB', V(0, yS + 0.05, -0.3), backD), S('neck', V(0, nk.y, -0.3), backD) || nk.clone().add(V(0, 0, -0.085)), helB], M.cableMain, e1);
    cable([main, S('collarB', V(0.10, yS + 0.08, -0.06), upD), S('collar', V(0.10, yS + 0.08, 0.06), upD), S('chest', V(0.07, yS - 0.06, 0.4), frontD), cheB], M.cableMain, e1);
    cable([main, S('back', V(0, yW + 0.06, -0.4), backD), cel], M.cableCells, e1);
    for (const sd of ['L', 'R']) {
      const sg = sd === 'L' ? 1 : -1, outD = V(sg, 0, 0);
      const sh = J('upperarm01.' + sd), el = J('lowerarm01.' + sd), wr = J('wrist.' + sd), hip = J('upperleg01.' + sd), kn = J('lowerleg01.' + sd), an = J('foot.' + sd);
      const armBack = V(sg * 0.55, 0, -0.83), upper = ['sode' + sd, 'upper' + sd];
      const wrSp = spot('fore' + sd, wr.clone().lerp(el, 0.30).add(V(sg * 0.3, 0, 0)), outD, 0);
      const wrB = boxAt(wrSp, 0.035, 0.05, 0.012, M.board); anchors['boardWrist' + sd] = { centre: wrB };
      const lgSp = spot('thigh' + sd, hip.clone().lerp(kn, 0.36).add(V(sg * 0.3, 0, 0)), outD, 0);
      const lgB = boxAt(lgSp, 0.035, 0.05, 0.012, M.board); anchors['boardLeg' + sd] = { centre: lgB };
      // from the main unit: down the arm to the wrist, down the back and over the hip to the thigh
      cable([main, S('back', V(sg * 0.12, yS - 0.03, -0.4), backD),
        S(upper, sh.clone().add(V(sg * 0.08, -0.07, -0.25)), armBack) || sh.clone().add(V(sg * 0.070, -0.045, -0.070)),
        S(upper, sh.clone().lerp(el, 0.72).add(V(sg * 0.1, 0, -0.25)), armBack) || sh.clone().lerp(el, 0.6).add(V(sg * 0.045, 0, -0.062)),
        S('elbow' + sd, el.clone().add(V(sg * 0.08, 0, -0.25)), null), S('fore' + sd, el.clone().lerp(wr, 0.4).add(V(sg * 0.2, 0, -0.12)), V(sg * 0.85, 0, -0.5)), wrB], M.cableMain, e1);
      cable([main, S('back', V(sg * 0.07, yW + 0.07, -0.4), backD), S(['loins2', 'loins', 'lowB'], V(sg * 0.10, yW - 0.07, -0.4), backD),
        S(['skirtB' + sd, 'seat', 'lowB'], V(sg * 0.14, hip.y, -0.4), V(sg * 0.4, 0, -0.9)) || hip.clone().add(V(sg * 0.085, 0.01, -0.125)),
        S('thigh' + sd, hip.clone().lerp(kn, 0.30).add(V(sg * 0.2, 0, -0.2)), V(sg * 0.75, 0, -0.65)), lgB], M.cableMain, e1);
      // the plate's own cable: from the other plate of the same part, across the joint, to the part's board
      if (upper.some((nm) => byName[nm])) cable([S(upper, sh.clone().lerp(el, 0.5).add(V(sg * 0.3, 0, 0.03)), outD), S('elbow' + sd, el.clone().add(V(sg * 0.3, 0, 0.02)), outD), S('fore' + sd, el.clone().lerp(wr, 0.35).add(V(sg * 0.3, 0, 0.02)), outD), wrB.clone().add(V(0, 0.03, 0))], M.cablePlate, e2);
      if (byName['shin' + sd]) cable([S('shin' + sd, kn.clone().lerp(an, 0.30).add(V(sg * 0.3, 0, 0)), outD), S('knee' + sd, kn.clone().add(V(sg * 0.3, 0, 0.03)), V(sg * 0.8, 0, 0.3)), S('thigh' + sd, hip.clone().lerp(kn, 0.72).add(V(sg * 0.3, 0, 0)), outD), lgB.clone().add(V(0, -0.03, 0))], M.cablePlate, e2);
    }
    if (big) {
      // every other large piece has its own cable to the board of its part
      if (byName.lowF) cable([S('lowF', V(-0.05, yW - 0.06, 0.4), frontD), S('chest', V(-0.04, yW + 0.08, 0.4), frontD), cheB.clone().add(V(-0.02, 0, 0))], M.cablePlate, e2);
      if (byName.lowB) cable([S('lowB', V(-0.06, yW - 0.02, -0.4), backD), S('back', V(-0.04, yW + 0.08, -0.4), backD), main.clone().add(V(-0.03, -0.02, 0))], M.cablePlate, e2);
      if (byName.neck) cable([S('neck', V(0.04, J('neck01').lerp(head, 0.5).y, -0.3), backD), S('collarB', V(0.04, yS + 0.05, -0.3), backD), main.clone().add(V(0.03, 0.02, 0))], M.cablePlate, e2);
      for (const sd of ['L', 'R']) {
        const sg = sd === 'L' ? 1 : -1, hip = J('upperleg01.' + sd), kn = J('lowerleg01.' + sd);
        const lb = anchors['boardLeg' + sd].centre;
        const wr = J('wrist.' + sd), el = J('lowerarm01.' + sd), wb = anchors['boardWrist' + sd].centre;
        if (byName['hand' + sd]) cable([S('hand' + sd, wr.clone().addScaledVector(wr.clone().sub(el).normalize(), 0.05), null), wb.clone().add(V(0, -0.03, 0))], M.cablePlate, e2);
        if (byName['hip' + sd]) cable([S('hip' + sd, hip.clone().add(V(sg * 0.3, 0, 0.1)), V(sg, 0, 0.3)), S('thigh' + sd, hip.clone().lerp(kn, 0.25).add(V(sg * 0.3, 0, 0.05)), V(sg, 0, 0)), lb.clone().add(V(0, 0.03, 0))], M.cablePlate, e2);
      }
    }
    console.log('WIRING cables ' + cables + ' connectors ' + plugs + ' plates ' + new Set(g.children.filter((m) => m.userData.name && !m.userData.passive).map((m) => egroup(m.userData.name)[0])).size);
  }
  if (o.links || o.belt) {
    // seven links from the main unit: the helmet, the chest, the back, the arms and the legs. A limb has one board, in its middle piece;
    // the piece above it and the one below it bring their sensors to it by a cable of their own; the cells are on a belt round the waist
    const byName = {};
    g.children.forEach((m) => { if (m.userData.name) (byName[m.userData.name] = byName[m.userData.name] || []).push(m); });
    const spot = (names, T, pref, lift = 0) => {
      let best = null, bd = Infinity;
      for (const name of [].concat(names)) {
        for (const m of byName[name] || []) {
          const pos = m.geometry.getAttribute('position').array, n = m.geometry.userData.nOuter, rim = m.geometry.userData.rim;
          for (let i = 0; i < n; i++) {
            const nn = V(pos[i * 3] - pos[(n + i) * 3], pos[i * 3 + 1] - pos[(n + i) * 3 + 1], pos[i * 3 + 2] - pos[(n + i) * 3 + 2]).normalize();
            if (pref && nn.dot(pref) / pref.length() < 0.45) continue;
            if (rim && rim[i] < 0.006) continue;
            const s = V(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]), d = s.distanceToSquared(T);
            if (d < bd) { bd = d; best = { s, n: nn }; }
          }
        }
        if (best) break;
      }
      return best && { ...best, p: best.s.clone().addScaledVector(best.n, lift) };
    };
    const over = (mesh) => { mesh.castShadow = true; mesh.userData.overlay = true; g.add(mesh); return mesh; };
    const boxAt = (sp, w, h, d, mat, shift = [0, 0]) => {
      const z = sp.n.clone().normalize(), x = new THREE.Vector3().crossVectors(V(0, 1, 0), z).normalize(), y = new THREE.Vector3().crossVectors(z, x);
      const c = sp.s.clone().addScaledVector(x, shift[0]).addScaledVector(y, shift[1]);
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
      m.applyMatrix4(new THREE.Matrix4().makeBasis(x, y, z).setPosition(c.clone().addScaledVector(z, d / 2 + 0.001)));
      over(m);
      return c.addScaledVector(z, d + 0.005);
    };
    const count = { link: 0, piece: 0 };
    const cable = (pts, mat, kind, plugs, r = 0.0052) => {
      const q = pts.filter(Boolean);
      over(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q, false, 'centripetal'), 110, r, 8), mat));
      if (kind) count[kind]++;
      for (const e of plugs) { const c = new THREE.Mesh(new THREE.SphereGeometry(r * 1.8, 14, 10), M.plug); c.position.copy(e === 0 ? q[0] : q[q.length - 1]); over(c); }
    };
    const J = (b) => P.jointNow(b), S = (names, T, pref, lift = 0.012) => { const sp = spot(names, T, pref, lift); return sp && sp.p; };
    const back = V(0, 0, -1), front = V(0, 0, 1), up = V(0, 1, 0);
    const yS = J('upperarm01.L').y, yW = J('spine03').y, head = J('head'), nk = J('neck01').lerp(head, 0.55);
    // the belt: round whatever is the farthest out at the height of the waist
    const yB = yW + 0.004, tall = 0.022, N = 96, far = new Float32Array(N), mz = (J('spine03').z + J('upperleg01.L').z) / 2;
    for (const nm of ['chest', 'back', 'lowF', 'lowB', 'belly2', 'back2', 'waistL', 'waistR']) for (const m of byName[nm] || []) {
      const pos = m.geometry.getAttribute('position').array;
      for (let i = 0; i < pos.length; i += 3) if (Math.abs(pos[i + 1] - yB) < tall + 0.006) {
        const x = pos[i], z = pos[i + 2] - mz, k = Math.floor(((Math.atan2(x, z) / (2 * Math.PI) + 1) % 1) * N);
        far[k] = Math.max(far[k], Math.hypot(x, z));
      }
    }
    for (let pass = 0; pass < N; pass++) for (let k = 0; k < N; k++) if (!far[k]) far[k] = Math.max(far[(k + 1) % N], far[(k + N - 1) % N]) * 0.999;
    const wide = Array.from(far, (_, k) => { let q = 0; for (let j = -3; j <= 3; j++) q += Math.max(far[(k + j + N) % N], far[k]); return q / 7 + 0.004; });
    const ring = [], idx = [];
    const rows = [[-tall, 0], [-tall, 0.006], [tall, 0.006], [tall, 0]];
    for (let k = 0; k <= N; k++) { const q = ((k % N) + 0.5) / N * 2 * Math.PI; for (const [y, o2] of rows) { const r = wide[k % N] + o2; ring.push(Math.sin(q) * r, yB + y, mz + Math.cos(q) * r); } }
    for (let k = 0; k < N; k++) for (let j = 0; j < 3; j++) { const p0 = k * 4 + j, p1 = p0 + 4; idx.push(p0, p1, p0 + 1, p1, p1 + 1, p0 + 1); }
    const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(ring, 3)); bg.setIndex(idx); bg.computeVertexNormals();
    over(new THREE.Mesh(bg, M.belt));
    const cel = boxAt({ s: V(0, yB, mz - wide[N / 2] - 0.005), n: V(0, 0, -1) }, 0.15, 0.046, 0.030, o.links ? M.cells : M.belt);
    if (o.links) {
    const main = boxAt(spot('back', V(0, yS - 0.085, -0.4), back), 0.105, 0.085, 0.020, M.board);
    const helS = spot('helmet', V(0, head.y + 0.070, -0.4), back), hel = boxAt(helS, 0.05, 0.034, 0.012, M.board);
    boxAt(helS, 0.05, 0.026, 0.012, M.radio, [0, 0.036]);
    const che = boxAt(spot('chest', V(0, yS - 0.13, 0.4), front), 0.05, 0.034, 0.012, M.board);
    const own = boxAt(spot('back', V(0, yS - 0.215, -0.16), back), 0.05, 0.034, 0.012, M.board);
    Object.assign(anchors, { mainUnit: { centre: main }, boardHelmet: { centre: hel }, boardChest: { centre: che }, boardBack: { centre: own }, cells: { centre: cel } });
    const at = (b, x, y) => b.clone().add(V(x, y, 0));
    cable([at(main, 0, 0.03), S('collarB', V(0, yS + 0.05, -0.3), back), S('neck', V(0, nk.y - 0.01, -0.3), back), hel], M.cableMain, 'link', [0, 1]);
    cable([at(main, 0.04, 0.03), S('collarB', V(0.10, yS + 0.07, -0.07), up), S('collar', V(0.10, yS + 0.07, 0.05), up), S('chest', V(0.075, yS - 0.05, 0.4), front), che], M.cableMain, 'link', [0, 1]);
    cable([at(main, -0.040, -0.03), S('back', V(-0.040, yW + 0.10, -0.4), back), at(cel, -0.035, 0.012)], M.cableCells, '', [0, 1]);
    cable([at(main, 0, -0.03), at(own, 0, 0.008)], M.cableMain, 'link', [0, 1]);
    cable([S('neck', V(0.045, nk.y - 0.015, -0.3), back), at(hel, 0.02, -0.01)], M.cablePlate, 'piece', [1]);
    cable([S('lowF', V(-0.035, yW - 0.07, 0.4), front), S('chest', V(-0.035, yW + 0.08, 0.4), front), at(che, -0.018, -0.01)], M.cablePlate, 'piece', [1]);
    cable([S('lowB', V(0.0, yW - 0.06, -0.4), back), at(cel, 0, 0.004), S('back', V(0.0, yW + 0.09, -0.4), back), at(own, 0, -0.010)], M.cablePlate, 'piece', [1]);
    for (const sd of ['L', 'R']) {
      const k = sd === 'L' ? 1 : -1, out = V(k, 0, 0), hindArm = V(k * 0.6, 0, -0.8);
      const sh = J('upperarm01.' + sd), el = J('lowerarm01.' + sd), wr = J('wrist.' + sd), hip = J('upperleg01.' + sd), kn = J('lowerleg01.' + sd), an = J('foot.' + sd);
      const on = (a, b, t, x, z) => a.clone().lerp(b, t).add(V(k * x, 0, z));
      // the board of the arm is in the forearm, the radio of the hand beside it
      const foS = spot('fore' + sd, on(el, wr, 0.52, 0.3, 0), out), fo = boxAt(foS, 0.034, 0.046, 0.012, M.board);
      const ra = boxAt(spot('fore' + sd, on(el, wr, 0.80, 0.3, 0), out), 0.032, 0.034, 0.012, M.radio);
      cable([fo, ra], M.cableRadio, '', [], 0.0042);
      const upperArm = ['shoulder' + sd, 'upper' + sd];
      cable([at(main, k * 0.045, 0), S('back', V(k * 0.12, yS - 0.04, -0.4), back), S('shoulder' + sd, sh.clone().add(V(k * 0.06, -0.01, -0.3)), hindArm), S('upper' + sd, on(sh, el, 0.62, 0.08, -0.3), hindArm, 0.016),
        S('elbow' + sd, on(el, wr, 0, 0.10, -0.25), hindArm, 0.014), S('fore' + sd, on(el, wr, 0.28, 0.25, -0.12), V(k * 0.9, 0, -0.4)), fo], M.cableMain, 'link', [0, 1]);
      cable([S('upper' + sd, on(sh, el, 0.60, 0.3, 0.05), out), S('elbow' + sd, on(el, wr, 0.02, 0.3, 0.03), out, 0.016) , S('fore' + sd, on(el, wr, 0.30, 0.3, 0.03), out), fo], M.cablePlate, 'piece', [1]);
      cable([S('hand' + sd, wr.clone().add(wr.clone().sub(el).normalize().multiplyScalar(0.055)), null, 0.006), S('fore' + sd, on(el, wr, 0.92, 0.2, 0.10), V(k * 0.7, 0, 0.6), 0.008), S('fore' + sd, on(el, wr, 0.72, 0.2, 0.10), V(k * 0.7, 0, 0.6), 0.008), fo], M.cablePlate, 'piece', [1]);
      // the board of the leg is in the shin
      const shi = boxAt(spot('shin' + sd, on(kn, an, 0.42, 0.3, 0), out), 0.036, 0.05, 0.012, M.board);
      anchors['boardArm' + sd] = { centre: fo }; anchors['radio' + sd] = { centre: ra }; anchors['boardLeg' + sd] = { centre: shi };
      cable([at(main, k * 0.045, -0.025), S('back', V(k * 0.095, yW + 0.10, -0.4), back), S('back', V(k * 0.105, yW + 0.04, -0.4), back, 0.030), S('lowB', V(k * 0.115, yW - 0.07, -0.4), back), S('lowB', V(k * 0.13, hip.y, -0.4), V(k * 0.5, 0, -0.85)),
        S('thigh' + sd, on(hip, kn, 0.30, 0.25, -0.20), V(k * 0.8, 0, -0.6)), S('thigh' + sd, on(hip, kn, 0.80, 0.3, -0.10), V(k * 0.9, 0, -0.4)), S('knee' + sd, on(kn, an, 0, 0.3, -0.05), out, 0.016), S('shin' + sd, on(kn, an, 0.25, 0.3, -0.05), out), shi], M.cableMain, 'link', [0, 1]);
      cable([S('thigh' + sd, on(hip, kn, 0.72, 0.3, 0.05), V(k * 0.95, 0, 0.3)), S('knee' + sd, on(kn, an, 0, 0.3, 0.06), V(k * 0.85, 0, 0.5), 0.016), S('shin' + sd, on(kn, an, 0.26, 0.3, 0.06), V(k * 0.9, 0, 0.4)), at(shi, 0, 0.012)], M.cablePlate, 'piece', [1]);
      cable([S('instep' + sd, an.clone().add(V(k * 0.12, -0.03, 0.05)), null, 0.006), S('shin' + sd, on(kn, an, 0.88, 0.3, 0.02), out, 0.010), at(shi, 0, -0.012)], M.cablePlate, 'piece', [1]);
    }
    console.log('LINKS ' + count.link + ', cables of the pieces ' + count.piece);
    }
  }
  g.userData.anchors = anchors;
  return g;
}

export async function render(opts) {
  const W = opts.width, Hh = opts.height;
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(opts.dpr || 1);
  renderer.setSize(W, Hh);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  document.getElementById('stage').appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(opts.background || 0xffffff);
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.55;

  const M = {
    suit: new THREE.MeshStandardMaterial({ color: 0x77818f, roughness: 0.92, metalness: 0 }),
    skin: new THREE.MeshStandardMaterial({ color: 0xc4cad2, roughness: 0.9, metalness: 0 }),
    shoe: new THREE.MeshStandardMaterial({ color: 0x4b535f, roughness: 0.85, metalness: 0, side: THREE.DoubleSide }),
    pieces: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, metalness: 0 }),
    plate: new THREE.MeshStandardMaterial({ color: 0x2a2f37, roughness: 0.78, metalness: 0, side: THREE.DoubleSide }),
    leather: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0, side: THREE.DoubleSide }),
    boot: new THREE.MeshStandardMaterial({ color: 0x1b1e23, roughness: 0.8, metalness: 0, side: THREE.DoubleSide }),
    styled: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.62, metalness: 0.05, side: THREE.DoubleSide }),
    plate2: new THREE.MeshStandardMaterial({ color: 0x4d5866, roughness: 0.78, metalness: 0, side: THREE.DoubleSide }),
    passive: new THREE.MeshStandardMaterial({ color: 0x8e99a8, roughness: 0.8, metalness: 0, side: THREE.DoubleSide }),
    board: new THREE.MeshStandardMaterial({ color: 0x2fa84f, roughness: 0.6, metalness: 0 }),
    cells: new THREE.MeshStandardMaterial({ color: 0xb23a48, roughness: 0.6, metalness: 0 }),
    plug: new THREE.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.5, metalness: 0 }),
    cableMain: new THREE.MeshStandardMaterial({ color: 0xff8a1f, roughness: 0.5, metalness: 0 }),
    cablePlate: new THREE.MeshStandardMaterial({ color: 0xffd61f, roughness: 0.5, metalness: 0 }),
    belt: new THREE.MeshStandardMaterial({ color: 0x15171a, roughness: 0.7, metalness: 0, side: THREE.DoubleSide }),
    radio: new THREE.MeshStandardMaterial({ color: 0x2f6fd8, roughness: 0.6, metalness: 0 }),
    cableRadio: new THREE.MeshStandardMaterial({ color: 0x2f6fd8, roughness: 0.5, metalness: 0 }),
    cableCells: new THREE.MeshStandardMaterial({ color: 0xe0453a, roughness: 0.5, metalness: 0 }),
    reach: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, metalness: 0, side: THREE.DoubleSide }),
    sensorDark: new THREE.MeshStandardMaterial({ color: 0x0d1830, roughness: 0.4, metalness: 0 }),
    sensor: new THREE.MeshStandardMaterial({ color: 0x2f7bff, roughness: 0.35, metalness: 0, emissive: 0x0b2a6b, emissiveIntensity: 0.6 }),
  };

  const H = await loadHuman(opts.model || '/data/body.json');
  const ready = {};
  if (opts.debug) {
    for (const b of ['head', 'neck01', 'spine01', 'spine02', 'spine03', 'spine04', 'spine05', 'root', 'upperarm01.L', 'lowerarm01.L', 'wrist.L', 'upperleg01.L', 'lowerleg01.L', 'foot.L'])
      console.log(b, H.joint(b).toArray().map((x) => x.toFixed(3)).join(' '));
  }
  const figs = [];
  const built = {};
  for (const f of opts.figures) {
    // two views of the same figure are built once
    const key0 = JSON.stringify({ ...f, x: 0, z: 0, turn: 0 });
    const g0 = built[key0] = built[key0] || await buildFigure(H, poses(f.pose, ready), M, f);
    const g = figs.some((q) => q === g0) ? g0.clone() : g0;
    g.userData = g0.userData;
    g.position.set(f.x, f.y || 0, f.z || 0);
    g.rotation.y = rad(f.turn);
    scene.add(g);
    figs.push(g);
  }

  const ground = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({ opacity: 0.16 }));
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  scene.add(ground);

  const key = new THREE.DirectionalLight(0xffffff, 2.4);
  key.position.set(-1.6, 7.5, 3.6);
  key.target.position.set(0, 0.9, 0);
  key.castShadow = true;
  key.shadow.mapSize.set(4096, 4096);
  const sc = key.shadow.camera;
  sc.left = -2.6; sc.right = 2.6; sc.top = 2.6; sc.bottom = -2.0; sc.near = 0.5; sc.far = 16;
  key.shadow.radius = 10; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.012;
  scene.add(key, key.target);
  const fill = new THREE.DirectionalLight(0xdfe8ff, 0.7);
  fill.position.set(3.5, 2.0, 3.0);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0xffffff, 0.9);
  rim.position.set(1.0, 3.0, -4.0);
  scene.add(rim);

  const cam = new THREE.PerspectiveCamera(opts.fov, W / Hh, 0.1, 50);
  cam.position.set(...opts.camera);
  cam.lookAt(...opts.look);
  scene.updateMatrixWorld(true);
  renderer.render(scene, cam);

  if (opts.count) {
    const red = new THREE.MeshBasicMaterial({ color: 0xff0000, side: THREE.DoubleSide }), green = new THREE.MeshBasicMaterial({ color: 0x00ff00, side: THREE.DoubleSide }), blue = new THREE.MeshBasicMaterial({ color: 0x0000ff, side: THREE.DoubleSide });
    const size = 512, rt = new THREE.WebGLRenderTarget(size, size);
    const buf = new Uint8Array(size * size * 4);
    const oc = new THREE.OrthographicCamera(-1.05, 1.05, 1.05, -1.05, 0.1, 20);
    const res = [];
    const tm = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping;
    for (const g of figs) {
      const sc2 = new THREE.Scene(); sc2.background = new THREE.Color(0x000000);
      const copy = new THREE.Group();
      g.children.forEach((m) => { if (m.userData.overlay) return; const c2 = new THREE.Mesh(m.geometry, m.userData.passive ? blue : m.userData.isPlate ? red : green); c2.position.copy(m.position); copy.add(c2); });
      sc2.add(copy);
      const shares = [], withS = [];
      for (let k = 0; k < 36; k++) {
        const az = (k / 36) * 2 * Math.PI;
        oc.position.set(6 * Math.sin(az), 0.9, 6 * Math.cos(az)); oc.lookAt(0, 0.9, 0); oc.updateMatrixWorld();
        renderer.setRenderTarget(rt); renderer.render(sc2, oc);
        renderer.readRenderTargetPixels(rt, 0, 0, size, size, buf);
        let r = 0, gr = 0, bl = 0;
        for (let i = 0; i < buf.length; i += 4) { if (buf[i] > 128) r++; else if (buf[i + 1] > 128) gr++; else if (buf[i + 2] > 128) bl++; }
        shares.push((r + bl) / (r + bl + gr)); withS.push(r / (r + bl + gr));
      }
      renderer.setRenderTarget(null);
      res.push({ mean: shares.reduce((a, b) => a + b, 0) / shares.length, min: Math.min(...shares), max: Math.max(...shares), plates: g.children.filter((m) => m.userData.isPiece).length,
        withSensors: withS.reduce((a, b) => a + b, 0) / withS.length, withMin: Math.min(...withS), withMax: Math.max(...withS), passive: g.children.filter((m) => m.userData.isPiece && m.userData.passive).length });
    }
    console.log('COVER ' + JSON.stringify(res));
    renderer.toneMapping = tm;
    renderer.render(scene, cam);
  }

  const px = (p, g) => {
    const q = p.clone().applyMatrix4(g.matrixWorld).project(cam);
    return [(q.x * 0.5 + 0.5) * W, (-q.y * 0.5 + 0.5) * Hh];
  };
  return figs.map((g) => {
    const o = { base: px(V(0, 0, 0), g) };
    for (const [name, a] of Object.entries(g.userData.anchors)) {
      o[name] = px(a.centre, g);
      // the point of the plate nearest to the viewer's right and left, for the leaders
      if (a.outer) {
        let lo = [Infinity, 0], hi = [-Infinity, 0];
        const p = new THREE.Vector3();
        for (let i = 0; i < a.outer.length; i += 3) {
          const q = px(p.fromArray(a.outer, i), g);
          if (Math.abs(q[1] - o[name][1]) > 10) continue; // at the height of the plate's middle
          if (q[0] < lo[0]) lo = q;
          if (q[0] > hi[0]) hi = q;
        }
        o[name + '_left'] = lo; o[name + '_right'] = hi;
      }
    }
    return o;
  });
}
