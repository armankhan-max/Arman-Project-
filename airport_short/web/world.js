// The airport world, all built in code: gate, endless corridor, baggage hall with 3 carousels,
// backstage baggage room, manager's office and the apron outside with planes.
import * as THREE from 'three';
import { texMat } from './tex.js';
import { toon, box, rbox, cyl, sph, mesh, canvasTex, sign, outline, suitcase, paper, inkMat, INK_HEX, roundRect, V3 } from './lib.js';

export const CORR = { x0: -6, x1: 150, z0: -4, z1: 4, h: 4.5 };
export const HALL = { x0: 150, x1: 188, z0: -6, z1: 30, h: 7 };
export const BACK = { x0: 188, x1: 204, z0: -6, z1: 30, h: 5 };
export const OFFICE = { x0: -80, x1: -70, z0: -5, z1: 5, h: 3.4 };
export const CAROUSELS = [{ x: 180, z: 2 }, { x: 180, z: 12 }, { x: 180, z: 22 }];
export const CAR_L = 6, CAR_R = 1.65; // straight length, end radius of the belt centre line

function tileTex(a, b, line, n = 2) {
  return canvasTex(256, 256, (g, W, H) => {
    const s = W / n;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = (i + j) % 2 ? a : b; g.fillRect(i * s, j * s, s, s); }
    g.strokeStyle = line; g.lineWidth = 3;
    for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, H); g.stroke(); g.beginPath(); g.moveTo(0, i * s); g.lineTo(W, i * s); g.stroke(); }
  }, { repeat: [1, 1] });
}

function poster(title, sub, c1, c2, seed) {
  return canvasTex(256, 360, (g, W, H) => {
    const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, c1); gr.addColorStop(1, c2);
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
    g.fillStyle = 'rgba(255,255,255,0.9)';
    g.beginPath(); g.arc(W * 0.7, H * 0.3, 46, 0, 7); g.fill();
    g.fillStyle = 'rgba(0,0,0,0.25)';
    g.beginPath(); g.moveTo(0, H * 0.72); for (let x = 0; x <= W; x += 16) g.lineTo(x, H * 0.62 + Math.sin(x * 0.03 + seed) * 18); g.lineTo(W, H); g.lineTo(0, H); g.fill();
    g.fillStyle = '#fff'; g.font = '900 40px Montserrat'; g.textAlign = 'center'; g.fillText(title, W / 2, H * 0.84);
    g.font = '700 20px Montserrat'; g.fillText(sub, W / 2, H * 0.93);
    g.strokeStyle = INK_HEX; g.lineWidth = 10; g.strokeRect(0, 0, W, H);
  });
}

function plane(livery = '#1f4fa8', tail = '#e2463c') {
  const g = new THREE.Group();
  const L = 26, R = 1.7;
  const ftex = canvasTex(512, 1024, (c, W, H) => {
    c.fillStyle = '#f7f7f4'; c.fillRect(0, 0, W, H);
    c.fillStyle = '#c9ced8'; c.fillRect(0, 0, W * 0.16, H); c.fillRect(W * 0.84, 0, W * 0.16, H);
    c.fillStyle = livery; c.fillRect(W * 0.16, 0, W * 0.05, H); c.fillRect(W * 0.79, 0, W * 0.05, H);
    c.fillStyle = '#23324f';
    for (const u of [0.31, 0.69]) for (let v = 0.08; v < 0.86; v += 0.032) { roundRect(c, W * u - 7, H * (1 - v) - 9, 14, 18, 6); c.fill(); }
    c.strokeStyle = '#7a8296'; c.lineWidth = 4;
    for (const u of [0.3, 0.7]) { c.strokeRect(W * u - 14, H * 0.1, 28, 50); }
  });
  const fus = mesh(new THREE.CylinderGeometry(R, R, L, 40, 1, true), toon('#ffffff', { map: ftex }));
  fus.rotation.x = Math.PI / 2; g.add(fus);
  const nose = sph(R, '#f7f7f4', { ws: 32, hs: 20 }); nose.scale.set(1, 1, 1.55); nose.position.z = L / 2; g.add(nose);
  const cock = mesh(new THREE.SphereGeometry(R * 1.005, 32, 12, -0.9, 1.8, 1.0, 0.38), toon('#22304d')); cock.scale.set(1, 1, 1.55); cock.position.z = L / 2; cock.rotation.y = 0; g.add(cock);
  const tailc = mesh(new THREE.CylinderGeometry(R, R * 0.25, 6, 32, 1, true), toon('#f7f7f4')); tailc.rotation.x = -Math.PI / 2; tailc.position.set(0, 0.55, -L / 2 - 3); tailc.rotation.x = -Math.PI / 2 + 0.18; g.add(tailc);
  const wingGeo = new THREE.BoxGeometry(13, 0.35, 4.2); const wp = wingGeo.attributes.position;
  for (let i = 0; i < wp.count; i++) { const x = wp.getX(i); const k = Math.abs(x) / 6.5; wp.setZ(i, wp.getZ(i) * (1 - 0.55 * k) - 2.2 * k * Math.sign(1)); }
  wingGeo.computeVertexNormals();
  for (const s of [-1, 1]) {
    const w = mesh(wingGeo, toon('#e9ecf2')); w.position.set(s * 7.5, -0.7, -1); w.rotation.z = s * 0.06; g.add(w);
    const e = cyl(0.75, 0.65, 2.8, '#d7dbe3', 24); e.rotation.x = Math.PI / 2; e.position.set(s * 5.2, -1.65, 0.6); g.add(e);
    const ei = cyl(0.55, 0.55, 0.1, '#2a2f3b', 24); ei.rotation.x = Math.PI / 2; ei.position.set(s * 5.2, -1.65, 2.02); g.add(ei);
    const hs = box(5, 0.22, 1.8, '#e9ecf2'); hs.position.set(s * 3, 0.9, -L / 2 - 4.2); g.add(hs);
  }
  const fin = box(0.3, 5, 3.4, tail); fin.position.set(0, 3.6, -L / 2 - 3.8); fin.rotation.x = -0.45; g.add(fin);
  const finTop = box(0.32, 0.6, 2.2, '#ffffff'); finTop.position.set(0, 5.9, -L / 2 - 5.1); finTop.rotation.x = -0.45; g.add(finTop);
  for (const [x, z] of [[0, L / 2 - 2], [-2.6, -1.5], [2.6, -1.5]]) {
    const st = cyl(0.1, 0.1, 1.2, '#666', 8); st.position.set(x, -2.2, z); g.add(st);
    const wh = cyl(0.42, 0.42, 0.35, '#202020', 16); wh.rotation.z = Math.PI / 2; wh.position.set(x, -2.95, z); g.add(wh);
  }
  g.position.y = 3.35;
  return g;
}

function tree(x, z, s = 1) {
  const g = new THREE.Group();
  const tr = cyl(0.25 * s, 0.35 * s, 2 * s, '#7a5232', 8); tr.position.y = s; g.add(tr);
  const c = sph(1.6 * s, '#3fa35b', { ws: 12, hs: 8 }); c.position.y = 2.8 * s; g.add(c);
  const c2 = sph(1.1 * s, '#58b86c', { ws: 12, hs: 8 }); c2.position.set(0.6 * s, 3.6 * s, 0.3 * s); g.add(c2);
  g.position.set(x, 0, z);
  return g;
}

function seatRow(n, color = '#2f6fd1') {
  const g = new THREE.Group();
  const bar = box(n * 0.62, 0.08, 0.12, '#9aa3b2'); bar.position.y = 0.38; g.add(bar);
  for (let i = 0; i < n; i++) {
    const x = (i - (n - 1) / 2) * 0.62;
    const s = rbox(0.55, 0.1, 0.5, 0.04, color); s.position.set(x, 0.45, 0); g.add(s);
    const b = rbox(0.55, 0.55, 0.08, 0.04, color); b.position.set(x, 0.75, -0.24); b.rotation.x = -0.12; g.add(b);
  }
  for (const s of [-1, 1]) { const l = box(0.06, 0.4, 0.4, '#7d8696'); l.position.set(s * (n * 0.31 - 0.1), 0.2, 0); g.add(l); }
  return g;
}

function plant(x, z) {
  const g = new THREE.Group();
  const p = cyl(0.28, 0.22, 0.5, '#c8643c', 16); p.position.y = 0.25; g.add(p);
  for (let i = 0; i < 6; i++) {
    const a = i / 6 * Math.PI * 2;
    const l = sph(0.28, i % 2 ? '#3d9b4f' : '#56b562', { ws: 10, hs: 8 }); l.scale.set(0.6, 1.4, 0.6);
    l.position.set(Math.cos(a) * 0.18, 0.85 + (i % 3) * 0.12, Math.sin(a) * 0.18); l.rotation.set(Math.sin(a) * 0.5, 0, Math.cos(a) * 0.5); g.add(l);
  }
  g.position.set(x, 0, z);
  return g;
}

// a stadium-shaped baggage carousel; returns group + path function
function carousel(cx, cz) {
  const g = new THREE.Group(); g.position.set(cx, 0, cz);
  const L = CAR_L, R = CAR_R;
  const stadium = (r, n = 64) => {
    const s = new THREE.Shape();
    s.moveTo(-L / 2, -r); s.lineTo(L / 2, -r); s.absarc(L / 2, 0, r, -Math.PI / 2, Math.PI / 2, false);
    s.lineTo(-L / 2, r); s.absarc(-L / 2, 0, r, Math.PI / 2, Math.PI * 1.5, false);
    return s;
  };
  const ext = (shape, h, color, y, holes) => {
    if (holes) shape.holes.push(holes);
    const geo = new THREE.ExtrudeGeometry(shape, { depth: h, bevelEnabled: false, curveSegments: 24 });
    geo.rotateX(-Math.PI / 2);
    const m = mesh(geo, toon(color)); m.position.y = y; g.add(m); return m;
  };
  ext(stadium(R + 0.55), 0.42, '#8d97a8', 0).material = texMat('metal', { base: '#9aa4b6' }, [0.6, 0.6]);
  ext(stadium(R - 0.55), 0.62, '#3a4f7a', 0);
  const lip = stadium(R + 0.62); const lipHole = new THREE.Path(); { const r = R + 0.5; lipHole.moveTo(-L / 2, -r); lipHole.lineTo(L / 2, -r); lipHole.absarc(L / 2, 0, r, -Math.PI / 2, Math.PI / 2, false); lipHole.lineTo(-L / 2, r); lipHole.absarc(-L / 2, 0, r, Math.PI / 2, Math.PI * 1.5, false); }
  ext(lip, 0.1, '#c9d0db', 0.42, lipHole);
  const top = ext(stadium(R - 0.5), 0.05, '#2b3c60', 0.62);
  // belt with scrolling slats
  const N = 220, pts = [], total = 2 * L + 2 * Math.PI * R;
  const pathAt = (s) => { // s in [0,total)
    s = ((s % total) + total) % total;
    if (s < L) return { p: [-L / 2 + s, -R], a: 0 };
    s -= L; if (s < Math.PI * R) { const th = -Math.PI / 2 + s / R; return { p: [L / 2 + Math.cos(th) * R, Math.sin(th) * R], a: th + Math.PI / 2 }; }
    s -= Math.PI * R; if (s < L) return { p: [L / 2 - s, R], a: Math.PI };
    s -= L; const th = Math.PI / 2 + s / R; return { p: [-L / 2 + Math.cos(th) * R, Math.sin(th) * R], a: th + Math.PI / 2 };
  };
  const pos = [], uv = [], idx = [];
  for (let i = 0; i <= N; i++) {
    const s = i / N * total, { p, a } = pathAt(s);
    const nx = Math.sin(a), nz = -Math.cos(a); // outward normal (right of travel)
    const w = 0.52;
    pos.push(p[0] - nx * w, 0.445, p[1] - nz * w, p[0] + nx * w, 0.445, p[1] + nz * w);
    uv.push(s / total * 60, 0, s / total * 60, 1);
    if (i < N) { const k = i * 2; idx.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); }
  }
  const bg = new THREE.BufferGeometry();
  bg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  bg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  bg.setIndex(idx); bg.computeVertexNormals();
  const btex = canvasTex(128, 64, (c, W, H) => { c.fillStyle = '#30343d'; c.fillRect(0, 0, W, H); c.fillStyle = '#4a505c'; c.fillRect(0, 0, W * 0.86, H); c.fillStyle = '#15171c'; c.fillRect(W * 0.86, 0, W * 0.14, H); }, { repeat: [1, 1] });
  btex.wrapS = THREE.RepeatWrapping;
  const belt = mesh(bg, toon('#ffffff', { map: btex, side: THREE.DoubleSide }), { cast: false });
  g.add(belt);
  // feed chute from wall (east) down to the belt end
  const chute = box(2.6, 0.12, 1.3, '#4a505c'); chute.position.set(L / 2 + R + 0.95, 0.72, 0); chute.rotation.z = 0.2; g.add(chute);
  for (const s of [-1, 1]) { const sd = box(2.6, 0.35, 0.08, '#8d97a8'); sd.position.set(L / 2 + R + 0.95, 0.85, s * 0.68); sd.rotation.z = 0.2; g.add(sd); }
  return { group: g, belt, btex, pathAt, total, top };
}

export function buildWorld(scene) {
  const W = {};
  const add = (o) => { scene.add(o); return o; };

  // ---------------------------------------------------------------- sky + ground
  const skyTex = canvasTex(8, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#2f78d6'); gr.addColorStop(0.42, '#69b2f0'); gr.addColorStop(0.5, '#cfeeff'); gr.addColorStop(0.53, '#f6e7c8'); gr.addColorStop(1, '#f6e7c8');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 24), new THREE.MeshBasicMaterial({ map: skyTex, side: THREE.BackSide, fog: false, depthWrite: false }));
  sky.layers.set(1); sky.renderOrder = -10; add(sky); W.sky = sky; W.skyMat = sky.material;
  const ground = mesh(new THREE.PlaneGeometry(3000, 3000, 60, 60), toon('#7fbf5a'), { cast: false }); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; add(ground);
  const apronTex = canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = '#626b7b'; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(255,255,255,0.04)'; for (let i = 0; i < 60; i++) g.fillRect((i * 97) % w, (i * 53) % h, 40, 3);
    g.strokeStyle = '#2f3542'; g.lineWidth = 3; g.strokeRect(0, 0, w, h);
  }, { repeat: [40, 12] });
  const apron = mesh(new THREE.PlaneGeometry(500, 150, 100, 30), texMat('concrete', { base: '#737a88', seed: 4 }, [50, 15]), { cast: false }); apron.rotation.x = -Math.PI / 2; apron.position.set(80, -0.02, -79); add(apron);
  // taxi lines
  for (let k = 0; k < 8; k++) { const x = -4 + k * 22; const l = box(0.25, 0.02, 40, '#ffd23f', { cast: false }); l.position.set(x, 0.0, -26); add(l); }
  const tl = box(400, 0.02, 0.3, '#ffd23f', { cast: false }); tl.position.set(80, 0, -44); add(tl);
  const runway = box(500, 0.02, 14, '#4a505d', { cast: false }); runway.position.set(80, 0, -120); add(runway);
  for (let x = -160; x < 330; x += 14) { const d = box(6, 0.025, 0.5, '#f4f4f4', { cast: false }); d.position.set(x, 0, -120); add(d); }
  // distant stuff
  for (let i = 0; i < 26; i++) add(tree(-120 + i * 18 + Math.sin(i * 3) * 5, -165 - (i % 3) * 7, 1.4 + (i % 4) * 0.25));
  for (let i = 0; i < 7; i++) { const h = sph(60 + i * 8, i % 2 ? '#6fb35a' : '#5da552', { ws: 16, hs: 10 }); h.scale.set(1.6, 0.35, 1); h.position.set(-200 + i * 95, -8, -320 - (i % 2) * 40); add(h); }
  const tower = new THREE.Group(); { const b = cyl(1.6, 2.2, 26, '#e9e4da'); b.position.y = 13; tower.add(b); const cab = cyl(4, 3, 3.2, '#2b3f63'); cab.position.y = 27.5; tower.add(cab); const roof = cyl(4.4, 4.4, 0.6, '#e9e4da'); roof.position.y = 29.4; tower.add(roof); const ant = cyl(0.12, 0.12, 4, '#cc3333', 6); ant.position.y = 31.5; tower.add(ant); }
  tower.position.set(60, 0, -95); add(tower);
  for (const [x, z, w, d, h, c] of [[-40, -70, 30, 18, 12, '#d9dde6'], [130, -75, 36, 20, 14, '#c9d3e3'], [220, -60, 24, 16, 9, '#e6dccb']]) {
    const hg = box(w, h, d, c); hg.position.set(x, h / 2, z); add(hg);
    const rf = box(w + 1, 1, d + 1, '#8a94a6'); rf.position.set(x, h + 0.5, z); add(rf);
    const dr = box(w * 0.7, h * 0.7, 0.2, '#56607a'); dr.position.set(x, h * 0.35, z + d / 2 + 0.05); add(dr);
  }
  // clouds
  for (let i = 0; i < 14; i++) {
    const c = new THREE.Group();
    for (let k = 0; k < 4; k++) { const s = sph(10 + (k % 2) * 5, '#ffffff', { ws: 12, hs: 8, cast: false }); s.position.set(k * 11 - 16, (k % 2) * 4, (k % 3) * 3); s.scale.y = 0.6; c.add(s); }
    c.position.set(-300 + i * 70, 90 + (i % 4) * 25, -380 - (i % 3) * 60); add(c);
  }
  // planes parked at gates
  W.planes = [];
  for (const [x, c1, c2] of [[4, '#1f4fa8', '#e2463c'], [48, '#0f8a74', '#f2a51a'], [92, '#7b3fb5', '#2bb3a3'], [136, '#d23b4a', '#1f4fa8']]) {
    const p = plane(c1, c2); p.position.set(x, 3.35, -26); add(p); W.planes.push(p);
  }
  W.mainPlane = W.planes[0];

  // ---------------------------------------------------------------- corridor
  const C = CORR, CL = C.x1 - C.x0, cx = (C.x0 + C.x1) / 2;
  const ftex = tileTex('#efe9de', '#e6dfd2', '#cfc6b6', 2); ftex.repeat.set(CL / 2, 4);
  const floor = mesh(new THREE.PlaneGeometry(CL, 8, 78, 4), texMat('terrazzo', { base: '#cdbfab', seed: 3 }, [CL / 2, 4]), { cast: false }); floor.rotation.x = -Math.PI / 2; floor.position.set(cx, 0.001, 0); add(floor);
  for (const z of [-2.6, 2.6]) { const s = box(CL, 0.012, 0.35, '#3b6fc4', { cast: false }); s.position.set(cx, 0.006, z); add(s); }
  W.ceilings = [];
  const ceil = box(CL + 0.6, 0.25, 8.6, '#f4f2ee', { mat: texMat('ceiling', {}, [CL / 2.4, 8.6 / 2.4]) }); ceil.position.set(cx, C.h + 0.12, 0); add(ceil); W.ceilings.push(ceil);
  for (let x = C.x0 + 2; x < C.x1; x += 4) { const lp = box(2.2, 0.04, 0.9, '#fffbe8', { cast: false, mat: new THREE.MeshBasicMaterial({ color: '#fffbea' }) }); lp.position.set(x, C.h - 0.03, 0); add(lp); W.ceilings.push(lp); }
  // north (window) wall
  const nlow = box(CL, 0.75, 0.3, '#3d5a8f', { mat: texMat('metal', { base: '#35558c' }, [CL / 1.5, 1]) }); nlow.position.set(cx, 0.375, C.z0); add(nlow);
  const ntop = box(CL, 1.1, 0.3, '#e9e4da', { mat: texMat('wallpanel', { base: '#e8dcc4', ao: false, topAo: true }, [CL / 2.5, 1]) }); ntop.position.set(cx, C.h - 0.55 + 0.05, C.z0); add(ntop);
  const mull = box(CL, 0.07, 0.1, '#8a96aa'); mull.position.set(cx, 2.15, C.z0); add(mull);
  for (let x = C.x0; x <= C.x1; x += 4) { const p = box(0.42, C.h, 0.5, '#e9e4da', { mat: texMat('wallpanel', { base: '#e6dac2' }, [1, 1]) }); p.position.set(x, C.h / 2, C.z0); add(p); }
  const glassMat = new THREE.MeshBasicMaterial({ color: '#bfe3ff', transparent: true, opacity: 0.16, depthWrite: false });
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(CL, 2.7), glassMat); glass.position.set(cx, 2.1, C.z0 + 0.02); glass.layers.set(1); add(glass);
  // south wall
  const swall = box(CL, C.h, 0.3, '#f3ead9', { mat: texMat('wallpanel', { base: '#ecd09c', topAo: true }, [CL / 2.5, 1]) }); swall.position.set(cx, C.h / 2, C.z1); add(swall);
  const wain = box(CL, 1.0, 0.06, '#3b6fc4', { mat: texMat('wallpanel', { base: '#2d64a6', ao: false }, [CL / 1.2, 1]) }); wain.position.set(cx, 0.5, C.z1 - 0.17); add(wain);
  const rail = box(CL, 0.08, 0.1, '#2a4d8c'); rail.position.set(cx, 1.02, C.z1 - 0.2); add(rail);
  const posters = [['TEXAS', 'big skies', '#ff8a3d', '#c2185b'], ['FLY', 'anywhere', '#2bb3a3', '#1f4fa8'], ['BBQ', 'gate B12', '#e2463c', '#6d2a1a'], ['SPACE', 'city tours', '#3b2a7a', '#0d1030'], ['BEACH', 'galveston', '#21b7e0', '#f2c14e']];
  for (let i = 0, x = C.x0 + 9; x < C.x1 - 4; x += 12, i++) {
    const [a, b, c1, c2] = posters[i % posters.length];
    const pm = mesh(new THREE.PlaneGeometry(1.5, 2.1), toon('#ffffff', { map: poster(a, b, c1, c2, i) }), { cast: false });
    pm.position.set(x, 2.3, C.z1 - 0.16); pm.rotation.y = Math.PI; add(pm);
    const fr = box(1.62, 2.22, 0.04, '#2a2733'); fr.position.set(x, 2.3, C.z1 - 0.14); add(fr);
  }
  // wall props: departure screens, vending machines, extinguishers, bins
  const fidsTex = canvasTex(512, 320, (g, w, h) => {
    g.fillStyle = '#0d1530'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#ffd23f'; g.font = '900 34px Montserrat'; g.fillText('DEPARTURES', 18, 42);
    const rows = [['DAL', '10:15', 'ON TIME', '#3ee07a'], ['MIA', '10:40', 'BOARDING', '#ffd23f'], ['NYC', '11:05', 'DELAYED', '#ff5a4f'], ['LAX', '11:30', 'ON TIME', '#3ee07a'], ['DEN', '11:55', 'ON TIME', '#3ee07a'], ['CHI', '12:20', 'GATE 7', '#9fd2ff']];
    rows.forEach((r, i) => { const y = 88 + i * 38; g.fillStyle = i % 2 ? '#16224a' : '#111b3c'; g.fillRect(10, y - 26, w - 20, 34); g.fillStyle = '#fff'; g.font = '800 24px Montserrat'; g.fillText(r[0], 22, y); g.fillText(r[1], 140, y); g.fillStyle = r[3]; g.fillText(r[2], 300, y); });
  });
  const vendTex = canvasTex(256, 512, (g, w, h) => {
    g.fillStyle = '#d23b3b'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#1b2440'; g.fillRect(16, 30, 160, 330);
    const cols = ['#ffd23f', '#2bb3a3', '#ff7eb6', '#3b6fc4', '#3ee07a', '#ff7a1a'];
    for (let r = 0; r < 6; r++) for (let c = 0; c < 4; c++) { g.fillStyle = cols[(r + c) % 6]; g.fillRect(26 + c * 37, 44 + r * 52, 26, 38); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(30 + c * 37, 48 + r * 52, 6, 30); }
    g.fillStyle = 'rgba(255,255,255,0.12)'; g.beginPath(); g.moveTo(16, 30); g.lineTo(90, 30); g.lineTo(16, 200); g.fill();
    g.fillStyle = '#2a2733'; g.fillRect(190, 60, 50, 120); g.fillStyle = '#9fd2ff'; g.fillRect(196, 66, 38, 24);
    g.fillStyle = '#111'; g.fillRect(30, 390, 150, 70);
    g.fillStyle = '#fff'; g.font = '900 38px Montserrat'; g.fillText('SNACKS', 30, 500);
  });
  for (let x = C.x0 + 27, k = 0; x < C.x1 - 8; x += 21, k++) {
    if (k % 3 === 0) {
      const scr = mesh(new THREE.BoxGeometry(1.7, 1.05, 0.12), [toon('#20242e'), toon('#20242e'), toon('#20242e'), toon('#20242e'), new THREE.MeshBasicMaterial({ map: fidsTex }), toon('#20242e')], { cast: true });
      scr.position.set(x, 2.55, C.z1 - 0.22); scr.rotation.y = Math.PI; add(scr);
    } else if (k % 3 === 1) {
      const vm = mesh(new THREE.BoxGeometry(1.0, 1.95, 0.75), [toon('#b02f2f'), toon('#b02f2f'), toon('#b02f2f'), toon('#b02f2f'), toon('#ffffff', { map: vendTex }), toon('#b02f2f')]);
      vm.position.set(x, 0.975, C.z1 - 0.55); vm.rotation.y = Math.PI; add(vm);
    } else {
      const ex = cyl(0.11, 0.11, 0.55, '#e2463c', 16); ex.position.set(x, 1.0, C.z1 - 0.3); add(ex);
      const nz = cyl(0.03, 0.05, 0.12, '#222', 8); nz.position.set(x, 1.33, C.z1 - 0.3); add(nz);
      const lab = sign('FIRE', { w: 0.5, h: 0.2, bg: '#e2463c', fg: '#fff', depth: 0.02 }); lab.position.set(x, 1.6, C.z1 - 0.17); lab.rotation.y = Math.PI; add(lab);
    }
  }
  for (let x = C.x0 + 15; x < C.x1 - 6; x += 16) { const s = seatRow(5, '#2f6fd1'); s.position.set(x, 0, C.z1 - 0.75); s.rotation.y = Math.PI; add(s); }
  for (let x = C.x0 + 21; x < C.x1 - 6; x += 32) add(plant(x, C.z1 - 0.6));
  for (let x = C.x0 + 25; x < C.x1 - 6; x += 32) { const b = cyl(0.25, 0.22, 0.8, '#5d6b80', 16); b.position.set(x, 0.4, C.z1 - 0.5); add(b); }
  // overhead signs (face -x, toward people walking from the gates)
  W.corrSigns = [];
  for (let x = C.x0 + 14; x < C.x1 - 2; x += 24) {
    const s = sign('BAGGAGE CLAIM', { w: 3.6, h: 0.62, arrow: 'up' }); s.position.set(x, 3.65, 0); s.rotation.y = -Math.PI / 2; add(s);
    const s2 = sign('BAGGAGE  6 MIN WALK', { w: 3.6, h: 0.62, arrow: 'up', bg: '#1d2b53', fg: '#ffffff' }); s2.position.set(x + 0.1, 3.65, 0); s2.rotation.y = Math.PI / 2; add(s2);
    for (const z of [-1.4, 1.4]) { const r = cyl(0.025, 0.025, 0.8, '#555', 6); r.position.set(x, 4.1, z); add(r); }
    W.corrSigns.push(s);
  }
  for (const bx of [90, 34]) {
    const b = sign('WELCOME TO ARMAN AIRPORT', { w: 6.5, h: 0.9, bg: '#ffd23f', fg: '#1d2b53', px: 1536 }); b.position.set(bx, 3.85, 0); b.rotation.y = Math.PI / 2; add(b);
    for (const z of [-2.8, 2.8]) { const r = cyl(0.025, 0.025, 0.4, '#555', 6); r.position.set(bx, 4.45, z); add(r); }
  }
  // gate area at the west end
  const carpet = mesh(new THREE.PlaneGeometry(20, 7.4, 10, 4), texMat('carpet', { base: '#3a4f8a' }, [5, 2]), { cast: false }); carpet.rotation.x = -Math.PI / 2; carpet.position.set(4, 0.004, 0); add(carpet);
  const gw = box(0.3, C.h, 8.6, '#e9e4da'); gw.position.set(C.x0 - 0.15, C.h / 2, 0); add(gw);
  const gsign = sign('GATE 7', { w: 3, h: 1.0, bg: '#1d2b53', fg: '#ffd23f' }); gsign.position.set(C.x0 + 0.05, 3.1, 0); gsign.rotation.y = Math.PI / 2; add(gsign);
  for (const z of [-0.6, 1.6]) { const s = seatRow(6, '#e2463c'); s.position.set(3, 0, z); add(s); }
  const desk = rbox(2.4, 1.05, 0.8, 0.05, '#3b6fc4'); desk.position.set(9, 0.525, 2.6); add(desk);
  const deskTop = box(2.5, 0.06, 0.9, '#e9e4da'); deskTop.position.set(9, 1.08, 2.6); add(deskTop);
  // jet-bridge door in the north wall
  const door = box(2.4, 2.6, 0.12, '#8a96aa'); door.position.set(7.6, 1.3, C.z0 + 0.05); add(door);
  const doorIn = box(2.0, 2.4, 0.14, '#2a3550'); doorIn.position.set(7.6, 1.25, C.z0 + 0.06); add(doorIn);
  W.arrSign = sign('ARRIVALS', { w: 3.2, h: 0.8, bg: '#ffd23f', fg: '#1d2b53', sub: null }); W.arrSign.position.set(7.6, 3.0, C.z0 + 0.35); add(W.arrSign);
  const jb = box(2.6, 2.6, 11, '#d7dbe3'); jb.position.set(7.6, 1.9, C.z0 - 5.7); add(jb);
  const jbs = box(0.5, 1.6, 0.5, '#7d8696'); jbs.position.set(7.6, 0.8, C.z0 - 9); add(jbs);

  // big movable "ARRIVALS" gate marker used in the map shot
  W.gateMarker = new THREE.Group();
  { const inner = new THREE.Group(); inner.rotation.y = Math.PI / 2; W.gateMarker.add(inner);
    const s = sign('ARRIVALS', { w: 8, h: 2.2, bg: '#ffd23f', fg: '#1d2b53' }); s.rotation.x = -Math.PI / 2; inner.add(s);
    const ar = sign('GATE 7', { w: 4, h: 1.4, bg: '#1d2b53', fg: '#ffd23f' }); ar.rotation.x = -Math.PI / 2; ar.position.z = 2.0; inner.add(ar); }
  W.gateMarker.position.set(140, 6.5, 0); W.gateMarker.visible = false; add(W.gateMarker);

  // ---------------------------------------------------------------- baggage hall
  const Hh = HALL, hx = (Hh.x0 + Hh.x1) / 2, hz = (Hh.z0 + Hh.z1) / 2, HW = Hh.x1 - Hh.x0, HD = Hh.z1 - Hh.z0;
  const htex = tileTex('#e9e4f2', '#dcd6ea', '#c5bdd8', 2); htex.repeat.set(HW / 2, HD / 2);
  const hfloor = mesh(new THREE.PlaneGeometry(HW, HD, 19, 18), texMat('terrazzo', { base: '#c8c0b6', seed: 8, chips: ['#7b6f8f', '#b2a8c2', '#5e6d8a', '#f2eee8', '#9d8c7a'] }, [HW / 2, HD / 2]), { cast: false }); hfloor.rotation.x = -Math.PI / 2; hfloor.position.set(hx, 0.002, hz); add(hfloor);
  const hceil = box(HW + 0.6, 0.3, HD + 0.6, '#f4f2ee', { mat: texMat('ceiling', {}, [HW / 2.4, HD / 2.4]) }); hceil.position.set(hx, Hh.h + 0.15, hz); add(hceil); W.ceilings.push(hceil);
  for (let x = Hh.x0 + 3; x < Hh.x1; x += 5) for (let z = Hh.z0 + 3; z < Hh.z1; z += 6) { const lp = box(2.6, 0.04, 1.2, '#fff', { cast: false, mat: new THREE.MeshBasicMaterial({ color: '#fffbea' }) }); lp.position.set(x, Hh.h - 0.03, z); add(lp); W.ceilings.push(lp); }
  // north windows
  const hn1 = box(HW, 0.8, 0.3, '#3d5a8f', { mat: texMat('metal', { base: '#35558c' }, [HW / 1.5, 1]) }); hn1.position.set(hx, 0.4, Hh.z0); add(hn1);
  const hn2 = box(HW, 1.2, 0.3, '#e9e4da', { mat: texMat('wallpanel', { base: '#e8dcc4', ao: false, topAo: true }, [HW / 2.5, 1]) }); hn2.position.set(hx, Hh.h - 0.6, Hh.z0); add(hn2);
  const hmull = box(HW, 0.08, 0.1, '#8a96aa'); hmull.position.set(hx, 3.4, Hh.z0); add(hmull);
  for (let x = Hh.x0; x <= Hh.x1; x += 3.8) { const p = box(0.45, Hh.h, 0.5, '#e9e4da'); p.position.set(x, Hh.h / 2, Hh.z0); add(p); }
  const hglass = new THREE.Mesh(new THREE.PlaneGeometry(HW, Hh.h - 2), glassMat); hglass.position.set(hx, 0.8 + (Hh.h - 2) / 2, Hh.z0 + 0.02); hglass.layers.set(1); add(hglass);
  // south wall
  const hs = box(HW, Hh.h, 0.3, '#f3ead9', { mat: texMat('wallpanel', { base: '#e9cf9f', topAo: true }, [HW / 2.5, 1]) }); hs.position.set(hx, Hh.h / 2, Hh.z1); add(hs);
  const hsw = box(HW, 1.2, 0.06, '#7b3fb5'); hsw.position.set(hx, 0.6, Hh.z1 - 0.17); add(hsw);
  // west wall with corridor opening z in [-4,4]
  const ww1 = box(0.3, Hh.h, Hh.z1 - 4, '#f3ead9', { mat: texMat('wallpanel', { base: '#e9cf9f' }, [6, 1]) }); ww1.position.set(Hh.x0, Hh.h / 2, (4 + Hh.z1) / 2); add(ww1);
  const ww2 = box(0.3, Hh.h, 2, '#f3ead9', { mat: texMat('wallpanel', { base: '#e9cf9f' }, [6, 1]) }); ww2.position.set(Hh.x0, Hh.h / 2, Hh.z0 + 1); add(ww2);
  const ww3 = box(0.3, Hh.h - C.h, 8, '#f3ead9', { mat: texMat('wallpanel', { base: '#e9cf9f' }, [6, 1]) }); ww3.position.set(Hh.x0, C.h + (Hh.h - C.h) / 2, 0); add(ww3);
  const bcs = sign('BAGGAGE CLAIM', { w: 5, h: 0.9, bg: '#1d2b53', fg: '#ffd23f' }); bcs.position.set(Hh.x0 + 0.2, C.h + 0.7, 0); bcs.rotation.y = -Math.PI / 2; add(bcs);
  // east wall with three flap openings
  const ex = Hh.x1, oW = 1.7, oY0 = 0.42, oY1 = 1.62;
  const wallMetal = texMat('metal', { base: '#a9b3c4' }, [HD / 1.5, 1]);
  const eLow = box(0.4, oY0, HD, '#c9cfdb', { mat: wallMetal }); eLow.position.set(ex, oY0 / 2, hz); add(eLow);
  const eTop = box(0.4, Hh.h - oY1, HD, '#c9cfdb', { mat: texMat('wallpanel', { base: '#cfd5e0', ao: false }, [HD / 2.5, 1]) }); eTop.position.set(ex, oY1 + (Hh.h - oY1) / 2, hz); add(eTop);
  let zPrev = Hh.z0;
  for (const c of [...CAROUSELS, { z: Hh.z1 + oW / 2 }]) {
    const za = zPrev, zb = c.z - oW / 2;
    if (zb > za) { const seg = box(0.4, oY1 - oY0, zb - za, '#c9cfdb', { mat: wallMetal }); seg.position.set(ex, (oY0 + oY1) / 2, (za + zb) / 2); add(seg); }
    zPrev = c.z + oW / 2;
  }
  const band = box(0.1, 1.0, HD, '#7b3fb5'); band.position.set(ex - 0.25, 4.6, hz); add(band);
  const arm = sign('ARMAN INTERNATIONAL AIRPORT', { w: 16, h: 1.5, bg: '#1d2b53', fg: '#ffd23f', px: 2048, size: 0.6 }); arm.position.set(ex - 0.35, 5.9, 10); arm.rotation.y = -Math.PI / 2; add(arm);
  W.carousels = [];
  W.flaps = [];
  CAROUSELS.forEach((c, i) => {
    const k = carousel(c.x, c.z); add(k.group); W.carousels.push(k);
    const num = sign(String(i + 1), { w: 1.1, h: 1.1, bg: '#1d2b53', fg: '#ffd23f', size: 0.8 }); num.position.set(ex - 0.25, 2.5, c.z); num.rotation.y = -Math.PI / 2; add(num);
    const frame = box(0.5, 0.12, oW + 0.2, '#1d2b53'); frame.position.set(ex - 0.1, oY1 + 0.06, c.z); add(frame);
    const flaps = [];
    for (let j = 0; j < 7; j++) {
      const piv = new THREE.Group(); piv.position.set(ex - 0.12, oY1, c.z - oW / 2 + (j + 0.5) * oW / 7); add(piv);
      const f = box(0.03, oY1 - oY0 - 0.05, oW / 7 - 0.015, '#17181d'); f.position.y = -(oY1 - oY0) / 2; piv.add(f);
      flaps.push(piv);
    }
    W.flaps.push(flaps);
    // dark void behind the flaps
    const voidb = box(0.1, oY1 - oY0, oW, '#0d0e12', { cast: false }); voidb.position.set(ex + 0.25, (oY0 + oY1) / 2, c.z); voidb.visible = true; add(voidb);
    (W.voids = W.voids || []).push(voidb);
  });
  // info board + clock + pillars + benches
  W.boardTex = canvasTex(1024, 512, () => {});
  let boardKey = '';
  W.setBoard = (mins, mode = 'ok', extra = '') => {
    const bk = mins + mode + extra; if (bk === boardKey) return; boardKey = bk;
    const g = W.boardTex.userData.ctx, w = 1024, h = 512;
    g.fillStyle = '#101a33'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#1d2b53'; g.fillRect(0, 0, w, 110);
    g.fillStyle = '#ffd23f'; g.font = '900 64px Montserrat'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('ARMAN AIR  ·  BAGGAGE', 40, 58);
    g.fillStyle = '#ffffff'; g.font = '800 46px Montserrat'; g.fillText('FLIGHT 714  ·  HOUSTON', 40, 190);
    g.fillStyle = '#9fb3d9'; g.font = '700 38px Montserrat'; g.fillText('WAIT TIME', 40, 300);
    g.fillStyle = mode === 'ok' ? '#3ee07a' : '#ff5a4f'; g.font = '900 150px Montserrat'; g.fillText(mins, 40, 410);
    if (extra) { g.fillStyle = '#ffd23f'; g.font = '900 70px Montserrat'; g.textAlign = 'right'; g.fillText(extra, w - 40, 410); }
    g.strokeStyle = '#000'; g.lineWidth = 18; g.strokeRect(0, 0, w, h);
    W.boardTex.needsUpdate = true;
  };
  W.setBoard('8 MIN');
  const board = new THREE.Group();
  { const scr = mesh(new THREE.BoxGeometry(4, 2, 0.25), [toon('#20242e'), toon('#20242e'), toon('#20242e'), toon('#20242e'), new THREE.MeshBasicMaterial({ map: W.boardTex }), toon('#20242e')]); board.add(scr);
    for (const s of [-1, 1]) { const r = cyl(0.04, 0.04, 2.2, '#555', 6); r.position.set(s * 1.4, 2.1, 0); board.add(r); } }
  board.position.set(171.5, 3.9, 1.0); board.rotation.y = Math.PI / 2; add(board); W.board = board;
  W.clockTex = canvasTex(256, 256, () => {});
  let clockKey = -1;
  W.setClock = (minutes) => {
    const ck = Math.round(minutes * 4); if (ck === clockKey) return; clockKey = ck;
    const g = W.clockTex.userData.ctx; g.clearRect(0, 0, 256, 256);
    g.fillStyle = '#fbfbf2'; g.beginPath(); g.arc(128, 128, 122, 0, 7); g.fill();
    g.strokeStyle = '#d23b3b'; g.lineWidth = 14; g.stroke();
    g.strokeStyle = INK_HEX; g.lineWidth = 6;
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.beginPath(); g.moveTo(128 + Math.sin(a) * 92, 128 - Math.cos(a) * 92); g.lineTo(128 + Math.sin(a) * 108, 128 - Math.cos(a) * 108); g.stroke(); }
    const am = minutes / 60 * Math.PI * 2, ah = (minutes / 720 + 2 / 12) * Math.PI * 2;
    g.lineWidth = 10; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(ah) * 55, 128 - Math.cos(ah) * 55); g.stroke();
    g.lineWidth = 7; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.sin(am) * 85, 128 - Math.cos(am) * 85); g.stroke();
    g.fillStyle = INK_HEX; g.beginPath(); g.arc(128, 128, 10, 0, 7); g.fill();
    W.clockTex.needsUpdate = true;
  };
  W.setClock(10);
  const clock = mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.1, 40), [toon('#d23b3b'), new THREE.MeshBasicMaterial({ map: W.clockTex }), toon('#d23b3b')]);
  clock.rotation.set(0, 0, Math.PI / 2); clock.position.set(ex - 0.25, 3.6, 7); add(clock);
  W.clock = clock;
  for (const [x, z] of [[160, -3.5], [160, 8], [160, 17], [170, 27]]) { const p = cyl(0.45, 0.45, Hh.h, '#2bb3a3', 24); p.position.set(x, Hh.h / 2, z); add(p); }
  for (const [x, z] of [[158, 25], [164, 25]]) { const s = seatRow(4, '#7b3fb5'); s.position.set(x, 0, z); s.rotation.y = Math.PI; add(s); }
  add(plant(152, 28)); add(plant(186, 28.5)); add(plant(152, -4.8));

  // ---------------------------------------------------------------- backstage
  const B = BACK, bx = (B.x0 + B.x1) / 2, bz = (B.z0 + B.z1) / 2, BW = B.x1 - B.x0, BD = B.z1 - B.z0;
  const btex = tileTex('#9aa1ad', '#949ba8', '#7f8796', 1); btex.repeat.set(BW / 3, BD / 3);
  const bfloor = mesh(new THREE.PlaneGeometry(BW, BD, 8, 18), texMat('concrete', { base: '#8e949f' }, [BW / 4, BD / 4]), { cast: false }); bfloor.rotation.x = -Math.PI / 2; bfloor.position.set(bx, 0.003, bz); add(bfloor);
  for (const x of [200.4, 203.0]) { const l = box(0.15, 0.012, BD, '#ffd23f', { cast: false }); l.position.set(x, 0.008, bz); add(l); }
  const bceil = box(BW + 0.6, 0.3, BD + 0.6, '#c3c9d4'); bceil.position.set(bx, B.h + 0.15, bz); add(bceil); W.ceilings.push(bceil);
  for (let z = B.z0 + 3; z < B.z1; z += 5) { const lp = box(1.8, 0.06, 0.5, '#fff', { cast: false, mat: new THREE.MeshBasicMaterial({ color: '#fff6d8' }) }); lp.position.set(bx, B.h - 0.05, z); add(lp); W.ceilings.push(lp); }
  const be = box(0.3, B.h, BD, '#6f7d95', { mat: texMat('blocks', { base: '#7b88a2' }, [6, 2]) }); be.position.set(B.x1, B.h / 2, bz); add(be);
  const bn = box(BW, B.h, 0.3, '#6f7d95', { mat: texMat('blocks', { base: '#7b88a2' }, [6, 2]) }); bn.position.set(bx, B.h / 2, B.z0); add(bn);
  const bs = box(BW, B.h, 0.3, '#6f7d95', { mat: texMat('blocks', { base: '#7b88a2' }, [6, 2]) }); bs.position.set(bx, B.h / 2, B.z1); add(bs);
  const bstripe = box(0.06, 0.4, BD, '#ffd23f'); bstripe.position.set(B.x1 - 0.17, 1.2, bz); add(bstripe);
  const authTex = sign('STAFF ONLY', { w: 3, h: 0.6, bg: '#d23b3b', fg: '#ffffff' }); authTex.position.set(B.x1 - 0.2, 3.2, 7); authTex.rotation.y = -Math.PI / 2; add(authTex);
  W.feeds = [];
  CAROUSELS.forEach((c) => {
    const fx0 = B.x0, fx1 = 199.5, fl = fx1 - fx0;
    const frame = box(fl, 0.62, 1.4, '#8d97a8'); frame.position.set(fx0 + fl / 2, 0.31, c.z); add(frame);
    const ft = canvasTex(128, 64, (g, w, h) => { g.fillStyle = '#4a505c'; g.fillRect(0, 0, w, h); g.fillStyle = '#15171c'; g.fillRect(w * 0.86, 0, w * 0.14, h); }, { repeat: [fl / 0.6, 1] });
    const top = mesh(new THREE.PlaneGeometry(fl, 1.2), toon('#ffffff', { map: ft }), { cast: false }); top.rotation.x = -Math.PI / 2; top.position.set(fx0 + fl / 2, 0.625, c.z); add(top);
    for (const s of [-1, 1]) { const rl = box(fl, 0.14, 0.08, '#ffd23f'); rl.position.set(fx0 + fl / 2, 0.7, c.z + s * 0.68); add(rl); }
    W.feeds.push({ tex: ft, z: c.z });
    const cs = sign('CAROUSEL ' + (CAROUSELS.indexOf(c) + 1), { w: 3.2, h: 0.7, bg: '#ffd23f', fg: '#1d2b53' }); cs.position.set(B.x0 + 0.25, 2.7, c.z); cs.rotation.y = Math.PI / 2; add(cs);
  });
  // tug + carts
  W.tug = new THREE.Group();
  { const body = rbox(1.6, 0.8, 2.2, 0.12, '#ffd23f'); body.position.y = 0.7; W.tug.add(body);
    const seatb = rbox(0.7, 0.35, 0.6, 0.06, '#2b3f63'); seatb.position.set(0, 1.25, -0.25); W.tug.add(seatb); const sbk = rbox(0.7, 0.6, 0.12, 0.05, '#2b3f63'); sbk.position.set(0, 1.55, -0.6); W.tug.add(sbk); for (const s of [-1, 1]) for (const zz of [-0.85, 0.35]) { const post = cyl(0.04, 0.04, 1.2, '#444', 6); post.position.set(s * 0.72, 1.55, zz); W.tug.add(post); } const wheel = new THREE.Mesh(new THREE.TorusGeometry(0.18, 0.03, 8, 20), inkMat); wheel.position.set(0, 1.55, 0.35); wheel.rotation.x = -0.9; W.tug.add(wheel);
    const roof = box(1.6, 0.1, 1.5, '#ffd23f'); roof.position.set(0, 2.15, -0.25); W.tug.add(roof);
    const bcn = sph(0.12, '#ff7b1c'); bcn.position.set(0, 2.3, -0.25); W.tug.add(bcn); W.beacon = bcn;
    for (const [x, z] of [[-0.75, 0.7], [0.75, 0.7], [-0.75, -0.7], [0.75, -0.7]]) { const w = cyl(0.3, 0.3, 0.25, '#1d1d22', 16); w.rotation.z = Math.PI / 2; w.position.set(x, 0.3, z); W.tug.add(w); }
    const colors = ['#e2463c', '#2bb3a3', '#7b3fb5', '#f2a51a', '#3b6fc4', '#ff7eb6'];
    for (let k = 0; k < 2; k++) {
      const cart = new THREE.Group(); cart.position.z = -2.6 - k * 2.7;
      const bed = box(1.5, 0.12, 2.3, '#8d97a8'); bed.position.y = 0.55; cart.add(bed);
      for (const [x, z] of [[-0.6, 0.9], [0.6, 0.9], [-0.6, -0.9], [0.6, -0.9]]) { const w = cyl(0.2, 0.2, 0.15, '#1d1d22', 12); w.rotation.z = Math.PI / 2; w.position.set(x, 0.22, z); cart.add(w); }
      for (let j = 0; j < 5; j++) { const s = suitcase(colors[(j + k * 2) % colors.length], { w: 0.5, h: 0.62, d: 0.3 }); s.rotation.x = -Math.PI / 2; s.position.set((j % 2 ? 0.3 : -0.3), 0.92 + Math.floor(j / 2) * 0.32, (j % 3 - 1) * 0.65); cart.add(s); }
      W.tug.add(cart);
    }
  }
  W.tug.position.set(202, 0, 0); add(W.tug);

  // ---------------------------------------------------------------- office
  const O = OFFICE, ox = (O.x0 + O.x1) / 2, oz = (O.z0 + O.z1) / 2;
  const otex = tileTex('#b98552', '#a8743f', '#8c5d2e', 4); otex.repeat.set(5, 5);
  const ofl = mesh(new THREE.PlaneGeometry(10, 10, 5, 5), texMat('wood', { base: '#a96f3c', planks: 6 }, [3, 6]), { cast: false }); ofl.rotation.x = -Math.PI / 2; ofl.position.set(ox, 0.003, oz); add(ofl);
  const oceil = box(10.6, 0.25, 10.6, '#f4f2ee'); oceil.position.set(ox, O.h + 0.12, oz); add(oceil); W.ceilings.push(oceil);
  // north wall with window (x -77..-73, y 0.9..2.7)
  const wx0 = -77.5, wx1 = -72.5, wy0 = 0.9, wy1 = 2.75;
  const onA = box(wx0 - O.x0, O.h, 0.25, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); onA.position.set((O.x0 + wx0) / 2, O.h / 2, O.z0); add(onA);
  const onB = box(O.x1 - wx1, O.h, 0.25, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); onB.position.set((wx1 + O.x1) / 2, O.h / 2, O.z0); add(onB);
  const onC = box(wx1 - wx0, wy0, 0.25, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); onC.position.set(ox, wy0 / 2, O.z0); add(onC);
  const onD = box(wx1 - wx0, O.h - wy1, 0.25, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); onD.position.set(ox, wy1 + (O.h - wy1) / 2, O.z0); add(onD);
  const wf = box(wx1 - wx0 + 0.2, 0.12, 0.4, '#ffffff'); wf.position.set(ox, wy0, O.z0 + 0.1); add(wf);
  W.blinds = [];
  for (let y = wy0 + 0.12; y < wy1; y += 0.14) { const sl = box(wx1 - wx0, 0.02, 0.11, '#f7f3e6'); sl.position.set(ox, y, O.z0 + 0.08); sl.rotation.x = 0.55; add(sl); W.blinds.push(sl); }
  const ow = box(0.25, O.h, 10, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); ow.position.set(O.x0, O.h / 2, oz); add(ow);
  const oe = box(0.25, O.h, 10, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); oe.position.set(O.x1, O.h / 2, oz); add(oe);
  const os = box(10, O.h, 0.25, '#f1e4c8', { mat: texMat('wallpaper', { base: '#e6cf9c' }, [4, 1]) }); os.position.set(ox, O.h / 2, O.z1); add(os);
  for (const [w, x, z, ry] of [[10, ox, O.z0 + 0.14, 0], [10, O.x0 + 0.14, oz, Math.PI / 2], [10, O.x1 - 0.14, oz, -Math.PI / 2]]) {
    const pan = box(w, 1.0, 0.05, '#7a4b2a', { mat: texMat('wood', { base: '#7a4b2a', planks: 1, seed: 9 }, [6, 1]) }); pan.position.set(x, 0.5, z); pan.rotation.y = ry; add(pan);
  }
  // outside the office window: a little apron view
  const oview = new THREE.Mesh(new THREE.PlaneGeometry(20, 10), new THREE.MeshBasicMaterial({ map: canvasTex(512, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#5aa6ee'); gr.addColorStop(0.6, '#cfeeff'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#626b7b'; g.fillRect(0, h * 0.66, w, h); g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(w * 0.45, h * 0.56, 120, 16, 0, 0, 7); g.fill();
    g.fillStyle = '#e2463c'; g.beginPath(); g.moveTo(w * 0.62, h * 0.55); g.lineTo(w * 0.66, h * 0.38); g.lineTo(w * 0.68, h * 0.55); g.fill();
  }) }));
  oview.position.set(ox, 2, O.z0 - 3); oview.layers.set(1); add(oview);
  // desk
  const odesk = new THREE.Group();
  { const top = rbox(2.6, 0.1, 1.1, 0.03, '#8a5a32'); top.position.y = 0.8; odesk.add(top);
    const front = box(2.5, 0.72, 0.06, '#6e4524'); front.position.set(0, 0.4, 0.5); odesk.add(front);
    for (const s of [-1, 1]) { const ped = box(0.6, 0.75, 1.0, '#6e4524'); ped.position.set(s * 0.95, 0.375, 0); odesk.add(ped); }
    const np = sign('MANAGER', { w: 0.7, h: 0.16, bg: '#2a2733', fg: '#ffd23f', depth: 0.05 }); np.position.set(-0.3, 0.93, 0.4); np.rotation.x = -0.4; odesk.add(np);
    const mug = cyl(0.07, 0.06, 0.16, '#e2463c', 16); mug.position.set(-0.9, 0.93, 0.2); odesk.add(mug);
    const ph = rbox(0.3, 0.1, 0.22, 0.03, '#2a2733'); ph.position.set(-0.55, 0.9, -0.05); odesk.add(ph);
    const tray = new THREE.Group(); const tb = box(0.42, 0.05, 0.32, '#3b6fc4'); tray.add(tb);
    for (const [x, z, w, d] of [[0, -0.16, 0.42, 0.02], [0, 0.16, 0.42, 0.02], [-0.21, 0, 0.02, 0.32], [0.21, 0, 0.02, 0.32]]) { const e = box(w, 0.1, d, '#3b6fc4'); e.position.set(x, 0.05, z); tray.add(e); }
    const tl = sign('COMPLAINTS', { w: 0.42, h: 0.08, bg: '#ffffff', fg: '#d23b3b', depth: 0.02 }); tl.position.set(0, 0.07, 0.17); tray.add(tl);
    tray.position.set(0.72, 0.88, 0.12); odesk.add(tray); W.tray = tray;
    const stack = box(0.3, 1, 0.22, '#fdfcf6'); stack.position.set(0, 0.5, 0); const stackG = new THREE.Group(); stackG.add(stack); stackG.position.set(0.72, 0.9, 0.12); odesk.add(stackG); W.paperStack = stackG;
  }
  odesk.position.set(ox, 0, -1.2); add(odesk); W.desk = odesk;
  const chair = new THREE.Group();
  { const seat = rbox(0.7, 0.12, 0.6, 0.05, '#2a2733'); seat.position.y = 0.5; chair.add(seat);
    const back = rbox(0.7, 0.9, 0.12, 0.05, '#2a2733'); back.position.set(0, 1.0, -0.3); chair.add(back);
    const post = cyl(0.04, 0.04, 0.45, '#666', 8); post.position.y = 0.25; chair.add(post); }
  chair.position.set(ox, 0, -2.25); add(chair); W.chair = chair;
  const cab = box(0.7, 1.4, 0.6, '#8d97a8'); cab.position.set(O.x0 + 0.6, 0.7, -3.8); add(cab);
  for (let i = 0; i < 3; i++) { const d = box(0.5, 0.02, 0.02, '#333'); d.position.set(O.x0 + 0.6, 0.35 + i * 0.45, -3.49); add(d); }
  add(plant(O.x1 - 0.8, -4.0));
  const opost = mesh(new THREE.PlaneGeometry(1.2, 1.7), toon('#ffffff', { map: poster('FLY', 'since 1969', '#21b7e0', '#1f4fa8', 3) }), { cast: false }); opost.position.set(O.x1 - 0.14, 1.9, -1.5); opost.rotation.y = -Math.PI / 2; add(opost);
  const cert = mesh(new THREE.PlaneGeometry(0.9, 0.65), toon('#ffffff', { map: canvasTex(180, 130, (g, w, h) => { g.fillStyle = '#fff8e2'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c99a2e'; g.lineWidth = 10; g.strokeRect(0, 0, w, h); g.fillStyle = '#2a2733'; g.font = '800 15px Montserrat'; g.textAlign = 'center'; g.fillText('BEST AIRPORT', w / 2, 50); g.fillText('MANAGER', w / 2, 72); g.fillStyle = '#d23b3b'; g.beginPath(); g.arc(w / 2, 100, 12, 0, 7); g.fill(); }) }), { cast: false });
  cert.position.set(O.x0 + 0.14, 1.9, -1.0); cert.rotation.y = Math.PI / 2; add(cert);
  W.complaintBox = new THREE.Group();
  { const bx = box(0.6, 0.7, 0.45, '#d23b3b'); bx.position.y = 0.75; W.complaintBox.add(bx);
    const leg = cyl(0.05, 0.05, 0.4, '#555', 8); leg.position.y = 0.2; W.complaintBox.add(leg);
    const base = cyl(0.25, 0.25, 0.04, '#555', 16); base.position.y = 0.02; W.complaintBox.add(base);
    const slot = box(0.36, 0.03, 0.06, '#111'); slot.position.set(0, 1.1, 0); W.complaintBox.add(slot);
    const lab = sign('COMPLAINTS', { w: 0.56, h: 0.16, bg: '#ffffff', fg: '#d23b3b', depth: 0.02 }); lab.position.set(0, 0.85, 0.235); W.complaintBox.add(lab); }
  W.complaintBox.position.set(172.2, 0, 17.0); W.complaintBox.rotation.y = 0.6; W.complaintBox.visible = false; add(W.complaintBox);
  W.oclockTex = canvasTex(256, 256, () => {});
  for (const c of W.ceilings) c.castShadow = false;
  return W;
}

// belt UV scroll + flap sway helpers
export function animateWorld(W, t) {
  for (const k of W.carousels) k.btex.offset.x = -t * 0.9;
  for (const f of W.feeds) f.tex.offset.x = t * 0.9;
  if (W.beacon) W.beacon.material.emissive?.set?.(Math.sin(t * 12) > 0 ? '#ff7b1c' : '#000');
}
export { paper, suitcase };
