// Character v2: soft-shaded ball head + pill body with detailed clothing, sculpted hair, flat shoes,
// and a joint rig (hip-knee-ankle, shoulder-elbow-wrist) driven by a real gait cycle with planted feet.
import * as THREE from 'three';
import { canvasTex, roundRect, inkMat, INK_HEX, V3 } from './lib.js';

// ---------------------------------------------------------------- soft toon shading
function ramp(vals) {
  const d = new Uint8Array(vals.length * 4);
  vals.forEach((v, i) => { const b = Math.round(v * 255); d.set([b, b, b, 255], i * 4); });
  const t = new THREE.DataTexture(d, vals.length, 1, THREE.RGBAFormat);
  t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; t.needsUpdate = true;
  return t;
}
export const SOFT = ramp([0.30, 0.42, 0.62, 0.86, 0.97, 1.0, 1.0]);
const mcache = new Map();
export function soft(color, opts = {}) {
  const k = Object.keys(opts).length ? null : color;
  if (k && mcache.has(k)) return mcache.get(k);
  const m = new THREE.MeshToonMaterial({ color, gradientMap: SOFT, ...opts });
  if (k) mcache.set(k, m);
  return m;
}

// thick character outline (inverted hull, thickness grows gently with distance)
function hullMat(thick) {
  return new THREE.ShaderMaterial({
    uniforms: { thick: { value: thick } },
    vertexShader: `uniform float thick;
      void main(){
        vec4 mv = modelViewMatrix * vec4(position,1.0);
        float d = -mv.z;
        float t = thick * clamp(d/3.0, 0.5, 6.0);
        vec3 n = normalize(normalMatrix * normal);
        mv.xyz += n * t;
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `void main(){ gl_FragColor = vec4(0.055,0.045,0.07,1.0); }`,
    side: THREE.BackSide,
  });
}
const HULL = hullMat(0.03), HULL_S = hullMat(0.017);
function outline(m, small = false) {
  const h = new THREE.Mesh(m.geometry, small ? HULL_S : HULL);
  h.layers.set(1); h.castShadow = false; h.receiveShadow = false;
  m.add(h); return m;
}
function mk(geo, mat, cast = true) { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = true; return m; }

// ---------------------------------------------------------------- face (512 px, planar on the front hemisphere)
export function drawFace(g, f) {
  const S = 512, R = 250;
  g.clearRect(0, 0, S, S);
  g.lineCap = 'round'; g.lineJoin = 'round';
  const ink = INK_HEX;
  const cx = 256 + (f.lookX || 0) * 0.07 * R, cy = 252 + (f.lookY || 0) * 0.05 * R;
  const ex = 0.29 * R, ey = cy - 0.03 * R;
  const e = f.expr || 'neutral';
  const both = (fn) => { fn(cx - ex, -1); fn(cx + ex, 1); };
  const LW = 0.05 * R;
  // ---- eyes
  if (f.blink && e !== 'happy' && e !== 'laugh') {
    g.strokeStyle = ink; g.lineWidth = LW * 0.9;
    both((x) => { g.beginPath(); g.moveTo(x - 0.09 * R, ey + 0.02 * R); g.quadraticCurveTo(x, ey + 0.06 * R, x + 0.09 * R, ey + 0.02 * R); g.stroke(); });
  } else if (e === 'happy' || e === 'laugh') {
    g.strokeStyle = ink; g.lineWidth = LW;
    both((x) => { g.beginPath(); g.arc(x, ey + 0.06 * R, 0.09 * R, Math.PI * 1.12, Math.PI * 1.88); g.stroke(); });
  } else if (e === 'shock') {
    both((x) => {
      g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x, ey - 0.02 * R, 0.15 * R, 0.19 * R, 0, 0, 7); g.fill();
      g.strokeStyle = ink; g.lineWidth = LW * 0.8; g.stroke();
      g.fillStyle = ink; g.beginPath(); g.ellipse(x + (f.lookX || 0) * 0.03 * R, ey, 0.06 * R, 0.07 * R, 0, 0, 7); g.fill();
    });
  } else {
    both((x, s) => {
      g.fillStyle = ink; g.beginPath(); g.ellipse(x, ey, 0.075 * R, 0.115 * R, 0, 0, 7); g.fill();
      g.fillStyle = '#ffffff'; g.beginPath(); g.arc(x + 0.025 * R, ey - 0.045 * R, 0.022 * R, 0, 7); g.fill();
      const lid = e === 'bored' ? 0.5 : e === 'smug' ? 0.45 : e === 'sleepy' ? 0.7 : e === 'angry' || e === 'determined' ? 0.25 : 0;
      if (lid > 0) {
        const top = ey - 0.13 * R, cut = top + lid * 0.26 * R;
        g.fillStyle = f.skin || '#f5f2ea'; g.fillRect(x - 0.12 * R, top - 0.05 * R, 0.24 * R, cut - top + 0.05 * R);
        g.strokeStyle = ink; g.lineWidth = LW * 0.75;
        g.beginPath();
        if (e === 'angry' || e === 'determined') { g.moveTo(x - 0.1 * R, cut - s * 0.03 * R); g.lineTo(x + 0.1 * R, cut + s * 0.03 * R); }
        else { g.moveTo(x - 0.1 * R, cut); g.lineTo(x + 0.1 * R, cut); }
        g.stroke();
      }
    });
  }
  // ---- brows (thick rounded bars)
  const brow = (x, s, tilt, dy, len = 0.12) => {
    g.strokeStyle = ink; g.lineWidth = 0.07 * R;
    dy -= (f.browUp || 0) * 0.07;
    g.beginPath(); g.moveTo(x - len * R, ey - 0.25 * R + dy * R - s * tilt * R); g.quadraticCurveTo(x, ey - 0.28 * R + dy * R - (f.browArc || 0.02) * R, x + len * R, ey - 0.25 * R + dy * R + s * tilt * R); g.stroke();
  };
  const browMap = { angry: [0.06, 0.04], determined: [0.04, 0.03], worried: [-0.05, -0.02], sad: [-0.05, 0.0], shock: [-0.02, -0.1],
    bored: [0, 0.03], sleepy: [0, 0.04], neutral: [0, 0], happy: [-0.01, -0.03], laugh: [-0.01, -0.05] };
  if (e === 'smug') { brow(cx - ex, -1, 0.0, 0.04); brow(cx + ex, 1, -0.04, -0.05); }
  else { const [tl, dy] = browMap[e] || [0, 0]; both((x, s) => brow(x, s, tl, dy)); }
  // ---- glasses
  if (f.glasses) {
    g.strokeStyle = ink; g.lineWidth = LW * 0.7;
    both((x) => { g.beginPath(); g.arc(x, ey, 0.16 * R, 0, 7); g.stroke(); });
    g.beginPath(); g.moveTo(cx - ex + 0.16 * R, ey - 0.02 * R); g.quadraticCurveTo(cx, ey - 0.08 * R, cx + ex - 0.16 * R, ey - 0.02 * R); g.stroke();
  }
  // ---- mustache
  if (f.mustache) {
    g.fillStyle = ink;
    const my = cy + 0.2 * R;
    g.beginPath();
    g.moveTo(cx, my - 0.02 * R);
    g.bezierCurveTo(cx - 0.1 * R, my - 0.09 * R, cx - 0.24 * R, my - 0.04 * R, cx - 0.22 * R, my + 0.12 * R);
    g.bezierCurveTo(cx - 0.17 * R, my + 0.05 * R, cx - 0.08 * R, my + 0.07 * R, cx, my + 0.05 * R);
    g.bezierCurveTo(cx + 0.08 * R, my + 0.07 * R, cx + 0.17 * R, my + 0.05 * R, cx + 0.22 * R, my + 0.12 * R);
    g.bezierCurveTo(cx + 0.24 * R, my - 0.04 * R, cx + 0.1 * R, my - 0.09 * R, cx, my - 0.02 * R);
    g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.18)'; g.lineWidth = 3;
    for (let i = -3; i <= 3; i++) { if (!i) continue; g.beginPath(); g.moveTo(cx + i * 0.03 * R, my - 0.03 * R); g.lineTo(cx + i * 0.035 * R, my + 0.05 * R); g.stroke(); }
  }
  // ---- mouth
  const my = cy + (f.mustache ? 0.36 : 0.32) * R, talk = f.talk || 0;
  g.strokeStyle = ink; g.fillStyle = ink; g.lineWidth = LW;
  if (talk > 0.05 && e !== 'happy' && e !== 'laugh') {
    const vs = f.vowel || 0; const h = (0.05 + talk * 0.12) * R * (1 - 0.35 * vs), w = (0.08 + talk * 0.03) * R * (1 + 0.45 * vs);
    g.beginPath(); g.ellipse(cx, my, w, h, 0, 0, 7); g.fill();
    if (h > 0.08 * R) { g.fillStyle = '#e8616d'; g.beginPath(); g.ellipse(cx, my + h * 0.45, w * 0.6, h * 0.38, 0, 0, 7); g.fill(); }
  } else if (e === 'happy' || e === 'laugh') {
    const w = (e === 'laugh' ? 0.2 : 0.16) * R, d = (e === 'laugh' ? 0.2 : 0.14) * R;
    g.beginPath(); g.moveTo(cx - w, my - 0.04 * R); g.quadraticCurveTo(cx, my - 0.01 * R, cx + w, my - 0.04 * R); g.quadraticCurveTo(cx, my + d * 1.6, cx - w, my - 0.04 * R); g.fill();
    g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(cx - w * 0.8, my - 0.03 * R); g.quadraticCurveTo(cx, my - 0.005 * R, cx + w * 0.8, my - 0.03 * R); g.lineTo(cx + w * 0.7, my + 0.02 * R); g.quadraticCurveTo(cx, my + 0.04 * R, cx - w * 0.7, my + 0.02 * R); g.fill();
    g.fillStyle = '#e8616d'; g.beginPath(); g.ellipse(cx, my + d * 0.7, w * 0.45, d * 0.28, 0, 0, 7); g.fill();
  } else if (e === 'shock') {
    g.beginPath(); g.ellipse(cx, my + 0.03 * R, 0.08 * R, 0.11 * R, 0, 0, 7); g.fill();
    g.fillStyle = '#e8616d'; g.beginPath(); g.ellipse(cx, my + 0.08 * R, 0.05 * R, 0.035 * R, 0, 0, 7); g.fill();
  } else if (e === 'angry') {
    g.beginPath(); roundRect(g, cx - 0.17 * R, my - 0.07 * R, 0.34 * R, 0.15 * R, 0.05 * R); g.fill();
    g.fillStyle = '#ffffff'; g.beginPath(); roundRect(g, cx - 0.14 * R, my - 0.045 * R, 0.28 * R, 0.1 * R, 0.03 * R); g.fill();
    g.strokeStyle = ink; g.lineWidth = 4;
    for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(cx + i * 0.055 * R, my - 0.045 * R); g.lineTo(cx + i * 0.055 * R, my + 0.055 * R); g.stroke(); }
    g.beginPath(); g.moveTo(cx - 0.14 * R, my + 0.005 * R); g.lineTo(cx + 0.14 * R, my + 0.005 * R); g.stroke();
  } else if (e === 'smug') {
    g.beginPath(); g.moveTo(cx - 0.12 * R, my + 0.02 * R); g.quadraticCurveTo(cx + 0.04 * R, my + 0.07 * R, cx + 0.15 * R, my - 0.05 * R); g.stroke();
  } else if (e === 'worried' || e === 'sad') {
    g.beginPath(); g.moveTo(cx - 0.11 * R, my + 0.05 * R); g.quadraticCurveTo(cx - 0.04 * R, my - 0.03 * R, cx, my + 0.015 * R); g.quadraticCurveTo(cx + 0.05 * R, my + 0.06 * R, cx + 0.11 * R, my - 0.01 * R); g.stroke();
  } else if (e === 'bored' || e === 'sleepy') {
    g.beginPath(); g.moveTo(cx - 0.09 * R, my + 0.02 * R); g.lineTo(cx + 0.09 * R, my + 0.01 * R); g.stroke();
  } else if (e === 'determined') {
    g.beginPath(); g.moveTo(cx - 0.11 * R, my + 0.03 * R); g.lineTo(cx + 0.11 * R, my); g.stroke();
  } else {
    g.beginPath(); g.moveTo(cx - 0.09 * R, my); g.quadraticCurveTo(cx, my + 0.06 * R, cx + 0.09 * R, my); g.stroke();
  }
  if (f.sweat) {
    g.fillStyle = '#9fe3ff'; g.strokeStyle = ink; g.lineWidth = 5;
    const drop = (sx, sy, sc) => { g.beginPath(); g.moveTo(sx, sy - 0.12 * R * sc); g.quadraticCurveTo(sx + 0.08 * R * sc, sy, sx, sy + 0.065 * R * sc); g.quadraticCurveTo(sx - 0.08 * R * sc, sy, sx, sy - 0.12 * R * sc); g.fill(); g.stroke();
      g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.arc(sx - 0.02 * R * sc, sy - 0.01 * R * sc, 0.018 * R * sc, 0, 7); g.fill(); g.fillStyle = '#9fe3ff'; };
    const ph = f.sweatT || 0;
    drop(cx + 0.46 * R, cy - 0.42 * R + ((ph * 0.9) % 1) * 0.28 * R, 1.0);
    drop(cx - 0.44 * R, cy - 0.5 * R + (((ph + 0.5) * 0.7) % 1) * 0.22 * R, 0.75);
    drop(cx + 0.18 * R, cy - 0.62 * R + (((ph + 0.25) * 0.8) % 1) * 0.12 * R, 0.6);
  }
  if (f.tears) {
    g.fillStyle = 'rgba(110,190,255,0.85)'; g.strokeStyle = ink; g.lineWidth = 4;
    both((x) => { g.beginPath(); g.moveTo(x - 0.05 * R, ey + 0.1 * R); g.quadraticCurveTo(x - 0.09 * R, ey + 0.35 * R, x - 0.03 * R, ey + 0.5 * R); g.lineTo(x + 0.04 * R, ey + 0.5 * R); g.quadraticCurveTo(x + 0.02 * R, ey + 0.3 * R, x + 0.05 * R, ey + 0.1 * R); g.closePath(); g.fill(); g.stroke(); });
  }
  if (f.blush) { g.fillStyle = 'rgba(255,120,140,0.4)'; both((x, s) => { g.beginPath(); g.ellipse(x + s * 0.05 * R, ey + 0.2 * R, 0.09 * R, 0.045 * R, 0, 0, 7); g.fill(); }); }
}

// ---------------------------------------------------------------- clothing (lathe UV: u around, front at u=0.5; canvas top = body top)
function speckle(g, W, H, n, a = 0.05) {
  for (let i = 0; i < n; i++) {
    const x = (i * 7919) % W, y = (i * 104729) % H;
    g.fillStyle = i % 2 ? `rgba(255,255,255,${a})` : `rgba(0,0,0,${a})`;
    g.fillRect(x, y, 2 + (i % 3), 2 + (i % 2));
  }
}
function dashed(g, pts, color = 'rgba(20,17,27,0.55)', w = 3) {
  g.save(); g.setLineDash([10, 8]); g.strokeStyle = color; g.lineWidth = w;
  g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) g.lineTo(p[0], p[1]); g.stroke(); g.restore();
}
function shade(c, k) { const col = new THREE.Color(c); col.offsetHSL(0, 0, k); return '#' + col.getHexString(); }

function clothTexture(o) {
  return canvasTex(1024, 512, (g, W, H) => {
    const fx = W / 2, ink = INK_HEX;
    g.lineCap = 'round'; g.lineJoin = 'round';
    g.fillStyle = o.body; g.fillRect(0, 0, W, H);
    // trousers under the belt
    const beltY = H * 0.79;
    g.fillStyle = o.pants || '#2c3448'; g.fillRect(0, beltY, W, H - beltY);
    const ol = (w = 5) => { g.strokeStyle = ink; g.lineWidth = w; };
    if (o.outfit === 'hoodie') {
      g.fillStyle = shade(o.body, -0.07); g.fillRect(0, 0, W, H * 0.07);
      ol(4); g.beginPath(); g.moveTo(0, H * 0.07); g.lineTo(W, H * 0.07); g.stroke();
      // kangaroo pocket
      g.fillStyle = shade(o.body, -0.04);
      g.beginPath(); g.moveTo(fx - 130, beltY - 8); g.lineTo(fx - 100, H * 0.5); g.lineTo(fx + 100, H * 0.5); g.lineTo(fx + 130, beltY - 8); g.closePath(); g.fill();
      ol(5); g.stroke();
      dashed(g, [[fx - 112, beltY - 14], [fx - 88, H * 0.52], [fx + 88, H * 0.52], [fx + 112, beltY - 14]]);
      // drawstrings
      g.strokeStyle = '#f4f1e8'; g.lineWidth = 7;
      for (const s of [-1, 1]) { g.beginPath(); g.moveTo(fx + s * 22, H * 0.06); g.quadraticCurveTo(fx + s * 30, H * 0.2, fx + s * 24, H * 0.34); g.stroke(); }
      g.fillStyle = ink; for (const s of [-1, 1]) g.fillRect(fx + s * 24 - 5, H * 0.33, 10, 14);
      dashed(g, [[0, H * 0.76], [W, H * 0.76]]);
    } else if (o.outfit === 'suit' || o.outfit === 'cardigan') {
      const inner = o.inner || '#f2f0ea';
      const vB = o.outfit === 'suit' ? H * 0.5 : beltY;
      g.fillStyle = inner;
      g.beginPath(); g.moveTo(fx - 70, 0); g.lineTo(fx + 70, 0); g.lineTo(fx + (o.outfit === 'suit' ? 4 : 34), vB); g.lineTo(fx - (o.outfit === 'suit' ? 4 : 34), vB); g.closePath(); g.fill();
      if (o.outfit === 'suit') { g.fillStyle = inner; g.fillRect(fx - 4, vB, 8, beltY - vB); }
      if (o.tie) {
        g.fillStyle = o.tie;
        g.beginPath(); g.moveTo(fx - 14, 8); g.lineTo(fx + 14, 8); g.lineTo(fx + 22, H * 0.42); g.lineTo(fx, H * 0.48); g.lineTo(fx - 22, H * 0.42); g.closePath(); g.fill(); ol(4); g.stroke();
        g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 6;
        for (let y = 40; y < H * 0.42; y += 34) { g.beginPath(); g.moveTo(fx - 16, y + 10); g.lineTo(fx + 16, y - 6); g.stroke(); }
        g.fillStyle = o.tie; g.beginPath(); roundRect(g, fx - 16, 0, 32, 22, 6); g.fill(); ol(4); g.stroke();
      }
      // lapels / open edges
      g.fillStyle = shade(o.body, 0.06);
      for (const s of [-1, 1]) {
        g.beginPath(); g.moveTo(fx + s * 70, 0); g.lineTo(fx + s * (o.outfit === 'suit' ? 4 : 34), vB); g.lineTo(fx + s * 110, H * 0.22); g.lineTo(fx + s * 100, 0); g.closePath(); g.fill();
        ol(5); g.beginPath(); g.moveTo(fx + s * 70, 0); g.lineTo(fx + s * (o.outfit === 'suit' ? 4 : 34), vB); g.stroke();
        g.beginPath(); g.moveTo(fx + s * 70, 0); g.lineTo(fx + s * 110, H * 0.22); g.lineTo(fx + s * (o.outfit === 'suit' ? 20 : 40), vB * 0.85); g.stroke();
        dashed(g, [[fx + s * 82, 6], [fx + s * (o.outfit === 'suit' ? 18 : 46), vB]]);
      }
      // buttons + pockets
      g.fillStyle = o.button || '#e8c547';
      for (const y of [H * 0.56, H * 0.68]) { g.beginPath(); g.arc(fx + 30, y, 10, 0, 7); g.fill(); ol(3); g.stroke(); }
      for (const s of [-1, 1]) { g.fillStyle = shade(o.body, -0.05); g.fillRect(fx + s * 160 - 45, H * 0.6, 90, 12); ol(4); g.strokeRect(fx + s * 160 - 45, H * 0.6, 90, 12); }
      if (o.outfit === 'suit') { g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(fx + 150, H * 0.27); g.lineTo(fx + 170, H * 0.22); g.lineTo(fx + 190, H * 0.27); g.fill(); g.fillStyle = shade(o.body, -0.05); g.fillRect(fx + 140, H * 0.27, 60, 10); ol(3); g.strokeRect(fx + 140, H * 0.27, 60, 10); }
    } else if (o.outfit === 'stripe') {
      g.fillStyle = o.stripe || '#ffffff';
      for (let y = 34; y < beltY - 10; y += 52) g.fillRect(0, y, W, 20);
      g.fillStyle = shade(o.body, -0.12); g.fillRect(0, 0, W, 18); ol(4); g.beginPath(); g.moveTo(0, 18); g.lineTo(W, 18); g.stroke();
      g.beginPath(); g.arc(fx, -20, 60, 0.2, Math.PI - 0.2); g.stroke();
    } else if (o.outfit === 'polo') {
      g.fillStyle = '#ffffff';
      for (const s of [-1, 1]) { g.beginPath(); g.moveTo(fx, 4); g.lineTo(fx + s * 70, 0); g.lineTo(fx + s * 58, H * 0.12); g.closePath(); g.fill(); ol(4); g.stroke(); }
      g.fillStyle = shade(o.body, -0.06); g.fillRect(fx - 12, 10, 24, H * 0.24); ol(4); g.strokeRect(fx - 12, 10, 24, H * 0.24);
      g.fillStyle = '#ffffff'; for (const y of [H * 0.12, H * 0.2]) { g.beginPath(); g.arc(fx, y, 6, 0, 7); g.fill(); }
      g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(fx + 120, H * 0.22, 14, 0, 7); g.fill(); ol(3); g.stroke();
    } else if (o.outfit === 'shirt') {
      g.fillStyle = shade(o.body, 0.08);
      for (const s of [-1, 1]) { g.beginPath(); g.moveTo(fx, 6); g.lineTo(fx + s * 60, 0); g.lineTo(fx + s * 46, H * 0.11); g.closePath(); g.fill(); ol(4); g.stroke(); }
      g.fillStyle = o.tie || '#2e8b57';
      g.beginPath(); g.moveTo(fx - 11, 10); g.lineTo(fx + 11, 10); g.lineTo(fx + 17, H * 0.44); g.lineTo(fx, H * 0.5); g.lineTo(fx - 17, H * 0.44); g.closePath(); g.fill(); ol(4); g.stroke();
      g.fillStyle = shade(o.body, -0.05); g.fillRect(fx + 95, H * 0.24, 70, 60); ol(4); g.strokeRect(fx + 95, H * 0.24, 70, 60);
      g.fillStyle = '#3b6fc4'; g.fillRect(fx + 110, H * 0.2, 7, 40);
      g.strokeStyle = '#d23b3b'; g.lineWidth = 5; g.beginPath(); g.moveTo(fx - 60, 0); g.lineTo(fx - 120, H * 0.36); g.stroke();
      g.fillStyle = '#ffffff'; g.fillRect(fx - 150, H * 0.36, 64, 82); ol(4); g.strokeRect(fx - 150, H * 0.36, 64, 82);
      g.fillStyle = '#3b6fc4'; g.fillRect(fx - 144, H * 0.38, 52, 22); g.fillStyle = '#9aa3b5'; g.fillRect(fx - 144, H * 0.47, 40, 6); g.fillRect(fx - 144, H * 0.5, 30, 6);
    } else if (o.outfit === 'vest') {
      // dark shirt base, open hi-vis vest on top
      g.fillStyle = o.inner || '#25304a'; g.fillRect(fx - 60, 0, 120, beltY);
      const vc = o.vest || '#ff7a1a';
      g.fillStyle = vc; g.fillRect(0, 0, fx - 60, beltY); g.fillRect(fx + 60, 0, W - fx - 60, beltY);
      ol(5); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(fx + s * 60, 0); g.lineTo(fx + s * 60, beltY); g.stroke(); }
      for (const y of [H * 0.42, H * 0.62]) {
        g.fillStyle = '#ffe34d'; g.fillRect(0, y - 4, fx - 60, 34); g.fillRect(fx + 60, y - 4, W - fx - 60, 34);
        g.fillStyle = '#d9dee8'; g.fillRect(0, y + 4, fx - 60, 18); g.fillRect(fx + 60, y + 4, W - fx - 60, 18);
      }
      for (const s of [-1, 1]) { g.fillStyle = shade(vc, -0.06); g.fillRect(fx + s * 140 - 40, H * 0.68, 80, 50); ol(4); g.strokeRect(fx + s * 140 - 40, H * 0.68, 80, 50); }
      dashed(g, [[fx - 70, 0], [fx - 70, beltY]]); dashed(g, [[fx + 70, 0], [fx + 70, beltY]]);
    }
    speckle(g, W, H, 900, 0.035);
    // belt + buckle
    g.fillStyle = o.belt || '#3a2a22'; g.fillRect(0, beltY - 6, W, 26);
    ol(4); g.beginPath(); g.moveTo(0, beltY - 6); g.lineTo(W, beltY - 6); g.moveTo(0, beltY + 20); g.lineTo(W, beltY + 20); g.stroke();
    g.fillStyle = '#e3c25a'; g.beginPath(); roundRect(g, fx - 26, beltY - 12, 52, 38, 8); g.fill(); ol(4); g.stroke();
    g.fillStyle = '#b8932c'; g.beginPath(); roundRect(g, fx - 14, beltY - 2, 28, 18, 4); g.fill();
    // side seam hint
    g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 6; for (const x of [W * 0.0 + 2, W * 0.25, W * 0.75]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, beltY); g.stroke(); }
  });
}

// sculpted hair cap: a sphere shell whose lower edge follows a hairline (with a zig-zag fringe)
function hairCap(R, { front = 0.95, side = 1.45, back = 1.85, zig = 0.09, teeth = 7, top = 0, topFront = 0, bald = 0 } = {}) {
  const geo = new THREE.SphereGeometry(R, 56, 36);
  const p = geo.attributes.position, v = new V3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const r = v.length(); let th = Math.acos(THREE.MathUtils.clamp(v.y / r, -1, 1));
    const a = Math.atan2(v.x, v.z); // 0 = front
    const ca = Math.cos(a);
    let hl = ca > 0 ? THREE.MathUtils.lerp(side, front, ca) : THREE.MathUtils.lerp(side, back, -ca);
    if (ca > 0.2) hl += zig * Math.abs(Math.sin(a * teeth)) * ca;
    let tmin = 0;
    if (top) tmin = ca > 0 ? THREE.MathUtils.lerp(top, topFront || top, ca) : top * 0.9;
    th = THREE.MathUtils.clamp(th, tmin, hl);
    if (bald && ca > bald) th = hl;
    const st = Math.sin(th), az = Math.atan2(v.x, v.z);
    v.set(r * st * Math.sin(az), r * Math.cos(th), r * st * Math.cos(az));
    p.setXYZ(i, v.x, v.y, v.z);
  }
  geo.computeVertexNormals();
  return geo;
}

// ---------------------------------------------------------------- rig
const CYL = new THREE.CylinderGeometry(1, 1, 1, 10);
const UPY = new V3(0, 1, 0);
const _a = new V3(), _b = new V3(), _d = new V3();
function stick(r) { const m = new THREE.Mesh(CYL, inkMat); m.castShadow = true; m.userData.r = r; return m; }
function setStick(m, p, q) {
  _a.subVectors(q, p); const len = _a.length();
  m.position.addVectors(p, q).multiplyScalar(0.5);
  if (len > 1e-5) m.quaternion.setFromUnitVectors(UPY, _a.divideScalar(len));
  const r = m.userData.r; m.scale.set(r, Math.max(len, 1e-4), r);
}
function ik(A, C, l1, l2, hint, outB, outC) {
  _b.subVectors(C, A); let dist = _b.length();
  const dir = _b.clone().divideScalar(dist || 1);
  dist = Math.min(dist, (l1 + l2) * 0.999);
  outC.copy(A).addScaledVector(dir, dist);
  const a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist);
  const h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  _d.copy(hint).addScaledVector(dir, -hint.dot(dir));
  if (_d.lengthSq() < 1e-8) _d.set(0, 0, 1);
  _d.normalize();
  outB.copy(A).addScaledVector(dir, a).addScaledVector(_d, h);
}
const blobTex = canvasTex(128, 128, (g) => {
  const gr = g.createRadialGradient(64, 64, 4, 64, 64, 62);
  gr.addColorStop(0, 'rgba(30,40,90,0.55)'); gr.addColorStop(0.6, 'rgba(30,40,90,0.3)'); gr.addColorStop(1, 'rgba(30,40,90,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
});
const smooth = (t) => t * t * (3 - 2 * t);
const THIGH = 0.4, SHIN = 0.4, UARM = 0.29, FARM = 0.29, BODY_H = 0.72;

let SEED = 1;
export class Char {
  constructor(o) {
    this.o = o = Object.assign({ body: '#2bb3a3', hair: 'short', hairColor: '#5a3a22', glasses: false, outfit: 'plain',
      skin: '#f5f2ea', width: 1, mustache: false, name: 'c', shoe: '#1d1b24' }, o);
    this.seed = (SEED++) * 1.37;
    const R = this.root = new THREE.Group(); R.name = o.name;
    const T = this.torso = new THREE.Group(); R.add(T);
    const w = o.width;
    const prof = [[0, 0], [0.12, 0.006], [0.195, 0.035], [0.232, 0.09], [0.25, 0.2], [0.248, 0.34], [0.236, 0.46], [0.214, 0.56], [0.18, 0.64], [0.12, 0.695], [0.05, 0.716], [0, 0.72]]
      .map(([r, y]) => new THREE.Vector2(r * w, y));
    this.body = outline(mk(new THREE.LatheGeometry(prof, 48, Math.PI, Math.PI * 2), soft('#ffffff', { map: clothTexture(o) })));
    T.add(this.body);
    const HR = this.HR = 0.29;
    const H = this.head = new THREE.Group(); H.position.set(0, BODY_H + HR * 0.66, 0); T.add(H);
    this.headMesh = outline(mk(new THREE.SphereGeometry(HR, 48, 32), soft(o.skin, { emissive: '#4a4c58' })));
    H.add(this.headMesh);
    const fg = new THREE.SphereGeometry(HR * 1.005, 56, 40, 0, Math.PI, 0, Math.PI);
    const pos = fg.attributes.position, uv = fg.attributes.uv;
    for (let i = 0; i < pos.count; i++) uv.setXY(i, 0.5 + pos.getX(i) / (2 * HR * 0.98), 0.5 + pos.getY(i) / (2 * HR * 0.98));
    this.faceTex = canvasTex(512, 512, () => {}); this.faceTex.anisotropy = 8;
    const face = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: this.faceTex, transparent: true, depthWrite: false }));
    face.layers.set(1); face.renderOrder = 2; H.add(face);
    this.faceKey = '';
    this._hair(o);
    this.legs = [[stick(0.026), stick(0.024)], [stick(0.026), stick(0.024)]];
    this.arms = [[stick(0.022), stick(0.021)], [stick(0.022), stick(0.021)]];
    for (const l of [...this.legs, ...this.arms]) for (const s of l) R.add(s);
    this.joints = [];
    for (let i = 0; i < 4; i++) { const j = new THREE.Mesh(new THREE.SphereGeometry(1, 10, 8), inkMat); j.scale.setScalar(0.026); R.add(j); this.joints.push(j); }
    this.hands = [0, 1].map(() => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.048, 16, 12), inkMat); m.castShadow = true; R.add(m); return m; });
    const shoeGeo = new THREE.SphereGeometry(1, 20, 12);
    this.feet = [0, 1].map(() => {
      const g = new THREE.Group();
      const m = new THREE.Mesh(shoeGeo, inkMat); m.scale.set(0.075, 0.042, 0.13); m.position.set(0, 0.036, 0.05); m.castShadow = true;
      g.add(m); R.add(g); return g;
    });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.layers.set(1); this.blob.renderOrder = 1; R.add(this.blob);
    this.knee = [new V3(), new V3()]; this.elbow = [new V3(), new V3()];
    this.footP = [new V3(), new V3()]; this.footPitch = [0, 0]; this.handP = [new V3(), new V3()];
  }
  _hair(o) {
    const HR = this.HR, H = this.head, c = o.hairColor;
    const add = (geo, color, rot = [0, 0, 0], p = [0, 0, 0], ol = true) => {
      const m = mk(geo, soft(color)); m.rotation.set(...rot); m.position.set(...p); if (ol) outline(m); H.add(m); return m;
    };
    if (o.hair === 'short') add(hairCap(HR * 1.045, { front: 0.92, side: 1.5, back: 1.95, zig: 0.12, teeth: 9 }), c);
    else if (o.hair === 'bun') { add(hairCap(HR * 1.045, { front: 0.8, side: 1.6, back: 2.0, zig: 0.05, teeth: 5 }), c); add(new THREE.SphereGeometry(HR * 0.4, 24, 16), c, [0, 0, 0], [0, HR * 0.92, -HR * 0.5]); }
    else if (o.hair === 'side') add(new THREE.SphereGeometry(HR * 1.045, 40, 12, Math.PI * 0.82, Math.PI * 1.36, 1.02, 0.78), c);
    else if (o.hair === 'curly') {
      add(hairCap(HR * 1.03, { front: 0.95, side: 1.5, back: 1.9, zig: 0.0 }), c, [0, 0, 0], [0, 0, 0], false);
      for (let i = 0; i < 16; i++) {
        const a = (i / 16) * Math.PI * 2, th = 0.35 + (i % 3) * 0.28;
        add(new THREE.SphereGeometry(HR * 0.27, 14, 10), c, [0, 0, 0], [Math.sin(a) * Math.sin(th) * HR * 1.0, Math.cos(th) * HR * 1.0, Math.cos(a) * Math.sin(th) * HR * 1.0 - HR * 0.08]);
      }
    } else if (o.hair === 'cap') {
      add(hairCap(HR * 1.07, { front: 1.15, side: 1.35, back: 1.55, zig: 0 }), o.capColor || '#2d4ea8');
      const brim = add(new THREE.CylinderGeometry(HR * 0.82, HR * 0.82, 0.028, 32, 1, false, -Math.PI / 2, Math.PI), o.capColor || '#2d4ea8', [-0.1, 0, 0], [0, HR * 0.42, HR * 0.5]);
      brim.scale.set(1, 1, 0.78);
      add(new THREE.SphereGeometry(HR * 0.08, 10, 8), shade(o.capColor || '#2d4ea8', -0.1), [0, 0, 0], [0, HR * 1.06, 0]);
    } else if (o.hair === 'beanie') {
      add(hairCap(HR * 1.08, { front: 1.05, side: 1.3, back: 1.45, zig: 0 }), o.capColor || '#1d2b53');
      const band = add(new THREE.TorusGeometry(HR * 0.97, HR * 0.1, 10, 40), shade(o.capColor || '#1d2b53', -0.06));
      band.rotation.x = Math.PI / 2 - 0.12; band.position.y = HR * 0.36;
    }
    if (o.earmuffs) for (const s of [-1, 1]) add(new THREE.SphereGeometry(HR * 0.3, 16, 10), '#2b2b33', [0, 0, 0], [s * HR * 0.97, HR * 0.02, -HR * 0.04]);
  }
  // p: {t,x,y,z,yaw, walk(phase rad), stride, lift, action, hands, expr, talk, look, pitch, roll, lean, sit, sitH, scale, jump, tap, squash}
  pose(p) {
    const o = this.o, R = this.root, T = this.torso, t = p.t || 0;
    R.visible = p.visible !== false;
    R.position.set(p.x || 0, p.y || 0, p.z || 0);
    R.rotation.y = p.yaw || 0;
    R.scale.setScalar(p.scale ?? 1);
    const ph = p.walk, st = p.stride ?? 0.5, D = 2 * st, STANCE = 0.6, S = STANCE * D;
    let hipY = 0.765, lean = p.lean || 0, roll = 0, twist = 0;
    const legZ = [0, 0];
    for (let i = 0; i < 2; i++) {
      const s = i ? -1 : 1, f = this.footP[i];
      f.set(s * 0.11, 0, 0.0); this.footPitch[i] = 0;
      if (ph != null) {
        let c = ph / (Math.PI * 2) + i * 0.5; c -= Math.floor(c);
        if (c < STANCE) { const u = c / STANCE; f.z = S / 2 - u * S; this.footPitch[i] = u > 0.8 ? (u - 0.8) / 0.2 * 0.35 : 0; }
        else {
          const u = (c - STANCE) / (1 - STANCE), e = smooth(u);
          f.z = -S / 2 + e * S;
          f.y = Math.sin(Math.PI * u) * 0.17 * (p.lift ?? 1);
          this.footPitch[i] = u < 0.35 ? 0.45 * (1 - u / 0.35) : -0.25 * Math.sin(Math.PI * (u - 0.35) / 0.65);
        }
        legZ[i] = f.z / (S / 2);
      }
      if (p.feet && p.feet[i]) f.copy(p.feet[i]);
    }
    if (ph != null) {
      const c0 = ph / (Math.PI * 2);
      hipY = 0.735 + 0.03 * Math.cos(4 * Math.PI * (c0 - STANCE / 2));
      roll = Math.sin(2 * Math.PI * c0) * 0.045; twist = -Math.sin(2 * Math.PI * c0) * 0.1; lean += 0.08;
    } else {
      hipY = 0.765 + Math.sin(t * 2.2 + this.seed) * 0.005;
      roll = Math.sin(t * 0.9 + this.seed) * 0.015;
    }
    if (p.sit) { hipY = p.sitH ?? 0.52; this.footP[0].set(0.14, 0, 0.42); this.footP[1].set(-0.14, 0, 0.42); }
    if (p.jump) hipY += p.jump;
    if (p.tap) { const k = Math.max(0, Math.sin(t * 13)); this.footPitch[1] = -k * 0.5; this.footP[1].y = k * 0.02; }
    T.position.set(0, hipY - 0.025, 0);
    T.rotation.set(lean, twist, roll + (p.tilt || 0));
    const br = 1 + Math.sin(t * 2.4 + this.seed) * 0.012 + (ph != null ? 0.015 * Math.cos(4 * Math.PI * (ph / (Math.PI * 2))) : 0);
    this.body.scale.set(1, br, 1);
    if (p.squash) this.body.scale.set(1 + p.squash, br * (1 - p.squash), 1 + p.squash);
    const hsh = (k) => { const x = Math.sin(k * 127.1 + this.seed * 311.7) * 43758.5453; return x - Math.floor(x); };
    const sk = Math.floor((t + this.seed * 5.3) / 0.78);
    const sacX = (hsh(sk) - 0.5) * 0.7, sacY = (hsh(sk + 31.7) - 0.5) * 0.35;
    const talkV = p.talk || 0, take = p.take || 0;
    const nodP = Math.sin(t * 1.7 + this.seed) * 0.025 + Math.sin(t * 3.1 + this.seed * 2) * 0.012 + talkV * 0.07 * Math.sin(t * 9) - take * 0.14;
    const nodY = Math.sin(t * 0.9 + this.seed * 3) * 0.05;
    const nodR = Math.sin(t * 1.3 + this.seed * 4) * 0.03 + talkV * 0.04 * Math.sin(t * 6.3);
    this._life = { sacX, sacY, talkV, take };
    if (take) this.body.scale.set(1 + take * 0.05, this.body.scale.y * (1 - take * 0.06), 1 + take * 0.05);
    this.head.rotation.set(nodP + (p.pitch || 0) - lean * 0.4 + (ph != null ? 0.03 * Math.cos(4 * Math.PI * ph / (Math.PI * 2) + 0.6) : 0), (p.look || 0) + nodY - twist * 0.6, (p.roll || 0) + nodR - roll * 0.5);
    this.head.position.y = BODY_H * br + this.HR * 0.66 + (p.headBob || 0);
    T.updateMatrix();
    const act = p.action || (ph != null ? 'walk' : 'idle');
    for (let i = 0; i < 2; i++) {
      const s = i ? -1 : 1, h = this.handP[i];
      switch (act) {
        case 'walk': { const sw = -legZ[i]; h.set(s * 0.3, 0.14 + Math.abs(sw) * 0.04, sw * 0.22 + 0.04); break; }
        case 'cross': h.set(i ? 0.08 : -0.08, i ? 0.33 : 0.37, 0.29); break;
        case 'hips': h.set(s * 0.26, 0.22, 0.04); break;
        case 'up': h.set(s * 0.38, 1.12 + Math.sin(t * 9 + i) * 0.04, 0.14); break;
        case 'carry': h.set(s * 0.13, 0.27, 0.36); break;
        case 'desk': h.set(s * 0.22, 0.27, 0.46); break;
        case 'behindHead': h.set(s * 0.14, 1.03, -0.12); break;
        case 'stopwatch': if (i === 1) h.set(-0.13, 0.66, 0.33); else h.set(0.3, 0.12, 0.04); break;
        case 'point': if (i === 1) h.set(-0.26, 0.66, 0.58); else h.set(0.3, 0.12, 0.04); break;
        case 'shrug': h.set(s * 0.44, 0.46, 0.14); break;
        case 'phone': if (i === 1) h.set(-0.07, 0.6, 0.32); else h.set(0.3, 0.12, 0.04); break;
        default: h.set(s * 0.3, 0.12 + Math.sin(t * 2.2 + this.seed + i) * 0.01, 0.05);
      }
      if (p.gesture && i === 1 && !p.hands) h.set(-0.24, 0.42 + talkV * 0.22 + Math.sin(t * 5) * 0.04, 0.32 + talkV * 0.1);
      if (p.hands && p.hands[i]) h.copy(p.hands[i]);
    }
    const w = o.width;
    for (let i = 0; i < 2; i++) {
      const s = i ? -1 : 1;
      const hip = new V3(s * 0.1 * w, 0.05, 0).applyMatrix4(T.matrix);
      const foot = this.footP[i];
      const ankle = new V3(foot.x, foot.y + 0.045, foot.z);
      const hint = p.sit ? new V3(s * 0.15, 0.6, 1) : new V3(s * 0.15, 0.05, 1);
      const footOut = new V3();
      ik(hip, ankle, THIGH, SHIN, hint, this.knee[i], footOut);
      setStick(this.legs[i][0], hip, this.knee[i]); setStick(this.legs[i][1], this.knee[i], footOut);
      this.joints[i].position.copy(this.knee[i]);
      this.feet[i].position.set(footOut.x, footOut.y - 0.045, footOut.z);
      this.feet[i].rotation.set(this.footPitch[i], s * 0.1, 0);
      const sh = new V3(s * 0.2 * w, 0.5, 0.0).applyMatrix4(T.matrix);
      let hand = this.handP[i].clone().applyMatrix4(T.matrix);
      if (p.handsWorld && p.handsWorld[i]) { const wv = p.handsWorld[i].clone().sub(R.position).applyAxisAngle(new V3(0, 1, 0), -(p.yaw || 0)).divideScalar(p.scale ?? 1); hand = wv; }
      const out = act === 'cross' || act === 'hips' || act === 'behindHead' || act === 'up' || act === 'shrug';
      const ehint = out ? new V3(s * 1, act === 'behindHead' ? 0.3 : -0.3, -0.4) : new V3(s * 0.4, -0.15, -1);
      const handOut = new V3();
      ik(sh, hand, UARM, FARM, ehint, this.elbow[i], handOut);
      setStick(this.arms[i][0], sh, this.elbow[i]); setStick(this.arms[i][1], this.elbow[i], handOut);
      this.joints[2 + i].position.copy(this.elbow[i]);
      this.hands[i].position.copy(handOut);
    }
    // contact shadow under the feet
    this.blob.visible = !p.noBlob;
    this.blob.position.set(0, 0.012 - (p.y || 0) / (p.scale ?? 1) * 0, 0.02);
    this.blob.scale.set(0.95, 0.75, 1);
    // face
    const blink = ((t + this.seed * 3.1) % 3.6) < 0.11 && !p.noBlink;
    const f = { expr: p.expr || 'neutral', blink, talk: p.talk ? Math.round(p.talk * 3) / 3 : 0, glasses: o.glasses, mustache: o.mustache,
      sweat: p.sweat, sweatT: p.sweat ? Math.round(t * 12) / 12 : 0, blush: p.blush, tears: p.tears, skin: o.skin,
      lookX: (p.eyeX ?? 0) + (p.eyeX == null ? this._life.sacX : 0), lookY: (p.eyeY ?? 0) + (p.eyeY == null ? this._life.sacY : 0),
      browUp: Math.round((this._life.talkV * 0.8 + this._life.take) * 4) / 4, vowel: p.talk ? Math.round((Math.sin(t * 17) * 0.5 + 0.5) * 2) / 2 : 0 };
    const key = JSON.stringify(f);
    if (key !== this.faceKey) { this.faceKey = key; drawFace(this.faceTex.userData.ctx, f); this.faceTex.needsUpdate = true; }
  }
  handWorld(i, out = new V3()) {
    this.root.updateMatrixWorld(true);
    return out.copy(this.hands[i].position).applyMatrix4(this.root.matrixWorld);
  }
}
