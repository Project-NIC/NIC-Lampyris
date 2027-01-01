// A human body from MakeHuman's base mesh, posed by its skeleton and cut into the pieces that move
// together; the plates of the armour are cut out of its surface and lifted off it.
import * as THREE from 'three';

const SCALE = 0.1056; // the mesh is in decimetres and 1.67 m tall; this makes 1.76 m

// which piece of the body a bone moves
export function pieceOf(bone) {
  const side = bone.endsWith('.L') ? 'L' : bone.endsWith('.R') ? 'R' : '';
  const b = bone.replace(/\.[LR]$/, '');
  if (/^(upperarm)/.test(b)) return 'upperarm' + side;
  if (/^(lowerarm)/.test(b)) return 'forearm' + side;
  if (/^(wrist|metacarpal|finger)/.test(b)) return 'hand' + side;
  if (/^(upperleg)/.test(b)) return 'thigh' + side;
  if (/^(lowerleg)/.test(b)) return 'shin' + side;
  if (/^(foot|toe)/.test(b)) return 'foot' + side;
  if (/^(shoulder|clavicle)/.test(b)) return 'shoulder' + side;
  if (/^(spine01|spine02|spine03|breast)/.test(b)) return 'chest';
  if (/^(spine04|spine05)/.test(b)) return 'belly';
  if (/^(root|pelvis)/.test(b)) return 'hips';
  if (/^(neck)/.test(b)) return 'neck';
  return 'head';
}

export async function loadHuman(url) {
  const m = await (await fetch(url)).json();
  const n = m.vertices.length / 3;
  const rest = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) rest[i] = m.vertices[i] * SCALE;

  // faces: three.js JSON 3, a bit mask before every face
  const F = m.faces, nUv = m.uvs.length;
  const mats = m.materials.map((x) => x.DbgName);
  const tris = { body: [], eyes: [] };
  for (let i = 0; i < F.length;) {
    const type = F[i++];
    const nV = type & 1 ? 4 : 3;
    const v = F.slice(i, i + nV); i += nV;
    let mat = -1;
    if (type & 2) mat = F[i++];
    if (type & 4) i += nUv;
    if (type & 8) i += nUv * nV;
    if (type & 16) i += 1;
    if (type & 32) i += nV;
    if (type & 64) i += 1;
    if (type & 128) i += nV;
    const name = mats[mat] || '';
    const to = name === 'body' ? tris.body : /^helper-[lr]-eye$/.test(name) ? tris.eyes : null;
    if (!to) continue;
    to.push(v[0], v[1], v[2]);
    if (nV === 4) to.push(v[0], v[2], v[3]);
  }

  // the skeleton: every bone X is two nodes, X____head at its joint and X at its end
  const nodes = m.bones.map((b) => ({ name: b.name, parent: b.parent, pos: b.pos.map((x) => x * SCALE) }));
  const index = {};
  nodes.forEach((b, i) => { index[b.name] = i; });
  // a joint is the middle of a small cube of the mesh's own points, so it follows any change of the body
  const J = m.metadata.joint_pos_idxs;
  const restPos = nodes.map((b) => {
    const ids = J[b.name.endsWith('____head') ? b.name : b.name + '____tail'];
    const c = new THREE.Vector3();
    for (const v of ids) c.add(new THREE.Vector3().fromArray(rest, v * 3));
    return c.multiplyScalar(1 / ids.length);
  });
  nodes.forEach((b, i) => {
    const p = restPos[i].clone();
    if (b.parent >= 0) p.sub(restPos[b.parent]);
    b.pos = p.toArray();
  });
  const joint = (bone) => restPos[index[bone + '____head']].clone();

  const K = m.influencesPerVertex;
  const skinI = new Uint16Array(n * 4), skinW = new Float32Array(n * 4);
  for (let v = 0; v < n; v++) {
    let s = 0;
    for (let k = 0; k < K; k++) { skinI[v * 4 + k] = m.skinIndices[v * K + k]; skinW[v * 4 + k] = m.skinWeights[v * K + k]; s += skinW[v * 4 + k]; }
    if (s > 0) for (let k = 0; k < K; k++) skinW[v * 4 + k] /= s;
  }

  // the piece every vertex belongs to, and its weight in every piece
  const nodePiece = nodes.map((b) => pieceOf(b.name.replace('____head', '')));
  const piece = new Array(n);
  const pieceWeight = (v, set) => {
    let s = 0;
    for (let k = 0; k < 4; k++) if (set.has(nodePiece[skinI[v * 4 + k]])) s += skinW[v * 4 + k];
    return s;
  };
  for (let v = 0; v < n; v++) {
    const acc = {};
    for (let k = 0; k < 4; k++) { const p = nodePiece[skinI[v * 4 + k]]; acc[p] = (acc[p] || 0) + skinW[v * 4 + k]; }
    piece[v] = Object.keys(acc).sort((a, b) => acc[b] - acc[a])[0];
  }
  return { n, rest, tris, nodes, index, restPos, joint, skinI, skinW, piece, pieceWeight };
}

// pose: { boneName: THREE.Quaternion }, in the frame of the parent, whose axes at rest are the world's
export function poseHuman(H, pose) {
  const N = H.nodes.length;
  const world = new Array(N), skin = new Array(N);
  const T = new THREE.Matrix4(), R = new THREE.Matrix4();
  for (let i = 0; i < N; i++) {
    const b = H.nodes[i];
    const local = new THREE.Matrix4().makeTranslation(b.pos[0], b.pos[1], b.pos[2]);
    if (b.name.endsWith('____head')) {
      const q = pose[b.name.replace('____head', '')];
      if (q) local.multiply(R.makeRotationFromQuaternion(q));
    }
    world[i] = b.parent >= 0 ? new THREE.Matrix4().multiplyMatrices(world[b.parent], local) : local;
    const p = H.restPos[i];
    skin[i] = new THREE.Matrix4().multiplyMatrices(world[i], T.makeTranslation(-p.x, -p.y, -p.z));
  }
  const pos = new Float32Array(H.n * 3);
  const v = new THREE.Vector3(), a = new THREE.Vector3();
  for (let i = 0; i < H.n; i++) {
    v.set(0, 0, 0);
    for (let k = 0; k < 4; k++) {
      const w = H.skinW[i * 4 + k];
      if (!w) continue;
      a.fromArray(H.rest, i * 3).applyMatrix4(skin[H.skinI[i * 4 + k]]);
      v.addScaledVector(a, w);
    }
    v.toArray(pos, i * 3);
  }
  // stand it on the ground
  let ymin = Infinity;
  for (const t of H.tris.body) ymin = Math.min(ymin, pos[t * 3 + 1]);
  for (let i = 0; i < H.n; i++) pos[i * 3 + 1] -= ymin;
  const lift = new THREE.Matrix4().makeTranslation(0, -ymin, 0);
  const jointNow = (bone) => new THREE.Vector3().setFromMatrixPosition(new THREE.Matrix4().multiplyMatrices(lift, world[H.index[bone + '____head']]));
  const frameNow = (bone) => new THREE.Matrix4().multiplyMatrices(lift, world[H.index[bone + '____head']]);
  // how a rigid thing fixed to a bone at rest gets to where the bone is now
  const rigid = (bone) => { const i = H.index[bone + '____head']; return new THREE.Matrix4().multiplyMatrices(lift, skin[i]); };
  return { pos, jointNow, frameNow, rigid };
}

export function vertexNormals(pos, tris, n) {
  const nor = new Float32Array(n * 3);
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let t = 0; t < tris.length; t += 3) {
    a.fromArray(pos, tris[t] * 3); b.fromArray(pos, tris[t + 1] * 3); c.fromArray(pos, tris[t + 2] * 3);
    b.sub(a); c.sub(a); b.cross(c);
    for (let k = 0; k < 3; k++) { nor[tris[t + k] * 3] += b.x; nor[tris[t + k] * 3 + 1] += b.y; nor[tris[t + k] * 3 + 2] += b.z; }
  }
  for (let i = 0; i < n; i++) {
    const l = Math.hypot(nor[i * 3], nor[i * 3 + 1], nor[i * 3 + 2]) || 1;
    nor[i * 3] /= l; nor[i * 3 + 1] /= l; nor[i * 3 + 2] /= l;
  }
  return nor;
}

export function meshOf(pos, nor, tris) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  g.setIndex(Array.from(tris));
  return g;
}

// A plate: the part of the body's surface where field(rest point, vertex) > 0, lifted off the skin.
// field is in metres from the rim; the rim is rounded over `band`.
export function plate(H, posed, nor, field, o) {
  const gap = o.gap, thick = o.thick, band = o.band || thick, levels = o.levels || 2;
  // working vertices: rest point, posed point, normal, the vertex's weights are kept by reference
  const R = [], P = [], Nn = [], Fv = [], src = [];
  const add = (r, p, nn, s) => { R.push(r); P.push(p); Nn.push(nn); src.push(s); Fv.push(field(r, s)); return R.length - 1; };
  const map = new Map();
  const base = (v) => {
    if (!map.has(v)) map.set(v, add(new THREE.Vector3().fromArray(H.rest, v * 3), new THREE.Vector3().fromArray(posed, v * 3), new THREE.Vector3().fromArray(nor, v * 3), [[v, 1]]));
    return map.get(v);
  };
  let tris = [];
  const near = 0.035;
  for (let t = 0; t < H.tris.body.length; t += 3) {
    const a = base(H.tris.body[t]), b = base(H.tris.body[t + 1]), c = base(H.tris.body[t + 2]);
    if (Math.max(Fv[a], Fv[b], Fv[c]) > -near) tris.push(a, b, c);
  }
  // finer triangles, so that the rim comes out round
  for (let l = 0; l < levels; l++) {
    const mid = new Map();
    const m = (a, b) => {
      const key = a < b ? a * 4194304 + b : b * 4194304 + a;
      if (!mid.has(key)) {
        const s = [...src[a].map(([v, w]) => [v, w / 2]), ...src[b].map(([v, w]) => [v, w / 2])];
        mid.set(key, add(R[a].clone().add(R[b]).multiplyScalar(0.5), P[a].clone().add(P[b]).multiplyScalar(0.5), Nn[a].clone().add(Nn[b]).normalize(), s));
      }
      return mid.get(key);
    };
    const out = [];
    for (let t = 0; t < tris.length; t += 3) {
      const a = tris[t], b = tris[t + 1], c = tris[t + 2];
      const ab = m(a, b), bc = m(b, c), ca = m(c, a);
      out.push(a, ab, ca, ab, b, bc, ca, bc, c, ab, bc, ca);
    }
    tris = out;
  }
  // cut along field = 0
  const cutCache = new Map();
  const cut = (a, b) => {
    const key = a < b ? a * 4194304 + b : b * 4194304 + a;
    if (!cutCache.has(key)) {
      const t = Fv[a] / (Fv[a] - Fv[b]);
      R.push(R[a].clone().lerp(R[b], t)); P.push(P[a].clone().lerp(P[b], t)); Nn.push(Nn[a].clone().lerp(Nn[b], t).normalize());
      src.push(null); Fv.push(0);
      cutCache.set(key, R.length - 1);
    }
    return cutCache.get(key);
  };
  const keep = [];
  for (let t = 0; t < tris.length; t += 3) {
    const v = [tris[t], tris[t + 1], tris[t + 2]];
    const inside = v.map((x) => Fv[x] > 0);
    const cnt = inside[0] + inside[1] + inside[2];
    if (cnt === 3) keep.push(...v);
    else if (cnt === 1) {
      const k = inside.indexOf(true);
      const a = v[k], b = v[(k + 1) % 3], c = v[(k + 2) % 3];
      keep.push(a, cut(a, b), cut(a, c));
    } else if (cnt === 2) {
      const k = inside.indexOf(false);
      const a = v[k], b = v[(k + 1) % 3], c = v[(k + 2) % 3];
      const ab = cut(a, b), ac = cut(a, c);
      keep.push(ab, b, c, ab, c, ac);
    }
  }
  // lift: the outer side, and a wall down to the skin along the rim
  const used = new Map();
  const pos = [], idx = [];
  const outer = (i) => {
    if (!used.has(i)) {
      const k = Math.min(1, Math.max(0, Fv[i]) / band);
      const h = gap + thick * Math.sqrt(1 - (1 - k) * (1 - k));
      const p = P[i].clone().addScaledVector(Nn[i], h);
      used.set(i, pos.length / 3); pos.push(p.x, p.y, p.z);
    }
    return used.get(i);
  };
  for (const i of keep) idx.push(outer(i));
  const nOuter = pos.length / 3;
  // the wall under the rim
  const edges = new Map();
  for (let t = 0; t < keep.length; t += 3)
    for (let k = 0; k < 3; k++) {
      const a = keep[t + k], b = keep[t + (k + 1) % 3];
      if (Fv[a] === 0 && Fv[b] === 0) {
        const key = a < b ? a + '_' + b : b + '_' + a;
        edges.set(key, edges.has(key) ? null : [a, b]);
      }
    }
  for (const e of edges.values()) {
    if (!e) continue;
    const [a, b] = e;
    const base0 = pos.length / 3;
    for (const i of [a, b]) {
      const top = P[i].clone().addScaledVector(Nn[i], gap), bot = P[i].clone().addScaledVector(Nn[i], -0.002);
      pos.push(top.x, top.y, top.z, bot.x, bot.y, bot.z);
    }
    idx.push(base0, base0 + 1, base0 + 3, base0, base0 + 3, base0 + 2);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  // the middle of the plate's outer side, for a label
  const c = new THREE.Vector3();
  for (let i = 0; i < nOuter; i++) c.add(new THREE.Vector3().fromArray(pos, i * 3));
  c.multiplyScalar(1 / Math.max(1, nOuter));
  g.userData = { centre: c, outer: pos.slice(0, nOuter * 3) };
  return g;
}

// smooth minimum, so that corners come out round
export function smin(k, ...v) {
  let s = 0;
  for (const x of v) s += Math.exp(-x / k);
  return -k * Math.log(s);
}
