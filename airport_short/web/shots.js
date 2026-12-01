// Director: cast, props and 23 shots timed to the voice-over (seconds = audio time).
import * as THREE from 'three';
import { suitcase, paper, stopwatch, clamp, lerp, ease, easeInOut, easeOut, easeIn, backOut, keys3, keys1, noise1, V3 } from './lib.js';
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
  const PROPS = [...beltBags, ...rollBags, ...papers, sw, swBig];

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
    pose.hands = [null, new V3(-0.25, 0.13, -0.3)];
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

  // ------------------------------------------------------------ shots
  const S = [];
  const shot = (t0, t1, name, fn) => S.push({ t0, t1, name, fn });
  const HALL_ENV = { focus: [176, 0, 2], shadow: 22 };
  const C1 = CAROUSELS[0], C3 = CAROUSELS[2];

  // A: hook — angry crowd at an empty carousel, complaints raining down
  shot(0, 3.55, 'hook', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [179, 0, 0], bloom: 0.3, dof: { target: [179, 1.2, -1.1], r: 3.5, a: 0.5 } });
    const crowd = [[C.dave, 178.6, -0.95, 'angry', 0, { talk: 0.5 + 0.5 * Math.sin(t * 17) }], [C.rosa, 177.4, -1.15, 'angry', 0.15, { action: 'hips' }],
      [C.gus, 180.0, -1.1, 'bored', -0.1, { action: 'cross' }], [C.ken, 181.2, -1.0, 'worried', -0.2, { action: 'phone' }],
      [C.tia, 176.2, -1.6, 'angry', 0.25, { action: 'up' }], [C.omar, 182.4, -1.5, 'bored', -0.3, { tap: true }]];
    for (const [c, x, z, e, yaw, extra] of crowd) { show(c); c.pose({ t, x, z, yaw, expr: e, look: Math.sin(t * 0.7 + x) * 0.1, ...extra }); }
    rainPapers(t, -0.6, 30, [175.5, 183, -2.2, 0.2], { y0: 4.5, speed: 1.4, spread: 3.2, land: (x, z) => (z > -0.35 ? 0.47 : 0.01) });
    const k = easeOut(lt / 3.55);
    cam([lerp(179.5, 179.2, k), lerp(1.4, 1.18, k), lerp(2.7, 1.55, k)], [lerp(179.3, 179.1, k), lerp(0.8, 1.0, k), -1.2], lerp(62, 56, k), { shake: 0.02, t, roll: lerp(-0.06, 0.0, k) });
  });

  // B: one passenger in the endless corridor — reveal six-times-farther
  shot(3.55, 6.95, 'endless', (lt, t) => {
    env.set({ focus: [104, 0, 0], shadow: 18, exposure: 1.02, fog: [40, 260], fogColor: '#efe7da' });
    const p = walkAlong(t, [100.5, -0.2], [106.4, -0.2], 3.55, 6.95);
    show(C.dave); C.dave.pose(pullBag(rollBags[0], C.dave, { ...p, expr: 'determined' }));
    // far walkers
    const others = [[C.rosa, 80, 1.2], [C.ken, 60, -1.0], [C.gus, 38, 0.8], [C.tia, 20, -0.6]];
    others.forEach(([c, x0, z], i) => { show(c); const q = walkAlong(t, [x0, z], [x0 + 6.2, z], 3.55, 6.95); c.pose(pullBag(rollBags[i + 1], c, { ...q, expr: 'bored' })); });
    const k = easeInOut(clamp((lt - 0.7) / 2.5));
    const dx = p.x;
    cam([dx + lerp(2.3, 5.2, k), lerp(1.15, 3.7, k), lerp(0.5, 0.0, k)], [dx + lerp(0, -30, k), lerp(1.2, 1.0, k), lerp(-0.2, 0, k)], lerp(52, 62, k), { shake: 0.012, t });
    focusOn(C.dave, lerp(2.5, 8, k), lerp(0.75, 0.25, k));
  });

  // C1: plane rolls in to the gate
  shot(6.95, 8.5, 'land', (lt, t) => {
    env.set({ focus: [6, 0, -24], shadow: 30, exposure: 1.04, fog: [150, 1400], bloom: 0.4 });
    const k = easeOut(lt / 1.4);
    W.mainPlane.position.set(4, 3.35, lerp(-64, -26, k));
    W.mainPlane.rotation.y = 0;
    const kc = easeInOut(lt / 1.55);
    cam([lerp(19, 17.5, kc), lerp(0.8, 1.3, kc), lerp(-6.5, -8.5, kc)], [4, lerp(3.4, 3.0, kc), lerp(-46, -28, kc)], 52, { shake: 0.03 * (1 - k), t });
  });

  // C2: march to baggage claim
  shot(8.5, 10.0, 'march', (lt, t) => {
    env.set({ focus: [142, 0, 0], shadow: 14, exposure: 1.03 });
    const grp = [[C.dave, 0, 0.0], [C.rosa, -0.9, 0.8], [C.ken, -1.8, -0.5], [C.gus, -2.7, 0.6]];
    let lead;
    grp.forEach(([c, dx, z], i) => {
      show(c);
      const p = walkAlong(t, [137.5 + dx, z], [143.5 + dx, z], 8.5, 10.0, { stride: 0.7, ph0: i * 1.3 });
      c.pose(pullBag(rollBags[i], c, { ...p, expr: 'determined', lean: 0.08 }));
      if (!i) lead = p;
    });
    const k = lt / 1.5;
    cam([lead.x + 3.3, 0.5, -0.9], [lead.x - 0.4, 1.25, 0.25], 56, { shake: 0.015, t, roll: 0.035 });
    focusOn(C.dave, 2.4, 0.7);
  });

  // C3: ...and then just stand there (overhead, roof off)
  shot(10.0, 11.65, 'stand', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [180, 0, 1], exposure: 1.0, sat: 1.05 });
    for (const c of W.ceilings) c.visible = false;
    const ppl = [[C.dave, 178.3, -0.9], [C.rosa, 179.3, -1.0], [C.ken, 180.3, -0.95], [C.gus, 181.4, -1.0]];
    ppl.forEach(([c, x, z], i) => { show(c); c.pose({ t, x, z, yaw: 0, expr: 'bored', noBlink: false }); rollBags[i].visible = true; rollBags[i].position.set(x - 0.35, 0, z - 0.45); rollBags[i].rotation.set(0, 0, 0); });
    const k = easeInOut(lt / 1.65);
    cam([180, lerp(10.2, 11.6, k), lerp(-6.2, -7.0, k)], [180, 0, 1.6], 46, { t });
  });

  // D1: the boss's obvious fix
  shot(11.65, 13.45, 'boss', (lt, t) => {
    env.set({ focus: [OX, 0, -1], shadow: 7, exposure: 1.0, tintH: [1.08, 1.0, 0.9], tintS: [0.92, 0.86, 1.12], keyI: 1.0 });
    show(C.boss);
    const nod = lt > 0.9 ? Math.sin((lt - 0.9) * 9) * 0.08 * clamp(1.6 - lt + 0.9) : 0;
    C.boss.pose({ t, x: OX, z: -2.3, yaw: 0, sit: true, sitH: 0.56, expr: lt < 1.0 ? 'smug' : 'happy', action: lt < 1.0 ? 'desk' : 'point', pitch: nod, hands: lt < 1.0 ? [new V3(0.24, 0.24, 0.55), new V3(-0.24, 0.24, 0.55)] : [new V3(0.24, 0.24, 0.55), new V3(-0.18, 0.78, 0.38)] });
    W.paperStack.scale.y = 0.35;
    const k = easeOut(lt / 1.8);
    cam([lerp(OX + 0.45, OX + 0.12, k), lerp(1.2, 1.4, k), lerp(1.3, -0.05, k)], [OX, 1.36, -2.25], lerp(54, 48, k), { t, shake: 0.006 });
    env.patch({ dof: { target: [OX, 1.45, -2.3], r: 1.6, a: 0.8 } });
  });

  // D2: handlers pop in and throw bags onto the feed belt
  shot(13.45, 15.35, 'handlers', (lt, t) => {
    env.set({ focus: [194, 0, 2], shadow: 12, exposure: 1.05, tintS: [0.8, 0.95, 1.12], tintH: [1.05, 1.02, 0.95], keyI: 1.0, hemiI: 1.8 });
    HANDLERS.forEach((h, i) => {
      show(h);
      const tp = 13.5 + i * 0.17, x = 198.6 - i * 1.75;
      const sc = pop(t, tp);
      const thr = clamp((t - tp - 0.35) / 0.45);
      const handsY = lerp(0.12, 0.6, Math.sin(thr * PI));
      h.pose({ t, x, z: 3.15, yaw: PI, scale: sc, expr: thr > 0 && thr < 1 ? 'determined' : 'happy', action: 'carry', hands: [new V3(0.13, handsY, 0.36 + thr * 0.2), new V3(-0.13, handsY, 0.36 + thr * 0.2)], squash: sc > 1 ? (sc - 1) * 0.4 : 0 });
      const bag = beltBags[i];
      bag.visible = sc > 0.2;
      // bag held then tossed onto the belt, then rides toward the wall (-x)
      if (thr <= 0) { bag.position.set(x, 0.72 * sc, 2.5); bag.rotation.set(0.15, 0, 0); bag.scale.setScalar(sc); }
      else {
        const fx = x - Math.max(0, t - tp - 0.8) * 1.6;
        const arc = Math.sin(clamp(thr) * PI) * 0.6;
        bag.position.set(fx, lerp(0.72, 0.64, thr) + arc, lerp(2.5, 1.75, thr)); bag.rotation.set(lerp(0.3, 0, thr), 0, 0); bag.scale.setScalar(1);
      }
    });
    const k = easeInOut(lt / 1.9);
    cam([lerp(198.0, 190.8, k), lerp(2.0, 2.15, k), -1.9], [lerp(197.0, 191.8, k), 1.15, 3.1], 54, { t, shake: 0.012 });
    env.patch({ dof: { target: [lerp(197.0, 191.8, k), 1.3, 3.1], r: 3.0, a: 0.6 } });
  });

  // E1: bags punch through the flap onto the belt
  shot(15.35, 17.4, 'flap', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [184, 0, 2], shadow: 10, exposure: 1.06, keyI: 1.4, keyFrom: [-0.4, 0.7, 0.6], dof: { target: [187.0, 1.0, 2.0], r: 3.0, a: 0.6 } });
    let bx = 99;
    [0, 1, 2].forEach((i) => { const d = (lt - 0.15 - i * 0.75) * 1.7; if (d > 0) { const x = feedBag(beltBags[i + 3], 0, d); if (x > 0) bx = Math.min(bx, x); } });
    flapsReact(0, bx, t);
    const k = easeInOut(lt / 2.05);
    cam([lerp(182.6, 183.8, k), lerp(1.55, 1.3, k), lerp(4.8, 3.9, k)], [186.6, 0.85, 2.0], lerp(52, 46, k), { t, shake: 0.008 });
  });

  // E2: the board — 8 MIN
  shot(17.4, 19.4, 'board', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [166, 0, 1], exposure: 1.02, bloom: 0.45 });
    W.setBoard('8 MIN', 'ok', '✔ FAST');
    show(C.boss, C.asst);
    C.boss.pose({ t, x: 164.2, z: 1.7, yaw: -PI / 2 + 0.4, expr: 'happy', action: 'up' });
    C.asst.pose({ t, x: 164.0, z: -0.5, yaw: -PI / 2 - 0.3, expr: 'happy', action: lt > 0.4 ? 'up' : 'idle', jump: Math.max(0, Math.sin(clamp((lt - 0.4) / 0.5) * PI)) * 0.25 });
    const k = easeInOut(lt / 2.0);
    cam([lerp(157.6, 158.9, k), lerp(1.4, 2.4, k), lerp(0.1, 0.3, k)], [166, lerp(3.9, 4.3, k), 0.4], lerp(60, 57, k), { t });
  });

  // F: complaints keep coming — top-down on the desk
  shot(19.4, 20.95, 'buried', (lt, t) => {
    env.set({ focus: [OX, 0, -1], shadow: 7, exposure: 1.0, tintH: [1.08, 1.0, 0.9], tintS: [0.92, 0.86, 1.12], keyI: 1.0, keyFrom: [0.2, 1, 0.3] });
    for (const c of W.ceilings) c.visible = false;
    show(C.boss);
    C.boss.pose({ t, x: OX, z: -2.3, yaw: 0, sit: true, sitH: 0.56, expr: 'shock', sweat: true, pitch: -0.55, action: 'shrug' });
    W.paperStack.scale.y = lerp(0.35, 0.9, easeOut(lt / 1.4));
    rainPapers(t, 19.25, 40, [OX - 1.4, OX + 1.4, -2.8, -0.4], { y0: 3.6, speed: 2.2, spread: 1.4, land: (x, z) => (Math.abs(x - OX) < 1.3 && z > -1.75 && z < -0.65 ? 0.86 : 0.01) });
    const k = easeOut(lt / 1.55);
    cam([OX + 0.05, lerp(4.6, 3.7, k), lerp(-1.0, -1.3, k)], [OX, 0.8, -1.5], 56, { t, up: [Math.sin(lerp(0, 0.5, k)), 0, -Math.cos(lerp(0, 0.5, k))] });
  });

  // G: bosses grab a stopwatch and tail the passengers
  shot(20.95, 24.7, 'tail', (lt, t) => {
    env.set({ focus: [124, 0, 0], shadow: 14, exposure: 1.02 });
    const grp = [[C.rosa, 0, -0.2], [C.ken, 1.0, 0.5], [C.tia, 2.0, -0.6]];
    grp.forEach(([c, dx, z], i) => { show(c); const p = walkAlong(t, [125.6 + dx, z], [131.2 + dx, z], 20.95, 24.7, { ph0: i }); c.pose(pullBag(rollBags[i + 1], c, { ...p, expr: 'bored' })); });
    show(C.boss, C.asst);
    const go = 22.7;
    const sneak = (c, x0, z, ph0, holdSW) => {
      let p;
      if (t < go) p = { t, x: x0, z, yaw: PI / 2 - 0.3, lean: 0.15 };
      else p = { ...walkAlong(t, [x0, z], [x0 + 4.3, z + 0.6], go, 24.9, { stride: 0.45, ph0 }), lean: 0.35, lift: 1.6 };
      return { ...p, expr: holdSW ? 'smug' : 'worried', action: holdSW && t > 21.55 ? 'stopwatch' : (t < go ? 'idle' : undefined), noBlink: false };
    };
    const bp = sneak(C.boss, 121.6, -2.6, 0, true); C.boss.pose(bp);
    const ap = sneak(C.asst, 120.7, -2.0, 1.5, false); C.asst.pose(ap);
    if (t > 21.55) { sw.visible = true; const hw = C.boss.handWorld(1); sw.position.copy(hw).add(new V3(0, 0.08, 0)); sw.lookAt(camera.position); sw.scale.setScalar(t < 21.8 ? backOut((t - 21.55) / 0.25) : 1); sw.userData.set(0); }
    const k = easeInOut(clamp((lt - 0.4) / 3.3));
    cam([bp.x + lerp(2.0, 1.2, k), lerp(1.45, 1.65, k), lerp(1.6, 2.2, k)], [bp.x + lerp(0.2, 0.7, k), 1.2, lerp(-2.0, -1.2, k)], 54, { t, shake: 0.012 });
    focusOn(C.boss, 2.6, 0.7);
  });

  // H: stopwatch insert — 1:00 of walking
  shot(24.7, 26.95, 'watch1', (lt, t) => {
    env.set({ focus: [130, 0, 0], shadow: 12, exposure: 1.02, dof: { d: 0.9, r: 0.55, a: 1.0 }, bloom: 0.4 });
    const bp = { ...walkAlong(t, [127.4, -1.6], [130.2, -1.4], 24.7, 26.95, { stride: 0.45 }), expr: 'determined', action: 'stopwatch', lean: 0.2 };
    show(C.boss); C.boss.pose(bp);
    [[C.rosa, 0, 0.7], [C.ken, -1.0, 1.4]].forEach(([c, dx, z], i) => { show(c); const p = walkAlong(t, [131 + dx, z], [134.6 + dx, z], 24.7, 26.95); c.pose(pullBag(rollBags[i + 1], c, { ...p, expr: 'bored' })); });
    const hw = C.boss.handWorld(1); sw.visible = true; sw.position.copy(hw).add(new V3(0, 0.08, 0));
    const secs = clamp((t - 25.0) / 1.5) * 60; sw.userData.set(secs);
    const k = easeInOut(lt / 2.25);
    cam([hw.x + lerp(0.95, 0.75, k), hw.y + lerp(0.02, 0.08, k), hw.z + lerp(0.45, 0.2, k)], [hw.x - 0.15, hw.y + 0.08, hw.z - 0.05], 44, { t, shake: 0.006 });
    sw.lookAt(camera.position);
  });

  // I1: seven whole minutes at an empty belt
  shot(26.95, 29.3, 'wait7', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [179, 0, -1], exposure: 0.98, sat: 1.0, dof: { target: [177.7, 1.3, -1.0], r: 3.0, a: 0.5 } });
    const line = [[C.dave, 176.6], [C.rosa, 177.7], [C.ken, 178.8], [C.gus, 180.0], [C.tia, 181.1], [C.omar, 182.2]];
    line.forEach(([c, x], i) => { show(c); c.pose({ t, x, z: -1.0, yaw: 0.05 * Math.sin(i), expr: i % 2 ? 'bored' : 'sleepy', tap: i === 3, action: i === 1 ? 'cross' : i === 4 ? 'hips' : undefined, pitch: 0.12 }); });
    show(C.boss); C.boss.pose({ t, x: 179.4, z: -3.0, yaw: 0.2, expr: 'worried', action: 'stopwatch' });
    const hw = C.boss.handWorld(1); sw.visible = true; sw.position.copy(hw).add(new V3(0, 0.08, 0)); sw.userData.set(60 + clamp((t - 27.1) / 1.9) * 420);
    W.setClock(10 + clamp((t - 27) / 2.2) * 420);
    const k = easeInOut(lt / 2.35);
    cam([lerp(174.6, 176.6, k), lerp(1.5, 1.4, k), lerp(0.7, 0.4, k)], [lerp(179.0, 180.0, k), 1.15, -1.1], 52, { t, shake: 0.006 });
    sw.lookAt(camera.position);
  });

  // I2: staring at a rubber flap
  shot(29.3, 31.25, 'flapstare', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [186, 0, 2], shadow: 8, exposure: 1.22, sat: 1.05, vignette: 0.45, keyI: 2.2, hemiI: 1.4, keyFrom: [-0.3, 0.6, 0.7] });
    const tw = lt > 1.05 && lt < 1.35 ? Math.sin((lt - 1.05) / 0.3 * PI) * 0.12 : 0;
    W.flaps[0].forEach((f, j) => { f.rotation.z = j === 3 ? -tw : 0; });
    const k = easeInOut(lt / 1.95);
    cam([lerp(182.4, 184.7, k), lerp(1.75, 1.35, k), lerp(3.3, 2.5, k)], [187.6, 0.85, 2.0], lerp(52, 44, k), { t, shake: 0.004 });
  });

  // J: something crazy — boss close-up
  shot(31.25, 32.95, 'idea', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [175, 0, -3], shadow: 8, exposure: 0.95, keyI: 1.3, keyFrom: [-0.9, 0.5, 0.2], vignette: 0.6, bloom: 0.5, sat: 1.15 });
    show(C.boss, C.asst);
    const e = lt < 0.55 ? 'shock' : 'smug';
    C.boss.pose({ t, x: 175, z: -3.2, yaw: PI / 2, expr: e, action: lt < 0.55 ? 'shrug' : 'stopwatch', eyeX: lt < 0.55 ? 0 : 0.5, pitch: lt < 0.55 ? -0.06 : 0.04, jump: lt < 0.3 ? Math.sin(lt / 0.3 * PI) * 0.06 : 0 });
    C.asst.pose({ t, x: 176.6, z: -4.4, yaw: -0.9, expr: 'worried', sweat: lt > 0.6 });
    const hw = C.boss.handWorld(1); sw.visible = lt >= 0.55; sw.position.copy(hw).add(new V3(0, 0.08, 0)); sw.userData.set(420);
    const k = easeOut(clamp(lt / 0.7));
    cam([lerp(177.7, 176.3, k), lerp(1.4, 1.48, k), lerp(-2.6, -3.05, k)], [175.0, 1.5, -3.25], lerp(50, 40, k), { t, shake: 0.01 });
    focusOn(C.boss, 1.0, 0.9);
    sw.lookAt(camera.position);
  });

  // K1: map view — the arrival gate slides to the far end of the terminal
  shot(32.95, 35.75, 'map', (lt, t) => {
    env.set({ focus: [lerp(140, 10, easeInOut(lt / 2.6)), 0, -6], shadow: 70, exposure: 1.05, lineW: 1.2, fog: [300, 1600], bloom: 0.3 });
    for (const c of W.ceilings) c.visible = false;
    const k = easeInOut(clamp((lt - 0.25) / 2.3));
    W.gateMarker.visible = true;
    W.gateMarker.position.set(lerp(142, 4, k), 6.5 + Math.sin(k * PI) * 3, 0);
    W.gateMarker.rotation.set(0, 0, Math.sin(k * PI * 2) * 0.1);
    W.gateMarker.scale.setScalar(1.0);
    W.arrSign.visible = false;
    // tiny passengers in the corridor for scale
    [[C.dave, 60], [C.rosa, 90], [C.ken, 30]].forEach(([c, x], i) => { show(c); const p = walkAlong(t, [x, -1 + i], [x + 4, -1 + i], 32.95, 35.75); c.pose({ ...p, expr: 'happy' }); });
    const cx = lerp(142, 8, easeInOut(clamp((lt - 0.1) / 2.6)));
    cam([cx + 1.5, 40, -2], [cx - 2, 0, -2], 50, { t, up: [-1, 0, 0] });
    env.set({ ...{ focus: [cx, 0, -6], shadow: 60, exposure: 1.05, lineW: 1.1, fog: [300, 1600], bloom: 0.3 }, whip: lt > 2.55 ? [0, 0.04 * clamp((lt - 2.55) / 0.25)] : [0, 0] });
  });

  // K2: every bag to the farthest carousel — tug run backstage
  shot(35.75, 38.75, 'tug', (lt, t) => {
    env.set({ focus: [199, 0, lerp(2, 20, lt / 3)], shadow: 14, exposure: 1.05, tintS: [0.8, 0.95, 1.12], keyI: 1.0, hemiI: 1.8 });
    const k = easeInOut(lt / 3.0);
    const z = lerp(-3, 20.8, k);
    W.tug.position.set(201.6, 0, z); W.tug.rotation.y = 0;
    const d = HANDLERS[0]; show(d); d.pose({ t, x: 201.6, z: z - 0.3, y: 0.92, yaw: 0, sit: true, sitH: 0.5, noBlob: true, expr: 'happy', hands: [new V3(0.18, 0.4, 0.42), new V3(-0.18, 0.4, 0.42)] });
    HANDLERS.slice(1, 3).forEach((h, i) => { show(h); h.pose({ t, x: 197 - i * 3, z: 21.0 + i * 0.3, yaw: PI * 0.75, expr: 'happy', action: lt > 2.2 ? 'up' : 'idle' }); });
    W.beacon.material.color.set(Math.sin(t * 14) > 0 ? '#ff9a3c' : '#a83c00');
    cam([lerp(198.7, 198.2, k), lerp(1.3, 2.1, k), z + lerp(4.8, 3.2, k)], [201.2, 1.0, z - 0.4], lerp(56, 60, k), { t, shake: 0.02 });
    env.patch({ dof: { target: [201.6, 1.8, z - 0.3], r: 3.5, a: 0.6 } });
  });

  // L: the long walk
  shot(38.75, 41.9, 'longwalk', (lt, t) => {
    env.set({ focus: [64, 0, 0], shadow: 14, exposure: 1.04, bloom: 0.4, tintH: [1.07, 1.0, 0.9] });
    const grp = [[C.dave, 0, -0.3], [C.rosa, -1.2, 0.6], [C.ken, -2.2, -0.8], [C.gus, -3.3, 0.3], [C.tia, -4.3, -0.5]];
    let lead;
    grp.forEach(([c, dx, z], i) => {
      show(c);
      const p = walkAlong(t, [60 + dx, z], [66.2 + dx, z], 38.75, 41.9, { ph0: i * 1.1 });
      c.pose(pullBag(rollBags[i], c, { ...p, expr: i === 1 ? 'happy' : 'neutral', talk: i === 1 ? Math.max(0, Math.sin(t * 15)) * (Math.sin(t * 2) > 0 ? 1 : 0) : 0, look: i === 1 ? -0.5 : i === 0 ? 0.4 : 0 }));
      if (!i) lead = p;
    });
    const k = easeInOut(lt / 3.15);
    cam([lead.x + lerp(1.0, -1.0, k), lerp(1.25, 2.6, k), lerp(-3.3, -3.4, k)], [lead.x + lerp(0.0, -1.6, k), 1.1, 0.6], lerp(56, 62, k), { t, shake: 0.01 });
    focusOn(C.rosa, 3.0, 0.6);
  });

  // M: bags are already rolling out at carousel 3
  shot(41.9, 43.95, 'arrive', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [178, 0, 20], shadow: 14, exposure: 1.05, bloom: 0.42, tintH: [1.07, 1.0, 0.9], dof: { target: [177, 1.2, 19], r: 3.4, a: 0.5 } });
    for (let i = 0; i < 7; i++) onBelt(beltBags[i], 2, i * 1.55 + (t - 41.9) * 0.9 + 0.2);
    const grp = [[C.dave, 177.2, 'happy'], [C.rosa, 178.3, 'laugh'], [C.ken, 176.0, 'happy']];
    grp.forEach(([c, x, e], i) => {
      show(c);
      const p = walkAlong(t, [x - 3.0, 18.6 + i * 0.2], [x, 19.15 + i * 0.1], 41.9, 43.2 + i * 0.15, { ease: easeOut });
      c.pose({ ...p, expr: e, action: t > 43.3 && i === 0 ? 'point' : undefined, yaw: t > 43.25 ? 0 : p.yaw });
    });
    const k = easeInOut(lt / 2.05);
    cam([lerp(179.6, 179.0, k), lerp(0.82, 0.95, k), lerp(21.6, 21.3, k)], [lerp(176.2, 177.0, k), 1.15, 18.2], 52, { t, shake: 0.008 });
  });

  // N: complaints drop to almost zero
  shot(43.95, 45.75, 'zero', (lt, t) => {
    env.set({ focus: [OX, 0, -1], shadow: 7, exposure: 1.02, tintH: [1.1, 1.0, 0.88], tintS: [0.92, 0.86, 1.12], keyI: 1.0, bloom: 0.45 });
    show(C.boss);
    C.boss.pose({ t, x: OX, z: -2.4, yaw: 0, sit: true, sitH: 0.56, expr: 'happy', action: 'behindHead', lean: -0.22, pitch: -0.1 });
    W.chair.rotation.x = -0.12;
    W.paperStack.visible = false;
    const p = papers[0]; p.visible = true; const dt = lt;
    p.position.set(OX + 0.3 + Math.sin(dt * 2.5) * 0.3, Math.max(0.94, 2.6 - dt * 0.9), -1.15); p.rotation.set(dt > 1.85 ? -PI / 2 : Math.sin(dt * 3) * 0.8, dt, 0.4);
    const k = easeInOut(lt / 1.8);
    cam([lerp(OX + 0.2, OX + 0.9, k), lerp(1.35, 1.75, k), lerp(-0.2, 1.3, k)], [OX, 1.1, -1.7], lerp(48, 54, k), { t });
    env.patch({ dof: { target: [OX, 1.4, -2.4], r: 1.8, a: 0.75 } });
  });

  // O1: the bags never got any faster
  shot(45.75, 48.0, 'samebag', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [180, 0, 1], shadow: 10, exposure: 1.0, sat: 1.0, dof: { d: 1.45, r: 1.2, a: 0.8 } });
    W.setBoard('8 MIN', 'ok', 'SAME');
    const s0 = 1.2 + lt * 0.9;
    onBelt(beltBags[1], 0, s0);
    onBelt(beltBags[6], 0, s0 - 1.6); onBelt(beltBags[9], 0, s0 + 2.2);
    const b = beltBags[1].position;
    const a = lerp(-0.9, 0.5, easeInOut(lt / 2.25));
    cam([b.x + Math.sin(a) * 1.4 - 0.4, 0.95, b.z - Math.cos(a) * 1.4], [b.x, 0.62, b.z], 48, { t, shake: 0.005 });
  });

  // O2: people hate standing still — lone passenger, spotlight
  shot(48.0, 50.6, 'still', (lt, t) => {
    env.set({ ...HALL_ENV, focus: [179, 0, -1], sunI: 0.6, hemiI: 0.55, keyI: 0.3, exposure: 0.92, sat: 0.7, vignette: 0.85, tintS: [0.75, 0.82, 1.15],
      spot: { i: 30, p: [178.8, 6.8, -1.0], l: [178.8, 0, -1.0], a: 0.3 }, bloom: 0.3 });
    show(C.dave);
    const slump = clamp((lt - 1.2) / 0.6);
    C.dave.pose({ t, x: 178.8, z: -1.0, yaw: 0, expr: lt < 1.2 ? 'bored' : 'sad', tap: lt < 1.2, pitch: lerp(0.05, 0.3, slump), lean: slump * 0.08 });
    rollBags[0].visible = true; rollBags[0].position.set(178.4, 0, -1.5); rollBags[0].rotation.set(0, 0, 0);
    const a = lerp(-0.7, 0.6, easeInOut(lt / 2.6));
    cam([178.8 + Math.sin(a) * 2.6, lerp(1.6, 1.3, lt / 2.6), -1.0 + Math.cos(a) * 2.6], [178.8, 1.15, -1.0], 46, { t });
    focusOn(C.dave, 1.8, 0.85);
  });

  // P: it just hid it inside a very long hallway
  shot(50.6, 57.0, 'hallway', (lt, t) => {
    env.set({ focus: [lerp(44, 70, clamp(lt / 6)), 0, 0], shadow: 22, exposure: 1.04, fog: [30, 230], fogColor: '#f2ead9', bloom: 0.45, tintH: [1.08, 1.0, 0.9],
      fade: t > 56.35 ? clamp((t - 56.35) / 0.35) : 0 });
    const p = walkAlong(t, [42, -0.3], [52.5, -0.3], 50.6, 56.6, { stride: 0.62 });
    show(C.dave); C.dave.pose(pullBag(rollBags[0], C.dave, { ...p, expr: 'happy' }));
    [[C.rosa, 47, 1.0], [C.ken, 52, -1.2], [C.gus, 58, 0.8], [C.tia, 66, -0.4], [C.omar, 75, 1.2]].forEach(([c, x0, z], i) => {
      show(c); const q = walkAlong(t, [x0, z], [x0 + 10, z], 50.6, 56.6, { ph0: i }); c.pose(pullBag(rollBags[i + 1], c, { ...q, expr: 'neutral' }));
    });
    const k1 = easeInOut(clamp(lt / 2.6)), k2 = easeInOut(clamp((lt - 2.4) / 3.6));
    const camX = lerp(p.x - 2.6, 39.5, k1) + k2 * 7.0;
    cam([camX, lerp(1.2, 2.1, k1) + k2 * 0.4, lerp(-0.6, 0, k1)], [camX + 30, lerp(1.3, 1.9, k1), 0], lerp(52, 46, k2), { t, shake: 0.008 });
    focusOn(C.dave, lerp(3, 12, k1), lerp(0.7, 0.2, k1));
  });

  const duration = 56.6;
  // ------------------------------------------------------------ update
  function resetWorld() {
    for (const c of ALL) c.root.visible = false;
    for (const p of PROPS) { p.visible = false; p.scale.setScalar(1); }
    for (const c of W.ceilings) c.visible = true;
    W.gateMarker.visible = false; W.arrSign.visible = true;
    W.mainPlane.position.set(4, 3.35, -22); W.mainPlane.rotation.y = 0;
    W.paperStack.visible = true; W.paperStack.scale.y = 1; W.chair.rotation.x = 0;
    W.tug.position.set(201.6, 0, 26);
    W.setBoard('8 MIN', 'ok', '');
    for (const f of W.flaps.flat()) f.rotation.z = 0;
  }
  let lastBoard = '';
  return {
    duration, shots: S,
    update(t) {
      resetWorld();
      let s = S.find((x) => t >= x.t0 && t < x.t1) || S[S.length - 1];
      s.fn(t - s.t0, t, s);
    },
  };
}
