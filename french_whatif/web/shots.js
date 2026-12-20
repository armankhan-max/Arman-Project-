// Shot list: "Et si tu échangeais ton corps avec ta mère ?"
// Each shot starts at line L (+ fraction f of the line, + offset o seconds) and lasts until the next shot.
import * as THREE from 'three';
import { POSES } from './lib/rig.js';
import { snowGlobe, phoneProp, notebookProp, croissantBox, heelsProp, violinProp, chipsProp, spoonProp, croissantProp, postitProp, backpackProp, agendaProp, chalkProp, toyBoxProp, drawRules, drawBoard, drawGraph, drawElevator, drawAlarm, drawScreen } from './lib/sets.js';

const LEG = { toi: 0.6, maman: 0.7, lila: 0.396, sami: 0.6, prof: 0.74, garnier: 0.74, sandrine: 0.68, mamie: 0.62, hugo: 0.492, ines: 0.6 };
const seat = (n, hipY = 0.54) => hipY - LEG[n] * 0.53;
const SP = (arms, extra = {}) => { const a = POSES[arms] || {}; return { ...POSES.sit, armL: a.armL || POSES.sit.armL, armR: a.armR || POSES.sit.armR, handL: a.handL, handR: a.handR, head: a.head, ...extra }; };
const sit = (n, hip = 0.54, o = {}) => ({ pose: 'sit', seatH: seat(n, hip), ...o });

export const TAGS = ({ lt }) => [lt(31, 1) + 0.1, lt(109, 0) + 0.25];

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
    ui: [{ type: 'label', text: 'TOI', at: 'maman', at_: 0, L: 3, f: 0.6, dur: 6.5, bg: '#1f4fd6', arrow: true }] });
  sh(4, 0, { id: 'hook-quatre', set: 'classroom', light: EVE, cast: { ...hookCast('joy'), maman: { ...hookCast().maman, expr: 'joy', pose: SP('shrug'), at: 'prof' } }, dyn: hookDyn, cam: on('maman', 1.2, -30, { fov: 30 }), tags: false });
  sh(5, 0, { id: 'hook-glasses', set: 'classroom', light: EVE, cast: { ...hookCast('happy', 'shocked'), prof: { ...hookCast().prof, pose: SP('facepalm'), expr: 'shocked' } }, dyn: (E, u) => { hookDyn(E); E.cast.prof.glasses.visible = u < 0.6; }, cam: on('prof', 1.0, 15, { fov: 28, a: 0.15 }), tags: false });
  sh(6, 0, { id: 'hook-defend', set: 'classroom', light: EVE, cast: hookCast('happy', 'suspicious'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [-1.5, 1.55, -1.2], t: [-2.4, 1.15, -2.9], fov: 32 }, tags: false });
  sh(7, 0, { id: 'hook-door', set: 'classroom', light: EVE, cast: hookCast('nervous'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [2.6, 1.4, 2.0], t: [4.6, 1.35, 2.6], p2: [3.5, 1.38, 2.3], fov: 32 }, tags: false,
    ui: [{ type: 'label', text: 'MAMAN', at: 'toi', L: 7, f: 0.45, until: 'line', bg: '#8c1f3f', arrow: true }] });
  sh(7, 0.6, { id: 'hook-door2', set: 'classroom', light: EVE, cast: { ...hookCast('worried'), maman: { ...hookCast().maman, expr: 'worried', at: [4.6, 1.3, 2.6] } }, dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: on('maman', 1.1, -60, { fov: 30 }), tags: false });
  // rewind
  sh(8, 0, { id: 'rewind', set: 'classroom', light: EVE, cast: hookCast('worried'), dyn: hookDyn, cam: { p: [-0.2, 1.8, 0.4], t: [-2.4, 0.9, -2.5], p2: [0.6, 2.2, 1.6], fov: 34, spin: -25 }, tags: false, tint: 'rgba(40,60,160,0.25)',
    ui: [{ type: 'sfx', text: '◀◀ REWIND', x: 0.5, y: 0.5, at: 0.05, dur: 1.2, size: 120, color: '#7fd0ff' }, { type: 'flash', at: 1.1, dur: 0.35 }] });

  // ================= MORNING (bedroom) =================
  const bedDyn = (alarm = '06:58', top = true) => (E) => { const d = E.sets.bedroom.userData.dyn; if (d._a !== alarm) { drawAlarm(d.alarm, alarm); d._a = alarm; } d.topBlanket.visible = top; };
  const lying = (expr = 'sleepy', o = {}) => ({ p: [-1.55, 0.79, -0.25], rx: -90, r: 0, pose: 'bed', expr, noIdle: true, ...o });
  sh(8, 0.55, { id: 'alarm-0', set: 'bedroom', cast: { toi: lying('closed') }, dyn: bedDyn('06:58'), cam: { p: [-0.8, 0.62, -1.2], t: [-0.78, 0.56, -1.72], fov: 30, a: 0.25 },
    ui: [{ type: 'stamp', text: '6h58', at: 0.1, dur: 2.6 }] });
  sh(9, 0, { id: 'bed-top', set: 'bedroom', cast: { toi: lying('closed') }, dyn: bedDyn('06:58'), cam: { p: [-1.55, 2.3, -0.9], t: [-1.55, 0.95, -1.55], fov: 30, a: 0.15, roll: 0 },
    ui: [{ type: 'label', text: 'RÉVEIL : 7h00', x: 0.25, y: 0.2, at: 0.3, dur: 1.9, bg: '#2a6a3a' }] });
  sh(9, 0.5, { id: 'door-burst', set: 'bedroom', cast: { toi: lying('closed'), maman: { p: [2.3, 1.6], to: [1.2, 0.6], walkSpan: [0.2, 0.9], r: -110, pose: 'hips', expr: 'strict', at: 'toi' } }, dyn: bedDyn('06:58'),
    cam: { p: [-0.6, 1.3, 1.9], t: [2.2, 1.2, 1.4], fov: 32, shake: 1.2, shakeDur: 0.4 }, ui: [{ type: 'label', text: 'MAMAN : 6h58', x: 0.72, y: 0.18, at: 0.25, dur: 1.8, bg: '#8c1f3f' }, { type: 'sfx', text: 'BAM !', x: 0.78, y: 0.42, at: 0.05, dur: 0.8, size: 120 }] });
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
    ui: [{ type: 'label', text: 'SOURCILS DE MAMAN', x: 0.5, y: 0.14, L: 34, f: 0.6, until: 'line', bg: '#8c1f3f' }] });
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
  sh(47, 0, { id: 'office-enter', set: 'office', cast: { maman: offIn(), sandrine: sandrine() }, extras: officeWorkers(-30), dyn: officeDyn(), cam: { p: [-2.5, 1.9, 5.0], t: [2.0, 1.0, 0.5], p2: [-1.6, 1.7, 4.0], fov: 34 } });
  sh(47, 0.5, { id: 'office-freeze', set: 'office', cast: { maman: { p: [1.2, 0.4], r: -110, expr: 'deadpan' }, sandrine: sandrine({ expr: 'shocked' }) }, extras: officeWorkers(-20).map(x => ({ ...x, expr: 'shocked' })), dyn: officeDyn(),
    cam: { p: [2.6, 1.55, 3.3], t: [-2.0, 1.0, 0.0], fov: 30, a: 0.06, hand: 0.2 }, ui: [{ type: 'sfx', text: 'GLUPS', x: 0.3, y: 0.3, at: 0.3, dur: 0.8, size: 90 }] });
  sh(48, 0, { id: 'chips', set: 'office', cast: { sandrine: sandrine({ pose: SP('hold2'), expr: 'nervous', at: [1.2, 1.3, 0.4] }) }, props: { chips: { on: 'sandrine', hand: 'R', off: [0, -0.12, 0.06] } }, dyn: officeDyn(), cam: on('sandrine', 0.85, 35, { fov: 30, h: 0.25 }),
    ui: [{ type: 'label', text: 'SANDRINE', x: 0.24, y: 0.82, at: 0.1, dur: 1.6, bg: '#3f9a6a' }] });
  sh(48, 0.55, { id: 'chips-hide', set: 'office', cast: { sandrine: sandrine({ pose: SP('idle', { armR: [30, 10, 0, 20, 0], lean: 20 }), expr: 'worried', at: [2.4, 0.4, -1.4] }) }, dyn: officeDyn(), cam: on('sandrine', 0.95, 45, { fov: 32, h: 0.25 }) });
  sh(49, 0, { id: 'croissants', set: 'office', cast: { maman: { p: [4.9, -2.75], r: 180, pose: 'hold2', pose2: 'idle', at2: 0.7, expr: 'happy' } }, props: { cbox: (u) => u < 0.7 ? { on: 'maman', hand: 'R', off: [0.15, -0.1, 0.12] } : { p: [4.9, 1.12, -3.55] } }, dyn: officeDyn(),
    cam: { p: [3.3, 1.55, -1.9], t: [4.8, 1.05, -3.3], fov: 34, a: 0.12 } });
  sh(50, 0, { id: 'servez-vous', set: 'office', cast: { maman: { p: [4.3, -2.6], r: -65, pose: 'cheer', expr: 'joy', at: 'cam' } }, props: { cbox: { p: [4.9, 1.12, -3.55] } }, extras: officeWorkers(-40), dyn: officeDyn(), cam: on('maman', 1.5, 10, { fov: 32, ty: -0.35 }) });
  sh(51, 0, { id: 'personne', set: 'office', cast: { maman: { p: [4.3, -2.6], r: -65, pose: 'cheer', expr: 'joy' }, sandrine: sandrine({ expr: 'shocked', at: 'maman' }) }, props: { cbox: { p: [4.9, 1.12, -3.55] } }, extras: officeWorkers(-50).map(x => ({ ...x, expr: 'shocked', noIdle: true })), dyn: officeDyn(),
    cam: { p: [-0.5, 1.4, 4.2], t: [1.0, 1.0, 0.0], fov: 32, hand: 0 }, ui: [{ type: 'sfx', text: '…', x: 0.5, y: 0.3, at: 0.1, dur: 1.0 }] });
  sh(51, 0.5, { id: 'leve-main', set: 'office', cast: { sandrine: sandrine({ pose: SP('raiseR'), pose: { ...POSES.sitHand }, expr: 'worried', at: 'cam' }) }, dyn: officeDyn(), cam: on('sandrine', 0.95, 30, { fov: 30, h: 0.25 }) });
  sh(52, 0, { id: 'un-test', set: 'office', cast: { sandrine: sandrine({ pose: { ...POSES.sitHand }, expr: 'worried', at: [4.3, 1.4, -2.6] }) }, dyn: officeDyn(), cam: on('sandrine', 0.8, 35, { fov: 28, h: 0.2 }) });
  sh(53, 0, { id: 'garnier-in', set: 'office', cast: { garnier: { p: [5.6, 2.8], to: [3.2, 0.9], walkSpan: [0.1, 0.9], r: -120, pose: 'idle', expr: 'strict' }, maman: { p: [3.6, -1.6], r: 160, expr: 'deadpan', at: 'garnier' } }, extras: officeWorkers(30), dyn: officeDyn(),
    cam: { p: [0.2, 1.4, 3.6], t: [4.0, 1.4, 1.2], fov: 32 }, ui: [{ type: 'label', text: 'M. GARNIER · DIRECTEUR', x: 0.68, y: 0.84, at: 0.3, dur: 2.0, bg: '#5a6170' }] });
  sh(54, 0, { id: 'excel', set: 'office', cast: { garnier: { p: [3.2, 0.9], r: -150, pose: 'scold', expr: 'angry', at: 'maman' }, maman: { p: [3.0, -0.6], r: 10, expr: 'nervous', at: 'garnier' } }, dyn: officeDyn(), cam: on('garnier', 1.2, 35, { fov: 30, shake: 0.5 }) });
  const momDesk = (o = {}) => ({ p: [-1, -0.95], r: 180, ...sit('maman'), pose: SP('typing'), expr: 'deadpan', ...o });
  sh(55, 0, { id: 'computer', set: 'office', cast: { maman: momDesk() }, dyn: officeDyn('L:'), cam: { p: [0.4, 1.7, -0.1], t: [-1.0, 1.1, -1.5], fov: 34, a: 0.1 } });
  sh(55, 0.5, { id: 'mdp', set: 'office', cast: { maman: momDesk() }, dyn: officeDyn('L:'), cam: { p: [-0.35, 1.6, -0.55], t: [-1.0, 1.12, -1.75], fov: 30, a: 0.15 }, ui: [{ type: 'password', text: '', at: 0.1, until: 'line', L: 55 }] });
  sh(56, 0, { id: 'mdp-hugo', set: 'office', cast: { maman: momDesk({ expr: 'determined' }) }, dyn: officeDyn('L:XHugo'), cam: on('maman', 1.0, 55, { fov: 30, h: 0.15 }),
    ui: [{ type: 'password', text: 'Hugo', state: 'bad', L: 56, f: 0, dur: 1.9, typeDur: 0.4 }, { type: 'password', text: 'regle27', state: 'bad', L: 56, f: 0.48, until: 'line', typeDur: 0.5 }] });
  sh(57, 0, { id: 'mdp-ok', set: 'office', cast: { maman: momDesk({ expr: 'surprised' }) }, dyn: officeDyn('L:OK'), cam: { p: [-1.65, 1.6, -0.55], t: [-1.0, 1.12, -1.75], fov: 30, a: 0.15 },
    ui: [{ type: 'password', text: '(ton prénom)', state: 'ok', L: 57, f: 0, until: 'line', typeDur: 0.6 }] });
  sh(58, 0, { id: 'information', set: 'office', cast: { maman: momDesk({ expr: 'deadpan', over: { blush: 0.8 }, pose: SP('idle') }) }, dyn: officeDyn('excel'), cam: on('maman', 1.3, -55, { fov: 28, d2: 0.9, hand: 0.3, h: 0.15 }) });

  // ================= SCHOOL 1 =================
  const classKids = kidsClass([[-0.32, -0.43], [0.32, -0.43]]);
  const tCls = (o = {}) => ({ p: [-0.32, -0.42], r: 180, ...sit('toi', 0.5), expr: 'determined', ...o });
  const sami = (o = {}) => ({ p: [0.32, -0.42], r: 180, ...sit('sami', 0.5), expr: 'smug', ...o });
  const profB = (o = {}) => ({ p: [-1.4, -3.3], r: 10, pose: 'idle', expr: 'deadpan', ...o });
  sh(59, 0, { id: 'college', set: 'classroom', cast: { toi: tCls(), sami: sami(), prof: profB() }, extras: classKids, dyn: classDyn(), cam: { p: [2.8, 2.4, 4.8], t: [-0.5, 1.0, -1.5], p2: [2.0, 2.0, 3.8], fov: 34 } });
  sh(60, 0, { id: 'main-levee', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand }, expr: 'determined', at: 'prof' }), sami: sami({ at: 'toi' }), prof: profB({ at: 'toi' }) }, extras: classKids, dyn: classDyn(), cam: { p: [-0.6, 1.5, -2.6], t: [-0.1, 1.2, -0.4], fov: 32, a: 0.1 } });
  sh(60, 0.5, { id: 'pas-question', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand }, expr: 'determined', hop: 3 }), sami: sami({ at: 'toi', expr: 'suspicious' }), prof: profB({ pose: 'shrug', expr: 'deadpan', at: 'toi' }) }, extras: classKids, dyn: classDyn(), cam: on('prof', 2.0, 0, { fov: 30, wide: true }) });
  sh(61, 0, { id: 'qui-veut', set: 'classroom', cast: { toi: tCls({ pose: { ...POSES.sitHand } }), sami: sami(), prof: profB({ pose: 'presentR', at: 'cam' }) }, extras: classKids, dyn: classDyn(), cam: on('prof', 1.4, 0, { fov: 30 }) });
  sh(62, 0, { id: 'au-tableau', set: 'classroom', cast: { toi: { p: [-0.3, -0.5], to: [0.6, -3.55], walkSpan: [0, 0.35], r: 180, pose: 'idle', pose2: 'writeBoard', at2: 0.4, expr: 'determined', walk: 1.6 }, sami: sami({ at: 'toi', expr: 'shocked' }), prof: profB({ at: 'toi', expr: 'surprised' }) }, extras: classKids,
    props: { chalk: { on: 'toi', hand: 'R', off: [0, -0.1, 0.03] } }, dyn: classDyn(), cam: { p: [2.6, 1.6, -0.5], t: [0.4, 1.4, -3.6], fov: 32 }, ui: [{ type: 'sfx', text: 'ZOUM', x: 0.3, y: 0.4, at: 0.05, dur: 0.6, size: 100 }] });
  sh(63, 0, { id: 'sami-robot', set: 'classroom', cast: { toi: { p: [0.6, -3.55], r: 180, pose: 'writeBoard', expr: 'determined' }, sami: sami({ expr: 'suspicious', at: 'toi' }), prof: profB() }, extras: classKids, dyn: classDyn(), cam: on('sami', 1.2, 20, { fov: 30 }),
    ui: [{ type: 'label', text: '🤖 ROBOT ?', at: 'sami', L: 63, f: 0.55, until: 'line', bg: '#5a6a8a' }] });
  sh(64, 0, { id: 'mange-quoi', set: 'classroom', cast: { toi: tCls({ expr: 'strict', at: 'sami' }), sami: sami({ expr: 'suspicious', at: 'toi', pose: SP('think') }), prof: profB() }, extras: classKids, dyn: classDyn(), cam: on('sami', 1.2, -25, { fov: 30 }) });
  const cant = (o = {}) => ({ sami: { p: [-2.6, 1.65], r: 180, ...sit('sami', 0.51), pose: SP('presentR'), expr: 'smug', at: 'toi', ...(o.sami || {}) }, toi: { p: [-2.6, 0.15], r: 0, ...sit('toi', 0.51), expr: 'deadpan', at: 'sami', ...(o.toi || {}) } });
  const cantExtras = [{ kind: 'kid', i: 5, p: [-3.4, 0.15], r: 0, ...sit('toi', 0.51) }, { kind: 'kid', i: 6, p: [-1.0, 1.65], r: 180, ...sit('toi', 0.51) }, { kind: 'kid', i: 7, p: [2.0, 0.15], r: 0, ...sit('toi', 0.51) }, { kind: 'kid', i: 8, p: [1.2, 1.65], r: 180, ...sit('toi', 0.51) }, { kind: 'kid', i: 9, p: [-1.8, 0.15], r: 0, ...sit('toi', 0.51) }];
  sh(65, 0, { id: 'cantine', set: 'canteen', cast: cant(), extras: cantExtras, cam: { p: [0.6, 2.2, 4.4], t: [-2.4, 0.9, 0.9], p2: [-0.2, 1.8, 3.6], fov: 34 } });
  sh(65, 0.35, { id: 'revise', set: 'canteen', cast: cant(), extras: cantExtras, cam: on('sami', 1.2, 45, { fov: 30 }), ui: [{ type: 'label', text: 'RÉVISE EN CACHETTE', x: 0.5, y: 0.15, L: 65, f: 0.35, dur: 1.6, bg: '#2a6a3a' }] });
  sh(65, 0.68, { id: 'ficher', set: 'canteen', cast: cant({ toi: { expr: 'surprised' } }), extras: cantExtras, cam: on('toi', 1.15, 25, { fov: 30 }), ui: [{ type: 'label', text: 'FAIT SEMBLANT DE S\'EN FICHER', x: 0.5, y: 0.15, L: 65, f: 0.68, until: 'line', bg: '#5a3a8a' }] });
  sh(66, 0, { id: 'aide-ines', set: 'classroom', cast: { ines: { p: [0.32, 1.33], r: 180, ...sit('ines', 0.5), expr: 'happy', at: 'cam', pose: SP('waveR') } }, extras: classKids.slice(0, 6), dyn: classDyn(), cam: on('ines', 1.2, 15, { fov: 30, a: 0.12 }), tint: 'rgba(255,120,180,0.10)',
    ui: [{ type: 'label', text: '♥ INÈS', at: 'ines', L: 66, f: 0.6, until: 'line', bg: '#e85a9a' }] });
  sh(67, 0, { id: 'qui-ines', set: 'canteen', cast: cant({ toi: { expr: 'suspicious', lean: 10 } }), extras: cantExtras, cam: on('toi', 1.0, 15, { fov: 28, a: 0.15 }) });
  sh(68, 0, { id: 'trois-mois', set: 'canteen', cast: cant({ sami: { pose: SP('facepalm'), expr: 'deadpan' } }), extras: cantExtras, cam: on('sami', 1.2, -15, { fov: 30 }) });
  sh(69, 0, { id: '47', set: 'canteen', cast: cant({ toi: { pose: SP('phone'), expr: 'surprised' } }), props: { phone: { on: 'toi', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: cantExtras, cam: on('toi', 1.0, 35, { fov: 30 }),
    ui: [{ type: 'phone', title: 'Messages', avatar: '#2f6bff', L: 69, f: 0.25, until: 'line', badge: '47', badgeSub: 'MESSAGES NON LUS', badgeAt: 0.4, msgs: [] }] });
  sh(70, 0, { id: '46-maman', set: 'canteen', cast: cant({ toi: { pose: SP('phone'), expr: 'nervous' } }), extras: cantExtras,
    cam: on('toi', 1.3, -30, { fov: 30 }), ui: [{ type: 'phone', title: 'Maman (46)', avatar: '#8c1f3f', L: 70, f: 0, until: 'line', x: 0.3, msgs: [{ text: 'Tu es arrivé ?', at: 0 }, { text: 'Réponds.', at: 0.15 }, { text: 'Règle 15 !!!', at: 0.3 }, { text: 'Je vois que tu as lu.', at: 0.45 }, { text: '??', at: 0.6 }, { text: '…', at: 0.7 }] }] });

  // ================= OFFICE 2 (meeting) =================
  const meet = (o = {}) => ({
    garnier: { p: [-5.3, 1.3], r: 70, pose: 'presentR', expr: 'strict', at: 'maman', ...(o.garnier || {}) },
    maman: { p: [-3.1, 2.6], r: -100, ...sit('maman'), expr: 'deadpan', at: 'garnier', ...(o.maman || {}) },
    sandrine: { p: [-3.1, 1.7], r: -90, ...sit('sandrine'), expr: 'nervous', at: 'garnier', ...(o.sandrine || {}) },
  });
  const meetX = [{ kind: 'adult', i: 4, p: [-5.0, 3.3], r: 100, ...sit('maman'), expr: 'worried' }, { kind: 'adult', i: 5, p: [-5.0, 2.5], r: 110, ...sit('maman'), expr: 'nervous' }];
  sh(71, 0, { id: 'meeting', set: 'office', cast: meet(), extras: meetX, dyn: (E, u) => officeDyn('excel', 0, Math.min(1, u * 1.6))(E), cam: { p: [-0.8, 1.9, 5.8], t: [-4.8, 1.2, 2.0], p2: [-1.6, 1.7, 4.6], fov: 34 } });
  sh(71, 0.5, { id: 'graph', set: 'office', cast: meet({ garnier: { pose: 'pointR', r: -60, at: [-5.97, 1.6, 2.5] } }), extras: meetX, dyn: (E, u) => officeDyn('excel', 0, Math.min(1, 0.4 + u))(E), cam: { p: [-3.0, 1.6, 2.4], t: [-5.97, 1.5, 2.5], fov: 34, a: 0.15 },
    ui: [{ type: 'sfx', text: '↘ -40 %', x: 0.5, y: 0.25, at: 0.3, dur: 1.4, size: 100, color: '#ff4a4a' }] });
  sh(72, 0, { id: 'baisse', set: 'office', cast: meet({ garnier: { pose: 'scold', expr: 'angry' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: { p: [-3.45, 1.55, 0.55], t: [-5.3, 1.6, 1.3], fov: 30, shake: 0.6, a: 0.12 } });
  sh(73, 0, { id: 'brace', set: 'office', cast: meet({ sandrine: { expr: 'worried', pose: SP('cheeks') } }), extras: meetX.map(x => ({ ...x, expr: 'shocked' })), dyn: officeDyn('excel', 0, 1), cam: { p: [-4.45, 1.62, 1.25], t: [-3.1, 1.32, 1.7], fov: 30, a: 0.1 }, ui: [{ type: 'label', text: 'EXPLOSION DANS 3… 2…', x: 0.5, y: 0.15, at: 0.2, dur: 2.0, bg: '#d0203a' }] });
  sh(73, 0.5, { id: 'calm', set: 'office', cast: meet({ maman: { expr: 'tender' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: { p: [-4.45, 1.65, 3.05], t: [-3.1, 1.35, 2.6], fov: 30, a: 0.14 } });
  sh(74, 0, { id: 'aider', set: 'office', cast: meet({ maman: { expr: 'happy', pose: SP('presentR') } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.15, -10, { fov: 30 }) });
  sh(75, 0, { id: 'blinks', set: 'office', cast: meet({ garnier: { pose: 'idle', expr: 'surprised', noIdle: true } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('garnier', 1.1, 0, { fov: 28, hand: 0 }) });
  sh(75, 0.45, { id: 'chien', set: 'office', cast: meet({ garnier: { pose: 'facepalm', expr: 'cry' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('garnier', 1.4, 25, { fov: 30, a: 0.15 }),
    ui: [{ type: 'bubble', text: 'Mon chien… Biscotte… snif', at: 'garnier', L: 75, f: 0.55, until: 'line' }] });
  sh(76, 0, { id: 'croissant-cry', set: 'office', cast: meet({ sandrine: { expr: 'cry', pose: SP('holdUpR') } }), props: { croissant: { on: 'sandrine', hand: 'R', off: [0, -0.1, 0.05] } }, extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('sandrine', 1.05, -30, { fov: 30 }) });
  sh(77, 0, { id: 'vibre2', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'surprised' } }), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.0, 20, { fov: 30, shake: 0.2 }) });
  sh(77, 0.35, { id: 'msg-from-me', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'deadpan' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.6, 40, { fov: 32 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#1f4fd6', L: 77, f: 0.35, until: 'line', msgs: [{ text: 'C\'est maman.', at: 0.2 }] }] });
  sh(78, 0, { id: 'corde-msg', set: 'office', cast: meet({ maman: { pose: SP('phone'), expr: 'deadpan' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.6, 40, { fov: 32 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#1f4fd6', L: 78, f: 0, until: 'line', msgs: [{ text: 'C\'est maman.', at: 0 }, { text: 'POURQUOI ton prof de sport veut que je grimpe à une CORDE ?', at: 0.2 }] }] });
  sh(79, 0, { id: 'reponse', set: 'office', cast: meet({ maman: { pose: SP('phone2'), expr: 'smug' } }), extras: meetX, dyn: officeDyn('excel', 0, 1), cam: on('maman', 1.2, -20, { fov: 30 }),
    ui: [{ type: 'phone', title: 'Moi (mon tél)', avatar: '#1f4fd6', L: 79, f: 0, until: 'line', msgs: [{ text: 'POURQUOI ton prof de sport veut que je grimpe à une CORDE ?', at: 0 }, { text: 'Bon courage 💪', me: true, at: 0.3 }] }, { type: 'rule', head: 'RÈGLE N°15', text: 'Réponse en 1 min 59 ✔', L: 79, f: 0.5, until: 'line', y: 900, border: '#2a9a4a' }] });

  // ================= GYM =================
  const rope = (o = {}) => ({ p: [1.5, 2.3, -1.15], r: 0, pose: 'climb', expr: 'dizzy', noIdle: false, ...o });
  sh(80, 0, { id: 'gym', set: 'gym', cast: { toi: rope({ expr: 'worried' }), sami: { p: [2.6, 0.4], r: -140, pose: 'hips', expr: 'smug', at: 'toi' } }, extras: [{ kind: 'kid', i: 2, p: [-1, 1.5], r: 160, pose: 'crossed' }, { kind: 'kid', i: 3, p: [-2, 1.0], r: 140 }, { kind: 'kid', i: 4, p: [3.5, 1.5], r: -150, pose: 'cheer' }],
    cam: { p: [3.0, 0.5, 3.2], t: [1.5, 2.6, -1.2], p2: [2.6, 0.7, 2.6], fov: 36 }, ui: [{ type: 'label', text: '3 MÈTRES', x: 0.7, y: 0.5, L: 80, f: 0.1, dur: 2.0, bg: '#2a6ad0' }] });
  sh(80, 0.55, { id: 'vertige', set: 'gym', cast: { toi: rope({ expr: 'dizzy' }) }, cam: on('toi', 1.3, 20, { fov: 30, h: 0.4, roll: 8, rollAnim: true }), ui: [{ type: 'sfx', text: 'VERTIGE', x: 0.28, y: 0.3, L: 80, f: 0.82, until: 'line', size: 90, color: '#a8ff7a' }] });
  sh(81, 0, { id: 'descends', set: 'gym', cast: { toi: rope({ expr: 'worried' }), sami: { p: [2.0, 0.0], r: -160, pose: 'hips', expr: 'smug', at: 'toi' } }, cam: on('sami', 1.4, 20, { fov: 30, h: -0.5, ty: 0.2 }) });
  sh(82, 0, { id: 'regle29', set: 'gym', cast: { toi: rope({ expr: 'angry' }), sami: { p: [2.0, 0.0], r: -160, pose: 'hips', expr: 'joy', at: 'toi' } }, cam: { p: [1.6, 3.0, 0.4], t: [1.5, 2.9, -1.25], p2: [2.6, 1.6, 5.0], t2: [1.4, 2.0, -1.2], fov: 34, e: 'out' } });

  // ================= EMOTION =================
  const recess = { hemi: 0.95, sun: 1.6 };
  const noteDesk = (o = {}) => ({ toi: { p: [-0.32, -0.42], r: 180, ...sit('toi', 0.5), pose: SP('typing', { head: [24, 0, 0] }), expr: 'deadpan', ...o } });
  sh(83, 0, { id: 'recre', set: 'classroom', light: recess, cast: noteDesk(), props: { note: { p: [-0.3, 0.75, -0.85], rot: [0, 180, 0] } }, dyn: classDyn(), cam: { p: [-1.6, 1.55, -2.3], t: [-0.32, 1.05, -0.5], p2: [-1.2, 1.45, -1.9], fov: 32 } });
  sh(84, 0, { id: 'liste', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 84, f: 0.2, until: 'line', lines: [] }] });
  sh(85, 0, { id: 'choses', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 85, f: 0, until: 'line', title: 'Choses que j\'aimerais que maman me dise :', lines: [] }] });
  sh(86, 0, { id: 'bravo', set: 'classroom', light: recess, cast: noteDesk(), dyn: classDyn(), cam: { p: [0.25, 1.75, -0.15], t: [-0.3, 0.78, -0.9], fov: 32 },
    ui: [{ type: 'note', math: true, L: 86, f: 0, until: 'line', title: 'Choses que j\'aimerais que maman me dise :', lines: [{ text: '1. « Bravo. »', at: 0.3 }, { text: '2. « Bravo. »', at: 1.4 }, { text: '3. « Je sais que t\'as essayé. »', at: 2.5, dur: 0.9 }], tear: [300, 200] }] });
  sh(87, 0, { id: 'ferme', set: 'classroom', light: recess, cast: noteDesk({ expr: 'sad', pose: SP('hold2', { head: [10, 0, 0] }) }), props: { note: { on: 'toi', hand: 'R', off: [0.1, -0.1, 0.1], rot: [90, 0, 0] } }, dyn: classDyn(), cam: on('toi', 1.3, 30, { fov: 30 }) });
  sh(87, 0.45, { id: 'pleure', set: 'classroom', light: recess, cast: noteDesk({ expr: 'cry', pose: SP('idle', { head: [12, 0, 0] }) }), dyn: classDyn(), cam: on('toi', 1.0, 12, { fov: 28, a: 0.15, hand: 0.4 }), tint: 'rgba(40,60,140,0.10)' });
  sh(88, 0, { id: 'tiroir', set: 'office', cast: { maman: momDesk({ pose: SP('holdR', { lean: 16 }), expr: 'deadpan', head: [20, 0, 0] }) }, dyn: (E, u) => officeDyn('excel', Math.min(1, u * 2))(E), cam: { p: [0.6, 1.2, -0.2], t: [-0.4, 0.55, -1.5], fov: 32, a: 0.12 } });
  sh(89, 0, { id: 'refus', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'surprised' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.3, 60, { fov: 30, h: 0.2 }),
    ui: [{ type: 'letter', L: 89, f: 0.15, until: 'line', stack: 4, rot: -3 }] });
  sh(90, 0, { id: 'photo', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'sad' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.2, -60, { fov: 30, a: 0.1, h: 0.2 }),
    ui: [{ type: 'photo', L: 90, f: 0.15, until: 'line', rot: -4 }] });
  sh(91, 0, { id: 'photo-back', set: 'office', cast: { maman: momDesk({ pose: SP('hold2'), expr: 'sad' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.1, 60, { fov: 30, h: 0.2 }),
    ui: [{ type: 'photo', L: 91, f: 0.05, until: 'line', rot: 3, back: 'Plus jamais ça\npour mon fils.' }] });
  sh(92, 0, { id: 'comprend', set: 'office', cast: { maman: momDesk({ pose: SP('idle'), expr: 'sad', at: 'cam' }) }, dyn: officeDyn('excel', 1), cam: on('maman', 1.3, -55, { fov: 28, d2: 0.85, hand: 0.4, h: 0.2 }) });
  sh(92, 0.6, { id: 'fridge-flash', set: 'kitchen', cast: {}, dyn: kitchenDyn('all'), cam: { p: [0.95, 1.3, -1.2], t: [0.93, 1.28, -2.25], fov: 32, a: 0.2 }, tint: 'rgba(255,220,160,0.18)', tags: false });

  // ================= PARENT-TEACHER MEETING =================
  sh(93, 0, { id: 'soir', set: 'classroom', light: EVE, cast: { prof: hookCast().prof, maman: { p: [0.5, 0.8], to: [-2.4, -1.68], walkSpan: [0, 0.6], r: -120, pose: 'idle', pose2: SP('idle'), at2: 0.75, seatH: seat('maman', 0.53), expr: 'deadpan', faceMove: false } },
    dyn: classDyn('meeting', 0, true), cam: { p: [1.8, 2.0, 3.0], t: [-1.8, 0.9, -2.2], p2: [1.2, 1.8, 2.2], fov: 34 } });
  sh(94, 0, { id: 'cb-quatre', set: 'classroom', light: EVE, cast: hookCast('deadpan'), dyn: hookDyn, cam: on('prof', 1.3, -25, { fov: 28 }) });
  sh(95, 0, { id: 'cb-enorme', set: 'classroom', light: EVE, cast: { ...hookCast(), maman: { ...hookCast().maman, expr: 'joy', pose: SP('shrug') } }, dyn: hookDyn, cam: on('maman', 1.2, 35, { fov: 30 }) });
  sh(96, 0, { id: 'cb-defend', set: 'classroom', light: EVE, cast: hookCast('happy', 'suspicious'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [-1.5, 1.55, -1.2], t: [-2.4, 1.15, -2.9], fov: 32 } });
  sh(97, 0, { id: 'cb-door', set: 'classroom', light: EVE, cast: hookCast('nervous'), dyn: (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; }, cam: { p: [3.5, 1.38, 2.3], t: [4.6, 1.35, 2.6], fov: 32, a: 0.1 } });
  sh(97, 0.4, { id: 'door-open', set: 'classroom', light: EVE, cast: { ...hookCast('surprised'), toi: { p: [5.1, 2.62], to: [-1.75, -1.68], walkSpan: [0.15, 0.85], r: -110, pose: 'idle', pose3: SP('idle'), at3: 0.88, seatH: seat('toi', 0.53), expr: 'determined', faceMove: false, r2: 180, rAt: 0.85 } },
    dyn: (E, u) => { classDyn('meeting', 0, true)(E); E.sets.classroom.userData.dyn.door.rotation.y = -Math.min(1, u * 4) * 1.3; E.cast.prof.glasses.visible = false; }, cam: { p: [0.8, 2.0, 2.6], t: [-1.0, 0.9, -1.0], fov: 36 } });
  const meet3 = (o = {}) => ({ ...hookCast(), toi: { p: [-1.75, -1.68], r: 180, ...sit('toi', 0.53), expr: 'determined', at: 'prof', ...(o.toi || {}) }, maman: { ...hookCast().maman, expr: 'surprised', at: 'toi', ...(o.maman || {}) }, prof: { ...hookCast().prof, ...(o.prof || {}) } });
  const noGl = (E) => { hookDyn(E); E.cast.prof.glasses.visible = false; };
  sh(98, 0, { id: 'je-vais-remonter', set: 'classroom', light: EVE, cast: meet3({ toi: { pose: SP('presentR') } }), dyn: noGl, cam: on('toi', 1.2, -35, { fov: 30 }) });
  sh(98, 0.55, { id: 'mere-raison', set: 'classroom', light: EVE, cast: meet3({ maman: { expr: 'tender' } }), dyn: noGl, cam: on('maman', 1.1, 35, { fov: 30, a: 0.12 }) });
  sh(99, 0, { id: 'regard1', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'toi', expr: 'suspicious' } }), dyn: noGl, cam: { ots: ['maman', 'prof'], side: -1, off: 0.75, fov: 28, hand: 0 } });
  sh(99, 0.33, { id: 'regard2', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'maman', expr: 'suspicious' } }), dyn: noGl, cam: { ots: ['toi', 'prof'], side: 1, off: 0.75, fov: 26, hand: 0 } });
  sh(99, 0.66, { id: 'regard3', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'toi', expr: 'surprised' } }), dyn: noGl, cam: { ots: ['maman', 'prof'], side: -1, off: 0.8, fov: 22, hand: 0, a: 0.25 } });
  sh(100, 0, { id: 'tout-va-bien', set: 'classroom', light: EVE, cast: meet3({ prof: { at: 'cam', expr: 'suspicious' }, toi: { expr: 'happy', at: 'maman' }, maman: { expr: 'happy', at: 'toi' } }), dyn: noGl, cam: { p: [-0.3, 1.7, -0.2], t: [-2.1, 1.0, -2.4], p2: [-0.6, 1.6, -0.6], fov: 34 } });

  // ================= STAIRS =================
  const stairs = (o = {}) => ({ toi: { p: [-1.95, 0.3], r: 0, ...sit('toi', 0.92), pose: SP('idle', { head: [10, 0, 0] }), expr: 'sad', ...(o.toi || {}) }, maman: { p: [-1.25, 0.3], r: 0, ...sit('maman', 0.92), pose: SP('holdR'), expr: 'sad', ...(o.maman || {}) } });
  const stDyn = (fl = '3') => (E) => { const d = E.sets.stairs.userData.dyn; if (d._e !== fl) { drawElevator(d.elev, fl); d._e = fl; } };
  sh(101, 0, { id: 'stairs', set: 'stairs', amb: 0.25, cast: stairs(), props: { heels: { on: 'maman', hand: 'R', off: [0, -0.1, 0.06], rot: [0, 90, 0] } }, dyn: stDyn(), cam: { p: [1.4, 1.5, 3.8], t: [-1.5, 1.1, 0.3], p2: [0.8, 1.4, 3.0], fov: 34 } });
  sh(101, 0.55, { id: 'heels', set: 'stairs', amb: 0.25, cast: stairs(), props: { heels: { on: 'maman', hand: 'R', off: [0, -0.1, 0.06], rot: [0, 90, 0] } }, dyn: stDyn(), cam: { p: [-0.6, 1.0, 1.6], t: [-1.2, 0.75, 0.45], fov: 32, a: 0.12 } });
  sh(102, 0, { id: 'liste-lue', set: 'stairs', amb: 0.25, cast: stairs({ toi: { at: 'maman', expr: 'sad' } }), dyn: stDyn(), cam: on('toi', 1.1, 25, { fov: 30 }) });
  sh(103, 0, { id: 'photo-trouvee', set: 'stairs', amb: 0.25, cast: stairs({ maman: { at: 'toi', expr: 'sad', pose: SP('idle') } }), dyn: stDyn(), cam: on('maman', 1.1, -25, { fov: 30 }) });
  sh(104, 0, { id: 'elevator', set: 'stairs', amb: 0.25, cast: stairs({ toi: { at: [1.6, 2.5, -2.9] }, maman: { at: [1.6, 2.5, -2.9], pose: SP('idle') } }), dyn: (E, u) => stDyn(['2', '3', '4', '5', '4', '3', '2'][Math.min(6, Math.floor(u * 7))])(E), cam: { p: [0.2, 1.5, 3.6], t: [-0.6, 1.4, -1.0], fov: 38, hand: 0.2 } });
  sh(104, 0.5, { id: 'elev-ind', set: 'stairs', amb: 0.25, cast: stairs(), dyn: (E, u) => stDyn(['4', '3', '2', '1'][Math.min(3, Math.floor(u * 4))])(E), cam: { p: [1.6, 2.4, -1.8], t: [1.6, 2.55, -2.9], fov: 30, a: 0.1 }, ui: [{ type: 'sfx', text: 'DING', x: 0.7, y: 0.3, at: 0.5, dur: 0.6, size: 80 }] });
  sh(105, 0, { id: 'inspire', set: 'stairs', amb: 0.25, cast: stairs({ toi: { pose: SP('idle', { lean: -10, head: [-10, 0, 0] }), expr: 'closed' }, maman: { pose: SP('idle', { lean: -10, head: [-10, 0, 0] }), expr: 'closed' } }), dyn: stDyn('2'), cam: { p: [-1.6, 2.0, 2.8], t: [-1.6, 1.72, 0.3], p2: [-1.6, 1.98, 2.3], fov: 32 } });
  sh(106, 0, { id: 'fier', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'tender', at: 'maman' }, maman: { expr: 'tender', at: 'toi', pose: SP('idle') } }), dyn: stDyn('2'), cam: { p: [-1.6, 2.0, 2.5], t: [-1.6, 1.75, 0.3], p2: [-1.6, 1.98, 1.95], fov: 30 }, tint: 'rgba(255,190,120,0.10)' });
  sh(108, 0, { id: 'globe-glow', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'surprised', at: [-1.6, 0.95, 0.4] }, maman: { expr: 'surprised', pose: SP('idle'), at: [-1.6, 0.95, 0.4] } }), props: { globe: { p: [-1.6, 0.85, 0.42], spin: 1 } }, dyn: stDyn('2'), cam: { p: [-1.6, 1.1, 1.1], t: [-1.6, 0.95, 0.42], fov: 30, orbit: 40 },
    ui: [{ type: 'swirl', at: 0, until: 'line', L: 108 }] });
  sh(109, 0, { id: 'pouf2', set: 'stairs', amb: 0.25, cast: stairs({ toi: { expr: 'dizzy' }, maman: { expr: 'dizzy', pose: SP('idle') } }), puff: { p: [-1.6, 1.2, 0.3], r: 2.0, dur: 1.0 }, dyn: stDyn('2'), cam: { p: [0.2, 1.5, 3.4], t: [-1.6, 1.1, 0.3], fov: 36, spin: -360, shake: 1.2 },
    ui: [{ type: 'flash', at: 0, dur: 0.45 }, { type: 'sfx', text: 'POUF !', x: 0.5, y: 0.45, at: 0.05, dur: 1.1, size: 180, color: '#ffd23a' }] });

  // ================= ENDING =================
  sh(110, 0, { id: 'lendemain', set: 'bedroom', cast: { toi: lying('worried', { look: [0.6, 0] }) }, dyn: bedDyn('06:58'), cam: { p: [-0.8, 0.62, -1.2], t: [-0.78, 0.56, -1.72], fov: 30, a: 0.2 }, tags: false,
    ui: [{ type: 'stamp', text: 'Le lendemain · 6h58', at: 0.1, dur: 3.0 }] });
  sh(110, 0.45, { id: 'door2', set: 'bedroom', cast: { toi: lying('worried'), maman: { p: [2.3, 1.6], to: [-0.55, -0.9], walkSpan: [0.1, 0.95], r: -110, pose: 'idle', expr: 'deadpan', at: 'toi' } }, dyn: bedDyn('06:58'), cam: { p: [-0.6, 1.3, 1.9], t: [2.2, 1.2, 1.4], p2: [-0.9, 1.3, 1.6], t2: [-0.6, 1.2, -0.8], fov: 32 } });
  sh(111, 0, { id: 'bravo-m', set: 'bedroom', cast: { toi: lying('worried'), maman: { p: [-0.55, -0.9], r: -100, pose: 'idle', expr: 'tender', at: 'toi' } }, dyn: bedDyn('06:59'), cam: on('maman', 1.2, 25, { fov: 30, a: 0.12 }) });
  sh(112, 0, { id: 'pour-quoi', set: 'bedroom', cast: { toi: lying('surprised', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'idle', expr: 'happy', at: 'toi' } }, dyn: bedDyn('06:59'), cam: { p: [-1.4, 1.55, -0.75], t: [-1.55, 0.95, -1.6], fov: 28 } });
  sh(113, 0, { id: 'anticipe', set: 'bedroom', cast: { toi: lying('happy', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'crossed', expr: 'proud', at: 'toi' } }, dyn: bedDyn('06:59'), cam: on('maman', 1.3, 30, { fov: 30 }) });
  sh(113, 0.6, { id: 'smile-toi', set: 'bedroom', cast: { toi: lying('joy', { look: [0.7, -0.3] }), maman: { p: [-0.55, -0.9], r: -100, pose: 'crossed', expr: 'proud', at: 'toi' } }, dyn: bedDyn('06:59'), cam: { p: [-1.4, 1.5, -0.8], t: [-1.55, 0.95, -1.6], fov: 28, a: 0.1 } });
  sh(114, 0, { id: 'fridge-one', set: 'kitchen', cast: {}, dyn: kitchenDyn('one'), cam: { p: [0.95, 1.35, -0.6], t: [0.93, 1.28, -2.25], p2: [0.93, 1.3, -1.4], fov: 32 }, tags: false,
    ui: [{ type: 'rule', head: 'RÈGLE N°1', text: 'On se parle.', L: 114, f: 0.65, until: 'line', border: '#2a6a3a' }] });
  sh(115, 0, { id: 'regle2', set: 'kitchen', cast: {}, dyn: kitchenDyn('one'), cam: { p: [0.9, 1.1, -1.8], t: [0.88, 1.05, -2.25], fov: 30, a: 0.15 }, tags: false, ui: [{ type: 'rule', head: 'RÈGLE N°2', text: 'Hugo, on s\'en fiche.', at: 0.3, until: 'line', L: 115, border: '#5a5a6a' }] });
  sh(115, 0.55, { id: 'hugo-sad', set: 'studio', cast: { hugo: { p: [0, 0], r: 0, pose: 'lookDown', expr: 'sad' } }, props: { violin: { on: 'hugo', hand: 'R' } }, dyn: hugoDyn('#9aa8c8'), cam: { p: [0, 0.9, 2.2], t: [0, 0.7, 0], fov: 32, a: 0.1 }, tags: false,
    ui: [{ type: 'sfx', text: 'snif', x: 0.66, y: 0.3, at: 0.2, dur: 0.9, size: 80 }] });
  const kEnd = (o = {}) => ({ maman: { p: [1.4, 0.9], r: -150, pose: 'phone', expr: 'happy', ...(o.maman || {}) }, toi: { p: K.toi, r: 0, ...sit('toi'), expr: 'happy', at: 'maman', ...(o.toi || {}) }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'happy', ...(o.lila || {}) } });
  sh(116, 0, { id: 'appel', set: 'kitchen', cast: kEnd(), props: { phone: { on: 'maman', hand: 'R', off: [0, -0.1, 0.04], rot: [-60, 0, 0] } }, dyn: kitchenDyn('one'), cam: { p: [0.4, 1.6, 3.8], t: [0.6, 1.0, 0.0], fov: 34 }, tags: false,
    ui: [{ type: 'phone', title: 'Mamie Odette', avatar: '#8a5ab8', subtitle: 'Appel vidéo…', L: 116, f: 0.4, until: 'line', msgs: [] }] });
  sh(117, 0, { id: 'mamie', set: 'mamie', cast: { mamie: { p: [0, -1.35], r: 0, ...sit('mamie', 0.6), pose: SP('waveR'), expr: 'smug', at: 'cam' } }, cam: { p: [0, 1.15, 0.6], t: [0, 1.05, -1.35], fov: 34, a: 0.08 }, tags: false,
    ui: [{ type: 'label', text: '● APPEL VIDÉO · MAMIE ODETTE', x: 0.5, y: 0.08, at: 0, bg: '#d0203a', size: 32 }] });
  sh(118, 0, { id: 'blanche', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.0, 0, { fov: 28, d2: 0.75, e: 'out' }), tags: false,
    ui: [{ type: 'flash', at: 0.3, dur: 0.5, max: 0.6 }] });
  sh(119, 0, { id: 'c-etait-toi', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.2, -25, { fov: 30, shake: 0.3 }), tags: false });
  sh(119, 0.45, { id: 'flash-1994', set: 'kitchen', cast: kEnd({ maman: { expr: 'shocked', pose: 'phone' } }), dyn: kitchenDyn('one'), cam: on('maman', 1.2, -25, { fov: 30 }), tags: false, tint: 'rgba(200,160,90,0.25)',
    ui: [{ type: 'photo', L: 119, f: 0.45, until: 'line', rot: 5, x: 0.5, y: 0.5 }] });
  sh(120, 0, { id: 'mamie-wink', set: 'mamie', cast: { mamie: { p: [0, -1.35], r: 0, ...sit('mamie', 0.6), pose: SP('crossed'), expr: 'proud', at: 'cam' } }, cam: { p: [0, 1.12, 0.3], t: [0, 1.08, -1.35], fov: 32, a: 0.12 }, tags: false,
    ui: [{ type: 'label', text: '● APPEL VIDÉO · MAMIE ODETTE', x: 0.5, y: 0.08, at: 0, bg: '#d0203a', size: 32 }] });
  sh(120, 0.6, { id: 'toi-mom-look', set: 'kitchen', cast: kEnd({ maman: { expr: 'surprised', pose: 'phone', at: 'toi' }, toi: { expr: 'smug', at: 'maman' } }), dyn: kitchenDyn('one'), cam: { p: [0.4, 1.6, 3.4], t: [0.6, 1.0, 0.0], fov: 34 }, tags: false });
  const lilaCat = (o = {}) => ({ lila: { p: [1.4, 1.6], r: 90, pose: 'holdUpR', expr: 'smug', at: [2.4, 0.3, 1.6], ...(o.lila || {}) } });
  const catD = (expr = 'smug') => (E, u, t) => { kitchenDyn('one')(E); const c = E.cast.chat; c.root.visible = true; c.root.position.set(2.45, 0, 1.6); c.root.rotation.set(0, Math.PI, 0); c.update({ t, expr }); };
  sh(121, 0, { id: 'lila-globe', set: 'kitchen', cast: lilaCat(), props: { globe: { on: 'lila', hand: 'R', off: [0, -0.1, 0.08] } }, dyn: catD(), cam: { p: [1.9, 0.9, 3.4], t: [1.9, 0.5, 1.5], fov: 32, a: 0.1 }, tags: false });
  sh(122, 0, { id: 'lila-cri', set: 'kitchen', cast: lilaCat({ lila: { expr: 'angry', pose: 'scold' } }), props: { globe: { on: 'lila', hand: 'L', off: [0, -0.1, 0.08] } }, dyn: catD('suspicious'), cam: on('lila', 1.1, 30, { fov: 30, shake: 0.3 }), tags: false });
  sh(122, 0.55, { id: 'chat', set: 'kitchen', cast: lilaCat(), dyn: catD('shocked'), cam: { p: [1.55, 0.55, 2.35], t: [2.45, 0.32, 1.6], fov: 30, a: 0.15 }, tags: false });
  sh(123, 0, { id: 'pouf3', set: 'kitchen', cast: lilaCat({ lila: { expr: 'dizzy' } }), dyn: catD('dizzy'), puff: { p: [1.9, 0.6, 1.6], r: 1.6, dur: 1.0 }, cam: { p: [1.9, 1.0, 3.6], t: [1.9, 0.5, 1.5], fov: 34, spin: 360, shake: 1 }, tags: false,
    ui: [{ type: 'flash', at: 0, dur: 0.4 }, { type: 'sfx', text: 'POUF !', x: 0.5, y: 0.45, at: 0.05, dur: 1.0, size: 180, color: '#ffd23a' }] });
  sh(124, 0, { id: 'cat-room', set: 'bedroom', cast: {}, props: { toybox: { p: [-1.2, 0.0, 0.6] } }, dyn: (E, u, t) => { bedDyn('07:30', false)(E); const o = E.sets.bedroom.position, c = E.cast.chat; c.root.visible = true; c.root.position.set(o.x - 1.55, o.y + 0.64, o.z - 0.6); c.root.rotation.set(0, -Math.PI / 2, 0); c.update({ t, expr: 'proud' }); },
    cam: { p: [0.2, 1.4, 1.6], t: [-1.4, 0.7, -0.7], fov: 34, a: 0.1 }, tags: false, ui: [{ type: 'label', text: 'CHAMBRE RANGÉE ✔', x: 0.5, y: 0.15, at: 0.2, dur: 2.0, bg: '#2a9a4a' }] });
  sh(124, 0.5, { id: 'lila-gamelle', set: 'kitchen', cast: { lila: { p: [2.2, 0.1, 1.6], r: 90, pose: 'crawl', expr: 'joy', noIdle: true } }, props: { bowl: { p: [2.85, 0, 1.6] } }, dyn: kitchenDyn('one'), cam: { p: [3.3, 0.7, 2.7], t: [2.6, 0.3, 1.6], fov: 32, a: 0.12 }, tags: false, ui: [{ type: 'sfx', text: 'CROC CROC', x: 0.3, y: 0.3, at: 0.4, dur: 1.4, size: 100 }] });
  // end card
  sh(124, 1, { o: 0.6, id: 'endcard', set: 'kitchen', cast: { toi: { p: K.toi, r: 0, ...sit('toi'), expr: 'smug', at: 'cam' }, maman: { p: [1.4, 0.4], r: -60, expr: 'happy', pose: 'crossed', at: 'cam' }, lila: { p: K.lila, r: 0, ...sit('lila'), expr: 'joy', pose: SP('cheer') } }, dyn: kitchenDyn('one'),
    cam: { p: [0.4, 1.5, 3.6], t: [0.5, 1.0, 0.0], p2: [0.4, 1.6, 4.4], fov: 34 }, tags: false,
    ui: [{ type: 'title', text: 'ET TOI ?', at: 0.3, y: 260, size: 120 }, { type: 'title', text: 'Avec qui tu échangerais ?', at: 0.8, y: 380, size: 70, color: '#ffffff', font: 'Kalam' }] });
  return S;
}
