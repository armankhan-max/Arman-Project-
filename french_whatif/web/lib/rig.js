// Characters built from shapes: sphere head with drawn face, capsule limbs with real elbows/knees/finger joints.
import * as THREE from 'three';
import { toon, inked, capsule, ball, lathe, rbox, outlineMat, roundedBoxGeo } from './toon.js';
import { Face } from './face.js';

const D2R = Math.PI / 180;
const GLOVE = '#f7f4f8';

// ---------- poses (degrees) ----------
// arm: [fwd, out, twist, elbow, wrist] ; leg: [fwd, out, knee] ; hand curl 0..1, 'point'
export const POSES = {
  idle:      { armL: [4, 9, 0, 12, 0], armR: [4, 9, 0, 12, 0] },
  relaxed:   { armL: [-4, 7, 0, 18, 0], armR: [8, 8, 0, 22, 0], side: 2 },
  hips:      { armL: [-25, 38, -70, 100, 10], armR: [-25, 38, -70, 100, 10], handL: 0.7, handR: 0.7 },
  crossed:   { armL: [58, -26, 0, 122, 0], armR: [52, -22, 0, 128, 0], handL: 0.6, handR: 0.6 },
  pointR:    { armL: [4, 9, 0, 12, 0], armR: [82, 8, 0, 4, 0], handR: 'point' },
  pointUpR:  { armL: [4, 9, 0, 12, 0], armR: [40, 10, 0, 120, 0], handR: 'point' },
  waveR:     { armL: [4, 9, 0, 12, 0], armR: [20, 110, 0, 70, 0], handR: 0 },
  raiseR:    { armL: [4, 9, 0, 12, 0], armR: [168, 8, 0, 8, 0], handR: 0, side: -4 },
  shrug:     { armL: [28, 30, -60, 95, -20], armR: [28, 30, -60, 95, -20], head: [0, 0, 8], handL: 0, handR: 0 },
  facepalm:  { armL: [4, 9, 0, 12, 0], armR: [112, -16, 0, 146, 0], head: [16, 0, 0], handR: 0.2 },
  think:     { armL: [50, -24, 0, 110, 0], armR: [70, -18, 0, 148, 0], handR: 0.7, handL: 0.5, head: [-6, 0, 8] },
  phone:     { armL: [4, 9, 0, 12, 0], armR: [58, -10, 0, 110, -10], handR: 0.55, head: [22, 0, 0] },
  phone2:    { armL: [56, -14, 0, 104, -10], armR: [58, -12, 0, 108, -10], handL: 0.55, handR: 0.55, head: [22, 0, 0] },
  hold2:     { armL: [46, -10, 0, 56, 0], armR: [46, -10, 0, 56, 0], handL: 0.45, handR: 0.45 },
  holdChest: { armL: [40, -18, 0, 100, 0], armR: [40, -18, 0, 100, 0], handL: 0.5, handR: 0.5 },
  cheer:     { armL: [10, 150, 0, 20, 0], armR: [10, 150, 0, 20, 0], handL: 1, handR: 1, head: [-10, 0, 0] },
  cheeks:    { armL: [96, -8, 0, 152, 0], armR: [96, -8, 0, 152, 0], handL: 0, handR: 0 },
  typing:    { armL: [52, 4, 0, 66, 10], armR: [52, 4, 0, 66, 10], handL: 0.3, handR: 0.3, head: [14, 0, 0] },
  presentR:  { armL: [4, 9, 0, 12, 0], armR: [44, 42, -50, 30, 0], handR: 0 },
  stopR:     { armL: [4, 9, 0, 12, 0], armR: [80, 4, 0, 30, -60], handR: 0 },
  grab2:     { armL: [70, -6, 0, 20, 0], armR: [70, -6, 0, 20, 0], handL: 0.5, handR: 0.5, lean: 10 },
  hug:       { armL: [78, -42, 0, 72, 0], armR: [78, -42, 0, 72, 0], handL: 0.3, handR: 0.3 },
  climb:     { armL: [170, -6, 0, 30, 0], armR: [160, -6, 0, 50, 0], handL: 1, handR: 1, legL: [40, 4, 70], legR: [12, 4, 40] },
  sit:       { legL: [88, 4, 92], legR: [88, 4, 92], armL: [26, 6, 0, 52, 0], armR: [26, 6, 0, 52, 0], hipDrop: 1 },
  sitDesk:   { legL: [88, 4, 92], legR: [88, 4, 92], armL: [44, 2, 0, 66, 0], armR: [44, 2, 0, 66, 0], hipDrop: 1, lean: 8 },
  sitSlump:  { legL: [80, 10, 70], legR: [84, 6, 80], armL: [16, 10, 0, 40, 0], armR: [16, 10, 0, 40, 0], hipDrop: 1, lean: 18, head: [14, 0, 0] },
  sitKnees:  { legL: [118, 6, 128], legR: [118, 6, 128], armL: [56, -8, 0, 70, 0], armR: [56, -8, 0, 70, 0], hipDrop: 1, lean: 14, head: [8, 0, 0] },
  sitHand:   { legL: [88, 4, 92], legR: [88, 4, 92], armL: [26, 6, 0, 52, 0], armR: [168, 8, 0, 8, 0], handR: 0, hipDrop: 1 },
  bed:       { armL: [-10, 14, 0, 10, 0], armR: [150, 30, 0, 40, 0], legL: [0, 4, 0], legR: [0, 4, 0], head: [0, 0, 0] },
  lookDown:  { armL: [10, 6, 0, 30, 0], armR: [10, 6, 0, 30, 0], head: [32, 0, 0] },
  armsUp:    { armL: [8, 120, 0, 40, 0], armR: [8, 120, 0, 40, 0], handL: 0, handR: 0 },
  scold:     { armL: [-25, 38, -70, 100, 10], armR: [80, 10, 0, 40, 0], handL: 0.7, handR: 'point', lean: 6 },
  holdR:     { armL: [4, 9, 0, 12, 0], armR: [42, -6, 0, 70, 0], handR: 0.5 },
  holdUpR:   { armL: [4, 9, 0, 12, 0], armR: [86, 6, 0, 46, 0], handR: 0.45 },
  bow:       { lean: 30, head: [12, 0, 0], armL: [6, 4, 0, 6, 0], armR: [6, 4, 0, 6, 0] },
  writeBoard:{ armL: [4, 9, 0, 12, 0], armR: [118, 14, 0, 40, 0], handR: 0.6 },
  sneak:     { lean: 14, armL: [30, 20, 0, 80, 0], armR: [30, 20, 0, 80, 0], legL: [20, 4, 30], legR: [-8, 4, 10], hipDrop: 0.15 },
  crawl:     { lean: 78, armL: [96, 4, 0, 6, 0], armR: [96, 4, 0, 6, 0], legL: [96, 6, 100], legR: [96, 6, 100], hipDrop: 0.62, head: [-50, 0, 0], handL: 0.1, handR: 0.1 },
  dizzy:     { armL: [20, 40, 0, 20, 0], armR: [10, 50, 0, 30, 0], side: 6, head: [0, 0, 14] },
};

function lerp(a, b, t) { return a + (b - a) * t; }
function poseVal(p, k, i, def) { const v = p[k]; if (v === undefined) return def; return Array.isArray(v) ? (v[i] ?? def) : v; }

export function blendPose(a, b, t) {
  if (!b || t <= 0) return a; if (t >= 1) return b;
  const out = {};
  const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
  const DEF = { armL: [4, 9, 0, 12, 0], armR: [4, 9, 0, 12, 0], legL: [0, 4, 0], legR: [0, 4, 0], head: [0, 0, 0], handL: 0.25, handR: 0.25, lean: 0, side: 0, twist: 0, hipDrop: 0 };
  for (const k of keys) {
    const va = a[k] ?? DEF[k], vb = b[k] ?? DEF[k];
    if (Array.isArray(va) || Array.isArray(vb)) {
      const A = va ?? DEF[k], B = vb ?? DEF[k];
      out[k] = A.map((x, i) => lerp(x, B[i] ?? x, t));
    } else if (typeof va === 'number' && typeof vb === 'number') out[k] = lerp(va, vb, t);
    else out[k] = t < 0.5 ? va : vb;
  }
  return out;
}

// ---------- hand ----------
function makeHand(side, s, nails) {
  const g = new THREE.Group();
  const palm = ball(0.055 * s, GLOVE, 0.8, 20);
  palm.scale.set(0.75, 1.0, 1.05);
  palm.position.y = -0.045 * s;
  g.add(palm);
  const fingers = [];
  const fz = [0.035, 0.0, -0.035];
  for (let i = 0; i < 3; i++) {
    const base = new THREE.Group();
    base.position.set(0, -0.085 * s, fz[i] * s);
    const seg1 = capsule(0.019 * s, 0.035 * s, GLOVE, 0.75, 10);
    seg1.position.y = -0.02 * s; base.add(seg1);
    const j2 = new THREE.Group(); j2.position.y = -0.045 * s; base.add(j2);
    const seg2 = capsule(0.018 * s, 0.03 * s, GLOVE, 0.75, 10);
    seg2.position.y = -0.018 * s; j2.add(seg2);
    if (nails) { const n = new THREE.Mesh(new THREE.SphereGeometry(0.012 * s, 8, 6), toon('#d0203a')); n.position.set(-side * 0.008 * s, -0.04 * s, 0); j2.add(n); }
    g.add(base);
    fingers.push([base, j2]);
  }
  const thumb = new THREE.Group();
  thumb.position.set(-side * 0.01 * s, -0.035 * s, 0.05 * s);
  const ts = capsule(0.019 * s, 0.035 * s, GLOVE, 0.75, 10);
  ts.position.y = -0.025 * s; thumb.add(ts);
  thumb.rotation.x = 0.6;
  g.add(thumb);
  g.userData = { fingers, thumb, side };
  return g;
}
function setHand(h, curl) {
  const { fingers, thumb, side } = h.userData;
  const point = curl === 'point';
  fingers.forEach(([b, j], i) => {
    let c = point ? (i === 0 ? 0 : 1) : curl;
    b.rotation.z = side * c * 1.5;
    j.rotation.z = side * c * 1.7;
  });
  thumb.rotation.z = side * (point ? 0.9 : (typeof curl === 'number' ? curl : 0.5) * 0.9);
}

// ---------- hair ----------
function hairCap(R, color, theta = 1.2, tiltBack = 0.38, scale = 1.07) {
  const geo = new THREE.SphereGeometry(R * scale, 36, 18, 0, Math.PI * 2, 0, theta);
  const m = inked(geo, toon(color), 0.9);
  m.rotation.x = -tiltBack;
  return m;
}
function hairBack(R, color, scale = 1.06, down = 0.0) {
  const geo = new THREE.SphereGeometry(R * scale, 32, 18, Math.PI * 0.08 + Math.PI, Math.PI * 0.84, 0, Math.PI * (0.62 + down));
  return inked(geo, toon(color), 0.9);
}
function buildHair(style, R, color, extra) {
  const g = new THREE.Group();
  const add = (o, x = 0, y = 0, z = 0) => { o.position.set(x * R, y * R, z * R); g.add(o); return o; };
  switch (style) {
    case 'bun':
      g.add(hairCap(R, color, 1.25, 0.5));
      g.add(hairBack(R, color, 1.06, 0.06));
      add(ball(R * 0.4, color, 0.9), 0, 0.62, -0.72);
      { const f = ball(R * 0.55, color, 0.9); f.scale.set(1.2, 0.42, 0.7); add(f, 0.28, 0.68, 0.45); f.rotation.z = -0.4; }
      break;
    case 'pigtails':
      g.add(hairCap(R, color, 1.3, 0.35));
      g.add(hairBack(R, color, 1.06, 0.1));
      for (const sx of [-1, 1]) {
        const p = ball(R * 0.34, color, 0.9); p.scale.set(0.8, 1.15, 0.8); add(p, sx * 1.02, -0.05, -0.25);
        add(ball(R * 0.12, '#e03048', 0.8), sx * 0.88, 0.25, -0.22);
      }
      { const f = ball(R * 0.6, color, 0.9); f.scale.set(1.4, 0.35, 0.7); add(f, 0, 0.72, 0.42); }
      break;
    case 'spiky':
      g.add(hairCap(R, color, 1.05, 0.25));
      for (let i = 0; i < 9; i++) {
        const a = (i / 9) * Math.PI * 2, rr = i % 2 ? 0.55 : 0.3;
        const c = inked(new THREE.ConeGeometry(R * 0.2, R * 0.55, 8), toon(color), 0.9);
        c.position.set(Math.cos(a) * rr * R, R * 0.95, Math.sin(a) * rr * R - 0.1 * R);
        c.rotation.set(Math.sin(a) * 0.6 - 0.2, 0, -Math.cos(a) * 0.6);
        g.add(c);
      }
      break;
    case 'curly':
      g.add(hairCap(R, color, 1.2, 0.4));
      for (let i = 0; i < 22; i++) {
        const a = (i / 22) * Math.PI * 2, el = (i % 3) * 0.35;
        const x = Math.cos(a) * 1.0, z = Math.sin(a) * 1.0;
        if (z > 0.45 && el < 0.3) continue;
        add(ball(R * 0.26, color, 0.8, 14), x * 0.95, 0.25 + el, z * 0.95 - 0.1);
      }
      break;
    case 'bald':
      for (const sx of [-1, 1]) { const t = ball(R * 0.36, color, 0.8); t.scale.set(0.45, 0.7, 1.1); add(t, sx * 0.9, 0.05, -0.25); }
      break;
    case 'combover':
      g.add(hairCap(R, color, 1.0, 0.45, 1.045));
      { const f = ball(R * 0.6, color, 0.8); f.scale.set(1.5, 0.3, 0.9); add(f, -0.15, 0.86, 0.1); f.rotation.z = 0.3; }
      break;
    case 'whitebun':
      g.add(hairCap(R, color, 1.25, 0.45));
      g.add(hairBack(R, color, 1.05, 0.0));
      add(ball(R * 0.38, color, 0.9), 0, 1.05, -0.2);
      break;
    case 'long':
      g.add(hairCap(R, color, 1.3, 0.4));
      { const b = hairBack(R, color, 1.08, 0.25); g.add(b); }
      { const l = lathe([[0.1, -1.2], [0.75, -0.9], [0.95, -0.2], [0.9, 0.3]].map(([r, y]) => [r * R, y * R]), color, 0.9, 24, 1, 0.7); l.position.z = -0.25 * R; g.add(l); }
      break;
    case 'short':
      g.add(hairCap(R, color, 1.15, 0.3));
      g.add(hairBack(R, color, 1.05, -0.05));
      break;
    case 'none': default: break;
  }
  return g;
}

function glasses(R, color = '#2a1838', round = false) {
  const g = new THREE.Group();
  const mat = toon(color, { ei: 0.6 });
  for (const sx of [-1, 1]) {
    const t = new THREE.Mesh(new THREE.TorusGeometry(R * 0.2, R * 0.025, 6, 28), mat);
    if (!round) t.scale.set(1.15, 0.8, 1);
    t.position.set(sx * R * 0.33, -R * 0.05, R * 1.0);
    t.rotation.y = sx * 0.25;
    g.add(t);
  }
  const br = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.02, R * 0.02, R * 0.22, 6), mat);
  br.rotation.z = Math.PI / 2; br.position.set(0, -R * 0.02, R * 1.04); g.add(br);
  for (const sx of [-1, 1]) {
    const arm = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.015, R * 0.015, R * 0.8, 6), mat);
    arm.rotation.x = Math.PI / 2; arm.position.set(sx * R * 0.55, -R * 0.02, R * 0.55); g.add(arm);
  }
  return g;
}

// ---------- outfits ----------
const OUT = {
  hoodie(c, p, s) {
    const T = p.torsoH;
    const body = lathe([[0.16, -0.08], [0.215, -0.05], [0.225, 0.08], [0.232, 0.22], [0.228, 0.32], [0.2, T * 0.93], [0.13, T * 1.0], [0.07, T * 1.04]].map(([r, y]) => [r * s, y]), c.top, 1, 30, 1, 0.78);
    const hood = inked(new THREE.TorusGeometry(0.1 * s, 0.05 * s, 10, 24, Math.PI * 1.3), toon(c.top));
    hood.position.set(0, T * 0.98, -0.07 * s); hood.rotation.set(Math.PI / 2 + 0.35, 0, -Math.PI * 0.15 + Math.PI * 0.5 * 0);
    hood.rotation.z = Math.PI * 1.15 - Math.PI;
    const pocket = rbox(0.24 * s, 0.1 * s, 0.03 * s, 0.012 * s, c.top, 0.7);
    pocket.position.set(0, 0.07, 0.17 * s);
    const g = new THREE.Group(); g.add(body, hood, pocket);
    for (const sx of [-1, 1]) {
      const st = capsule(0.008 * s, 0.13 * s, c.strings || '#59e0f0', 0.5, 6);
      st.position.set(sx * 0.045 * s, T * 0.82, 0.178 * s); st.rotation.x = -0.12; g.add(st);
    }
    return g;
  },
  blazer(c, p, s) {
    const T = p.torsoH;
    const body = lathe([[0.15, -0.04], [0.185, 0.0], [0.19, 0.12], [0.215, 0.28], [0.22, T * 0.8], [0.19, T * 0.95], [0.11, T * 1.0], [0.06, T * 1.03]].map(([r, y]) => [r * s, y]), c.top, 1, 30, 1, 0.78);
    const g = new THREE.Group(); g.add(body);
    // blouse V
    const sh = new THREE.Shape(); sh.moveTo(-0.075 * s, T * 0.98); sh.lineTo(0.075 * s, T * 0.98); sh.lineTo(0, T * 0.55); sh.closePath();
    const v = new THREE.Mesh(new THREE.ShapeGeometry(sh), toon(c.inner || '#fbfbfb', { ei: 0.35 }));
    v.position.z = 0.152 * s; v.rotation.x = -0.12; g.add(v);
    for (const sx of [-1, 1]) {
      const lap = rbox(0.03 * s, T * 0.42, 0.02 * s, 0.008 * s, c.lapel || c.top, 0.6);
      lap.position.set(sx * 0.05 * s, T * 0.76, 0.156 * s); lap.rotation.set(-0.12, 0, -sx * 0.32); g.add(lap);
    }
    for (let i = 0; i < 2; i++) { const b = ball(0.012 * s, c.button || '#e8c25a', 0.5, 10); b.position.set(0.0, T * (0.42 - i * 0.16), 0.172 * s); g.add(b); }
    if (c.tie) { const t = rbox(0.04 * s, T * 0.45, 0.015 * s, 0.006, c.tie, 0.6); t.position.set(0, T * 0.72, 0.165 * s); t.rotation.x = -0.12; g.add(t); }
    return g;
  },
  vest(c, p, s) {
    const g = OUT.blazer({ ...c, inner: c.shirt, lapel: c.top, button: '#ffffff' }, p, s);
    return g;
  },
  dress(c, p, s) {
    const T = p.torsoH;
    const body = lathe([[0.3, -0.26], [0.28, -0.16], [0.21, 0.0], [0.17, 0.12], [0.17, T * 0.8], [0.15, T * 0.95], [0.09, T * 1.02], [0.05, T * 1.04]].map(([r, y]) => [r * s, y]), c.top, 1, 30, 1, 0.82);
    const g = new THREE.Group(); g.add(body);
    for (let i = 0; i < 3; i++) { const b = ball(0.016 * s, '#ffffff', 0.5, 10); b.position.set(0, T * (0.75 - i * 0.18), 0.14 * s); g.add(b); }
    const col = inked(new THREE.TorusGeometry(0.075 * s, 0.022 * s, 8, 20), toon('#ffffff')); col.rotation.x = Math.PI / 2 - 0.1; col.position.y = T * 1.0; g.add(col);
    return g;
  },
  cardigan(c, p, s) {
    const g = OUT.blazer({ ...c, lapel: c.top, button: '#f4e9d8' }, p, s);
    return g;
  },
};

// ---------- character ----------
export class Char {
  constructor(def) {
    this.def = def;
    const s = def.scale ?? 1;
    const R = def.R ?? 0.3;
    const P = { legLen: (def.legLen ?? 0.6) * s, torsoH: (def.torsoH ?? 0.44) * s, R: R * s };
    this.P = P;
    this.s = s;
    const c = def.colors;
    const root = new THREE.Group(); root.name = def.id;
    const hips = new THREE.Group(); hips.position.y = P.legLen; root.add(hips);
    const spine = new THREE.Group(); hips.add(spine);
    const outfit = OUT[def.outfit || 'hoodie'](c, P, s);
    spine.add(outfit);
    // pelvis / pants top
    if (def.bottom !== 'skirt') {
      const pel = lathe([[0.15, -0.12], [0.195, -0.06], [0.2, 0.04]].map(([r, y]) => [r * s, y * s]), c.pants, 1, 24, 1, 0.8);
      hips.add(pel);
    } else {
      const sk = lathe([[0.23, -0.4], [0.235, -0.3], [0.205, -0.1], [0.185, 0.02]].map(([r, y]) => [r * s, y * s]), c.pants, 1, 28, 1, 0.82);
      hips.add(sk);
    }
    const neck = new THREE.Group(); neck.position.y = P.torsoH; spine.add(neck);
    const head = new THREE.Group(); head.position.y = P.R * 0.92; neck.add(head);
    const headBall = inked(new THREE.SphereGeometry(P.R, 40, 30), toon(c.skin || '#fbf7f4', { ei: 0.5 }), 1.25);
    head.add(headBall);
    this.face = new Face({ ...(def.face || {}), skin: c.skin || '#fbf7f4' });
    const fm = this.face.mesh(P.R); head.add(fm);
    if (def.hair) head.add(buildHair(def.hair, P.R, c.hair || '#3b2418'));
    if (def.glasses) { this.glasses = glasses(P.R, def.glasses === true ? '#2a1838' : def.glasses, def.roundGlasses); head.add(this.glasses); }
    if (def.earrings) for (const sx of [-1, 1]) { const e = ball(P.R * 0.07, '#ffffff', 0.6, 10); e.position.set(sx * P.R * 0.98, -P.R * 0.28, 0); head.add(e); }
    if (def.toque) { const tq = inked(new THREE.CylinderGeometry(P.R * 0.72, P.R * 0.62, P.R * 0.8, 24), toon('#ffffff'), 1.04); tq.position.y = P.R * 1.05; head.add(tq); const tp = ball(P.R * 0.55, '#ffffff', 0.9, 20); tp.scale.set(1.3, 0.7, 1.3); tp.position.y = P.R * 1.5; head.add(tp); }
    if (def.cap) { const cp = hairCap(P.R, def.cap, 1.0, 0.2, 1.06); head.add(cp); const v = rbox(P.R * 0.9, P.R * 0.06, P.R * 0.6, 0.01, def.cap); v.position.set(0, P.R * 0.55, P.R * 0.85); v.rotation.x = 0.25; head.add(v); }
    // arms
    const ua = (def.armLen ?? 0.24) * s, fa = (def.foreLen ?? 0.22) * s, ar = 0.058 * s;
    const sw = (def.shoulderW ?? 0.205) * s;
    this.arms = {};
    for (const [k, sx] of [['L', 1], ['R', -1]]) {
      const sh = new THREE.Group(); sh.position.set(sx * sw, P.torsoH * 0.84, 0); spine.add(sh);
      const up = capsule(ar, ua, c.sleeve || c.top, 1, 14); up.position.y = -ua / 2; sh.add(up);
      const shBall = ball(ar * 1.15, c.sleeve || c.top, 0.9, 16); sh.add(shBall);
      const el = new THREE.Group(); el.position.y = -ua; sh.add(el);
      const fo = capsule(ar * 0.92, fa, c.sleeve || c.top, 1, 14); fo.position.y = -fa / 2; el.add(fo);
      if (def.cuffs) { const cf = inked(new THREE.CylinderGeometry(ar * 1.0, ar * 1.0, 0.04 * s, 14), toon(def.cuffs)); cf.position.y = -fa + 0.01; el.add(cf); }
      const wr = new THREE.Group(); wr.position.y = -fa - 0.02 * s; el.add(wr);
      const hand = makeHand(sx, s * (def.handScale ?? 1.15), def.nails);
      wr.add(hand);
      this.arms[k] = { sh, el, wr, hand, sx };
    }
    // legs
    const th = P.legLen * 0.5 - 0.02 * s, sn = P.legLen * 0.5 - 0.05 * s, lr = (def.legR ?? 0.07) * s;
    this.legs = {};
    for (const [k, sx] of [['L', 1], ['R', -1]]) {
      const hp = new THREE.Group(); hp.position.set(sx * 0.095 * s, 0, 0); hips.add(hp);
      const tg = capsule(lr, th, c.legs || c.pants, 1, 14); tg.position.y = -th / 2; hp.add(tg);
      const kn = new THREE.Group(); kn.position.y = -th; hp.add(kn);
      const sg = capsule(lr * 0.9, sn, c.legs || c.pants, 1, 14); sg.position.y = -sn / 2; kn.add(sg);
      const an = new THREE.Group(); an.position.y = -sn - 0.03 * s; kn.add(an);
      let shoe;
      if (def.heels) {
        shoe = new THREE.Group();
        const f = rbox(0.09 * s, 0.05 * s, 0.17 * s, 0.022 * s, c.shoes, 0.9); f.position.set(0, -0.015 * s, 0.03 * s); f.rotation.x = 0.25; shoe.add(f);
        const hl = capsule(0.012 * s, 0.05 * s, c.shoes, 0.8, 8); hl.position.set(0, -0.045 * s, -0.045 * s); shoe.add(hl);
      } else {
        shoe = new THREE.Group();
        const f = rbox(0.12 * s, 0.075 * s, 0.22 * s, 0.035 * s, c.shoes || '#ffffff', 1); f.position.set(0, -0.015 * s, 0.04 * s); shoe.add(f);
        const sole = rbox(0.125 * s, 0.022 * s, 0.225 * s, 0.01 * s, c.sole || '#3a2f4a', 0.6); sole.position.set(0, -0.05 * s, 0.04 * s); shoe.add(sole);
      }
      an.add(shoe);
      this.legs[k] = { hp, kn, an, sx };
    }
    this.root = root; this.hips = hips; this.spine = spine; this.neck = neck; this.head = head;
    this.seed = (def.id || 'x').split('').reduce((a, ch) => a + ch.charCodeAt(0), 0);
    root.traverse(o => { if (o.isMesh) { o.frustumCulled = false; } });
  }

  // state: {pose, pose2, blend, expr, look, talk, walk, t, over, headAdd:[nod,turn,tilt], noIdle}
  update(st) {
    const t = st.t || 0, sd = this.seed;
    let p = typeof st.pose === 'object' ? st.pose : (POSES[st.pose] || POSES.idle);
    if (st.pose2) p = blendPose(p, typeof st.pose2 === 'object' ? st.pose2 : POSES[st.pose2], st.blend ?? 1);
    const g = (k, i, d) => poseVal(p, k, i, d);
    const idle = st.noIdle ? 0 : 1;
    const br = Math.sin(t * 2.2 + sd) * idle;
    // walk cycle
    const wk = st.walk || 0, ph = (st.walkPhase ?? t * 7.5);
    const sw = Math.sin(ph) * wk, swc = Math.cos(ph) * wk;
    const hipDrop = g('hipDrop', 0, 0);
    this.hips.position.y = this.P.legLen * (1 - hipDrop * 0.47) + Math.abs(swc) * 0.03 * wk + br * 0.004;
    if (hipDrop > 0.5) this.hips.position.y = this.P.legLen * 0.53 + (st.seatH ?? 0);
    this.spine.rotation.set((g('lean', 0, 0) + br * 0.8 + wk * 4) * D2R, (g('twist', 0, 0) + sw * 6) * D2R, (g('side', 0, 0) + Math.sin(t * 0.9 + sd) * 1.2 * idle) * D2R);
    const hd = p.head || [0, 0, 0], ha = st.headAdd || [0, 0, 0];
    this.head.rotation.set((hd[0] + ha[0] + Math.sin(t * 1.3 + sd * 2) * 1.5 * idle) * D2R, (hd[1] + ha[1] + Math.sin(t * 0.7 + sd) * 3 * idle) * D2R, (hd[2] + ha[2] + Math.sin(t * 1.1 + sd * 3) * 1.5 * idle) * D2R, 'YXZ');
    for (const k of ['L', 'R']) {
      const a = this.arms[k], arr = p['arm' + k] || [4, 9, 0, 12, 0];
      const swing = (k === 'L' ? -1 : 1) * sw * 28;
      const sway = Math.sin(t * 1.6 + sd + (k === 'L' ? 0 : 1.7)) * 2.2 * idle;
      a.sh.order = 'XYZ';
      a.sh.rotation.set(-(arr[0] + swing + sway) * D2R, (arr[2] || 0) * a.sx * D2R * 0 + (arr[2] || 0) * D2R * (k === 'L' ? 1 : -1), a.sx * (arr[1] + br * 0.6) * D2R);
      a.el.rotation.set(-(arr[3] + Math.abs(swing) * 0.4) * D2R, 0, 0);
      a.wr.rotation.set(-(arr[4] || 0) * D2R, 0, 0);
      setHand(a.hand, p['hand' + k] ?? 0.28);
    }
    for (const k of ['L', 'R']) {
      const l = this.legs[k], arr = p['leg' + k] || [0, 4, 0];
      const s2 = (k === 'L' ? 1 : -1) * sw * 30;
      const kneeW = wk ? Math.max(0, (k === 'L' ? -1 : 1) * Math.cos(ph) * 1) * 38 * wk : 0;
      l.hp.rotation.set(-(arr[0] + s2) * D2R, 0, l.sx * arr[1] * D2R);
      l.kn.rotation.set((arr[2] + kneeW) * D2R, 0, 0);
      l.an.rotation.set(-(arr[2] - arr[0]) * D2R * (hipDrop > 0.5 ? 0.0 : 0) , 0, 0);
    }
    // conversational gestures driven by a smoothed talk level
    const tl = st.tl || 0;
    if (tl > 0.01) {
      const g1 = Math.sin(t * 3.1 + sd), g2 = Math.sin(t * 2.3 + sd * 1.7 + 1.0);
      this.head.rotation.x += (Math.sin(t * 8.5 + sd) * 2.0 + g1 * 2.5) * tl * D2R;
      this.head.rotation.z += g2 * 3.2 * tl * D2R;
      this.spine.rotation.x += (2.0 + g1 * 1.5) * tl * D2R;
      this.spine.rotation.y += g2 * 2.5 * tl * D2R;
      const seated = hipDrop > 0.5;
      for (const k of ['L', 'R']) {
        const arr = p['arm' + k] || [4, 9, 0, 12, 0];
        const idleish = arr[0] < 30 && arr[0] > -10 && arr[3] < 60 && Math.abs(arr[1]) < 20 && !(p['hand' + k] > 0.6);
        if (!idleish || wk > 0.05) continue;
        const a = this.arms[k];
        const main = ((sd % 2) === 0) === (k === 'R');
        const amp = (main ? 1 : 0.45) * tl * (seated ? 0.55 : 1) * (st.gest ?? 1);
        const beat = 0.5 + 0.5 * Math.sin(t * (main ? 3.3 : 2.6) + sd + (k === 'L' ? 2.1 : 0));
        a.sh.rotation.x += -(20 + 18 * beat) * amp * D2R;
        a.sh.rotation.z += a.sx * (5 + 9 * beat) * amp * D2R;
        a.el.rotation.x += -(40 + 34 * beat) * amp * D2R;
        a.wr.rotation.x += -(10 * beat) * amp * D2R;
        setHand(a.hand, Math.max(0.05, (p['hand' + k] ?? 0.28) - 0.22 * amp));
      }
    }
    // blink (deterministic)
    let blink = 0;
    const period = 3.1 + (sd % 7) * 0.31, ph2 = ((t + sd * 0.37) % period);
    if (ph2 < 0.14) blink = Math.sin(ph2 / 0.14 * Math.PI);
    if (st.blink !== undefined) blink = st.blink;
    this.face.draw({ expr: st.expr || this.def.expr || 'deadpan', look: st.look || [0, 0], talk: st.talk || 0, blink, over: st.over });
  }
  attach(obj, side = 'R') { this.arms[side].hand.add(obj); obj.position.set(0, -0.08 * this.s, 0.0); return obj; }
}

// ---------- cat ----------
export class Cat {
  constructor(o = {}) {
    const col = o.col || '#f0a040', dog = !!o.dog;
    const root = new THREE.Group();
    const body = capsule(0.11, 0.22, col, 1, 16); body.rotation.z = Math.PI / 2; body.position.y = 0.16; root.add(body);
    const head = new THREE.Group(); head.position.set(0.25, 0.28, 0); root.add(head);
    head.add(ball(0.12, col, 1, 24));
    if (!dog) for (const sz of [-1, 1]) { const e = inked(new THREE.ConeGeometry(0.045, 0.08, 8), toon(col)); e.position.set(0, 0.11, sz * 0.06); e.rotation.x = sz * -0.3; head.add(e); }
    else {
      for (const sz of [-1, 1]) { const e = ball(0.055, o.ear || '#6a4020', 1, 14); e.scale.set(0.55, 1.3, 0.9); e.position.set(-0.02, 0.0, sz * 0.115); e.rotation.x = sz * 0.35; head.add(e); this['ear' + sz] = e; }
      const sn = ball(0.06, o.snout || '#e8c8a0', 1, 16); sn.scale.set(1.1, 0.8, 1); sn.position.set(0.1, -0.04, 0); head.add(sn);
      const no = ball(0.022, '#1a1414', 0.8, 10); no.position.set(0.165, -0.02, 0); head.add(no);
    }
    const face = new Face({ iris: dog ? '#4a2a10' : '#3a8c2a', irisLow: dog ? '#a06a3a' : '#8fd66a', skin: col });
    face.opts.cat = !dog;
    this.dog = dog;
    const fm = face.mesh(0.12); fm.rotation.y = Math.PI / 2; head.add(fm);
    for (const [x, z] of [[0.15, 0.07], [0.15, -0.07], [-0.15, 0.07], [-0.15, -0.07]]) { const l = capsule(0.035, 0.08, col, 1, 8); l.position.set(x, 0.06, z); root.add(l); }
    const tail = inked(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(dog ? [new THREE.Vector3(-0.22, 0.18, 0), new THREE.Vector3(-0.3, 0.26, 0), new THREE.Vector3(-0.34, 0.34, 0.02)] : [new THREE.Vector3(-0.22, 0.18, 0), new THREE.Vector3(-0.34, 0.26, 0), new THREE.Vector3(-0.36, 0.42, 0.04), new THREE.Vector3(-0.3, 0.5, 0.08)]), 20, 0.022, 8), toon(col));
    root.add(tail);
    this.root = root; this.head = head; this.face = face; this.tail = tail;
  }
  update(st) {
    const t = st.t || 0;
    this.tail.rotation.x = Math.sin(t * (this.dog ? 9 : 2)) * (this.dog ? 0.35 : 0.25);
    if (this.dog) { this.root.children[0].position.y = 0.16 + Math.abs(Math.sin(t * 4)) * 0.006; }
    this.head.rotation.z = Math.sin(t * 1.3) * 0.05;
    let blink = ((t % 3.7) < 0.14) ? 1 : 0;
    this.face.draw({ expr: st.expr || 'smug', look: st.look || [0, 0], talk: st.talk || 0, blink, over: st.over });
  }
}
