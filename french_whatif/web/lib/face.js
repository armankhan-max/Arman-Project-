// Flat drawn faces on a sphere head (canvas texture), with expressions, blinking and lip-sync.
import * as THREE from 'three';
import { toon } from './toon.js';

const INK = '#2a1838';
const SZ = 512;

export const EXPR = {
  deadpan:   { lid: 0.48, brows: [[0, 0], [0, 4]], mouth: 'flat' },
  smug:      { lid: 0.52, brows: [[-2, 6], [10, -6]], mouth: 'smirk', blush: 0.35 },
  happy:     { lid: 0.2, brows: [[8, 0], [8, 0]], mouth: 'smile', blush: 0.5 },
  joy:       { eye: 'happy', brows: [[12, 0], [12, 0]], mouth: 'grin', blush: 0.6 },
  tender:    { eye: 'happy', brows: [[4, -6], [4, 6]], mouth: 'smile', blush: 0.55 },
  shocked:   { lid: 0.0, eye: 'wide', brows: [[22, 0], [22, 0]], mouth: 'o', pupil: 0.75 },
  surprised: { lid: 0.05, brows: [[16, 0], [16, 0]], mouth: 'o' },
  angry:     { lid: 0.42, brows: [[-10, 20], [-10, -20]], mouth: 'frown', vein: 1 },
  strict:    { lid: 0.4, brows: [[-6, 14], [-6, -14]], mouth: 'flat' },
  sad:       { lid: 0.45, brows: [[6, -16], [6, 16]], mouth: 'frown' },
  cry:       { lid: 0.4, brows: [[6, -18], [6, 18]], mouth: 'wavy', tears: 1 },
  worried:   { lid: 0.25, brows: [[10, -14], [10, 14]], mouth: 'wavy', sweat: 1 },
  nervous:   { lid: 0.3, brows: [[8, -10], [8, 10]], mouth: 'flat', sweat: 1 },
  determined:{ lid: 0.38, brows: [[-6, 12], [-6, -12]], mouth: 'smirk' },
  sleepy:    { lid: 0.78, brows: [[-2, 0], [-2, 0]], mouth: 'flat' },
  closed:    { eye: 'closed', brows: [[0, 0], [0, 0]], mouth: 'flat' },
  proud:     { eye: 'happy', brows: [[6, 0], [6, 0]], mouth: 'smirk', blush: 0.6 },
  dizzy:     { eye: 'spiral', brows: [[10, -8], [10, 8]], mouth: 'wavy' },
  suspicious:{ lid: 0.62, brows: [[-8, 10], [6, -4]], mouth: 'flat' },
};

export class Face {
  constructor(opts = {}) {
    this.opts = { iris: '#3b2a8c', irisLow: '#7a5fd6', skin: '#fbf7f4', lashes: false, lips: null, mustache: null, freckles: false, ...opts };
    this.canvas = document.createElement('canvas');
    this.canvas.width = this.canvas.height = SZ;
    this.ctx = this.canvas.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.canvas);
    this.tex.colorSpace = THREE.SRGBColorSpace;
    this.tex.anisotropy = 4;
    this.key = '';
  }
  mesh(R) {
    // plane projected onto the front of the sphere (orthographic face projection)
    const span = 0.82 * R, Rp = R * 1.006, n = 28;
    const g = new THREE.PlaneGeometry(span * 2, span * 2, n, n);
    const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) {
      let x = p.getX(i), y = p.getY(i);
      let r = Math.hypot(x, y); const lim = Rp * 0.985;
      if (r > lim) { x *= lim / r; y *= lim / r; r = lim; }
      p.setXYZ(i, x, y, Math.sqrt(Math.max(Rp * Rp - r * r, 0)));
    }
    g.computeVertexNormals();
    // same character shading as the head (key / lavender step / rim) so lids and skin always match
    const mat = toon('#ffffff', { char: true, unique: true });
    Object.assign(mat, { map: this.tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 });
    const m = new THREE.Mesh(g, mat);
    m.renderOrder = 2;
    return m;
  }
  // st: {expr, look:[x,y], talk:0..1, blink:0..1, override...}
  draw(st) {
    const base = EXPR[st.expr] || EXPR.deadpan;
    const s = { ...base, ...(st.over || {}) };
    const look = st.look || [0, 0];
    const talk = st.talk || 0, blink = st.blink || 0;
    const key = JSON.stringify([st.expr, st.over, look.map(v => Math.round(v * 20)), Math.round(talk * 12), Math.round(blink * 8), st.extra]);
    if (key === this.key) return;
    this.key = key;
    const c = this.ctx, o = this.opts;
    c.clearRect(0, 0, SZ, SZ);
    c.lineCap = 'round'; c.lineJoin = 'round';
    const cx = 256, ey = 268, ex = 100;
    // blush
    const blush = s.blush ?? 0.18;
    if (blush > 0) {
      for (const sx of [-1, 1]) {
        const g = c.createRadialGradient(cx + sx * 140, 335, 2, cx + sx * 140, 335, 46);
        g.addColorStop(0, `rgba(255,120,150,${0.55 * blush})`); g.addColorStop(1, 'rgba(255,120,150,0)');
        c.fillStyle = g; c.beginPath(); c.ellipse(cx + sx * 140, 335, 50, 30, 0, 0, Math.PI * 2); c.fill();
      }
    }
    if (o.freckles) { c.fillStyle = '#c98a5a'; for (const sx of [-1, 1]) for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(cx + sx * (125 + (k % 2) * 18), 320 + k * 9, 4, 0, 7); c.fill(); } }
    // eyes
    for (const side of [-1, 1]) this.eye(cx + side * ex, ey, side, s, look, blink);
    // brows
    const brows = s.brows || [[0, 0], [0, 0]];
    for (const side of [-1, 1]) {
      const [raise, tilt] = brows[side < 0 ? 0 : 1];
      const bx = cx + side * ex, by = 178 - raise;
      const a = (tilt * side) * Math.PI / 180 * (side < 0 ? -1 : -1);
      c.save(); c.translate(bx, by); c.rotate(side < 0 ? -tilt * Math.PI / 180 : tilt * Math.PI / 180);
      c.strokeStyle = INK; c.lineWidth = 24;
      c.beginPath(); c.moveTo(-36, 4); c.quadraticCurveTo(0, -8, 36, 2); c.stroke();
      c.restore();
    }
    // mouth
    this.mouth(cx, 392, s.mouth, talk, s);
    if (o.mustache) {
      c.fillStyle = o.mustache; c.strokeStyle = INK; c.lineWidth = 5;
      c.beginPath(); c.moveTo(cx, 352); c.bezierCurveTo(cx - 30, 330, cx - 80, 340, cx - 88, 372); c.bezierCurveTo(cx - 50, 362, cx - 20, 372, cx, 362);
      c.bezierCurveTo(cx + 20, 372, cx + 50, 362, cx + 88, 372); c.bezierCurveTo(cx + 80, 340, cx + 30, 330, cx, 352); c.fill(); c.stroke();
    }
    if (s.sweat) {
      c.fillStyle = '#9fd8ff'; c.strokeStyle = INK; c.lineWidth = 5;
      c.beginPath(); c.moveTo(420, 120); c.quadraticCurveTo(445, 165, 420, 178); c.quadraticCurveTo(395, 165, 420, 120); c.fill(); c.stroke();
    }
    if (s.tears) {
      c.fillStyle = 'rgba(120,200,255,0.9)';
      for (const side of [-1, 1]) { c.beginPath(); c.roundRect(cx + side * ex - 12, ey + 28, 24, 120, 12); c.fill(); }
    }
    if (s.vein) {
      c.strokeStyle = '#e0304a'; c.lineWidth = 7;
      const vx = 395, vy = 112;
      for (const [a, b, d, e] of [[-14, -4, -4, -14], [4, -14, 14, -4], [14, 4, 4, 14], [-4, 14, -14, 4]]) { c.beginPath(); c.moveTo(vx + a, vy + b); c.quadraticCurveTo(vx, vy, vx + d, vy + e); c.stroke(); }
    }
    this.tex.needsUpdate = true;
  }
  eye(x, y, side, s, look, blink) {
    const c = this.ctx, o = this.opts;
    const type = s.eye || 'normal';
    c.strokeStyle = INK; c.lineCap = 'round';
    if (type === 'closed' || blink > 0.85) {
      c.lineWidth = 12; c.beginPath(); c.moveTo(x - 34, y + 4); c.quadraticCurveTo(x, y + 18, x + 34, y + 4); c.stroke();
      if (o.lashes) this.lash(x, y + 4, side);
      return;
    }
    if (type === 'happy') {
      c.lineWidth = 12; c.beginPath(); c.moveTo(x - 32, y + 12); c.quadraticCurveTo(x, y - 22, x + 32, y + 12); c.stroke();
      if (o.lashes) this.lash(x, y - 4, side);
      return;
    }
    if (type === 'spiral') {
      c.lineWidth = 6; c.beginPath();
      for (let a = 0; a < 14; a += 0.2) { const r = a * 2.4; c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); }
      c.stroke(); return;
    }
    const W = type === 'wide' ? 40 : 34, H = type === 'wide' ? 50 : 42;
    // sclera
    c.save();
    c.beginPath(); c.ellipse(x, y, W, H, 0, 0, Math.PI * 2); c.closePath();
    c.fillStyle = '#ffffff'; c.fill();
    c.clip();
    const lx = x + look[0] * 10, ly = y + look[1] * 8 + 4;
    const ir = (s.pupil ?? 1);
    c.fillStyle = o.iris; c.beginPath(); c.ellipse(lx, ly, 27 * ir, 35 * ir, 0, 0, Math.PI * 2); c.fill();
    c.fillStyle = o.irisLow; c.beginPath(); c.ellipse(lx, ly + 14 * ir, 20 * ir, 16 * ir, 0, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#160c2e'; c.beginPath(); c.ellipse(lx, ly - 2, 13 * ir, 17 * ir, 0, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(lx - 9 * ir, ly - 12 * ir, 7 * ir, 0, 7); c.fill();
    c.beginPath(); c.arc(lx + 9 * ir, ly + 10 * ir, 3.5 * ir, 0, 7); c.fill();
    // lid (skin) from the top down to lid line
    const lid = Math.min(1, Math.max(s.lid ?? 0.45, blink));
    const tilt = (s.lidTilt ?? 0) * side;
    const lidY = y - H + lid * 2 * H;
    c.fillStyle = o.skin;
    c.beginPath(); c.moveTo(x - W - 4, y - H - 10); c.lineTo(x + W + 4, y - H - 10); c.lineTo(x + W + 4, lidY - tilt); c.quadraticCurveTo(x, lidY + 6, x - W - 4, lidY + tilt); c.closePath(); c.fill();
    c.restore();
    // outlines
    c.lineWidth = 5; c.strokeStyle = INK;
    c.beginPath(); c.ellipse(x, y, W, H, 0, Math.PI * 0.05, Math.PI * 0.95); c.stroke();
    // heavy lid line
    c.lineWidth = 12;
    c.beginPath();
    const ly0 = lidY;
    const yl = y + (ly0 - y), half = Math.sqrt(Math.max(0, 1 - ((yl - y) / H) ** 2)) * W;
    c.moveTo(x - Math.max(half, 22) - 4, ly0 + tilt); c.quadraticCurveTo(x, ly0 + 4, x + Math.max(half, 22) + 4, ly0 - tilt); c.stroke();
    if (this.opts.lashes) this.lash(x, ly0, side);
  }
  lash(x, y, side) {
    const c = this.ctx; c.lineWidth = 7; c.strokeStyle = INK;
    const ox = x + side * 34;
    c.beginPath(); c.moveTo(ox, y); c.lineTo(ox + side * 16, y - 12); c.stroke();
    c.beginPath(); c.moveTo(ox - side * 6, y - 2); c.lineTo(ox + side * 6, y - 18); c.stroke();
  }
  mouth(x, y, shape, talk, s) {
    const c = this.ctx, o = this.opts;
    const lipCol = o.lips || INK;
    c.strokeStyle = lipCol; c.lineCap = 'round';
    if (talk > 0.08) {
      const h = 8 + talk * 52, w = 30 + talk * 14 + (shape === 'smile' || shape === 'grin' ? 10 : 0);
      c.fillStyle = '#3a1530';
      c.beginPath();
      if (shape === 'frown' || shape === 'wavy') { c.ellipse(x, y + 6, w * 0.8, h * 0.55, 0, 0, Math.PI * 2); }
      else { c.moveTo(x - w, y - 4); c.quadraticCurveTo(x, y + 2, x + w, y - 4); c.quadraticCurveTo(x + w * 0.8, y + h, x, y + h); c.quadraticCurveTo(x - w * 0.8, y + h, x - w, y - 4); }
      c.fill();
      c.save(); c.clip();
      c.fillStyle = '#ff7f9a'; c.beginPath(); c.ellipse(x, y + h + 6, w * 0.6, h * 0.45, 0, 0, Math.PI * 2); c.fill();
      if (shape === 'grin' || shape === 'smile') { c.fillStyle = '#fff'; c.fillRect(x - w, y - 8, w * 2, 12); }
      c.restore();
      c.lineWidth = 6; c.stroke();
      return;
    }
    c.lineWidth = 9;
    switch (shape) {
      case 'smile': c.beginPath(); c.moveTo(x - 34, y - 8); c.quadraticCurveTo(x, y + 22, x + 34, y - 8); c.stroke(); break;
      case 'smirk': c.beginPath(); c.moveTo(x - 26, y + 2); c.quadraticCurveTo(x + 4, y + 8, x + 30, y - 10); c.stroke(); break;
      case 'frown': c.beginPath(); c.moveTo(x - 28, y + 10); c.quadraticCurveTo(x, y - 12, x + 28, y + 10); c.stroke(); break;
      case 'o': c.fillStyle = '#3a1530'; c.beginPath(); c.ellipse(x, y + 6, 15, 19, 0, 0, 7); c.fill(); c.lineWidth = 6; c.stroke(); break;
      case 'grin': {
        c.fillStyle = '#3a1530'; c.beginPath(); c.moveTo(x - 46, y - 10); c.quadraticCurveTo(x, y - 2, x + 46, y - 10); c.quadraticCurveTo(x + 30, y + 40, x, y + 40); c.quadraticCurveTo(x - 30, y + 40, x - 46, y - 10); c.fill();
        c.save(); c.clip(); c.fillStyle = '#fff'; c.fillRect(x - 50, y - 14, 100, 16); c.fillStyle = '#ff7f9a'; c.beginPath(); c.ellipse(x, y + 42, 26, 16, 0, 0, 7); c.fill(); c.restore();
        c.lineWidth = 6; c.stroke(); break;
      }
      case 'wavy': c.lineWidth = 7; c.beginPath(); c.moveTo(x - 30, y); for (let i = 0; i <= 6; i++) c.lineTo(x - 30 + i * 10, y + (i % 2 ? -6 : 6)); c.stroke(); break;
      default: c.beginPath(); c.moveTo(x - 20, y); c.lineTo(x + 20, y); c.stroke();
    }
  }
}
