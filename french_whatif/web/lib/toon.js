// Toon look: 3-step ramp shading + inverted-hull ink outline (screen-constant width).
import * as THREE from 'three';

export const INK = new THREE.Color('#2a1838');

let ramp = null;
export function gradientMap() {
  if (ramp) return ramp;
  const data = new Uint8Array([90, 90, 90, 255, 185, 185, 185, 255, 255, 255, 255, 255]);
  ramp = new THREE.DataTexture(data, 3, 1, THREE.RGBAFormat);
  ramp.minFilter = ramp.magFilter = THREE.NearestFilter;
  ramp.needsUpdate = true;
  return ramp;
}

const QS = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
export const LOOK = {
  eis: +(QS.get('eis') ?? 0.45), tm: QS.get('tm') ?? 'aces', exp: +(QS.get('exp') ?? 0.95), hs: +(QS.get('hs') ?? 0.72), ss: +(QS.get('ss') ?? 1.3),
  sat: +(QS.get('sat') ?? 0.92), con: +(QS.get('con') ?? 1.04), warm: +(QS.get('warm') ?? 0.06), env: +(QS.get('env') ?? 0.45),
};
const matCache = new Map();
export function toon(color, opts = {}) {
  const key = color + JSON.stringify(opts);
  if (matCache.has(key) && !opts.unique) return matCache.get(key);
  const m = new THREE.MeshToonMaterial({ color: new THREE.Color(color), gradientMap: gradientMap(), ...opts.mat });
  if (opts.emissive) { m.emissive = new THREE.Color(opts.emissive); m.emissiveIntensity = (opts.ei ?? 0.25) * LOOK.eis; }
  else { m.emissive = new THREE.Color(color); m.emissiveIntensity = (opts.ei ?? 0.18) * LOOK.eis; }
  matCache.set(key, m);
  return m;
}

const outlineMats = new Map();
export function outlineMat(width = 1.0, color = INK) {
  const key = width + ':' + color.getHexString();
  if (outlineMats.has(key)) return outlineMats.get(key);
  const m = new THREE.ShaderMaterial({
    uniforms: { uW: { value: 0.0042 * width }, uC: { value: color.clone() }, uAspect: { value: 16 / 9 } },
    vertexShader: `
      uniform float uW; uniform float uAspect;
      void main(){
        vec4 clip = projectionMatrix * modelViewMatrix * vec4(position,1.0);
        vec3 n = normalize((projectionMatrix * vec4(normalMatrix * normal, 0.0)).xyz);
        vec2 off = normalize(n.xy + 1e-5);
        off.x /= uAspect;
        clip.xy += off * uW * clip.w * 2.0;
        gl_Position = clip;
      }`,
    fragmentShader: `uniform vec3 uC; void main(){ gl_FragColor = vec4(uC,1.0); }`,
    side: THREE.BackSide,
  });
  outlineMats.set(key, m);
  return m;
}

// Mesh with ink outline as a sibling-child.
export function inked(geo, mat, width = 1.0) {
  const g = new THREE.Group();
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = true; m.receiveShadow = true;
  const o = new THREE.Mesh(geo, outlineMat(width));
  o.renderOrder = -1;
  g.add(o); g.add(m);
  g.userData.main = m;
  return g;
}

export function capsule(r, len, color, width = 1.0, seg = 14) {
  return inked(new THREE.CapsuleGeometry(r, len, 6, seg), toon(color), width);
}
export function ball(r, color, width = 1.0, seg = 32) {
  return inked(new THREE.SphereGeometry(r, seg, Math.round(seg * 0.75)), toon(color), width);
}
// Rounded body from a profile [[radius, y], ...] (bottom -> top)
export function lathe(profile, color, width = 1.0, seg = 28, sx = 1, sz = 1) {
  const pts = profile.map(([r, y]) => new THREE.Vector2(Math.max(r, 0.0001), y));
  const geo = new THREE.LatheGeometry(pts, seg);
  geo.scale(sx, 1, sz);
  geo.computeVertexNormals();
  return inked(geo, toon(color), width);
}
export function rbox(w, h, d, r, color, width = 1.0) {
  return inked(roundedBoxGeo(w, h, d, r), toon(color), width);
}

export function roundedBoxGeo(w, h, d, r, s = 3) {
  // simple rounded box: box with vertices pushed toward a shrunken box's surface
  const g = new THREE.BoxGeometry(w, h, d, 6, 6, 6);
  const p = g.attributes.position, v = new THREE.Vector3();
  const hw = w / 2 - r, hh = h / 2 - r, hd = d / 2 - r;
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const c = new THREE.Vector3(THREE.MathUtils.clamp(v.x, -hw, hw), THREE.MathUtils.clamp(v.y, -hh, hh), THREE.MathUtils.clamp(v.z, -hd, hd));
    const dlt = v.clone().sub(c);
    if (dlt.length() > 1e-6) dlt.setLength(r);
    p.setXYZ(i, c.x + dlt.x, c.y + dlt.y, c.z + dlt.z);
  }
  g.computeVertexNormals();
  return g;
}
