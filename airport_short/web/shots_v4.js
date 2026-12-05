// Director: cast, props and 23 shots timed to the voice-over (seconds = audio time).
import * as THREE from 'three';
import { suitcase, paper, stopwatch, clamp, lerp, ease, easeInOut, easeOut, easeIn, backOut, keys3, keys1, noise1, V3, lerpV } from './lib.js';
import { CORR, HALL, BACK, OFFICE, CAROUSELS, CAR_L, CAR_R } from './world.js';
import { Char } from './char2.js';

const PI = Math.PI;
const OX = (OFFICE.x0 + OFFICE.x1) / 2;

export function makeDirector({ scene, camera, W, env }) {
  // ------------------------------------------------------------ cast
  const mk = (o) => { const c = new Char(o); scene.add(c.root); c.root.visible = false; return c; };
  const C = {
    dave: mk({ name: 'dave', body: '#2bb3a3', hair: 'short', hairColor: '#6b4226', glasses: true, outfit: 'hoodie' }),
    rosa: mk({ name: 'rosa', body: '#ff7eb6', hair: 'bun', hairColor: '#c4562a' }),
    ken: mk({ name: 'ken', body: '#f2c14e', hair: 'short', hairColor: '#1d1a22', outfit: 'stripe', stripe: '#fff6d6' }),
    gus: mk({ name: 'gus', body: '#7b3fb5', hair: 'side', hairColor: '#a3a3ad', mustache: true, width: 1.1 }),
    tia: mk({ name: 'tia', body: '#e2463c', hair: 'cap', capColor: '#1f4fa8' }),
    omar: mk({ name: 'omar', body: '#3fa35b', hair: 'curly', hairColor: '#2a1d14' }),
    boss: mk({ name: 'boss', body: '#22305a', outfit: 'suit', tie: '#d62d3a', hair: 'side', hairColor: '#8f8f99', glasses: true, width: 1.08 }),
    asst: mk({ name: 'asst', body: '#8fbcff', outfit: 'shirt', tie: '#2e8b57', hair: 'short', hairColor: '#1d1a22' }),
  };
  const HANDLERS = [];
  for (let i = 0; i < 6; i++) HANDLERS.push(mk({ name: 'h' + i, body: '#ff7a1a', outfit: 'vest', hair: i % 2 ? 'cap' : 'beanie', capColor: i % 2 ? '#1d2b53' : '#1d2b53', earmuffs: i % 2 === 0 }));
  const ALL = [...Object.values(C), ...HANDLERS];

  // ------------------------------------------------------------ props
  const BAGC = ['#e2463c', '#2bb3a3', '#7b3fb5', '#f2a51a', '#3b6fc4', '#ff7eb6', '#3fa35b', '#2a2733', '#ff7a1a', '#21b7e0', '#d62d3a', '#f2c14e'];
  const beltBags = BAGC.map((c, i) => {
    const wrap = new THREE.Group(); const s = suitcase(c, { w: 0.5, h: 0.64 - (i % 3) * 0.06, d: 0.28 });
    s.rotation.x = -PI / 2; s.position.set(0, 0.14, 0.34); wrap.add(s); scene.add(wrap); wrap.visible = false; return wrap;
  });
  const rollBags = BAGC.slice(0, 8).map((c) => { const s = suitcase(c, { w: 0.42, h: 0.58, d: 0.24, pull: true }); scene.add(s); s.visible = false; return s; });
  const papers = []; for (let i = 0; i < 46; i++) { const p = paper(i); scene.add(p); p.visible = false; papers.push(p); }
  const sw = stopwatch(); scene.add(sw); sw.visible = false;
  const swBig = stopwatch(); swBig.scale.setScalar(1); scene.add(swBig); swBig.visible = false;
  const bubbleTex = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 512; const g = c.getContext('2d');
    g.fillStyle = '#fff'; g.strokeStyle = '#14111b'; g.lineWidth = 14;
    for (const [x, y, r] of [[256, 220, 170], [130, 250, 95], [380, 250, 95], [256, 330, 110]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
    g.beginPath(); g.arc(256, 220, 170, 0, 7); g.stroke();
    for (const [x, y, r] of [[120, 430, 34], [70, 488, 18]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.stroke(); }
    g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(256, 200, 82, 0, 7); g.fill(); g.lineWidth = 10; g.stroke();
    g.fillStyle = '#9aa3b5'; g.fillRect(222, 282, 68, 52); g.strokeRect(222, 282, 68, 52);
    g.strokeStyle = '#ffb400'; g.lineWidth = 12; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; g.beginPath(); g.moveTo(256 + Math.cos(a) * 105, 200 + Math.sin(a) * 105); g.lineTo(256 + Math.cos(a) * 140, 200 + Math.sin(a) * 140); g.stroke(); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const bubble = new THREE.Sprite(new THREE.SpriteMaterial({ map: bubbleTex, transparent: true, depthTest: false })); bubble.layers.set(1); bubble.renderOrder = 5; scene.add(bubble); bubble.visible = false;
  const cntCanvas = document.createElement('canvas'); cntCanvas.width = 512; cntCanvas.height = 192; const cntTex = new THREE.CanvasTexture(cntCanvas); cntTex.colorSpace = THREE.SRGBColorSpace;
  const counter = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.41), new THREE.MeshBasicMaterial({ map: cntTex })); counter.position.set(0, 1.55, 0.05); W.complaintBox.add(counter);
  const cntFrame = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.5, 0.06), new THREE.MeshBasicMaterial({ color: '#1b1b22' })); cntFrame.position.set(0, 1.55, 0.0); W.complaintBox.add(cntFrame);
  let cntKey = -1;
  const setCounter = (n) => { n = Math.round(n); if (n === cntKey) return; cntKey = n; const g = cntCanvas.getContext('2d');
    g.fillStyle = '#0e1530'; g.fillRect(0, 0, 512, 192); g.fillStyle = '#ffd23f'; g.font = '900 40px Montserrat'; g.textAlign = 'center'; g.fillText('COMPLAINTS TODAY', 256, 52);
    g.fillStyle = n < 50 ? '#3ee07a' : '#ff5a4f'; g.font = '900 104px Montserrat'; g.fillText(n.toLocaleString('en-US'), 256, 165); cntTex.needsUpdate = true; };
  setCounter(1284);
  const PROPS = [...beltBags, ...rollBags, ...papers, sw, swBig, bubble];

  // ------------------------------------------------------------ helpers
  const UP = new V3(0, 1, 0);
  function cam(p, l, fov = 55, { roll = 0, shake = 0, t = 0, up = null } = {}) {
    const sx = shake ? noise1(t * 1.7, 1) * shake : 0, sy = shake ? noise1(t * 1.9, 4) * shake : 0, sz = shake ? noise1(t * 1.5, 7) * shake : 0;
    camera.position.set(p[0] + sx, p[1] + sy, p[2] + sz);
    camera.up.copy(up ? new V3(...up) : UP);
    camera.lookAt(l[0] + sx * 0.5, l[1] + sy * 0.5, l[2] + sz * 0.5);
    if (roll) camera.rotateZ(roll);
    camera.fov = fov; camera.updateProjectionMatrix();
  }
  const STRIDE = 0.5;
  // walker along straight line from a to b between t0..t1 (pos clamps); returns pose base
  function walkAlong(t, a, b, t0, t1, opt = {}) {
    const k = clamp((t - t0) / (t1 - t0));
    const kk = opt.ease ? opt.ease(k) : k;
    const x = lerp(a[0], b[0], kk), z = lerp(a[1], b[1], kk);
    const dist = Math.hypot(b[0] - a[0], b[1] - a[1]) * kk;
    const moving = t > t0 && t < t1;
    const yaw = Math.atan2(b[0] - a[0], b[1] - a[1]);
    return { t, x, z, yaw: opt.yaw ?? yaw, walk: moving || opt.keepWalk ? dist * PI / (opt.stride || STRIDE) + (opt.ph0 || 0) : null, stride: opt.stride || STRIDE };
  }
  function show(...xs) { for (const x of xs) (x.root || x).visible = true; }
  // a rolling suitcase pulled behind a walker (right hand)
  function pullBag(bag, c, pose) {
    bag.visible = true;
    const yaw = pose.yaw || 0;
    const back = new V3(-0.25, 0, -0.74).applyAxisAngle(UP, yaw);
    bag.position.set(pose.x + back.x, 0, pose.z + back.z);
    bag.rotation.set(0, 0, 0); bag.rotation.order = 'YXZ'; bag.rotation.y = yaw; bag.rotation.x = 0.5;
    if (pose.walk != null) { bag.rotation.z = Math.sin(pose.walk) * 0.04; bag.position.y = Math.abs(Math.sin(pose.walk * 2)) * 0.008; }
    bag.updateMatrixWorld(true);
    pose.handsWorld = [null, bag.localToWorld(new V3(0, 1.0, 0.07))];
    return pose;
  }
  function onBelt(bag, k, s) {
    const car = W.carousels[k], { p, a } = car.pathAt(s);
    bag.visible = true;
    bag.position.set(car.group.position.x + p[0], 0.45, car.group.position.z + p[1]);
    bag.rotation.set(0, -a + PI / 2, 0);
  }
  // bag coming through the flap of carousel k: u in [0,1] chute travel, then belt
  const CHUTE = 2.9;
  function feedBag(bag, k, d) { // d = metres travelled since appearing behind the flap
    const car = W.carousels[k], cz = CAROUSELS[k].z, cx = CAROUSELS[k].x;
    const sEnter = CAR_L + PI * CAR_R / 2;
    if (d < CHUTE) {
      bag.visible = true;
      const x = HALL.x1 + 0.6 - d, y = 0.45 + clamp((x - (cx + CAR_L / 2 + CAR_R)) / 3.3) * 0.75;
      bag.position.set(x, y, cz); bag.rotation.set(0, -PI / 2, 0.2 * clamp((x - (cx + CAR_L / 2 + CAR_R)) * 2));
      return x;
    }
    onBelt(bag, k, sEnter + (d - CHUTE));
    return -1;
  }
  function flapsReact(k, bagX, t) {
    const fl = W.flaps[k];
    fl.forEach((f, j) => {
      let a = 0;
      if (bagX > HALL.x1 - 0.6 && bagX < HALL.x1 + 0.4) a = -0.9 * Math.sin(clamp((HALL.x1 + 0.4 - bagX) / 1.0) * PI) * (0.7 + 0.3 * Math.sin(j * 1.7));
      f.rotation.z = a + Math.sin(t * 3 + j) * 0.01;
    });
  }
  function rainPapers(t, t0, n, area, { y0 = 4, floor = 0.02, speed = 1.6, startIdx = 0, spread = 1.5, land = null } = {}) {
    for (let i = 0; i < n; i++) {
      const p = papers[startIdx + i]; if (!p) break;
      const r1 = Math.sin(i * 12.9898) * 43758.5453 % 1, r2 = Math.sin(i * 78.233) * 12345.678 % 1, r3 = Math.sin(i * 4.1) * 9876.54 % 1;
      const ts = t0 + Math.abs(r3) * spread;
      if (t < ts) { p.visible = false; continue; }
      const dt = t - ts;
      const x = area[0] + Math.abs(r1) * (area[1] - area[0]) + Math.sin(dt * 2.3 + i) * 0.25;
      const z = area[2] + Math.abs(r2) * (area[3] - area[2]) + Math.cos(dt * 1.9 + i) * 0.2;
      const fl = land ? land(x, z, i) : floor;
      let y = y0 + Math.abs(r1) * 1.2 - dt * speed;
      p.visible = true;
      if (y <= fl) { y = fl; p.position.set(x, y + 0.004 * (i % 7), z); p.rotation.set(-PI / 2, 0, i); }
      else { p.position.set(x, y, z); p.rotation.set(Math.sin(dt * 4 + i) * 0.9, dt * 2 + i, Math.cos(dt * 3.3 + i) * 0.7); }
    }
  }
  const focusOn = (c, r = 2.2, a = 0.75) => { const p = c.root.position; env.patch({ dof: { target: [p.x, p.y + 1.45 * c.root.scale.x, p.z], r, a } }); };
  const pop = (t, t0, d = 0.35) => (t < t0 ? 0.0001 : Math.max(0.0001, backOut((t - t0) / d)));


  // ------------------------------------------------------------ v4 helpers
  const talkAt = (t) => { const T = window.TALK || []; const tn = window.oldToNew ? window.oldToNew(t) : t; return T[Math.max(0, Math.min(T.length - 1, Math.floor(tn * 30)))] || 0; };
  const pulse = (t, t0, d = 0.35) => (t > t0 && t < t0 + d ? Math.sin((t - t0) / d * PI) : 0);
  const sm = (u) => u * u * (3 - 2 * u);
  // Catmull-Rom camera path through keys [{t, p, l, fov, up?}]
  function camPath(t, keys, opt = {}) {
    let i = 0; while (i < keys.length - 2 && t > keys[i + 1].t) i++;
    const k0 = keys[Math.max(0, i - 1)], k1 = keys[i], k2 = keys[Math.min(keys.length - 1, i + 1)], k3 = keys[Math.min(keys.length - 1, i + 2)];
    let u = clamp((t - k1.t) / Math.max(1e-6, k2.t - k1.t));
    if (i === 0 || i + 1 === keys.length - 1) u = sm(u);
    const cr = (a, b, c, d) => a.map((_, j) => 0.5 * (2 * b[j] + (-a[j] + c[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * u * u * u));
    const p = cr(k0.p, k1.p, k2.p, k3.p), l = cr(k0.l, k1.l, k2.l, k3.l);
    const fov = lerp(k1.fov ?? 55, k2.fov ?? 55, u);
    let up = null;
    if (k1.up || k2.up) { const a = k1.up || [0, 1, 0], b = k2.up || [0, 1, 0]; up = [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)]; }
    cam(p, l, fov, { t, shake: opt.shake ?? 0.008, up });
    return { p, l };
  }
  const ceilOff = () => { for (const c of W.ceilings) c.visible = false; };
  const HALL_ENV = { focus: [178, 0, 1], shadow: 20 };
  const shot = (t0, t1, name, fn, dissolve = false) => S.push({ t0, t1, name, fn, dissolve });
  const S = [];
  const crowdIdle = (c, t, x, z, yaw, extra = {}) => { show(c); c.pose({ t, x, z, yaw, ...extra }); };

  // 1 — hook: the endless corridor
  shot(0, 6.26, 'endless', (lt, t) => {
    env.set({ focus: [104, 0, 0], shadow: 18, fog: [40, 260], fogColor: '#efe7da' });
    const p = walkAlong(t, [98.5, -0.2], [108.9, -0.2], 0, 6.26);
    show(C.dave); C.dave.pose(pullBag(rollBags[0], C.dave, { ...p, expr: t < 3 ? 'determined' : 'bored' }));
    [[C.rosa, 78, 1.2], [C.ken, 58, -1.0], [C.gus, 36, 0.8], [C.tia, 18, -0.6]].forEach(([c, x0, z], i) => { show(c); const q = walkAlong(t, [x0, z], [x0 + 10, z], 0, 6.26, { ph0: i }); c.pose(pullBag(rollBags[i + 1], c, { ...q, expr: 'bored' })); });
    const k = easeInOut(clamp((lt - 1.6) / 4.3));
    cam([p.x + lerp(2.3, 5.4, k), lerp(1.15, 3.7, k), lerp(0.5, 0.0, k)], [p.x + lerp(0, -30, k), lerp(1.2, 1.0, k), lerp(-0.2, 0, k)], lerp(52, 62, k), { shake: 0.01, t });
    focusOn(C.dave, lerp(2.5, 9, k), lerp(0.7, 0.15, k));
  });

  // 2 — people land
  shot(6.26, 7.56, 'land', (lt, t) => {
    env.set({ focus: [6, 0, -28], shadow: 30, fog: [150, 1400], bloom: 0.4 });
    W.mainPlane.position.set(4, 3.35, lerp(-64, -26, easeOut(lt / 1.3)));
    const kc = easeInOut(lt / 1.3);
    cam([lerp(19, 17.5, kc), lerp(0.8, 1.3, kc), lerp(-6.5, -8.5, kc)], [4, lerp(3.4, 3.0, kc), lerp(-46, -28, kc)], 52, { t, shake: 0.02 });
  }, true);

  // 3+4 — one take: march to the belt, stand, "Where are our bags?", the boss, through the flap to the handlers,
  // ride a bag back through the flap, up to the 8 MIN board, down to the angry crowd
  const groupHall = [[C.dave, [174.6, -3.6], [178.2, -0.95]], [C.rosa, [173.6, -2.9], [179.3, -1.0]], [C.ken, [175.4, -4.4], [180.4, -0.95]], [C.gus, [174.3, -5.0], [181.5, -1.05]]];
  const take1 = [
    { t: 7.56, p: [172.2, 0.95, -5.4], l: [176.2, 1.0, -2.8], fov: 56 },
    { t: 9.1, p: [173.0, 1.25, -1.0], l: [178.6, 1.2, -1.6], fov: 54 },
    { t: 10.3, p: [176.9, 1.45, 1.4], l: [179.6, 1.25, -1.0], fov: 52 },
    { t: 11.3, p: [180.0, 1.5, 0.9], l: [181.4, 1.4, -1.1], fov: 48 },
    { t: 12.6, p: [177.9, 1.5, 0.9], l: [176.6, 1.35, -2.4], fov: 50 },
    { t: 13.6, p: [181.5, 1.3, 1.6], l: [188.5, 1.05, 2.0], fov: 52 },
    { t: 14.3, p: [186.2, 1.05, 2.0], l: [191.0, 1.0, 2.0], fov: 56 },
    { t: 14.9, p: [189.6, 1.15, 1.9], l: [194.0, 1.1, 2.6], fov: 58 },
    { t: 15.72, p: [192.6, 1.75, -1.1], l: [195.0, 1.2, 3.1], fov: 56 },
    { t: 16.5, p: [192.9, 1.25, 1.5], l: [189.0, 0.85, 2.0], fov: 54 },
    { t: 17.3, p: [189.4, 1.05, 2.0], l: [185.0, 0.7, 2.0], fov: 54 },
    { t: 18.2, p: [184.6, 1.3, 2.3], l: [179.0, 1.6, 1.6], fov: 54 },
    { t: 19.4, p: [179.6, 2.4, 1.1], l: [171.5, 3.8, 1.0], fov: 52 },
    { t: 20.4, p: [177.8, 1.75, 0.8], l: [172.8, 1.6, -0.4], fov: 52 },
    { t: 21.92, p: [176.6, 1.6, 0.5], l: [172.8, 1.4, -0.6], fov: 50 },
  ];
  shot(7.56, 21.92, 'take1', (lt, t) => {
    const cp = camPath(t, take1);
    if (W.voids) W.voids[0].visible = false;
    const inBack = cp.p[0] > 188.2;
    env.set({ ...HALL_ENV, focus: inBack ? [194, 0, 2] : [178, 0, 0], ...(inBack ? { tintS: [0.74, 0.86, 1.1], keyI: 1.0 } : {}), dof: { target: cp.l, r: 3.0, a: 0.55 } });
    W.setBoard('8 MIN', 'ok', t > 18.2 ? '✔ FAST' : '');
    // passengers: march, stop, stand, complain
    groupHall.forEach(([c, a, b], i) => {
      show(c);
      const p = walkAlong(t, a, b, 7.56, 9.4 + i * 0.12, { stride: 0.62, ph0: i * 1.3 });
      const stood = t > 9.6;
      let extra = { expr: t < 9.4 ? 'determined' : 'bored', lean: t < 9.4 ? 0.06 : 0 };
      if (stood) p.yaw = 0;
      if (c === C.gus && t > 10.2 && t < 11.5) extra = { expr: 'angry', action: 'up', talk: talkAt(t) * 1.2, jump: talkAt(t) * 0.05, take: pulse(t, 10.25, 0.4) };
      else if (t > 10.3 && t < 11.6 && stood) extra = { expr: 'angry', look: 0.5, take: pulse(t, 10.4, 0.35) };
      if (t > 19.6) extra = { expr: c === C.rosa ? 'sad' : 'angry', tears: c === C.rosa, action: c === C.gus ? 'up' : c === C.ken ? 'hips' : undefined, look: -0.7, yaw: -0.9 };
      c.pose({ ...p, ...extra, ...(t > 19.6 ? { yaw: -1.1 } : {}) });
      if (t < 9.6) pullBag(rollBags[i], c, p); else { rollBags[i].visible = true; rollBags[i].rotation.set(0, 0, 0); rollBags[i].position.set(b[0] - 0.35, 0, b[1] - 0.55); }
    });
    // the boss walks in for "the obvious thing", later stands under the board and gets buried in complaints
    show(C.boss);
    if (t < 19.4) {
      const bp = walkAlong(t, [174.0, -5.4], [176.4, -2.6], 11.3, 12.6);
      C.boss.pose({ ...bp, yaw: t > 12.6 ? 0.6 : bp.yaw, expr: 'smug', action: t > 12.4 && t < 13.4 ? 'point' : undefined, pitch: t > 12.6 && t < 13.2 ? Math.sin((t - 12.6) * 14) * 0.08 : 0 });
    } else {
      C.boss.pose({ t, x: 173.0, z: -0.6, yaw: PI / 2 - 0.2, expr: t < 20.2 ? 'happy' : 'shock', sweat: t > 20.3, action: t < 20.2 ? 'up' : 'shrug', pitch: t > 20.2 ? -0.25 : 0, take: pulse(t, 20.2, 0.4) });
      rainPapers(t, 19.6, 34, [171.0, 176.0, -2.4, 1.0], { y0: 4.2, speed: 1.9, spread: 2.0 });
    }
    // handlers pop in along the backstage feed belt
    HANDLERS.forEach((h, i) => {
      const tp = 14.2 + i * 0.16 + (i > 2 ? 0.45 : 0), x = 189.9 + i * 1.6;
      if (t < tp) return;
      show(h);
      const sc = pop(t, tp);
      h.pose({ t, x, z: 3.15, yaw: PI, scale: sc, expr: 'happy', action: 'carry', squash: sc > 1 ? (sc - 1) * 0.4 : 0, hands: [new V3(0.13, 0.12 + 0.2 * Math.max(0, Math.sin((t - tp) * 6)), 0.38), new V3(-0.13, 0.12 + 0.2 * Math.max(0, Math.sin((t - tp) * 6)), 0.38)] });
      const bag = beltBags[i]; bag.visible = true; bag.scale.setScalar(Math.min(1, sc));
      const ride = Math.max(0, t - tp - 0.5) * 1.7;
      bag.position.set(x - ride, 0.64, 2.0); bag.rotation.set(0, 0, 0);
      if (x - ride < 188.6) bag.visible = false;
    });
    // the hero bag: rides the feed belt, through the flap, onto the carousel
    let bx = 99;
    if (t > 15.4) { const d0 = (t - 15.4) * 2.4; const xb = 192.9 - d0; if (xb > HALL.x1 + 0.6) { beltBags[8].visible = true; beltBags[8].position.set(xb, 0.64, 2.0); beltBags[8].rotation.set(0, -PI / 2, 0); bx = xb; } else { const x = feedBag(beltBags[8], 0, HALL.x1 + 0.6 - xb); if (x > 0) bx = x; } }
    if (t > 16.9) { const x = feedBag(beltBags[9], 0, (t - 16.9) * 2.4); if (x > 0) bx = Math.min(bx, x); }
    // camera passing through the flap opens it
    const cx = cp.p[0];
    W.flaps[0].forEach((f, j) => { const near = Math.max(0, Math.min(1, 1.6 - Math.abs(cx - 188) / 2.2)), nb = (bx > 187.4 && bx < 188.6) ? 1 : 0; const jj = 0.75 + 0.25 * Math.sin(j * 1.7); f.rotation.z = near >= nb ? (cx < 188 ? 1 : -1) * near * 1.3 * jj : -nb * 0.9 * jj; });
    if (cx > 186.8 && cx < 189.2) W.flaps[0].forEach((f) => { f.visible = false; });
    if ((cx > 186.5 && cx < 189.5) || (t > 15.6 && t < 18.2)) env.patch({ dof: null });
    else if (t >= 18.2 && t < 19.75) env.patch({ dof: { target: [171.5, 3.8, 1.0], r: 4, a: 0.5 } });
  });

  // 5 — the boss grabs a stopwatch and tails the passengers; push into the stopwatch: 1 minute of walking
  shot(21.92, 27.42, 'tail', (lt, t) => {
    env.set({ focus: [125, 0, 0], shadow: 14 });
    [[C.rosa, 0, -0.2], [C.ken, 1.0, 0.5], [C.tia, 2.0, -0.6]].forEach(([c, dx, z], i) => { show(c); const p = walkAlong(t, [124.8 + dx, z], [132.8 + dx, z], 21.92, 27.42, { ph0: i }); c.pose(pullBag(rollBags[i + 1], c, { ...p, expr: 'bored' })); });
    show(C.boss, C.asst);
    const go = 23.0;
    const sneak = (x0, z, ph0, holdSW) => {
      const p = t < go ? { t, x: x0, z, yaw: PI / 2 - 0.3, lean: 0.12 } : { ...walkAlong(t, [x0, z], [x0 + 5.6, z + 0.9], go, 27.42, { stride: 0.42, ph0 }), lean: 0.32, lift: 1.5 };
      return { ...p, expr: holdSW ? (t < 25.3 ? 'smug' : 'determined') : 'worried', sweat: !holdSW, action: holdSW && t > 22.35 ? 'stopwatch' : undefined, take: holdSW ? pulse(t, 22.35, 0.35) : 0 };
    };
    const bp = sneak(121.6, -2.6, 0, true); C.boss.pose(bp);
    C.asst.pose(sneak(120.6, -2.0, 1.5, false));
    const hw = C.boss.handWorld(1);
    if (t > 22.35) { sw.visible = true; sw.position.copy(hw).add(new V3(0, 0.055, 0.02)); sw.scale.setScalar(t < 22.6 ? backOut((t - 22.35) / 0.25) : 1); sw.userData.set(clamp((t - 25.5) / 1.7) * 60); }
    const w = sm(clamp((t - 24.7) / 1.0));
    const followP = [bp.x + 1.9, 1.5, 1.7], followL = [bp.x + 0.5, 1.2, -1.6];
    const handP = [hw.x + 0.85, hw.y + 0.06, hw.z + 0.4], handL = [hw.x - 0.1, hw.y + 0.06, hw.z - 0.05];
    cam(lerpV(followP, handP, w), lerpV(followL, handL, w), lerp(54, 44, w), { t, shake: 0.008 });
    sw.lookAt(camera.position);
    if (w > 0.5) env.patch({ dof: { d: 0.9, r: 0.5, a: 1.0 } }); else focusOn(C.boss, 2.6, 0.6);
  }, true);

  // 6+7 — seven whole minutes at the empty belt -> push to the boss: crazy idea -> crane up to the map
  const line = [[C.dave, 176.6], [C.rosa, 177.7], [C.ken, 178.8], [C.gus, 180.0], [C.tia, 181.1], [C.omar, 182.2]];
  const take2 = [
    { t: 27.42, p: [174.6, 1.5, 0.7], l: [179.0, 1.15, -1.1], fov: 52 },
    { t: 29.9, p: [174.6, 1.5, 0.7], l: [179.0, 1.15, -1.1], fov: 52 },
    { t: 30.6, p: [182.3, 1.55, 0.55], l: [183.5, 1.5, -1.2], fov: 46 },
    { t: 31.7, p: [183.45, 1.58, 0.05], l: [183.5, 1.55, -1.25], fov: 40 },
    { t: 32.5, p: [182.5, 4.5, 0.6], l: [182.5, 0.8, -2.0], fov: 48 },
    { t: 33.3, p: [160.0, 40.0, -2.0], l: [156.0, 0.0, -2.0], fov: 50, up: [-1, 0, 0] },
    { t: 34.78, p: [12.0, 40.0, -2.0], l: [8.0, 0.0, -2.0], fov: 50, up: [-1, 0, 0] },
  ];
  shot(27.42, 34.78, 'take2', (lt, t) => {
    const cp = camPath(t, take2, { shake: t > 29.9 && t < 32 ? 0.006 : 0 });
    const aerial = cp.p[1] > 6.4;
    if (aerial) ceilOff();
    env.set({ ...HALL_ENV, focus: aerial ? [cp.p[0], 0, -6] : [180, 0, -1], shadow: aerial ? 60 : 16, lineW: aerial ? 1.3 : 2.0, fog: aerial ? [300, 1600] : [180, 1100], dof: aerial ? null : { target: t < 30.3 ? [177.7, 1.3, -1.0] : [183.5, 1.55, -1.2], r: t < 30.3 ? 3 : 1.2, a: 0.6 } });
    // time-lapse: camera locked, sun sweeps to sunset, people slowly give up
    const tl = clamp((t - 27.5) / 2.7);
    env.patch({ sunDir: [lerp(-14, 10, tl), lerp(13, 6, tl), lerp(-10, -16, tl)], sunColor: tl < 0.5 ? '#fff0d2' : (tl < 0.8 ? '#ffd29a' : '#ffb06a'), hemiSky: tl > 0.7 ? '#b39cff' : '#a49cff' });
    line.forEach(([c, x], i) => {
      show(c);
      const stage = tl < 0.3 ? 0 : tl < 0.62 ? 1 : 2;
      let pz = { t, x, z: -1.0, yaw: 0.05 * Math.sin(i), expr: c === C.rosa ? 'sad' : i % 2 ? 'bored' : 'sleepy', tears: c === C.rosa && stage > 0, tap: i === 3 && stage === 0, action: i === 2 ? 'cross' : i === 4 ? 'hips' : undefined, pitch: 0.12 + stage * 0.06 };
      const bag = rollBags[i % rollBags.length];
      if (stage >= 1 && (i === 0 || i === 2 || i === 4)) {
        bag.visible = true; bag.rotation.set(0, 0, 0); bag.position.set(x, 0, -1.25);
        pz = { ...pz, y: 0.12, sit: true, sitH: 0.55, feet: [new V3(0.14, -0.12, 0.42), new V3(-0.14, -0.12, 0.42)], action: undefined, hands: [new V3(0.2, 0.12, 0.3), new V3(-0.2, 0.12, 0.3)], expr: 'sleepy', noBlob: true };
      }
      c.pose(pz);
      if (stage === 2 && c === C.gus) { c.root.position.set(x + 0.2, 0.24, -2.4); c.root.rotation.set(-1.45, 0.3, 0); }
      if (stage === 2 && c === C.ken) c.pose({ ...pz, expr: 'sleepy', pitch: 0.5, roll: 0.3, noBlink: true });
    });
    show(C.boss);
    const e = t < 30.9 ? 'worried' : t < 31.5 ? 'shock' : 'smug';
    C.boss.pose({ t, x: 183.5, z: -1.25, yaw: 0, expr: e, action: 'stopwatch', sweat: t < 30.9, take: pulse(t, 30.9, 0.4), eyeX: t > 31.5 ? 0.5 : 0, jump: t > 30.9 && t < 31.2 ? Math.sin((t - 30.9) / 0.3 * PI) * 0.06 : 0, pitch: t > 31.5 ? 0.05 : 0 });
    const hw = C.boss.handWorld(1); sw.visible = true; sw.position.copy(hw).add(new V3(0, 0.055, 0.02)); sw.userData.set(60 + clamp((t - 27.6) / 2.4) * 360); sw.lookAt(camera.position);
    W.setClock(10 + clamp((t - 27.5) / 2.6) * 360);
    if (cp.p[1] > 2.6) sw.visible = false;
    if (t > 31.0 && t < 32.6) { bubble.visible = true; const hp = C.boss.root.position; const sc = backOut(clamp((t - 31.0) / 0.3)) * 0.4; bubble.scale.set(sc, sc, 1); bubble.position.set(hp.x + 0.27, 1.86 + Math.sin(t * 4) * 0.01, hp.z + 0.3); }
    if (aerial) {
      const k = sm(clamp((t - 33.2) / 1.5));
      W.gateMarker.visible = true; W.gateMarker.position.set(lerp(150, 6, k), 6.5 + Math.sin(k * PI) * 3, 0); W.gateMarker.rotation.set(0, 0, Math.sin(k * PI * 2) * 0.1);
      W.arrSign.visible = false;
    }
  });

  // 8 — every bag to the farthest carousel: aerial over the tug run
  shot(34.78, 37.34, 'tug', (lt, t) => {
    ceilOff();
    const k = easeInOut(lt / 2.56), z = lerp(-3, 20.8, k);
    env.set({ focus: [196, 0, z], shadow: 22, tintS: [0.76, 0.86, 1.1], keyI: 1.0, lineW: 1.6 });
    W.tug.position.set(201.6, 0, z); W.tug.rotation.y = 0;
    const d = HANDLERS[0]; show(d); d.pose({ t, x: 201.6, z: z - 0.3, y: 0.92, yaw: 0, sit: true, sitH: 0.5, noBlob: true, expr: 'happy', hands: [new V3(0.18, 0.4, 0.42), new V3(-0.18, 0.4, 0.42)] });
    HANDLERS.slice(1, 3).forEach((h, i) => { show(h); h.pose({ t, x: 197 - i * 3, z: 21.0 + i * 0.3, yaw: PI * 0.75, expr: 'happy', action: t > 36.6 ? 'up' : 'idle' }); });
    W.beacon.material.color.set(Math.sin(t * 14) > 0 ? '#ff9a3c' : '#a83c00');
    for (let i = 0; i < 4; i++) onBelt(beltBags[i], 2, i * 2.4 + lt * 0.9);
    cam([lerp(193.5, 192.0, k), lerp(16, 11, k), z - lerp(9, 5, k)], [200.4, 0.5, z + 1.5], 52, { t, shake: 0.006 });
  }, true);

  // 9 — "You want them to walk more?"
  shot(37.34, 40.40, 'team', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [175, 0, 19], dof: { target: [175.0, 1.45, 18.9], r: 2.2, a: 0.7 } });
    show(C.boss, C.asst);
    const asking = t > 38.7 && t < 40.0;
    C.asst.pose({ t, x: 175.9, z: 18.4, yaw: -2.2, expr: asking ? 'worried' : 'shock', sweat: true, take: pulse(t, 37.4, 0.4), talk: asking ? talkAt(t) * 1.2 : 0, action: asking ? 'shrug' : undefined });
    C.boss.pose({ t, x: 174.2, z: 19.1, yaw: 2.3, expr: t < 39.9 ? 'smug' : 'happy', action: 'hips', pitch: t > 39.95 ? Math.sin((t - 39.95) * 14) * 0.08 : 0 });
    const k = easeInOut(lt / 3.06);
    cam([lerp(175.9, 175.5, k), lerp(1.6, 1.55, k), lerp(13.0, 14.2, k)], [175.05, 1.35, 18.75], lerp(52, 48, k), { t });
  }, true);

  // 10 — the long walk, ONE continuous follow from the far arrival gate to carousel 3 (timer counts to 6:00)
  const W6 = [[6, 0.4], [148, 0.4], [158, 5.5], [168.5, 14.5], [174.0, 18.6]];
  const W6len = []; { let L = 0; W6len.push(0); for (let i = 1; i < W6.length; i++) { L += Math.hypot(W6[i][0] - W6[i - 1][0], W6[i][1] - W6[i - 1][1]); W6len.push(L); } }
  const onW6 = (d) => { d = clamp(d, 0, W6len[W6len.length - 1]); let i = 0; while (i < W6len.length - 2 && d > W6len[i + 1]) i++; const k = (d - W6len[i]) / (W6len[i + 1] - W6len[i]); const a = W6[i], b = W6[i + 1]; const dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz); return { x: a[0] + dx * k, z: a[1] + dz * k, dx: dx / l, dz: dz / l }; };
  const timerCanvas = document.createElement('canvas'); timerCanvas.width = 512; timerCanvas.height = 256; const timerTex = new THREE.CanvasTexture(timerCanvas); timerTex.colorSpace = THREE.SRGBColorSpace;
  const timer = new THREE.Sprite(new THREE.SpriteMaterial({ map: timerTex, transparent: true, depthTest: false })); timer.layers.set(1); timer.renderOrder = 6; scene.add(timer); timer.visible = false; PROPS.push(timer);
  let timerKey = -1;
  const setTimer = (sec) => { const k = Math.floor(sec); if (k === timerKey) return; timerKey = k; const g = timerCanvas.getContext('2d'); g.clearRect(0, 0, 512, 256);
    g.fillStyle = '#ffffff'; g.strokeStyle = '#14111b'; g.lineWidth = 16; g.beginPath(); g.roundRect(20, 30, 472, 196, 60); g.fill(); g.stroke();
    g.fillStyle = '#e2463c'; g.beginPath(); g.arc(100, 128, 52, 0, 7); g.fill(); g.strokeStyle = '#fff'; g.lineWidth = 10; g.beginPath(); g.moveTo(100, 128); g.lineTo(100, 92); g.moveTo(100, 128); g.lineTo(126, 128); g.stroke();
    g.fillStyle = '#14111b'; g.font = '900 120px Montserrat'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(`${Math.floor(k / 60)}:${String(k % 60).padStart(2, '0')}`, 175, 134); timerTex.needsUpdate = true; };
  const takeStart = 44.0;
  shot(40.40, takeStart, 'walk6', (lt, t) => {
    const u = clamp((t - 40.4) / (takeStart - 40.4 - 0.05));
    const total = W6len[W6len.length - 1], d = total * (u < 0.1 ? 5 * u * u : u > 0.9 ? 1 - 5 * (1 - u) * (1 - u) : u * 1.0 - 0.05 + 0.05 * 1) ;
    const dd = clamp(total * (0.5 - 0.5 * Math.cos(Math.PI * u)) * 0.35 + total * u * 0.65, 0, total);
    const grp = [[C.dave, 0, 0.0], [C.rosa, 1.1, 0.7], [C.ken, 2.2, -0.6]];
    let lead;
    grp.forEach(([c, back, side], i) => {
      show(c);
      const q = onW6(dd - back);
      const yaw = Math.atan2(q.dx, q.dz);
      const pz = { t, x: q.x + q.dz * side, z: q.z - q.dx * side, yaw, walk: t * PI * 2 * 2.3 + i * 1.7, stride: 0.6, expr: u < 0.5 ? 'determined' : 'bored', lean: 0.1 };
      c.pose(pullBag(rollBags[i], c, pz));
      if (!i) lead = q;
    });
    // aerial follow with screen-up along the walking direction, then land at carousel 3
    const tgt = [lead.x, 0, lead.z];
    const air = [tgt[0] - lead.dx * 6, 17, tgt[2] - lead.dz * 6], airL = [tgt[0] + lead.dx * 3, 0, tgt[2] + lead.dz * 3];
    const land = sm(clamp((t - (takeStart - 1.2)) / 1.2));
    const groundP = [179.6, 0.85, 21.6], groundL = [176.2, 1.15, 18.2];
    const pp = lerpV(air, groundP, land), ll = lerpV(lerpV(airL, [lead.x, 1.1, lead.z], sm(clamp(land * 1.6))), groundL, sm(clamp((land - 0.65) / 0.35)));
    const up = lerpV([lead.dx, 0.25, lead.dz], [0, 1, 0], land);
    cam(pp, ll, lerp(55, 52, land), { t, up, shake: 0 });
    if (pp[1] > 6.4) ceilOff();
    env.set({ focus: [tgt[0], 0, tgt[2]], shadow: 26, lineW: lerp(1.5, 2.0, land), tintH: [1.06, 1.0, 0.92] });
    if (t < 41.2) { W.gateMarker.visible = true; W.gateMarker.position.set(6, 6.5, 0); }
    timer.visible = land < 0.8; timer.position.set(lead.x, 3.4, lead.z); timer.scale.set(3.2, 1.6, 1); setTimer(u * 360);
    for (let i = 0; i < 7; i++) onBelt(beltBags[i], 2, i * 1.55 + (t - 40.4) * 0.9 + 0.2);
  }, true);

  // 11 — bags already rolling out at carousel 3 -> complaints ~0 -> the boss laughs
  const take3 = [
    { t: takeStart, p: [179.6, 0.85, 21.6], l: [176.2, 1.15, 18.2], fov: 52 },
    { t: 45.4, p: [179.0, 0.95, 21.3], l: [176.8, 1.15, 18.2], fov: 52 },
    { t: 46.6, p: [175.6, 1.5, 20.4], l: [173.0, 1.3, 17.5], fov: 52 },
    { t: 49.84, p: [173.75, 1.58, 19.0], l: [173.0, 1.55, 17.6], fov: 44 },
  ];
  shot(takeStart, 49.84, 'take3', (lt, t) => {
    const cp = camPath(t, take3);
    env.set({ ...HALL_ENV, focus: [176, 0, 19], shadow: 14, bloom: 0.42, tintH: [1.07, 1.0, 0.9], dof: { target: t < 45.6 ? [177, 1.2, 19] : [173.0, 1.5, 17.6], r: 2.8, a: 0.55 } });
    for (let i = 0; i < 7; i++) onBelt(beltBags[i], 2, i * 1.55 + (t - 40.4) * 0.9 + 0.2);
    [[C.dave, 177.2, 'happy'], [C.rosa, 178.3, 'laugh'], [C.ken, 176.0, 'happy']].forEach(([c, x, e], i) => {
      show(c);
      const p = walkAlong(t, [174.0 - i * 0.9, 18.6 + (i === 1 ? 0.5 : i === 2 ? -0.4 : 0)], [x, 19.15 + i * 0.1], takeStart, takeStart + 0.9 + i * 0.12, { ease: easeOut });
      c.pose({ ...p, expr: e, action: t > 43.8 && i === 0 ? 'point' : t > 44.4 && i === 1 ? 'up' : undefined, yaw: t > 43.75 ? 0 : p.yaw });
    });
    // complaint box (empty) + the boss laughing
    show(C.boss);
    const laugh = t > 47.3;
    C.boss.pose({ t, x: 173.0, z: 17.6, yaw: 0.35, expr: laugh ? 'laugh' : t > 45.7 ? 'happy' : 'smug', action: laugh ? 'behindHead' : 'hips', tilt: laugh ? Math.sin(t * 22) * 0.05 : 0, roll: laugh ? Math.sin(t * 22) * 0.06 : 0, jump: laugh ? Math.abs(Math.sin(t * 11)) * 0.03 : 0, pitch: laugh ? -0.18 : 0 });
    W.complaintBox.visible = true;
    setCounter(t < 45.6 ? 1284 : lerp(1284, 3, sm(clamp((t - 45.6) / 1.4))));
    const p = papers[0]; p.visible = t > 45.7; const dt = t - 45.7;
    p.position.set(172.4 + Math.sin(dt * 2.5) * 0.3, Math.max(0.02, 2.4 - dt * 0.8), 17.0); p.rotation.set(dt > 2.9 ? -PI / 2 : Math.sin(dt * 3) * 0.8, dt, 0.4);
  });

  // 12 — the bags never got faster -> people hate standing still (spotlight on Dave)
  shot(49.84, 54.36, 'still', (lt, t) => {
    const s0 = 1.0 + lt * 0.9;
    onBelt(beltBags[1], 0, s0); onBelt(beltBags[6], 0, s0 - 1.6); onBelt(beltBags[9], 0, s0 + 2.2);
    const b = beltBags[1].position;
    const w = sm(clamp((t - 51.5) / 1.2));
    const a = lerp(-0.9, -0.2, clamp(lt / 1.8));
    const bagP = [b.x + Math.sin(a) * 1.4 - 0.4, 0.95, b.z - Math.cos(a) * 1.4], bagL = [b.x, 0.62, b.z];
    const orb = lerp(-0.6, 0.5, clamp((t - 51.6) / 2.76));
    const daveP = [178.8 + Math.sin(orb) * 2.6, lerp(1.55, 1.35, clamp((t - 51.6) / 2.7)), -1.0 + Math.cos(orb) * 2.6], daveL = [178.8, 1.15, -1.0];
    cam(lerpV(bagP, daveP, w), lerpV(bagL, daveL, w), lerp(48, 46, w), { t, shake: 0.005 });
    env.set({ ...HALL_ENV, focus: [179, 0, -1], sunI: lerp(3.3, 0.7, w), hemiI: lerp(0.78, 0.5, w), keyI: lerp(0.85, 0.3, w), exposure: lerp(1.0, 0.95, w), sat: lerp(1.2, 0.75, w), vignette: lerp(0.45, 0.85, w),
      spot: { i: 30 * w, p: [178.8, 6.8, -1.0], l: [178.8, 0, -1.0], a: 0.3 }, dof: w < 0.5 ? { d: 1.45, r: 1.2, a: 0.8 } : { target: [178.8, 1.45, -1.0], r: 1.8, a: 0.8 } });
    show(C.dave);
    const slump = clamp((t - 53.3) / 0.6);
    C.dave.pose({ t, x: 178.8, z: -1.0, yaw: 0, expr: t < 53.2 ? 'bored' : 'sad', tap: t < 53.2, pitch: lerp(0.05, 0.3, slump), lean: slump * 0.08 });
    rollBags[0].visible = true; rollBags[0].position.set(178.35, 0, -1.55); rollBags[0].rotation.set(0, 0, 0);
  }, true);

  // 13 — it just hid it inside a very long hallway
  shot(54.36, 59.6, 'hallway', (lt, t) => {
    env.set({ focus: [lerp(44, 66, clamp(lt / 5.2)), 0, 0], shadow: 22, fog: [30, 230], fogColor: '#f2ead9', bloom: 0.45, tintH: [1.08, 1.0, 0.9], fade: t > 59.2 ? clamp((t - 59.2) / 0.4) : 0 });
    const p = walkAlong(t, [42, -0.3], [51.0, -0.3], 54.36, 59.6, { stride: 0.55 });
    show(C.dave); C.dave.pose(pullBag(rollBags[0], C.dave, { ...p, expr: 'happy' }));
    [[C.rosa, 47, 1.0], [C.ken, 52, -1.2], [C.gus, 58, 0.8], [C.tia, 66, -0.4], [C.omar, 75, 1.2]].forEach(([c, x0, z], i) => { show(c); const q = walkAlong(t, [x0, z], [x0 + 9, z], 54.36, 59.6, { ph0: i }); c.pose(pullBag(rollBags[i + 1], c, { ...q, expr: 'neutral' })); });
    const k1 = easeInOut(clamp(lt / 2.4)), k2 = easeInOut(clamp((lt - 2.2) / 3.0));
    const camX = lerp(p.x - 2.6, 39.5, k1) + k2 * 6.0;
    cam([camX, lerp(1.2, 2.1, k1) + k2 * 0.4, lerp(-0.6, 0, k1)], [camX + 30, lerp(1.3, 1.9, k1), 0], lerp(52, 46, k2), { t, shake: 0.008 });
    focusOn(C.dave, lerp(3, 12, k1), lerp(0.7, 0.2, k1));
  }, true);

  const duration = 59.6;
  function resetWorld() {
    for (const c of ALL) c.root.visible = false;
    for (const p of PROPS) { p.visible = false; p.scale.setScalar(1); }
    for (const c of W.ceilings) c.visible = true;
    W.gateMarker.visible = false; W.arrSign.visible = true;
    W.mainPlane.position.set(4, 3.35, -26); W.mainPlane.rotation.y = 0;
    W.paperStack.visible = true; W.paperStack.scale.y = 1; W.chair.rotation.x = 0;
    W.tug.position.set(201.6, 0, 26);
    W.complaintBox.visible = false;
    W.setBoard('8 MIN', 'ok', '');
    for (const f of W.flaps.flat()) { f.rotation.z = 0; f.visible = true; }
  }
  const index = (t) => { let i = S.findIndex((x) => t >= x.t0 && t < x.t1); return i < 0 ? S.length - 1 : i; };
  return {
    duration, shots: S, index,
    update(t, idx) {
      resetWorld();
      const s = S[idx ?? index(t)];
      s.fn(t - s.t0, t, s);
    },
  };
}
