// Toon toolkit: materials, outlines, text textures, faces, props and the stick-figure character rig.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const V3 = THREE.Vector3;
export const INK = new THREE.Color('#14111b');
export const INK_HEX = '#14111b';

// ---------------------------------------------------------------- materials
const gradData = new Uint8Array([95, 95, 95, 255, 140, 140, 140, 255, 205, 205, 205, 255, 245, 245, 245, 255, 255, 255, 255, 255]);
export const GRAD = new THREE.DataTexture(gradData, 5, 1, THREE.RGBAFormat);
GRAD.minFilter = GRAD.magFilter = THREE.LinearFilter;
GRAD.generateMipmaps = false;
GRAD.needsUpdate = true;

const tcache = new Map();
export function toon(color, opts = {}) {
  const k = Object.keys(opts).length ? null : color;
  if (k && tcache.has(k)) return tcache.get(k);
  const m = new THREE.MeshToonMaterial({ color, gradientMap: GRAD, ...opts });
  if (k) tcache.set(k, m);
  return m;
}
export const inkMat = new THREE.MeshBasicMaterial({ color: INK });

export function hullMat(thick = 0.016, color = INK) {
  return new THREE.ShaderMaterial({
    uniforms: { thick: { value: thick }, col: { value: new THREE.Color(color) } },
    vertexShader: `uniform float thick;
      void main(){
        vec4 mv = modelViewMatrix * vec4(position,1.0);
        float d = -mv.z;
        float t = thick * clamp(d/3.2, 0.55, 5.0);
        vec3 n = normalize(normalMatrix * normal);
        mv.xyz += n * t;
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `uniform vec3 col; void main(){ gl_FragColor = vec4(col,1.0); }`,
    side: THREE.BackSide,
  });
}
const HULL = hullMat(0.016);
const HULL_THIN = hullMat(0.009);
export function outline(mesh, thin = false) {
  const h = new THREE.Mesh(mesh.geometry, thin ? HULL_THIN : HULL);
  h.layers.set(1);
  h.castShadow = false; h.receiveShadow = false;
  h.userData.hull = true;
  mesh.add(h);
  return mesh;
}

export function mesh(geo, mat, { cast = true, recv = true } = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = cast; m.receiveShadow = recv;
  return m;
}
export function box(w, h, d, color, { x = 0, y = 0, z = 0, cast = true, recv = true, mat } = {}) {
  const m = mesh(new THREE.BoxGeometry(w, h, d, Math.min(48, Math.ceil(w / 4)), Math.min(8, Math.ceil(h / 4)), Math.min(48, Math.ceil(d / 4))), mat || toon(color), { cast, recv });
  m.position.set(x, y, z);
  return m;
}
export function rbox(w, h, d, r, color, opts = {}) {
  const m = mesh(new RoundedBoxGeometry(w, h, d, 3, r), opts.mat || toon(color), opts);
  if (opts.x !== undefined) m.position.set(opts.x, opts.y || 0, opts.z || 0);
  return m;
}
export function cyl(rt, rb, h, color, seg = 24, opts = {}) {
  return mesh(new THREE.CylinderGeometry(rt, rb, h, seg), opts.mat || toon(color), opts);
}
export function sph(r, color, opts = {}) {
  return mesh(new THREE.SphereGeometry(r, opts.ws || 24, opts.hs || 16), opts.mat || toon(color), opts);
}

// ---------------------------------------------------------------- textures
export function canvasTex(w, h, draw, { repeat, nearest = false } = {}) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const g = c.getContext('2d');
  draw(g, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  if (nearest) { t.magFilter = THREE.NearestFilter; }
  t.userData = { canvas: c, ctx: g };
  return t;
}
export function roundRect(g, x, y, w, h, r) {
  g.beginPath();
  g.moveTo(x + r, y); g.lineTo(x + w - r, y); g.quadraticCurveTo(x + w, y, x + w, y + r);
  g.lineTo(x + w, y + h - r); g.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  g.lineTo(x + r, y + h); g.quadraticCurveTo(x, y + h, x, y + h - r);
  g.lineTo(x, y + r); g.quadraticCurveTo(x, y, x + r, y); g.closePath();
}
// A flat sign: plate with text (front face only gets the texture)
export function sign(text, { w = 2, h = 0.5, bg = '#1d2b53', fg = '#ffd23f', px = 512, font = 900, sub = null, arrow = null, border = '#0e1530', depth = 0.08, size = 0.62 } = {}) {
  const ph = Math.round(px * h / w);
  const tex = canvasTex(px, ph, (g, W, H) => {
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    g.strokeStyle = border; g.lineWidth = Math.max(6, H * 0.06); g.strokeRect(0, 0, W, H);
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    let fs = H * size * (sub ? 0.8 : 1);
    g.font = `${font} ${fs}px Montserrat`;
    let tx = W / 2;
    if (arrow) tx = W / 2 - H * 0.35 * (arrow === 'left' ? -1 : 1);
    while (g.measureText(text).width > W * (arrow ? 0.72 : 0.9) && fs > 8) { fs *= 0.92; g.font = `${font} ${fs}px Montserrat`; }
    g.fillText(text, tx, sub ? H * 0.38 : H * 0.53);
    if (sub) { g.font = `700 ${H * 0.22}px Montserrat`; g.fillText(sub, W / 2, H * 0.78); }
    if (arrow) {
      const ax = arrow === 'left' ? H * 0.75 : W - H * 0.75, ay = H / 2, s = H * 0.28;
      g.save(); g.translate(ax, ay); g.rotate(arrow === 'up' ? -Math.PI / 2 : arrow === 'left' ? Math.PI : 0);
      g.beginPath(); g.moveTo(-s, -s * 0.45); g.lineTo(0, -s * 0.45); g.lineTo(0, -s);
      g.lineTo(s, 0); g.lineTo(0, s); g.lineTo(0, s * 0.45); g.lineTo(-s, s * 0.45); g.closePath(); g.fill(); g.restore();
    }
  });
  const side = toon(border);
  const front = toon('#ffffff', { map: tex });
  const mats = [side, side, side, side, front, side];
  const m = mesh(new THREE.BoxGeometry(w, h, depth), mats, { cast: true, recv: false });
  m.userData.tex = tex;
  return m;
}

// ---------------------------------------------------------------- faces
export function drawFace(g, f) {
  const W = 256; g.clearRect(0, 0, W, W);
  const cx = 128 + (f.lookX || 0) * 14, cy = 124 + (f.lookY || 0) * 10;
  const ex = 34, ey = cy - 4;
  g.lineCap = 'round'; g.lineJoin = 'round';
  g.fillStyle = INK_HEX; g.strokeStyle = INK_HEX;
  const e = f.expr || 'neutral';
  const blink = f.blink;
  const eyes = (fn) => { fn(cx - ex, -1); fn(cx + ex, 1); };
  // eyes
  if (blink && e !== 'happy' && e !== 'laugh') {
    g.lineWidth = 6; eyes((x) => { g.beginPath(); g.moveTo(x - 10, ey + 2); g.lineTo(x + 10, ey + 2); g.stroke(); });
  } else if (e === 'happy' || e === 'laugh') {
    g.lineWidth = 7; eyes((x) => { g.beginPath(); g.arc(x, ey + 6, 11, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); });
  } else if (e === 'shock') {
    eyes((x) => {
      g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x, ey - 2, 19, 23, 0, 0, 7); g.fill();
      g.lineWidth = 5; g.stroke();
      g.fillStyle = INK_HEX; g.beginPath(); g.ellipse(x + (f.lookX || 0) * 4, ey, 7, 8, 0, 0, 7); g.fill();
    });
  } else {
    eyes((x, s) => {
      g.fillStyle = INK_HEX; g.beginPath(); g.ellipse(x, ey, 9, 13, 0, 0, 7); g.fill();
      g.fillStyle = '#ffffff'; g.beginPath(); g.arc(x + 3, ey - 5, 3, 0, 7); g.fill();
      g.fillStyle = INK_HEX;
      if (e === 'bored' || e === 'smug' || e === 'sleepy') {
        // heavy lid
        g.fillStyle = f.skin || '#f7f4ee'; g.fillRect(x - 14, ey - 16, 28, e === 'sleepy' ? 16 : 12);
        g.lineWidth = 5; g.beginPath(); g.moveTo(x - 13, ey - (e === 'sleepy' ? 0 : 3)); g.lineTo(x + 13, ey - (e === 'sleepy' ? 0 : 3)); g.stroke();
      }
    });
  }
  // brows
  g.lineWidth = 6;
  const brow = (x, s, a, dy) => { g.beginPath(); g.moveTo(x - 13, ey - 24 + dy - s * a); g.lineTo(x + 13, ey - 24 + dy + s * a); g.stroke(); };
  if (e === 'angry') eyes((x, s) => brow(x, s, 7, 2));
  else if (e === 'worried' || e === 'sad') eyes((x, s) => brow(x, s, -6, -2));
  else if (e === 'shock') eyes((x, s) => brow(x, s, -3, -14));
  else if (e === 'smug') { brow(cx - ex, -1, 2, 2); brow(cx + ex, 1, -4, -6); }
  else if (e === 'determined') eyes((x, s) => brow(x, s, 5, 4));
  else if (e === 'bored') eyes((x, s) => brow(x, s, 0, 2));
  // glasses
  if (f.glasses) {
    g.lineWidth = 4.5; g.strokeStyle = INK_HEX;
    eyes((x) => { g.beginPath(); g.arc(x, ey, 20, 0, 7); g.stroke(); });
    g.beginPath(); g.moveTo(cx - ex + 20, ey - 2); g.quadraticCurveTo(cx, ey - 9, cx + ex - 20, ey - 2); g.stroke();
  }
  // mustache
  if (f.mustache) {
    g.fillStyle = f.hairColor || '#6b6b6b';
    g.beginPath(); g.ellipse(cx - 12, cy + 30, 16, 7, 0.2, 0, 7); g.ellipse(cx + 12, cy + 30, 16, 7, -0.2, 0, 7); g.fill();
    g.lineWidth = 3; g.stroke();
  }
  // mouth
  const my = cy + 44, talk = f.talk || 0;
  g.fillStyle = INK_HEX; g.lineWidth = 6;
  if (talk > 0.05 && e !== 'happy') {
    const h = 6 + talk * 18;
    g.beginPath(); g.ellipse(cx, my, 12 + talk * 5, h, 0, 0, 7); g.fill();
    if (h > 12) { g.fillStyle = '#e8616d'; g.beginPath(); g.ellipse(cx, my + h * 0.5, 8, h * 0.35, 0, 0, 7); g.fill(); }
  } else if (e === 'happy' || e === 'laugh') {
    const w = e === 'laugh' ? 26 : 22;
    g.beginPath(); g.moveTo(cx - w, my - 6); g.quadraticCurveTo(cx, my - 2, cx + w, my - 6); g.quadraticCurveTo(cx, my + 30, cx - w, my - 6); g.fill();
    g.fillStyle = '#ffffff'; g.fillRect(cx - w * 0.7, my - 5, w * 1.4, 6);
    g.fillStyle = '#e8616d'; g.beginPath(); g.ellipse(cx, my + 12, 9, 5, 0, 0, 7); g.fill();
  } else if (e === 'shock') {
    g.beginPath(); g.ellipse(cx, my + 4, 12, 16, 0, 0, 7); g.fill();
  } else if (e === 'angry') {
    // gritted teeth
    g.beginPath(); roundRect(g, cx - 24, my - 9, 48, 20, 7); g.fill();
    g.fillStyle = '#ffffff'; g.beginPath(); roundRect(g, cx - 20, my - 6, 40, 14, 4); g.fill();
    g.strokeStyle = INK_HEX; g.lineWidth = 3;
    for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(cx + i * 8, my - 6); g.lineTo(cx + i * 8, my + 8); g.stroke(); }
    g.beginPath(); g.moveTo(cx - 20, my + 1); g.lineTo(cx + 20, my + 1); g.stroke();
  } else if (e === 'smug') {
    g.beginPath(); g.moveTo(cx - 14, my + 2); g.quadraticCurveTo(cx + 6, my + 8, cx + 20, my - 6); g.stroke();
  } else if (e === 'worried' || e === 'sad') {
    g.beginPath(); g.moveTo(cx - 14, my + 6); g.quadraticCurveTo(cx - 5, my - 4, cx, my + 2); g.quadraticCurveTo(cx + 6, my + 8, cx + 14, my - 1); g.stroke();
  } else if (e === 'bored' || e === 'sleepy') {
    g.beginPath(); g.moveTo(cx - 12, my + 2); g.lineTo(cx + 12, my + 2); g.stroke();
  } else if (e === 'determined') {
    g.beginPath(); g.moveTo(cx - 14, my + 4); g.lineTo(cx + 14, my); g.stroke();
  } else {
    g.beginPath(); g.moveTo(cx - 12, my); g.quadraticCurveTo(cx, my + 7, cx + 12, my); g.stroke();
  }
  if (f.sweat) {
    g.fillStyle = '#7fd3ff'; g.strokeStyle = INK_HEX; g.lineWidth = 3;
    const sx = cx + 70, sy = cy - 40;
    g.beginPath(); g.moveTo(sx, sy - 16); g.quadraticCurveTo(sx + 11, sy, sx, sy + 8); g.quadraticCurveTo(sx - 11, sy, sx, sy - 16); g.fill(); g.stroke();
  }
  if (f.blush) {
    g.fillStyle = 'rgba(255,120,140,0.45)';
    eyes((x) => { g.beginPath(); g.ellipse(x + (x < cx ? -6 : 6), ey + 24, 12, 6, 0, 0, 7); g.fill(); });
  }
}

// ---------------------------------------------------------------- character
const CYL = new THREE.CylinderGeometry(1, 1, 1, 8);
const UPY = new V3(0, 1, 0);
const _a = new V3(), _b = new V3(), _c = new V3(), _d = new V3();

function stick(r) {
  const m = new THREE.Mesh(CYL, inkMat);
  m.castShadow = true; m.userData.r = r;
  return m;
}
function setStick(m, p, q) {
  _a.subVectors(q, p); const len = _a.length();
  m.position.addVectors(p, q).multiplyScalar(0.5);
  if (len > 1e-5) m.quaternion.setFromUnitVectors(UPY, _a.divideScalar(len));
  const r = m.userData.r;
  m.scale.set(r, Math.max(len, 1e-4), r);
}
function ik(A, C, l1, l2, hint, outB, outC) {
  _b.subVectors(C, A); let dist = _b.length();
  const maxd = (l1 + l2) * 0.999;
  const dir = _b.clone().divideScalar(dist || 1);
  if (dist > maxd) dist = maxd;
  outC.copy(A).addScaledVector(dir, dist);
  const a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist);
  const h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  _d.copy(hint).addScaledVector(dir, -hint.dot(dir));
  if (_d.lengthSq() < 1e-8) _d.set(0, 0, 1);
  _d.normalize();
  outB.copy(A).addScaledVector(dir, a).addScaledVector(_d, h);
}

function bodyTexture(o) {
  return canvasTex(512, 256, (g, W, H) => {
    g.fillStyle = o.body; g.fillRect(0, 0, W, H);
    const fx = W / 2; // front
    if (o.outfit === 'suit') {
      // white shirt V + tie at the front top
      g.fillStyle = '#f4f4f4';
      g.beginPath(); g.moveTo(fx - 40, 0); g.lineTo(fx + 40, 0); g.lineTo(fx, 120); g.closePath(); g.fill();
      g.strokeStyle = INK_HEX; g.lineWidth = 5; g.stroke();
      g.fillStyle = o.tie || '#d62d3a';
      g.beginPath(); g.moveTo(fx - 9, 6); g.lineTo(fx + 9, 6); g.lineTo(fx + 13, 110); g.lineTo(fx, 128); g.lineTo(fx - 13, 110); g.closePath(); g.fill();
      g.lineWidth = 4; g.stroke();
      g.fillStyle = INK_HEX; g.beginPath(); g.arc(fx, 150, 5, 0, 7); g.arc(fx, 180, 5, 0, 7); g.fill();
    } else if (o.outfit === 'shirt') {
      g.fillStyle = o.tie || '#2e8b57';
      g.beginPath(); g.moveTo(fx - 8, 0); g.lineTo(fx + 8, 0); g.lineTo(fx + 12, 100); g.lineTo(fx, 116); g.lineTo(fx - 12, 100); g.closePath(); g.fill();
      g.strokeStyle = INK_HEX; g.lineWidth = 4; g.stroke();
      // badge
      g.fillStyle = '#ffffff'; g.fillRect(fx + 30, 60, 34, 44); g.strokeRect(fx + 30, 60, 34, 44);
      g.fillStyle = '#3a6fd8'; g.fillRect(fx + 34, 64, 26, 12);
    } else if (o.outfit === 'vest') {
      g.fillStyle = '#ffe34d';
      g.fillRect(0, 120, W, 20); g.fillRect(0, 165, W, 20);
      g.fillRect(fx - 70, 0, 18, 120); g.fillRect(fx + 52, 0, 18, 120);
      g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 3;
      g.beginPath(); g.moveTo(fx, 0); g.lineTo(fx, H * 0.75); g.stroke();
    } else if (o.outfit === 'hoodie') {
      g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(fx - 60, 150, 120, 50);
      g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 4; g.strokeRect(fx - 60, 150, 120, 50);
      g.strokeStyle = '#ffffff'; g.lineWidth = 4;
      g.beginPath(); g.moveTo(fx - 14, 0); g.lineTo(fx - 16, 50); g.moveTo(fx + 14, 0); g.lineTo(fx + 16, 50); g.stroke();
    } else if (o.outfit === 'stripe') {
      g.fillStyle = o.stripe || '#ffffff';
      for (let y = 20; y < H * 0.72; y += 46) g.fillRect(0, y, W, 16);
    }
    // belt at the bottom (Rick-style pill bodies)
    g.fillStyle = o.belt || '#2a2230'; g.fillRect(0, H * 0.8, W, 16);
    g.fillStyle = '#e8c547'; g.fillRect(fx - 12, H * 0.8 - 2, 24, 20);
    // trousers band
    g.fillStyle = o.pants || 'rgba(0,0,0,0.0)'; g.fillRect(0, H * 0.8 + 16, W, H);
    // soft vertical ink seam at sides for a drawn feel
  });
}

let SEED = 1;
export class Char {
  constructor(o) {
    this.o = o = Object.assign({ body: '#2bb3a3', hair: 'short', hairColor: '#5a3a22', glasses: false, outfit: 'plain',
      skin: '#f8f5ef', width: 1, mustache: false, name: 'c' }, o);
    this.seed = (SEED++) * 1.37;
    const R = this.root = new THREE.Group();
    R.name = o.name;
    const T = this.torso = new THREE.Group(); R.add(T);
    const w = o.width;
    const prof = [[0, 0], [0.13, 0.008], [0.2, 0.04], [0.232, 0.1], [0.243, 0.22], [0.238, 0.36], [0.222, 0.47], [0.195, 0.56], [0.15, 0.625], [0.08, 0.66], [0, 0.672]]
      .map(([r, y]) => new THREE.Vector2(r * w, y));
    const bodyGeo = new THREE.LatheGeometry(prof, 40, Math.PI, Math.PI * 2);
    this.body = outline(mesh(bodyGeo, toon('#ffffff', { map: bodyTexture(o) })));
    T.add(this.body);
    // head
    const HR = this.HR = 0.275;
    const H = this.head = new THREE.Group(); H.position.set(0, 0.672 + 0.2, 0); T.add(H);
    this.headMesh = outline(sph(HR, o.skin, { ws: 40, hs: 28 }));
    H.add(this.headMesh);
    // face decal (front hemisphere with planar UVs)
    const fg = new THREE.SphereGeometry(HR * 1.006, 48, 32, 0, Math.PI, 0, Math.PI);
    const pos = fg.attributes.position, uv = fg.attributes.uv;
    for (let i = 0; i < pos.count; i++) {
      uv.setXY(i, 0.5 + pos.getX(i) / (2 * HR * 0.98), 0.5 + pos.getY(i) / (2 * HR * 0.98));
    }
    this.faceTex = canvasTex(256, 256, () => {});
    this.faceTex.anisotropy = 8;
    const face = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: this.faceTex, transparent: true, depthWrite: false }));
    face.layers.set(1); face.renderOrder = 2;
    H.add(face); this.face = face;
    this.faceKey = '';
    this._hair(o);
    // limbs
    this.legs = [[stick(0.024), stick(0.024)], [stick(0.024), stick(0.024)]];
    this.arms = [[stick(0.021), stick(0.021)], [stick(0.021), stick(0.021)]];
    for (const l of [...this.legs, ...this.arms]) for (const s of l) R.add(s);
    this.hands = [0, 1].map(() => { const m = sph(0.042, '#000', { mat: inkMat }); R.add(m); return m; });
    this.feet = [0, 1].map(() => {
      const g = new THREE.Group();
      const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), o.shoe ? toon(o.shoe) : inkMat);
      m.scale.set(0.062, 0.045, 0.1); m.position.set(0, 0.035, 0.045); m.castShadow = true;
      if (o.shoe) outline(m, true);
      g.add(m); R.add(g); return g;
    });
    this.knee = [new V3(), new V3()]; this.elbow = [new V3(), new V3()];
    this.footP = [new V3(), new V3()]; this.handP = [new V3(), new V3()];
    this.handW = [new V3(), new V3()];
  }
  _hair(o) {
    const HR = this.HR, H = this.head;
    const add = (geo, color, rot = [0, 0, 0], p = [0, 0, 0], ol = true) => {
      const m = mesh(geo, toon(color)); m.rotation.set(...rot); m.position.set(...p);
      if (ol) outline(m); H.add(m); return m;
    };
    const c = o.hairColor;
    if (o.hair === 'short') {
      add(new THREE.SphereGeometry(HR * 1.05, 32, 16, 0, Math.PI * 2, 0, 1.15), c, [-0.32, 0, 0]);
    } else if (o.hair === 'bun') {
      add(new THREE.SphereGeometry(HR * 1.05, 32, 16, 0, Math.PI * 2, 0, 1.2), c, [-0.38, 0, 0]);
      add(new THREE.SphereGeometry(HR * 0.38, 20, 12), c, [0, 0, 0], [0, HR * 0.95, -HR * 0.45]);
    } else if (o.hair === 'side') {
      add(new THREE.SphereGeometry(HR * 1.045, 32, 10, Math.PI * 0.9, Math.PI * 1.2, 1.05, 0.62), c, [-0.15, 0, 0]);
    } else if (o.hair === 'curly') {
      for (let i = 0; i < 11; i++) {
        const a = (i / 11) * Math.PI * 2, rr = HR * 0.7;
        add(new THREE.SphereGeometry(HR * 0.33, 14, 10), c, [0, 0, 0], [Math.cos(a) * rr * 0.95, HR * 0.72 + Math.sin(i * 2.1) * 0.02, Math.sin(a) * rr * 0.8 - HR * 0.15], true);
      }
    } else if (o.hair === 'cap') {
      add(new THREE.SphereGeometry(HR * 1.07, 32, 16, 0, Math.PI * 2, 0, 1.35), o.capColor || '#2d4ea8', [-0.25, 0, 0]);
      const brim = add(new THREE.CylinderGeometry(HR * 0.8, HR * 0.8, 0.025, 32, 1, false, -Math.PI / 2, Math.PI), o.capColor || '#2d4ea8', [-0.12, 0, 0], [0, HR * 0.38, HR * 0.52]);
      brim.scale.set(1, 1, 0.75);
    } else if (o.hair === 'beanie') {
      add(new THREE.SphereGeometry(HR * 1.08, 32, 16, 0, Math.PI * 2, 0, 1.3), o.capColor || '#e04f3a', [-0.2, 0, 0]);
    }
    if (o.earmuffs) {
      for (const s of [-1, 1]) add(new THREE.SphereGeometry(HR * 0.28, 16, 10), '#2b2b33', [0, 0, 0], [s * HR * 0.98, HR * 0.05, -HR * 0.05]);
    }
  }
  // p: {x,z,yaw,t, walk(phase), stride, action, hands, expr, talk, look, pitch, lean, sit, scale, jump}
  pose(p) {
    const o = this.o, R = this.root, T = this.torso, t = p.t || 0;
    R.visible = p.visible !== false;
    R.position.set(p.x || 0, p.y || 0, p.z || 0);
    R.rotation.y = p.yaw || 0;
    const sc = p.scale ?? 1; R.scale.setScalar(sc);
    const ph = p.walk;
    let hipY = 0.69, lean = p.lean || 0, sway = 0, twist = 0;
    for (let i = 0; i < 2; i++) {
      const side = i ? -1 : 1;
      const f = this.footP[i]; f.set(side * 0.105, 0, 0.0);
      if (ph != null) {
        const a = ph + i * Math.PI, st = p.stride ?? 0.52;
        f.z = Math.sin(a) * st * 0.5;
        f.y = Math.max(0, Math.cos(a)) * 0.13 * (p.lift ?? 1);
      }
      if (p.feet && p.feet[i]) f.copy(p.feet[i]);
    }
    if (ph != null) {
      hipY = 0.665 + Math.abs(Math.cos(ph)) * 0.035; sway = Math.sin(ph) * 0.05; lean += 0.07; twist = Math.sin(ph) * 0.08;
    } else {
      hipY = 0.69 + Math.sin(t * 2.2 + this.seed) * 0.005;
    }
    if (p.sit) { hipY = p.sitH ?? 0.52; this.footP[0].set(0.13, 0, 0.36); this.footP[1].set(-0.13, 0, 0.36); }
    if (p.jump) hipY += p.jump;
    if (p.tap) { const k = Math.max(0, Math.sin(t * 14)); this.footP[1].y = k * 0.05; }
    T.position.set(0, hipY - 0.03, 0);
    T.rotation.set(lean, twist, sway * 0.4 + (p.tilt || 0));
    const br = 1 + Math.sin(t * 2.4 + this.seed) * 0.012;
    this.body.scale.set(1, br, 1);
    if (p.squash) this.body.scale.set(1 + p.squash, br * (1 - p.squash), 1 + p.squash);
    this.head.rotation.set(p.pitch || 0, p.look || 0, p.roll || 0);
    this.head.position.y = 0.672 * br + 0.2 + (p.headBob || 0);
    T.updateMatrix(); R.updateMatrix();
    // hands (torso-local)
    const hl = this.handP;
    const act = p.action || (ph != null ? 'walk' : 'idle');
    for (let i = 0; i < 2; i++) {
      const s = i ? -1 : 1, h = hl[i];
      switch (act) {
        case 'walk': { const a = ph + i * Math.PI; h.set(s * 0.29, 0.1, -Math.sin(a) * 0.17); break; }
        case 'cross': h.set(i ? 0.07 : -0.07, i ? 0.3 : 0.33, 0.27); break;
        case 'hips': h.set(s * 0.245, 0.2, 0.03); break;
        case 'up': h.set(s * 0.36, 1.05 + Math.sin(t * 9 + i) * 0.04, 0.12); break;
        case 'carry': h.set(s * 0.12, 0.25, 0.33); break;
        case 'desk': h.set(s * 0.2, 0.25, 0.42); break;
        case 'behindHead': h.set(s * 0.13, 0.98, -0.12); break;
        case 'stopwatch': if (i === 1) h.set(-0.12, 0.62, 0.3); else h.set(0.28, 0.1, 0.03); break;
        case 'point': if (i === 1) h.set(-0.25, 0.62, 0.55); else h.set(0.28, 0.1, 0.03); break;
        case 'shrug': h.set(s * 0.42, 0.42, 0.12); break;
        case 'phone': if (i === 1) h.set(-0.06, 0.55, 0.3); else h.set(0.28, 0.1, 0.03); break;
        default: h.set(s * 0.285, 0.09 + Math.sin(t * 2.2 + this.seed + i) * 0.01, 0.02);
      }
      if (p.hands && p.hands[i]) h.copy(p.hands[i]);
    }
    // world-ish (root-local) joints
    const w = o.width;
    for (let i = 0; i < 2; i++) {
      const s = i ? -1 : 1;
      const hip = _c.set(s * 0.1 * w, 0.05, 0).applyMatrix4(T.matrix);
      const hipV = hip.clone();
      const foot = this.footP[i];
      const ankle = _a.set(foot.x, foot.y + 0.03, foot.z).clone();
      const hint = p.sit ? new V3(s * 0.15, 0.6, 1) : new V3(s * 0.12, 0, 1);
      const footOut = new V3();
      ik(hipV, ankle, 0.34, 0.34, hint, this.knee[i], footOut);
      setStick(this.legs[i][0], hipV, this.knee[i]);
      setStick(this.legs[i][1], this.knee[i], footOut);
      this.feet[i].position.set(footOut.x, footOut.y - 0.03, footOut.z);
      this.feet[i].rotation.set(p.tap && i === 1 ? -Math.max(0, Math.sin(t * 14)) * 0.4 : 0, s * 0.12, 0);
      // arm
      const sh = new V3(s * 0.19 * w, 0.47, 0.0).applyMatrix4(T.matrix);
      const hand = this.handP[i].clone().applyMatrix4(T.matrix);
      const ehint = (act === 'cross' || act === 'hips' || act === 'behindHead' || act === 'up' || act === 'shrug')
        ? new V3(s * 1, act === 'behindHead' ? 0.3 : -0.3, -0.4)
        : new V3(s * 0.35, -0.1, -1);
      const handOut = new V3();
      ik(sh, hand, 0.27, 0.27, ehint, this.elbow[i], handOut);
      setStick(this.arms[i][0], sh, this.elbow[i]);
      setStick(this.arms[i][1], this.elbow[i], handOut);
      this.hands[i].position.copy(handOut);
    }
    // face
    const blink = ((t + this.seed * 3.1) % 3.6) < 0.11 && !p.noBlink;
    const f = { expr: p.expr || 'neutral', blink, talk: p.talk ? Math.round(p.talk * 3) / 3 : 0, glasses: o.glasses,
      mustache: o.mustache, hairColor: o.hairColor, sweat: p.sweat, blush: p.blush, lookX: p.eyeX || 0, lookY: p.eyeY || 0, skin: o.skin };
    const key = JSON.stringify(f);
    if (key !== this.faceKey) {
      this.faceKey = key;
      drawFace(this.faceTex.userData.ctx, f);
      this.faceTex.needsUpdate = true;
    }
  }
  handWorld(i, out = new V3()) {
    this.root.updateMatrixWorld(true);
    return out.copy(this.hands[i].position).applyMatrix4(this.root.matrixWorld);
  }
}

// ---------------------------------------------------------------- props
export function suitcase(color, { w = 0.46, h = 0.62, d = 0.26, stripe = '#ffffff', handle = true, pull = false } = {}) {
  const g = new THREE.Group();
  const b = outline(rbox(w, h, d, 0.06, color));
  b.position.y = h / 2 + 0.05; g.add(b);
  const band = rbox(w + 0.012, 0.07, d + 0.012, 0.03, stripe); band.position.y = h * 0.55 + 0.05; g.add(band);
  if (handle) {
    const hd = new THREE.Mesh(new THREE.TorusGeometry(0.07, 0.016, 8, 16, Math.PI), inkMat);
    hd.position.set(0, h + 0.05, 0); g.add(hd);
  }
  for (const s of [-1, 1]) { const wl = cyl(0.035, 0.035, 0.03, '#222', 12); wl.rotation.z = Math.PI / 2; wl.position.set(s * (w / 2 - 0.07), 0.035, d / 2 - 0.05); g.add(wl); }
  if (pull) {
    for (const s of [-1, 1]) { const r = cyl(0.012, 0.012, 0.38, '#8d97a8', 8); r.position.set(s * 0.09, h + 0.05 + 0.19, d / 2 - 0.05); g.add(r); }
    const gr = outline(rbox(0.24, 0.045, 0.05, 0.02, '#2a2733')); gr.position.set(0, h + 0.05 + 0.39, d / 2 - 0.05); g.add(gr);
  }
  for (const c of g.children) { c.castShadow = true; }
  // tiny contact shadow

  g.userData.h = h + 0.05;
  return g;
}
export function paper(seed = 0) {
  const tex = canvasTex(128, 176, (g, W, H) => {
    g.fillStyle = '#fdfcf6'; g.fillRect(0, 0, W, H);
    g.fillStyle = '#e04040'; g.font = '900 15px Montserrat'; g.textAlign = 'center'; g.fillText('COMPLAINT', W / 2, 24);
    g.strokeStyle = '#9aa3b5'; g.lineWidth = 3;
    for (let y = 44; y < H - 14; y += 14) { g.beginPath(); g.moveTo(12, y); g.lineTo(W - 12 - ((y * 7 + seed * 13) % 30), y); g.stroke(); }
    g.strokeStyle = INK_HEX; g.lineWidth = 4; g.strokeRect(0, 0, W, H);
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(0.21, 0.29), new THREE.MeshToonMaterial({ map: tex, gradientMap: GRAD, side: THREE.DoubleSide }));
  m.castShadow = true;
  return m;
}
export function stopwatch() {
  const g = new THREE.Group();
  const tex = canvasTex(256, 256, () => {});
  const body = outline(cyl(0.11, 0.11, 0.045, '#d9dde6', 40));
  body.rotation.x = Math.PI / 2; g.add(body);
  const ring = cyl(0.118, 0.118, 0.03, '#ffb400', 40); ring.rotation.x = Math.PI / 2; g.add(ring);
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.095, 40), new THREE.MeshBasicMaterial({ map: tex }));
  face.position.z = 0.0235; g.add(face);
  const btn = outline(cyl(0.025, 0.025, 0.05, '#ffb400', 16), true); btn.position.y = 0.14; g.add(btn);
  const stem = cyl(0.012, 0.012, 0.03, '#999', 8); stem.position.y = 0.115; g.add(stem);
  g.userData.tex = tex;
  g.userData.set = (sec) => {
    const c = tex.userData.ctx; c.clearRect(0, 0, 256, 256);
    c.fillStyle = '#fbfbf2'; c.beginPath(); c.arc(128, 128, 128, 0, 7); c.fill();
    c.strokeStyle = INK_HEX; c.lineWidth = 6;
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; c.beginPath(); c.moveTo(128 + Math.sin(a) * 104, 128 - Math.cos(a) * 104); c.lineTo(128 + Math.sin(a) * 118, 128 - Math.cos(a) * 118); c.stroke(); }
    const a = (sec % 60) / 60 * Math.PI * 2;
    c.strokeStyle = '#e23b3b'; c.lineWidth = 7; c.beginPath(); c.moveTo(128, 128); c.lineTo(128 + Math.sin(a) * 96, 128 - Math.cos(a) * 96); c.stroke();
    c.fillStyle = INK_HEX; c.font = '900 52px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle';
    const m = Math.floor(sec / 60), s = Math.floor(sec % 60);
    c.fillText(`${m}:${String(s).padStart(2, '0')}`, 128, 172);
    c.beginPath(); c.arc(128, 128, 9, 0, 7); c.fill();
    tex.needsUpdate = true;
  };
  g.userData.set(0);
  return g;
}

// ---------------------------------------------------------------- math helpers
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = (t) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const easeInOut = (t) => { t = clamp(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const easeOut = (t) => { t = clamp(t); return 1 - Math.pow(1 - t, 3); };
export const easeIn = (t) => { t = clamp(t); return t * t * t; };
export const backOut = (t) => { t = clamp(t); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
export function lerpV(a, b, t) { return [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)]; }
// keyframed vec3 path with easing between keys: keys = [[t,[x,y,z]], ...]
export function keys3(keys, t, ef = easeInOut) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, a] = keys[i], [t1, b] = keys[i + 1];
    if (t <= t1) return lerpV(a, b, ef((t - t0) / (t1 - t0)));
  }
  return keys[keys.length - 1][1];
}
export function keys1(keys, t, ef = easeInOut) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, a] = keys[i], [t1, b] = keys[i + 1];
    if (t <= t1) return lerp(a, b, ef((t - t0) / (t1 - t0)));
  }
  return keys[keys.length - 1][1];
}
export function noise1(t, s = 0) {
  return Math.sin(t * 1.3 + s) * 0.5 + Math.sin(t * 2.7 + s * 2.1) * 0.3 + Math.sin(t * 4.9 + s * 0.7) * 0.2;
}
