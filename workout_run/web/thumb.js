// YouTube thumbnails for the POV cardio run, built from the video's own 3D worlds.
// Open thumb.html?v=A|B|C and screenshot at 1920x1080.
import * as THREE from 'three';
import { buildWorld } from './world.js';
import * as F from './figure.js';

const TL = await (await fetch('timeline.json')).json();
const W = 1920, H = 1080;
const V0 = new URLSearchParams(location.search).get('v') || 'A';
const V = { D: 'A', E: 'B', F: 'C' }[V0] || V0; // D/E/F reuse the scenes of A/B/C
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const ctx = document.getElementById('ui').getContext('2d');

// ------------------------------------------------------------------ hand-placed scenes
const coinRow = (x, s0, n, step, y = 1.1, arc = 0) => [...Array(n)].map((_, i) => ({
  x, y: y + arc * Math.sin(Math.PI * i / Math.max(1, n - 1)), z: -(s0 + i * step), t: 1e9,
}));
const SCENES = {
  A: { // sunny city morning, barrier ahead, parked trains, coin arc over the barrier
    world: 0, kind: 'lanes',
    obstacles: [
      { type: 'low', lane: 1, s: 16 },
      { type: 'train', lane: 0, s: 8, cars: 3, len: 43.8, speed: 0, t_meet: 0, scheme: 0 },
      { type: 'train', lane: 2, s: 30, cars: 3, len: 43.8, speed: 0, t_meet: 0, scheme: 1 },
      { type: 'high', lane: 2, s: 12 },
    ],
    coins: [...coinRow(0, 6, 4, 2.4), ...coinRow(0, 14, 5, 1.4, 1.4, 1.2), ...coinRow(0, 22, 6, 2.4)],
    cam: { x: 0, y: 2.3, s: -2, pitch: -0.1, fov: 68 },
  },
  B: { // oncoming trains with headlights on both sides, low barrier right in front
    world: 0, kind: 'lanes',
    obstacles: [
      { type: 'low_spike', lane: 1, s: 7.5 },
      { type: 'train', lane: 0, s: 12, cars: 3, len: 43.8, speed: 20, t_meet: 0, scheme: 2 },
      { type: 'train', lane: 2, s: 16, cars: 3, len: 43.8, speed: 20, t_meet: 0, scheme: 1 },
    ],
    coins: [...coinRow(0, 12, 8, 2.6, 1.3)],
    cam: { x: 0, y: 1.7, s: -2, pitch: -0.02, fov: 74 },
  },
  C: { // sky rail: trains on both sides, open track down the middle full of coins
    world: 2, kind: 'lanes', skyrail: true,
    obstacles: [
      { type: 'train', lane: 0, s: 4, cars: 4, len: 58.4, speed: 0, t_meet: 0, scheme: 3 },
      { type: 'train', lane: 2, s: 6, cars: 4, len: 58.4, speed: 0, t_meet: 0, scheme: 0 },
    ],
    coins: [...coinRow(-0.6, 8, 10, 2.4, 1.0), ...coinRow(0.6, 9.2, 10, 2.4, 1.0)],
    cam: { x: 0, y: 2.9, s: -3, pitch: -0.1, fov: 70 },
  },
};
const sc = SCENES[V];
const level = { index: 0, kind: sc.skyrail ? 'skyrail' : 'lanes', world: sc.world, length: 600, obstacles: sc.obstacles, coins: sc.coins, events: [] };
const w = buildWorld(0, level, TL);
// place coins (all visible), rotate a bit so faces show
sc.coins.forEach((c, i) => {
  const m = new THREE.Matrix4().compose(new THREE.Vector3(c.x, c.y, c.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0.35 * Math.sin(i), 0)), new THREE.Vector3(1.15, 1.15, 1.15));
  w.coinMesh.setMatrixAt(i, m);
});
w.coinMesh.instanceMatrix.needsUpdate = true;
for (const g of w.trains) { const o = g.userData; if (o.speed > 0) g.position.z = -o.s; }
const cam = new THREE.PerspectiveCamera(sc.cam.fov, W / H, 0.1, 700);
cam.position.set(sc.cam.x, sc.cam.y, -sc.cam.s);
cam.rotation.set(sc.cam.pitch, 0, 0, 'YXZ');
w.sky.position.copy(cam.position);
renderer.render(w.scene, cam);

// ------------------------------------------------------------------ 2D kit
await document.fonts.load('200px Lucky');
await document.fonts.load('100px Lilita');
const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

function speedLines(cx, cy, n, col, alpha, inner = 380) {
  ctx.save();
  for (let i = 0; i < n; i++) {
    const a = hash(i) * Math.PI * 2, r0 = inner + hash(i + 3) * 500, len = 250 + hash(i + 5) * 600;
    const wd = 3 + hash(i + 7) * 9;
    ctx.globalAlpha = alpha * (0.4 + 0.6 * hash(i + 9));
    ctx.fillStyle = col[i % col.length];
    ctx.beginPath();
    ctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0);
    ctx.lineTo(cx + Math.cos(a) * (r0 + len) - Math.sin(a) * wd, cy + Math.sin(a) * (r0 + len) + Math.cos(a) * wd);
    ctx.lineTo(cx + Math.cos(a) * (r0 + len) + Math.sin(a) * wd, cy + Math.sin(a) * (r0 + len) - Math.cos(a) * wd);
    ctx.closePath(); ctx.fill();
  }
  ctx.restore();
}

function glow(x, y, r, col, a) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.save(); ctx.globalAlpha = a; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore();
}

function coin(x, y, r, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(0.82, 1);
  ctx.shadowColor = 'rgba(255,190,0,0.9)'; ctx.shadowBlur = r * 0.8;
  ctx.fillStyle = '#b86e00'; ctx.beginPath(); ctx.arc(r * 0.12, 0, r, 0, 7); ctx.fill();
  ctx.shadowBlur = 0;
  const g = ctx.createRadialGradient(-r * 0.3, -r * 0.35, r * 0.1, 0, 0, r);
  g.addColorStop(0, '#fff7b8'); g.addColorStop(0.5, '#ffc928'); g.addColorStop(1, '#e08a00');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fill();
  ctx.lineWidth = r * 0.12; ctx.strokeStyle = '#c47a00'; ctx.beginPath(); ctx.arc(0, 0, r * 0.78, 0, 7); ctx.stroke();
  ctx.beginPath();
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.22 : r * 0.5; ctx.lineTo(Math.cos(a) * q, Math.sin(a) * q); }
  ctx.closePath(); ctx.fillStyle = '#ffe56a'; ctx.fill(); ctx.lineWidth = r * 0.07; ctx.strokeStyle = '#c07400'; ctx.stroke();
  ctx.restore();
}

// chunky human silhouette (tapered limbs) with a white rim, from the same pose rig as the video
function silhouette(pose, x, y, s, opt = {}) {
  const f = F.fk(pose);
  const P = (q) => [x + q[0] * s * (opt.flip ? -1 : 1), y - q[1] * s];
  const limb = (pts, w0, w1, col, extra = 0) => {
    for (let i = 0; i < pts.length - 1; i++) {
      const a = P(pts[i]), b = P(pts[i + 1]);
      const wa = (i === 0 ? w0 : (w0 + w1) / 2) * s + extra, wb = (i === 0 ? (w0 + w1) / 2 : w1) * s + extra;
      const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.moveTo(a[0] + nx * wa / 2, a[1] + ny * wa / 2); ctx.lineTo(b[0] + nx * wb / 2, b[1] + ny * wb / 2);
      ctx.lineTo(b[0] - nx * wb / 2, b[1] - ny * wb / 2); ctx.lineTo(a[0] - nx * wa / 2, a[1] - ny * wa / 2); ctx.closePath(); ctx.fill();
      ctx.beginPath(); ctx.arc(a[0], a[1], wa / 2, 0, 7); ctx.fill();
      ctx.beginPath(); ctx.arc(b[0], b[1], wb / 2, 0, 7); ctx.fill();
    }
  };
  const draw = (col, extra) => {
    limb(f.armL, 0.36, 0.24, col, extra);
    limb(f.legL, 0.52, 0.3, col, extra);
    // torso: shoulders wider than hips
    const hip = P(f.P), nk = P(f.N);
    const dx = nk[0] - hip[0], dy = nk[1] - hip[1], L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    const ws = 0.7 * s + extra, wh = 0.52 * s + extra;
    ctx.fillStyle = col;
    ctx.beginPath();
    ctx.moveTo(hip[0] + nx * wh / 2, hip[1] + ny * wh / 2);
    ctx.quadraticCurveTo((hip[0] + nk[0]) / 2 + nx * ws * 0.55, (hip[1] + nk[1]) / 2 + ny * ws * 0.55, nk[0] + nx * ws / 2, nk[1] + ny * ws / 2);
    ctx.arc(nk[0], nk[1], ws / 2, Math.atan2(ny, nx), Math.atan2(-ny, -nx), dx * ny - dy * nx > 0);
    ctx.quadraticCurveTo((hip[0] + nk[0]) / 2 - nx * ws * 0.55, (hip[1] + nk[1]) / 2 - ny * ws * 0.55, hip[0] - nx * wh / 2, hip[1] - ny * wh / 2);
    ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.arc(hip[0], hip[1], wh / 2, 0, 7); ctx.fill();
    // neck + head
    const hd = P(f.Hd);
    limb([f.N, [f.N[0] + (f.Hd[0] - f.N[0]) * 0.5, f.N[1] + (f.Hd[1] - f.N[1]) * 0.5]], 0.2, 0.18, col, extra);
    ctx.beginPath(); ctx.ellipse(hd[0], hd[1], 0.27 * s + extra / 2, 0.31 * s + extra / 2, 0, 0, 7); ctx.fill();
    limb(f.legR, 0.52, 0.3, col, extra);
    limb(f.armR, 0.36, 0.24, col, extra);
    // feet and hands
    for (const lg of [f.legL, f.legR]) { const ft = P(lg[2]); ctx.beginPath(); ctx.ellipse(ft[0] + 0.12 * s * (opt.flip ? -1 : 1), ft[1], 0.22 * s + extra / 2, 0.11 * s + extra / 2, 0, 0, 7); ctx.fill(); }
    for (const am of [f.armL, f.armR]) { const hn = P(am[2]); ctx.beginPath(); ctx.arc(hn[0], hn[1], 0.13 * s + extra / 2, 0, 7); ctx.fill(); }
  };
  ctx.save();
  ctx.shadowColor = opt.glow || 'rgba(255,255,255,0.9)'; ctx.shadowBlur = s * 0.5;
  draw('#ffffff', s * 0.16);
  ctx.shadowBlur = 0;
  draw('#0b0b0f', 0);
  ctx.restore();
}

function title(text, x, y, size, fills, opt = {}) {
  ctx.save();
  ctx.translate(x, y); ctx.rotate(opt.rot || 0);
  ctx.font = `${size}px ${opt.font || 'Lucky'}`;
  ctx.textAlign = opt.align || 'center'; ctx.textBaseline = 'alphabetic';
  ctx.lineJoin = 'round';
  // drop shadow
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillText(text, size * 0.05, size * 0.09);
  ctx.lineWidth = size * 0.3; ctx.strokeStyle = opt.outer || '#ffffff'; ctx.strokeText(text, 0, 0);
  ctx.lineWidth = size * 0.17; ctx.strokeStyle = opt.inner || '#1b0b00'; ctx.strokeText(text, 0, 0);
  const g = ctx.createLinearGradient(0, -size * 0.85, 0, 0);
  fills.forEach((c, i) => g.addColorStop(i / (fills.length - 1), c));
  ctx.fillStyle = g; ctx.fillText(text, 0, 0);
  // glossy top highlight
  ctx.save(); ctx.globalAlpha = 0.28; ctx.fillStyle = '#ffffff';
  ctx.beginPath(); ctx.rect(-2000, -size * 0.9, 4000, size * 0.36); ctx.clip(); ctx.fillText(text, 0, 0); ctx.restore();
  ctx.restore();
}

function sticker(x, y, r, lines, col, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
  ctx.fillStyle = '#ffffff';
  ctx.beginPath();
  for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2, q = i % 2 ? r * 1.08 : r * 1.18; ctx.lineTo(Math.cos(a) * q, Math.sin(a) * q); }
  ctx.closePath(); ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = col; ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fill();
  ctx.textAlign = 'center'; ctx.fillStyle = '#fff'; ctx.lineJoin = 'round';
  lines.forEach(([t, sz, dy]) => {
    ctx.font = `${sz}px Lucky`;
    ctx.lineWidth = sz * 0.18; ctx.strokeStyle = 'rgba(60,0,0,0.6)'; ctx.strokeText(t, 0, dy);
    ctx.fillText(t, 0, dy);
  });
  ctx.restore();
}

function tag(x, y, text, size, bg, fg = '#111', rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  ctx.font = `${size}px Lilita`;
  const w = ctx.measureText(text).width + size * 0.9, h = size * 1.35;
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 8;
  ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.roundRect(-w / 2 - 8, -h / 2 - 8, w + 16, h + 16, h * 0.32); ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = bg; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h * 0.26); ctx.fill();
  ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, 0, size * 0.06);
  ctx.restore();
}

function vignette(a = 0.45) {
  const g = ctx.createRadialGradient(W / 2, H * 0.55, H * 0.35, W / 2, H * 0.55, H * 1.05);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// ------------------------------------------------------------------ original cartoon runner, seen from behind
// (orange hoodie, teal backpack, backwards blue cap, jeans, white sneakers) — viewer = this runner
function runner(x, y, s, mode = 'run') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const OL = '#1a1020', LW = 7;
  const shape = (fn, fill, stroke = true) => { ctx.beginPath(); fn(); ctx.fillStyle = fill; ctx.fill(); if (stroke) { ctx.lineWidth = LW; ctx.strokeStyle = OL; ctx.lineJoin = 'round'; ctx.stroke(); } };
  const grad = (x0, y0, x1, y1, a, b) => { const g = ctx.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, a); g.addColorStop(1, b); return g; };
  const limb = (pts, w, fill) => {
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = OL; ctx.lineWidth = w + LW * 2; ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(...p) : ctx.moveTo(...p))); ctx.stroke();
    ctx.strokeStyle = fill; ctx.lineWidth = w; ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(...p) : ctx.moveTo(...p))); ctx.stroke();
  };
  const jump = mode === 'jump';
  // ground shadow
  if (!jump) { ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.beginPath(); ctx.ellipse(0, 280, 150, 28, 0, 0, 7); ctx.fill(); }
  // legs (jeans)
  const jeans = grad(-80, 0, 80, 0, '#3b6fc4', '#24467f');
  if (!jump) {
    limb([[-45, 10], [-58, 140], [-52, 248]], 62, jeans);
    limb([[45, 10], [66, 118], [74, 150]], 64, jeans);
    // planted sneaker (heel view)
    shape(() => ctx.ellipse(-52, 266, 46, 26, 0, 0, 7), '#f4f4f4');
    shape(() => ctx.rect(-80, 250, 56, 10), '#e2312d', false);
    // kicked-up sneaker: sole towards the camera
    shape(() => ctx.ellipse(78, 176, 44, 58, 0.15, 0, 7), '#f4f4f4');
    shape(() => ctx.ellipse(80, 182, 32, 44, 0.15, 0, 7), '#9aa1ab');
    ctx.strokeStyle = '#6f7680'; ctx.lineWidth = 4;
    for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(60, 182 + i * 14); ctx.lineTo(100, 178 + i * 14); ctx.stroke(); }
  } else {
    limb([[-45, 10], [-95, 95], [-60, 130]], 62, jeans);
    limb([[45, 10], [95, 95], [60, 130]], 62, jeans);
    for (const sd of [-1, 1]) {
      shape(() => ctx.ellipse(sd * 62, 150, 44, 52, sd * -0.3, 0, 7), '#f4f4f4');
      shape(() => ctx.ellipse(sd * 62, 155, 30, 38, sd * -0.3, 0, 7), '#9aa1ab');
    }
  }
  // arms behind the torso first (forward-swinging arm)
  const sleeve = grad(-150, -280, 150, -100, '#ff9a3c', '#e85a0c');
  if (!jump) limb([[-112, -262], [-172, -178], [-140, -128]], 58, sleeve);
  // hoodie torso
  shape(() => {
    ctx.moveTo(-122, -282); ctx.quadraticCurveTo(0, -300, 122, -282);
    ctx.quadraticCurveTo(128, -130, 98, 18); ctx.quadraticCurveTo(0, 34, -98, 18);
    ctx.quadraticCurveTo(-128, -130, -122, -282); ctx.closePath();
  }, grad(-120, -280, 120, 20, '#ff8f2e', '#e2560a'));
  shape(() => ctx.roundRect(-100, 0, 200, 30, 12), '#d24d08');
  // backpack
  for (const sd of [-1, 1]) limb([[sd * 66, -272], [sd * 74, -200]], 16, '#0e6f73');
  shape(() => ctx.roundRect(-78, -240, 156, 170, 34), grad(0, -240, 0, -70, '#1fc3c8', '#0f8a8f'));
  shape(() => ctx.roundRect(-56, -150, 112, 62, 18), '#0f9ca1');
  ctx.strokeStyle = '#ffd21f'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-40, -130); ctx.lineTo(40, -130); ctx.stroke();
  // hood bunched at the neck
  shape(() => ctx.ellipse(0, -280, 92, 34, 0, 0, 7), '#cf4f08');
  // arms in front (back-swinging arm / raised arms when jumping)
  if (!jump) {
    limb([[114, -262], [176, -160], [158, -62]], 60, sleeve);
    shape(() => ctx.arc(156, -50, 26, 0, 7), '#c98b5e');
  } else {
    limb([[-112, -262], [-190, -330], [-215, -420]], 56, sleeve);
    limb([[112, -262], [190, -330], [215, -420]], 56, sleeve);
    shape(() => ctx.arc(-218, -440, 26, 0, 7), '#c98b5e');
    shape(() => ctx.arc(218, -440, 26, 0, 7), '#c98b5e');
  }
  // neck, ears, back of the head, backwards cap
  shape(() => ctx.roundRect(-26, -330, 52, 46, 14), '#c98b5e');
  for (const sd of [-1, 1]) shape(() => ctx.ellipse(sd * 66, -368, 16, 22, 0, 0, 7), '#c98b5e');
  shape(() => ctx.ellipse(0, -372, 68, 74, 0, 0, 7), grad(0, -440, 0, -300, '#3a2618', '#24160c'));
  shape(() => { ctx.ellipse(0, -398, 72, 58, 0, Math.PI, 0); ctx.lineTo(72, -380); ctx.quadraticCurveTo(0, -368, -72, -380); ctx.closePath(); }, grad(-70, -450, 70, -380, '#3d8bff', '#1f55c9'));
  shape(() => ctx.ellipse(0, -372, 64, 20, 0, 0, Math.PI), '#ffd21f');
  shape(() => ctx.roundRect(-16, -392, 32, 14, 6), '#1a1020', false);
  shape(() => ctx.arc(0, -452, 9, 0, 7), '#1f55c9');
  ctx.restore();
}

// ------------------------------------------------------------------ the designs
if (V0 === 'D') {
  const sg = ctx.createLinearGradient(0, 0, 0, H);
  sg.addColorStop(0, 'rgba(255,170,60,0.28)'); sg.addColorStop(0.5, 'rgba(255,200,120,0.05)'); sg.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = sg; ctx.fillRect(0, 0, W, H);
  glow(W / 2, 560, 520, 'rgba(255,220,140,0.9)', 0.5);
  speedLines(W / 2, 560, 70, ['#ffffff', '#ffe08a'], 0.55, 430);
  vignette(0.4);
  coin(300, 560, 70, -0.2); coin(1640, 560, 62, 0.25); coin(1500, 880, 48, 0.1); coin(420, 900, 54, -0.1);
  ctx.save(); ctx.shadowColor = 'rgba(255,240,200,0.9)'; ctx.shadowBlur = 60; runner(W / 2, 800, 0.95); ctx.restore();
  title('SUBWAY SURFERS', W / 2, 200, 170, ['#fff36b', '#ffd21f', '#ff9a00'], { rot: -0.02 });
  title('MORNING RUN', W / 2, 380, 150, ['#ffffff', '#e8f4ff', '#bfe0ff'], { rot: -0.02, outer: '#ff8a00' });
  sticker(1700, 820, 118, [['16', 110, 28], ['MIN', 48, 86]], '#ff2d55', 0.18);
  tag(300, 1010, 'POV CARDIO WARM-UP', 52, '#2bd67b', '#062b16', -0.04);
} else if (V0 === 'E') {
  const cx = W / 2, cy = 560;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 24; i++) {
    const a = i / 24 * Math.PI * 2;
    ctx.fillStyle = i % 2 ? 'rgba(255,180,60,0.20)' : 'rgba(255,230,140,0.12)';
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a - 0.07) * 1600, cy + Math.sin(a - 0.07) * 1600); ctx.lineTo(cx + Math.cos(a + 0.07) * 1600, cy + Math.sin(a + 0.07) * 1600); ctx.fill();
  }
  ctx.restore();
  glow(cx, cy, 480, 'rgba(255,200,90,1)', 0.7);
  speedLines(cx, cy, 80, ['#ffffff', '#ffb347'], 0.5, 460);
  vignette(0.5);
  coin(250, 420, 78, -0.3); coin(1680, 400, 72, 0.3); coin(170, 840, 60, 0.1); coin(1760, 820, 56, -0.2);
  const bx = cx, by = 940, bw = 820;
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
  for (const sd of [-1, 1]) { ctx.fillStyle = '#4a4f58'; ctx.fillRect(bx + sd * bw / 2 - 34, by - 70, 68, 180); ctx.fillStyle = '#8a919c'; ctx.fillRect(bx + sd * bw / 2 - 40, by - 82, 80, 26); }
  ctx.shadowColor = 'transparent';
  ctx.beginPath(); ctx.roundRect(bx - bw / 2, by - 46, bw, 92, 12); ctx.save(); ctx.clip();
  ctx.fillStyle = '#ffffff'; ctx.fillRect(bx - bw / 2, by - 46, bw, 92);
  ctx.fillStyle = '#e2312d';
  for (let i = -2; i < 13; i++) { const x0 = bx - bw / 2 + i * 80; ctx.beginPath(); ctx.moveTo(x0, by + 46); ctx.lineTo(x0 + 40, by + 46); ctx.lineTo(x0 + 120, by - 46); ctx.lineTo(x0 + 80, by - 46); ctx.fill(); }
  ctx.restore();
  ctx.lineWidth = 8; ctx.strokeStyle = '#2a2d33'; ctx.stroke();
  for (const sd of [-1, 1]) { ctx.fillStyle = '#ff3b30'; ctx.shadowColor = '#ff3b30'; ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(bx + sd * bw / 2, by - 98, 18, 0, 7); ctx.fill(); }
  ctx.restore();
  ctx.save(); ctx.shadowColor = 'rgba(255,240,200,0.9)'; ctx.shadowBlur = 60; runner(cx, 700, 0.82, 'jump'); ctx.restore();
  title('SUBWAY SURFERS', W / 2, 175, 150, ['#ffffff', '#ffffff', '#ffe0b0'], { rot: -0.03, outer: '#ff5a1f' });
  title('CAN YOU KEEP UP?', W / 2, 335, 150, ['#fff36b', '#ffc21f', '#ff6a00'], { rot: -0.03 });
  tag(W / 2, 1030, 'POV CARDIO RUN  •  16 MIN', 52, '#ffd21f', '#1b0b00');
} else if (V0 === 'F') {
  speedLines(W / 2, 520, 90, ['#ffffff', '#ff9d2e', '#ffd21f'], 0.6, 360);
  vignette(0.45);
  coin(330, 380, 66, -0.25); coin(1600, 380, 62, 0.2);
  ctx.save(); ctx.shadowColor = 'rgba(180,230,255,0.95)'; ctx.shadowBlur = 60; runner(W / 2, 790, 0.92); ctx.restore();
  title('SUBWAY SURFERS', W / 2, 190, 165, ['#fff36b', '#ffd21f', '#ff8a00'], { rot: -0.03 });
  tag(W / 2, 330, 'REAL LIFE WORKOUT  •  16 MIN', 62, '#2a9de0', '#ffffff');
  const cols = ['#2bd67b', '#2ad1ff', '#ffcf2e', '#b06bff', '#ff3b5c'];
  cols.forEach((c, i) => {
    const x = 120 + i * 78, y = 1000;
    ctx.beginPath(); ctx.arc(x, y, 30, 0, 7); ctx.fillStyle = c; ctx.fill();
    ctx.lineWidth = 7; ctx.strokeStyle = '#fff'; ctx.stroke();
  });
  sticker(1700, 900, 112, [['5', 120, 24], ['LEVELS', 40, 80]], '#ff2d55', -0.15);
} else if (V === 'A') {
  // warm sunrise wash = "morning"
  const sg = ctx.createLinearGradient(0, 0, 0, H);
  sg.addColorStop(0, 'rgba(255,170,60,0.30)'); sg.addColorStop(0.5, 'rgba(255,200,120,0.05)'); sg.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = sg; ctx.fillRect(0, 0, W, H);
  glow(W / 2, 520, 520, 'rgba(255,220,140,0.9)', 0.55);
  speedLines(W / 2, 560, 70, ['#ffffff', '#ffe08a'], 0.55, 430);
  vignette(0.4);
  coin(300, 560, 70, -0.2); coin(1640, 520, 62, 0.25); coin(1500, 860, 48, 0.1); coin(420, 880, 54, -0.1);
  silhouette(F.runPose(0.9), W / 2 - 20, 1035, 178, { glow: 'rgba(255,235,170,1)' });
  title('MORNING', W / 2, 205, 205, ['#fff36b', '#ffd21f', '#ff9a00'], { rot: -0.02 });
  title('WARM-UP RUN', W / 2, 395, 150, ['#ffffff', '#e8f4ff', '#bfe0ff'], { rot: -0.02, outer: '#ff8a00' });
  sticker(1690, 230, 128, [['16', 120, 30], ['MIN', 52, 92]], '#ff2d55', 0.18);
  tag(300, 1000, 'NO EQUIPMENT', 54, '#2bd67b', '#062b16', -0.04);
} else if (V === 'B') {
  // sunrise burst behind a leaping runner between two oncoming trains
  const cx = W / 2, cy = 560;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 24; i++) {
    const a = i / 24 * Math.PI * 2;
    ctx.fillStyle = i % 2 ? 'rgba(255,180,60,0.20)' : 'rgba(255,230,140,0.12)';
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a - 0.07) * 1600, cy + Math.sin(a - 0.07) * 1600); ctx.lineTo(cx + Math.cos(a + 0.07) * 1600, cy + Math.sin(a + 0.07) * 1600); ctx.fill();
  }
  ctx.restore();
  glow(cx, cy, 480, 'rgba(255,200,90,1)', 0.75);
  speedLines(cx, cy, 80, ['#ffffff', '#ffb347'], 0.5, 460);
  vignette(0.5);
  coin(250, 380, 78, -0.3); coin(1680, 360, 72, 0.3); coin(170, 820, 60, 0.1); coin(1760, 800, 56, -0.2);
  const leap = { lean: 14, headTilt: -8, hipL: 92, knL: 60, hipR: -55, knR: 75, shL: 105, elL: -15, shR: -115, elR: 20, lift: 0 };
  // striped hazard barrier the runner is clearing
  const bx = cx, by = 900, bw = 760;
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
  for (const sd of [-1, 1]) { ctx.fillStyle = '#4a4f58'; ctx.fillRect(bx + sd * bw / 2 - 34, by - 70, 68, 180); ctx.fillStyle = '#8a919c'; ctx.fillRect(bx + sd * bw / 2 - 40, by - 82, 80, 26); }
  ctx.shadowColor = 'transparent';
  ctx.beginPath(); ctx.roundRect(bx - bw / 2, by - 46, bw, 92, 12); ctx.save(); ctx.clip();
  ctx.fillStyle = '#ffffff'; ctx.fillRect(bx - bw / 2, by - 46, bw, 92);
  ctx.fillStyle = '#e2312d';
  for (let i = -2; i < 12; i++) { const x0 = bx - bw / 2 + i * 80; ctx.beginPath(); ctx.moveTo(x0, by + 46); ctx.lineTo(x0 + 40, by + 46); ctx.lineTo(x0 + 120, by - 46); ctx.lineTo(x0 + 80, by - 46); ctx.fill(); }
  ctx.restore();
  ctx.lineWidth = 8; ctx.strokeStyle = '#2a2d33'; ctx.stroke();
  for (const sd of [-1, 1]) { ctx.fillStyle = '#ff3b30'; ctx.shadowColor = '#ff3b30'; ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(bx + sd * bw / 2, by - 98, 18, 0, 7); ctx.fill(); }
  ctx.restore();
  silhouette(leap, cx - 20, 790, 150, { glow: 'rgba(255,240,190,1)' });
  title('CAN YOU', W / 2, 190, 170, ['#ffffff', '#ffffff', '#ffe0b0'], { rot: -0.03, outer: '#ff5a1f' });
  title('KEEP UP?', W / 2, 370, 205, ['#fff36b', '#ffc21f', '#ff6a00'], { rot: -0.03 });
  tag(W / 2, 1012, 'POV CARDIO RUN  •  16 MIN', 58, '#ffd21f', '#1b0b00');
} else {
  speedLines(W / 2, 520, 90, ['#ffffff', '#ff9d2e', '#ffd21f'], 0.6, 360);
  vignette(0.45);
  coin(330, 330, 66, -0.25); coin(1600, 320, 62, 0.2);
  silhouette(F.runPose(2.4), W / 2, 1010, 165, { glow: 'rgba(160,220,255,1)' });
  title('RUN ON', W / 2 - 330, 230, 190, ['#fff36b', '#ffd21f', '#ff8a00'], { rot: -0.04 });
  title('TRAINS!', W / 2 + 360, 230, 190, ['#ffffff', '#eaf6ff', '#b8dcff'], { rot: 0.03, outer: '#2a9de0' });
  tag(W / 2, 360, '16-MIN MORNING CARDIO', 66, '#2a9de0', '#ffffff');
  // five level pips = "5 worlds" progress hook
  const cols = ['#2bd67b', '#2ad1ff', '#ffcf2e', '#b06bff', '#ff3b5c'];
  cols.forEach((c, i) => {
    const x = 120 + i * 78, y = 1000;
    ctx.beginPath(); ctx.arc(x, y, 30, 0, 7); ctx.fillStyle = c; ctx.fill();
    ctx.lineWidth = 7; ctx.strokeStyle = '#fff'; ctx.stroke();
  });
  sticker(1700, 900, 112, [['5', 120, 24], ['LEVELS', 40, 80]], '#ff2d55', -0.15);
}
window.ready = true;
