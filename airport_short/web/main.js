// Renderer: toon colour pass + normal/depth pass -> ink lines, bloom, grade, grain; captions on top.
import * as THREE from 'three';
import { buildWorld, animateWorld } from './world.js';
import { makeDirector } from './shots_v4.js';

const q = new URLSearchParams(location.search);
const SCALE = parseFloat(q.get('scale') || '1');
const W = Math.round(1080 * SCALE), H = Math.round(1920 * SCALE);
const FPS = 30;

const glc = document.getElementById('gl');
const out = document.getElementById('out'); out.width = W; out.height = H;
const octx = out.getContext('2d');

const renderer = new THREE.WebGLRenderer({ canvas: glc, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
renderer.toneMapping = THREE.NoToneMapping;

const scene = new THREE.Scene();
scene.background = null;
scene.fog = new THREE.Fog('#cfe6f7', 180, 1100);
const camera = new THREE.PerspectiveCamera(55, W / H, 0.05, 2600);
camera.layers.enableAll();

// lights
const sun = new THREE.DirectionalLight('#fff0d2', 3.0);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.025;
sun.shadow.camera.near = 1; sun.shadow.camera.far = 260;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#c4dcff', '#d8c29c', 1.5); scene.add(hemi);
const key = new THREE.DirectionalLight('#ffffff', 0.8); scene.add(key, key.target);
const spot = new THREE.SpotLight('#ffe9c4', 0, 30, 0.45, 0.5, 1.0); scene.add(spot, spot.target);
const SUN_DIR = new THREE.Vector3(-8, 12, -16).normalize();

// render targets
const rtType = renderer.capabilities.isWebGL2 ? THREE.HalfFloatType : THREE.UnsignedByteType;
const rtColor = new THREE.WebGLRenderTarget(W, H, { type: rtType, samples: 4 });
const rtNormal = new THREE.WebGLRenderTarget(W, H, { type: rtType });
const bw = Math.round(W / 4), bh = Math.round(H / 4);
const rtB1 = new THREE.WebGLRenderTarget(bw, bh, { type: rtType });
const rtB2 = new THREE.WebGLRenderTarget(bw, bh, { type: rtType });
const dw = Math.round(W / 2), dh = Math.round(H / 2);
const rtD1 = new THREE.WebGLRenderTarget(dw, dh, { type: rtType });
const rtD2 = new THREE.WebGLRenderTarget(dw, dh, { type: rtType });

const normalMat = new THREE.ShaderMaterial({
  vertexShader: `#include <common>
    varying vec3 vN; varying float vD;
    void main(){
      #include <beginnormal_vertex>
      #include <defaultnormal_vertex>
      #include <begin_vertex>
      #include <project_vertex>
      vN = normalize(transformedNormal); vD = -mvPosition.z;
    }`,
  fragmentShader: `varying vec3 vN; varying float vD;
    void main(){ vec3 n = normalize(vN) * (gl_FrontFacing ? 1.0 : -1.0); gl_FragColor = vec4(n*0.5+0.5, vD/1000.0); }`,
  side: THREE.DoubleSide,
});

const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
const quadGeo = new THREE.PlaneGeometry(2, 2);
const VS = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;
function pass(fs, uniforms) {
  const m = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms, depthTest: false, depthWrite: false });
  const s = new THREE.Scene(); s.add(new THREE.Mesh(quadGeo, m));
  return { m, s, u: m.uniforms };
}
const bright = pass(`uniform sampler2D t; uniform float th; varying vec2 vUv;
  void main(){ vec3 c = texture2D(t, vUv).rgb; float l = dot(c, vec3(0.2126,0.7152,0.0722)); gl_FragColor = vec4(c * smoothstep(th, th+0.35, l), 1.0); }`,
  { t: { value: null }, th: { value: 0.8 } });
const blur = pass(`uniform sampler2D t; uniform vec2 dir; varying vec2 vUv;
  void main(){ vec3 c = texture2D(t, vUv).rgb*0.227;
    c += (texture2D(t, vUv+dir*1.38).rgb + texture2D(t, vUv-dir*1.38).rgb)*0.316;
    c += (texture2D(t, vUv+dir*3.23).rgb + texture2D(t, vUv-dir*3.23).rgb)*0.07;
    gl_FragColor = vec4(c,1.0); }`, { t: { value: null }, dir: { value: new THREE.Vector2() } });
const dofPrep = pass(`uniform sampler2D tColor, tNormal; uniform float focusD, focusR, dofAmt; varying vec2 vUv;
  void main(){ float d = texture2D(tNormal, vUv).a * 1000.0; float coc = clamp(abs(d - focusD)/focusR - 0.12, 0.0, 1.0) * dofAmt;
    vec3 c = texture2D(tColor, vUv).rgb; gl_FragColor = vec4(c * coc, coc); }`,
  { tColor: { value: null }, tNormal: { value: null }, focusD: { value: 2 }, focusR: { value: 2 }, dofAmt: { value: 1 } });
const blur4 = pass(`uniform sampler2D t; uniform vec2 dir; varying vec2 vUv;
  void main(){ vec4 c = texture2D(t, vUv)*0.2;
    c += (texture2D(t, vUv+dir*1.0) + texture2D(t, vUv-dir*1.0))*0.17;
    c += (texture2D(t, vUv+dir*2.2) + texture2D(t, vUv-dir*2.2))*0.12;
    c += (texture2D(t, vUv+dir*3.6) + texture2D(t, vUv-dir*3.6))*0.08;
    c += (texture2D(t, vUv+dir*5.2) + texture2D(t, vUv-dir*5.2))*0.03;
    gl_FragColor = c / 0.8; }`, { t: { value: null }, dir: { value: new THREE.Vector2() } });
const comp = pass(`
  uniform sampler2D tColor, tNormal, tBloom, tDof; uniform vec2 res; uniform float time, exposure, sat, contrast, vignette, grain, lineW, lineS, fade, bloom;
  uniform vec3 fadeColor, tintS, tintH; uniform vec2 whip; uniform float dofOn, focusD, focusR, dofAmt;
  varying vec2 vUv;
  vec3 l2s(vec3 c){ c = max(c, 0.0); return mix(c*12.92, 1.055*pow(c, vec3(1.0/2.4))-0.055, step(0.0031308, c)); }
  float lum(vec3 c){ return dot(c, vec3(0.2126,0.7152,0.0722)); }
  vec3 inked(vec2 uv){
    vec3 col = texture2D(tColor, uv).rgb;
    vec2 px = lineW / res;
    vec4 c0 = texture2D(tNormal, uv);
    float d0 = c0.a * 1000.0;
    float dn = 0.0, nn = 0.0;
    vec2 o[8]; o[0]=vec2(1,0); o[1]=vec2(-1,0); o[2]=vec2(0,1); o[3]=vec2(0,-1); o[4]=vec2(0.7,0.7); o[5]=vec2(-0.7,0.7); o[6]=vec2(0.7,-0.7); o[7]=vec2(-0.7,-0.7);
    for (int i=0;i<8;i++){
      vec4 ni = texture2D(tNormal, uv + o[i]*px);
      float di = ni.a * 1000.0;
      dn = max(dn, (di - d0) / max(d0, 0.05));
      nn = max(nn, length(ni.rgb - c0.rgb));
    }
    float eD = smoothstep(0.045, 0.11, dn);
    float eN = smoothstep(0.22, 0.5, nn);
    float edge = max(eD, eN) * smoothstep(320.0, 40.0, d0);
    vec3 ink = mix(vec3(0.018,0.014,0.03), col*0.22, 0.25);
    return mix(col, ink, clamp(edge*lineS, 0.0, 1.0));
  }
  void main(){
    vec2 uv = vUv;
    vec3 col;
    float wl = length(whip);
    if (wl > 0.0005) { col = vec3(0.0); for (int i=0;i<14;i++){ float k = float(i)/13.0 - 0.5; col += texture2D(tColor, uv + whip*k).rgb; } col /= 14.0; }
    else if (dofOn > 0.5) {
      col = inked(uv);
      float d = texture2D(tNormal, uv).a*1000.0;
      float coc = clamp(abs(d - focusD)/focusR - 0.12, 0.0, 1.0) * dofAmt;
      vec4 b = texture2D(tDof, uv);
      vec3 bg = b.a > 0.002 ? b.rgb / b.a : col;
      col = mix(col, bg, smoothstep(0.06, 0.45, coc));
    } else col = inked(uv);
    col += texture2D(tBloom, uv).rgb * bloom;
    col *= exposure;
    float L = lum(col);
    col = mix(col*tintS, col*tintH, smoothstep(0.03, 0.55, L));
    col = mix(vec3(lum(col)), col, sat);
    col = col / (1.0 + max(col - 0.85, 0.0) * 0.9);
    vec3 s = l2s(col);
    s = (s - 0.56) * contrast + 0.56;
    vec2 qv = (uv - 0.5) * vec2(1.0, 0.72);
    float v = smoothstep(0.62, 0.18, length(qv));
    s *= mix(1.0, v, vignette);
    float n = fract(sin(dot(uv*res + time*61.7, vec2(12.9898,78.233))) * 43758.5453);
    s += (n - 0.5) * grain;
    s = mix(s, fadeColor, fade);
    gl_FragColor = vec4(clamp(s, 0.0, 1.0), 1.0);
  }`, {
  tColor: { value: rtColor.texture }, tNormal: { value: rtNormal.texture }, tBloom: { value: rtB1.texture }, tDof: { value: rtD1.texture }, res: { value: new THREE.Vector2(W, H) },
  time: { value: 0 }, exposure: { value: 1 }, sat: { value: 1.1 }, contrast: { value: 1.05 }, vignette: { value: 0.35 }, grain: { value: 0.035 },
  lineW: { value: 1.4 * SCALE }, lineS: { value: 1 }, fade: { value: 0 }, bloom: { value: 0.35 }, fadeColor: { value: new THREE.Color(0, 0, 0) },
  tintS: { value: new THREE.Vector3(0.86, 0.9, 1.12) }, tintH: { value: new THREE.Vector3(1.04, 1.0, 0.94) }, whip: { value: new THREE.Vector2() },
  dofOn: { value: 0 }, focusD: { value: 2 }, focusR: { value: 2 }, dofAmt: { value: 1 },
});

// --------------------------------------------------------------- environment control
const ENV0 = { sunI: 3.4, hemiI: 0.78, keyI: 0.85, keyFrom: [0.7, 0.6, 0.6], focus: [0, 0, 0], shadow: 16, exposure: 1.0, sat: 1.3, contrast: 1.2,
  vignette: 0.32, tintS: [0.72, 0.78, 1.08], tintH: [1.04, 1.0, 0.94], bloom: 0.3, fade: 0, fadeColor: [0, 0, 0], whip: [0, 0], lineW: 2.0, lineS: 1,
  fog: [180, 1100], fogColor: '#cfe6f7', spot: null, dof: null, hemiSky: '#a49cff', hemiGround: '#d9bf95', sunColor: '#fff0d2', grain: 0.0 };
let ENV = { ...ENV0 };
const NO_DOF = true;
const GLOBAL_EXPO = parseFloat(q.get("expo") || "0.97"), GLOBAL_HEMI = parseFloat(q.get('hemi') || '0.62');
const env = { set(o) { ENV = { ...ENV0, ...o }; }, patch(o) { ENV = { ...ENV, ...o }; } };

function applyEnv() {
  const e = ENV;
  sun.intensity = e.sunI; sun.color.set(e.sunColor);
  const f = new THREE.Vector3(...e.focus);
  const sd = e.sunDir ? new THREE.Vector3(...e.sunDir).normalize() : SUN_DIR;
  sun.target.position.copy(f); sun.position.copy(f).addScaledVector(sd, 120);
  const sc = sun.shadow.camera; sc.left = -e.shadow; sc.right = e.shadow; sc.top = e.shadow; sc.bottom = -e.shadow; sc.updateProjectionMatrix();
  hemi.intensity = e.hemiI * GLOBAL_HEMI; hemi.color.set(e.hemiSky); hemi.groundColor.set(e.hemiGround);
  key.intensity = e.keyI;
  const kd = new THREE.Vector3(...e.keyFrom).applyQuaternion(camera.quaternion);
  key.position.copy(camera.position).addScaledVector(kd, 10); key.target.position.copy(camera.position).addScaledVector(kd, -10);
  key.target.updateMatrixWorld();
  if (e.spot) { spot.intensity = e.spot.i; spot.position.set(...e.spot.p); spot.target.position.set(...e.spot.l); spot.angle = e.spot.a || 0.4; spot.target.updateMatrixWorld(); }
  else spot.intensity = 0;
  scene.fog.near = e.fog[0]; scene.fog.far = e.fog[1]; scene.fog.color.set(e.fogColor);
  const u = comp.u;
  u.exposure.value = e.exposure * GLOBAL_EXPO; u.sat.value = e.sat; u.contrast.value = e.contrast; u.vignette.value = e.vignette; u.bloom.value = e.bloom;
  u.tintS.value.set(...e.tintS); u.tintH.value.set(...e.tintH); u.fade.value = e.fade; u.fadeColor.value.setRGB(...e.fadeColor);
  u.whip.value.set(...e.whip); u.lineW.value = e.lineW * SCALE; u.lineS.value = e.lineS; u.grain.value = e.grain;
  if (e.dof && !NO_DOF) { u.dofOn.value = 1; u.focusD.value = e.dof.target ? -new THREE.Vector3(...e.dof.target).applyMatrix4(camera.matrixWorldInverse).z : e.dof.d; u.focusR.value = e.dof.r; u.dofAmt.value = e.dof.a ?? 1; } else u.dofOn.value = 0;
}

// --------------------------------------------------------------- captions
let CAPS = [];
function drawCaption(t) {
  const c = CAPS.find((w) => t >= w[0] && t < w[1]);
  if (!c) return;
  const fr = Math.floor((t - c[0]) * 30 + 1e-6);
  const pop = [0.8, 1.08, 1.03][fr] ?? 1.0;
  const fs = 88 * SCALE * pop;
  octx.save();
  octx.translate(W / 2, H * 0.706);
  octx.font = `${fs}px NunitoBlack`;
  octx.textAlign = 'center'; octx.textBaseline = 'middle';
  octx.lineJoin = 'round'; octx.miterLimit = 2;
  octx.strokeStyle = '#000'; octx.lineWidth = 16 * SCALE * pop;
  octx.strokeText(c[2], 0, 0);
  octx.fillStyle = '#ffffff';
  octx.fillText(c[2], 0, 0);
  octx.restore();
}

// --------------------------------------------------------------- boot
let director, WORLD, WARP = null;
// piecewise-linear time warp between the choreography clock (old) and the voice clock (new)
function warp(t, from, to) {
  if (!WARP) return t;
  const A = WARP;
  if (t <= A[0][from]) return A[0][to];
  for (let i = 0; i < A.length - 1; i++) if (t <= A[i + 1][from]) { const k = (t - A[i][from]) / (A[i + 1][from] - A[i][from]); return A[i][to] + k * (A[i + 1][to] - A[i][to]); }
  return A[A.length - 1][to];
}
window.oldToNew = (t) => warp(t, 0, 1); window.newToOld = (t) => warp(t, 1, 0);
async function boot() {
  await Promise.all(['900', '800', '700'].map((w) => document.fonts.load(`${w} 40px Montserrat`)));
  const nf = new FontFace('NunitoBlack', 'url(./fonts/Nunito-Black.ttf)'); await nf.load(); document.fonts.add(nf);
  try { CAPS = await (await fetch('./captions.json')).json(); } catch (e) { CAPS = []; }
  try { window.TALK = await (await fetch('./talk.json')).json(); } catch (e) { window.TALK = []; }
  try { const wj = await (await fetch('./warp.json')).json(); WARP = wj.anchors; window.DUR_NEW = wj.durNew; } catch (e) { WARP = null; }
  WORLD = buildWorld(scene);
  director = makeDirector({ scene, camera, W: WORLD, env });
  window.DURATION = director.duration; window.DBG = { scene, camera, W: WORLD, THREE };
  window.ready = true;
}

function renderScene(t, idx) {
  director.update(t, idx);
  animateWorld(WORLD, t);
  camera.updateMatrixWorld();
  applyEnv();
  scene.updateMatrixWorld();
  // colour pass
  renderer.shadowMap.needsUpdate = true;
  camera.layers.enableAll();
  renderer.setRenderTarget(rtColor); renderer.setClearColor('#cfe6f7', 1); renderer.clear(); renderer.render(scene, camera);
  // normal/depth pass (layer 0 only)
  camera.layers.set(0);
  const fog = scene.fog; scene.fog = null; scene.overrideMaterial = normalMat;
  renderer.setRenderTarget(rtNormal); renderer.setClearColor(new THREE.Color(0.5, 0.5, 1.0), 1); renderer.clear(); renderer.render(scene, camera);
  scene.overrideMaterial = null; scene.fog = fog; camera.layers.enableAll();
  // bloom
  bright.u.t.value = rtColor.texture; renderer.setRenderTarget(rtB1); renderer.render(bright.s, quadCam);
  for (let i = 0; i < 2; i++) {
    blur.u.t.value = rtB1.texture; blur.u.dir.value.set(1 / bw, 0); renderer.setRenderTarget(rtB2); renderer.render(blur.s, quadCam);
    blur.u.t.value = rtB2.texture; blur.u.dir.value.set(0, 1 / bh); renderer.setRenderTarget(rtB1); renderer.render(blur.s, quadCam);
  }
  if (comp.u.dofOn.value > 0.5) {
    dofPrep.u.tColor.value = rtColor.texture; dofPrep.u.tNormal.value = rtNormal.texture;
    dofPrep.u.focusD.value = comp.u.focusD.value; dofPrep.u.focusR.value = comp.u.focusR.value; dofPrep.u.dofAmt.value = comp.u.dofAmt.value;
    renderer.setRenderTarget(rtD1); renderer.render(dofPrep.s, quadCam);
    for (const sp of [1.0, 2.2]) {
      blur4.u.t.value = rtD1.texture; blur4.u.dir.value.set(sp / dw, 0); renderer.setRenderTarget(rtD2); renderer.render(blur4.s, quadCam);
      blur4.u.t.value = rtD2.texture; blur4.u.dir.value.set(0, sp / dh); renderer.setRenderTarget(rtD1); renderer.render(blur4.s, quadCam);
    }
  }
  comp.u.time.value = t;
  renderer.setRenderTarget(null); renderer.render(comp.s, quadCam);
}
const DISSOLVE = 0.3;
function renderAt(tNew) {
  const t = window.newToOld(tNew);
  const i = director.index(t), sh = director.shots[i];
  if (sh.dissolve && i > 0 && t - sh.t0 < DISSOLVE) {
    renderScene(t, i - 1); octx.globalAlpha = 1; octx.drawImage(glc, 0, 0);
    const k = (t - sh.t0) / DISSOLVE;
    renderScene(t, i); octx.globalAlpha = k * k * (3 - 2 * k); octx.drawImage(glc, 0, 0); octx.globalAlpha = 1;
  } else { renderScene(t, i); octx.drawImage(glc, 0, 0); }
  if (!q.has('nocap')) drawCaption(tNew);
}

window.renderFrame = (f, fmt = 'jpeg') => {
  renderAt(f / FPS);
  return out.toDataURL(fmt === 'png' ? 'image/png' : 'image/jpeg', 0.93);
};
window.renderTime = (t) => { renderAt(t); return out.toDataURL('image/jpeg', 0.9); };
boot().catch((e) => { window.bootError = String(e && e.stack || e); console.error(e); });
