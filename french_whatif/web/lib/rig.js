// Characters built from shapes: sphere head with drawn face, capsule limbs with real elbows/knees/finger joints.
import * as THREE from 'three';
import { toon, inked, capsule, ball, lathe, rbox, outlineMat, roundedBoxGeo, setCharMode, inkFor, INK } from './toon.js';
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
    if (nails) { const n = new THREE.Mesh(new THREE.SphereGeometry(0.012 * s, 8, 6), toon('#d0203a')); n.position.set(side * 0.009 * s, -0.04 * s, 0); j2.add(n); }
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
    // fingers fold toward the palm, which faces the body at rest (thumb forward)
    b.rotation.z = -side * c * 1.35;
    j.rotation.z = -side * c * 1.55;
  });
  thumb.rotation.z = -side * (point ? 0.9 : (typeof curl === 'number' ? curl : 0.5) * 0.8);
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
    case 'swoop': {
      g.add(hairCap(R, color, 1.12, 0.3, 1.065));
      g.add(hairBack(R, color, 1.05, -0.02));
      const f = ball(R * 0.6, color, 0.9, 24); f.scale.set(1.3, 0.4, 0.62); add(f, 0.2, 0.8, 0.46); f.rotation.set(0.42, 0.18, -0.36);
      const f2 = ball(R * 0.36, color, 0.9, 20); f2.scale.set(1.15, 0.44, 0.7); add(f2, -0.4, 0.76, 0.42); f2.rotation.set(0.34, -0.2, 0.48);
      for (const [x, z, rx, rz, h] of [[0.04, -0.2, -0.55, -0.3, 0.42], [-0.14, -0.26, -0.7, 0.34, 0.3]]) {
        const cn = inked(new THREE.ConeGeometry(R * 0.12, R * h, 10), toon(color), 0.9);
        cn.position.set(x * R, R * (0.98 + h * 0.3), z * R); cn.rotation.set(rx, 0, rz); g.add(cn);
      }
      for (const sx of [-1, 1]) { const sb = ball(R * 0.2, color, 0.8, 12); sb.scale.set(0.35, 0.9, 0.6); add(sb, sx * 0.95, 0.12, 0.12); }
      break;
    }
    case 'none': default: break;
  }
  return g;
}
function latheStrip(profile, color, phi0, dphi, sz, width = 0.6) {
  const pts = profile.map(([r, y]) => new THREE.Vector2(Math.max(r, 0.0001), y));
  const geo = new THREE.LatheGeometry(pts, 6, phi0, dphi);
  geo.scale(1, 1, sz); geo.computeVertexNormals();
  return inked(geo, toon(color), width);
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
  jacket(c, p, s) {
    const T = p.torsoH, SZ = 0.8;
    const prof = [[0.17, -0.085], [0.212, -0.06], [0.222, 0.06], [0.23, 0.2], [0.228, 0.3], [0.205, T * 0.92], [0.14, T * 0.995], [0.085, T * 1.03]];
    const body = lathe(prof.map(([r, y]) => [r * s, y]), c.top, 1, 32, 1, SZ);
    const g = new THREE.Group(); g.add(body);
    const ac = c.accent || '#f2b632';
    const rAt = (y) => { for (let i = 1; i < prof.length; i++) if (y <= prof[i][1]) { const [r0, y0] = prof[i - 1], [r1, y1] = prof[i]; return (r0 + (r1 - r0) * (y - y0) / (y1 - y0)) * s; } return prof[prof.length - 1][0] * s; };
    const band = (ys, k) => ys.map(y => [rAt(y) * k, y]);
    // ribbed hem band
    g.add(lathe([[0.176, -0.09], [0.216, -0.066], [0.221, -0.02], [0.214, -0.012]].map(([r, y]) => [r * s, y]), c.hem || ac, 0.7, 32, 1, SZ * 1.01));
    // chest yoke stripe (two-tone track jacket)
    g.add(lathe(band([T * 0.6, T * 0.62, T * 0.68, T * 0.7], 1.016), ac, 0.6, 32, 1, SZ));
    // zip line down the front
    g.add(latheStrip(band([-0.07, -0.02, 0.06, 0.13, 0.2, 0.26, 0.3, T * 0.8, T * 0.92], 1.03), c.zip || '#1d2a2a', -0.032, 0.064, SZ, 0.5));
    // zipped-up stand collar
    const cp = [[0.15, T * 0.925], [0.168, T * 0.95], [0.152, T * 1.005], [0.128, T * 1.02], [0.122, T * 0.99], [0.136, T * 0.935], [0.15, T * 0.925]];
    g.add(lathe(cp.map(([r, y]) => [r * s, y]), ac, 0.7, 30, 1, 0.92));
    const pull = rbox(0.024 * s, 0.05 * s, 0.012 * s, 0.006 * s, ac, 0.5); pull.position.set(0.006 * s, T * 0.9, rAt(T * 0.9) * SZ + 0.012 * s); pull.rotation.x = -0.45; g.add(pull);
    // side pockets (welt)
    for (const sx of [-1, 1]) { const pk = rbox(0.07 * s, 0.012 * s, 0.02 * s, 0.005 * s, c.zip || '#1d2a2a', 0.4); pk.position.set(sx * 0.12 * s, 0.07, 0.15 * s); pk.rotation.set(-0.1, sx * 0.55, sx * 0.5); g.add(pk); }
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


// ---------- smooth bending limb (sleeve / trouser tube rebuilt every frame from 3 joint points) ----------
const _v = () => new THREE.Vector3();
export class SoftLimb {
  constructor(o) {
    this.o = o;
    const seg = this.seg = o.seg ?? 14, nUp = this.nUp = 6, nJ = this.nJ = 6, nLo = this.nLo = 6, cap = this.cap = 3;
    this.nBody = nUp + nJ + nLo + 1;
    this.nRing = cap + this.nBody + cap;
    const nv = this.nRing * seg + 2;
    const g = new THREE.BufferGeometry();
    this.pos = new Float32Array(nv * 3); this.nor = new Float32Array(nv * 3);
    const col = new Float32Array(nv * 3);
    g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(this.nor, 3));
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    const idx = [], R = this.nRing, p0 = R * seg, p1 = R * seg + 1;
    for (let i = 0; i < R - 1; i++) for (let j = 0; j < seg; j++) {
      const j1 = (j + 1) % seg, a = i * seg + j, b = i * seg + j1, c = (i + 1) * seg + j, d = (i + 1) * seg + j1;
      idx.push(a, b, c, b, d, c);
    }
    for (let j = 0; j < seg; j++) { const j1 = (j + 1) % seg; idx.push(p0, j1, j); idx.push(p1, (R - 1) * seg + j, (R - 1) * seg + j1); }
    g.setIndex(idx);
    // colour bands along the limb: o.bands = [[fromFrac, '#hex'], ...]
    const bands = (o.bands || [[0, o.color]]).map(([f, c]) => [f, new THREE.Color(c)]);
    const colAt = (f) => { let c = bands[0][1]; for (const [ff, cc] of bands) if (f >= ff - 1e-6) c = cc; return c; };
    for (let r = 0; r < R; r++) {
      const f = r < cap ? 0 : r >= cap + this.nBody ? 1 : (r - cap) / (this.nBody - 1);
      const c = colAt(f);
      for (let j = 0; j < seg; j++) { const k = (r * seg + j) * 3; col[k] = c.r; col[k + 1] = c.g; col[k + 2] = c.b; }
    }
    const c0 = colAt(0), c1 = colAt(1);
    col.set([c0.r, c0.g, c0.b], p0 * 3); col.set([c1.r, c1.g, c1.b], p1 * 3);
    this.geo = g;
    const mat = toon('#ffffff', { mat: { vertexColors: true }, char: true });
    const ink = o.ink || inkFor(o.color || (o.bands && o.bands[0][1]));
    this.group = inked(g, mat, o.width ?? 1.0, ink);
    this.group.traverse(m => { if (m.isMesh) m.frustumCulled = false; });
    this.P = Array.from({ length: this.nBody }, _v); this.T = Array.from({ length: this.nBody }, _v);
    this.N = _v(); this.B = _v(); this.t1 = _v(); this.t2 = _v(); this.t3 = _v(); this.P1 = _v(); this.P2 = _v();
    this.rad = new Float32Array(this.nBody);
  }
  // A, B, C: joint centres (Vector3) in the parent's space
  update(A, B, C) {
    const o = this.o, { nUp, nJ, nLo, seg, cap } = this;
    const ab = this.t1.subVectors(B, A), bc = this.t2.subVectors(C, B);
    const Lab = Math.max(ab.length(), 1e-4), Lbc = Math.max(bc.length(), 1e-4);
    ab.divideScalar(Lab); bc.divideScalar(Lbc);
    const bend = Math.acos(Math.max(-1, Math.min(1, ab.dot(bc))));
    const d = Math.min(Lab, Lbc) * (0.08 + 0.34 * Math.min(1, bend / 1.9));
    this.P1.copy(B).addScaledVector(ab, -d); this.P2.copy(B).addScaledVector(bc, d);
    let n = 0;
    const P = this.P;
    for (let i = 0; i < nUp; i++) P[n++].lerpVectors(A, this.P1, i / nUp);
    for (let i = 0; i < nJ; i++) { const t = i / nJ, a = (1 - t) * (1 - t), b = 2 * (1 - t) * t, c = t * t; P[n++].set(0, 0, 0).addScaledVector(this.P1, a).addScaledVector(B, b).addScaledVector(this.P2, c); }
    for (let i = 0; i <= nLo; i++) P[n++].lerpVectors(this.P2, C, i / nLo);
    // tangents + arc length
    let tot = 0; const cum = this._cum || (this._cum = new Float32Array(this.nBody));
    for (let i = 0; i < n; i++) {
      const a = P[Math.max(0, i - 1)], b = P[Math.min(n - 1, i + 1)];
      this.T[i].subVectors(b, a); if (this.T[i].lengthSq() < 1e-12) this.T[i].copy(i ? this.T[i - 1] : ab); this.T[i].normalize();
      if (i) tot += P[i].distanceTo(P[i - 1]); cum[i] = tot;
    }
    const [r0, r1, r2] = o.r, bu = o.bulge || [0, 0], sj = Lab / (Lab + Lbc);
    for (let i = 0; i < n; i++) {
      const sf = cum[i] / Math.max(tot, 1e-6);
      let r;
      if (sf < sj) { const t = sf / sj; r = r0 + (r1 - r0) * t + bu[0] * Math.sin(Math.PI * t); }
      else { const t = (sf - sj) / (1 - sj); r = r1 + (r2 - r1) * t + bu[1] * Math.sin(Math.PI * t); }
      if (o.cuff && sf > 1 - o.cuff[0]) r *= o.cuff[1];
      this.rad[i] = r;
    }
    // frames (parallel transport)
    const N = this.N, Bv = this.B, T0 = this.T[0];
    N.set(0, 0, 1); if (Math.abs(T0.z) > 0.9) N.set(1, 0, 0);
    N.addScaledVector(T0, -N.dot(T0)).normalize();
    const pos = this.pos, nor = this.nor;
    const put = (vi, x, y, z, nx, ny, nz) => { const k = vi * 3; pos[k] = x; pos[k + 1] = y; pos[k + 2] = z; nor[k] = nx; nor[k + 1] = ny; nor[k + 2] = nz; };
    const ring = (ri, C0, T, r, ca, sa) => { // ca: radial scale (cos phi), sa: tangent normal component
      for (let j = 0; j < seg; j++) {
        const a = j / seg * Math.PI * 2, cs = Math.cos(a), sn = Math.sin(a);
        const nx = N.x * cs + Bv.x * sn, ny = N.y * cs + Bv.y * sn, nz = N.z * cs + Bv.z * sn;
        put(ri * seg + j, C0.x + nx * r * ca, C0.y + ny * r * ca, C0.z + nz * r * ca, nx * ca + T.x * sa, ny * ca + T.y * sa, nz * ca + T.z * sa);
      }
    };
    const tmp = this.t3;
    // start cap (frame of ring 0)
    Bv.crossVectors(T0, N);
    for (let c = 0; c < cap; c++) {
      const phi = (cap - c) / (cap + 1) * Math.PI / 2, r = this.rad[0];
      tmp.copy(P[0]).addScaledVector(T0, -r * Math.sin(phi));
      ring(c, tmp, T0, r, Math.cos(phi), -Math.sin(phi));
    }
    for (let i = 0; i < n; i++) {
      const T = this.T[i];
      if (i) { N.addScaledVector(T, -N.dot(T)).normalize(); }
      Bv.crossVectors(T, N);
      ring(cap + i, P[i], T, this.rad[i], 1, 0);
    }
    const Te = this.T[n - 1];
    for (let c = 0; c < cap; c++) {
      const phi = (c + 1) / (cap + 1) * Math.PI / 2, r = this.rad[n - 1];
      tmp.copy(P[n - 1]).addScaledVector(Te, r * Math.sin(phi));
      ring(cap + n + c, tmp, Te, r, Math.cos(phi), Math.sin(phi));
    }
    const R = this.nRing;
    put(R * seg, P[0].x - T0.x * this.rad[0], P[0].y - T0.y * this.rad[0], P[0].z - T0.z * this.rad[0], -T0.x, -T0.y, -T0.z);
    put(R * seg + 1, P[n - 1].x + Te.x * this.rad[n - 1], P[n - 1].y + Te.y * this.rad[n - 1], P[n - 1].z + Te.z * this.rad[n - 1], Te.x, Te.y, Te.z);
    this.geo.attributes.position.needsUpdate = true; this.geo.attributes.normal.needsUpdate = true;
  }
}

// ---------- character ----------
export class Char {
  constructor(def) {
    setCharMode(true);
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
    const outfit = OUT[def.outfit || 'hoodie'](c, P, s, def);
    spine.add(outfit);
    // pelvis / pants top
    if (def.bottom !== 'skirt') {
      const pel = lathe([[0.15, -0.12], [0.195, -0.06], [0.2, 0.04]].map(([r, y]) => [r * s, y * s]), c.pants, 1, 24, 1, 0.8);
      hips.add(pel);
      if (c.belt) { const b = lathe([[0.204, -0.005], [0.206, 0.03]].map(([r, y]) => [r * s, y * s]), c.belt, 0.6, 24, 1, 0.8); hips.add(b); }
    } else {
      const sk = lathe([[0.23, -0.4], [0.235, -0.3], [0.205, -0.1], [0.185, 0.02]].map(([r, y]) => [r * s, y * s]), c.pants, 1, 28, 1, 0.82);
      hips.add(sk);
    }
    const neck = new THREE.Group(); neck.position.y = P.torsoH; spine.add(neck);
    const head = new THREE.Group(); head.position.y = P.R * 0.92; neck.add(head);
    const headBall = inked(new THREE.SphereGeometry(P.R, 48, 36), toon(c.skin || '#f6eee6'), 1.3, INK);
    head.add(headBall);
    this.face = new Face({ ...(def.face || {}), skin: c.skin || '#f6eee6' });
    const fm = this.face.mesh(P.R); head.add(fm);
    if (def.hair) head.add(buildHair(def.hair, P.R, c.hair || '#3b2418', c));
    if (def.glasses) { this.glasses = glasses(P.R, def.glasses === true ? '#2a1838' : def.glasses, def.roundGlasses); head.add(this.glasses); }
    if (def.earrings) for (const sx of [-1, 1]) { const e = ball(P.R * 0.07, def.earrings === true ? '#ffffff' : def.earrings, 0.6, 10); e.position.set(sx * P.R * 0.98, -P.R * 0.28, 0); head.add(e); }
    if (def.toque) { const tq = inked(new THREE.CylinderGeometry(P.R * 0.72, P.R * 0.62, P.R * 0.8, 24), toon('#ffffff'), 1.04); tq.position.y = P.R * 1.05; head.add(tq); const tp = ball(P.R * 0.55, '#ffffff', 0.9, 20); tp.scale.set(1.3, 0.7, 1.3); tp.position.y = P.R * 1.5; head.add(tp); }
    if (def.cap) { const cp = hairCap(P.R, def.cap, 1.0, 0.2, 1.06); head.add(cp); const v = rbox(P.R * 0.9, P.R * 0.06, P.R * 0.6, 0.01, def.cap); v.position.set(0, P.R * 0.55, P.R * 0.85); v.rotation.x = 0.25; head.add(v); }
    // arms: joint groups (skeleton) + one smooth sleeve tube from shoulder to wrist
    const ua = (def.armLen ?? 0.24) * s, fa = (def.foreLen ?? 0.22) * s, ar = 0.056 * s;
    const sw = (def.shoulderW ?? (def.outfit === 'dress' ? 0.215 : 0.245)) * s;
    this.arms = {};
    const sleeve = c.sleeve || c.top;
    for (const [k, sx] of [['L', 1], ['R', -1]]) {
      const sh = new THREE.Group(); sh.position.set(sx * sw, P.torsoH * 0.83, 0); spine.add(sh);
      const el = new THREE.Group(); el.position.y = -ua; sh.add(el);
      const wr = new THREE.Group(); wr.position.y = -fa - 0.012 * s; el.add(wr);
      let bands = def.shortSleeve ? [[0, sleeve], [0.3, c.skin || '#f6eee6']] : [[0, sleeve]];
      if (!def.shortSleeve && c.armBand) bands.push([0.2, c.armBand], [0.27, sleeve]);
      if (!def.shortSleeve && c.cuff) bands.push([0.9, c.cuff]);
      const limb = new SoftLimb({ r: [ar * 1.12, ar * 0.95, ar * 0.86], bulge: [ar * 0.08, ar * 0.05], bands, color: sleeve, width: 1.0 });
      spine.add(limb.group);
      const hand = makeHand(sx, s * (def.handScale ?? 1.12), def.nails);
      wr.add(hand);
      this.arms[k] = { sh, el, wr, hand, sx, limb };
    }
    // legs
    const th = P.legLen * 0.5 - 0.02 * s, sn = P.legLen * 0.5 - 0.05 * s, lr = (def.legR ?? 0.068) * s;
    this.lg = { L1: th, L2: sn + 0.03 * s };
    this.legs = {};
    const legCol = c.legs || c.pants;
    for (const [k, sx] of [['L', 1], ['R', -1]]) {
      const hp = new THREE.Group(); hp.position.set(sx * 0.095 * s, 0, 0); hips.add(hp);
      const kn = new THREE.Group(); kn.position.y = -th; hp.add(kn);
      const an = new THREE.Group(); an.position.y = -sn - 0.03 * s; kn.add(an);
      const bands = def.shorts ? [[0, legCol], [0.32, c.skin || '#f6eee6']] : (c.sock ? [[0, legCol], [0.93, c.sock]] : [[0, legCol]]);
      const limb = new SoftLimb({ r: [lr * 1.08, lr * 0.9, lr * (def.bottom === 'skirt' || def.heels ? 0.62 : 0.92)], bulge: [lr * 0.06, lr * 0.05], bands, color: legCol, width: 1.0 });
      hips.add(limb.group);
      let shoe;
      if (def.heels) {
        shoe = new THREE.Group();
        const f = rbox(0.09 * s, 0.05 * s, 0.17 * s, 0.022 * s, c.shoes, 0.9); f.position.set(0, -0.015 * s, 0.03 * s); f.rotation.x = 0.25; shoe.add(f);
        const hl = capsule(0.012 * s, 0.05 * s, c.shoes, 0.8, 8); hl.position.set(0, -0.045 * s, -0.045 * s); shoe.add(hl);
      } else {
        shoe = new THREE.Group();
        const f = rbox(0.12 * s, 0.075 * s, 0.22 * s, 0.035 * s, c.shoes || '#ffffff', 1); f.position.set(0, -0.015 * s, 0.04 * s); shoe.add(f);
        const toe = ball(0.06 * s, c.shoes || '#ffffff', 0.9, 16); toe.scale.set(1, 0.62, 0.9); toe.position.set(0, -0.022 * s, 0.11 * s); shoe.add(toe);
        const sole = rbox(0.128 * s, 0.024 * s, 0.235 * s, 0.01 * s, c.sole || '#3a2f4a', 0.6); sole.position.set(0, -0.052 * s, 0.045 * s); shoe.add(sole);
        if (c.lace) { const l = rbox(0.06 * s, 0.012 * s, 0.06 * s, 0.005 * s, c.lace, 0.5); l.position.set(0, 0.024 * s, 0.07 * s); l.rotation.x = 0.25; shoe.add(l); }
      }
      an.add(shoe);
      this.legs[k] = { hp, kn, an, sx, limb };
    }
    this.root = root; this.hips = hips; this.spine = spine; this.neck = neck; this.head = head;
    this.seed = (def.id || 'x').split('').reduce((a, ch) => a + ch.charCodeAt(0), 0);
    root.traverse(o => { if (o.isMesh) { o.frustumCulled = false; } });
    this._a = _v(); this._b = _v(); this._c = _v(); this._m = new THREE.Matrix4();
    setCharMode(false);
    this.update({ t: 0 });
  }

  // state: {pose, pose2, blend, expr, look, talk, walk, walkDist, stride, t, over, headAdd:[nod,turn,tilt], noIdle}
  update(st) {
    const t = st.t || 0, sd = this.seed, P = this.P, s = this.s;
    let p = typeof st.pose === 'object' ? st.pose : (POSES[st.pose] || POSES.idle);
    if (st.pose2) p = blendPose(p, typeof st.pose2 === 'object' ? st.pose2 : POSES[st.pose2], st.blend ?? 1);
    const g = (k, i, d) => poseVal(p, k, i, d);
    const idle = st.noIdle ? 0 : 1;
    const br = Math.sin(t * 2.2 + sd) * idle;
    const wk = Math.max(0, Math.min(1.6, st.walk || 0)), w = Math.min(1, wk);
    const hipDrop = g('hipDrop', 0, 0);
    const seated = hipDrop > 0.5;
    // ---------- gait (planted feet: phase follows distance travelled)
    const stride = st.stride || 1.25 * P.legLen;
    const cyc = (st.walkDist ?? t * 1.2) / stride + 0.13;
    const pL = ((cyc % 1) + 1) % 1, pR = (pL + 0.5) % 1;
    const duty = 0.58, S = duty * stride, { L1, L2 } = this.lg;
    const Lmax = 0.985 * (L1 + L2), H0 = L1 + L2;
    const worst = H0 - Math.sqrt(Math.max(Lmax * Lmax - (S / 2) * (S / 2), 1e-6));
    const bob = Math.min(0.028 * s, Math.max(0.008 * s, 0.4 * worst)), drop = Math.max(0, worst - bob) + 0.004 * s;
    const hipsWalk = -(drop + bob * (0.5 + 0.5 * Math.cos(4 * Math.PI * (pL - 0.04))));
    let hipsY = P.legLen * (1 - hipDrop * 0.47) + br * 0.004;
    if (seated) hipsY = P.legLen * 0.53 + (st.seatH ?? 0);
    if (w > 0 && !seated) hipsY += hipsWalk * w;
    this.hips.position.y = hipsY;
    const twH = -4 * Math.cos(2 * Math.PI * pL) * w, chestW = 4 * Math.cos(2 * Math.PI * pL) * w;
    this.hips.rotation.set(0, twH * D2R, 2.0 * Math.sin(2 * Math.PI * pL) * w * D2R);
    const lean = g('lean', 0, 0) + br * 0.8 + 4 * w * Math.min(1.4, wk);
    this.spine.rotation.set(lean * D2R, (g('twist', 0, 0) + chestW - twH) * D2R, (g('side', 0, 0) + Math.sin(t * 0.9 + sd) * 1.2 * idle - 1.6 * Math.sin(2 * Math.PI * pL) * w) * D2R);
    const hd = p.head || [0, 0, 0], ha = st.headAdd || [0, 0, 0];
    const nod = 1.6 * Math.cos(4 * Math.PI * (pL - 0.08)) * w;
    this.head.rotation.set((hd[0] + ha[0] + Math.sin(t * 1.3 + sd * 2) * 1.5 * idle - lean * 0.35 * w - nod) * D2R, (hd[1] + ha[1] + Math.sin(t * 0.7 + sd) * 3 * idle - chestW * 0.6) * D2R, (hd[2] + ha[2] + Math.sin(t * 1.1 + sd * 3) * 1.5 * idle) * D2R, 'YXZ');
    // ---------- arms
    const Asw = 17 * Math.min(1.5, wk);
    for (const k of ['L', 'R']) {
      const a = this.arms[k], arr = p['arm' + k] || POSES.idle['arm' + k];
      const ph = k === 'L' ? pL : pR;
      const idleish = arr[0] < 35 && arr[0] > -15 && arr[3] < 70 && Math.abs(arr[1]) < 24;
      const swing = idleish && !seated ? -Asw * Math.cos(2 * Math.PI * (ph - 0.04)) * w : 0;
      const sway = Math.sin(t * 1.6 + sd + (k === 'L' ? 0 : 1.7)) * 2.2 * idle;
      a.sh.rotation.set(-(arr[0] + swing + sway) * D2R, (arr[2] || 0) * D2R * (k === 'L' ? 1 : -1), a.sx * (arr[1] + br * 0.6 + (idleish ? 2 * w : 0)) * D2R, 'XZY');
      a.el.rotation.set(-(arr[3] + (idleish ? (8 + 14 * Math.max(0, swing) / Math.max(Asw, 1e-3)) * w : 0)) * D2R, 0, 0);
      a.wr.rotation.set(-(arr[4] || 0) * D2R, 0, 0);
      setHand(a.hand, p['hand' + k] ?? 0.28);
    }
    // ---------- legs: pose angles blended with 2-bone IK walk
    for (const k of ['L', 'R']) {
      const l = this.legs[k], arr = p['leg' + k] || [0, 4, 0];
      let th = arr[0] * D2R, kn = arr[2] * D2R, an = 0, out = arr[1];
      if (w > 0 && !seated) {
        const ph = k === 'L' ? pL : pR;
        let fwd, lz, toe;
        const heel = 9 * D2R, toeDrag = 14 * D2R, lift = 0.075 * P.legLen, peel = 0.035 * s;
        if (ph < duty) { const q = ph / duty; fwd = (S / 2) * (1 - 2 * q); const kk = sstep((q - 0.78) / 0.22); toe = -heel * (1 - sstep(q / 0.18)) + toeDrag * kk; lz = peel * kk; }
        else { const q = (ph - duty) / (1 - duty), e = sstep(q); fwd = (S / 2) * (-1 + 2 * e); lz = lift * Math.pow(Math.sin(Math.PI * q), 1.2) + peel * (1 - sstep(q / 0.3)); toe = toeDrag * (1 - sstep(q / 0.55)) - heel * sstep((q - 0.6) / 0.4); }
        const ankleY0 = P.legLen - L1 - L2;
        const ty = ankleY0 + lz - hipsY, tz = fwd;
        let dd = Math.hypot(ty, tz); dd = Math.min(Math.max(dd, Math.abs(L1 - L2) + 1e-4), (L1 + L2) * 0.9995);
        const phi = Math.atan2(tz, -ty);
        const cc = (L1 * L1 + dd * dd - L2 * L2) / (2 * L1 * dd);
        const thA = phi + Math.acos(Math.max(-1, Math.min(1, cc)));
        const kz = L1 * Math.sin(thA), ky = -L1 * Math.cos(thA);
        const shA = Math.atan2(tz - kz, -(ty - ky));
        const knB = thA - shA;
        th = th + (thA - th) * w; kn = kn + (knB - kn) * w; an = (toe + shA) * w; out = out + (1.5 - out) * w;
      } else if (!seated) {
        an = -(th - kn) * 0; // feet keep the pose
      }
      l.hp.rotation.set(-th, -this.hips.rotation.y, l.sx * out * D2R);
      l.kn.rotation.set(kn, 0, 0);
      l.an.rotation.set(an, 0, 0);
    }
    // conversational gestures driven by a smoothed talk level
    const tl = st.tl || 0;
    if (tl > 0.01) {
      const g1 = Math.sin(t * 3.1 + sd), g2 = Math.sin(t * 2.3 + sd * 1.7 + 1.0);
      this.head.rotation.x += (Math.sin(t * 8.5 + sd) * 2.0 + g1 * 2.5) * tl * D2R;
      this.head.rotation.z += g2 * 3.2 * tl * D2R;
      this.spine.rotation.x += (2.0 + g1 * 1.5) * tl * D2R;
      this.spine.rotation.y += g2 * 2.5 * tl * D2R;
      for (const k of ['L', 'R']) {
        const arr = p['arm' + k] || POSES.idle['arm' + k];
        const idleish = arr[0] < 30 && arr[0] > -10 && arr[3] < 60 && Math.abs(arr[1]) < 20 && !(p['hand' + k] > 0.6);
        if (!idleish || w > 0.05) continue;
        const a = this.arms[k];
        const main = ((sd % 2) === 0) === (k === 'R');
        const amp = (main ? 1 : 0.4) * tl * (seated ? 0.55 : 1) * (st.gest ?? 1);
        const beat = 0.5 + 0.5 * Math.sin(t * (main ? 3.3 : 2.6) + sd + (k === 'L' ? 2.1 : 0));
        a.sh.rotation.x += -(18 + 16 * beat) * amp * D2R;
        a.sh.rotation.z += a.sx * (4 + 6 * beat) * amp * D2R;
        a.el.rotation.x += -(38 + 30 * beat) * amp * D2R;
        a.wr.rotation.x += -(10 * beat) * amp * D2R;
        setHand(a.hand, Math.max(0.05, (p['hand' + k] ?? 0.28) - 0.22 * amp));
      }
    }
    this.updateLimbs();
    // blink (deterministic)
    let blink = 0;
    const period = 3.1 + (sd % 7) * 0.31, ph2 = ((t + sd * 0.37) % period);
    if (ph2 < 0.14) blink = Math.sin(ph2 / 0.14 * Math.PI);
    if (st.blink !== undefined) blink = st.blink;
    this.face.draw({ expr: st.expr || this.def.expr || 'deadpan', look: st.look || [0, 0], talk: st.talk || 0, blink, over: st.over });
  }
  // rebuild the sleeve / trouser tubes from the joint groups (all in spine / hips space)
  updateLimbs() {
    const A = this._a, B = this._b, C = this._c, M = this._m;
    for (const k of ['L', 'R']) {
      const a = this.arms[k];
      a.sh.updateMatrix(); a.el.updateMatrix(); a.wr.updateMatrix();
      A.copy(a.sh.position);
      B.set(0, 0, 0).applyMatrix4(a.el.matrix).applyMatrix4(a.sh.matrix);
      C.set(0, 0.012 * this.s, 0).applyMatrix4(a.wr.matrix).applyMatrix4(a.el.matrix).applyMatrix4(a.sh.matrix);
      a.limb.update(A, B, C);
      const l = this.legs[k];
      l.hp.updateMatrix(); l.kn.updateMatrix(); l.an.updateMatrix();
      A.copy(l.hp.position);
      B.set(0, 0, 0).applyMatrix4(l.kn.matrix).applyMatrix4(l.hp.matrix);
      C.set(0, 0.0, 0).applyMatrix4(l.an.matrix).applyMatrix4(l.kn.matrix).applyMatrix4(l.hp.matrix);
      l.limb.update(A, B, C);
    }
  }
  attach(obj, side = 'R') { this.arms[side].hand.add(obj); obj.position.set(0, -0.08 * this.s, 0.0); return obj; }
}
function sstep(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }

// ---------- cat ----------
export class Cat {
  constructor(o = {}) {
    setCharMode(true);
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
    setCharMode(false);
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
