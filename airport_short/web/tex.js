// Painted surface textures (all procedural): terrazzo, wall panels, ceiling tiles, wood, concrete, block wall, carpet.
import * as THREE from 'three';
import { canvasTex } from './lib.js';
import { soft } from './char2.js';

function rnd(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
function noiseDots(g, W, H, n, cols, r, seed, a = 1) {
  const R = rnd(seed);
  for (let i = 0; i < n; i++) {
    g.globalAlpha = a * (0.4 + 0.6 * R());
    g.fillStyle = cols[Math.floor(R() * cols.length)];
    const s = r * (0.4 + R());
    g.beginPath(); g.ellipse(R() * W, R() * H, s, s * (0.6 + R() * 0.6), R() * 3, 0, 7); g.fill();
  }
  g.globalAlpha = 1;
}
function vgrad(g, W, H, top, bottom, y0 = 0, y1 = 1) {
  const gr = g.createLinearGradient(0, H * y0, 0, H * y1);
  gr.addColorStop(0, top); gr.addColorStop(1, bottom);
  g.fillStyle = gr; g.fillRect(0, H * y0, W, H * (y1 - y0));
}
function tint(hex, k) { const c = new THREE.Color(hex); c.offsetHSL(0, 0, k); return '#' + c.getHexString(); }

const KINDS = {
  // 2x2 tiles per texture
  terrazzo: (g, W, H, o) => {
    const R = rnd(o.seed || 3), n = 2, s = W / n;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = tint(o.base, (R() - 0.5) * 0.04); g.fillRect(i * s, j * s, s, s); }
    noiseDots(g, W, H, 2600, o.chips || ['#8f8478', '#b7ab9b', '#6d7a8c', '#f4efe6', '#a78f72'], 2.2, o.seed || 3, 0.55);
    // soft sheen streaks (reflections)
    const gr = g.createLinearGradient(0, 0, W, H);
    gr.addColorStop(0, 'rgba(255,255,255,0.0)'); gr.addColorStop(0.45, 'rgba(255,255,255,0.10)'); gr.addColorStop(0.55, 'rgba(255,255,255,0.0)');
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
    g.strokeStyle = o.grout || 'rgba(70,60,52,0.55)'; g.lineWidth = 3;
    for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, H); g.stroke(); g.beginPath(); g.moveTo(0, i * s); g.lineTo(W, i * s); g.stroke(); }
    g.strokeStyle = 'rgba(255,255,255,0.25)'; g.lineWidth = 1.5;
    for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s + 2.5, 0); g.lineTo(i * s + 2.5, H); g.stroke(); g.beginPath(); g.moveTo(0, i * s + 2.5); g.lineTo(W, i * s + 2.5); g.stroke(); }
  },
  // one wall panel per texture width (vertical seams), darker towards the floor (fake AO)
  wallpanel: (g, W, H, o) => {
    vgrad(g, W, H, tint(o.base, 0.03), tint(o.base, -0.05));
    noiseDots(g, W, H, 500, ['rgba(0,0,0,0.6)', 'rgba(255,255,255,0.8)'], 1.6, o.seed || 7, 0.06);
    g.fillStyle = 'rgba(40,30,20,0.35)'; g.fillRect(0, 0, 4, H);
    g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(4, 0, 2, H);
    if (o.ao !== false) { const gr = g.createLinearGradient(0, H * 0.82, 0, H); gr.addColorStop(0, 'rgba(30,20,40,0)'); gr.addColorStop(1, 'rgba(30,20,40,0.35)'); g.fillStyle = gr; g.fillRect(0, H * 0.82, W, H * 0.18); }
    if (o.topAo) { const gr = g.createLinearGradient(0, 0, 0, H * 0.12); gr.addColorStop(0, 'rgba(30,20,40,0.25)'); gr.addColorStop(1, 'rgba(30,20,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H * 0.12); }
  },
  ceiling: (g, W, H, o) => {
    g.fillStyle = o.base || '#efece6'; g.fillRect(0, 0, W, H);
    noiseDots(g, W, H, 1400, ['rgba(120,110,100,1)'], 1.1, 11, 0.25);
    g.strokeStyle = 'rgba(150,145,140,0.9)'; g.lineWidth = 6;
    for (let i = 0; i <= 2; i++) { g.beginPath(); g.moveTo(i * W / 2, 0); g.lineTo(i * W / 2, H); g.stroke(); g.beginPath(); g.moveTo(0, i * H / 2); g.lineTo(W, i * H / 2); g.stroke(); }
  },
  wood: (g, W, H, o) => {
    const R = rnd(o.seed || 5), planks = o.planks || 6, ph = H / planks;
    for (let p = 0; p < planks; p++) {
      const base = tint(o.base, (R() - 0.5) * 0.08);
      g.fillStyle = base; g.fillRect(0, p * ph, W, ph);
      g.strokeStyle = tint(o.base, -0.12); g.globalAlpha = 0.45; g.lineWidth = 1.5;
      for (let k = 0; k < 9; k++) {
        const y0 = p * ph + R() * ph; g.beginPath(); g.moveTo(0, y0);
        for (let x = 0; x <= W; x += 32) g.lineTo(x, y0 + Math.sin(x * 0.01 + k + p) * ph * 0.12);
        g.stroke();
      }
      g.globalAlpha = 1;
      if (R() > 0.4) { g.strokeStyle = tint(o.base, -0.18); g.lineWidth = 2; const kx = R() * W, ky = p * ph + ph / 2; g.beginPath(); g.ellipse(kx, ky, 10, 4, 0, 0, 7); g.stroke(); }
      g.fillStyle = 'rgba(30,15,5,0.65)'; g.fillRect(0, p * ph, W, 3);
      const cut = R() * W; g.fillRect(cut, p * ph, 3, ph);
    }
  },
  concrete: (g, W, H, o) => {
    g.fillStyle = o.base; g.fillRect(0, 0, W, H);
    noiseDots(g, W, H, 3000, ['rgba(0,0,0,1)', 'rgba(255,255,255,1)'], 1.3, o.seed || 9, 0.08);
    const R = rnd(o.seed || 9);
    for (let i = 0; i < 7; i++) { g.globalAlpha = 0.07; g.fillStyle = '#2a2a30'; g.beginPath(); g.ellipse(R() * W, R() * H, 30 + R() * 70, 20 + R() * 40, R() * 3, 0, 7); g.fill(); }
    g.globalAlpha = 1;
    g.strokeStyle = 'rgba(40,40,48,0.5)'; g.lineWidth = 3; g.strokeRect(1, 1, W - 2, H - 2);
    g.strokeStyle = 'rgba(40,40,48,0.35)'; g.lineWidth = 1.5; g.beginPath(); let x = R() * W, y = 0; g.moveTo(x, y); for (let k = 0; k < 8; k++) { x += (R() - 0.5) * 60; y += H / 8; g.lineTo(x, y); } g.stroke();
  },
  blocks: (g, W, H, o) => {
    g.fillStyle = o.base; g.fillRect(0, 0, W, H);
    const bh = H / 8, bw = W / 4;
    for (let r = 0; r < 8; r++) for (let c = -1; c < 5; c++) {
      const x = c * bw + (r % 2 ? bw / 2 : 0);
      g.fillStyle = tint(o.base, ((r * 7 + c * 13) % 5 - 2) * 0.01); g.fillRect(x + 3, r * bh + 3, bw - 6, bh - 6);
    }
    g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 3;
    for (let r = 0; r <= 8; r++) { g.beginPath(); g.moveTo(0, r * bh); g.lineTo(W, r * bh); g.stroke(); }
    for (let r = 0; r < 8; r++) for (let c = 0; c < 5; c++) { const x = c * bw + (r % 2 ? bw / 2 : 0); g.beginPath(); g.moveTo(x, r * bh); g.lineTo(x, (r + 1) * bh); g.stroke(); }
    noiseDots(g, W, H, 800, ['rgba(0,0,0,1)'], 1.2, 21, 0.08);
    const gr = g.createLinearGradient(0, H * 0.85, 0, H); gr.addColorStop(0, 'rgba(20,20,40,0)'); gr.addColorStop(1, 'rgba(20,20,40,0.3)'); g.fillStyle = gr; g.fillRect(0, H * 0.85, W, H * 0.15);
  },
  carpet: (g, W, H, o) => {
    g.fillStyle = o.base; g.fillRect(0, 0, W, H);
    noiseDots(g, W, H, 4000, [tint(o.base, 0.08), tint(o.base, -0.08)], 1.5, 31, 0.7);
    g.strokeStyle = tint(o.base, 0.12); g.lineWidth = 4;
    for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(W / 2, H / 2, 40 + i * 50, 0, 7); g.stroke(); }
  },
  wallpaper: (g, W, H, o) => {
    g.fillStyle = o.base; g.fillRect(0, 0, W, H);
    g.fillStyle = tint(o.base, -0.05);
    for (let x = 0; x < W; x += 64) g.fillRect(x, 0, 22, H);
    g.fillStyle = tint(o.base, 0.04);
    for (let y = 32; y < H; y += 64) for (let x = 43; x < W; x += 64) { g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); }
    const gr = g.createLinearGradient(0, 0, 0, H * 0.15); gr.addColorStop(0, 'rgba(30,20,10,0.25)'); gr.addColorStop(1, 'rgba(30,20,10,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H * 0.15);
  },
  metal: (g, W, H, o) => {
    vgrad(g, W, H, tint(o.base, 0.06), tint(o.base, -0.06));
    g.strokeStyle = 'rgba(255,255,255,0.18)'; g.lineWidth = 1;
    for (let y = 0; y < H; y += 3) { g.globalAlpha = 0.3 + 0.3 * Math.sin(y * 0.7); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
    g.globalAlpha = 1;
    g.fillStyle = 'rgba(30,30,40,0.6)';
    for (const [x, y] of [[12, 12], [W - 12, 12], [12, H - 12], [W - 12, H - 12]]) { g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); }
    g.strokeStyle = 'rgba(20,20,30,0.6)'; g.lineWidth = 3; g.strokeRect(1, 1, W - 2, H - 2);
  },
};

const cache = new Map();
export function tex(kind, o = {}, rep = [1, 1]) {
  const key = kind + JSON.stringify(o);
  let base = cache.get(key);
  if (!base) {
    const size = o.size || [512, 512];
    base = canvasTex(size[0], size[1], (g, W, H) => KINDS[kind](g, W, H, o), { repeat: [1, 1] });
    base.anisotropy = 8;
    cache.set(key, base);
  }
  const t = base.clone(); t.needsUpdate = true;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]);
  return t;
}
export function texMat(kind, o, rep, extra = {}) { return soft('#ffffff', { map: tex(kind, o, rep), ...extra }); }
