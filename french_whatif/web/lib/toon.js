// Toon look: 3-step ramp shading + inverted-hull ink outline (screen-constant width).
import * as THREE from 'three';

export const INK = new THREE.Color('#302220');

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
  eis: +(QS.get('eis') ?? 0.45), tm: QS.get('tm') ?? 'aces', exp: +(QS.get('exp') ?? 0.8), hs: +(QS.get('hs') ?? 0.52), ss: +(QS.get('ss') ?? 1.1),
  sat: +(QS.get('sat') ?? 1.45), con: +(QS.get('con') ?? 1.02), warm: +(QS.get('warm') ?? 0), env: +(QS.get('env') ?? 0.22), vig: +(QS.get('vig') ?? 0.1), spot: +(QS.get('spot') ?? 0.2), bri: +(QS.get('bri') ?? 1), lift: +(QS.get('lift') ?? 0.34), cream: +(QS.get('cream') ?? 0.25),
};
const matCache = new Map();
// ---- character look: own camera-relative key, lavender shadow step, cream rim crescent (independent of the set lights)
export const CHAR_U = {
  uKeyV: { value: new THREE.Vector3(-0.42, 0.52, 0.74).normalize() },
  uKeyCol: { value: new THREE.Color(1.0, 0.96, 0.9) },
  uShade: { value: new THREE.Color('#9d94c8') },
  uRimCol: { value: new THREE.Color('#ffe7b8') },
  uRimK: { value: 0.62 },
  uRimW: { value: 0.085 },
  uRim2: { value: new THREE.Vector2(-0.78, 0.62).normalize() },
  uScene: { value: 0.32 },
  uSceneD: { value: 0.1 },
  uCharK: { value: +(QS.get('ck') ?? 1.08) },
  uThr: { value: +(QS.get('thr') ?? 0.25) },
};
let CHAR_MODE = false;
export function setCharMode(on) { CHAR_MODE = !!on; }
function charShader(m, o) {
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, CHAR_U);
    sh.uniforms.uSelfShade = { value: o.shadeMul ?? 1.0 };
    sh.fragmentShader = sh.fragmentShader.replace('void main() {', `uniform vec3 uKeyV; uniform vec3 uKeyCol; uniform vec3 uShade; uniform vec3 uRimCol; uniform float uRimK; uniform float uRimW; uniform vec2 uRim2; uniform float uScene; uniform float uSceneD; uniform float uCharK; uniform float uThr; uniform float uSelfShade;
void main() {`).replace('vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;', `
      vec3 nV = normalize(normal);
      float ndl = dot(nV, uKeyV);
      float fw = fwidth(ndl) * 0.9 + 0.012;
      float litK = smoothstep(uThr - fw, uThr + fw, ndl);
      vec3 base = diffuseColor.rgb;
      vec3 shadeC = base * mix(vec3(1.0), uShade, uSelfShade);
      vec3 charL = mix(shadeC, base, litK) * uKeyCol;
      vec3 vV = normalize(vViewPosition);
      float dv = clamp(dot(nV, vV), 0.0, 1.0);
      float radial = sqrt(1.0 - dv * dv);
      vec2 n2 = normalize(nV.xy + 1e-5);
      float side = smoothstep(0.15, 0.6, dot(n2, uRim2));
      float fr = fwidth(radial) + 0.008;
      float rim = smoothstep(1.0 - uRimW - fr, 1.0 - uRimW + fr, radial) * side;
      vec3 outgoingLight = charL * uCharK + reflectedLight.indirectDiffuse * uScene + reflectedLight.directDiffuse * uSceneD + totalEmissiveRadiance;
      outgoingLight = mix(outgoingLight, uRimCol * uCharK * max(vec3(0.55), base * 1.2), rim * uRimK);`);
  };
  m.customProgramCacheKey = () => 'charToon' + (o.shadeMul ?? 1);
}
export function toon(color, opts = {}) {
  const ch = opts.char ?? CHAR_MODE;
  const key = color + JSON.stringify(opts) + (ch ? '#c' : '');
  if (matCache.has(key) && !opts.unique) return matCache.get(key);
  const m = new THREE.MeshToonMaterial({ color: new THREE.Color(color), gradientMap: gradientMap(), ...opts.mat });
  if (ch) {
    m.emissive = new THREE.Color(color); m.emissiveIntensity = (opts.cei ?? 0.0);
    charShader(m, opts); m.userData.char = true;
  } else if (opts.emissive) { m.emissive = new THREE.Color(opts.emissive); m.emissiveIntensity = (opts.ei ?? 0.25) * LOOK.eis; }
  else { m.emissive = new THREE.Color(color); m.emissiveIntensity = (opts.ei ?? 0.18) * LOOK.eis; }
  matCache.set(key, m);
  return m;
}
// ink tinted by the fill colour (coloured lines like hand-inked cartoons)
export function inkFor(fill) {
  if (!fill) return INK;
  const f = new THREE.Color(fill), hsl = {}; f.getHSL(hsl);
  if (hsl.s < 0.12 && hsl.l > 0.7) return INK;
  const o = INK.clone();
  return o.lerp(f.clone().multiplyScalar(0.34), 0.32);
}

const outlineMats = new Map();
export function outlineMat(width = 1.0, color = INK) {
  const key = width + ':' + color.getHexString();
  if (outlineMats.has(key)) return outlineMats.get(key);
  const m = new THREE.ShaderMaterial({
    uniforms: { uW: { value: 0.0032 * width }, uC: { value: color.clone() }, uAspect: { value: 16 / 9 } },
    vertexShader: `
      uniform float uW; uniform float uAspect;
      void main(){
        vec4 clip = projectionMatrix * modelViewMatrix * vec4(position,1.0);
        vec3 n = normalize((projectionMatrix * vec4(normalMatrix * normal, 0.0)).xyz);
        vec2 off = normalize(n.xy + 1e-5);
        off.x /= uAspect;
        float k = pow(clamp(2.6 / max(clip.w, 0.05), 0.42, 2.4), 0.45);
        clip.xy += off * uW * k * clip.w * 2.0;
        gl_Position = clip;
      }`,
    fragmentShader: `uniform vec3 uC; void main(){ gl_FragColor = vec4(uC,1.0); }`,
    side: THREE.BackSide,
  });
  outlineMats.set(key, m);
  return m;
}

// Mesh with ink outline as a sibling-child.
export function inked(geo, mat, width = 1.0, ink) {
  const g = new THREE.Group();
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = true; m.receiveShadow = true;
  const o = new THREE.Mesh(geo, outlineMat(width, ink || (CHAR_MODE && mat.color ? inkFor('#' + mat.color.getHexString(THREE.SRGBColorSpace)) : INK)));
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
