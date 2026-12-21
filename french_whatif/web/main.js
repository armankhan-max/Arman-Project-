import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { SETS } from './lib/sets.js';
import { buildCast, extraDef } from './lib/cast.js';
import { Char } from './lib/rig.js';
import { Director } from './lib/director.js';
import { LOOK } from './lib/toon.js';
import { runCheck } from './check.js';

const W = 1920, H = 1080;
const Q = new URLSearchParams(location.search);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = { agx: THREE.AgXToneMapping, aces: THREE.ACESFilmicToneMapping, neutral: THREE.NeutralToneMapping }[LOOK.tm] ?? THREE.AgXToneMapping;
renderer.toneMappingExposure = LOOK.exp;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color('#1a1420');
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = LOOK.env;

const hemi = new THREE.HemisphereLight('#ffffff', '#886655', 1.0); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2.0);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
const sc = sun.shadow.camera; sc.left = -9; sc.right = 9; sc.top = 9; sc.bottom = -9; sc.near = 0.5; sc.far = 40;
scene.add(sun); scene.add(sun.target);
const fill = new THREE.DirectionalLight('#dfe8ff', 0.5); scene.add(fill); scene.add(fill.target);
const ambient = new THREE.AmbientLight('#ffffff', 0.15); scene.add(ambient);

const sets = {};
for (const [k, f] of Object.entries(SETS)) { const g = f(); g.visible = false; scene.add(g); sets[k] = g; }
// set grade: deeper, richer, warmer backgrounds so the characters carry the frame (reference: dark warm sets, saturated accents)
const GRADE = { l: +(Q.get('gl') ?? 0.52), s: +(Q.get('gs') ?? 1.12), tex: +(Q.get('gt') ?? 0.42), basic: +(Q.get('gb') ?? 0.8) };
const graded = new WeakSet(), _hsl = {};
function gradeColor(c) {
  c.getHSL(_hsl);
  const l = _hsl.l, sat = Math.min(Math.max(_hsl.s, 0.82), _hsl.s * GRADE.s + 0.02);
  const nl = l * GRADE.l + 0.015 - Math.max(0, l - 0.8) * 0.12;
  c.setHSL(_hsl.h, sat, Math.max(0, nl));
  if (_hsl.s < 0.08) { const w = new THREE.Color(0.06, 0.03, -0.01).multiplyScalar(nl); c.r += w.r; c.g += w.g; c.b = Math.max(0, c.b + w.b); }
}
function gradeMat(m) {
  if (!m || graded.has(m) || m.userData.char || m.isShaderMaterial || m.isSpriteMaterial || m.isLineBasicMaterial) return;
  graded.add(m);
  if (m.isMeshBasicMaterial) { if (m.color) m.color.multiplyScalar(GRADE.basic); return; }
  if (m.map) m.color.multiply(new THREE.Color(GRADE.tex * 1.04, GRADE.tex, GRADE.tex * 0.92));
  else if (m.color) gradeColor(m.color);
}
for (const g of Object.values(sets)) g.traverse(o => { if (o.isMesh) (Array.isArray(o.material) ? o.material : [o.material]).forEach(gradeMat); });
const cast = buildCast();
for (const c of Object.values(cast)) { c.root.visible = false; scene.add(c.root); }
const extras = { kid: [], adult: [] };
for (let i = 0; i < 12; i++) { const c = new Char(extraDef(i, 'kid')); c.root.visible = false; scene.add(c.root); extras.kid.push(c); }
for (let i = 0; i < 6; i++) { const c = new Char(extraDef(i + 3, 'adult')); c.root.visible = false; scene.add(c.root); extras.adult.push(c); }

const camera = new THREE.PerspectiveCamera(35, W / H, 0.05, 200);
const out = document.createElement('canvas'); out.width = W; out.height = H;
const octx = out.getContext('2d');

const engine = { LOOK, THREE, renderer, scene, camera, sets, cast, extras, hemi, sun, fill, ambient, W, H, octx, out };

function applyLight(set) {
  const L = set.userData.light, o = set.position;
  hemi.color.set(L.sky).lerp(new THREE.Color('#cddcf2'), 0.35); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi * LOOK.hs;
  sun.position.set(o.x + L.sun[0], o.y + L.sun[1], o.z + L.sun[2]); sun.target.position.copy(o); sun.color.set(L.sunC).lerp(new THREE.Color('#ffe2b8'), 0.4); sun.intensity = L.sunI * LOOK.ss;
  fill.position.set(o.x - L.sun[0], o.y + 3, o.z + 6); fill.target.position.copy(o); fill.intensity = L.fill;
}
engine.applyLight = applyLight;

let director = null;
async function init() {
  await document.fonts.load('40px Kalam'); await document.fonts.load('40px Mont'); await document.fonts.load('40px Marker'); await document.fonts.load('40px Archivo'); await document.fonts.load('40px Inter');
  if (Q.get('test')) {
    director = { frame: (t) => testFrame(t) };
  } else {
    const tl = await (await fetch('/build/timeline.json')).json();
    director = new Director(engine, tl);
  }
  window.CHECK = (n) => runCheck(engine, n); window.ENGINE = engine; window.DIRECTOR = director;
  window.APP_READY = true;
}

function testFrame(t) {
  const k = sets.kitchen; for (const s of Object.values(sets)) s.visible = s === k; applyLight(k);
  const names = ['toi', 'maman', 'lila', 'sami', 'prof', 'garnier', 'sandrine', 'mamie'];
  const poses = ['crossed', 'scold', 'cheer', 'pointR', 'think', 'hips', 'cheeks', 'waveR'];
  const ex = ['smug', 'angry', 'joy', 'determined', 'suspicious', 'strict', 'shocked', 'tender'];
  names.forEach((n, i) => { const c = cast[n]; c.root.visible = true; c.root.position.set(-2.6 + i * 0.75, 0, 1.6 + (i % 2) * 0.4); c.root.rotation.y = 0.0; c.update({ t, pose: poses[i], expr: ex[i], talk: i === 1 ? 0.6 : 0 }); });
  camera.fov = 32; camera.position.set(0, 1.3, 7.2); camera.lookAt(0, 0.9, 1.4); camera.updateProjectionMatrix();
  renderer.render(scene, camera);
  octx.drawImage(renderer.domElement, 0, 0);
}

window.renderAt = (t, mime = 'image/jpeg') => {
  director.frame(t);
  return out.toDataURL(mime, 0.93).split(',')[1];
};
init();
