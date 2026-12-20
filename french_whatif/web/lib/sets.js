// Serious, detailed-looking sets built from code (the "world that isn't funny").
import * as THREE from 'three';
import { toon, inked, rbox, ball, capsule, roundedBoxGeo } from './toon.js';

const std = (c, r = 0.8, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: new THREE.Color(c), roughness: r, metalness: m, ...o });
const MC = new Map();
function M(c, r = 0.8, m = 0) { const k = c + r + m; if (!MC.has(k)) MC.set(k, std(c, r, m)); return MC.get(k); }

function box(w, h, d, mat, x = 0, y = 0, z = 0, parent, cast = true) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof mat === 'string' ? M(mat) : mat);
  m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; if (parent) parent.add(m); return m;
}
function rb(w, h, d, r, mat, x = 0, y = 0, z = 0, parent) {
  const m = new THREE.Mesh(roundedBoxGeo(w, h, d, r), typeof mat === 'string' ? M(mat) : mat);
  m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; if (parent) parent.add(m); return m;
}
function cyl(rt, rb_, h, mat, x = 0, y = 0, z = 0, parent, seg = 20) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb_, h, seg), typeof mat === 'string' ? M(mat) : mat);
  m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; if (parent) parent.add(m); return m;
}
function sph(r, mat, x = 0, y = 0, z = 0, parent) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 20, 14), typeof mat === 'string' ? M(mat) : mat);
  m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; if (parent) parent.add(m); return m;
}

// ---------- canvas textures ----------
export function canvasTex(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const ctx = c.getContext('2d'); draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  t.userData = { canvas: c, ctx, draw };
  return t;
}
function rand(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
const woodTex = (base = '#b07a4a', dark = '#8a5a34') => canvasTex(512, 512, (c, w, h) => {
  const r = rand(7); c.fillStyle = base; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? base : shade(base, -8 + r() * 10); c.fillRect(0, i * 64, w, 64); c.fillStyle = dark; c.fillRect(0, i * 64, w, 2); const off = r() * w; c.fillRect(off, i * 64, 2, 64); }
  c.globalAlpha = 0.08; for (let i = 0; i < 300; i++) { c.fillStyle = dark; c.fillRect(r() * w, r() * h, 40 + r() * 80, 1); }
}, [2, 2]);
const tileTex = (a = '#e9e4da', b = '#c9c2b4', n = 8, grout = '#b8b0a0') => canvasTex(512, 512, (c, w, h) => {
  const s = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { c.fillStyle = (i + j) % 2 ? a : b; c.fillRect(i * s, j * s, s, s); }
  c.strokeStyle = grout; c.lineWidth = 3; for (let i = 0; i <= n; i++) { c.beginPath(); c.moveTo(i * s, 0); c.lineTo(i * s, h); c.stroke(); c.beginPath(); c.moveTo(0, i * s); c.lineTo(w, i * s); c.stroke(); }
}, [3, 3]);
const wallpaperTex = (base, motif, kind = 'stripes') => canvasTex(512, 512, (c, w, h) => {
  c.fillStyle = base; c.fillRect(0, 0, w, h); c.fillStyle = motif;
  if (kind === 'stripes') for (let i = 0; i < 8; i++) c.fillRect(i * 64, 0, 22, h);
  else if (kind === 'dots') for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { c.beginPath(); c.arc(i * 64 + 32 + (j % 2) * 32, j * 64 + 32, 7, 0, 7); c.fill(); }
  else if (kind === 'leaves') for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { c.save(); c.translate(i * 85 + 40 + (j % 2) * 40, j * 85 + 40); c.rotate(0.6); c.beginPath(); c.ellipse(0, 0, 9, 20, 0, 0, 7); c.fill(); c.restore(); }
}, [3, 2]);
function shade(hex, pct) { const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl); c.setHSL(hsl.h, hsl.s, Math.min(1, Math.max(0, hsl.l + pct / 100))); return '#' + c.getHexString(); }
function texMat(tex, rough = 0.8, extra = {}) { return new THREE.MeshStandardMaterial({ map: tex, roughness: rough, ...extra }); }
const skyTex = (top, bot, extra) => canvasTex(256, 256, (c, w, h) => {
  const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, top); g.addColorStop(1, bot); c.fillStyle = g; c.fillRect(0, 0, w, h);
  if (extra) extra(c, w, h);
});

// ---------- generic room ----------
function room(g, W, D, H, o) {
  const floorMat = o.floorMat || M(o.floor || '#c9b08a');
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(W, D + 12), floorMat); fl.position.z = 6; fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; g.add(fl);
  const wallMat = o.wallMat || M(o.wall || '#efe3cf', 0.95);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(W, H), wallMat); back.position.set(0, H / 2, -D / 2); back.receiveShadow = true; g.add(back);
  const sideMat = o.sideMat || wallMat;
  for (const sx of [-1, 1]) { const s = new THREE.Mesh(new THREE.PlaneGeometry(D, H), sideMat); s.position.set(sx * W / 2, H / 2, 0); s.rotation.y = -sx * Math.PI / 2; s.receiveShadow = true; g.add(s); }
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(W, D), M(o.ceil || '#fbf6ee', 1)); ceil.rotation.x = Math.PI / 2; ceil.position.y = H; g.add(ceil);
  // skirting boards
  box(W, 0.1, 0.03, o.skirt || '#f8f4ec', 0, 0.05, -D / 2 + 0.015, g, false);
  for (const sx of [-1, 1]) box(0.03, 0.1, D, o.skirt || '#f8f4ec', sx * (W / 2 - 0.015), 0.05, 0, g, false);
  if (o.dado) { box(W, o.dado, 0.02, o.dadoColor, 0, o.dado / 2, -D / 2 + 0.01, g, false); box(W, 0.04, 0.04, '#f8f4ec', 0, o.dado, -D / 2 + 0.02, g, false); }
}
let NIGHT_TEX = null;
function windowOn(g, x, y, z, w, h, sky, rotY = 0, frame = '#ffffff', mullions = true) {
  const wg = new THREE.Group(); wg.position.set(x, y, z); wg.rotation.y = rotY; g.add(wg);
  const pane = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: sky, toneMapped: false })); pane.position.z = 0.005; wg.add(pane);
  const ft = 0.07;
  box(w + ft * 2, ft, 0.08, frame, 0, h / 2 + ft / 2, 0.02, wg, false); box(w + ft * 2, ft, 0.14, frame, 0, -h / 2 - ft / 2, 0.05, wg, false);
  box(ft, h, 0.08, frame, -w / 2 - ft / 2, 0, 0.02, wg, false); box(ft, h, 0.08, frame, w / 2 + ft / 2, 0, 0.02, wg, false);
  if (mullions) { box(0.04, h, 0.05, frame, 0, 0, 0.02, wg, false); box(w, 0.04, 0.05, frame, 0, h * 0.18, 0.02, wg, false); }
  if (!NIGHT_TEX) NIGHT_TEX = skyTex('#0b1230', '#2a3570', (c, w_, h_) => { const r = rand(3); c.fillStyle = '#fff'; for (let i = 0; i < 40; i++) c.fillRect(r() * w_, r() * h_ * 0.6, 2, 2); c.fillStyle = '#fff6d0'; c.beginPath(); c.arc(w_ * 0.72, h_ * 0.25, 18, 0, 7); c.fill(); c.fillStyle = '#1a2250'; for (let i = 0; i < 8; i++) { const bh = 40 + r() * 90; c.fillRect(i * 34, h_ - bh, 30, bh); c.fillStyle = '#ffd870'; for (let k = 0; k < 4; k++) if (r() > 0.5) c.fillRect(i * 34 + 6 + (k % 2) * 12, h_ - bh + 10 + Math.floor(k / 2) * 20, 6, 8); c.fillStyle = '#1a2250'; } });
  const np = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: NIGHT_TEX, toneMapped: false })); np.position.z = 0.008; np.visible = false; wg.add(np);
  (g.userData.dyn.night = g.userData.dyn.night || []).push(np);
  return wg;
}
function frameArt(g, x, y, z, w, h, drawFn, rotY = 0, frame = '#3a2a1a') {
  const t = canvasTex(256, Math.round(256 * h / w), drawFn);
  const fg = new THREE.Group(); fg.position.set(x, y, z); fg.rotation.y = rotY; g.add(fg);
  box(w + 0.06, h + 0.06, 0.03, frame, 0, 0, 0, fg, false);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), texMat(t, 0.9)); p.position.z = 0.017; fg.add(p);
  return fg;
}
function plant(g, x, z, s = 1, y = 0) {
  const p = new THREE.Group(); p.position.set(x, y, z); p.scale.setScalar(s); g.add(p);
  cyl(0.16, 0.12, 0.3, '#c8643a', 0, 0.15, 0, p);
  for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; const l = sph(0.14, M('#3f8f4a', 0.7), Math.cos(a) * 0.12, 0.42 + (i % 3) * 0.12, Math.sin(a) * 0.12, p); l.scale.set(0.8, 1.4, 0.8); }
  sph(0.16, M('#4aa057', 0.7), 0, 0.7, 0, p);
  return p;
}
function chair(g, x, z, rotY = 0, col = '#c0874a', seatH = 0.46) {
  const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = rotY; g.add(c);
  box(0.44, 0.05, 0.42, col, 0, seatH, 0, c); box(0.44, 0.45, 0.04, col, 0, seatH + 0.25, -0.2, c);
  for (const [a, b] of [[-0.19, -0.18], [0.19, -0.18], [-0.19, 0.18], [0.19, 0.18]]) box(0.035, seatH, 0.035, shade(col, -15), a, seatH / 2, b, c);
  return c;
}
function table(g, x, z, w, d, h = 0.75, col = '#b07a4a', top) {
  const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t);
  box(w, 0.05, d, top || col, 0, h, 0, t);
  for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) box(0.05, h, 0.05, shade(col, -12), a * (w / 2 - 0.06), h / 2, b * (d / 2 - 0.06), t);
  return t;
}
function bookshelf(g, x, z, w = 1, h = 1.8, rotY = 0) {
  const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = rotY; g.add(b);
  const wd = '#8a5a34';
  box(w, h, 0.03, wd, 0, h / 2, -0.15, b); box(0.03, h, 0.3, wd, -w / 2, h / 2, 0, b); box(0.03, h, 0.3, wd, w / 2, h / 2, 0, b);
  const cols = ['#c03a3a', '#3a6ac0', '#e0b030', '#3a9a5a', '#8a4ab0', '#e07030', '#f0f0f0', '#2a2a3a'];
  const r = rand(x * 100 + z * 7 + 3);
  for (let s = 0; s < 5; s++) {
    const y = 0.02 + s * h / 5; box(w, 0.025, 0.3, wd, 0, y, 0, b);
    let px = -w / 2 + 0.04;
    while (px < w / 2 - 0.08) { const bw = 0.03 + r() * 0.04, bh = h / 5 * (0.55 + r() * 0.35); box(bw, bh, 0.2, cols[Math.floor(r() * cols.length)], px + bw / 2, y + bh / 2 + 0.015, 0, b); px += bw + 0.004; if (r() < 0.08) px += 0.12; }
  }
  return b;
}
function lampHanging(g, x, y, z, col = '#2f6f5a') {
  const l = new THREE.Group(); l.position.set(x, y, z); g.add(l);
  cyl(0.006, 0.006, 0.8, '#222', 0, 0.4, 0, l);
  const shade_ = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.22, 24, 1, true), new THREE.MeshStandardMaterial({ color: col, side: THREE.DoubleSide, roughness: 0.6 })); shade_.position.y = 0; l.add(shade_);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 8), new THREE.MeshBasicMaterial({ color: '#fff4d0', toneMapped: false })); bulb.position.y = -0.08; l.add(bulb);
  return l;
}
function clock(g, x, y, z, rotY = 0, h = 6.97) {
  const t = canvasTex(256, 256, (c) => {
    c.fillStyle = '#fff'; c.beginPath(); c.arc(128, 128, 122, 0, 7); c.fill(); c.strokeStyle = '#222'; c.lineWidth = 10; c.stroke();
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; c.lineWidth = 6; c.beginPath(); c.moveTo(128 + Math.sin(a) * 100, 128 - Math.cos(a) * 100); c.lineTo(128 + Math.sin(a) * 115, 128 - Math.cos(a) * 115); c.stroke(); }
    const hh = h % 12, mm = (h % 1) * 60;
    c.lineWidth = 10; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(hh / 12 * 6.283) * 60, 128 - Math.cos(hh / 12 * 6.283) * 60); c.stroke();
    c.lineWidth = 6; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(mm / 60 * 6.283) * 95, 128 - Math.cos(mm / 60 * 6.283) * 95); c.stroke();
  });
  const m = new THREE.Mesh(new THREE.CircleGeometry(0.22, 32), texMat(t, 0.5)); m.position.set(x, y, z); m.rotation.y = rotY; g.add(m);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.02, 8, 32), M('#222', 0.4)); rim.position.copy(m.position); rim.rotation.y = rotY; g.add(rim);
  return m;
}
function door(g, x, z, rotY = 0, col = '#b3824f', glass = false, H = 2.1) {
  const d = new THREE.Group(); d.position.set(x, 0, z); d.rotation.y = rotY; g.add(d);
  box(1.0, H, 0.05, col, 0, H / 2, 0, d, false);
  box(1.12, 0.08, 0.08, '#f6f1e6', 0, H + 0.04, 0, d, false); box(0.06, H, 0.08, '#f6f1e6', -0.53, H / 2, 0, d, false); box(0.06, H, 0.08, '#f6f1e6', 0.53, H / 2, 0, d, false);
  sph(0.035, M('#d8c070', 0.3, 0.8), 0.38, 1.0, 0.05, d);
  if (glass) { const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.6), new THREE.MeshStandardMaterial({ color: '#cfe8ff', transparent: true, opacity: 0.25, roughness: 0.05 })); gl.position.set(0, 1.45, 0.03); d.add(gl); box(0.5, 0.04, 0.03, '#f6f1e6', 0, 1.77, 0.03, d, false); box(0.5, 0.04, 0.03, '#f6f1e6', 0, 1.13, 0.03, d, false); box(0.04, 0.66, 0.03, '#f6f1e6', -0.23, 1.45, 0.03, d, false); box(0.04, 0.66, 0.03, '#f6f1e6', 0.23, 1.45, 0.03, d, false); d.userData.glassY = 1.45; }
  return d;
}
function poster(g, x, y, z, w, h, drawFn, rotY = 0) {
  const t = canvasTex(256, Math.round(256 * h / w), drawFn);
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), texMat(t, 0.9)); p.position.set(x, y, z); p.rotation.y = rotY; g.add(p); return p;
}

// ---------- props ----------
export function snowGlobe() {
  const g = new THREE.Group();
  const base = cyl(0.07, 0.085, 0.06, M('#6a3a22', 0.5), 0, 0.03, 0, g, 24);
  const glass = new THREE.Mesh(new THREE.SphereGeometry(0.09, 28, 20), new THREE.MeshPhysicalMaterial({ color: '#dff4ff', transparent: true, opacity: 0.35, roughness: 0.02, metalness: 0, clearcoat: 1 }));
  glass.position.y = 0.14; g.add(glass);
  const house = new THREE.Group(); house.position.y = 0.09; g.add(house);
  box(0.06, 0.045, 0.05, M('#f0d8b0'), 0, 0.025, 0, house); const roof = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.04, 4), M('#c03030')); roof.position.y = 0.065; roof.rotation.y = Math.PI / 4; house.add(roof);
  const flakes = new THREE.Group(); flakes.position.y = 0.14; g.add(flakes);
  const r = rand(11); for (let i = 0; i < 40; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.004, 4, 3), new THREE.MeshBasicMaterial({ color: '#ffffff' })); f.userData.p = [r() * 6.28, r() * 0.07, r() * 6.28, r()]; flakes.add(f); }
  g.userData.flakes = flakes;
  g.userData.spin = (t, amt) => { flakes.children.forEach((f, i) => { const [a, rr, b, k] = f.userData.p; const sp = amt * (1.5 + k); const ang = a + t * sp; f.position.set(Math.cos(ang) * rr, (amt > 0.05 ? Math.sin(b + t * sp * 1.3) * 0.06 : -0.06 + ((k * 0.02 + 0) )), Math.sin(ang) * rr); }); };
  g.userData.spin(0, 0);
  const label = new THREE.Mesh(new THREE.PlaneGeometry(0.08, 0.025), new THREE.MeshStandardMaterial({ map: canvasTex(256, 80, (c) => { c.fillStyle = '#f4ead0'; c.fillRect(0, 0, 256, 80); c.fillStyle = '#5a3a2a'; c.font = '34px Kalam'; c.fillText('Mamie O.', 30, 52); }) }));
  label.position.set(0, 0.03, 0.084); g.add(label);
  return g;
}
export function phoneProp(screenDraw) {
  const g = new THREE.Group();
  rb(0.075, 0.15, 0.012, 0.01, '#1a1a24', 0, 0, 0, g);
  const t = canvasTex(150, 300, screenDraw || ((c) => { c.fillStyle = '#4a7aff'; c.fillRect(0, 0, 150, 300); }));
  const s = new THREE.Mesh(new THREE.PlaneGeometry(0.066, 0.138), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); s.position.z = 0.0065; g.add(s);
  g.userData.tex = t; return g;
}
export function notebookProp() {
  const g = new THREE.Group();
  box(0.21, 0.015, 0.29, M('#3a7ad0'), 0, 0, 0, g);
  const t = canvasTex(210, 290, (c) => { c.fillStyle = '#fbfbf4'; c.fillRect(0, 0, 210, 290); c.strokeStyle = '#a8c8ff'; for (let i = 0; i < 18; i++) { c.beginPath(); c.moveTo(0, 20 + i * 15); c.lineTo(210, 20 + i * 15); c.stroke(); } c.strokeStyle = '#ff8a8a'; c.beginPath(); c.moveTo(24, 0); c.lineTo(24, 290); c.stroke(); });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(0.2, 0.28), texMat(t)); p.rotation.x = -Math.PI / 2; p.position.y = 0.009; g.add(p);
  return g;
}
export function croissantBox() {
  const g = new THREE.Group();
  box(0.34, 0.08, 0.24, M('#f2e2c8'), 0, 0.04, 0, g);
  for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.022, 8, 14, Math.PI * 1.2), M('#d89038', 0.6)); c.position.set(-0.11 + i * 0.075, 0.095, 0); c.rotation.x = -Math.PI / 2; g.add(c); }
  return g;
}
export function heelsProp() {
  const g = new THREE.Group();
  for (const x of [-0.04, 0.04]) { rb(0.06, 0.04, 0.16, 0.015, '#151018', x, 0, 0, g); cyl(0.008, 0.006, 0.07, '#151018', x, -0.04, -0.06, g, 8); }
  return g;
}
export function photoProp() {
  const t = canvasTex(256, 200, (c) => {
    c.fillStyle = '#f4efe2'; c.fillRect(0, 0, 256, 200); c.fillStyle = '#d8c8a8'; c.fillRect(12, 12, 232, 150);
    // girl with bun, sad, holding report card
    c.fillStyle = '#fbf7f4'; c.strokeStyle = '#2a1838'; c.lineWidth = 4; c.beginPath(); c.arc(128, 70, 34, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#4a2a20'; c.beginPath(); c.arc(128, 52, 30, Math.PI, 0); c.fill(); c.beginPath(); c.arc(128, 24, 12, 0, 7); c.fill();
    c.fillStyle = '#2a1838'; c.fillRect(110, 68, 10, 4); c.fillRect(136, 68, 10, 4); c.beginPath(); c.arc(128, 92, 8, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
    c.fillStyle = '#8c6a9a'; c.fillRect(98, 104, 60, 50); c.fillStyle = '#fff'; c.fillRect(150, 110, 60, 40); c.fillStyle = '#d0203a'; c.font = 'bold 22px Inter'; c.fillText('4/20', 154, 138);
    c.fillStyle = '#5a4a3a'; c.font = '20px Kalam'; c.fillText('1994', 100, 188);
  });
  const g = new THREE.Group(); const p = new THREE.Mesh(new THREE.PlaneGeometry(0.15, 0.117), texMat(t, 0.6)); g.add(p); g.userData.tex = t; return g;
}

// ---------- sets ----------
export const SETS = {};

function setBase(name, offset, light) { const g = new THREE.Group(); g.name = name; g.position.set(...offset); g.userData.light = light; g.userData.dyn = {}; return g; }

SETS.kitchen = () => {
  const g = setBase('kitchen', [0, 0, 0], { sky: '#fff3dc', ground: '#a88a6a', hemi: 1.1, sun: [3, 6, 4], sunC: '#fff1d6', sunI: 2.4, fill: 0.5 });
  const W = 7, D = 6, H = 2.8;
  room(g, W, D, H, { floorMat: texMat(tileTex('#efe9dd', '#3d4a5c', 10, '#9a9488'), 0.6), wallMat: texMat(wallpaperTex('#f1e1c3', '#e4cea8', 'leaves'), 0.95), dado: 1.0, dadoColor: '#a8c4b0' });
  // back counter & cabinets
  const cab = '#7fae9a';
  box(3.2, 0.9, 0.62, cab, -1.4, 0.45, -D / 2 + 0.31, g); box(3.24, 0.05, 0.66, '#e8e2d6', -1.4, 0.92, -D / 2 + 0.33, g);
  for (let i = 0; i < 5; i++) { box(0.6, 0.8, 0.02, shade(cab, 6), -2.68 + i * 0.64, 0.45, -D / 2 + 0.63, g); box(0.14, 0.02, 0.03, '#d8d0c0', -2.68 + i * 0.64, 0.78, -D / 2 + 0.65, g); }
  box(3.2, 0.7, 0.36, cab, -1.4, 1.95, -D / 2 + 0.18, g);
  for (let i = 0; i < 5; i++) box(0.6, 0.64, 0.02, shade(cab, 6), -2.68 + i * 0.64, 1.95, -D / 2 + 0.37, g);
  // backsplash tiles
  const bs = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 0.66), texMat(tileTex('#ffffff', '#f2f6f8', 12, '#c8d2d8'), 0.4)); bs.position.set(-1.4, 1.27, -D / 2 + 0.005); g.add(bs);
  // sink + toaster + kettle
  box(0.5, 0.04, 0.4, M('#c8ccd0', 0.3, 0.6), -0.6, 0.93, -D / 2 + 0.33, g);
  cyl(0.015, 0.015, 0.3, M('#c8ccd0', 0.3, 0.8), -0.6, 1.08, -D / 2 + 0.12, g);
  const toaster = new THREE.Group(); toaster.position.set(-2.2, 0.95, -D / 2 + 0.33); g.add(toaster);
  rb(0.3, 0.2, 0.18, 0.04, M('#d84a3a', 0.35, 0.2), 0, 0.1, 0, toaster);
  const toasts = []; for (const x of [-0.05, 0.05]) { const tt = rb(0.035, 0.14, 0.12, 0.012, '#d8a058', x, 0.16, 0, toaster); toasts.push(tt); }
  g.userData.dyn.toasts = toasts;
  const kettle = cyl(0.08, 0.1, 0.2, M('#f0f0f0', 0.3), -1.0, 1.05, -D / 2 + 0.3, g);
  box(0.62, 0.012, 0.5, M('#1a1a1e', 0.3), -1.62, 0.952, -D / 2 + 0.36, g, false);
  // fridge with rules
  const fr = new THREE.Group(); fr.position.set(0.85, 0, -D / 2 + 0.38); g.add(fr);
  rb(0.85, 1.9, 0.72, 0.06, M('#f4f4f0', 0.35), 0, 0.95, 0, fr);
  box(0.03, 0.5, 0.03, M('#c0c0c0', 0.3, 0.8), -0.36, 1.25, 0.38, fr); box(0.03, 0.35, 0.03, M('#c0c0c0', 0.3, 0.8), -0.36, 0.55, 0.38, fr);
  box(0.84, 0.012, 0.01, '#d0d0cc', 0, 0.85, 0.365, fr, false);
  const rules = canvasTex(512, 720, () => {});
  const rp = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.59), new THREE.MeshStandardMaterial({ map: rules, roughness: 0.9 })); rp.position.set(0.08, 1.28, 0.368); rp.rotation.z = -0.03; fr.add(rp);
  sph(0.025, M('#e03a3a'), 0.08, 1.56, 0.375, fr);
  for (const [x, y, c] of [[0.3, 1.7, '#3ab0e0'], [-0.25, 0.4, '#f0c030'], [0.25, 0.6, '#5ac05a']]) sph(0.03, M(c), x, y, 0.37, fr);
  g.userData.dyn.rules = rules; g.userData.dyn.fridge = fr;
  // window
  const sky = skyTex('#9fd2ff', '#e8f6ff', (c, w, h) => { c.fillStyle = '#ffffff'; for (const [x, y] of [[60, 70], [170, 50]]) { c.beginPath(); c.ellipse(x, y, 40, 16, 0, 0, 7); c.fill(); } c.fillStyle = '#c9b49a'; c.fillRect(0, 170, 256, 86); c.fillStyle = '#b39a7a'; for (let i = 0; i < 6; i++) c.fillRect(i * 44 + 6, 150 - (i % 3) * 20, 34, 120); c.fillStyle = '#7aa6c8'; for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) c.fillRect(i * 44 + 12, 160 - (i % 3) * 20 + j * 22, 8, 10); });
  windowOn(g, 2.3, 1.6, -D / 2 + 0.01, 1.5, 1.2, sky);
  box(1.7, 0.04, 0.2, '#f8f4ec', 2.3, 0.98, -D / 2 + 0.1, g);
  plant(g, 2.75, -D / 2 + 0.15, 0.55, 1.0);
  // curtains
  for (const sx of [-1, 1]) { const c = box(0.3, 1.5, 0.04, M('#e86a5a', 0.9), 2.3 + sx * 0.95, 1.55, -D / 2 + 0.12, g, false); }
  // table + chairs
  const tb = new THREE.Group(); tb.position.set(0.2, 0, 0.3); g.add(tb);
  table(tb, 0, 0, 1.6, 1.0, 0.76, '#b07a4a', texMat(woodTex(), 0.7));
  const cloth = box(0.5, 0.005, 1.02, M('#f0f0f0'), 0, 0.79, 0, tb, false);
  chair(tb, -0.5, -0.75, 0); chair(tb, 0.5, -0.75, 0); chair(tb, -0.5, 0.75, Math.PI); chair(tb, 0.5, 0.75, Math.PI); chair(tb, -1.05, 0, Math.PI / 2);
  // breakfast items
  for (const [x, z] of [[-0.45, -0.25], [0.45, -0.25], [-0.45, 0.25], [0.45, 0.25]]) { cyl(0.11, 0.11, 0.015, M('#ffffff', 0.3), x, 0.79, z, tb); cyl(0.04, 0.035, 0.08, M(['#e05a4a', '#4a8ae0', '#f0c040', '#5ac07a'][(x > 0) * 2 + (z > 0)], 0.4), x + 0.16, 0.83, z, tb); }
  const bread = rb(0.25, 0.1, 0.12, 0.04, '#d89a50', -0.1, 0.83, 0.05, tb);
  const globe = snowGlobe(); globe.position.set(0.12, 0.785, 0.02); tb.add(globe); g.userData.dyn.globe = globe; g.userData.dyn.table = tb;
  // hanging lamp, clock, frames
  lampHanging(g, 0.2, 2.1, 0.3, '#e0a83a');
  g.userData.dyn.clock = clock(g, -1.4, 2.45, -D / 2 + 0.01, 0, 6 + 58 / 60);
  frameArt(g, -3.48, 1.6, -0.6, 0.6, 0.45, (c, w, h) => { c.fillStyle = '#bfe0f4'; c.fillRect(0, 0, w, h); c.fillStyle = '#4aa05a'; c.fillRect(0, h * 0.6, w, h); c.fillStyle = '#ffd040'; c.beginPath(); c.arc(w * 0.75, h * 0.3, 22, 0, 7); c.fill(); }, Math.PI / 2);
  frameArt(g, -3.48, 1.65, 0.6, 0.45, 0.55, (c, w, h) => { c.fillStyle = '#f4e4d4'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2a1838'; c.lineWidth = 4; c.fillStyle = '#fff'; for (const [x, y, r] of [[80, 120, 28], [150, 110, 32], [120, 190, 22]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.stroke(); } }, Math.PI / 2);
  door(g, 3.48, 1.6, -Math.PI / 2, '#f1ebe0');
  // mirror (hallway side wall)
  const mir = new THREE.Group(); mir.position.set(3.47, 1.45, -0.9); mir.rotation.y = -Math.PI / 2; g.add(mir);
  box(0.7, 1.1, 0.04, '#c8a050', 0, 0, 0, mir, false);
  const mm = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 1.0), new THREE.MeshStandardMaterial({ color: '#d8e8f0', roughness: 0.05, metalness: 0.9 })); mm.position.z = 0.025; mir.add(mm);
  // cat bowl
  cyl(0.1, 0.08, 0.05, M('#e05a8a', 0.4), 2.6, 0.025, 1.6, g);
  // toys / bag on floor
  rb(0.4, 0.45, 0.18, 0.06, '#2a2a3a', -2.6, 0.22, 1.4, g);
  return g;
};

SETS.bedroom = () => {
  const g = setBase('bedroom', [40, 0, 0], { sky: '#dfe6ff', ground: '#6a5a7a', hemi: 0.9, sun: [-3, 5, 4], sunC: '#ffe6c4', sunI: 2.0, fill: 0.45 });
  const W = 5.5, D = 5, H = 2.7;
  room(g, W, D, H, { floorMat: texMat(woodTex('#a8784c', '#7a5030'), 0.7), wallMat: texMat(wallpaperTex('#c9d8f0', '#b8cbe8', 'stripes'), 0.95) });
  // bed
  const bed = new THREE.Group(); bed.position.set(-1.55, 0, -0.9); g.add(bed);
  box(1.1, 0.35, 2.1, '#6a4a30', 0, 0.2, 0, bed); box(1.1, 0.8, 0.08, '#6a4a30', 0, 0.45, -1.05, bed);
  rb(1.04, 0.18, 2.0, 0.06, '#f4f4f8', 0, 0.45, 0.02, bed);
  rb(1.08, 0.12, 1.4, 0.05, '#3a7ad0', 0, 0.56, 0.32, bed);
  rb(0.6, 0.14, 0.34, 0.06, '#ffffff', 0, 0.6, -0.78, bed);
  g.userData.dyn.bed = bed;
  const topBl = rb(1.12, 0.1, 1.3, 0.05, '#3a7ad0', 0, 0.86, 0.35, bed); topBl.visible = false; g.userData.dyn.topBlanket = topBl;
  // nightstand + alarm clock
  box(0.45, 0.5, 0.4, '#8a6040', -0.78, 0.25, -1.75, g);
  const alarm = new THREE.Group(); alarm.position.set(-0.78, 0.5, -1.72); g.add(alarm);
  rb(0.22, 0.12, 0.08, 0.02, '#202028', 0, 0.06, 0, alarm);
  const at = canvasTex(256, 128, () => {}); const ap = new THREE.Mesh(new THREE.PlaneGeometry(0.19, 0.095), new THREE.MeshBasicMaterial({ map: at, toneMapped: false })); ap.position.set(0, 0.06, 0.041); alarm.add(ap);
  g.userData.dyn.alarm = at;
  // desk + lamp + chair
  const desk = table(g, 1.7, -1.9, 1.4, 0.65, 0.75, '#e8e2d6');
  const lamp = new THREE.Group(); lamp.position.set(2.15, 0.77, -2.05); g.add(lamp);
  cyl(0.07, 0.09, 0.03, '#f0c030', 0, 0.015, 0, lamp); cyl(0.012, 0.012, 0.4, '#f0c030', 0, 0.22, 0, lamp); const ls = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.14, 16, 1, true), new THREE.MeshStandardMaterial({ color: '#f0c030', side: 2 })); ls.position.set(0.05, 0.42, 0.05); ls.rotation.z = 0.6; lamp.add(ls);
  chair(g, 1.6, -1.35, Math.PI, '#3a7ad0');
  // books on desk, monitor
  for (let i = 0; i < 4; i++) box(0.05, 0.25, 0.18, ['#c03a3a', '#3a9a5a', '#e0b030', '#8a4ab0'][i], 1.15 + i * 0.055, 0.9, -2.05, g);
  rb(0.55, 0.34, 0.03, 0.02, '#1a1a22', 1.75, 1.05, -2.1, g);
  // window
  const sky = skyTex('#7fb2ff', '#ffd8a8', (c, w, h) => { c.fillStyle = '#fff2c0'; c.beginPath(); c.arc(190, 190, 26, 0, 7); c.fill(); c.fillStyle = '#9a8aa8'; for (let i = 0; i < 7; i++) c.fillRect(i * 38, 170 - (i % 4) * 18, 30, 120); });
  windowOn(g, 0.5, 1.6, -D / 2 + 0.01, 1.2, 1.1, sky);
  for (const sx of [-1, 1]) box(0.25, 1.4, 0.04, M('#f4d26a', 0.9), 0.5 + sx * 0.78, 1.6, -D / 2 + 0.1, g, false);
  // posters
  poster(g, -1.5, 1.85, -D / 2 + 0.01, 0.6, 0.8, (c, w, h) => { c.fillStyle = '#1a1a3a'; c.fillRect(0, 0, w, h); c.fillStyle = '#ffd040'; c.font = 'bold 40px Archivo'; c.fillText('GOAL', 40, 70); c.fillStyle = '#4ae07a'; c.beginPath(); c.arc(128, 200, 60, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(128, 200, 30, 0, 7); c.fill(); });
  poster(g, -2.74, 1.7, 0.6, 0.7, 0.5, (c, w, h) => { c.fillStyle = '#e04a6a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 44px Archivo'; c.fillText('ROCK', 50, 110); }, Math.PI / 2);
  bookshelf(g, 2.6, 0.6, 1.0, 1.7, -Math.PI / 2);
  door(g, 2.73, 1.6, -Math.PI / 2, '#f1ebe0');
  // rug
  const rug = new THREE.Mesh(new THREE.CircleGeometry(1.0, 40), M('#e07a5a', 1)); rug.rotation.x = -Math.PI / 2; rug.position.set(0.3, 0.005, 0.6); rug.receiveShadow = true; g.add(rug);
  // clothes pile & backpack
  rb(0.42, 0.45, 0.2, 0.07, '#2a2a3a', 0.9, 0.22, -1.4, g);
  // mess (shown on demand): plates, sock on the lamp, clothes
  const mess = new THREE.Group(); g.add(mess); mess.visible = false; g.userData.dyn.mess = mess;
  for (const [x, y, z] of [[1.35, 0.78, -1.75], [0.2, 0.02, 0.9], [-0.6, 0.02, 0.2]]) { cyl(0.13, 0.11, 0.025, '#f4f4f0', x, y, z, mess); sph(0.05, '#c8a040', x + 0.03, y + 0.03, z, mess).scale.set(1, 0.35, 0.8); }
  { const so = rb(0.09, 0.2, 0.05, 0.03, '#e8e8e0', 2.2, 1.2, -2.0, mess); so.rotation.z = 0.9; box(0.1, 0.05, 0.055, '#d03a3a', 2.28, 1.27, -2.0, mess).rotation.z = 0.9; }
  for (let i = 0; i < 5; i++) { const cl_ = rb(0.35, 0.06, 0.28, 0.03, ['#3a6ad0', '#d04a3a', '#2a2a3a', '#e0b030', '#4aa060'][i], -0.2 + i * 0.35, 0.03 + (i % 2) * 0.03, 0.4 + (i % 3) * 0.3, mess); cl_.rotation.y = i * 0.7; }
  return g;
};

SETS.office = () => {
  const g = setBase('office', [80, 0, 0], { sky: '#e8f2ff', ground: '#8a8f9a', hemi: 1.2, sun: [4, 7, 5], sunC: '#ffffff', sunI: 2.0, fill: 0.55 });
  const W = 12, D = 10, H = 3.0;
  room(g, W, D, H, { floorMat: texMat(tileTex('#8a93a3', '#7f8899', 6, '#6f7787'), 0.85), wall: '#eef0f2' });
  // big windows on back wall with skyline
  const sky = skyTex('#8cc4ff', '#e6f4ff', (c, w, h) => { const r = rand(5); for (let i = 0; i < 14; i++) { c.fillStyle = ['#8fa2b8', '#a4b4c8', '#7a8ea6'][i % 3]; const bh = 60 + r() * 140; c.fillRect(i * 19, h - bh, 17, bh); c.fillStyle = '#d6e6f6'; for (let y = h - bh + 6; y < h; y += 10) c.fillRect(i * 19 + 3, y, 11, 4); } });
  for (let i = 0; i < 4; i++) windowOn(g, -4.2 + i * 2.8, 1.65, -D / 2 + 0.01, 2.4, 1.9, sky, 0, '#3a3f48', false);
  // desks rows
  const scr = [];
  for (let r_ = 0; r_ < 2; r_++) for (let c_ = 0; c_ < 3; c_++) {
    const x = -4 + c_ * 3, z = -1.6 + r_ * 2.6;
    const dg = new THREE.Group(); dg.position.set(x, 0, z); g.add(dg);
    box(1.8, 0.04, 0.8, '#f2f2ee', 0, 0.74, 0, dg); box(0.04, 0.74, 0.7, '#9aa0a8', -0.86, 0.37, 0, dg); box(0.04, 0.74, 0.7, '#9aa0a8', 0.86, 0.37, 0, dg);
    box(1.8, 0.4, 0.03, '#5a8f9a', 0, 0.96, -0.4, dg);
    const st = canvasTex(320, 200, (c) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, 320, 200); c.fillStyle = '#2a7a3a'; c.fillRect(0, 0, 320, 24); c.fillStyle = '#ddd'; for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) c.strokeRect(10 + j * 60, 34 + i * 20, 60, 20); });
    const mon = new THREE.Group(); mon.position.set(0, 0.76, -0.15); dg.add(mon);
    rb(0.62, 0.38, 0.03, 0.015, '#1a1a22', 0, 0.36, 0, mon); cyl(0.02, 0.02, 0.17, '#2a2a30', 0, 0.09, -0.02, mon); box(0.2, 0.015, 0.14, '#2a2a30', 0, 0.007, 0, mon);
    const sp = new THREE.Mesh(new THREE.PlaneGeometry(0.57, 0.33), new THREE.MeshBasicMaterial({ map: st, toneMapped: false })); sp.position.set(0, 0.36, 0.017); mon.add(sp);
    box(0.4, 0.015, 0.14, '#2a2a30', 0, 0.77, 0.15, dg);
    chair(dg, 0, 0.6, Math.PI, '#3a3f48', 0.48);
    for (let k = 0; k < 3; k++) box(0.22, 0.03, 0.3, ['#fff', '#f4f0e0', '#e8f0ff'][k], 0.6, 0.775 + k * 0.03, 0.05, dg);
    cyl(0.04, 0.035, 0.1, M('#e05a4a'), -0.6, 0.8, 0.1, dg);
    scr.push({ tex: st, x, z });
  }
  g.userData.dyn.screens = scr;
  // photocopier
  const pc = new THREE.Group(); pc.position.set(4.9, 0, -3.6); g.add(pc);
  rb(0.9, 1.0, 0.7, 0.04, '#d8dade', 0, 0.5, 0, pc); box(0.8, 0.1, 0.6, '#b8bcc4', 0, 1.05, 0, pc); box(0.3, 0.04, 0.2, '#2a2a30', 0.25, 1.11, 0.25, pc);
  g.userData.dyn.copier = pc;
  // boss glass office (right back)
  const bo = new THREE.Group(); bo.position.set(4.0, 0, 2.2); g.add(bo);
  const glassM = new THREE.MeshStandardMaterial({ color: '#d8ecff', transparent: true, opacity: 0.18, roughness: 0.05 });
  const gw = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 2.6), glassM); gw.position.set(-0.2, 1.3, -1.2); gw.visible = false; bo.add(gw);
  // projector screen (meeting area on left wall)
  const graph = canvasTex(640, 400, () => {});
  const scrn = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.5), new THREE.MeshBasicMaterial({ map: graph, toneMapped: false })); scrn.position.set(-5.97, 1.6, 2.5); scrn.rotation.y = Math.PI / 2; g.add(scrn);
  box(0.06, 0.05, 2.6, '#333', -5.95, 2.38, 2.5, g);
  g.userData.dyn.graph = graph;
  // meeting table
  table(g, -4.1, 2.5, 1.2, 2.6, 0.75, '#d8d4cc');
  for (const z of [1.7, 2.5, 3.3]) { chair(g, -4.95, z, Math.PI / 2, '#3a3f48', 0.48); chair(g, -3.25, z, -Math.PI / 2, '#3a3f48', 0.48); }
  // ceiling light panels
  for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const lp = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.6), new THREE.MeshBasicMaterial({ color: '#ffffff' })); lp.rotation.x = Math.PI / 2; lp.position.set(-3 + i * 3, 2.98, -1.5 + j * 3); g.add(lp); }
  plant(g, -5.4, -4.3, 1.1); plant(g, 5.4, 0.5, 1.0); plant(g, 1.4, -4.3, 0.9);
  // water cooler
  cyl(0.18, 0.18, 0.9, '#e8e8ec', 2.6, 0.45, -4.4, g); cyl(0.15, 0.15, 0.4, M('#8ac8ff', 0.1), 2.6, 1.1, -4.4, g);
  // coffee corner
  box(1.1, 0.9, 0.55, '#c8ccd2', 3.9, 0.45, -4.65, g); box(1.14, 0.04, 0.6, '#e8e4dc', 3.9, 0.92, -4.65, g);
  { const cm = coffeeMachineProp(); cm.position.set(3.7, 0.94, -4.68); g.add(cm); for (let i = 0; i < 3; i++) { const cu = cupProp(); cu.position.set(4.15 + i * 0.1, 0.94, -4.55); g.add(cu); } }
  // drawer unit for mom's desk (dyn)
  g.userData.dyn.momDesk = scr[1];
  const dwu = new THREE.Group(); dwu.position.set(-0.4, 0, -1.6); g.add(dwu);
  box(0.42, 0.62, 0.6, '#c8ccd2', 0, 0.31, 0, dwu);
  const drw = new THREE.Group(); dwu.add(drw); box(0.4, 0.17, 0.58, '#d8dce2', 0, 0.5, 0.02, drw); box(0.14, 0.025, 0.03, '#444', 0, 0.52, 0.32, drw);
  for (let i = 0; i < 5; i++) box(0.3, 0.004, 0.42, '#ffffff', 0, 0.45 + i * 0.012, 0.0, drw, false);
  g.userData.dyn.drawer = drw;
  // wall logo
  poster(g, 0, 2.55, -D / 2 + 0.02, 2.2, 0.35, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a7a3a'; c.font = 'bold 26px Archivo'; c.fillText('COMPTA PLUS', 30, 30); });
  return g;
};

SETS.classroom = () => {
  const g = setBase('classroom', [120, 0, 0], { sky: '#fff6e6', ground: '#9a8a6a', hemi: 1.15, sun: [-5, 6, 3], sunC: '#fff0d8', sunI: 2.3, fill: 0.5 });
  const W = 9, D = 8, H = 3.0;
  room(g, W, D, H, { floorMat: texMat(woodTex('#c49a6a', '#9a7048'), 0.75), wall: '#f2e6c8', dado: 1.1, dadoColor: '#d8c49a' });
  // chalkboard
  const board = canvasTex(1024, 400, () => {});
  box(4.4, 1.6, 0.06, '#7a5a3a', 0, 1.75, -D / 2 + 0.03, g, false);
  const bp = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 1.45), new THREE.MeshStandardMaterial({ map: board, roughness: 0.95 })); bp.position.set(0, 1.75, -D / 2 + 0.065); g.add(bp);
  box(4.2, 0.04, 0.1, '#8a6a4a', 0, 0.98, -D / 2 + 0.1, g);
  g.userData.dyn.board = board;
  // teacher desk
  const td = new THREE.Group(); td.position.set(-2.4, 0, -2.6); g.add(td);
  box(1.6, 0.75, 0.75, '#8a5a34', 0, 0.375, 0, td); box(1.66, 0.05, 0.8, '#a8784c', 0, 0.77, 0, td);
  for (let k = 0; k < 4; k++) box(0.22, 0.02, 0.3, '#fbfbf4', -0.4 + k * 0.03, 0.81 + k * 0.02, 0.05, td);
  cyl(0.05, 0.04, 0.12, M('#3a6ac0'), 0.5, 0.86, 0, td);
  chair(td, 0, -0.6, 0, '#5a3a24');
  g.userData.dyn.teacherDesk = td;
  // student desks 3 cols x 4 rows
  const desks = [];
  for (let r_ = 0; r_ < 4; r_++) for (let c_ = 0; c_ < 3; c_++) {
    const x = -2.4 + c_ * 2.4, z = -0.9 + r_ * 1.35;
    const dg = new THREE.Group(); dg.position.set(x, 0, z); g.add(dg);
    box(1.3, 0.04, 0.55, '#d8b080', 0, 0.72, 0, dg); box(1.3, 0.3, 0.02, '#5a8aa0', 0, 0.55, -0.26, dg);
    for (const sx of [-1, 1]) box(0.04, 0.72, 0.04, '#4a6a80', sx * 0.6, 0.36, 0, dg);
    chair(dg, -0.32, 0.45, Math.PI, '#5a8aa0', 0.44); chair(dg, 0.32, 0.45, Math.PI, '#5a8aa0', 0.44);
    if ((r_ + c_) % 2) box(0.2, 0.02, 0.28, '#fbfbf4', -0.3, 0.75, 0, dg);
    desks.push(dg);
  }
  g.userData.dyn.desks = desks;
  // windows left wall
  const sky = skyTex('#a8d4ff', '#eaf6ff', (c, w, h) => { c.fillStyle = '#4a9a4a'; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(i * 60 + 20, 200, 40, 0, 7); c.fill(); } c.fillStyle = '#6a4a2a'; for (let i = 0; i < 5; i++) c.fillRect(i * 60 + 16, 200, 8, 60); });
  g.userData.dyn.sky = sky;
  for (let i = 0; i < 3; i++) windowOn(g, -W / 2 + 0.01, 1.7, -2.4 + i * 2.4, 1.6, 1.3, sky, Math.PI / 2);
  // door with glass on right wall
  // right wall rebuilt with a real door opening (z 2.05..3.15) and a corridor behind it
  g.children.filter(o => o.isMesh && o.geometry.type === 'PlaneGeometry' && Math.abs(o.position.x - W / 2) < 0.01 && Math.abs(o.position.y - H / 2) < 0.01).forEach(o => g.remove(o));
  const wm = M('#f2e6c8', 0.95);
  const wpl = (z0, z1, y0, y1) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(z1 - z0, y1 - y0), wm); m.position.set(W / 2, (y0 + y1) / 2, (z0 + z1) / 2); m.rotation.y = -Math.PI / 2; m.receiveShadow = true; g.add(m); };
  wpl(-D / 2, 2.05, 0, H); wpl(3.15, D / 2, 0, H); wpl(2.05, 3.15, 2.12, H);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(D, H), new THREE.MeshStandardMaterial({ color: '#2a2e3a', side: THREE.DoubleSide })); back.position.set(W / 2, H / 2, 0); back.rotation.y = Math.PI / 2; back.position.x = W / 2 + 0.03; back.visible = false; g.add(back);
  const cf = new THREE.Mesh(new THREE.PlaneGeometry(3, D), M('#9aa4b0', 0.7)); cf.rotation.x = -Math.PI / 2; cf.position.set(W / 2 + 1.5, 0.002, 0); g.add(cf);
  const cw = new THREE.Mesh(new THREE.PlaneGeometry(D, H), M('#c8d8e0', 0.9)); cw.position.set(W / 2 + 2.6, H / 2, 0); cw.rotation.y = -Math.PI / 2; g.add(cw);
  for (let i = 0; i < 8; i++) { box(0.5, 1.8, 0.45, ['#3a7ad0', '#3a8a9a'][i % 2], W / 2 + 2.35, 0.9, -2.5 + i * 0.55, g); box(0.02, 1.7, 0.3, '#2a2a40', W / 2 + 2.12, 0.9, -2.5 + i * 0.55, g, false); }
  const cl_ = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.3), new THREE.MeshBasicMaterial({ color: '#fffbe8' })); cl_.rotation.x = Math.PI / 2; cl_.position.set(W / 2 + 1.3, 2.98, 2.6); g.add(cl_);
  const ceil2 = new THREE.Mesh(new THREE.PlaneGeometry(3, D), M('#f4f2ea', 1)); ceil2.rotation.x = Math.PI / 2; ceil2.position.set(W / 2 + 1.5, H, 0); g.add(ceil2);
  // door frame + leaf with glass hole, hinged at z=2.1
  box(0.1, 0.08, 1.2, '#f6f1e6', W / 2, 2.14, 2.6, g, false); box(0.1, 2.12, 0.07, '#f6f1e6', W / 2, 1.06, 2.03, g, false); box(0.1, 2.12, 0.07, '#f6f1e6', W / 2, 1.06, 3.17, g, false);
  const hinge = new THREE.Group(); hinge.position.set(W / 2, 0, 2.08); g.add(hinge);
  const leaf = '#3a7a9a', lz = (z) => z + 0.5;
  box(0.05, 1.12, 1.0, leaf, 0, 0.56, lz(0), hinge); box(0.05, 0.36, 1.0, leaf, 0, 1.92, lz(0), hinge);
  box(0.05, 0.62, 0.29, leaf, 0, 1.43, lz(-0.355), hinge); box(0.05, 0.62, 0.29, leaf, 0, 1.43, lz(0.355), hinge);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.62), new THREE.MeshStandardMaterial({ color: '#d8f0ff', transparent: true, opacity: 0.18, roughness: 0.02 })); gl.position.set(-0.03, 1.43, lz(0)); gl.rotation.y = -Math.PI / 2; hinge.add(gl);
  sph(0.035, M('#d8c070', 0.3, 0.8), -0.05, 1.0, lz(0.38), hinge);
  g.userData.dyn.door = hinge;
  // visitor chairs in front of the teacher desk
  chair(g, -2.4, -1.75, Math.PI, '#5a3a24'); chair(g, -1.75, -1.75, Math.PI, '#5a3a24');
  // posters & clock
  poster(g, 3.0, 1.8, -D / 2 + 0.01, 0.9, 0.65, (c, w, h) => { c.fillStyle = '#fff8e0'; c.fillRect(0, 0, w, h); c.fillStyle = '#c03a3a'; c.font = 'bold 26px Archivo'; c.fillText('π = 3,14', 30, 50); c.strokeStyle = '#3a6ac0'; c.lineWidth = 4; c.beginPath(); c.arc(128, 120, 40, 0, 7); c.stroke(); });
  poster(g, W / 2 - 0.01, 1.8, -1.2, 1.0, 0.7, (c, w, h) => { c.fillStyle = '#e8f4ff'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a4a8a'; c.font = 'bold 22px Archivo'; c.fillText('THÉORÈME', 40, 40); c.fillText('DE PYTHAGORE', 20, 70); c.strokeStyle = '#c03a3a'; c.lineWidth = 4; c.beginPath(); c.moveTo(60, 160); c.lineTo(200, 160); c.lineTo(60, 90); c.closePath(); c.stroke(); }, -Math.PI / 2);
  clock(g, 2.0, 2.6, -D / 2 + 0.01, 0, 10.3);
  bookshelf(g, -W / 2 + 0.2, 3.0, 1.2, 1.4, Math.PI / 2);
  plant(g, 3.9, -3.5, 0.9);
  // ceiling lights
  for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const lp = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.3), new THREE.MeshBasicMaterial({ color: '#fffdf4' })); lp.rotation.x = Math.PI / 2; lp.position.set(-1.6 + i * 3.2, 2.98, -1.5 + j * 3); g.add(lp); }
  return g;
};

SETS.canteen = () => {
  const g = setBase('canteen', [160, 0, 0], { sky: '#fff8ec', ground: '#a09078', hemi: 1.15, sun: [4, 6, 4], sunC: '#fff4e0', sunI: 2.2, fill: 0.5 });
  const W = 10, D = 8, H = 3.0;
  room(g, W, D, H, { floorMat: texMat(tileTex('#e6ddcc', '#d4c8b2', 8, '#b8ac98'), 0.6), wall: '#f6e8d0', dado: 1.2, dadoColor: '#e88a5a' });
  // serving counter
  box(6, 0.95, 0.7, '#c8ccd0', -0.5, 0.475, -D / 2 + 0.6, g); box(6, 0.05, 0.8, M('#b0b6bc', 0.3, 0.6), -0.5, 0.97, -D / 2 + 0.6, g);
  for (let i = 0; i < 5; i++) { box(0.9, 0.12, 0.5, M('#9aa0a8', 0.3, 0.7), -2.9 + i * 1.2, 1.02, -D / 2 + 0.6, g); box(0.8, 0.04, 0.4, ['#e0a030', '#7ac050', '#d85a3a', '#f0e0b0', '#a05a30'][i], -2.9 + i * 1.2, 1.08, -D / 2 + 0.6, g); }
  box(6, 0.04, 0.5, M('#dfe8ee', 0.1), -0.5, 1.5, -D / 2 + 0.6, g);
  poster(g, -0.5, 2.3, -D / 2 + 0.01, 2.6, 0.5, (c, w, h) => { c.fillStyle = '#2a4a3a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 24px Kalam'; c.fillText('Menu : frites - poisson - yaourt', 8, 32); });
  // long tables with stools
  for (let i = 0; i < 2; i++) {
    const x = -2.2 + i * 4.2;
    const t = table(g, x, 0.9, 3.2, 0.9, 0.74, '#e86a4a', '#f4f0e8');
    for (const sz of [-1, 1]) for (let k = 0; k < 4; k++) cyl(0.17, 0.15, 0.45, '#e86a4a', x - 1.2 + k * 0.8, 0.225, 0.9 + sz * 0.7, g);
    for (let k = 0; k < 3; k++) { box(0.42, 0.02, 0.3, '#5a8ac0', x - 1 + k * 1.0, 0.77, 0.9 - 0.2, g); cyl(0.09, 0.09, 0.02, M('#fff', 0.3), x - 1 + k * 1.0, 0.79, 0.9 - 0.2, g); }
  }
  const sky = skyTex('#a8d4ff', '#eaf6ff', (c, w, h) => { c.fillStyle = '#5aa04a'; c.fillRect(0, 180, 256, 80); c.fillStyle = '#d8a070'; c.fillRect(30, 120, 80, 70); c.fillStyle = '#b04a3a'; c.beginPath(); c.moveTo(20, 120); c.lineTo(70, 80); c.lineTo(120, 120); c.fill(); });
  for (let i = 0; i < 3; i++) windowOn(g, W / 2 - 0.01, 1.7, -2.2 + i * 2.2, 1.5, 1.3, sky, -Math.PI / 2);
  plant(g, -4.5, 3.3, 1.0);
  for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { const lp = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.3), new THREE.MeshBasicMaterial({ color: '#fffdf4' })); lp.rotation.x = Math.PI / 2; lp.position.set(-2 + i * 4, 2.98, -1.5 + j * 3); g.add(lp); }
  return g;
};

SETS.gym = () => {
  const g = setBase('gym', [200, 0, 0], { sky: '#f4f8ff', ground: '#a8906a', hemi: 1.2, sun: [3, 9, 5], sunC: '#ffffff', sunI: 2.0, fill: 0.55 });
  const W = 14, D = 12, H = 7;
  const fl = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#d9a866'; c.fillRect(0, 0, w, h); c.strokeStyle = '#c4904e'; c.lineWidth = 2; for (let i = 0; i < 40; i++) { c.beginPath(); c.moveTo(0, i * 26); c.lineTo(w, i * 26); c.stroke(); } c.strokeStyle = '#2a6ad0'; c.lineWidth = 8; c.strokeRect(60, 80, w - 120, h - 160); c.beginPath(); c.arc(w / 2, h / 2, 120, 0, 7); c.stroke(); c.strokeStyle = '#e03a3a'; c.beginPath(); c.moveTo(w / 2, 80); c.lineTo(w / 2, h - 80); c.stroke(); });
  room(g, W, D, H, { floorMat: texMat(fl, 0.5), wall: '#e8eef4', dado: 2.0, dadoColor: '#4a7ab0' });
  // wall bars
  for (let i = 0; i < 6; i++) { const x = -4 + i * 0.9; box(0.06, 2.6, 0.06, '#c89a5a', x - 0.35, 1.3, -D / 2 + 0.15, g); box(0.06, 2.6, 0.06, '#c89a5a', x + 0.35, 1.3, -D / 2 + 0.15, g); for (let k = 0; k < 12; k++) cyl(0.022, 0.022, 0.7, '#e0b070', x, 0.2 + k * 0.2, -D / 2 + 0.15, g, 8).rotation.z = Math.PI / 2; }
  // rope
  const rope = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 6.5, 10), M('#d8b878', 0.95)); rope.position.set(1.5, 3.75, -1.0); rope.castShadow = true; g.add(rope);
  box(1.2, 0.1, 0.1, '#888', 1.5, 6.95, -1.0, g);
  g.userData.dyn.rope = rope;
  // mats
  rb(2.0, 0.2, 1.4, 0.06, '#3a6ad0', 1.5, 0.1, -1.0, g);
  rb(2.0, 0.2, 1.4, 0.06, '#d84a4a', -3.5, 0.1, 2.5, g);
  // hoop
  box(1.8, 1.1, 0.05, '#ffffff', 5.0, 3.3, -D / 2 + 0.3, g); const hp = new THREE.Mesh(new THREE.TorusGeometry(0.25, 0.02, 8, 24), M('#e05a2a')); hp.rotation.x = Math.PI / 2; hp.position.set(5.0, 3.0, -D / 2 + 0.6); g.add(hp);
  // high windows
  const sky = skyTex('#9ccaff', '#e4f2ff');
  for (let i = 0; i < 5; i++) windowOn(g, -5 + i * 2.5, 5.6, -D / 2 + 0.01, 1.8, 1.0, sky, 0, '#3a4a5a', false);
  // benches
  box(3, 0.08, 0.35, '#c89a5a', -4, 0.45, 4.5, g); box(0.08, 0.45, 0.3, '#888', -5.3, 0.22, 4.5, g); box(0.08, 0.45, 0.3, '#888', -2.7, 0.22, 4.5, g);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) { const lp = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshBasicMaterial({ color: '#ffffff' })); lp.rotation.x = Math.PI / 2; lp.position.set(-4.5 + i * 3, 6.95, -2 + j * 4); g.add(lp); }
  return g;
};

SETS.stairs = () => {
  const g = setBase('stairs', [240, 0, 0], { sky: '#3a4a7a', ground: '#2a2a3a', hemi: 0.55, sun: [2, 6, 4], sunC: '#ffd8a0', sunI: 1.6, fill: 0.35, night: true });
  const W = 6, D = 6, H = 5.5;
  room(g, W, D, H, { floor: '#b8a890', wall: '#f0dcb8', dado: 1.0, dadoColor: '#c86a4a' });
  // stair flight rising toward back-left
  const steps = 12, sw = 1.4, rise = 0.17, run = 0.28;
  for (let i = 0; i < steps; i++) { box(sw, rise, run + 0.02, '#c8b8a0', -1.6, rise * (i + 0.5), 1.4 - i * run, g); box(sw, 0.025, run + 0.05, '#8a6a4a', -1.6, rise * (i + 1) + 0.012, 1.4 - i * run + 0.01, g); }
  box(sw + 0.6, 0.2, 1.4, '#c8b8a0', -1.6, rise * steps - 0.1, 1.4 - steps * run - 0.55, g);
  // railing
  const n = 10;
  for (let i = 0; i <= n; i++) { const z = 1.45 - i * (steps * run) / n, y = rise * (i * steps / n); box(0.03, 0.9, 0.03, '#2a2a30', -0.88, y + 0.45 + rise, z, g); }
  const rail = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, Math.hypot(steps * run, steps * rise) + 0.3, 12), M('#7a4a2a', 0.5)); rail.position.set(-0.88, rise * steps / 2 + 0.95, 1.45 - steps * run / 2); rail.rotation.x = Math.atan2(steps * run, steps * rise); g.add(rail);
  // landing floor area & elevator
  const el = new THREE.Group(); el.position.set(1.6, 0, -D / 2 + 0.05); g.add(el);
  box(1.5, 2.3, 0.1, M('#a8acb4', 0.3, 0.7), 0, 1.15, 0, el); box(0.02, 2.1, 0.12, '#6a6e78', 0, 1.05, 0.01, el);
  box(1.7, 2.5, 0.05, '#7a5a4a', 0, 1.25, -0.03, el, false);
  const ind = canvasTex(256, 96, () => {}); const ip = new THREE.Mesh(new THREE.PlaneGeometry(0.4, 0.15), new THREE.MeshBasicMaterial({ map: ind, toneMapped: false })); ip.position.set(0, 2.55, 0.06); el.add(ip);
  g.userData.dyn.elev = ind; g.userData.dyn.elevator = el;
  box(0.12, 0.25, 0.04, '#d8d8dc', 0.95, 1.2, 0.07, el); sph(0.03, new THREE.MeshBasicMaterial({ color: '#ffcc40' }), 0.95, 1.25, 0.1, el);
  // night window
  const sky = skyTex('#101a3a', '#2a3a6a', (c, w, h) => { c.fillStyle = '#fff'; const r = rand(3); for (let i = 0; i < 40; i++) c.fillRect(r() * w, r() * h * 0.6, 2, 2); c.fillStyle = '#ffeaa0'; c.beginPath(); c.arc(190, 50, 18, 0, 7); c.fill(); c.fillStyle = '#1a2040'; for (let i = 0; i < 6; i++) c.fillRect(i * 44, 160, 38, 100); c.fillStyle = '#ffd860'; for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) if ((i + j) % 3) c.fillRect(i * 44 + 6 + (j % 2) * 16, 170 + j * 20, 8, 8); });
  windowOn(g, W / 2 - 0.01, 2.0, 0.6, 1.0, 1.4, sky, -Math.PI / 2);
  // wall lamp
  const wl = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#fff0c8', toneMapped: false })); wl.rotation.x = Math.PI; wl.position.set(0.3, 2.6, -D / 2 + 0.1); g.add(wl);
  // doors & mailbox
  door(g, -W / 2 + 0.01, -1.6, Math.PI / 2, '#8a3a2a');
  // floor number painted
  poster(g, 0.2, 1.6, -D / 2 + 0.01, 0.6, 0.8, (c, w, h) => { c.fillStyle = '#f0dcb8'; c.fillRect(0, 0, w, h); c.fillStyle = '#c84a3a'; c.font = 'bold 280px Archivo'; c.fillText('3', 50, 300); });
  // doormat
  box(0.9, 0.02, 0.6, '#6a4a3a', 2.2, 0.01, 1.0, g, false);
  return g;
};

SETS.studio = () => {
  const g = setBase('studio', [320, 0, 0], { sky: '#ffffff', ground: '#c8b8d8', hemi: 1.3, sun: [3, 6, 5], sunC: '#ffffff', sunI: 1.8, fill: 0.6 });
  const mat = new THREE.MeshStandardMaterial({ color: '#ffd8a8', roughness: 1 });
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), mat); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; g.add(fl);
  const curve = new THREE.Mesh(new THREE.CylinderGeometry(3, 3, 30, 32, 1, true, Math.PI, Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#ffd8a8', roughness: 1, side: THREE.BackSide })); curve.rotation.z = Math.PI / 2; curve.position.set(0, 3, -4); g.add(curve);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(30, 20), mat); wall.position.set(0, 10, -7); g.add(wall);
  g.userData.dyn.bg = [mat, curve.material];
  const r = rand(9); for (let i = 0; i < 30; i++) { const s_ = new THREE.Mesh(new THREE.CircleGeometry(0.08 + r() * 0.12, 5), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.6 })); s_.position.set(-5 + r() * 10, 1 + r() * 4, -6.9); g.add(s_); }
  return g;
};

SETS.mamie = () => {
  const g = setBase('mamie', [280, 0, 0], { sky: '#fff0e0', ground: '#8a6a5a', hemi: 1.0, sun: [3, 5, 4], sunC: '#ffe8c8', sunI: 2.0, fill: 0.5 });
  const W = 5, D = 5, H = 2.7;
  room(g, W, D, H, { floor: '#9a6a4a', wallMat: texMat(wallpaperTex('#f4d8d0', '#e8bcb0', 'dots'), 0.95), dado: 0.9, dadoColor: '#a86a5a' });
  // armchair
  const ac = new THREE.Group(); ac.position.set(0, 0, -1.4); g.add(ac);
  rb(1.1, 0.45, 0.9, 0.1, '#5a8a6a', 0, 0.3, 0, ac); rb(1.1, 0.8, 0.25, 0.1, '#5a8a6a', 0, 0.75, -0.35, ac);
  for (const sx of [-1, 1]) rb(0.2, 0.35, 0.9, 0.08, '#4a7a5a', sx * 0.55, 0.6, 0, ac);
  frameArt(g, -1.0, 1.8, -D / 2 + 0.01, 0.5, 0.6, (c, w, h) => { c.fillStyle = '#f0e0c0'; c.fillRect(0, 0, w, h); c.fillStyle = '#fbf7f4'; c.strokeStyle = '#2a1838'; c.lineWidth = 4; c.beginPath(); c.arc(128, 130, 50, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#4a2a20'; c.beginPath(); c.arc(128, 100, 46, Math.PI, 0); c.fill(); });
  frameArt(g, 0.9, 1.9, -D / 2 + 0.01, 0.6, 0.45, (c, w, h) => { c.fillStyle = '#8ac0e8'; c.fillRect(0, 0, w, h); c.fillStyle = '#e8d8a8'; c.fillRect(0, h * 0.65, w, h); });
  // lamp + side table + knitting
  table(g, 1.1, -1.4, 0.5, 0.5, 0.6, '#7a4a2a');
  const lamp = new THREE.Group(); lamp.position.set(1.1, 0.62, -1.4); g.add(lamp);
  cyl(0.02, 0.02, 0.4, '#d8b060', 0, 0.2, 0, lamp); const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.2, 0.25, 20, 1, true), new THREE.MeshStandardMaterial({ color: '#f8e0a0', side: 2, emissive: '#f8d080', emissiveIntensity: 0.5 })); sh.position.y = 0.45; lamp.add(sh);
  sph(0.1, '#c04a6a', -0.9, 0.1, -0.8, g);
  return g;
};

// rules paper drawing (fridge) – state: 'all' | 'r14' | 'r15' | 'r28' | 'one'
export function drawRules(tex, state) {
  const c = tex.userData.ctx, w = tex.userData.canvas.width, h = tex.userData.canvas.height;
  c.fillStyle = '#fffdf2'; c.fillRect(0, 0, w, h);
  c.fillStyle = '#c0203a'; c.font = '40px Marker'; c.fillText('RÈGLES DE LA MAISON', 22, 58);
  c.strokeStyle = '#c0203a'; c.lineWidth = 3; c.beginPath(); c.moveTo(20, 70); c.lineTo(w - 20, 70); c.stroke();
  if (state === 'one') {
    c.fillStyle = '#2a3a8a'; c.font = '54px Kalam'; c.fillText('1. On se parle.', 30, 170);
    c.font = '26px Kalam'; c.fillStyle = '#5a5a6a'; c.fillText('2. Hugo, on s\'en fiche.', 60, 640);
    c.strokeStyle = 'rgba(42,58,138,0.25)'; c.lineWidth = 2; for (let i = 0; i < 26; i++) { c.beginPath(); c.moveTo(30, 220 + i * 15); c.lineTo(w - 40, 220 + i * 15); c.stroke(); }
    return (tex.needsUpdate = true);
  }
  const rules = ['Debout 6h58', 'Lit fait', 'Pas de jeux vidéo', 'Devoirs AVANT tout', 'Violon (comme Hugo)', 'Pas de sucre', 'Coucher 21h', 'Chambre rangée', 'Pas de bruit', 'Chaussons !', 'Agenda signé', 'Pas de soda', 'Brosser les dents', 'Pas de téléphone à table', 'Répondre à maman < 2 min', 'Pas de casquette', 'Dire bonjour', 'Pas de "bof"', 'Sac prêt la veille', 'Lire 30 min', 'Pas de télé', 'Plier le linge', 'Pas de miettes', 'Ranger chaussures', 'Merci / pardon', 'Pas de retard', 'Ne pas discuter'];
  c.font = '19px Kalam';
  const sp = state === 'r29' ? 20.6 : 22.5;
  rules.forEach((r, i) => {
    const y = 96 + i * sp;
    const hl = (state === 'r14' && i === 13) || (state === 'r15' && i === 14);
    if (hl) { c.fillStyle = 'rgba(255,230,60,0.85)'; c.fillRect(18, y - 17, w - 36, 22); }
    c.fillStyle = hl ? '#1a1a3a' : '#2a3a8a'; c.fillText(`${i + 1}. ${r}`, 26, y);
  });
  if (state === 'r28' || state === 'r28b' || state === 'r29') { c.fillStyle = '#c0203a'; c.font = '24px Marker'; c.fillText('28. NE PAS SOUPIRER', 26, 96 + 27 * sp + 4); }
  if (state === 'r29') { c.fillStyle = '#d0307a'; c.font = '30px Kalam'; c.fillText('29. Pas de crêpe sans câlin ♥', 30, 96 + 28 * sp + 12); }
  tex.needsUpdate = true;
}
export function drawBoard(tex, mode) {
  const c = tex.userData.ctx, w = tex.userData.canvas.width, h = tex.userData.canvas.height;
  c.fillStyle = mode === 'evening' ? '#25402f' : '#2c4a36'; c.fillRect(0, 0, w, h);
  c.fillStyle = 'rgba(255,255,255,0.05)'; for (let i = 0; i < 30; i++) c.fillRect(Math.random() * w, Math.random() * h, 120, 6);
  c.fillStyle = '#f4f4ec'; c.font = '44px Kalam';
  if (mode === 'meeting') { c.fillText('Réunion parents-professeurs', 40, 80); c.font = '34px Kalam'; c.fillText('18h00 - 20h00', 40, 140); }
  else { c.fillText('Contrôle : équations', 40, 70); c.font = '38px Kalam'; c.fillText('3x + 7 = 22    →    x = 5', 40, 150); c.fillText('2(x - 4) = 10   →   x = ?', 40, 220); c.strokeStyle = '#f4f4ec'; c.lineWidth = 4; c.beginPath(); c.moveTo(700, 320); c.lineTo(980, 320); c.moveTo(720, 340); c.lineTo(720, 80); c.stroke(); c.beginPath(); c.moveTo(720, 320); c.quadraticCurveTo(840, 0, 960, 320); c.stroke(); }
  tex.needsUpdate = true;
}
export function drawGraph(tex, p = 1) {
  const c = tex.userData.ctx, w = tex.userData.canvas.width, h = tex.userData.canvas.height;
  c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h);
  c.fillStyle = '#2a2a3a'; c.font = 'bold 34px Inter'; c.fillText('Chiffres du trimestre', 30, 50);
  c.strokeStyle = '#ccc'; c.lineWidth = 2; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(60, 100 + i * 60); c.lineTo(w - 30, 100 + i * 60); c.stroke(); }
  const pts = [[80, 120], [200, 150], [320, 170], [440, 260], [580, 350]];
  c.strokeStyle = '#e03a3a'; c.lineWidth = 8; c.beginPath();
  const n = Math.max(1, Math.floor(p * (pts.length - 1) * 10));
  for (let k = 0; k <= n; k++) { const f = k / 10, i = Math.min(Math.floor(f), pts.length - 2), u = f - i; const x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u; k ? c.lineTo(x, y) : c.moveTo(x, y); }
  c.stroke(); tex.needsUpdate = true;
}
export function drawElevator(tex, txt) { const c = tex.userData.ctx; c.fillStyle = '#100a08'; c.fillRect(0, 0, 256, 96); c.fillStyle = '#ff6a2a'; c.font = 'bold 64px Inter'; c.fillText(txt, 70, 72); tex.needsUpdate = true; }
export function drawAlarm(tex, txt) { const c = tex.userData.ctx; c.fillStyle = '#0a0a10'; c.fillRect(0, 0, 256, 128); c.fillStyle = '#ff3a3a'; c.font = 'bold 84px Inter'; c.fillText(txt, 20, 98); tex.needsUpdate = true; }
export function drawScreen(tex, mode, text = '') {
  const c = tex.userData.ctx, w = 320, h = 200;
  if (mode === 'login') {
    const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#2a6ac8'); g.addColorStop(1, '#6a3ac8'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = '#fff'; c.beginPath(); c.arc(160, 60, 26, 0, 7); c.fill(); c.font = 'bold 18px Inter'; c.fillText('Nathalie', 122, 112);
    c.fillStyle = '#ffffff'; c.fillRect(80, 128, 160, 30); c.fillStyle = text === 'OK' ? '#2a9a4a' : (text.startsWith('X') ? '#d0203a' : '#333'); c.font = '16px Inter'; c.fillText(text === 'OK' ? '✔ Bienvenue' : text.replace(/^X/, ''), 88, 149);
  } else if (mode === 'excel') {
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a7a3a'; c.fillRect(0, 0, w, 24); c.strokeStyle = '#ccc'; for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) c.strokeRect(10 + j * 60, 34 + i * 20, 60, 20);
  }
  tex.needsUpdate = true;
}

export function violinProp() {
  const g = new THREE.Group();
  const b1 = sph(0.07, M('#a0521e', 0.4), 0, 0, 0, g); b1.scale.set(1, 1, 0.35); const b2 = sph(0.055, M('#a0521e', 0.4), 0, 0.1, 0, g); b2.scale.set(1, 1, 0.35);
  box(0.02, 0.22, 0.02, '#2a1a10', 0, 0.24, 0.01, g); box(0.04, 0.05, 0.03, '#2a1a10', 0, 0.36, 0.01, g);
  return g;
}
export function chipsProp() { const g = new THREE.Group(); rb(0.16, 0.22, 0.05, 0.02, '#f0c020', 0, 0, 0, g); box(0.1, 0.06, 0.052, '#e03a2a', 0, 0.02, 0, g, false); return g; }
export function spoonProp() { const g = new THREE.Group(); box(0.015, 0.14, 0.008, M('#d8dce0', 0.3, 0.8), 0, 0, 0, g); const s_ = sph(0.025, M('#d8dce0', 0.3, 0.8), 0, -0.08, 0, g); s_.scale.set(1, 1.3, 0.4); return g; }
export function croissantProp() { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.028, 8, 14, Math.PI * 1.2), M('#d89038', 0.6)); c.castShadow = true; g.add(c); return g; }
export function postitProp() { const g = new THREE.Group(); box(0.08, 0.08, 0.004, '#ffe84a', 0, 0, 0, g, false); return g; }
export function backpackProp() { const g = new THREE.Group(); rb(0.32, 0.4, 0.16, 0.06, '#e04a3a', 0, 0, 0, g); rb(0.22, 0.14, 0.05, 0.03, '#c03a2a', 0, -0.08, 0.09, g); return g; }
export function agendaProp() { const g = new THREE.Group(); box(0.15, 0.2, 0.025, '#2a6ac0', 0, 0, 0, g); box(0.14, 0.19, 0.02, '#ffffff', 0.006, 0, 0, g, false); return g; }
export function chalkProp() { const g = new THREE.Group(); cyl(0.008, 0.008, 0.07, '#ffffff', 0, 0, 0, g, 8); return g; }
export function toyBoxProp() { const g = new THREE.Group(); box(0.5, 0.3, 0.35, '#5ab0e0', 0, 0.15, 0, g); sph(0.06, '#e04a4a', -0.1, 0.33, 0, g); box(0.08, 0.08, 0.08, '#f0c030', 0.1, 0.34, 0.05, g); return g; }


// ================== v2 additions ==================
// city strip seen through bus windows (repeats horizontally)
function cityDraw(seed, school) {
  return (c, w, h) => {
    const r = rand(seed);
    const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9cc8f0'); gr.addColorStop(1, '#e8f0f4'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 26; i++) { const bw = 60 + r() * 90, bh = 70 + r() * 150, x = i * 42 + r() * 20; c.fillStyle = ['#c9b8a0', '#d8c8b0', '#b8a890', '#e0d0bc', '#a8b4c0'][i % 5]; c.fillRect(x, h - bh - 30, bw, bh); c.fillStyle = 'rgba(70,90,120,0.55)'; for (let yy = h - bh - 18; yy < h - 50; yy += 26) for (let xx = x + 8; xx < x + bw - 12; xx += 20) c.fillRect(xx, yy, 10, 14); }
    for (let i = 0; i < 12; i++) { const x = i * 90 + r() * 40; c.fillStyle = '#6a4a30'; c.fillRect(x, h - 70, 6, 40); c.fillStyle = ['#5a9a4a', '#4a8a3a', '#6aaa5a'][i % 3]; c.beginPath(); c.arc(x + 3, h - 80, 26, 0, 7); c.fill(); }
    c.fillStyle = '#8a8a90'; c.fillRect(0, h - 30, w, 30); c.fillStyle = '#c8c8c8'; c.fillRect(0, h - 32, w, 4);
  };
}
SETS.bus = () => {
  const g = setBase('bus', [360, 0, 0], { sky: '#e6f0ff', ground: '#6a6a72', hemi: 1.3, sun: [2, 8, 5], sunC: '#fff1d6', sunI: 1.2, fill: 0.65 });
  const L = 10, Wd = 2.6, H = 2.3;
  const fl = box(L, 0.05, Wd, '#4a4e5a', 0, -0.025, 0, g, false); fl.receiveShadow = true;
  box(L, 0.006, 0.6, '#3a3d46', 0, 0.003, 0, g, false);
  box(L, 0.05, Wd, '#eef0f2', 0, H, 0, g, false);
  const panel = M('#d8dce4', 0.7), seatM = std('#2a5aa8', 0.8), bandM = std('#e0402a', 0.8);
  const cities = [];
  for (const sz of [-1, 1]) {
    box(L, 0.95, 0.06, panel, 0, 0.475, sz * Wd / 2, g, false);
    box(L, 0.08, 0.07, bandM, 0, 0.92, sz * Wd / 2, g, false);
    box(L, 0.42, 0.06, '#eef0f2', 0, H - 0.21, sz * Wd / 2, g, false);
    for (let i = 0; i <= 10; i++) box(0.1, 0.95, 0.08, '#b8bcc6', -L / 2 + i * 1.0, 1.42, sz * Wd / 2, g, false);
    const ct = canvasTex(1024, 256, cityDraw(7 + (sz > 0 ? 5 : 0)), [1, 1]);
    const sc = new THREE.Mesh(new THREE.PlaneGeometry(L * 1.8, 3.0), new THREE.MeshBasicMaterial({ map: ct })); sc.position.set(0, 1.2, sz * (Wd / 2 + 2.2)); sc.rotation.y = sz > 0 ? Math.PI : 0; g.add(sc);
    cities.push({ tex: ct, dir: sz > 0 ? -1 : 1 });
    // ceiling rail
    const rail = cyl(0.022, 0.022, L, '#d0d4da', 0, 1.98, sz * 0.4, g, 10); rail.rotation.z = Math.PI / 2;
  }
  // ends
  box(0.06, H, Wd, panel, L / 2, H / 2, 0, g, false);
  box(0.06, 1.0, Wd, panel, -L / 2, 0.5, 0, g, false); box(0.06, 0.35, Wd, panel, -L / 2, H - 0.17, 0, g, false);
  { const ws = canvasTex(512, 256, cityDraw(21)); const wm = new THREE.Mesh(new THREE.PlaneGeometry(Wd, 0.95), new THREE.MeshBasicMaterial({ map: ws })); wm.position.set(-L / 2 - 0.02, 1.47, 0); wm.rotation.y = Math.PI / 2; g.add(wm); }
  // line display
  { const lt = canvasTex(512, 96, (c) => { c.fillStyle = '#101010'; c.fillRect(0, 0, 512, 96); c.fillStyle = '#ffb020'; c.font = 'bold 54px Inter'; c.fillText('42  →  CENTRE', 30, 66); }); const lm = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.2), new THREE.MeshBasicMaterial({ map: lt, toneMapped: false })); lm.position.set(-L / 2 + 0.06, 2.12, 0); lm.rotation.y = Math.PI / 2; g.add(lm); g.userData.dyn.lineTex = lt; }
  // seats: rows facing -x, two each side of the aisle
  const seats = [];
  for (let i = 0; i < 8; i++) for (const z of [-0.98, -0.54, 0.54, 0.98]) {
    const x = -3.6 + i * 1.0, sg = new THREE.Group(); sg.position.set(x, 0, z); g.add(sg);
    rb(0.42, 0.1, 0.42, 0.04, seatM, 0, 0.42, 0, sg); rb(0.08, 0.55, 0.42, 0.04, seatM, 0.24, 0.72, 0, sg);
    cyl(0.03, 0.04, 0.38, '#8a8e98', 0, 0.19, 0, sg, 8); seats.push([x, z]);
  }
  for (let i = 0; i < 4; i++) for (const sz of [-1, 1]) cyl(0.024, 0.024, H, '#f0c020', -3.1 + i * 2.0, H / 2, sz * 0.34, g, 10);
  g.userData.dyn.seatM = seatM; g.userData.dyn.bandM = bandM; g.userData.dyn.cities = cities; g.userData.dyn.seats = seats;
  return g;
};
export function busScroll(E, t, school = false) {
  const d = E.sets.bus.userData.dyn;
  if (d._sch !== school) { d.seatM.color.set(school ? '#3a8a5a' : '#2a5aa8'); d.bandM.color.set(school ? '#f0b020' : '#e0402a'); d._sch = school; const c = d.lineTex.userData.ctx; c.fillStyle = '#101010'; c.fillRect(0, 0, 512, 96); c.fillStyle = '#ffb020'; c.font = 'bold 54px Inter'; c.fillText(school ? 'RAMASSAGE SCOLAIRE' : '42  →  CENTRE', 20, 66); d.lineTex.needsUpdate = true; }
  for (const c of d.cities) c.tex.offset.x = (t * 0.09 * c.dir) % 1;
}

SETS.momroom = () => {
  const g = setBase('momroom', [400, 0, 0], { sky: '#dfe6ff', ground: '#6a5a7a', hemi: 0.9, sun: [3, 5, 4], sunC: '#ffe6c4', sunI: 1.8, fill: 0.45 });
  const W = 5.2, D = 5, H = 2.7;
  room(g, W, D, H, { floorMat: texMat(woodTex('#9a6a44', '#704a2c'), 0.7), wallMat: texMat(wallpaperTex('#ead8d8', '#dcc2c4', 'dots'), 0.95) });
  const bed = new THREE.Group(); bed.position.set(0, 0, -1.25); g.add(bed);
  box(2.0, 0.36, 2.15, '#5a3a2a', 0, 0.2, 0, bed); rb(2.15, 1.15, 0.12, 0.05, '#7a5a8a', 0, 0.6, -1.08, bed);
  rb(1.94, 0.2, 2.05, 0.06, '#f6f4f0', 0, 0.46, 0.02, bed);
  rb(2.02, 0.12, 1.45, 0.05, '#c8a8c8', 0, 0.58, 0.32, bed);
  const r = rand(17), cols = ['#f4d0d8', '#ffffff', '#d8c0e8', '#f0e0b0', '#c8e0d8', '#e8b0c0', '#b8c8e8'];
  let n = 0;
  for (const [cnt, y, z, sx, sy] of [[5, 0.82, -0.88, 0.36, 0.34], [6, 0.74, -0.7, 0.3, 0.26], [6, 0.66, -0.52, 0.24, 0.2]]) {
    for (let i = 0; i < cnt; i++) { const x = -0.82 + i * (1.64 / (cnt - 1)); const cu = rb(sx, sy, 0.12, 0.05, cols[n++ % cols.length], x, y, z, bed); cu.rotation.z = (r() - 0.5) * 0.4; cu.rotation.x = -0.25; }
  }
  g.userData.dyn.bed = bed;
  for (const sx of [-1, 1]) {
    box(0.48, 0.52, 0.42, '#6a4a34', sx * 1.35, 0.26, -2.2, g);
    const lamp = new THREE.Group(); lamp.position.set(sx * 1.35, 0.52, -2.2); g.add(lamp);
    cyl(0.025, 0.03, 0.3, '#c8a060', 0, 0.15, 0, lamp);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.16, 0.2, 20, 1, true), new THREE.MeshStandardMaterial({ color: '#fbe8c0', side: 2, emissive: '#ffc870', emissiveIntensity: 0.7 })); sh.position.y = 0.38; lamp.add(sh);
  }
  windowOn(g, -W / 2 + 0.01, 1.6, 0.4, 1.1, 1.2, skyTex('#7fb2ff', '#ffd8a8'), Math.PI / 2);
  box(0.6, 2.1, 1.5, '#e8dcc8', W / 2 - 0.32, 1.05, 0.9, g);
  frameArt(g, 0, 1.95, -D / 2 + 0.01, 0.7, 0.5, (c, w, h) => { c.fillStyle = '#8ac0e8'; c.fillRect(0, 0, w, h); c.fillStyle = '#fbf7f4'; c.beginPath(); c.arc(90, 80, 30, 0, 7); c.arc(170, 95, 22, 0, 7); c.fill(); });
  const rug = new THREE.Mesh(new THREE.CircleGeometry(1.0, 40), M('#9a6a8a', 1)); rug.rotation.x = -Math.PI / 2; rug.position.set(0, 0.005, 0.7); rug.receiveShadow = true; g.add(rug);
  door(g, W / 2 - 0.01, -0.6, -Math.PI / 2, '#f1ebe0');
  return g;
};

const asphaltTex = () => canvasTex(512, 512, (c, w, h) => { const r = rand(4); c.fillStyle = '#8c8c88'; c.fillRect(0, 0, w, h); for (let i = 0; i < 2500; i++) { c.fillStyle = r() > 0.5 ? 'rgba(60,60,60,0.25)' : 'rgba(200,200,190,0.2)'; c.fillRect(r() * w, r() * h, 2, 2); } }, [6, 6]);
SETS.cour = () => {
  const g = setBase('cour', [440, 0, 0], { sky: '#d8e8ff', ground: '#8a8a80', hemi: 1.1, sun: [6, 9, 5], sunC: '#fff0d8', sunI: 2.6, fill: 0.45 });
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), texMat(asphaltTex(), 0.95)); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; g.add(gr);
  // painted lines + hopscotch
  for (let i = 0; i < 6; i++) { const q = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.5), M(i % 2 ? '#f0f0f0' : '#e8d040', 1)); q.rotation.x = -Math.PI / 2; q.position.set(-3.5, 0.006, 1.5 - i * 0.55); g.add(q); }
  { const ln = new THREE.Mesh(new THREE.RingGeometry(1.6, 1.68, 48), M('#f4f4f4', 1)); ln.rotation.x = -Math.PI / 2; ln.position.set(2.5, 0.006, -1.0); g.add(ln); }
  // school building
  const bw = 22, bh = 6.5;
  box(bw, bh, 0.4, '#e8d4b0', 0, bh / 2, -6.2, g);
  box(bw, 0.3, 0.8, '#b05a3a', 0, bh + 0.15, -6.0, g, false);
  box(bw, 0.7, 0.05, '#c8a880', 0, 0.35, -5.98, g, false);
  const wsky = skyTex('#9cc8f0', '#e0eef8');
  for (let i = 0; i < 7; i++) for (let j = 0; j < 2; j++) { if (i === 3 && j === 0) continue; windowOn(g, -9 + i * 3, 1.7 + j * 2.4, -5.99, 1.5, 1.3, wsky, 0, '#ffffff', true); }
  door(g, 0, -5.99, 0, '#3a6a9a', true, 2.4);
  poster(g, 0, 3.3, -5.98, 3.2, 0.5, (c, w, h) => { c.fillStyle = '#1a3a6a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 30px Archivo'; c.fillText('COLLÈGE JEAN MOULIN', 18, 34); });
  // sky backdrop around
  const sk = skyTex('#7ab0ee', '#e8f2fa');
  const dome = new THREE.Mesh(new THREE.CylinderGeometry(19, 19, 20, 40, 1, true), new THREE.MeshBasicMaterial({ map: sk, side: THREE.BackSide })); dome.position.y = 8; g.add(dome);
  // trees
  for (const [x, z, s_] of [[-7, -3.5, 1.2], [7.5, -3.8, 1.1], [-8, 4, 1.0], [8.5, 3, 1.3], [0, 9, 1.2], [-4, 9.5, 1.0], [5, 9.5, 1.1]]) {
    cyl(0.14 * s_, 0.18 * s_, 2.2 * s_, '#7a5232', x, 1.1 * s_, z, g, 10);
    for (const [dx, dy, dz, rr_] of [[0, 2.6, 0, 1.1], [0.6, 2.2, 0.3, 0.8], [-0.6, 2.3, -0.2, 0.85], [0.1, 3.2, 0.1, 0.75]]) sph(rr_ * s_, M(['#5a9a48', '#4a8a3c', '#6aa852'][Math.abs(Math.round(dx * 5)) % 3], 0.9), x + dx * s_, dy * s_, z + dz * s_, g);
  }
  // benches
  for (const [x, z, ry] of [[-5, -4.6, 0], [5, -4.6, 0], [-6.5, 1.5, Math.PI / 2]]) { const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = ry; g.add(b); box(1.8, 0.06, 0.45, '#b07a4a', 0, 0.45, 0, b); box(1.8, 0.35, 0.05, '#b07a4a', 0, 0.75, -0.2, b); for (const sx of [-1, 1]) box(0.06, 0.45, 0.4, '#3a3a40', sx * 0.8, 0.22, 0, b); }
  // basketball hoop
  { const hg = new THREE.Group(); hg.position.set(6.5, 0, 0.5); hg.rotation.y = -Math.PI / 2; g.add(hg); cyl(0.07, 0.07, 3.0, '#2a4a8a', 0, 1.5, -0.4, hg, 10); box(1.2, 0.8, 0.05, '#f4f4f4', 0, 3.05, -0.3, hg); const ring = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.02, 8, 24), M('#e05a20')); ring.rotation.x = Math.PI / 2; ring.position.set(0, 2.8, 0.0); hg.add(ring); }
  // fence on the far side
  for (let i = 0; i < 30; i++) cyl(0.025, 0.025, 1.6, '#4a6a4a', -14 + i, 0.8, 7.5, g, 6);
  { const f = box(30, 0.05, 0.05, '#4a6a4a', 0, 1.5, 7.5, g, false); }
  return g;
};

// ----- extra props -----
export function panProp() { const g = new THREE.Group(); cyl(0.17, 0.15, 0.06, M('#2a2a2e', 0.4, 0.6), 0, 0.03, 0, g, 24); const pa = cyl(0.14, 0.14, 0.03, '#3a2a18', 0, 0.06, 0, g, 20); box(0.3, 0.025, 0.04, '#1a1a1a', 0.3, 0.05, 0, g); g.userData.food = pa; return g; }
export function iceCreamProp() { const g = new THREE.Group(); cyl(0.07, 0.05, 0.06, '#f4f4f8', 0, 0.03, 0, g, 18); sph(0.055, '#f4a0c0', -0.02, 0.08, 0, g); sph(0.05, '#fff4d8', 0.03, 0.09, 0.01, g); sph(0.045, '#8a5a3a', 0, 0.13, 0, g); return g; }
export function controllerProp() { const g = new THREE.Group(); rb(0.2, 0.05, 0.1, 0.03, '#26262e', 0, 0, 0, g); for (const sx of [-1, 1]) { const gp = rb(0.06, 0.05, 0.1, 0.025, '#26262e', sx * 0.09, -0.01, 0.04, g); gp.rotation.y = sx * 0.3; } sph(0.012, '#e04a4a', 0.05, 0.03, -0.01, g); sph(0.012, '#4ac04a', 0.07, 0.03, 0.01, g); box(0.05, 0.01, 0.015, '#888', -0.05, 0.028, 0, g); return g; }
export function crepesProp() { const g = new THREE.Group(); cyl(0.17, 0.15, 0.02, '#ffffff', 0, 0.01, 0, g, 28); for (let i = 0; i < 6; i++) cyl(0.13, 0.13, 0.012, i % 2 ? '#e8b860' : '#f0c878', 0, 0.025 + i * 0.013, 0, g, 24); sph(0.03, '#c03040', 0.02, 0.11, 0.01, g); return g; }
export function cupProp() { const g = new THREE.Group(); cyl(0.04, 0.034, 0.09, '#ffffff', 0, 0.045, 0, g, 18); cyl(0.035, 0.035, 0.005, '#5a3a20', 0, 0.088, 0, g, 18); const h = new THREE.Mesh(new THREE.TorusGeometry(0.022, 0.007, 6, 12), M('#ffffff')); h.position.set(0.045, 0.05, 0); g.add(h); return g; }
export function toothbrushProp() { const g = new THREE.Group(); box(0.016, 0.17, 0.012, '#3ab0e0', 0, 0, 0, g); box(0.02, 0.04, 0.02, '#ffffff', 0, 0.09, 0.01, g); return g; }
export function capProp() { const g = new THREE.Group(); const d = new THREE.Mesh(new THREE.SphereGeometry(0.13, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), M('#e0302a')); d.castShadow = true; g.add(d); const v = rb(0.2, 0.02, 0.14, 0.01, '#e0302a', 0, 0.005, 0.15, g); return g; }
export function napkinProp() { const g = new THREE.Group(); const t = canvasTex(256, 256, (c) => { c.fillStyle = '#fbfbf6'; c.fillRect(0, 0, 256, 256); c.strokeStyle = '#e0d8d0'; c.lineWidth = 6; c.strokeRect(12, 12, 232, 232); c.fillStyle = '#2a3a8a'; c.font = '34px Kalam'; c.fillText('CONTRAT', 52, 60); c.font = '22px Kalam'; ['1. Pas de légumes', '2. Dodo minuit', '3. UN CHIEN'].forEach((l, i) => c.fillText(l, 26, 110 + i * 36)); c.font = '30px Marker'; c.fillStyle = '#c0203a'; c.fillText('Lila ✍', 120, 228); }); const m = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.22), new THREE.MeshStandardMaterial({ map: t, roughness: 1, side: 2 })); g.add(m); return g; }
export function brocoliProp() { const g = new THREE.Group(); rb(0.36, 0.03, 0.26, 0.02, '#c8ccd4', 0, 0.015, 0, g); for (let i = 0; i < 7; i++) { const x = -0.12 + (i % 4) * 0.08, z = -0.06 + Math.floor(i / 4) * 0.1; cyl(0.012, 0.015, 0.04, '#8ac060', x, 0.05, z, g, 6); sph(0.035, '#3a8a2a', x, 0.08, z, g); } return g; }
export function laptopProp() { const g = new THREE.Group(); box(0.36, 0.015, 0.25, '#b8bcc4', 0, 0.008, 0, g); const lid = new THREE.Group(); lid.position.set(0, 0.015, -0.12); g.add(lid); box(0.36, 0.24, 0.012, '#b8bcc4', 0, 0.12, 0, lid); const st = canvasTex(256, 160, (c) => { c.fillStyle = '#1a2a4a'; c.fillRect(0, 0, 256, 160); c.fillStyle = '#e8d8c8'; c.beginPath(); c.arc(80, 70, 30, 0, 7); c.fill(); c.fillStyle = '#2a2a2a'; c.fillRect(48, 100, 64, 60); c.fillStyle = '#3a6aa8'; c.fillRect(170, 100, 70, 50); }); const sm = new THREE.Mesh(new THREE.PlaneGeometry(0.33, 0.21), new THREE.MeshBasicMaterial({ map: st, toneMapped: false })); sm.position.set(0, 0.12, 0.007); lid.add(sm); lid.rotation.x = -0.25; return g; }
export function papersProp() {
  const g = new THREE.Group(); const r = rand(11); const kids = [];
  for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.1, 0.12), new THREE.MeshStandardMaterial({ color: i % 3 ? '#fffdf2' : '#ffe870', side: 2, roughness: 1 })); g.add(m); kids.push({ m, x: (r() - 0.5) * 0.9, z: (r() - 0.5) * 0.6, y0: 1.7 + r() * 0.8, sp: 0.8 + r() * 0.5, ph: r() * 6 }); }
  g.userData.spin = (t, k) => { for (const q of kids) { const y = Math.max(0.005, q.y0 - k * 2.6 * q.sp); q.m.position.set(q.x + Math.sin(t * 3 + q.ph) * 0.08, y, q.z); q.m.rotation.set(y > 0 ? Math.sin(t * 4 + q.ph) * 0.8 : -Math.PI / 2, q.ph, y > 0 ? Math.cos(t * 3 + q.ph) * 0.5 : 0); } };
  return g;
}
export function coffeeMachineProp() { const g = new THREE.Group(); rb(0.45, 0.6, 0.4, 0.04, '#2a2a30', 0, 0.3, 0, g); box(0.3, 0.12, 0.05, '#101014', 0, 0.48, 0.2, g); box(0.14, 0.03, 0.12, '#8a8a90', 0, 0.12, 0.16, g); sph(0.02, '#40e070', 0.12, 0.48, 0.23, g); return g; }
