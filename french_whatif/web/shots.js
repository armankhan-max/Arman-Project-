// Shot list: "Et si tu échangeais ton corps avec ta mère ?"
// Each shot starts at line L (+ fraction f of the line, + offset o seconds) and lasts until the next shot.
import * as THREE from 'three';
import { POSES } from './lib/rig.js';
import { snowGlobe, phoneProp, notebookProp, croissantBox, heelsProp, violinProp, chipsProp, spoonProp, croissantProp, postitProp, backpackProp, agendaProp, chalkProp, toyBoxProp, panProp, iceCreamProp, controllerProp, crepesProp, cupProp, toothbrushProp, capProp, napkinProp, brocoliProp, laptopProp, papersProp, coffeeMachineProp, busScroll, drawRules, drawBoard, drawGraph, drawElevator, drawAlarm, drawScreen } from './lib/sets.js';

const LEG = { toi: 0.6, maman: 0.7, lila: 0.396, sami: 0.6, prof: 0.74, garnier: 0.74, sandrine: 0.68, mamie: 0.62, hugo: 0.492, ines: 0.6, kevin: 0.66, petit: 0.468, chef: 0.72, vieille: 0.552 };
const seat = (n, hipY = 0.54) => hipY - LEG[n] * 0.53;
const SP = (arms, extra = {}) => { const a = POSES[arms] || {}; return { ...POSES.sit, armL: a.armL || POSES.sit.armL, armR: a.armR || POSES.sit.armR, handL: a.handL, handR: a.handR, head: a.head, ...extra }; };
const sit = (n, hip = 0.54, o = {}) => ({ pose: 'sit', seatH: seat(n, hip), ...o });

export const TAGS = ({ lt }) => [lt(31, 1) + 0.1, lt(219, 0) + 0.25];

export function PROPS_INIT(E) {
  const add = (obj, draw) => { obj.visible = false; E.scene.add(obj); return { obj, draw }; };
  const P = {};
  P.globe = add(snowGlobe());
  P.phone = add(phoneProp((c) => { c.fillStyle = '#2f6bff'; c.fillRect(0, 0, 150, 300); c.fillStyle = '#fff'; c.font = 'bold 30px Inter'; c.fillText('9:00', 40, 60); }));
  P.note = add(notebookProp());
  P.cbox = add(croissantBox());
  P.heels = add(heelsProp());
  P.violin = add(violinProp());
  P.chips = add(chipsProp());
  P.spoon = add(spoonProp());
  P.croissant = add(croissantProp());
  P.postit = add(postitProp());
  P.bag = add(backpackProp());
  P.agenda = add(agendaProp());
  P.chalk = add(chalkProp());
  P.toybox = add(toyBoxProp());
  { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.1, 0.07, 28), new THREE.MeshStandardMaterial({ color: '#3a8ad0', roughness: 0.5 })); b.position.y = 0.035; b.castShadow = true; g.add(b); const f = new THREE.Mesh(new THREE.SphereGeometry(0.1, 20, 10), new THREE.MeshStandardMaterial({ color: '#8a5a2a', roughness: 0.9 })); f.scale.set(1, 0.25, 1); f.position.y = 0.07; g.add(f); P.bowl = add(g); }
  P.pan = add(panProp()); P.ice = add(iceCreamProp()); P.pad = add(controllerProp()); P.pad2 = add(controllerProp()); P.crepes = add(crepesProp()); P.cup = add(cupProp());
  P.brush = add(toothbrushProp()); P.cap = add(capProp()); P.napkin = add(napkinProp()); P.broc = add(brocoliProp()); P.broc2 = add(brocoliProp()); P.laptop = add(laptopProp());
  P.papers = add(papersProp()); P.coffee = add(coffeeMachineProp()); P.carnet = add(agendaProp()); P.phone2 = add(phoneProp((c) => { c.fillStyle = '#20a060'; c.fillRect(0, 0, 150, 300); c.fillStyle = '#fff'; c.font = 'bold 26px Inter'; c.fillText('Sami', 40, 60); }));
  return P;
}

// camera helpers
const on = (n, d = 1.3, yaw = 0, o = {}) => ({ on: n, h: 0.05, fov: 30, ty: -0.16, ...o, d: d * 1.75, yaw, ...(o.d2 ? { d2: o.d2 * 1.75 } : {}) });
const K = { toi: [-0.3, -0.5], lila: [0.7, -0.5], momEnd: [1.62, 0.3] };
const kitchenDyn = (rules = 'all', globeOnTable = true) => (E) => { const d = E.sets.kitchen.userData.dyn; if (d._rules !== rules) { drawRules(d.rules, rules); d._rules = rules; } d.globe.visible = globeOnTable; d.globe.userData.spin(0, 0); d.toasts.forEach(t => t.position.y = 0.16); };
const classDyn = (board = 'math', door = 0, evening = false) => (E) => { const d = E.sets.classroom.userData.dyn; const k = board + evening; if (d._b !== k) { drawBoard(d.board, board); d._b = k; } d.door.rotation.y = door; };
const officeDyn = (screen = 'excel', drawer = 0, graph = 1) => (E) => { const d = E.sets.office.userData.dyn; const k = screen; if (d._s !== k) { drawScreen(d.momDesk.tex, screen === 'excel' ? 'excel' : 'login', screen.startsWith('L:') ? screen.slice(2) : ''); d._s = k; } d.drawer.position.z = drawer * 0.35; if (d._g !== graph) { drawGraph(d.graph, graph); d._g = graph; } };
const EVE = { hemi: 0.75, sun: 1.3, sky: '#ffd0a0', sunC: '#ffb070', fill: 0.35 };
const kidsClass = (skip = []) => {
  const xs = []; let i = 0;
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) for (const sx of [-1, 1]) {
    const x = -2.4 + c * 2.4 + sx * 0.32, z = -0.9 + r * 1.35 + 0.47;
    if (skip.some(([a, b]) => Math.abs(a - x) < 0.05 && Math.abs(b - z) < 0.2)) continue;
    if (i >= 12) break;
    if ((r * 3 + c + (sx > 0)) % 2 === 0 || r === 0) { xs.push({ kind: 'kid', i, p: [x, z], r: 180, ...sit('toi', 0.5), pose: (i % 3 ? 'sit' : 'sitDesk') }); i++; }
  }
  return xs;
};
const officeWorkers = (look = 0, pose = 'sit') => [
  { kind: 'adult', i: 0, p: [-4, -1.0], r: look, ...sit('maman', 0.54), pose: pose === 'sit' ? 'sit' : pose, expr: 'nervous' },
  { kind: 'adult', i: 1, p: [-4, 1.6], r: look + 20, ...sit('maman', 0.54), pose: pose === 'sit' ? 'sit' : pose, expr: 'suspicious' },
  { kind: 'adult', i: 2, p: [-1, 1.6], r: look - 10, ...sit('maman', 0.54), pose: pose === 'sit' ? 'sit' : pose, expr: 'worried' },
  { kind: 'adult', i: 3, p: [2, 1.6], r: look - 25, ...sit('maman', 0.54), pose: pose === 'sit' ? 'sit' : pose, expr: 'shocked' },
];

export function SHOTS({ lt, tl }) {
  const S = [];
  const sh = (L, f, o) => { const s = { L, f, ...o }; S.push(s); return s; };

  // ================= HOOK (classroom, evening) =================
  const hookCast = (momExpr = 'smug', profExpr = 'deadpan') => ({
    prof: { p: [-2.4, -3.25], r: 0, ...sit('prof', 0.53, { pose: SP('typing', { head: [8, 0, 0] }) }), expr: profExpr, at: 'maman' },
    maman: { p: [-2.4, -1.68], r: 180, ...sit('maman', 0.53), expr: momExpr, at: 'prof' },
    toi: { p: [5.1, 2.62], r: -90, expr: 'angry', pose: 'crossed', at: 'maman' },
  });
  const hookDyn = classDyn('meeting', 0, true);
  sh(0, 0, { id: 'title', set: 'classroom', light: EVE, cast: hookCast(), dyn: hookDyn, cam: { p: [-0.2, 1.75, 0.6], t: [-2.4, 1.15, -2.45], p2: [-1.0, 1.6, -0.4], fov: 36 },
    ui: [{ type: 'title', text: 'ET SI TU ÉCHANGEAIS', at: 0.15, dur: 3.0, y: 430, size: 96 }, { type: 'title', text: 'TON CORPS AVEC TA MÈRE ?', at: 0.45, dur: 2.7, y: 560, size: 96, color: '#ff6a8a' }], tags: false });
  sh(1, 0, { id: 'hook-desk', set: 'classroom', light: EVE, cast: hookCast(), dyn: hookDyn, cam: { p: [-1.6, 1.55, -1.3], t: [-2.4, 0.85, -2.6], fov: 30, a: 0.12 }, tags: false,
    ui: [{ type: 'rule', head: 'BULLETIN DE MATHS', text: 'Note : 4 / 20', L: 1, f: 0.55, until: 'line', y: 820, border: '#2a4a8a' }] });
  sh(2, 0, { id: 'hook-prof', set: 'classroom', light: EVE, cast: hookCast(), dyn: hookDyn, cam: on('prof', 1.25, 25, { fov: 28 }), tags: false });
  sh(3, 0, { id: 'hook-reveal', set: 'classroom', light: EVE, cast: hookCast('deadpan'), dyn: hookDyn, cam: { p: [-3.5, 1.55, -3.3], t: [-2.4, 1.2, -1.7], p2: [-3.2, 1.45, -2.6], fov: 32 }, tags: false });
  sh(3, 0.55, { id: 'hook-reveal2', set: 'classroom', light: EVE, cast: hookCast('smug'), dyn: hookDyn, cam: on('maman', 1.0, 35, { fov: 28, a: 0.15 }), tags: false,
    ui: [{ type: 'label', text: 'LE FILS', at: 'maman', at_: 0, L: 3, f: 0.6, dur: 6.5, bg: '#13a383', arrow: true }] });
  sh(4, 0, { id: 'hook-quatre', set: 'classroom', light: EVE, cast: { ...hookCast('joy'), maman: { ...hookCast().maman, expr: 'joy', pose: SP('shrug'), at: 'prof' } }, dyn: hookDyn, cam: on('maman', 1.2, -30, { fov: 30 }), tags: false });
  sh(5, 0, { id: 'hook-glasses', set: 'classroom', light: EVE, cast: { ...hookCast('happy', 'shocked'), prof: { ...hookCast().prof, pose: SP('facepalm'), expr: 'shocked' } }, dyn: (E, u) => { hookDyn(E); E.cast.prof.glasses.visible = u < 0.6; }, cam: on('prof', 1.0, 15, { fov: 28, a: 0.15 }), tags: false });
  sh(6, 0, { id: 'hook-defend', set: 'classroom', light: EVE, cast: hookCast('happy', 'suspicious'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [-1.5, 1.55, -1.2], t: [-2.4, 1.15, -2.9], fov: 32 }, tags: false });
  sh(7, 0, { id: 'hook-door', set: 'classroom', light: EVE, cast: hookCast('nervous'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [2.6, 1.4, 2.0], t: [4.6, 1.35, 2.6], p2: [3.5, 1.38, 2.3], fov: 32 }, tags: false,
    ui: [{ type: 'label', text: 'MAMAN', at: 'toi', L: 7, f: 0.45, until: 'line', bg: '#6d2a6b', arrow: true }] });
  sh(7, 0.6, { id: 'hook-door2', set: 'classroom', light: EVE, cast: { ...hookCast('worried'), maman: { ...hookCast().maman, expr: 'worried', at: [4.6, 1.3, 2.6] } }, dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: on('maman', 1.1, -60, { fov: 30 }), tags: false });
  // rewind
  sh(8, 0, { id: 'rewind', set: 'classroom', light: EVE, cast: hookCast('worried'), dyn: hookDyn, cam: { p: [-0.2, 1.8, 0.4], t: [-2.4, 0.9, -2.5], p2: [0.6, 2.2, 1.6], fov: 34, spin: -25 }, tags: false, tint: 'rgba(40,60,160,0.25)',
    ui: [{ type: 'sfx', text: '◀◀ REWIND', x: 0.5, y: 0.5, at: 0.05, dur: 1.2, size: 120, color: '#7fd0ff' }, { type: 'flash', at: 1.1, dur: 0.35 }] });

  // ================= MORNING (bedroom) =================
  const bedDyn = (alarm = '06:58', top = true, mess = false) => (E) => { const d = E.sets.bedroom.userData.dyn; if (d._a !== alarm) { drawAlarm(d.alarm, alarm); d._a = alarm; } d.topBlanket.visible = top; d.mess.visible = mess; };
  const lying = (expr = 'sleepy', o = {}) => ({ p: [-1.55, 0.79, -0.25], rx: -90, r: 0, pose: 'bed', expr, noIdle: true, ...o });
  sh(8, 0.55, { id: 'alarm-0', set: 'bedroom', cast: { toi: lying('closed') }, dyn: bedDyn('06:58'), cam: { p: [-0.8, 0.62, -1.2], t: [-0.78, 0.56, -1.72], fov: 30, a: 0.25 },
    ui: [{ type: 'stamp', text: '6h58', at: 0.1, dur: 2.6 }] });
  sh(9, 0, { id: 'bed-top', set: 'bedroom', cast: { toi: lying('closed') }, dyn: bedDyn('06:58'), cam: { p: [-1.55, 2.3, -0.9], t: [-1.55, 0.95, -1.55], fov: 30, a: 0.15, roll: 0 },
    ui: [{ type: 'label', text: 'RÉVEIL : 7h00', x: 0.25, y: 0.2, at: 0.3, dur: 1.9, bg: '#2a6a3a' }] });
  sh(9, 0.5, { id: 'door-burst', set: 'bedroom', cast: { toi: lying('closed'), maman: { p: [2.3, 1.6], to: [1.2, 0.6], walkSpan: [0.2, 0.9], r: -110, pose: 'hips', expr: 'strict', at: 'toi' } }, dyn: bedDyn('06:58'),
    cam: { p: [-0.6, 1.3, 1.9], t: [2.2, 1.2, 1.4], fov: 32, shake: 1.2, shakeDur: 0.4 }, ui: [{ type: 'label', text: 'MAMAN : 6h58', x: 0.72, y: 0.18, at: 0.25, dur: 1.8, bg: '#6d2a6b' }, { type: 'sfx', text: 'BAM !', x: 0.78, y: 0.42, at: 0.05, dur: 0.8, size: 120 }] });
  sh(10, 0, { id: 'debout', set: 'bedroom', cast: { toi: lying('shocked'), maman: { p: [-0.55, -0.9], r: -100, pose: 'scold', expr: 'angry', at: 'toi' } }, dyn: bedDyn('06:58'), cam: on('maman', 1.5, -25, { fov: 30, shake: 0.6, shakeDur: 0.3 }) });
  sh(10, 0.55, { id: 'debout-toi', set: 'bedroom', cast: { toi: lying('sleepy', { look: [0.5, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'scold', expr: 'angry', at: 'toi' } }, dyn: bedDyn('06:59'), cam: { p: [-1.4, 1.55, -0.75], t: [-1.55, 0.95, -1.6], fov: 28, a: 0.12 } });
  // Hugo cutaway (studio)
  const hugoDyn = (col) => (E) => { E.sets.studio.userData.dyn.bg.forEach(m => m.color.set(col)); };
  sh(11, 0, { id: 'hugo', set: 'studio', cast: { hugo: { p: [0, 0], r: 0, pose: 'holdUpR', expr: 'smug', at: 'cam' } }, props: { violin: { on: 'hugo', hand: 'R', off: [0, -0.06, 0.05], rot: [0, 0, 20] } }, dyn: hugoDyn('#bfe3ff'),
    cam: { p: [0, 0.95, 2.4], t: [0, 0.72, 0], p2: [0, 0.9, 1.9], fov: 30 }, tags: false,
    ui: [{ type: 'label', text: 'HUGO, 11 ANS', x: 0.5, y: 0.12, at: 0.1, dur: 1.2, bg: '#161c55' }, { type: 'label', text: 'VIOLON ✔', x: 0.24, y: 0.36, L: 11, f: 0.3, dur: 3, bg: '#2a9a4a' }, { type: 'label', text: 'CHINOIS ✔', x: 0.76, y: 0.5, L: 11, f: 0.5, dur: 2.2, bg: '#2a9a4a' }, { type: 'label', text: 'COMPTE ÉPARGNE ✔', x: 0.5, y: 0.8, L: 11, f: 0.72, dur: 1.6, bg: '#e0a020', color: '#161c55' }] });
  // kitchen
  const kBase = (o = {}) => ({
    toi: { p: K.toi, r: 0, ...sit('toi'), expr: 'sleepy', ...(o.toi || {}) },
    lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'happy', ...(o.lila || {}) },
    maman: { p: [1.7, -1.6], r: -60, pose: 'crossed', expr: 'strict', at: 'toi', ...(o.maman || {}) },
  });
  sh(12, 0, { id: 'kitchen-wide', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('all'), cam: { p: [0.4, 1.7, 4.4], t: [0.3, 0.95, -0.6], p2: [0.5, 1.6, 3.6], fov: 34 } });
  sh(12, 0.45, { id: 'fridge', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('all'), cam: { p: [0.95, 1.35, -0.7], t: [0.93, 1.28, -2.25], p2: [0.93, 1.3, -1.35], fov: 32 },
    ui: [{ type: 'label', text: '27 RÈGLES', x: 0.78, y: 0.2, L: 12, f: 0.75, until: 'line', bg: '#c0203a' }] });
  sh(13, 0, { id: 'r14', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('r14'), cam: { p: [0.98, 1.22, -1.4], t: [0.93, 1.15, -2.25], fov: 30, a: 0.1 }, ui: [{ type: 'rule', head: 'RÈGLE N°14', text: 'Pas de téléphone à table', at: 0.15, until: 'line', L: 13 }] });
  sh(13, 0.55, { id: 'phone-snatch', set: 'kitchen', cast: kBase({ toi: { pose: SP('phone'), expr: 'deadpan' }, maman: { p: [0.2, -1.1], r: -40, pose: 'grab2', pose2: 'holdR', at2: 0.5, expr: 'strict', at: 'toi' } }),
    props: { phone: (u) => u < 0.5 ? { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-70, 0, 0] } : { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-20, 0, 0] } }, dyn: kitchenDyn('r14'), cam: on('toi', 1.3, 30, { fov: 30 }),
    ui: [{ type: 'sfx', text: 'ZIP !', x: 0.7, y: 0.35, at: 0.5, dur: 0.7, size: 110 }] });
  sh(14, 0, { id: 'r15', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('r15'), cam: { p: [0.9, 1.2, -1.4], t: [0.93, 1.12, -2.25], fov: 30, a: 0.1 }, ui: [{ type: 'rule', head: 'RÈGLE N°15', text: 'Répondre à maman < 2 min', at: 0.1, dur: 2.0 }] });
  sh(14, 0.5, { id: 'r15-phone', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('r15'), cam: { p: [0.4, 1.7, 3.4], t: [0.3, 0.95, -0.6], fov: 34 },
    ui: [{ type: 'phone', title: 'Maman', at: 0, until: 'line', L: 14, msgs: [{ text: 'Tu es où ?' , at: 0.1 }, { text: 'Réponds.', at: 0.4 }, { text: '1 min 59…', at: 0.8 }, { text: '??????', at: 1.1 }] }] });
  sh(15, 0, { id: 'under-table', set: 'kitchen', cast: kBase({ lila: { pose: SP('holdR'), expr: 'smug', at: 'toi' }, toi: { pose: SP('holdR'), expr: 'suspicious' } }),
    props: { postit: (u) => u < 0.55 ? { on: 'lila', hand: 'R', off: [0, -0.1, 0.04] } : { on: 'toi', hand: 'R', off: [0, -0.1, 0.04] } }, dyn: kitchenDyn('r15'),
    cam: { p: [0.2, 0.42, 1.4], t: [0.2, 0.5, -0.5], p2: [0.2, 0.45, 0.9], fov: 36 } });
  sh(16, 0, { id: 'lila-whisper', set: 'kitchen', cast: kBase({ lila: { pose: SP('think'), expr: 'smug', at: 'toi' }, toi: { expr: 'suspicious', at: 'lila' } }), dyn: kitchenDyn('r15'), cam: on('lila', 1.0, -20, { fov: 30, ty: -0.05 }) });
  sh(17, 0, { id: 'r28', set: 'kitchen', cast: kBase(), dyn: kitchenDyn('r28'), cam: { p: [0.95, 1.0, -1.5], t: [0.93, 0.92, -2.25], fov: 30, a: 0.12 }, ui: [{ type: 'rule', head: 'RÈGLE N°28', text: 'Ne pas soupirer', at: 0.15, until: 'line', L: 17, rot: 3 }] });
  sh(18, 0, { id: 'soupir', set: 'kitchen', cast: kBase({ toi: { pose: SP('idle', { lean: -6 }), expr: 'closed', expr2: 'deadpan', ex2: 0.75, mouth: (u) => u > 0.15 && u < 0.7 ? 0.35 : 0 } }), dyn: kitchenDyn('r28'), cam: on('toi', 1.05, 8, { fov: 28, a: 0.12 }),
    ui: [{ type: 'sfx', text: 'pffff…', x: 0.68, y: 0.6, at: 0.2, dur: 1.0, size: 90, rot: 4 }] });
  sh(19, 0, { id: 'entendu', set: 'kitchen', cast: kBase({ maman: { p: [-1.4, -2.3], r: 30, pose: 'scold', expr: 'angry', at: 'toi' }, toi: { expr: 'nervous' } }), dyn: kitchenDyn('r28'),
    cam: on('maman', 1.2, 10, { fov: 30, d2: 0.85, e: 'out', shake: 1.0, shakeDur: 0.5 }) });
  sh(20, 0, { id: 'check-bag', set: 'kitchen', cast: kBase({ maman: { p: [-1.1, -0.2], r: 60, pose: 'hold2', expr: 'suspicious', head: [25, 0, 0] }, toi: { expr: 'deadpan', at: 'maman' } }), props: { bag: { on: 'maman', hand: 'R', off: [0.08, -0.15, 0.1] } }, dyn: kitchenDyn('r28'), cam: on('maman', 1.4, 15, { fov: 32 }) });
  sh(20, 0.3, { id: 'check-agenda', set: 'kitchen', cast: kBase({ maman: { p: [-1.1, -0.2], r: 60, pose: 'phone2', expr: 'suspicious' }, toi: { expr: 'deadpan', at: 'maman' } }), props: { agenda: { on: 'maman', hand: 'R', off: [-0.05, -0.12, 0.06], rot: [-60, 0, 0] } }, dyn: kitchenDyn('r28'), cam: on('maman', 1.1, 20, { fov: 30 }) });
  sh(20, 0.55, { id: 'check-phone', set: 'kitchen', cast: kBase({ maman: { p: [-1.1, -0.2], r: 60, pose: 'phone', expr: 'suspicious' }, toi: { expr: 'nervous', at: 'maman' } }), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('r28'), cam: on('maman', 1.0, -15, { fov: 30 }) });
  sh(20, 0.75, { id: 'meteo', set: 'kitchen', cast: kBase({ maman: { p: [-1.0, -0.15], r: 60, pose: 'think', expr: 'suspicious', at: 'toi' }, toi: { expr: 'worried', at: 'maman' } }), dyn: kitchenDyn('r28'), cam: on('toi', 1.2, 0, { fov: 30, a: 0.12 }),
    ui: [{ type: 'label', text: '☁ MÉTÉO : ORAGEUX', at: 'toi', at0: 0, L: 20, f: 0.78, until: 'line', bg: '#5a6a8a' }] });
  sh(21, 0, { id: 'controle', set: 'kitchen', cast: kBase({ maman: { p: [-0.75, 0.25], r: 140, pose: 'hips', expr: 'suspicious', at: 'toi', lean: 14 }, toi: { expr: 'nervous', at: 'maman' } }), dyn: kitchenDyn('r28'), cam: { p: [0.9, 1.5, 1.3], t: [-0.5, 1.2, -0.2], fov: 32, a: 0.1 } });
  sh(22, 0, { id: 'bien', set: 'kitchen', cast: kBase({ maman: { p: [-0.75, 0.25], r: 140, pose: 'hips', expr: 'suspicious', at: 'toi' }, toi: { expr: 'nervous', at: 'maman', over: { sweat: 1 } } }), dyn: kitchenDyn('r28'), cam: on('toi', 1.0, 25, { fov: 28 }) });
  sh(23, 0, { id: 'comme-hugo', set: 'kitchen', cast: kBase({ maman: { p: [-0.75, 0.25], r: 140, pose: 'scold', expr: 'angry', at: 'toi' }, toi: { expr: 'nervous', at: 'maman' } }), dyn: kitchenDyn('r28'), cam: on('maman', 1.15, -30, { fov: 30 }) });
  sh(23, 0.45, { id: 'hugo-flash', set: 'studio', cast: { hugo: { p: [0, 0], r: 0, pose: 'cheer', expr: 'joy', at: 'cam' } }, props: { violin: { on: 'hugo', hand: 'R' } }, dyn: hugoDyn('#ffe8a0'), cam: { p: [0, 0.9, 2.0], t: [0, 0.75, 0], fov: 32, a: 0.2 }, tags: false,
    ui: [{ type: 'label', text: '20/20', x: 0.75, y: 0.3, at: 0.05, dur: 1.2, bg: '#2a9a4a', size: 60 }] });
  sh(23, 0.7, { id: 'comme-toi', set: 'kitchen', cast: kBase({ maman: { p: [-0.75, 0.25], r: 140, pose: 'pointR', expr: 'strict', at: 'toi' }, toi: { expr: 'sad', at: 'maman' } }), dyn: kitchenDyn('r28'), cam: on('toi', 1.15, 20, { fov: 30, a: 0.15 }) });
  sh(24, 0, { id: 'phrase-trop', set: 'kitchen', cast: kBase({ toi: { expr: 'sad', expr2: 'angry', ex2: 0.55, at: 'maman' }, maman: { p: [-0.75, 0.25], r: 140, pose: 'crossed', expr: 'strict' } }), dyn: kitchenDyn('r28'), cam: on('toi', 1.5, 0, { fov: 28, d2: 0.8 }), tint: 'rgba(120,0,30,0.12)' });
  const argue = (o = {}) => kBase({ toi: { p: [-0.3, -0.65], r: 30, pose: 'pointR', expr: 'angry', at: 'maman', ...(o.toi || {}) }, maman: { p: [1.55, 0.35], r: -100, pose: 'hips', expr: 'angry', at: 'toi', ...(o.maman || {}) }, lila: { expr: 'shocked', ...(o.lila || {}) } });
  sh(25, 0, { id: 'etre-moi', set: 'kitchen', cast: argue(), dyn: kitchenDyn('r28'), cam: on('toi', 1.4, 25, { fov: 30, shake: 0.5 }) });
  sh(26, 0, { id: 'facile', set: 'kitchen', cast: argue({ maman: { pose: 'scold' } }), dyn: kitchenDyn('r28'), cam: { ots: ['toi', 'maman'], side: 1, fov: 30 } });
  sh(26, 0.55, { id: 'lila-watch', set: 'kitchen', cast: argue({ lila: { expr: 'worried', pose: SP('cheeks') } }), dyn: kitchenDyn('r28'), cam: on('lila', 1.0, 0, { fov: 30 }) });
  sh(27, 0, { id: 'grab-globe', set: 'kitchen', cast: argue({ toi: { pose: 'idle', pose2: 'grab2', at2: 0.3, r: 25 }, maman: { pose: 'idle', pose2: 'grab2', at2: 0.3, r: -95 } }), dyn: kitchenDyn('r28'), cam: { p: [0.4, 1.25, 1.6], t: [0.35, 0.9, 0.25], fov: 32, a: 0.2 } });
  sh(27, 0.5, { id: 'globe-close', set: 'kitchen', cast: argue({ toi: { pose: 'grab2', r: 25 }, maman: { pose: 'grab2', r: -95 } }), dyn: kitchenDyn('r28'), cam: { p: [0.33, 0.95, 0.85], t: [0.32, 0.88, 0.32], fov: 30, a: 0.2 } });
  sh(28, 0, { id: 'crier', set: 'kitchen', cast: argue({ toi: { pose: 'grab2', r: 25 }, maman: { pose: 'grab2', r: -95 } }), dyn: kitchenDyn('r28'), cam: { p: [0.45, 1.45, 2.4], t: [0.6, 1.15, 0.0], p2: [0.45, 1.35, 1.5], fov: 34, e: 'out', shake: (u) => 0.6 * u } });
  sh(30, 0, { id: 'snow', set: 'kitchen', cast: argue({ toi: { pose: 'grab2', r: 25, expr: 'shocked' }, maman: { pose: 'grab2', r: -95, expr: 'shocked' } }), flicker: true, dyn: (E, u, t) => { kitchenDyn('r28')(E); const d = E.sets.kitchen.userData.dyn; d.globe.userData.spin(t, 1); }, cam: { p: [0.33, 0.95, 0.75], t: [0.32, 0.92, 0.32], fov: 30, orbit: 50 },
    ui: [{ type: 'swirl', at: 0, until: 'line', L: 30 }] });
  sh(30, 0.5, { id: 'toast', set: 'kitchen', cast: argue({ toi: { pose: 'grab2', r: 25, expr: 'shocked' }, maman: { pose: 'grab2', r: -95, expr: 'shocked' } }), flicker: true, dyn: (E, u, t, lt) => { kitchenDyn('r28')(E); const d = E.sets.kitchen.userData.dyn; d.globe.userData.spin(t, 1); const k = Math.max(0, lt - 0.3); d.toasts.forEach((tt, i) => { tt.position.y = 0.16 + Math.max(0, k * 3.2 - 4.9 * k * k) + 0.0; tt.rotation.z = k * (i ? 6 : -5); }); },
    cam: { p: [-1.4, 1.3, -1.6], t: [-2.2, 1.1, -2.7], fov: 34, shake: 0.6 }, ui: [{ type: 'sfx', text: 'TCHAC !', x: 0.55, y: 0.3, at: 0.3, dur: 0.8, size: 110 }] });
  sh(31, 0, { id: 'pouf1', set: 'kitchen', cast: argue({ toi: { pose: 'grab2', r: 25, expr: 'dizzy' }, maman: { pose: 'grab2', r: -95, expr: 'dizzy' } }), dyn: kitchenDyn('r28'), puff: { p: [0.6, 1.0, 0.1], r: 2.2, dur: 1.1 }, cam: { p: [0.45, 1.6, 3.4], t: [0.6, 1.0, 0.0], fov: 36, spin: 360, shake: 1.5 },
    ui: [{ type: 'flash', at: 0, dur: 0.45 }, { type: 'sfx', text: 'POUF !', x: 0.5, y: 0.45, at: 0.05, dur: 1.2, size: 180, color: '#ffd23a' }] });

  // ================= DISCOVERY =================
  const sw = (o = {}) => kBase({ toi: { p: [-0.3, -0.65], r: 25, pose: 'holdChest', expr: 'strict', at: 'maman', ...(o.toi || {}) }, maman: { p: [1.55, 0.35], r: -100, pose: 'idle', expr: 'deadpan', at: 'toi', ...(o.maman || {}) }, lila: { expr: 'shocked', ...(o.lila || {}) } });
  const globeT = { globe: { on: 'toi', hand: 'R', off: [0.06, -0.12, 0.08] } };
  sh(32, 0, { id: 'blink', set: 'kitchen', cast: sw({ maman: { expr: 'sleepy', blink: undefined, at: 'cam' } }), props: globeT, dyn: kitchenDyn('r28', false), cam: on('maman', 1.1, -10, { fov: 30 }) });
  sh(32, 0.35, { id: 'nails', set: 'kitchen', cast: sw({ maman: { pose: { ...POSES.holdUpR, armR: [104, -14, 0, 78, -30], handR: 0 }, expr: 'shocked', head: [14, -22, 0] } }), props: globeT, dyn: kitchenDyn('r28', false), cam: on('maman', 0.95, -28, { fov: 30, ty: -0.12 }),
    ui: [{ type: 'label', text: 'VERNIS ROUGE ?!', x: 0.7, y: 0.2, L: 32, f: 0.62, until: 'line', bg: '#d0203a' }] });
  sh(33, 0, { id: 'look-down', set: 'kitchen', cast: sw({ maman: { pose: 'lookDown', expr: 'shocked', head: [10, 0, 0] } }), props: globeT, dyn: kitchenDyn('r28', false),
    cam: { p: [2.5, 1.5, 0.7], t: [1.55, 1.3, 0.35], p2: [2.4, 0.6, 0.65], t2: [1.55, 0.25, 0.35], fov: 32 },
    ui: [{ type: 'label', text: 'TAILLEUR', x: 0.3, y: 0.3, L: 33, f: 0.2, dur: 1.4 }, { type: 'label', text: 'COLLANTS', x: 0.7, y: 0.5, L: 33, f: 0.4, dur: 1.4 }, { type: 'label', text: 'TALONS (AÏE)', x: 0.4, y: 0.72, L: 33, f: 0.62, dur: 1.8, bg: '#d0203a' }] });
  sh(34, 0, { id: 'my-body', set: 'kitchen', cast: sw({ toi: { expr: 'strict' } }), props: globeT, dyn: kitchenDyn('r28', false), cam: { ots: ['maman', 'toi'], side: 1, back: 0.9, fov: 32, a: 0.15 } });
  sh(34, 0.45, { id: 'brows', set: 'kitchen', cast: sw({ toi: { expr: 'strict', at: 'cam' } }), props: globeT, dyn: kitchenDyn('r28', false), cam: on('toi', 0.9, 20, { fov: 28, a: 0.1 }),
    ui: [{ type: 'label', text: 'SOURCILS DE MAMAN', x: 0.5, y: 0.14, L: 34, f: 0.6, until: 'line', bg: '#6d2a6b' }] });
  sh(35, 0, { id: 'qu-as-tu-fait', set: 'kitchen', cast: sw({ toi: { pose: 'scold', expr: 'angry' } }), props: { globe: { on: 'toi', hand: 'L', off: [-0.06, -0.12, 0.08] } }, dyn: kitchenDyn('r28', false), cam: on('toi', 1.3, 30, { fov: 30, shake: 0.4 }) });
  sh(36, 0, { id: 'ta-voix', set: 'kitchen', cast: sw({ toi: { pose: 'crossed', expr: 'strict' } }), props: {}, dyn: kitchenDyn('r28', false), cam: { p: [0.6, 1.45, 3.3], t: [0.6, 1.2, -0.1], fov: 34, a: 0.1 } });
  sh(37, 0, { id: 'pas-moi', set: 'kitchen', cast: sw({ maman: { pose: 'stopR', expr: 'worried' } }), dyn: kitchenDyn('r28', false), cam: on('maman', 1.2, -25, { fov: 30 }) });
  sh(38, 0, { id: 'sa-voix', set: 'kitchen', cast: sw({ maman: { pose: 'cheeks', expr: 'shocked' } }), dyn: kitchenDyn('r28', false), cam: on('maman', 1.0, -5, { fov: 30, a: 0.15 }) });
  sh(38, 0.55, { id: 'spoon-drop', set: 'kitchen', cast: sw({ lila: { pose: SP('holdR'), expr: 'shocked', at: 'maman' } }), props: { spoon: (u) => u < 0.3 ? { on: 'lila', hand: 'R' } : { p: [0.62, 0.95 - Math.min(0.16, (u - 0.3) * 0.8), -0.15], rot: [90, 0, 30] } }, dyn: kitchenDyn('r28', false), cam: on('lila', 0.95, -15, { fov: 30 }),
    ui: [{ type: 'sfx', text: 'CLING', x: 0.6, y: 0.75, at: 0.45, dur: 0.6, size: 80 }] });
  sh(39, 0, { id: 'loto', set: 'kitchen', cast: sw({ lila: { expr: 'suspicious', at: 'maman' } }), dyn: kitchenDyn('r28', false), cam: on('lila', 1.1, 20, { fov: 30 }) });
  sh(39, 0.5, { id: 'loto-face', set: 'kitchen', cast: sw({ maman: { expr: 'joy', pose: 'cheer', at: 'cam' } }), dyn: kitchenDyn('r28', false), cam: on('maman', 1.2, 35, { fov: 30, a: 0.12 }),
    ui: [{ type: 'sfx', text: '★ JACKPOT ★', x: 0.5, y: 0.2, at: 0.1, dur: 1.2, size: 90, color: '#ffd23a' }] });
  sh(40, 0, { id: 'label-globe', set: 'kitchen', cast: sw({ toi: { pose: 'holdUpR', expr: 'suspicious', head: [20, 0, 0] } }), props: { globe: { on: 'toi', hand: 'R', off: [0.0, -0.12, 0.1], rot: [150, 0, 0] } }, dyn: kitchenDyn('r28', false), cam: on('toi', 0.8, 35, { fov: 30, ty: -0.25 }) });
  sh(41, 0, { id: 'mamie-note', set: 'kitchen', cast: sw(), dyn: kitchenDyn('r28', false), cam: { p: [0.6, 1.45, 3.3], t: [0.6, 1.2, -0.1], fov: 34 },
    ui: [{ type: 'note', at: 0, until: 'line', L: 41, paper: '#f6ecd2', ink: '#6a3a2a', rot: 3, title: 'Mes chéris,', lines: [{ text: 'Pour revenir :', at: 0.2 }, { text: 'dites la même phrase,', at: 0.8 }, { text: 'au même moment.', at: 1.8 }, { text: 'Et pensez-la vraiment ♥', at: 3.0, color: '#c0203a' }] }] });
  sh(42, 0, { id: 'un-deux', set: 'kitchen', cast: sw({ toi: { pose: 'pointUpR', expr: 'determined' } }), dyn: kitchenDyn('r28', false), cam: on('toi', 1.3, 20, { fov: 30 }),
    ui: [{ type: 'sfx', text: '1… 2… 3…', x: 0.7, y: 0.25, L: 42, f: 0.55, dur: 1.5, size: 90 }] });
  sh(43, 0, { id: 'bonjour', set: 'kitchen', cast: sw({ toi: { pose: 'idle', expr: 'happy', mouth: (u) => u < 0.2 ? 0.5 : 0 }, maman: { pose: 'idle', expr: 'happy', mouth: (u) => u < 0.2 ? 0.5 : 0 } }), dyn: kitchenDyn('r28', false), cam: { p: [0.6, 1.4, 2.8], t: [0.6, 1.25, -0.1], fov: 32 },
    ui: [{ type: 'bubble', text: 'Bonjour !', at: 'toi', at_: 0, dur: 0.9 }, { type: 'bubble', text: 'Bonjour !', at: 'maman', dur: 0.9 }] });
  sh(43, 0.35, { id: 'rien', set: 'kitchen', cast: sw({ toi: { pose: 'idle', expr: 'deadpan' }, maman: { pose: 'idle', expr: 'deadpan' } }), dyn: kitchenDyn('r28', false), cam: { p: [0.6, 1.4, 2.6], t: [0.6, 1.25, -0.1], fov: 32, hand: 0 },
    ui: [{ type: 'label', text: '0 % SINCÈRE', x: 0.5, y: 0.15, L: 43, f: 0.55, until: 'line', bg: '#d0203a' }] });
  sh(44, 0, { id: 'vibre', set: 'kitchen', cast: sw({ maman: { pose: 'phone', expr: 'worried' } }), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('r28', false), cam: on('maman', 0.9, 50, { fov: 30, shake: 0.25 }) });
  sh(44, 0.3, { id: 'agenda-phone', set: 'kitchen', cast: sw({ maman: { pose: 'phone', expr: 'worried' } }), dyn: kitchenDyn('r28', false), cam: { p: [0.6, 1.4, 2.6], t: [0.6, 1.25, -0.1], fov: 32 },
    ui: [{ type: 'phone', title: 'Agenda', avatar: '#2a7a3a', subtitle: 'Aujourd\'hui', at: 0, until: 'line', L: 44, msgs: [{ text: '9h00 : Réunion avec le directeur', at: 0.4 }, { text: '18h00 : Réunion parents-profs', at: 2.2 }] }] });
  sh(45, 0, { id: 'ordres', set: 'kitchen', cast: sw({ toi: { pose: 'scold', expr: 'strict' } }), dyn: kitchenDyn('r28', false), cam: on('toi', 1.3, 25, { fov: 30 }) });
  sh(45, 0.55, { id: 'touche-rien', set: 'kitchen', cast: sw({ toi: { pose: 'pointR', expr: 'angry' } }), dyn: kitchenDyn('r28', false), cam: { ots: ['maman', 'toi'], side: -1, fov: 30, a: 0.15 } });
  sh(46, 0, { id: 'nod', set: 'kitchen', cast: sw({ maman: { expr: 'deadpan', nod: 1.6 } }), dyn: kitchenDyn('r28', false), cam: { ots: ['toi', 'maman'], side: -1, fov: 30 } });
  sh(46, 0.55, { id: 'lila-worried', set: 'kitchen', cast: sw({ lila: { expr: 'suspicious', at: 'maman' } }), dyn: kitchenDyn('r28', false), cam: on('lila', 0.9, 10, { fov: 30, a: 0.15 }) });

  // ================= OFFICE 1 =================
  const offIn = (u) => ({ p: [5.0, 3.2], to: [1.2, 0.4], walkSpan: [0, 0.85], r: -110, pose: 'idle', expr: 'deadpan' });
  const sandrine = (o = {}) => ({ p: [2, -1.0], r: -20, ...sit('sandrine'), expr: 'nervous', at: 'maman', ...o });
  sh(70, 0, { id: 'office-enter', set: 'office', cast: { maman: offIn(), sandrine: sandrine() }, extras: officeWorkers(-30), dyn: officeDyn(), cam: { p: [-2.5, 1.9, 5.0], t: [2.0, 1.0, 0.5], p2: [-1.6, 1.7, 4.0], fov: 34 } });
  sh(70, 0.5, { id: 'office-freeze', set: 'office', cast: { maman: { p: [1.2, 0.4], r: -110, expr: 'deadpan' }, sandrine: sandrine({ expr: 'shocked' }) }, extras: officeWorkers(-20).map(x => ({ ...x, expr: 'shocked' })), dyn: officeDyn(),
    cam: { p: [2.6, 1.55, 3.3], t: [-2.0, 1.0, 0.0], fov: 30, a: 0.06, hand: 0.2 }, ui: [{ type: 'sfx', text: 'GLUPS', x: 0.3, y: 0.3, at: 0.3, dur: 0.8, size: 90 }] });
  sh(71, 0, { id: 'chips', set: 'office', cast: { sandrine: sandrine({ pose: SP('hold2'), expr: 'nervous', at: [1.2, 1.3, 0.4] }) }, props: { chips: { on: 'sandrine', hand: 'R', off: [0, -0.12, 0.06] } }, dyn: officeDyn(), cam: on('sandrine', 0.85, 35, { fov: 30, h: 0.25 }),
    ui: [{ type: 'label', text: 'SANDRINE', x: 0.24, y: 0.82, at: 0.1, dur: 1.6, bg: '#3f9a6a' }] });
  sh(71, 0.55, { id: 'chips-hide', set: 'office', cast: { sandrine: sandrine({ pose: SP('idle', { armR: [30, 10, 0, 20, 0], lean: 20 }), expr: 'worried', at: [2.4, 0.4, -1.4] }) }, dyn: officeDyn(), cam: on('sandrine', 0.95, 45, { fov: 32, h: 0.25 }) });
  sh(72, 0, { id: 'croissants', set: 'office', cast: { maman: { p: [4.9, -2.75], r: 180, pose: 'hold2', pose2: 'idle', at2: 0.7, expr: 'happy' } }, props: { cbox: (u) => u < 0.7 ? { on: 'maman', hand: 'R', off: [0.15, -0.1, 0.12] } : { p: [4.9, 1.12, -3.55] } }, dyn: officeDyn(),
    cam: { p: [3.3, 1.55, -1.9], t: [4.8, 1.05, -3.3], fov: 34, a: 0.12 } });
  sh(73, 0, { id: 'servez-vous', set: 'office', cast: { maman: { p: [4.3, -2.6], r: -65, pose: 'cheer', expr: 'joy', at: 'cam' } }, props: { cbox: { p: [4.9, 1.12, -3.55] } }, extras: officeWorkers(-40), dyn: officeDyn(), cam: on('maman', 1.5, 10, { fov: 32, ty: -0.35 }) });
  sh(74, 0, { id: 'personne', set: 'office', cast: { maman: { p: [4.3, -2.6], r: -65, pose: 'cheer', expr: 'joy' }, sandrine: sandrine({ expr: 'shocked', at: 'maman' }) }, props: { cbox: { p: [4.9, 1.12, -3.55] } }, extras: officeWorkers(-50).map(x => ({ ...x, expr: 'shocked', noIdle: true })), dyn: officeDyn(),
    cam: { p: [-0.5, 1.4, 4.2], t: [1.0, 1.0, 0.0], fov: 32, hand: 0 }, ui: [{ type: 'sfx', text: '…', x: 0.5, y: 0.3, at: 0.1, dur: 1.0 }] });
  sh(74, 0.5, { id: 'leve-main', set: 'office', cast: { sandrine: sandrine({ pose: SP('raiseR'), pose: { ...POSES.sitHand }, expr: 'worried', at: 'cam' }) }, dyn: officeDyn(), cam: on('sandrine', 0.95, 30, { fov: 30, h: 0.25 }) });
  sh(75, 0, { id: 'un-test', set: 'office', cast: { sandrine: sandrine({ pose: { ...POSES.sitHand }, expr: 'worried', at: [4.3, 1.4, -2.6] }) }, dyn: officeDyn(), cam: on('sandrine', 0.8, 35, { fov: 28, h: 0.2 }) });
  sh(76, 0, { id: 'garnier-in', set: 'office', cast: { garnier: { p: [5.6, 2.8], to: [3.2, 0.9], walkSpan: [0.1, 0.9], r: -120, pose: 'idle', expr: 'strict' }, maman: { p: [3.6, -1.6], r: 160, expr: 'deadpan', at: 'garnier' } }, extras: officeWorkers(30), dyn: officeDyn(),
    cam: { p: [0.2, 1.4, 3.6], t: [4.0, 1.4, 1.2], fov: 32 }, ui: [{ type: 'label', text: 'M. GARNIER · DIRECTEUR', x: 0.68, y: 0.84, at: 0.3, dur: 2.0, bg: '#5a6170' }] });
  sh(77, 0, { id: 'excel', set: 'office', cast: { garnier: { p: [3.2, 0.9], r: -150, pose: 'scold', expr: 'angry', at: 'maman' }, maman: { p: [3.0, -0.6], r: 10, expr: 'nervous', at: 'garnier' } }, dyn: officeDyn(), cam: on('garnier', 1.2, 35, { fov: 30, shake: 0.5 }) });
  const momDesk = (o = {}) => ({ p: [-1, -0.95], r: 180, ...sit('maman'), pose: SP('typing'), expr: 'deadpan', ...o });
  sh(78, 0, { id: 'computer', set: 'office', cast: { maman: momDesk() }, dyn: officeDyn('L:'), cam: { p: [0.4, 1.7, -0.1], t: [-1.0, 1.1, -1.5], fov: 34, a: 0.1 } });
  sh(78, 0.5, { id: 'mdp', set: 'office', cast: { maman: momDesk() }, dyn: officeDyn('L:'), cam: { p: [-0.35, 1.6, -0.55], t: [-1.0, 1.12, -1.75], fov: 30, a: 0.15 }, ui: [{ type: 'password', text: '', at: 0.1, until: 'line', L: 78 }] });
  sh(79, 0, { id: 'mdp-hugo', set: 'office', cast: { maman: momDesk({ expr: 'determined' }) }, dyn: officeDyn('L:XHugo'), cam: on('maman', 1.0, 55, { fov: 30, h: 0.15 }),
    ui: [{ type: 'password', text: 'Hugo', state: 'bad', L: 79, f: 0, dur: 1.9, typeDur: 0.4 }, { type: 'password', text: 'regle27', state: 'bad', L: 79, f: 0.48, until: 'line', typeDur: 0.5 }] });
  sh(80, 0, { id: 'mdp-ok', set: 'office', cast: { maman: momDesk({ expr: 'surprised' }) }, dyn: officeDyn('L:OK'), cam: { p: [-1.65, 1.6, -0.55], t: [-1.0, 1.12, -1.75], fov: 30, a: 0.15 },
    ui: [{ type: 'password', text: '(ton prénom)', state: 'ok', L: 80, f: 0, until: 'line', typeDur: 0.6 }] });
  sh(81, 0, { id: 'information', set: 'office', cast: { maman: momDesk({ expr: 'deadpan', over: { blush: 0.8 }, pose: SP('idle') }) }, dyn: officeDyn('excel'), cam: on('maman', 1.3, -55, { fov: 28, d2: 0.9, hand: 0.3, h: 0.15 }) });

  // ================= SCHOOL 1 =================
  const classKids = kidsClass([[-0.32, -0.43], [0.32, -0.43]]);
  const tCls = (o = {}) => ({ p: [-0.32, -0.42], r: 180, ...sit('toi', 0.5), expr: 'determined', ...o });
  const sami = (o = {}) => ({ p: [0.32, -0.42], r: 180, ...sit('sami', 0.5), expr: 'smug', ...o });
  const profB = (o = {}) => ({ p: [-1.4, -3.3], r: 10, pose: 'idle', expr: 'deadpan', ...o });
  sh(82, 0, { id: 'college', set: 'classroom', cast: { toi: tCls(), sami: sami(), prof: profB() }, extras: classKids, dyn: classDyn(), cam: { p: [2.8, 2.4, 4.8], t: [-0.5, 1.0, -1.5], p2: [2.0, 2.0, 3.8], fov: 34 } });
  sh(83, 0, { id: 'main-levee', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand }, expr: 'determined', at: 'prof' }), sami: sami({ at: 'toi' }), prof: profB({ at: 'toi' }) }, extras: classKids, dyn: classDyn(), cam: { p: [-0.6, 1.5, -2.6], t: [-0.1, 1.2, -0.4], fov: 32, a: 0.1 } });
  sh(83, 0.5, { id: 'pas-question', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand }, expr: 'determined', hop: 3 }), sami: sami({ at: 'toi', expr: 'suspicious' }), prof: profB({ pose: 'shrug', expr: 'deadpan', at: 'toi' }) }, extras: classKids, dyn: classDyn(), cam: on('prof', 2.0, 0, { fov: 30, wide: true }) });
  sh(84, 0, { id: 'qui-veut', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand } }), sami: sami(), prof: profB({ pose: 'presentR', at: 'cam' }) }, extras: classKids, dyn: classDyn(), cam: on('prof', 1.4, 0, { fov: 30 }) });
  sh(85, 0, { id: 'au-tableau', set: 'classroom', cast: { toi: { p: [-0.3, -0.5], to: [0.6, -3.55], walkSpan: [0, 0.35], r: 180, pose: 'idle', pose2: 'writeBoard', at2: 0.4, expr: 'determined', walk: 1.6 }, sami: sami({ at: 'toi', expr: 'shocked' }), prof: profB({ at: 'toi', expr: 'surprised' }) }, extras: classKids,
    props: { chalk: { on: 'toi', hand: 'R', off: [0, -0.1, 0.03] } }, dyn: classDyn(), cam: { p: [2.6, 1.6, -0.5], t: [0.4, 1.4, -3.6], fov: 32 }, ui: [{ type: 'sfx', text: 'ZOUM', x: 0.3, y: 0.4, at: 0.05, dur: 0.6, size: 100 }] });
  sh(86, 0, { id: 'sami-robot', set: 'classroom', cast: { toi: { p: [0.6, -3.55], r: 180, pose: 'writeBoard', expr: 'determined' }, sami: sami({ expr: 'suspicious', at: 'toi' }), prof: profB() }, extras: classKids, dyn: classDyn(), cam: on('sami', 1.2, 20, { fov: 30 }),
    ui: [{ type: 'label', text: '🤖 ROBOT ?', at: 'sami', L: 86, f: 0.55, until: 'line', bg: '#5a6a8a' }] });
  sh(87, 0, { id: 'mange-quoi', set: 'classroom', cast: { toi: tCls({ expr: 'strict', at: 'sami' }), sami: sami({ expr: 'suspicious', at: 'toi', pose: SP('think') }), prof: profB() }, extras: classKids, dyn: classDyn(), cam: on('sami', 1.2, -25, { fov: 30 }) });
  const cant = (o = {}) => ({ sami: { p: [-2.6, 1.65], r: 180, ...sit('sami', 0.51), pose: SP('presentR'), expr: 'smug', at: 'toi', ...(o.sami || {}) }, toi: { p: [-2.6, 0.15], r: 0, ...sit('toi', 0.51), expr: 'deadpan', at: 'sami', ...(o.toi || {}) } });
  const cantExtras = [{ kind: 'kid', i: 5, p: [-3.4, 0.15], r: 0, ...sit('toi', 0.51) }, { kind: 'kid', i: 6, p: [-1.0, 1.65], r: 180, ...sit('toi', 0.51) }, { kind: 'kid', i: 7, p: [2.0, 0.15], r: 0, ...sit('toi', 0.51) }, { kind: 'kid', i: 8, p: [1.2, 1.65], r: 180, ...sit('toi', 0.51) }, { kind: 'kid', i: 9, p: [-1.8, 0.15], r: 0, ...sit('toi', 0.51) }];
  sh(88, 0, { id: 'cantine', set: 'canteen', cast: cant(), extras: cantExtras, cam: { p: [0.6, 2.2, 4.4], t: [-2.4, 0.9, 0.9], p2: [-0.2, 1.8, 3.6], fov: 34 } });
  sh(88, 0.35, { id: 'revise', set: 'canteen', cast: cant(), extras: cantExtras, cam: on('sami', 1.2, 45, { fov: 30 }), ui: [{ type: 'label', text: 'RÉVISE EN CACHETTE', x: 0.5, y: 0.15, L: 88, f: 0.35, dur: 1.6, bg: '#2a6a3a' }] });
  sh(88, 0.68, { id: 'ficher', set: 'canteen', cast: cant({ toi: { expr: 'surprised' } }), extras: cantExtras, cam: on('toi', 1.15, 25, { fov: 30 }), ui: [{ type: 'label', text: 'FAIT SEMBLANT DE S\'EN FICHER', x: 0.5, y: 0.15, L: 88, f: 0.68, until: 'line', bg: '#5a3a8a' }] });
  sh(89, 0, { id: 'aide-ines', set: 'classroom', cast: { ines: { p: [0.32, 1.33], r: 180, ...sit('ines', 0.5), expr: 'happy', at: 'cam', pose: SP('waveR') } }, extras: classKids.slice(0, 6), dyn: classDyn(), cam: on('ines', 1.2, 15, { fov: 30, a: 0.12 }), tint: 'rgba(255,120,180,0.10)',
    ui: [{ type: 'label', text: '♥ INÈS', at: 'ines', L: 89, f: 0.6, until: 'line', bg: '#e85a9a' }] });
  sh(90, 0, { id: 'qui-ines', set: 'canteen', cast: cant({ toi: { expr: 'suspicious', lean: 10 } }), extras: cantExtras, cam: on('toi', 1.0, 15, { fov: 28, a: 0.15 }) });
  sh(91, 0, { id: 'trois-mois', set: 'canteen', cast: cant({ sami: { pose: SP('facepalm'), expr: 'deadpan' } }), extras: cantExtras, cam: on('sami', 1.2, -15, { fov: 30 }) });
  sh(92, 0, { id: '47', set: 'canteen', cast: cant({ toi: { pose: SP('phone'), expr: 'surprised' } }), props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: cantExtras, cam: on('toi', 1.0, 35, { fov: 30 }),
    ui: [{ type: 'phone', title: 'Messages', avatar: '#2f6bff', L: 92, f: 0.25, until: 'line', badge: '47', badgeSub: 'MESSAGES NON LUS', badgeAt: 0.4, msgs: [] }] });
  sh(93, 0, { id: '46-maman', set: 'canteen', cast: cant({ toi: { pose: SP('phone'), expr: 'nervous' } }), extras: cantExtras,
    cam: on('toi', 1.3, -30, { fov: 30 }), ui: [{ type: 'phone', title: 'Maman (46)', avatar: '#6d2a6b', L: 93, f: 0, until: 'line', x: 0.3, msgs: [{ text: 'Tu es arrivé ?', at: 0 }, { text: 'Réponds.', at: 0.15 }, { text: 'Règle 15 !!!', at: 0.3 }, { text: 'Je vois que tu as lu.', at: 0.45 }, { text: '??', at: 0.6 }, { text: '…', at: 0.7 }] }] });

  // ================= OFFICE 2 (meeting) =================
  const meet = (o = {}) => ({
    garnier: { p: [-5.3, 1.3], r: 70, pose: 'presentR', expr: 'strict', at: 'maman', ...(o.garnier || {}) },
    maman: { p: [-3.1, 2.6], r: -100, ...sit('maman'), expr: 'deadpan', at: 'garnier', ...(o.maman || {}) },
    sandrine: { p: [-3.1, 1.7], r: -90, ...sit('sandrine'), expr: 'nervous', at: 'garnier', ...(o.sandrine || {}) },
  });
  const meetX = [{ kind: 'adult', i: 4, p: [-5.0, 3.3], r: 100, ...sit('maman'), expr: 'worried' }, { kind: 'adult', i: 5, p: [-5.0, 2.5], r: 110, ...sit('maman'), expr: 'nervous' }];
  sh(115, 0, { id: 'meeting', set: 'office', cast: meet(), extras: meetX, dyn: (E, u) => officeDyn('excel', 0, Math.min(1, u * 1.6))(E), cam: { p: [-0.8, 1.9, 5.8], t: [-4.8, 1.2, 2.0], p2: [-1.6, 1.7, 4.6], fov: 34 } });
  sh(115, 0.5, { id: 'graph', set: 'office', cast: meet({ garnier: { pose: 'pointR', r: -60, at: [-5.97, 1.6, 2.5] } }), extras: meetX, dyn: (E, u) => officeDyn('excel', 0, Math.min(1, 0.4 + u))(E), cam: { p: [-3.0, 1.6, 2.4], t: [-5.97, 1.5, 2.5], fov: 34, a: 0.15 },
    ui: [{ type: 'sfx', text: '↘ -40 %', x: 0.5, y: 0.25, at: 0.3, dur: 1.4, size: 100, color: '#ff4a4a' }] });
  sh(116, 0, { id: 'baisse', set: 'office', cast: meet({ garnier: { pose: 'scold', expr: 'angry' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: { p: [-3.45, 1.55, 0.55], t: [-5.3, 1.6, 1.3], fov: 30, shake: 0.6, a: 0.12 } });
  sh(117, 0, { id: 'brace', set: 'office', cast: meet({ sandrine: { expr: 'worried', pose: SP('cheeks') } }), extras: meetX.map(x => ({ ...x, expr: 'shocked' })), dyn: officeDyn('excel', 0, 1), cam: { p: [-4.45, 1.62, 1.25], t: [-3.1, 1.32, 1.7], fov: 30, a: 0.1 }, ui: [{ type: 'label', text: 'EXPLOSION DANS 3… 2…', x: 0.5, y: 0.15, at: 0.2, dur: 2.0, bg: '#d0203a' }] });
  sh(117, 0.5, { id: 'calm', set: 'office', cast: meet({ maman: { expr: 'tender' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: { p: [-4.45, 1.65, 3.05], t: [-3.1, 1.35, 2.6], fov: 30, a: 0.14 } });
  sh(118, 0, { id: 'aider', set: 'office', cast: meet({ maman: { expr: 'happy', pose: SP('presentR') } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.15, -10, { fov: 30 }) });
  sh(119, 0, { id: 'blinks', set: 'office', cast: meet({ garnier: { pose: 'idle', expr: 'surprised', noIdle: true } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('garnier', 1.1, 0, { fov: 28, hand: 0 }) });
  sh(119, 0.45, { id: 'chien', set: 'office', cast: meet({ garnier: { pose: 'facepalm', expr: 'cry' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('garnier', 1.4, 25, { fov: 30, a: 0.15 }),
    ui: [{ type: 'bubble', text: 'Mon chien… Biscotte… snif', at: 'garnier', L: 119, f: 0.55, until: 'line' }] });
  sh(120, 0, { id: 'croissant-cry', set: 'office', cast: meet({ sandrine: { expr: 'cry', pose: SP('holdUpR') } }), props: { croissant: { on: 'sandrine', hand: 'R', off: [0, -0.1, 0.05] } }, extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('sandrine', 1.05, -30, { fov: 30 }) });
  sh(121, 0, { id: 'vibre2', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'surprised' } }), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.0, 20, { fov: 30, shake: 0.2 }) });
  sh(121, 0.35, { id: 'msg-from-me', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'deadpan' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.6, 40, { fov: 32 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#13a383', L: 121, f: 0.35, until: 'line', msgs: [{ text: 'C\'est maman.', at: 0.2 }] }] });
  sh(122, 0, { id: 'corde-msg', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'deadpan' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.6, 40, { fov: 32 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#13a383', L: 122, f: 0, until: 'line', msgs: [{ text: 'C\'est maman.', at: 0 }, { text: 'POURQUOI ton prof de sport veut que je grimpe à une CORDE ?', at: 0.2 }] }] });
  sh(123, 0, { id: 'reponse', set: 'office', cast: meet({ maman: { pose: SP('phone2'), expr: 'smug' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.2, -20, { fov: 30 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#13a383', L: 123, f: 0, until: 'line', msgs: [{ text: 'POURQUOI ton prof de sport veut que je grimpe à une CORDE ?', at: 0 }, { text: 'Bon courage 💪', me: true, at: 0.3 }] }, { type: 'rule', head: 'RÈGLE N°15', text: 'Réponse en 1 min 59 ✔', L: 123, f: 0.5, until: 'line', y: 900, border: '#2a9a4a' }] });

  // ================= GYM =================
  const rope = (o = {}) => ({ p: [1.5, 2.3, -1.15], r: 0, pose: 'climb', expr: 'dizzy', noIdle: false, ...o });
  sh(124, 0, { id: 'gym', set: 'gym', cast: { toi: rope({ expr: 'worried' }), sami: { p: [2.6, 0.4], r: -140, pose: 'hips', expr: 'smug', at: 'toi' } }, extras: [{ kind: 'kid', i: 2, p: [-1, 1.5], r: 160, pose: 'crossed' }, { kind: 'kid', i: 3, p: [-2, 1.0], r: 140 }, { kind: 'kid', i: 4, p: [3.5, 1.5], r: -150, pose: 'cheer' }],
    cam: { p: [3.0, 0.5, 3.2], t: [1.5, 2.6, -1.2], p2: [2.6, 0.7, 2.6], fov: 36 }, ui: [{ type: 'label', text: '3 MÈTRES', x: 0.7, y: 0.5, L: 124, f: 0.1, dur: 2.0, bg: '#2a6ad0' }] });
  sh(124, 0.55, { id: 'vertige', set: 'gym', cast: { toi: rope({ expr: 'dizzy' }) }, cam: on('toi', 1.3, 20, { fov: 30, h: 0.4, roll: 8, rollAnim: true }), ui: [{ type: 'sfx', text: 'VERTIGE', x: 0.28, y: 0.3, L: 124, f: 0.82, until: 'line', size: 90, color: '#a8ff7a' }] });
  sh(125, 0, { id: 'descends', set: 'gym', cast: { toi: rope({ expr: 'worried' }), sami: { p: [2.0, 0.0], r: -160, pose: 'hips', expr: 'smug', at: 'toi' } }, cam: on('sami', 1.4, 20, { fov: 30, h: -0.5, ty: 0.2 }) });
  sh(126, 0, { id: 'regle29', set: 'gym', cast: { toi: rope({ expr: 'angry' }), sami: { p: [2.0, 0.0], r: -160, pose: 'hips', expr: 'joy', at: 'toi' } }, cam: { p: [1.6, 3.0, 0.4], t: [1.5, 2.9, -1.25], p2: [2.6, 1.6, 5.0], t2: [1.4, 2.0, -1.2], fov: 34, e: 'out' } });

  // ================= EMOTION =================
  const recess = { hemi: 0.95, sun: 1.6 };
  const noteDesk = (o = {}) => ({ toi: { p: [-0.32, -0.42], r: 180, ...sit('toi', 0.5), pose: SP('typing', { head: [24, 0, 0] }), expr: 'deadpan', ...o } });
  sh(191, 0, { id: 'recre', set: 'classroom', light: recess, cast: noteDesk(), props: { note: { p: [-0.3, 0.75, -0.85], rot: [0, 180, 0] } }, dyn: classDyn(), cam: { p: [-1.6, 1.55, -2.3], t: [-0.32, 1.05, -0.5], p2: [-1.2, 1.45, -1.9], fov: 32 } });
  sh(192, 0, { id: 'liste', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 192, f: 0.2, until: 'line', lines: [] }] });
  sh(193, 0, { id: 'choses', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 193, f: 0, until: 'line', title: 'Choses que j\'aimerais que maman me dise :', lines: [] }] });
  sh(194, 0, { id: 'bravo', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 194, f: 0, until: 'line', title: 'Choses que j\'aimerais que maman me dise :', lines: [{ text: '1. « Bravo. »', at: 0.3 }, { text: '2. « Bravo. »', at: 1.4 }, { text: '3. « Je sais que t\'as essayé. »', at: 2.5, dur: 0.9 }], tear: [300, 200] }] });
  sh(195, 0, { id: 'ferme', set: 'classroom', light: recess, cast: noteDesk({ expr: 'sad', pose: SP('hold2', { head: [10, 0, 0] }) }), props: { note: { on: 'toi', hand: 'R', off: [0.1, -0.1, 0.1], rot: [90, 0, 0] } }, dyn: classDyn(), cam: on('toi', 1.3, 30, { fov: 30 }) });
  sh(195, 0.45, { id: 'pleure', set: 'classroom', light: recess, cast: noteDesk({ expr: 'cry', pose: SP('idle', { head: [12, 0, 0] }) }), dyn: classDyn(), cam: on('toi', 1.0, 12, { fov: 28, a: 0.15, hand: 0.4 }), tint: 'rgba(40,60,140,0.10)' });
  sh(196, 0, { id: 'tiroir', set: 'office', cast: { maman: momDesk({ pose: SP('holdR', { lean: 16 }), expr: 'deadpan', head: [20, 0, 0] }) }, dyn: (E, u) => officeDyn('excel', Math.min(1, u * 2))(E), cam: { p: [0.6, 1.2, -0.2], t: [-0.4, 0.55, -1.5], fov: 32, a: 0.12 } });
  sh(197, 0, { id: 'refus', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'surprised' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.3, 60, { fov: 30, h: 0.2 }),
    ui: [{ type: 'letter', L: 197, f: 0.15, until: 'line', stack: 4, rot: -3 }] });
  sh(198, 0, { id: 'photo', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'sad' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.2, -60, { fov: 30, a: 0.1, h: 0.2 }),
    ui: [{ type: 'photo', L: 198, f: 0.15, until: 'line', rot: -4 }] });
  sh(199, 0, { id: 'photo-back', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'sad' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.1, 60, { fov: 30, h: 0.2 }),
    ui: [{ type: 'photo', L: 199, f: 0.05, until: 'line', rot: 3, back: 'Plus jamais ça\npour mon fils.' }] });
  sh(200, 0, { id: 'comprend', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'sad', at: 'cam' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.3, -55, { fov: 28, d2: 0.85, hand: 0.4, h: 0.2 }) });
  sh(200, 0.6, { id: 'fridge-flash', set: 'kitchen', cast: {}, dyn: kitchenDyn('all'), cam: { p: [0.95, 1.3, -1.2], t: [0.93, 1.28, -2.25], fov: 32, a: 0.2 }, tint: 'rgba(255,220,160,0.18)', tags: false });

  // ================= PARENT-TEACHER MEETING =================
  sh(201, 0, { id: 'soir', set: 'classroom', light: EVE, cast: { prof: hookCast().prof, maman: { p: [0.5, 0.8], to: [-2.4, -1.68], walkSpan: [0, 0.6], r: -120, pose: 'idle', pose2: SP('idle'), at2: 0.75, seatH: seat('maman', 0.53), expr: 'deadpan', faceMove: false } },
    dyn: classDyn('meeting', 0, true), cam: { p: [1.8, 2.0, 3.0], t: [-1.8, 0.9, -2.2], p2: [1.2, 1.8, 2.2], fov: 34 } });
  sh(202, 0, { id: 'cb-quatre', set: 'classroom', light: EVE, cast: hookCast('deadpan'), dyn: hookDyn, cam: on('prof', 1.3, -25, { fov: 28 }) });
  sh(203, 0, { id: 'cb-enorme', set: 'classroom', light: EVE, cast: { ...hookCast(), maman: { ...hookCast().maman, expr: 'joy', pose: SP('shrug') } }, dyn: hookDyn, cam: on('maman', 1.2, 35, { fov: 30 }) });
  sh(204, 0, { id: 'cb-defend', set: 'classroom', light: EVE, cast: hookCast('happy', 'suspicious'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [-1.5, 1.55, -1.2], t: [-2.4, 1.15, -2.9], fov: 32 } });
  sh(205, 0, { id: 'cb-door', set: 'classroom', light: EVE, cast: hookCast('nervous'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [3.5, 1.38, 2.3], t: [4.6, 1.35, 2.6], fov: 32, a: 0.1 } });
  sh(205, 0.4, { id: 'door-open', set: 'classroom', light: EVE, cast: { ...hookCast('surprised'), toi: { p: [5.1, 2.62], to: [-1.75, -1.68], walkSpan: [0.15, 0.85], r: -110, pose: 'idle', pose3: SP('idle'), at3: 0.88, seatH: seat('toi', 0.53), expr: 'determined', faceMove: false, r2: 180, rAt: 0.85 } },
    dyn: (E, u) => { classDyn('meeting', 0, true)(E); E.sets.classroom.userData.dyn.door.rotation.y = -Math.min(1, u * 4) * 1.3; E.cast.prof.glasses.visible = false; }, cam: { p: [0.8, 2.0, 2.6], t: [-1.0, 0.9, -1.0], fov: 36 } });
  const meet3 = (o = {}) => ({ ...hookCast(), toi: { p: [-1.75, -1.68], r: 180, ...sit('toi', 0.53), expr: 'determined', at: 'prof', ...(o.toi || {}) }, maman: { ...hookCast().maman, expr: 'surprised', at: 'toi', ...(o.maman || {}) }, prof: { ...hookCast().prof, ...(o.prof || {}) } });
  const noGl = (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; };
  sh(206, 0, { id: 'je-vais-remonter', set: 'classroom', light: EVE, cast: meet3({ toi: { pose: SP('presentR') } }), dyn: noGl, cam: on('toi', 1.2, -35, { fov: 30 }) });
  sh(206, 0.55, { id: 'mere-raison', set: 'classroom', light: EVE, cast: meet3({ maman: { expr: 'tender' } }), dyn: noGl, cam: on('maman', 1.1, 35, { fov: 30, a: 0.12 }) });
  sh(207, 0, { id: 'regard1', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'toi', expr: 'suspicious' } }), dyn: noGl, cam: { ots: ['maman', 'prof'], side: -1, off: 0.75, fov: 28, hand: 0 } });
  sh(207, 0.33, { id: 'regard2', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'maman', expr: 'suspicious' } }), dyn: noGl, cam: { ots: ['toi', 'prof'], side: 1, off: 0.75, fov: 26, hand: 0 } });
  sh(207, 0.66, { id: 'regard3', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'toi', expr: 'surprised' } }), dyn: noGl, cam: { ots: ['maman', 'prof'], side: -1, off: 0.8, fov: 22, hand: 0, a: 0.25 } });
  sh(208, 0, { id: 'tout-va-bien', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'cam', expr: 'suspicious' }, toi: { expr: 'happy', at: 'maman' }, maman: { expr: 'happy', at: 'toi' } }), dyn: noGl, cam: { p: [-0.3, 1.7, -0.2], t: [-2.1, 1.0, -2.4], p2: [-0.6, 1.6, -0.6], fov: 34 } });

  // ================= STAIRS =================
  const stairs = (o = {}) => ({ toi: { p: [-1.95, 0.3], r: 0, ...sit('toi', 0.92), pose: SP('idle', { head: [10, 0, 0] }), expr: 'sad', ...(o.toi || {}) }, maman: { p: [-1.25, 0.3], r: 0, ...sit('maman', 0.92), pose: SP('holdR'), expr: 'sad', ...(o.maman || {}) } });
  const stDyn = (fl = '3') => (E) => { const d = E.sets.stairs.userData.dyn; if (d._e !== fl) { drawElevator(d.elev, fl); d._e = fl; } };
  sh(209, 0, { id: 'stairs', set: 'stairs', amb: 0.25, cast: stairs(), props: { heels: { on: 'maman', hand: 'R', off: [0, -0.1, 0.06], rot: [0, 90, 0] } }, dyn: stDyn(), cam: { p: [1.4, 1.5, 3.8], t: [-1.5, 1.1, 0.3], p2: [0.8, 1.4, 3.0], fov: 34 } });
  sh(209, 0.55, { id: 'heels', set: 'stairs', amb: 0.25, cast: stairs(), props: { heels: { on: 'maman', hand: 'R', off: [0, -0.1, 0.06], rot: [0, 90, 0] } }, dyn: stDyn(), cam: { p: [-0.6, 1.0, 1.6], t: [-1.2, 0.75, 0.45], fov: 32, a: 0.12 } });
  sh(210, 0, { id: 'liste-lue', set: 'stairs', amb: 0.25, cast: stairs({ toi: { at: 'maman', expr: 'sad' } }), dyn: stDyn(), cam: on('toi', 1.1, 25, { fov: 30 }) });
  sh(211, 0, { id: 'photo-trouvee', set: 'stairs', amb: 0.25, cast: stairs({ maman: { at: 'toi', expr: 'sad', pose: SP('idle') } }), dyn: stDyn(), cam: on('maman', 1.1, -25, { fov: 30 }) });
  sh(214, 0, { id: 'elevator', set: 'stairs', amb: 0.25, cast: stairs({ toi: { at: [1.6, 2.5, -2.9] }, maman: { at: [1.6, 2.5, -2.9], pose: SP('idle') } }), dyn: (E, u) => stDyn(['2', '3', '4', '5', '4', '3', '2'][Math.min(6, Math.floor(u * 7))])(E), cam: { p: [0.2, 1.5, 3.6], t: [-0.6, 1.4, -1.0], fov: 38, hand: 0.2 } });
  sh(214, 0.5, { id: 'elev-ind', set: 'stairs', amb: 0.25, cast: stairs(), dyn: (E, u) => stDyn(['4', '3', '2', '1'][Math.min(3, Math.floor(u * 4))])(E), cam: { p: [1.6, 2.4, -1.8], t: [1.6, 2.55, -2.9], fov: 30, a: 0.1 }, ui: [{ type: 'sfx', text: 'DING', x: 0.7, y: 0.3, at: 0.5, dur: 0.6, size: 80 }] });
  sh(215, 0, { id: 'inspire', set: 'stairs', amb: 0.25, cast: stairs({ toi: { pose: SP('idle', { lean: -10, head: [-10, 0, 0] }), expr: 'closed' }, maman: { pose: SP('idle', { lean: -10, head: [-10, 0, 0] }), expr: 'closed' } }), dyn: stDyn('2'), cam: { p: [-1.6, 2.0, 2.8], t: [-1.6, 1.72, 0.3], p2: [-1.6, 1.98, 2.3], fov: 32 } });
  sh(216, 0, { id: 'fier', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'tender', at: 'maman' }, maman: { expr: 'tender', at: 'toi', pose: SP('idle') } }), dyn: stDyn('2'), cam: { p: [-1.6, 2.0, 2.5], t: [-1.6, 1.75, 0.3], p2: [-1.6, 1.98, 1.95], fov: 30 }, tint: 'rgba(255,190,120,0.10)' });
  sh(218, 0, { id: 'globe-glow', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'surprised', at: [-1.6, 0.95, 0.4] }, maman: { expr: 'surprised', pose: SP('idle'), at: [-1.6, 0.95, 0.4] } }), props: { globe: { p: [-1.6, 0.85, 0.42], spin: 1 } }, dyn: stDyn('2'), cam: { p: [-1.6, 1.1, 1.1], t: [-1.6, 0.95, 0.42], fov: 30, orbit: 40 },
    ui: [{ type: 'swirl', at: 0, until: 'line', L: 218 }] });
  sh(219, 0, { id: 'pouf2', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'dizzy' }, maman: { expr: 'dizzy', pose: SP('idle') } }), puff: { p: [-1.6, 1.2, 0.3], r: 2.0, dur: 1.0 }, dyn: stDyn('2'), cam: { p: [0.2, 1.5, 3.4], t: [-1.6, 1.1, 0.3], fov: 36, spin: -360, shake: 1.2 },
    ui: [{ type: 'flash', at: 0, dur: 0.45 }, { type: 'sfx', text: 'POUF !', x: 0.5, y: 0.45, at: 0.05, dur: 1.1, size: 180, color: '#ffd23a' }] });

  // ================= ENDING =================
  sh(220, 0, { id: 'lendemain', set: 'bedroom', cast: { toi: lying('worried', { look: [0.6, 0] }) }, dyn: bedDyn('06:58'), cam: { p: [-0.8, 0.62, -1.2], t: [-0.78, 0.56, -1.72], fov: 30, a: 0.2 }, tags: false,
    ui: [{ type: 'stamp', text: 'Le lendemain · 6h58', at: 0.1, dur: 3.0 }] });
  sh(220, 0.45, { id: 'door2', set: 'bedroom', cast: { toi: lying('worried'), maman: { p: [2.3, 1.6], to: [-0.55, -0.9], walkSpan: [0.1, 0.95], r: -110, pose: 'idle', expr: 'deadpan', at: 'toi' } }, dyn: bedDyn('06:58'), cam: { p: [-0.6, 1.3, 1.9], t: [2.2, 1.2, 1.4], p2: [-0.9, 1.3, 1.6], t2: [-0.6, 1.2, -0.8], fov: 32 } });
  sh(221, 0, { id: 'bravo-m', set: 'bedroom', cast: { toi: lying('worried'), maman: { p: [-0.55, -0.9], r: -100, pose: 'idle', expr: 'tender', at: 'toi' } }, dyn: bedDyn('06:59'), cam: on('maman', 1.2, 25, { fov: 30, a: 0.12 }) });
  sh(222, 0, { id: 'pour-quoi', set: 'bedroom', cast: { toi: lying('surprised', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'idle', expr: 'happy', at: 'toi' } }, dyn: bedDyn('06:59'), cam: { p: [-1.4, 1.55, -0.75], t: [-1.55, 0.95, -1.6], fov: 28 } });
  sh(223, 0, { id: 'anticipe', set: 'bedroom', cast: { toi: lying('happy', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'crossed', expr: 'proud', at: 'toi' } }, dyn: bedDyn('06:59'), cam: on('maman', 1.3, 30, { fov: 30 }) });
  sh(223, 0.6, { id: 'smile-toi', set: 'bedroom', cast: { toi: lying('joy', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'crossed', expr: 'proud', at: 'toi' } }, dyn: bedDyn('06:59'), cam: { p: [-1.4, 1.5, -0.8], t: [-1.55, 0.95, -1.6], fov: 28, a: 0.1 } });
  sh(224, 0, { id: 'fridge-one', set: 'kitchen', cast: {}, dyn: kitchenDyn('one'), cam: { p: [0.95, 1.35, -0.6], t: [0.93, 1.28, -2.25], p2: [0.93, 1.3, -1.4], fov: 32 }, tags: false,
    ui: [{ type: 'rule', head: 'RÈGLE N°1', text: 'On se parle.', L: 224, f: 0.65, until: 'line', border: '#2a6a3a' }] });
  sh(225, 0, { id: 'regle2', set: 'kitchen', cast: {}, dyn: kitchenDyn('one'), cam: { p: [0.9, 1.1, -1.8], t: [0.88, 1.05, -2.25], fov: 30, a: 0.15 }, tags: false, ui: [{ type: 'rule', head: 'RÈGLE N°2', text: 'Hugo, on s\'en fiche.', at: 0.3, until: 'line', L: 225, border: '#5a5a6a' }] });
  sh(225, 0.55, { id: 'hugo-sad', set: 'studio', cast: { hugo: { p: [0, 0], r: 0, pose: 'lookDown', expr: 'sad' } }, props: { violin: { on: 'hugo', hand: 'R' } }, dyn: hugoDyn('#9aa8c8'), cam: { p: [0, 0.9, 2.2], t: [0, 0.7, 0], fov: 32, a: 0.1 }, tags: false,
    ui: [{ type: 'sfx', text: 'snif', x: 0.66, y: 0.3, at: 0.2, dur: 0.9, size: 80 }] });
  const kEnd = (o = {}) => ({ maman: { p: [1.4, 0.9], r: -150, pose: 'phone', expr: 'happy', ...(o.maman || {}) }, toi: { p: K.toi, r: 0, ...sit('toi'), expr: 'happy', at: 'maman', ...(o.toi || {}) }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'happy', ...(o.lila || {}) } });
  sh(230, 0, { id: 'appel', set: 'kitchen', cast: kEnd(), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('one'), cam: { p: [0.4, 1.6, 3.8], t: [0.6, 1.0, 0.0], fov: 34 }, tags: false,
    ui: [{ type: 'phone', title: 'Mamie Odette', avatar: '#8a5ab8', subtitle: 'Appel vidéo…', L: 230, f: 0.4, until: 'line', msgs: [] }] });
  sh(231, 0, { id: 'mamie', set: 'mamie', cast: { mamie: { p: [0, -1.35], r: 0, ...sit('mamie', 0.6), pose: SP('waveR'), expr: 'smug', at: 'cam' } }, cam: { p: [0, 1.15, 0.6], t: [0, 1.05, -1.35], fov: 34, a: 0.08 }, tags: false,
    ui: [{ type: 'label', text: '● APPEL VIDÉO · MAMIE ODETTE', x: 0.5, y: 0.08, at: 0, bg: '#d0203a', size: 32 }] });
  sh(232, 0, { id: 'blanche', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.0, 0, { fov: 28, d2: 0.75, e: 'out' }), tags: false,
    ui: [{ type: 'flash', at: 0.3, dur: 0.5, max: 0.6 }] });
  sh(233, 0, { id: 'c-etait-toi', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.2, -25, { fov: 30, shake: 0.3 }), tags: false });
  sh(233, 0.45, { id: 'flash-1994', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.2, -25, { fov: 30 }), tags: false, tint: 'rgba(200,160,90,0.25)',
    ui: [{ type: 'photo', L: 233, f: 0.45, until: 'line', rot: 5, x: 0.5, y: 0.5 }] });
  sh(234, 0, { id: 'mamie-wink', set: 'mamie', cast: { mamie: { p: [0, -1.35], r: 0, ...sit('mamie', 0.6), pose: SP('crossed'), expr: 'proud', at: 'cam' } }, cam: { p: [0, 1.12, 0.3], t: [0, 1.08, -1.35], fov: 32, a: 0.12 }, tags: false,
    ui: [{ type: 'label', text: '● APPEL VIDÉO · MAMIE ODETTE', x: 0.5, y: 0.08, at: 0, bg: '#d0203a', size: 32 }] });
  sh(234, 0.6, { id: 'toi-mom-look', set: 'kitchen', cast: kEnd({ maman: { expr: 'surprised', pose: 'phone', at: 'toi' }, toi: { expr: 'smug', at: 'maman' } }), dyn: kitchenDyn('one'), cam: { p: [0.4, 1.6, 3.4], t: [0.6, 1.0, 0.0], fov: 34 }, tags: false });
  const lilaCat = (o = {}) => ({ lila: { p: [1.4, 1.6], r: 90, pose: 'holdUpR', expr: 'smug', at: [2.4, 0.3, 1.6], ...(o.lila || {}) } });
  const catD = (expr = 'smug') => (E, u, t) => { kitchenDyn('one')(E); const c = E.cast.chat; c.root.visible = true; c.root.position.set(2.45, 0, 1.6); c.root.rotation.set(0, Math.PI, 0); c.update({ t, expr }); };
  sh(235, 0, { id: 'lila-globe', set: 'kitchen', cast: lilaCat(), props: { globe: { on: 'lila', hand: 'R', off: [0, -0.1, 0.08] } }, dyn: catD(), cam: { p: [1.9, 0.9, 3.4], t: [1.9, 0.5, 1.5], fov: 32, a: 0.1 }, tags: false });
  sh(236, 0, { id: 'lila-cri', set: 'kitchen', cast: lilaCat({ lila: { expr: 'angry', pose: 'scold' } }), props: { globe: { on: 'lila', hand: 'L', off: [0, -0.1, 0.08] } }, dyn: catD('suspicious'), cam: on('lila', 1.1, 30, { fov: 30, shake: 0.3 }), tags: false });
  sh(236, 0.55, { id: 'chat', set: 'kitchen', cast: lilaCat(), dyn: catD('shocked'), cam: { p: [1.55, 0.55, 2.35], t: [2.45, 0.32, 1.6], fov: 30, a: 0.15 }, tags: false });
  sh(237, 0, { id: 'pouf3', set: 'kitchen', cast: lilaCat({ lila: { expr: 'dizzy' } }), dyn: catD('dizzy'), puff: { p: [1.9, 0.6, 1.6], r: 1.6, dur: 1.0 }, cam: { p: [1.9, 1.0, 3.6], t: [1.9, 0.5, 1.5], fov: 34, spin: 360, shake: 1 }, tags: false,
    ui: [{ type: 'flash', at: 0, dur: 0.4 }, { type: 'sfx', text: 'POUF !', x: 0.5, y: 0.45, at: 0.05, dur: 1.0, size: 180, color: '#ffd23a' }] });
  sh(238, 0, { id: 'cat-room', set: 'bedroom', cast: {}, props: { toybox: { p: [-1.2, 0.0, 0.6] } }, dyn: (E, u, t) => { bedDyn('07:30', false)(E); const o = E.sets.bedroom.position, c = E.cast.chat; c.root.visible = true; c.root.position.set(o.x - 1.55, o.y + 0.64, o.z - 0.6); c.root.rotation.set(0, -Math.PI / 2, 0); c.update({ t, expr: 'proud' }); },
    cam: { p: [0.2, 1.4, 1.6], t: [-1.4, 0.7, -0.7], fov: 34, a: 0.1 }, tags: false, ui: [{ type: 'label', text: 'CHAMBRE RANGÉE ✔', x: 0.5, y: 0.15, at: 0.2, dur: 2.0, bg: '#2a9a4a' }] });
  sh(238, 0.5, { id: 'lila-gamelle', set: 'kitchen', cast: { lila: { p: [2.2, 0.1, 1.6], r: 90, pose: 'crawl', expr: 'joy', noIdle: true } }, props: { bowl: { p: [2.85, 0, 1.6] } }, dyn: kitchenDyn('one'), cam: { p: [3.3, 0.7, 2.7], t: [2.6, 0.3, 1.6], fov: 32, a: 0.12 }, tags: false, ui: [{ type: 'sfx', text: 'CROC CROC', x: 0.3, y: 0.3, at: 0.4, dur: 1.4, size: 100 }] });
  // end card
  sh(238, 1, { o: 0.6, id: 'endcard', set: 'kitchen', cast: { toi: { p: K.toi, r: 0, ...sit('toi'), expr: 'smug', at: 'cam' }, maman: { p: [1.4, 0.4], r: -60, expr: 'happy', pose: 'crossed', at: 'cam' }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'joy', pose: SP('cheer') } }, dyn: kitchenDyn('one'),
    cam: { p: [0.4, 1.5, 3.6], t: [0.5, 1.0, 0.0], p2: [0.4, 1.6, 4.4], fov: 34 }, tags: false,
    ui: [{ type: 'title', text: 'ET VOUS ?', at: 0.3, y: 260, size: 120 }, { type: 'title', text: 'Avec qui tu échangerais ?', at: 0.8, y: 380, size: 70, color: '#ffffff', font: 'Kalam' }] });
  // ======================================================================
  // ======================  v2 : extended scenes  =========================
  // ======================================================================
  const NIGHT = { hemi: 0.45, sun: 0.6, sky: '#7080c0', sunC: '#ffc890', fill: 0.22 };
  const nightK = { light: NIGHT, night: true, amb: 0.12 };
  const balance = { armL: [-10, 62, 0, 24, 0], armR: [-10, 62, 0, 24, 0], handL: 0.1, handR: 0.1, side: 4 };
  const flash = { tint: 'rgba(255,190,120,0.20)', tags: false };
  const studioDyn = hugoDyn;
  const lineDur = (i) => lt(i, 1) - lt(i, 0);
  const D2R = Math.PI / 180;

  // ---------- DECOUVERTE : heels + bedroom smell (47-53) ----------
  sh(47, 0, { id: 'talons-pas', set: 'kitchen', cast: sw({ maman: { p: [1.55, 0.35], to: [1.0, -1.45], walkSpan: [0.0, 0.95], faceMove: true, pose: balance, expr: 'worried', walk: 0.7, at: [1.0, 0.5, -1.6] } }), dyn: kitchenDyn('r28', false),
    cam: { p: [2.6, 0.42, 0.3], t: [1.2, 0.3, -0.75], fov: 36, hand: 1.6 }, ui: [{ type: 'label', text: 'PREMIER TEST : LES TALONS', x: 0.5, y: 0.14, at: 0.1, dur: 2.0, bg: '#6d2a6b' }] });
  sh(47, 0.48, { id: 'glisse', set: 'kitchen', cast: sw({ maman: { p: [1.0, -1.45], r: 20, rx: -14, pose: 'armsUp', expr: 'shocked', at: 'cam' } }), dyn: kitchenDyn('r28', false), cam: on('maman', 1.3, 25, { fov: 32, shake: 1.2, shakeDur: 0.4 }),
    ui: [{ type: 'sfx', text: 'OUPS !', x: 0.72, y: 0.3, at: 0.05, dur: 0.9, size: 130, color: '#ffd23a' }] });
  sh(47, 0.72, { id: 'frigo-grab', set: 'kitchen', cast: sw({ maman: { p: [1.0, -1.7], r: 175, pose: 'grab2', expr: 'nervous', lean: 12 } }), dyn: kitchenDyn('r28', false), cam: { p: [2.3, 1.45, -0.7], t: [0.95, 1.2, -1.9], fov: 32, shake: 0.6, shakeDur: 0.3 } });
  sh(48, 0, { id: 'regles-tombent', set: 'kitchen', cast: sw({ maman: { p: [1.0, -1.55], r: 15, pose: 'cheeks', expr: 'shocked', head: [-15, 0, 0] } }), props: { papers: { p: [1.0, 0, -1.55], spin: (u) => u } }, dyn: kitchenDyn('r28', false),
    cam: { p: [1.7, 1.65, 0.6], t: [1.0, 1.3, -1.55], fov: 34, a: 0.08 }, ui: [{ type: 'sfx', text: 'PAF PAF PAF', x: 0.5, y: 0.2, at: 0.25, dur: 1.4, size: 110 }] });
  sh(49, 0, { id: 'marcher-avec-ca', set: 'kitchen', cast: sw({ maman: { p: [1.0, -1.55], r: 15, pose: 'scold', expr: 'angry', at: 'toi' } }), props: { papers: { p: [1.0, 0, -1.55], spin: 1 } }, dyn: kitchenDyn('r28', false), cam: on('maman', 1.25, 30, { fov: 30 }) });
  sh(50, 0, { id: 'on-souffre', set: 'kitchen', cast: sw({ toi: { pose: 'crossed', expr: 'proud', at: 'maman' } }), dyn: kitchenDyn('r28', false), cam: on('toi', 1.25, 25, { fov: 30 }) });
  sh(50, 0.55, { id: 'elegance', set: 'kitchen', cast: sw({ toi: { pose: 'hips', expr: 'smug', at: 'cam' } }), dyn: kitchenDyn('r28', false), cam: on('toi', 1.0, -15, { fov: 30, a: 0.15 }),
    ui: [{ type: 'label', text: 'AVEC ÉLÉGANCE', at: 'toi', L: 50, f: 0.6, until: 'line', bg: '#6d2a6b' }] });
  const messDyn = bedDyn('07:12', false, true);
  sh(51, 0, { id: 'chambre-porte', set: 'bedroom', cast: { toi: { p: [2.35, 1.6], to: [1.15, 0.75], walkSpan: [0.05, 0.6], r: -120, pose: 'idle', expr: 'deadpan', expr2: 'suspicious', ex2: 0.5, at: [0.2, 0.1, 0.9] } }, dyn: messDyn,
    cam: { p: [-1.3, 1.55, 2.0], t: [1.4, 1.0, 0.2], p2: [-1.0, 1.5, 1.7], fov: 34 } });
  sh(51, 0.38, { id: 'assiettes', set: 'bedroom', cast: {}, dyn: messDyn, cam: { p: [0.75, 0.75, 1.75], t: [0.0, 0.05, 0.55], fov: 30, a: 0.12 }, tags: false,
    ui: [{ type: 'label', text: '3 ASSIETTES', x: 0.5, y: 0.2, at: 0.1, dur: 1.4, bg: '#e07a20' }] });
  sh(51, 0.58, { id: 'chaussette-lampe', set: 'bedroom', cast: {}, dyn: messDyn, cam: { p: [1.55, 1.45, -1.0], t: [2.2, 1.2, -2.0], fov: 28, a: 0.15 }, tags: false,
    ui: [{ type: 'label', text: 'UNE CHAUSSETTE', x: 0.5, y: 0.2, at: 0.1, dur: 1.2, bg: '#e07a20' }] });
  sh(51, 0.8, { id: 'odeur', set: 'bedroom', cast: { toi: { p: [1.15, 0.75], r: -120, pose: 'facepalm', expr: 'dizzy' } }, dyn: messDyn, cam: on('toi', 1.15, 10, { fov: 30 }),
    ui: [{ type: 'stink', x: 0.5, y: 0.95, at: 0, until: 'line' }, { type: 'sfx', text: 'BEURK', x: 0.75, y: 0.25, at: 0.2, dur: 1.0, size: 120, color: '#9ad04a' }] });
  sh(52, 0, { id: 'mort-ici', set: 'bedroom', cast: { toi: { p: [1.15, 0.75], r: -150, pose: 'holdChest', expr: 'shocked', at: 'cam' } }, dyn: messDyn, cam: on('toi', 1.2, -25, { fov: 30, shake: 0.4 }), ui: [{ type: 'stink', x: 0.35, y: 1.0, L: 52, until: 'line' }] });
  sh(53, 0, { id: 'parfum', set: 'bedroom', cast: { maman: { p: [2.3, 1.45], r: -105, pose: 'crossed', expr: 'smug', at: 'toi' }, toi: { p: [1.15, 0.75], r: 60, pose: 'hips', expr: 'deadpan', at: 'maman' } }, dyn: messDyn, cam: on('maman', 1.25, 25, { fov: 30 }),
    ui: [{ type: 'rule', head: 'PARFUM', text: '« Adolescence »', L: 53, f: 0.45, until: 'line', border: '#5a8a3a', y: 830 }] });

  // ---------- TRAJET : bus (54-69) ----------
  const busD = (school = false) => (E, u, t) => busScroll(E, t, school);
  const busAdults = [
    { kind: 'adult', i: 0, p: [-3.6, -0.98], r: -90, ...sit('maman', 0.47), expr: 'sleepy' }, { kind: 'adult', i: 1, p: [-2.6, 0.98], r: -90, ...sit('maman', 0.47), expr: 'deadpan', pose: SP('phone') },
    { kind: 'adult', i: 2, p: [-0.6, -0.54], r: -90, ...sit('maman', 0.47), expr: 'suspicious' }, { kind: 'adult', i: 3, p: [0.4, 0.98], r: -90, ...sit('maman', 0.47), expr: 'sleepy' },
    { kind: 'adult', i: 4, p: [1.4, -0.98], r: -90, ...sit('maman', 0.47), expr: 'deadpan' }, { kind: 'adult', i: 5, p: [2.4, 0.54], r: -90, ...sit('maman', 0.47), expr: 'worried' },
  ];
  const busLook = (expr = 'shocked') => busAdults.map(x => ({ ...x, expr, at: 'maman' }));
  sh(54, 0, { id: 'permis', set: 'studio', cast: { maman: { p: [0, 0], r: 0, pose: 'hold2', expr: 'determined', at: 'cam' } }, props: { pad: { on: 'maman', hand: 'R', off: [-0.12, -0.08, 0.06], rot: [70, 0, 0] } }, dyn: studioDyn('#ffd8a8'),
    cam: { p: [0, 1.45, 2.9], t: [0, 1.25, 0], p2: [0, 1.42, 2.5], fov: 32 }, ui: [{ type: 'label', text: 'PERMIS DE CONDUIRE : ✖', x: 0.5, y: 0.14, L: 54, f: 0.25, dur: 2.2, bg: '#c0203a' }] });
  sh(54, 0.62, { id: 'kart', set: 'studio', cast: { maman: { p: [0, 0], r: 0, pose: 'hold2', expr: 'joy', at: 'cam', shake: 1.5 } }, props: { pad: { on: 'maman', hand: 'R', off: [-0.12, -0.08, 0.06], rot: [70, 0, 0] } }, dyn: studioDyn('#ffe86a'),
    cam: { p: [0.3, 1.5, 1.9], t: [0, 1.4, 0], fov: 30, roll: 6, rollAnim: true }, ui: [{ type: 'sfx', text: 'VROUM !', x: 0.72, y: 0.3, at: 0.1, dur: 1.6, size: 140, color: '#ff6a3a' }] });
  sh(55, 0, { id: 'bus-entre', set: 'bus', cast: { maman: { p: [-4.3, 0.05], to: [-2.1, 0.05], walkSpan: [0.05, 0.95], r: 90, pose: balance, expr: 'worried', walk: 0.7 } }, extras: busAdults, dyn: busD(),
    cam: { p: [3.6, 1.6, 0.15], t: [-2.6, 1.25, 0], p2: [3.0, 1.55, 0.1], fov: 34 }, ui: [{ type: 'label', text: 'LIGNE 42', x: 0.5, y: 0.14, at: 0.2, dur: 1.4, bg: '#2a5aa8' }] });
  sh(55, 0.55, { id: 'talons-bus', set: 'bus', cast: { maman: { p: [-2.6, 0.05], to: [-1.9, 0.05], walkSpan: [0, 1], r: 90, pose: balance, expr: 'worried', walk: 0.8, rx: 4 } }, extras: busAdults, dyn: busD(),
    cam: { p: [-1.0, 0.32, 0.3], t: [-2.1, 0.18, 0.0], fov: 34, hand: 1.8 } });
  sh(56, 0, { id: 'mamie-bus', set: 'bus', cast: { vieille: { p: [-1.35, -0.3], r: -75, pose: 'presentR', expr: 'happy', at: 'maman' }, maman: { p: [-2.05, 0.08], r: 95, pose: 'idle', expr: 'surprised', at: 'vieille' } }, extras: busAdults, dyn: busD(),
    cam: { p: [-0.2, 1.55, 0.95], t: [-1.75, 1.25, -0.1], fov: 32, a: 0.06 }, ui: [{ type: 'bubble', text: 'Asseyez-vous, ma pauvre…', on: 'vieille', L: 56, f: 0.3, until: 'line' }] });
  sh(56, 0.62, { id: 'fatiguee', set: 'bus', cast: { vieille: { p: [-1.35, -0.3], r: -75, pose: 'presentR', expr: 'tender', at: 'maman' }, maman: { p: [-2.05, 0.08], r: 95, pose: 'idle', expr: 'sad', at: 'vieille' } }, extras: busAdults, dyn: busD(), cam: on('maman', 1.05, -40, { fov: 30, a: 0.12 }),
    ui: [{ type: 'label', text: 'TELLEMENT FATIGUÉE', at: 'maman', L: 56, f: 0.65, until: 'line', bg: '#5a6a8a' }] });
  const momBus = (o = {}) => ({ p: [-1.6, -0.54], r: -90, ...sit('maman', 0.47), pose: SP('phone'), expr: 'deadpan', ...o });
  const phB = { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } };
  sh(57, 0, { id: 'sudoku', set: 'bus', cast: { maman: momBus(), vieille: { p: [-1.05, -0.2], r: -90, pose: 'holdUpR', expr: 'happy' } }, props: phB, extras: busAdults, dyn: busD(), cam: on('maman', 1.15, 40, { fov: 30 }),
    ui: [{ type: 'rule', head: 'JEUX INSTALLÉS : 1', text: 'Sudoku — niveau expert', L: 57, f: 0.35, until: 'line', border: '#2a4a8a', y: 840 }] });
  sh(58, 0, { id: 'photos-bebe', set: 'bus', cast: { maman: momBus({ expr: 'surprised' }) }, props: phB, extras: busAdults, dyn: busD(), cam: on('maman', 1.3, 30, { fov: 30 }),
    ui: [{ type: 'phone', title: 'Galerie', subtitle: '4 012 photos', avatar: '#2a9a4a', L: 58, f: 0.05, until: 'line', x: 0.3, badge: '4 000', badgeSub: 'PHOTOS DE BÉBÉ', badgeAt: 0.3, msgs: [] }] });
  sh(58, 0.62, { id: 'tout-nu', set: 'bus', cast: { maman: momBus({ expr: 'shocked', pose: SP('phone2') }) }, props: phB, extras: busAdults, dyn: busD(), cam: on('maman', 0.95, 15, { fov: 28, a: 0.2, hand: 0.4 }),
    ui: [{ type: 'label', text: 'DANS LE BAIN.', x: 0.5, y: 0.16, L: 58, f: 0.65, dur: 1.0, bg: '#2a6aa8' }, { type: 'label', text: 'TOUT NU.', x: 0.5, y: 0.27, L: 58, f: 0.85, until: 'line', bg: '#c0203a' }] });
  sh(59, 0, { id: 'garde-ca', set: 'bus', cast: { maman: momBus({ expr: 'angry', pose: SP('scold') }) }, extras: busAdults, dyn: busD(), cam: on('maman', 1.15, 35, { fov: 30, shake: 0.8, shakeDur: 0.5 }),
    ui: [{ type: 'sfx', text: '?!', x: 0.8, y: 0.3, at: 0.1, dur: 1.2, size: 170 }] });
  sh(60, 0, { id: 'bus-se-retourne', set: 'bus', cast: { maman: momBus({ expr: 'nervous', pose: SP('idle') }) }, extras: busLook('shocked'), dyn: busD(), cam: { p: [-4.4, 1.7, 0.3], t: [0.4, 1.05, 0], p2: [-4.0, 1.65, 0.25], fov: 36 } });
  sh(60, 0.55, { id: 'voix-42', set: 'bus', cast: { maman: momBus({ expr: 'nervous', pose: SP('idle'), look: [0.6, 0] }) }, extras: busLook('suspicious'), dyn: busD(), cam: on('maman', 1.05, 45, { fov: 28, a: 0.12 }),
    ui: [{ type: 'label', text: 'VOIX DE 42 ANS', at: 'maman', L: 60, f: 0.6, until: 'line', bg: '#6d2a6b' }] });
  // school bus
  const kidsBus = [
    { kind: 'kid', i: 0, p: [0.4, 0.98], r: -90, ...sit('toi', 0.47), expr: 'happy' }, { kind: 'kid', i: 1, p: [1.4, -0.54], r: -90, ...sit('toi', 0.47), expr: 'smug' },
    { kind: 'kid', i: 2, p: [0.4, -0.54], r: -90, ...sit('toi', 0.47), expr: 'sleepy' }, { kind: 'kid', i: 3, p: [-0.6, -0.54], r: -90, ...sit('toi', 0.47), expr: 'deadpan' },
    { kind: 'kid', i: 4, p: [-0.6, 0.98], r: -90, ...sit('toi', 0.47), expr: 'suspicious' }, { kind: 'kid', i: 9, p: [0.4, -0.98], r: -90, ...sit('toi', 0.47), expr: 'happy' },
    { kind: 'kid', i: 10, p: [1.4, 0.54], r: -90, ...sit('toi', 0.47), expr: 'sleepy' }, { kind: 'kid', i: 11, p: [2.4, -0.54], r: -90, ...sit('toi', 0.47), expr: 'deadpan' },
  ];
  const sBus = (o = {}) => ({ sami: { p: [-1.6, 0.54], r: -90, ...sit('sami', 0.47), expr: 'smug', at: 'toi', ...(o.sami || {}) }, toi: { p: [-1.6, -0.54], r: -90, ...sit('toi', 0.47), expr: 'happy', at: 'sami', ...(o.toi || {}) } });
  sh(61, 0, { id: 'bus-scolaire', set: 'bus', cast: { sami: sBus().sami, toi: { p: [-4.3, 0.0], to: [-2.1, 0.05], walkSpan: [0.05, 0.9], r: 90, pose: 'idle', expr: 'happy', walk: 1 } }, extras: kidsBus, dyn: busD(true),
    cam: { p: [3.6, 1.5, -0.15], t: [-2.6, 1.05, 0.2], p2: [3.0, 1.45, -0.1], fov: 34 }, ui: [{ type: 'label', text: 'BUS SCOLAIRE', x: 0.5, y: 0.14, at: 0.2, dur: 1.5, bg: '#e0a020', color: '#161c55' }] });
  sh(61, 0.6, { id: 'cote-sami', set: 'bus', cast: sBus({ toi: { expr: 'happy', at: 'cam' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.3, 1.5, -0.25], t: [-1.6, 1.02, 0.05], fov: 36, a: 0.06 } });
  sh(62, 0, { id: 'wesh', set: 'bus', cast: sBus({ sami: { pose: SP('waveR'), expr: 'joy' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.2, 1.42, 0.78], t: [-1.6, 1.18, 0.56], fov: 26, a: 0.08 } });
  sh(63, 0, { id: 'bonjour-samuel', set: 'bus', cast: sBus({ toi: { pose: SP('presentR'), expr: 'happy' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.2, 1.42, -0.78], t: [-1.6, 1.15, -0.56], fov: 26, a: 0.08 } });
  sh(64, 0, { id: 'sami-fige', set: 'bus', cast: sBus({ sami: { pose: SP('waveR'), expr: 'shocked', noIdle: true, gest: false } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.2, 1.42, 0.78], t: [-1.6, 1.18, 0.56], fov: 24, hand: 0, a: 0.2 },
    ui: [{ type: 'label', text: '« SAMUEL » ?!', at: 'sami', L: 64, f: 0.15, until: 'line', bg: '#e07a20' }] });
  sh(65, 0, { id: 'delire', set: 'bus', cast: sBus({ sami: { pose: SP('shrug'), expr: 'suspicious' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.6, 1.5, 0], t: [-1.6, 1.1, 0], fov: 38 } });
  sh(66, 0, { id: 'cours-accelere', set: 'bus', cast: sBus({ sami: { pose: SP('pointUpR'), expr: 'smug' }, toi: { pose: SP('hold2'), expr: 'determined' } }), props: { carnet: { on: 'toi', hand: 'R', off: [0, -0.1, 0.08], rot: [80, 0, 0] } }, extras: kidsBus, dyn: busD(true), cam: { p: [-3.6, 1.5, 0], t: [-1.6, 1.1, 0], fov: 38 },
    ui: [{ type: 'rule', head: 'LEÇON N°1', text: '« Je suis en PLS »', L: 66, f: 0.45, until: 'line', border: '#e07a20', y: 840 }] });
  sh(67, 0, { id: 'en-pls', set: 'bus', cast: sBus({ toi: { pose: SP('think'), expr: 'determined' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.2, 1.42, -0.78], t: [-1.6, 1.15, -0.56], fov: 26, a: 0.08 } });
  sh(67, 0.45, { id: 'cringe', set: 'bus', cast: sBus({ toi: { pose: SP('shrug'), expr: 'happy' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.2, 1.42, -0.78], t: [-1.6, 1.15, -0.56], fov: 24, a: 0.15 },
    ui: [{ type: 'label', text: 'TRÈS CRINGE ?', at: 'toi', L: 67, f: 0.6, until: 'line', bg: '#6a4ac8' }] });
  sh(68, 0, { id: 'mon-frere', set: 'bus', cast: sBus({ sami: { pose: SP('cheer'), expr: 'joy' }, toi: { expr: 'proud' } }), extras: kidsBus, dyn: busD(true), cam: { p: [-3.6, 1.5, 0], t: [-1.6, 1.1, 0], fov: 38, shake: 0.3 } });
  sh(69, 0, { id: 'carnet', set: 'bus', cast: sBus({ toi: { pose: SP('hold2', { head: [24, 0, 0] }), expr: 'determined', at: null } }), props: { carnet: { on: 'toi', hand: 'R', off: [0.08, -0.1, 0.08], rot: [80, 0, 0] } }, extras: kidsBus, dyn: busD(true),
    cam: { p: [-3.0, 1.5, -0.75], t: [-1.6, 0.95, -0.58], fov: 30, a: 0.1 },
    ui: [{ type: 'note', title: 'Vocabulaire ado', L: 69, f: 0.15, until: 'line', rot: -2, lines: [{ text: 'wesh = bonjour (?)', at: 0.3 }, { text: 'en PLS = fatiguée', at: 0.9 }, { text: 'cringe = gênant', at: 1.5 }, { text: 'frère = Samuel', at: 2.1, color: '#c0203a' }] }] });

  // ---------- Chef (94-97) ----------
  const chefC = (o = {}) => ({ chef: { p: [-1.8, -2.55], r: 60, pose: 'crossed', expr: 'deadpan', at: 'toi', ...(o.chef || {}) }, toi: { p: [-0.85, -2.15], r: -115, pose: 'holdR', expr: 'strict', at: 'chef', ...(o.toi || {}) } });
  const spoonT = { spoon: { on: 'toi', hand: 'R', off: [0, -0.08, 0.04], rot: [-30, 0, 0] } };
  sh(94, 0, { id: 'gratin', set: 'canteen', cast: chefC(), props: spoonT, extras: cantExtras, cam: { p: [-1.25, 1.6, 0.4], t: [-1.35, 1.2, -2.5], p2: [-1.3, 1.55, -0.2], fov: 34 },
    ui: [{ type: 'label', text: 'GRATIN DU JOUR', x: 0.5, y: 0.14, at: 0.2, dur: 1.6, bg: '#e0a030', color: '#161c55' }] });
  sh(94, 0.55, { id: 'le-chef', set: 'canteen', cast: chefC(), props: spoonT, extras: cantExtras, cam: on('chef', 1.25, -45, { fov: 30 }), ui: [{ type: 'label', text: 'LE CHEF', at: 'chef', L: 94, f: 0.6, until: 'line', bg: '#161c55' }] });
  sh(95, 0, { id: 'manque-legumes', set: 'canteen', cast: chefC({ toi: { pose: 'presentR', expr: 'strict' } }), props: spoonT, extras: cantExtras, cam: on('toi', 1.1, 40, { fov: 30 }) });
  sh(95, 0.6, { id: 'amour', set: 'canteen', cast: chefC({ toi: { pose: 'holdChest', expr: 'tender' } }), extras: cantExtras, cam: on('toi', 1.05, 45, { fov: 30, a: 0.12 }), ui: [{ type: 'label', text: '♥', at: 'toi', L: 95, f: 0.7, until: 'line', bg: '#e85a9a' }] });
  sh(96, 0, { id: 'chef-emu', set: 'canteen', cast: chefC({ chef: { pose: 'holdChest', expr: 'cry' } }), extras: cantExtras, cam: on('chef', 1.0, -45, { fov: 28, a: 0.2, hand: 0.5 }) });
  sh(96, 0.6, { id: 'menu-demain', set: 'canteen', cast: chefC({ chef: { pose: 'cheer', expr: 'joy' } }), extras: cantExtras, cam: { p: [-0.5, 1.8, -0.6], t: [-0.5, 2.1, -3.99], fov: 32, a: 0.1 },
    ui: [{ type: 'rule', head: 'MENU DE DEMAIN', text: 'BROCOLIS', L: 96, f: 0.65, until: 'line', border: '#3a8a2a', y: 760 }] });
  sh(97, 0, { id: 'te-detester', set: 'canteen', cast: chefC({ toi: { r: 160, pose: 'idle', expr: 'happy', at: 'cam' } }), extras: cantExtras.map(x => ({ ...x, expr: 'angry', at: 'toi' })), cam: { p: [-0.6, 1.9, 3.2], t: [-1.2, 1.0, -0.8], p2: [-0.7, 1.75, 2.6], fov: 34 },
    ui: [{ type: 'sfx', text: 'GRRR…', x: 0.25, y: 0.3, at: 0.3, dur: 1.4, size: 110, color: '#9ad04a' }] });

  // ---------- COUR (98-114) ----------
  const ringC = [0.2, -0.7], ringR = 3.4;
  const ring = (exprs = 'suspicious', pose = 'idle', target = 'kevin') => [200, 222, 244, 266, 288, 310, 332, 354].map((a, i) => {
    const x = ringC[0] + Math.cos(a * D2R) * ringR, z = ringC[1] + Math.sin(a * D2R) * ringR;
    return { kind: 'kid', i, p: [x, z], r: Math.atan2(ringC[0] - x, ringC[1] - z) / D2R, pose: i % 3 === 2 && pose === 'idle' ? 'crossed' : pose, expr: Array.isArray(exprs) ? exprs[i % exprs.length] : exprs, at: target };
  });
  const TP = [-1.2, 1.2], KP = [1.3, -0.2], PP = [0.45, -1.05], SP_ = [-2.7, 2.3], IP = [0.35, 2.0];
  const cour = (o = {}) => ({
    kevin: { p: KP, r: -60, pose: 'holdUpR', expr: 'smug', at: 'petit', ...(o.kevin || {}) },
    petit: { p: PP, r: 45, pose: 'armsUp', expr: 'worried', at: 'kevin', ...(o.petit || {}) },
    toi: { p: TP, r: 119, pose: 'idle', expr: 'determined', at: 'kevin', ...(o.toi || {}) },
    sami: { p: SP_, r: 140, pose: 'crossed', expr: 'worried', at: 'toi', ...(o.sami || {}) },
  });
  const capK = { cap: { on: 'kevin', hand: 'R', off: [0, -0.05, 0.08], rot: [0, 0, 180] } };
  const capP = { cap: { on: 'petit', hand: 'head', off: [0, 0.2, 0.02], rot: [-12, 0, 0] } };
  const wideC = { p: [-0.4, 1.75, 6.6], t: [0.3, 1.0, -0.4], fov: 34 };
  sh(98, 0, { id: 'cour', set: 'cour', cast: cour({ toi: { p: [-3.4, 3.4], r: 140 } }), props: capK, extras: ring(), cam: { ...wideC, p2: [-0.3, 1.65, 5.4] },
    ui: [{ type: 'label', text: 'KEVIN, 5e', at: 'kevin', L: 98, f: 0.3, dur: 1.8, bg: '#b8262a' }, { type: 'label', text: 'PETIT 6e', at: 'petit', L: 98, f: 0.65, until: 'line', bg: '#2a7ab0' }] });
  sh(98, 0.7, { id: 'casquette', set: 'cour', cast: cour({ toi: { p: [-3.4, 3.4], r: 140 } }), props: capK, extras: ring(), cam: on('kevin', 1.0, 35, { fov: 30 }) });
  sh(99, 0, { id: 'habitude', set: 'cour', cast: cour({ toi: { p: [-2.4, 2.4], r: 140, pose: 'lookDown', expr: 'sad', at: null } }), props: capK, extras: ring(), cam: on('toi', 1.0, 15, { fov: 30 }), tint: 'rgba(90,100,130,0.28)', tags: false,
    ui: [{ type: 'label', text: 'D\'HABITUDE…', x: 0.5, y: 0.14, at: 0.1, dur: 2.2, bg: '#5a6a8a' }] });
  sh(99, 0.55, { id: 'aux-commandes', set: 'cour', cast: cour({ toi: { p: [-2.4, 2.4], to: TP, walkSpan: [0.1, 1], r: 135, pose: 'idle', expr: 'determined', walk: 1 } }), props: capK, extras: ring(), cam: { p: [-3.6, 0.7, 4.6], t: [-1.6, 1.25, 1.5], fov: 36 },
    ui: [{ type: 'label', text: 'MAMAN AUX COMMANDES', x: 0.5, y: 0.14, at: 0.15, dur: 2.0, bg: '#6d2a6b' }] });
  sh(100, 0, { id: 'rends-casquette', set: 'cour', cast: cour({ toi: { pose: 'pointR', expr: 'strict' }, kevin: { at: 'toi' } }), props: capK, extras: ring(), cam: on('toi', 1.0, 30, { fov: 30 }) });
  sh(100, 0.55, { id: 'excuses', set: 'cour', cast: cour({ toi: { pose: 'scold', expr: 'angry' }, kevin: { at: 'toi', expr: 'suspicious' } }), props: capK, extras: ring(), cam: { ots: ['kevin', 'toi'], side: 1, off: 0.55, fov: 30 } });
  sh(101, 0, { id: 'sinon-quoi', set: 'cour', cast: cour({ kevin: { pose: 'crossed', expr: 'smug', at: 'toi' } }), props: { cap: { on: 'kevin', hand: 'L', off: [0, -0.06, 0.06] } }, extras: ring(), cam: { ots: ['toi', 'kevin'], side: -1, off: 0.55, fov: 30, a: 0.12 } });
  sh(102, 0, { id: 'appelle-mere', set: 'cour', cast: cour({ toi: { pose: 'phone', expr: 'smug' }, kevin: { pose: 'crossed', expr: 'suspicious', at: 'toi' } }), props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: ring(), cam: on('toi', 1.0, -30, { fov: 30 }) });
  sh(102, 0.55, { id: 'yoga', set: 'cour', cast: cour({ toi: { pose: 'phone', expr: 'smug' }, kevin: { pose: 'idle', expr: 'worried', at: 'toi' } }), props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: ring(), cam: on('toi', 0.9, 35, { fov: 30, a: 0.12 }),
    ui: [{ type: 'label', text: 'YOGA LE JEUDI', at: 'toi', L: 102, f: 0.62, until: 'line', bg: '#2a9a8a' }] });
  sh(103, 0, { id: 'kevin-blanc', set: 'cour', cast: cour({ kevin: { pose: 'idle', expr: 'shocked', noIdle: true, at: 'toi' } }), props: { cap: { on: 'kevin', hand: 'R', off: [0, -0.06, 0.06] } }, extras: ring(), cam: on('kevin', 0.95, 30, { fov: 28, d2: 0.75, hand: 0.3 }), tint: 'rgba(255,255,255,0.12)',
    ui: [{ type: 'sfx', text: 'GLOUPS', x: 0.75, y: 0.3, at: 0.2, dur: 1.0, size: 120 }] });
  sh(103, 0.4, { id: 'rend', set: 'cour', cast: cour({ kevin: { r: -135, pose: 'bow', expr: 'worried', at: 'petit' }, petit: { r: 30, pose: 'cheer', expr: 'joy', at: 'cam' } }), props: capP, extras: ring('surprised'), cam: { p: [1.6, 1.2, 2.4], t: [0.9, 0.85, -0.6], fov: 34 },
    ui: [{ type: 'label', text: 'PARDON ×2', x: 0.5, y: 0.14, L: 103, f: 0.75, until: 'line', bg: '#161c55' }] });
  sh(104, 0, { id: 'pas-ma-mere', set: 'cour', cast: cour({ kevin: { pose: 'hold2', expr: 'cry', at: 'toi' }, petit: { pose: 'idle', expr: 'happy' } }), props: capP, extras: ring('surprised'), cam: on('kevin', 1.0, -30, { fov: 30 }) });
  sh(105, 0, { id: 'legende', set: 'cour', cast: cour({ toi: { pose: 'hips', expr: 'proud', at: null, r: 10 }, kevin: { pose: 'lookDown', expr: 'sad' }, petit: { pose: 'cheer', expr: 'joy', at: 'toi' }, sami: { pose: 'cheer', expr: 'joy' } }), props: capP,
    extras: ring(['joy', 'happy', 'shocked'], 'cheer', 'toi'), cam: { p: [-0.9, 0.55, 3.4], t: [-1.2, 1.5, 1.2], p2: [-1.0, 0.6, 3.1], fov: 38 }, ui: [{ type: 'label', text: 'LÉGENDE', x: 0.5, y: 0.14, L: 105, f: 0.4, until: 'line', bg: '#e0a020', color: '#161c55' }] });
  const kevAway = { p: [3.0, -1.8], r: -150, pose: 'lookDown', expr: 'sad' };
  const coIn = (o = {}) => cour({ kevin: kevAway, toi: { at: 'ines', r: 63, expr: 'surprised' }, ...o });
  sh(106, 0, { id: 'ines-arrive', set: 'cour', cast: { ...coIn(), ines: { p: [3.4, 3.4], to: IP, walkSpan: [0.05, 0.9], r: -120, faceMove: true, pose: 'idle', expr: 'happy', at: 'toi', walk: 1 } }, props: capP, extras: ring('happy', 'idle', 'ines'), cam: { p: [-2.6, 1.5, 4.2], t: [0.6, 1.15, 1.8], fov: 34 }, tint: 'rgba(255,140,190,0.08)',
    ui: [{ type: 'label', text: '♥ INÈS', at: 'ines', L: 106, f: 0.45, until: 'line', bg: '#e85a9a' }] });
  const inesC = (o = {}) => ({ ...coIn(o.c || {}), ines: { p: IP, r: -117, pose: 'idle', expr: 'happy', at: 'toi', ...(o.ines || {}) } });
  sh(107, 0, { id: 'trop-classe', set: 'cour', cast: inesC({ ines: { pose: 'holdChest' } }), props: capP, extras: ring('happy', 'idle', 'ines'), cam: on('ines', 1.0, -30, { fov: 30 }) });
  sh(108, 0, { id: 'mission', set: 'cour', cast: inesC({ c: { toi: { at: 'ines', r: 63, expr: 'determined', pose: 'think' } } }), props: capP, extras: ring('happy', 'idle', 'ines'), cam: on('toi', 1.0, 35, { fov: 30 }),
    ui: [{ type: 'label', text: 'MISSION : 3 MOIS', at: 'toi', L: 108, f: 0.55, until: 'line', bg: '#e85a9a' }] });
  sh(109, 0, { id: 'parle-de-toi', set: 'cour', cast: inesC({ c: { toi: { at: 'ines', r: 63, expr: 'tender', pose: 'presentR' } } }), props: capP, extras: ring('happy', 'idle', 'ines'), cam: { ots: ['ines', 'toi'], side: -1, off: 0.5, fov: 30 } });
  sh(110, 0, { id: 'non-non-non', set: 'office', cast: { maman: momDesk({ pose: SP('cheeks'), expr: 'shocked', at: 'cam' }) }, dyn: officeDyn(), cam: on('maman', 1.05, 45, { fov: 30, h: 0.15, shake: 1.0 }),
    ui: [{ type: 'sfx', text: 'NON NON NON !', x: 0.5, y: 0.22, at: 0.1, dur: 1.8, size: 130, color: '#ff4a6a' }] });
  sh(111, 0, { id: 'moi-aussi', set: 'cour', cast: inesC({ ines: { expr: 'joy', pose: 'holdChest' } }), props: capP, extras: ring('happy', 'idle', 'ines'), cam: on('ines', 0.9, -25, { fov: 28, a: 0.12 }), tint: 'rgba(255,140,190,0.10)' });
  sh(112, 0, { id: 'repart', set: 'cour', cast: { ...coIn({ toi: { at: 'ines', r: 63, expr: 'proud', pose: 'hips' } }), ines: { p: IP, to: [3.6, 3.6], walkSpan: [0.1, 0.9], r: 60, faceMove: true, pose: 'idle', expr: 'joy', walk: 1 } }, props: capP, extras: ring('happy', 'idle', 'ines'),
    cam: { p: [-3.0, 1.55, 3.6], t: [0.6, 1.1, 1.8], fov: 34 }, ui: [{ type: 'label', text: '3 MOIS → 12 SECONDES', x: 0.5, y: 0.14, L: 112, f: 0.45, until: 'line', bg: '#e85a9a' }] });
  const samiNear = { p: [-2.3, 2.4], r: 120, pose: 'cheeks', expr: 'shocked', at: 'toi' };
  sh(113, 0, { id: 'genie-malade', set: 'cour', cast: coIn({ sami: samiNear, toi: { at: 'sami', r: -45, expr: 'smug' } }), props: capP, extras: ring('happy'), cam: on('sami', 1.0, 30, { fov: 30 }) });
  sh(114, 0, { id: 'les-deux', set: 'cour', cast: coIn({ sami: { ...samiNear, expr: 'surprised' }, toi: { at: 'sami', r: -45, expr: 'smug', pose: 'crossed' } }), props: capP, extras: ring('happy'), cam: on('toi', 1.0, -35, { fov: 30 }) });

  // ---------- CAFE (127-134) ----------
  const cafe = (o = {}) => ({ maman: { p: [3.1, -3.7], r: 70, pose: 'idle', expr: 'deadpan', at: 'sandrine', ...(o.maman || {}) }, sandrine: { p: [4.3, -3.7], r: -70, pose: 'holdR', expr: 'nervous', at: 'maman', ...(o.sandrine || {}) } });
  const cupS = { cup: { on: 'sandrine', hand: 'R', off: [0, -0.06, 0.04] } };
  sh(127, 0, { id: 'machine-cafe', set: 'office', cast: cafe(), props: cupS, dyn: officeDyn(), cam: { p: [3.8, 1.55, -1.6], t: [3.8, 1.35, -3.9], p2: [3.8, 1.5, -2.1], fov: 32 }, ui: [{ type: 'label', text: 'MACHINE À CAFÉ', x: 0.5, y: 0.14, at: 0.2, dur: 1.6, bg: '#5a3a20' }] });
  sh(128, 0, { id: 'secret', set: 'office', cast: cafe({ sandrine: { lean: 12, expr: 'nervous' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.45, 1.55, -2.45], t: [4.3, 1.38, -3.7], fov: 30 } });
  sh(128, 0.6, { id: 'dragon', set: 'office', cast: cafe({ sandrine: { lean: 12, expr: 'worried' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.5, 1.5, -2.6], t: [4.3, 1.4, -3.7], fov: 26, a: 0.15 },
    ui: [{ type: 'title', text: 'LE DRAGON', L: 128, f: 0.75, until: 'line', y: 300, size: 120, color: '#ff5a3a' }] });
  sh(129, 0, { id: 'dragon-quoi', set: 'office', cast: cafe({ maman: { expr: 'shocked', pose: 'cheeks' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.95, 1.6, -2.45], t: [3.1, 1.5, -3.7], fov: 30, shake: 0.7, shakeDur: 0.4 } });
  sh(130, 0, { id: 'affectueux', set: 'office', cast: cafe({ sandrine: { expr: 'happy', expr2: 'nervous', ex2: 0.6, pose: 'shrug' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.45, 1.55, -2.45], t: [4.3, 1.38, -3.7], fov: 30 } });
  sh(131, 0, { id: 'midi-seule', set: 'office', cast: { maman: momDesk({ pose: SP('holdUpR'), expr: 'deadpan' }) }, props: { croissant: { on: 'maman', hand: 'R', off: [0, -0.1, 0.05] } }, dyn: officeDyn(), cam: { p: [1.2, 1.9, 1.2], t: [-1.0, 1.0, -1.0], fov: 32 }, tint: 'rgba(120,140,170,0.25)', tags: false,
    ui: [{ type: 'clock', text: '12h00', sub: 'toute seule', L: 131, f: 0.1, dur: 2.6, bg: '#5a6a8a' }] });
  sh(131, 0.6, { id: 'dix-sept-trente', set: 'office', cast: { maman: { p: [-0.4, -0.4], to: [4.0, -0.3], walkSpan: [0.05, 0.9], r: 90, faceMove: true, pose: 'idle', expr: 'determined', walk: 1 } }, dyn: officeDyn(), cam: { p: [-3.5, 1.7, 3.6], t: [1.0, 1.1, 0.5], fov: 34 }, tint: 'rgba(120,140,170,0.25)', tags: false,
    ui: [{ type: 'clock', text: '17h30', sub: 'PILE.', L: 131, f: 0.62, until: 'line', bg: '#6d2a6b' }] });
  sh(132, 0, { id: 'a-temps', set: 'kitchen', light: EVE, cast: { toi: { p: [3.0, 1.6], to: [2.0, 0.9], walkSpan: [0.1, 0.7], r: -130, pose: 'idle', expr: 'deadpan' }, maman: { p: [1.4, 0.5], r: 70, pose: 'idle', expr: 'tender', at: 'toi' } }, dyn: kitchenDyn('r28'),
    cam: { p: [-0.6, 1.6, 3.4], t: [1.9, 1.05, 0.9], fov: 32 }, tint: 'rgba(255,190,120,0.18)', tags: false, ui: [{ type: 'label', text: 'JUSTE À TEMPS', x: 0.5, y: 0.14, L: 132, f: 0.4, until: 'line', bg: '#6d2a6b' }] });
  sh(133, 0, { id: 'pour-moi', set: 'office', cast: cafe({ maman: { expr: 'sad', pose: 'holdChest' }, sandrine: { expr: 'tender' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.95, 1.6, -2.45], t: [3.1, 1.5, -3.7], fov: 30, a: 0.15, hand: 0.5 } });
  sh(134, 0, { id: 'mascara', set: 'office', cast: cafe({ maman: { expr: 'cry', pose: 'idle' }, sandrine: { expr: 'worried' } }), props: cupS, dyn: officeDyn(), cam: { p: [3.75, 1.6, -2.75], t: [3.1, 1.52, -3.7], fov: 28, a: 0.2, hand: 0.4 },
    ui: [{ type: 'label', text: 'MASCARA : ✖', at: 'maman', L: 134, f: 0.6, until: 'line', bg: '#2a2a3a' }] });

  // ---------- VISIO (135-141) ----------
  const garnierRun = { p: [3.4, 1.2], to: [0.2, -0.3], walkSpan: [0.05, 0.75], r: -120, faceMove: true, pose: 'cheeks', expr: 'shocked', walk: 1.3 };
  sh(135, 0, { id: 'garnier-panique', set: 'office', cast: { maman: momDesk(), garnier: garnierRun }, dyn: officeDyn(), cam: { p: [2.6, 1.7, 2.6], t: [-0.4, 1.1, -0.8], fov: 34, shake: 0.4 } });
  const gDesk = (o = {}) => ({ p: [0.2, -0.3], r: -130, pose: 'cheeks', expr: 'shocked', at: 'maman', ...o });
  sh(136, 0, { id: 'client-japonais', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'surprised', at: 'garnier' }), garnier: gDesk({ pose: 'scold' }) }, dyn: officeDyn(), cam: on('garnier', 1.1, -25, { fov: 30, shake: 0.4 }),
    ui: [{ type: 'label', text: 'EN ANGLAIS !', at: 'garnier', L: 136, f: 0.75, until: 'line', bg: '#c0203a' }] });
  sh(137, 0, { id: 'niveau-anglais', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'worried', at: 'cam' }) }, dyn: officeDyn(), cam: on('maman', 1.1, 50, { fov: 30, h: 0.15 }),
    ui: [{ type: 'rule', head: 'TON NIVEAU D\'ANGLAIS', text: '6e, chapitre 2', L: 137, f: 0.2, until: 'line', border: '#2a4a8a', y: 830 }] });
  sh(138, 0, { id: 'hello', set: 'office', cast: { maman: momDesk({ pose: SP('waveR'), expr: 'nervous', at: [-1.0, 1.15, -1.8] }) }, props: { laptop: { p: [-1.0, 0.765, -1.3] } }, dyn: officeDyn(), cam: on('maman', 1.15, 40, { fov: 30, h: 0.15 }) });
  sh(138, 0.4, { id: 'visio-1', set: 'office', cast: { maman: momDesk({ pose: SP('waveR'), expr: 'nervous' }) }, dyn: officeDyn(), cam: on('maman', 1.15, 40, { fov: 30, h: 0.15 }), tags: false,
    ui: [{ type: 'visio', L: 138, f: 0.4, until: 'line' }] });
  sh(139, 0, { id: 'visio-rire', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'nervous' }) }, dyn: officeDyn(), cam: on('maman', 1.15, 40, { fov: 30 }), tags: false,
    ui: [{ type: 'visio', L: 139, f: 0, until: 'line', laughAt: lineDur(139) * 0.42, signAt: lineDur(139) * 0.78 }] });
  sh(140, 0, { id: 'british', set: 'office', cast: { maman: momDesk({ pose: SP('holdUpR'), expr: 'smug', at: 'cam' }) }, props: { cup: { on: 'maman', hand: 'R', off: [0, -0.06, 0.04] } }, dyn: officeDyn(), cam: on('maman', 1.05, 45, { fov: 30, h: 0.15, a: 0.12 }),
    ui: [{ type: 'label', text: 'HUMOUR BRITANNIQUE', at: 'maman', L: 140, f: 0.35, until: 'line', bg: '#1a3a8a' }] });
  sh(141, 0, { id: 'reprenez-en', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'happy', at: 'garnier' }), garnier: gDesk({ pose: 'presentR', expr: 'joy' }) }, dyn: officeDyn(), cam: on('garnier', 1.2, -15, { fov: 30 }) });

  // ---------- SOIR (142-156) ----------
  sh(142, 0, { id: 'cta-regles', set: 'kitchen', light: EVE, cast: {}, dyn: kitchenDyn('r28'), cam: { p: [0.95, 1.35, -0.7], t: [0.93, 1.28, -2.25], p2: [0.93, 1.3, -1.3], fov: 32 }, tags: false,
    ui: [{ type: 'rule', head: 'ET CHEZ VOUS ?', text: 'Combien de règles ? ↓', L: 142, f: 0.45, until: 'line', border: '#e07a20', y: 820 }] });
  const lilaCounter = (o = {}) => ({ p: [-2.75, -2.42], r: 15, ...sit('lila', 0.97), expr: 'smug', at: 'maman', ...o });
  const momCook = (o = {}) => ({ p: [-1.5, -1.85], r: 25, pose: 'idle', expr: 'worried', at: 'lila', ...o });
  const panK = { pan: { p: [-1.62, 0.958, -2.64] } };
  sh(143, 0, { id: 'retour-18h', set: 'kitchen', light: EVE, cast: { maman: { p: [3.1, 1.6], to: [1.5, 0.55], walkSpan: [0.1, 0.85], r: -120, faceMove: true, pose: 'idle', expr: 'sleepy', walk: 0.8 } }, props: { heels: { on: 'maman', hand: 'R', off: [0, -0.1, 0.06], rot: [0, 90, 0] } }, dyn: kitchenDyn('r28'),
    cam: { p: [-1.6, 1.6, 3.4], t: [2.0, 1.05, 0.7], fov: 32 }, ui: [{ type: 'clock', text: '18h00', L: 143, f: 0.05, dur: 2.2 }] });
  sh(143, 0.6, { id: 'faire-manger', set: 'kitchen', light: EVE, cast: { maman: { p: [1.5, 0.55], r: -150, pose: 'cheeks', expr: 'shocked', at: [-1.6, 1.0, -2.6] } }, props: panK, dyn: kitchenDyn('r28'), cam: on('maman', 1.2, 20, { fov: 30, d2: 0.95 }),
    ui: [{ type: 'label', text: 'FAIRE À MANGER', at: 'maman', L: 143, f: 0.75, until: 'line', bg: '#c0203a' }] });
  sh(144, 0, { id: 'pompiers', set: 'kitchen', ...flash, cast: { toi: { p: [-1.6, -1.95], r: 170, pose: 'cheeks', expr: 'shocked', scale: 0.8 } }, props: panK, puff: { p: [-1.62, 1.0, -2.6], r: 1.4, dur: 60, at: 0.3, color: '#6a6a70', smoke: true, op: 0.85 }, dyn: kitchenDyn('r28'),
    cam: { p: [-0.2, 1.5, -0.2], t: [-1.6, 1.05, -2.3], fov: 32 }, ui: [{ type: 'label', text: 'IL Y A 3 ANS', x: 0.5, y: 0.14, at: 0.1, dur: 2.0, bg: '#5a6a8a' }, { type: 'sfx', text: 'PIN-PON !', x: 0.72, y: 0.3, L: 144, f: 0.7, until: 'line', size: 130, color: '#ff4a3a' }] });
  sh(145, 0, { id: 'lila-plan', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ at: 'cam' }), maman: momCook() }, props: panK, dyn: kitchenDyn('r28'), cam: { p: [-0.4, 1.5, 0.6], t: [-1.95, 1.15, -2.1], p2: [-0.6, 1.45, 0.1], fov: 32 } });
  sh(145, 0.55, { id: 'sait-tout', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('crossed') }), maman: momCook() }, props: panK, dyn: kitchenDyn('r28'), cam: on('lila', 1.0, -10, { fov: 30 }),
    ui: [{ type: 'label', text: 'ELLE SAIT TOUT', at: 'lila', L: 145, f: 0.6, until: 'line', bg: '#e0a020', color: '#161c55' }] });
  sh(146, 0, { id: 'conditions', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('crossed') }), maman: momCook() }, props: panK, dyn: kitchenDyn('r28'), cam: on('lila', 1.05, 15, { fov: 30, a: 0.12 }) });
  sh(147, 0, { id: 'des-conditions', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('crossed') }), maman: momCook({ expr: 'surprised', pose: 'shrug' }) }, props: panK, dyn: kitchenDyn('r28'), cam: on('maman', 1.15, -25, { fov: 30 }) });
  sh(148, 0, { id: 'un-deux-trois', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('pointUpR') }), maman: momCook({ expr: 'worried' }) }, props: panK, dyn: kitchenDyn('r28'), cam: on('lila', 1.2, -15, { fov: 30 }),
    ui: [{ type: 'label', text: '1. PAS DE LÉGUMES', x: 0.74, y: 0.3, L: 148, f: 0.05, until: 'line', bg: '#3a8a2a' }, { type: 'label', text: '2. DODO À MINUIT', x: 0.74, y: 0.44, L: 148, f: 0.38, until: 'line', bg: '#2a4a8a' }, { type: 'label', text: '3. UN CHIEN', x: 0.74, y: 0.58, L: 148, f: 0.72, until: 'line', bg: '#a06a3a' }] });
  sh(149, 0, { id: 'chantage', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('crossed') }), maman: momCook({ expr: 'angry', pose: 'pointR' }) }, props: panK, dyn: kitchenDyn('r28'), cam: on('maman', 1.1, 15, { fov: 30, shake: 0.3 }) });
  sh(150, 0, { id: 'business', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('holdUpR'), expr: 'smug' }), maman: momCook({ expr: 'deadpan' }) }, props: { ...panK, globe: { on: 'lila', hand: 'R', off: [0, -0.1, 0.08] } }, dyn: kitchenDyn('r28', false), cam: on('lila', 1.0, 20, { fov: 30 }),
    ui: [{ type: 'label', text: 'BUSINESS', at: 'lila', L: 150, f: 0.15, dur: 1.4, bg: '#161c55' }] });
  sh(150, 0.55, { id: 'otage', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ pose: SP('holdUpR'), expr: 'smug' }), maman: momCook({ expr: 'shocked' }) }, props: { ...panK, globe: { on: 'lila', hand: 'R', off: [0, -0.1, 0.08] } }, dyn: kitchenDyn('r28', false), cam: on('lila', 0.85, -15, { fov: 28, a: 0.15 }),
    ui: [{ type: 'label', text: 'EN OTAGE', at: 'lila', L: 150, f: 0.75, until: 'line', bg: '#c0203a' }] });
  sh(151, 0, { id: 'serviette', set: 'kitchen', light: EVE, cast: { lila: lilaCounter(), maman: momCook({ pose: 'typing', expr: 'deadpan', at: [-2.0, 0.96, -2.45] }) }, props: { ...panK, napkin: { p: [-2.0, 0.962, -2.42], rot: [-90, 0, 8] } }, dyn: kitchenDyn('r28', false),
    cam: { p: [-1.85, 1.45, -1.85], t: [-2.0, 0.96, -2.42], fov: 30, a: 0.1 }, tags: false, ui: [{ type: 'sfx', text: 'SIGNÉ !', x: 0.72, y: 0.28, L: 151, f: 0.6, until: 'line', size: 120, color: '#ffd23a' }] });
  const alarmTint = (u, t) => (Math.sin(t * 11) > 0.2 ? 'rgba(255,30,30,0.20)' : null);
  const smoke = (op = 0.8) => ({ p: [-1.62, 1.0, -2.6], r: 1.6, dur: 60, t0: lt(152, 0.1), color: '#5a5a60', smoke: true, op });
  sh(152, 0, { id: 'pates-brulent', set: 'kitchen', light: EVE, cast: { lila: lilaCounter({ expr: 'shocked' }), maman: momCook({ expr: 'shocked', pose: 'cheeks', at: [-1.6, 1.1, -2.6] }) }, props: { ...panK, napkin: { p: [-2.0, 0.962, -2.42], rot: [-90, 0, 8] } }, puff: smoke(), dyn: kitchenDyn('r28', false),
    cam: { p: [-0.2, 1.6, 0.8], t: [-1.8, 1.25, -2.2], fov: 34 }, ui: [{ type: 'sfx', text: 'BIIIP BIIIP !', x: 0.5, y: 0.2, L: 152, f: 0.45, until: 'line', size: 130, color: '#ff3a3a' }] });
  sh(152, 0.5, { id: 'alarme', set: 'kitchen', light: EVE, alarm: true, cast: { lila: lilaCounter({ expr: 'joy', pose: SP('cheer') }), maman: momCook({ expr: 'shocked', pose: 'armsUp', at: [-1.6, 2.6, -1.0] }) }, props: panK, puff: smoke(), dyn: kitchenDyn('r28', false), tint: alarmTint,
    cam: on('maman', 1.3, -20, { fov: 32, shake: 0.5, shakeDur: 3 }) });
  sh(153, 0, { id: 'meilleure-soiree', set: 'kitchen', light: EVE, alarm: true, cast: { lila: lilaCounter({ expr: 'joy', pose: SP('holdUpR'), at: 'cam' }), maman: momCook({ expr: 'shocked', pose: 'armsUp' }) }, props: { ...panK, ice: { on: 'lila', hand: 'R', off: [0, -0.06, 0.06] } }, puff: smoke(), dyn: kitchenDyn('r28', false), tint: alarmTint,
    cam: on('lila', 1.0, -20, { fov: 30 }) });
  sh(154, 0, { id: 'porte-toi', set: 'kitchen', light: EVE, cast: { toi: { p: [3.15, 1.6], to: [2.1, 0.9], walkSpan: [0.15, 0.7], r: -125, pose: 'idle', expr: 'sleepy', walk: 0.7 }, maman: { p: [0.4, -1.4], r: 60, pose: 'idle', expr: 'nervous', at: 'toi' } }, props: { bag: { on: 'toi', hand: 'R', off: [0, -0.2, 0.0] } }, dyn: kitchenDyn('r28', false),
    cam: { p: [0.0, 1.5, 2.9], t: [2.6, 1.05, 1.2], fov: 32 }, ui: [{ type: 'label', text: 'GYMNASE + DÉFAITE', x: 0.68, y: 0.16, L: 154, f: 0.62, until: 'line', bg: '#5a6a8a' }, { type: 'stink', x: 0.72, y: 0.9, L: 154, f: 0.6, until: 'line' }] });
  const soirC = (o = {}) => ({ toi: { p: [2.1, 0.9], r: -140, pose: 'hips', expr: 'suspicious', at: 'maman', ...(o.toi || {}) }, maman: { p: [1.45, -1.2], r: 45, pose: 'idle', expr: 'nervous', at: 'toi', ...(o.maman || {}) }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'joy', pose: SP('holdUpR'), ...(o.lila || {}) } });
  sh(155, 0, { id: 'sent-brule', set: 'kitchen', light: EVE, cast: soirC(), props: { ice: { on: 'lila', hand: 'R', off: [0, -0.06, 0.06] } }, dyn: kitchenDyn('r28', false), cam: on('toi', 1.15, 20, { fov: 30 }), puff: smoke(0.35) });
  sh(155, 0.55, { id: 'glace-diner', set: 'kitchen', light: EVE, cast: soirC({ lila: { expr: 'nervous', at: 'toi' } }), props: { ice: { on: 'lila', hand: 'R', off: [0, -0.06, 0.06] } }, dyn: kitchenDyn('r28', false), cam: on('lila', 0.95, 10, { fov: 30, a: 0.12 }) });
  sh(156, 0, { id: 'negocie', set: 'kitchen', light: EVE, cast: soirC({ maman: { p: [0.2, -0.95], r: 20, expr: 'nervous', pose: 'shrug', at: 'toi' }, lila: { expr: 'smug', at: 'toi' } }), props: { ice: { on: 'lila', hand: 'R', off: [0, -0.06, 0.06] } }, dyn: kitchenDyn('r28', false),
    cam: { p: [0.5, 1.45, 1.7], t: [0.4, 1.1, -0.8], fov: 32, a: 0.06 } });

  // ---------- JEU (157-164) ----------
  const deskToi = (o = {}) => ({ p: [1.6, -1.35], r: 180, ...sit('toi', 0.48), pose: SP('hold2'), expr: 'deadpan', ...o });
  const bedMom = (o = {}) => ({ p: [-0.95, -0.65], r: 90, ...sit('maman', 0.56), expr: 'deadpan', at: 'toi', ...o });
  const jeuDyn = bedDyn('20:00', false);
  const padT = { pad: { on: 'toi', hand: 'R', off: [-0.1, -0.08, 0.06], rot: [70, 0, 0] } };
  const samiStudio = (o = {}) => ({ sami: { p: [0, 0], r: 0, pose: 'hold2', expr: 'joy', at: 'cam', ...o } });
  sh(157, 0, { id: 'vingt-heures', set: 'bedroom', ...nightK, cast: { toi: deskToi({ pose: SP('phone'), expr: 'surprised' }), maman: bedMom() }, props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: jeuDyn,
    cam: { p: [-0.9, 1.6, 1.9], t: [1.2, 1.0, -1.4], fov: 34 }, ui: [{ type: 'clock', text: '20h00', L: 157, f: 0.05, dur: 2.2 }] });
  sh(157, 0.55, { id: 'split-appel', split: [
    { set: 'studio', cast: samiStudio({ pose: 'phone' }), props: { phone2: { on: 'sami', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: studioDyn('#9ad0ff'), cam: { p: [0, 1.3, 2.4], t: [0, 1.15, 0], fov: 34 } },
    { set: 'bedroom', ...nightK, cast: { toi: deskToi({ pose: SP('phone'), expr: 'suspicious' }) }, props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: jeuDyn, cam: { p: [1.5, 1.52, -2.36], t: [1.6, 1.08, -1.35], fov: 46 } }],
    ui: [{ type: 'split', at: 0 }] });
  sh(158, 0, { id: 'tournoi', set: 'studio', cast: samiStudio({ pose: 'cheer' }), props: { pad2: { on: 'sami', hand: 'R', off: [-0.1, -0.08, 0.06], rot: [70, 0, 0] } }, dyn: studioDyn('#9ad0ff'), cam: { p: [0, 1.3, 2.0], t: [0, 1.15, 0], p2: [0, 1.3, 1.7], fov: 32 }, tags: false });
  sh(159, 0, { id: 'tirer-gens', set: 'bedroom', ...nightK, cast: { toi: deskToi({ expr: 'suspicious', at: [1.75, 1.05, -2.1] }), maman: bedMom() }, props: padT, dyn: jeuDyn, cam: { p: [1.35, 1.55, -2.38], t: [1.45, 1.0, -1.1], fov: 46 } });
  sh(159, 0.6, { id: 'bon-daccord', set: 'bedroom', ...nightK, cast: { toi: deskToi({ expr: 'determined', at: [1.75, 1.05, -2.1] }), maman: bedMom() }, props: padT, dyn: jeuDyn, cam: { p: [1.55, 1.5, -2.36], t: [1.6, 1.12, -1.35], fov: 42, a: 0.12 } });
  sh(160, 0, { id: 'a-lenvers', set: 'bedroom', ...nightK, cast: { toi: deskToi({ expr: 'determined' }), maman: bedMom() }, props: { pad: { on: 'toi', hand: 'R', off: [-0.1, -0.08, 0.06], rot: [-110, 0, 180] } }, dyn: jeuDyn,
    cam: { p: [1.5, 1.45, -2.36], t: [1.55, 0.88, -1.45], fov: 42, a: 0.1 }, ui: [{ type: 'label', text: 'À L\'ENVERS', x: 0.5, y: 0.16, L: 160, f: 0.5, until: 'line', bg: '#c0203a' }] });
  sh(160, 0.62, { id: 'facepalm-mom', set: 'bedroom', ...nightK, cast: { toi: deskToi({ expr: 'determined' }), maman: bedMom({ pose: SP('facepalm') }) }, props: padT, dyn: jeuDyn, cam: on('maman', 1.2, -20, { fov: 30 }) });
  sh(161, 0, { id: 'victoires', set: 'bedroom', ...nightK, cast: { toi: deskToi({ expr: 'determined', at: [1.75, 1.05, -2.1] }), maman: bedMom({ expr: 'shocked' }) }, props: padT, dyn: jeuDyn, cam: { p: [1.35, 1.55, -2.38], t: [1.45, 1.0, -1.1], fov: 46 }, tags: false,
    ui: [{ type: 'label', text: '10 MINUTES PLUS TARD', x: 0.5, y: 0.12, L: 161, f: 0.0, dur: 1.3, bg: '#161c55' }, { type: 'game', L: 161, f: 0.15, until: 'line', from: 0, to: 27, countDur: lineDur(161) * 0.75, sub: 'D\'AFFILÉE !' }] });
  sh(162, 0, { id: 'frere-legende', set: 'studio', cast: samiStudio({ pose: 'cheeks', expr: 'shocked' }), props: { pad2: { on: 'sami', hand: 'R', off: [-0.1, -0.08, 0.06], rot: [70, 0, 0] } }, dyn: studioDyn('#ffb06a'), cam: { p: [0, 1.3, 1.6], t: [0, 1.2, 0], fov: 32, shake: 1.0, shakeDur: 0.6 }, tags: false,
    ui: [{ type: 'sfx', text: 'LÉGENDE !', x: 0.5, y: 0.22, at: 0.2, dur: 1.6, size: 140, color: '#ffd23a' }] });
  sh(163, 0, { id: 'tetris-1990', set: 'bedroom', ...nightK, cast: { toi: { p: [1.6, -1.35], r: -100, ...sit('toi', 0.48), pose: SP('crossed'), expr: 'proud', at: 'cam' }, maman: bedMom({ expr: 'shocked' }) }, props: {}, dyn: jeuDyn, cam: on('toi', 1.15, 30, { fov: 30 }),
    ui: [{ type: 'label', text: 'CHAMPIONNE 1990', at: 'toi', L: 163, f: 0.3, until: 'line', bg: '#e0a020', color: '#161c55' }] });
  sh(164, 0, { id: 'vie-avant-toi', set: 'bedroom', ...nightK, cast: { toi: { p: [1.6, -1.35], r: -100, ...sit('toi', 0.48), pose: SP('crossed'), expr: 'smug', at: 'maman' }, maman: bedMom({ expr: 'surprised', expr2: 'shocked', ex2: 0.6 }) }, dyn: jeuDyn, cam: on('maman', 1.2, 25, { fov: 30, d2: 0.9 }),
    ui: [{ type: 'label', text: 'TERRIFIANTE', at: 'maman', L: 164, f: 0.72, until: 'line', bg: '#6d2a6b' }] });

  // ---------- NUIT (165-174) ----------
  const momBedEdge = (o = {}) => ({ p: [0.3, -0.3], r: 0, ...sit('maman', 0.56), pose: SP('phone'), expr: 'deadpan', at: 'toi', ...o });
  const toiDoorM = (o = {}) => ({ p: [1.95, -0.3], r: -95, pose: 'hips', expr: 'strict', at: 'maman', ...o });
  const phM = { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } };
  sh(165, 0, { id: 'vingt-et-une', set: 'momroom', ...nightK, cast: { maman: momBedEdge(), toi: toiDoorM() }, props: phM, cam: { p: [-1.2, 1.55, 2.2], t: [0.9, 1.0, -0.6], p2: [-0.9, 1.5, 1.8], fov: 34 }, ui: [{ type: 'clock', text: '21h00', L: 165, f: 0.05, dur: 2.2 }] });
  sh(165, 0.55, { id: 'yeux', set: 'momroom', ...nightK, cast: { maman: momBedEdge({ expr: 'nervous' }), toi: toiDoorM({ pose: 'crossed' }) }, props: phM, cam: on('toi', 0.9, 20, { fov: 26, hand: 0, a: 0.2 }) });
  sh(166, 0, { id: 'brosse-toi', set: 'momroom', ...nightK, cast: { maman: momBedEdge({ expr: 'nervous' }), toi: toiDoorM({ pose: 'pointR' }) }, props: phM, cam: on('toi', 1.2, 28, { fov: 30 }) });
  sh(167, 0, { id: 'moi-la-mere', set: 'momroom', ...nightK, cast: { maman: momBedEdge({ pose: SP('presentR'), expr: 'smug' }), toi: toiDoorM() }, cam: on('maman', 1.2, 25, { fov: 30 }) });
  sh(168, 0, { id: 'reflechit', set: 'momroom', ...nightK, cast: { maman: momBedEdge({ pose: SP('idle'), expr: 'smug' }), toi: toiDoorM({ pose: 'think', expr: 'suspicious' }) }, cam: on('toi', 1.1, 25, { fov: 30 }) });
  sh(168, 0.35, { id: 'brosse-dents', set: 'studio', cast: { toi: { p: [0, 0], r: 0, pose: 'phone', expr: 'determined', at: 'cam', shake: 3 } }, props: { brush: { on: 'toi', hand: 'R', off: [0.02, -0.05, 0.06], rot: [0, 0, 90] } }, dyn: studioDyn('#bfe8ff'),
    cam: { p: [0, 1.15, 1.6], t: [0, 1.05, 0], fov: 32 }, tags: false, ui: [{ type: 'sfx', text: 'FROTT FROTT', x: 0.72, y: 0.3, at: 0.15, dur: 2.0, size: 110, color: '#7fd0ff' }] });
  sh(168, 0.72, { id: 'premiere-fois', set: 'studio', cast: { toi: { p: [0, 0], r: 0, pose: 'cheer', expr: 'proud', at: 'cam' } }, props: { brush: { on: 'toi', hand: 'R', off: [0.02, -0.05, 0.06], rot: [0, 0, 90] } }, dyn: studioDyn('#ffe86a'),
    cam: { p: [0, 1.1, 2.1], t: [0, 0.95, 0], fov: 32 }, tags: false, ui: [{ type: 'title', text: 'PREMIÈRE FOIS !', L: 168, f: 0.74, until: 'line', y: 240, size: 100 }] });
  const lyingBig = (expr = 'deadpan', o = {}) => ({ p: [0, 0.8, -0.6], rx: -90, r: 0, pose: 'bed', expr, noIdle: true, ...o });
  const nightBed = bedDyn('00:00', true);
  const camBedTop = { p: [-1.55, 2.3, -0.9], t: [-1.55, 0.95, -1.55], fov: 32 };
  const camMomTop = { p: [0, 2.55, -0.3], t: [0, 0.9, -1.55], fov: 34 };
  sh(169, 0, { id: 'minuit', split: [
    { set: 'bedroom', ...nightK, cast: { toi: lying('worried', { look: [0, 0.6] }) }, dyn: nightBed, cam: camBedTop },
    { set: 'momroom', ...nightK, cast: { maman: lyingBig('worried', { look: [0, 0.6] }) }, cam: camMomTop }],
    ui: [{ type: 'split', at: 0 }, { type: 'clock', text: '00h00', at: 0.1, dur: 2.2 }, { type: 'sfx', text: 'TOC TOC TOC', x: 0.5, y: 0.5, L: 169, f: 0.35, dur: 1.6, size: 120 }] });
  sh(169, 0.68, { id: 'orage', set: 'bedroom', ...flash, light: NIGHT, night: true, flicker: true, cast: { toi: lying('worried', { scale: 0.85 }) }, dyn: nightBed, cam: { p: [-1.2, 1.75, -0.35], t: [-1.55, 0.9, -1.5], fov: 32 },
    ui: [{ type: 'label', text: 'COMME AVANT…', x: 0.5, y: 0.14, at: 0.1, dur: 2.5, bg: '#5a6a8a' }] });
  sh(170, 0, { id: 'tu-dors', set: 'bedroom', ...nightK, cast: { toi: lying('worried', { look: [-0.6, 0] }) }, dyn: nightBed, cam: { p: [-1.2, 1.75, -0.35], t: [-1.55, 0.9, -1.5], fov: 32, a: 0.12 } });
  sh(171, 0, { id: 'lit-immense', set: 'momroom', ...nightK, cast: { maman: lyingBig('deadpan', { look: [0.6, 0] }) }, cam: camMomTop });
  sh(171, 0.45, { id: 'dix-sept', set: 'momroom', ...nightK, cast: { maman: lyingBig('suspicious', { look: [0.3, 0.4] }) }, cam: { p: [0.6, 1.5, -0.2], t: [0, 0.85, -1.9], fov: 32, a: 0.1 },
    ui: [{ type: 'label', text: '17 COUSSINS', x: 0.5, y: 0.15, L: 171, f: 0.5, until: 'line', bg: '#9a6a8a' }] });
  sh(172, 0, { id: 'chaussette-oreiller', set: 'bedroom', ...nightK, cast: { toi: lying('suspicious', { look: [0.5, 0.2] }) }, dyn: nightBed, cam: { p: [-0.75, 1.65, -0.55], t: [-1.55, 0.9, -1.6], fov: 32 },
    ui: [{ type: 'label', text: 'UNE CHAUSSETTE ?', x: 0.5, y: 0.15, L: 172, f: 0.5, until: 'line', bg: '#e07a20' }] });
  sh(173, 0, { id: 'longue-histoire', set: 'momroom', ...nightK, cast: { maman: lyingBig('nervous', { look: [-0.4, 0.3] }) }, cam: { p: [0.75, 1.65, -0.55], t: [0, 0.9, -1.9], fov: 34, a: 0.12 } });
  sh(174, 0, { id: 'rigolent', split: [
    { set: 'bedroom', ...nightK, cast: { toi: lying('joy', { look: [0, 0.6] }) }, dyn: nightBed, cam: { p: [-1.2, 1.75, -0.35], t: [-1.55, 0.9, -1.5], fov: 36 } },
    { set: 'momroom', ...nightK, cast: { maman: lyingBig('joy', { look: [0, 0.6] }) }, cam: { p: [0.75, 1.65, -0.55], t: [0, 0.9, -1.9], fov: 36 } }],
    ui: [{ type: 'split', at: 0 }, { type: 'sfx', text: 'HA HA HA', x: 0.5, y: 0.2, at: 0.3, dur: 2.5, size: 110, color: '#ffd23a' }] });

  // ---------- JOUR 2 (175-190) ----------
  sh(175, 0, { id: 'jour2-reveil', set: 'bedroom', cast: {}, dyn: bedDyn('06:58', false), cam: { p: [-0.8, 0.62, -1.2], t: [-0.78, 0.56, -1.72], fov: 30, a: 0.25 }, tags: false, ui: [{ type: 'stamp', text: 'JOUR 2 · 6h58', at: 0.1, dur: 3.0 }] });
  sh(175, 0.6, { id: 'vengeance', set: 'bedroom', cast: { maman: { p: [2.35, 1.6], r: -110, pose: 'crossed', expr: 'smug', at: 'cam' } }, dyn: bedDyn('06:58', false), cam: on('maman', 1.0, -15, { fov: 28, a: 0.15 }),
    ui: [{ type: 'label', text: 'VENGEANCE', at: 'maman', L: 175, f: 0.75, until: 'line', bg: '#c0203a' }] });
  sh(176, 0, { id: 'debout-revanche', set: 'bedroom', cast: { maman: { p: [2.3, 1.6], to: [0.9, 0.4], walkSpan: [0.0, 0.4], r: -115, pose: 'scold', expr: 'joy', at: [-1.55, 0.8, -1.2] } }, dyn: bedDyn('06:58', false), cam: { p: [-0.8, 1.35, 2.0], t: [1.1, 1.3, 0.6], fov: 34, shake: 1.2, shakeDur: 0.4 },
    ui: [{ type: 'sfx', text: 'DEBOUT !', x: 0.7, y: 0.3, at: 0.05, dur: 1.2, size: 140 }] });
  sh(176, 0.5, { id: 'hugo-violon', set: 'studio', cast: { hugo: { p: [0, 0], r: 0, pose: 'holdUpR', expr: 'smug', at: 'cam' } }, props: { violin: { on: 'hugo', hand: 'R', off: [0, -0.06, 0.05], rot: [0, 0, 20] } }, dyn: hugoDyn('#bfe3ff'), cam: { p: [0, 0.9, 2.0], t: [0, 0.75, 0], fov: 30 }, tags: false });
  sh(177, 0, { id: 'lit-vide', set: 'bedroom', cast: { maman: { p: [0.2, 0.0], r: -120, pose: 'idle', expr: 'surprised', at: [-1.55, 0.6, -0.9] } }, dyn: bedDyn('06:59', false), cam: { p: [-1.55, 2.4, 0.2], t: [-1.4, 0.6, -1.2], fov: 34 },
    ui: [{ type: 'label', text: 'LIT VIDE ?!', x: 0.5, y: 0.15, at: 0.15, dur: 1.8, bg: '#161c55' }] });
  const crepesT = { crepes: { on: 'toi', hand: 'R', off: [0.1, -0.06, 0.12], rot: [0, 0, 0] } };
  sh(177, 0.5, { id: 'crepes', set: 'kitchen', cast: { toi: { p: [-0.9, -1.4], to: [-0.2, -0.85], walkSpan: [0.1, 0.8], r: 40, pose: 'hold2', expr: 'happy', walk: 0.8 }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'joy', at: 'toi' } }, props: crepesT, dyn: kitchenDyn('r28', false),
    cam: { p: [0.6, 1.6, 3.6], t: [-0.3, 1.0, -0.6], p2: [0.4, 1.5, 2.9], fov: 34 }, ui: [{ type: 'sfx', text: 'CRÊPES !', x: 0.26, y: 0.3, at: 0.3, dur: 1.4, size: 120, color: '#ffd23a' }] });
  const j2 = (o = {}) => ({ toi: { p: [-0.2, -0.85], r: 30, pose: 'presentR', expr: 'smug', at: 'maman', ...(o.toi || {}) }, maman: { p: [1.5, 0.4], r: -110, pose: 'idle', expr: 'surprised', at: 'toi', ...(o.maman || {}) }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'happy', at: 'toi', ...(o.lila || {}) } });
  sh(178, 0, { id: 'assieds-toi', set: 'kitchen', cast: j2(), props: { crepes: { p: [0.1, 0.795, 0.25] } }, dyn: kitchenDyn('r29', false), cam: on('toi', 1.2, -30, { fov: 30 }) });
  sh(178, 0.5, { id: 'reglement', set: 'kitchen', cast: j2({ toi: { pose: 'pointR', at: [0.93, 1.3, -2.25] }, maman: { expr: 'suspicious' } }), props: { crepes: { p: [0.1, 0.795, 0.25] } }, dyn: kitchenDyn('r29', false), cam: { ots: ['maman', 'toi'], side: -1, off: 0.5, fov: 30 } });
  sh(179, 0, { id: 'regle29-frigo', set: 'kitchen', cast: {}, dyn: kitchenDyn('r29', false), cam: { p: [0.95, 1.2, -1.1], t: [0.93, 1.05, -2.25], fov: 30, a: 0.15 }, tags: false,
    ui: [{ type: 'rule', head: 'RÈGLE N°29', text: 'Pas de crêpe sans câlin', L: 179, f: 0.3, until: 'line', border: '#d0307a', typing: 1.0, y: 820 }] });
  sh(179, 0.75, { id: 'calin', set: 'kitchen', cast: { toi: { p: [1.75, 0.55], r: 90, pose: 'hug', expr: 'closed' }, maman: { p: [2.15, 0.55], r: -90, pose: 'hug', expr: 'tender' }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'suspicious', at: 'maman' } }, dyn: kitchenDyn('r29', false),
    cam: { p: [1.95, 1.5, 3.0], t: [1.95, 1.15, 0.5], fov: 30, a: 0.1 }, ui: [{ type: 'sfx', text: '♥', x: 0.5, y: 0.22, at: 0.2, dur: 1.5, size: 140, color: '#ff6a9a' }] });
  sh(180, 0, { id: 'plus-bizarre', set: 'kitchen', cast: j2({ lila: { expr: 'suspicious', at: 'cam', pose: SP('crossed') } }), props: { crepes: { p: [0.1, 0.795, 0.25] } }, dyn: kitchenDyn('r29', false), cam: on('lila', 1.0, 10, { fov: 30 }) });
  sh(181, 0, { id: 'rend-globe', set: 'kitchen', cast: j2({ lila: { pose: SP('holdUpR'), expr: 'happy', at: 'maman' }, maman: { p: [1.2, -0.4], r: -100, expr: 'happy', at: 'lila' } }), props: { globe: { on: 'lila', hand: 'R', off: [0, -0.1, 0.08] } }, dyn: kitchenDyn('r29', false), cam: { p: [1.5, 1.2, 1.4], t: [0.75, 0.95, -0.4], fov: 30 } });
  sh(181, 0.55, { id: 'nom-chien', set: 'kitchen', cast: j2({ lila: { pose: SP('pointUpR'), expr: 'smug', at: 'cam' } }), dyn: kitchenDyn('r29', false), cam: on('lila', 0.9, -15, { fov: 30 }),
    ui: [{ type: 'label', text: 'NOM DU CHIEN : BISCOTTE', at: 'lila', L: 181, f: 0.6, until: 'line', bg: '#a06a3a' }] });
  const brocT = { broc: { p: [-2.6, 0.775, 0.55] }, broc2: { p: [-2.6, 0.775, 1.25], rot: [0, 180, 0] } };
  sh(182, 0, { id: 'brocolis', set: 'canteen', cast: cant({ toi: { expr: 'happy', at: 'cam' }, sami: { expr: 'deadpan' } }), props: brocT, extras: cantExtras.map(x => ({ ...x, expr: 'angry', at: 'toi' })), cam: { p: [0.6, 2.2, 4.4], t: [-2.4, 0.9, 0.9], p2: [-0.2, 1.8, 3.6], fov: 34 },
    ui: [{ type: 'label', text: 'MIDI : BROCOLIS', x: 0.5, y: 0.14, at: 0.2, dur: 2.2, bg: '#3a8a2a' }] });
  sh(183, 0, { id: 'cest-toi', set: 'canteen', cast: cant({ sami: { pose: SP('holdUpR'), expr: 'suspicious' } }), props: { ...brocT, spoon: { on: 'sami', hand: 'R', off: [0, -0.08, 0.04] } }, extras: cantExtras, cam: { p: [-1.6, 1.4, 0.9], t: [-2.6, 1.15, 1.6], fov: 32 } });
  sh(184, 0, { id: 'vitamines', set: 'canteen', cast: cant({ toi: { pose: SP('holdUpR'), expr: 'proud' } }), props: { ...brocT, spoon: { on: 'toi', hand: 'R', off: [0, -0.08, 0.04] } }, extras: cantExtras, cam: on('toi', 1.15, 25, { fov: 30 }),
    ui: [{ type: 'label', text: 'LES VITAMINES, SAMUEL.', at: 'toi', L: 184, f: 0.5, until: 'line', bg: '#3a8a2a' }] });
  sh(185, 0, { id: 'croissants2', set: 'office', cast: { maman: { ...offIn(), pose: 'hold2', expr: 'happy' }, sandrine: sandrine({ expr: 'happy' }) }, props: { cbox: { on: 'maman', hand: 'R', off: [0.15, -0.12, 0.12], rot: [0, 0, 0] } }, extras: officeWorkers(-30).map(x => ({ ...x, expr: 'happy' })), dyn: officeDyn(),
    cam: { p: [-2.5, 1.9, 5.0], t: [2.0, 1.0, 0.5], p2: [-1.6, 1.7, 4.0], fov: 34 } });
  sh(185, 0.6, { id: 'une-idee', set: 'office', cast: { maman: { p: [1.2, 0.4], r: -60, pose: 'pointUpR', expr: 'determined', at: 'cam' } }, props: { cbox: { p: [4.9, 1.12, -3.55] } }, extras: officeWorkers(-20), dyn: officeDyn(), cam: on('maman', 1.05, 15, { fov: 30, a: 0.15 }),
    ui: [{ type: 'sfx', text: 'EURÊKA !', x: 0.7, y: 0.25, at: 0.1, dur: 1.5, size: 110, color: '#ffd23a' }] });
  sh(186, 0, { id: 'pyjama', set: 'office', cast: { maman: { p: [1.2, 0.4], r: -60, pose: 'cheer', expr: 'joy', at: 'cam' }, sandrine: sandrine({ expr: 'joy', pose: SP('cheer') }) }, extras: officeWorkers(-20).map(x => ({ ...x, expr: 'joy' })), dyn: officeDyn(),
    cam: { p: [-1.4, 1.7, 3.6], t: [1.0, 1.15, 0.0], fov: 34, shake: 0.3 }, ui: [{ type: 'title', text: 'VENDREDI PYJAMA !', L: 186, f: 0.4, until: 'line', y: 260, size: 100, color: '#7fd0ff' }] });
  sh(187, 0, { id: 'garnier-non', set: 'office', cast: { garnier: { p: [3.2, 0.9], r: -150, pose: 'scold', expr: 'strict', expr2: 'tender', ex2: 0.55, pose2: 'holdChest', at2: 0.55, at: 'maman' }, maman: { p: [1.2, 0.4], r: 60, pose: 'idle', expr: 'happy', at: 'garnier' } }, dyn: officeDyn(), cam: on('garnier', 1.1, 0, { fov: 30, a: 0.15 }),
    ui: [{ type: 'bubble', text: '…oui.', on: 'garnier', L: 187, f: 0.82, until: 'line' }] });
  sh(188, 0, { id: 'pyjama-heros', set: 'office', cast: { garnier: { p: [3.2, 0.9], r: -150, pose: 'cheer', expr: 'joy', at: 'maman' }, maman: { p: [1.2, 0.4], r: 60, pose: 'idle', expr: 'joy', at: 'garnier' } }, dyn: officeDyn(), cam: on('garnier', 1.25, 15, { fov: 30 }),
    ui: [{ type: 'label', text: 'PYJAMA DE SUPER-HÉROS', at: 'garnier', L: 188, f: 0.5, until: 'line', bg: '#c0203a' }] });
  sh(189, 0, { id: 'cafe-nath', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'happy', at: 'sandrine' }), sandrine: { p: [1.0, 0.7], to: [-0.25, -0.45], walkSpan: [0.0, 0.5], r: -130, faceMove: true, pose: 'holdR', expr: 'happy', at: 'maman', walk: 1 } }, props: { cup: { on: 'sandrine', hand: 'R', off: [0, -0.06, 0.04] } }, dyn: officeDyn(),
    cam: { p: [-2.2, 1.6, 0.3], t: [-0.6, 1.2, -0.7], fov: 34 }, ui: [{ type: 'rule', head: '', text: 'Le Dragon', L: 189, f: 0.3, dur: 2.2, border: '#c0203a', strike: 0.8, y: 830, x: 620 }, { type: 'label', text: 'NATH ♥', x: 0.68, y: 0.77, L: 189, f: 0.78, until: 'line', bg: '#e85a9a', size: 56 }] });
  const msgDur = lt(191, 0) - lt(190, 0.25) - 0.25;
  sh(190, 0, { id: 'messages', split: [
    { set: 'office', cast: { maman: momDesk({ pose: SP('phone'), expr: 'joy' }) }, props: phM, dyn: officeDyn(), cam: on('maman', 1.15, 50, { fov: 32, h: 0.15 }) },
    { set: 'canteen', cast: cant({ toi: { pose: SP('phone'), expr: 'happy' }, sami: { expr: 'suspicious', at: 'toi' } }), props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: cantExtras, cam: on('toi', 1.2, 25, { fov: 32 }) }],
    tags: false, ui: [{ type: 'split', at: 0 }, { type: 'phone', title: 'Moi (mon tél)', avatar: '#13a383', L: 190, f: 0.25, dur: msgDur, x: 0.5, rot: 0, msgs: [
      { text: 'Sami m\'a appris « wesh ».', at: 0.4 }, { text: 'Maman. Non.', me: true, at: 1.4 }, { text: 'Wesh.', at: 2.2 }, { text: 'Garnier a pleuré. Encore.', me: true, at: 3.2 },
      { text: 'Kevin m\'a dit bonjour. Avec respect.', at: 4.3 }, { text: 'Bienvenue au collège.', me: true, at: 5.5 }] }] });

  // ---------- ESCALIER extra (212-213) ----------
  sh(212, 0, { id: 'quatre-aussi', set: 'stairs', amb: 0.25, cast: stairs({ toi: { at: 'maman', expr: 'sad', pose: SP('idle', { head: [0, 0, 0] }) } }), dyn: stDyn(), cam: on('toi', 1.1, 25, { fov: 30 }) });
  sh(213, 0, { id: 'mieux-que-moi', set: 'stairs', amb: 0.25, cast: stairs({ maman: { at: 'toi', expr: 'sad', pose: SP('idle') } }), dyn: stDyn(), cam: on('maman', 1.1, -25, { fov: 30, a: 0.1 }) });
  sh(213, 0.55, { id: 'pas-peur', set: 'stairs', amb: 0.25, cast: stairs({ maman: { at: 'toi', expr: 'tender', pose: SP('idle') }, toi: { at: 'maman', expr: 'tender' } }), dyn: stDyn(), cam: { p: [0.4, 1.4, 2.6], t: [-1.6, 1.1, 0.3], fov: 30, a: 0.08 } });

  // ---------- FIN extra (226-229) ----------
  const ph2T = { phone2: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } };
  sh(226, 0, { id: 'cine-samedi', set: 'kitchen', cast: kEnd({ toi: { pose: SP('phone'), expr: 'surprised', at: null } }), props: { ...ph2T, phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('one'), cam: on('toi', 1.15, 25, { fov: 30 }), tags: false,
    ui: [{ type: 'phone', title: 'Inès', avatar: '#e85a9a', L: 226, f: 0.2, until: 'line', x: 0.72, msgs: [{ text: 'Ciné samedi ?', at: 0.5 }] }] });
  sh(227, 0, { id: 'dit-a-ines', set: 'kitchen', cast: kEnd({ toi: { pose: SP('pointR'), expr: 'shocked', at: 'maman' } }), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('one'), cam: on('toi', 1.2, -25, { fov: 30 }), tags: false });
  sh(228, 0, { id: 'juste-anticipe', set: 'kitchen', cast: kEnd({ maman: { pose: 'crossed', expr: 'smug', at: 'toi' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.15, 20, { fov: 30 }), tags: false });
  const dogD = (expr = 'joy') => (E, u, t) => { kitchenDyn('one')(E); const c = E.cast.chien, o = E.sets.kitchen.position; c.root.visible = true; c.root.position.set(o.x + 2.25, 0, o.z + 1.5); c.root.rotation.set(0, -Math.PI * 0.75, 0); c.root.scale.setScalar(1.7); c.update({ t, expr }); };
  sh(229, 0, { id: 'le-chien', set: 'kitchen', cast: { lila: { p: [1.6, 1.25], r: 70, pose: 'cheer', expr: 'joy', at: [2.25, 0.3, 1.5] } }, props: { napkin: { p: [0.6, 0.792, 0.4], rot: [-90, 0, 20] } }, dyn: dogD('joy'),
    cam: { p: [1.2, 0.95, 4.0], t: [1.95, 0.6, 1.4], p2: [1.3, 0.92, 3.5], fov: 36 }, tags: false,
    ui: [{ type: 'label', text: 'BISCOTTE', x: 0.62, y: 0.6, L: 229, f: 0.25, dur: 2.0, bg: '#a06a3a' }, { type: 'rule', head: 'CONTRAT (SERVIETTE)', text: 'Parfaitement valable ✔', L: 229, f: 0.55, until: 'line', border: '#2a9a4a', y: 920 }] });

  return S;
}
