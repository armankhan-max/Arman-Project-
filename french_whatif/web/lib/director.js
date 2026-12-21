// Turns the shot list + voice timeline into a frame at time t.
import * as THREE from 'three';
import { SHOTS, PROPS_INIT, TAGS } from '../shots.js';
import { drawUI, vignette, ease } from './ui.js';
import { toon, ball } from './toon.js';

const V = (a) => new THREE.Vector3(...a);
const D2R = Math.PI / 180;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const VOICE = { M: 'maman', T: 'toi', L: 'lila', S: 'sami', P: 'prof', B: 'garnier', D: 'sandrine', O: 'mamie', K: 'kevin', I: 'ines' };

export class Director {
  constructor(E, tl) {
    this.E = E; this.tl = tl;
    const lt = (i, f = 0) => { const L = tl.lines[i]; return L.t0 + (L.t1 - L.t0) * f; };
    this.lt = lt;
    const api = { lt, tl, line: i => tl.lines[i] };
    this.shots = SHOTS(api).map(s => ({ ...s }));
    for (const s of this.shots) s.start = s.t ?? (lt(s.L, s.f || 0) + (s.o || 0));
    this.shots.sort((a, b) => a.start - b.start);
    for (let i = 0; i < this.shots.length; i++) this.shots[i].end = i + 1 < this.shots.length ? this.shots[i + 1].start : tl.dur;
    this.ui = [];
    for (const s of this.shots) for (const u of (s.ui || [])) {
      const t0 = u.L !== undefined ? lt(u.L, u.f || 0) + (u.o || 0) : s.start + (typeof u.at === 'number' ? u.at : 0);
      const t1 = u.until === 'line' ? Math.max(lt(u.L ?? s.L, 1) + 0.2, t0 + 0.6) : (u.dur !== undefined ? t0 + u.dur : s.end);
      this.ui.push({ ...u, t0, t1 });
    }
    this.props = PROPS_INIT(E);
    this.puffs = [];
    const pg = new THREE.Group(); E.scene.add(pg); this.puffGroup = pg;
    for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), new THREE.MeshToonMaterial({ color: '#ffffff', transparent: true, emissive: '#ffffff', emissiveIntensity: 0.55 })); m.visible = false; pg.add(m); this.puffs.push(m); }
    this.tmp = new THREE.Vector3();
    this.tags = TAGS(api);
    // camera grammar (reference-matched): per-shot style, coverage sub-cuts, whip-ins, impact jolts
    this.shots.forEach((s, i) => this.styleOf(s, i));
    let lastWhip = -99;
    for (let i = 1; i < this.shots.length; i++) {
      const s = this.shots[i], pv = this.shots[i - 1], c = s.cam || {};
      if (s.split || c.ots || c.spin || s.end - s.start < 1.2 || (s.set || 'kitchen') === (pv.set || 'kitchen')) continue;
      if (s.start - lastWhip < 42) continue;
      s._st.whip = s._st.vy; lastWhip = s.start;
    }
    const J = [];
    for (const u of this.ui) if (u.type === 'sfx') J.push([u.t0, 1.0]);
    for (const s of this.shots) {
      if (s.puff) J.push([s.start + 0.05, 0.9]);
      if (Object.values(s.cast || {}).some(o => o && typeof o === 'object' && ['shocked', 'angry', 'scream', 'furious'].includes(o.expr))) J.push([s.start + 0.04, 0.5]);
    }
    for (const L of tl.lines) if (/!\s*$/.test(L.text || '')) J.push([L.t0 + 0.06, L.sp === 'M' ? 0.45 : 0.32]);
    J.sort((a, b) => a[0] - b[0]);
    this.jolts = []; for (const j of J) { const q = this.jolts[this.jolts.length - 1]; if (q && j[0] - q[0] < 0.45) { q[1] = Math.max(q[1], j[1]); continue; } this.jolts.push(j); }
    window.SHOT_LIST = this.shots.map(s => [s.id, s.start.toFixed(2), s.end.toFixed(2)]);
    window.CUES = { shots: this.shots.map(s => ({ id: s.id, set: s.set || 'kitchen', t0: s.start, t1: s.end, puff: !!s.puff && !s.puff.smoke, smoke: !!(s.puff && s.puff.smoke), alarm: !!s.alarm, flicker: !!s.flicker, spin: !!(s.cam && s.cam.spin) })), ui: this.ui.map(u => ({ type: u.type, t0: u.t0, t1: u.t1, text: u.text || '', state: u.state || '', laughAt: u.laughAt ?? null, signAt: u.signAt ?? null, countDur: u.countDur ?? null, cnt: u.to ?? null, n: (u.msgs || u.lines || []).map(m => m.at ?? 0) })) };
  }
  shotAt(t) { let lo = 0, hi = this.shots.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (this.shots[m].start <= t) lo = m; else hi = m - 1; } return this.shots[lo]; }
  talkOf(name, t) {
    let v = 0;
    for (const L of this.tl.lines) {
      if (t < L.t0 - 0.05 || t > L.t1 + 0.05) continue;
      if (VOICE[L.sp] !== name) continue;
      const k = Math.floor((t - L.t0) * 25); v = Math.max(v, L.env[cl(k, 0, L.env.length - 1)] || 0);
    }
    return v;
  }
  tlOf(name, t) {
    let v = 0;
    for (const L of this.tl.lines) {
      if (t < L.t0 - 0.25 || t > L.t1 + 0.4) continue;
      if (VOICE[L.sp] !== name) continue;
      v = Math.max(v, cl((t - L.t0 + 0.2) / 0.35) * cl((L.t1 + 0.4 - t) / 0.4));
    }
    return v * v * (3 - 2 * v);
  }
  frame(t) {
    const E = this.E, s = this.shotAt(t);
    const u = cl((t - s.start) / Math.max(0.001, s.end - s.start)), lt = t - s.start;
    if (s.split) {
      E.renderer.setScissorTest(true);
      const halves = s.split;
      halves.forEach((h, k) => {
        const sub = { ...h, start: s.start, end: s.end, id: s.id + k, _sub: true };
        this.stage(sub, t, u, lt);
        const x = k === 0 ? 0 : E.W / 2;
        E.camera.aspect = (E.W / 2) / E.H; E.camera.updateProjectionMatrix();
        this.placeCam(sub, t, u, lt);
        E.renderer.setViewport(x, 0, E.W / 2, E.H); E.renderer.setScissor(x, 0, E.W / 2, E.H);
        E.renderer.render(E.scene, E.camera);
      });
      E.renderer.setScissorTest(false); E.renderer.setViewport(0, 0, E.W, E.H);
      E.camera.aspect = E.W / E.H; E.camera.updateProjectionMatrix();
    } else {
      this.stage(s, t, u, lt);
      this.placeCam(s, t, u, lt);
      if (this.lastShot !== s) { this.lastShot = s; this.stage(s, t, u, lt); this.placeCam(s, t, u, lt); }
      E.renderer.render(E.scene, E.camera);
    }
    const c = E.octx, LK = E.LOOK;
    c.filter = `saturate(${LK.sat}) contrast(${LK.con}) brightness(${LK.bri})`;
    c.drawImage(E.renderer.domElement, 0, 0);
    c.filter = 'none';
    this.spot(c, s);
    // violet-grey shadow floor (no black crush) + warm cream light
    if (LK.lift > 0) { c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = `rgba(24,34,84,${LK.lift})`; c.fillRect(0, 0, E.W, E.H); c.restore(); }
    if (LK.cream > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(255,232,212,${LK.cream})`; c.fillRect(0, 0, E.W, E.H); c.restore(); }
    if (LK.warm > 0) { c.save(); c.globalCompositeOperation = 'soft-light'; c.fillStyle = `rgba(255,190,130,${LK.warm * 3})`; c.fillRect(0, 0, E.W, E.H); c.restore(); }
    vignette(c, E.W, E.H, s.vig ?? LK.vig);
    if (s.tint) { const tn = typeof s.tint === 'function' ? s.tint(u, t) : s.tint; if (tn) { c.fillStyle = tn; c.fillRect(0, 0, E.W, E.H); } }
    const proj = (name) => { const ch = E.cast[name]; if (!ch || !ch.root.visible) return null; ch.head.getWorldPosition(this.tmp); this.tmp.y += ch.P.R * 1.25; this.tmp.project(E.camera); if (this.tmp.z > 1) return null; return [(this.tmp.x + 1) / 2 * E.W, (1 - this.tmp.y) / 2 * E.H]; };
    if (t >= this.tags[0] && t < this.tags[1] && s.tags !== false && !s.split) this.drawTags(c, proj, t);
    drawUI(c, this.ui, t, E.W, E.H, proj);
  }
  // focus: the set falls off into soft shadow, with a soft pool of light around every character on screen
  spot(c, s) {
    const E = this.E, A = s.spot ?? E.LOOK.spot;
    if (!(A > 0) || s.split) return;
    const W = E.W, H = E.H, cam = E.camera;
    if (!this.spotC) { this.spotC = document.createElement('canvas'); this.spotC.width = W; this.spotC.height = H; this.spotX = this.spotC.getContext('2d'); this._sv = new THREE.Vector3(); }
    const x = this.spotX, v = this._sv;
    x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H);
    x.fillStyle = `rgba(40,38,72,${A})`; x.fillRect(0, 0, W, H);
    x.globalCompositeOperation = 'destination-out';
    const list = [];
    for (const ch of Object.values(E.cast)) if (ch.root.visible && ch.head) list.push([ch, 1]);
    for (const xs of Object.values(E.extras || {})) for (const ch of xs) if (ch.root.visible) list.push([ch, 0.5]);
    let n = 0;
    for (const [ch, k] of list) {
      const R = ch.P ? ch.P.R : 0.2;
      ch.head.getWorldPosition(v); v.project(cam);
      if (v.z > 1 || v.z < -1) continue;
      const hx = (v.x + 1) / 2 * W, hy = (1 - v.y) / 2 * H;
      let x0 = hx, x1 = hx, y0 = hy, y1 = hy;
      const pts = [ch.hips]; if (ch.legs) pts.push(ch.legs.L.an, ch.legs.R.an); if (ch.arms) pts.push(ch.arms.L.wr, ch.arms.R.wr);
      for (const o of pts) { if (!o) continue; o.getWorldPosition(v); v.project(cam); if (v.z > 1) continue; const px = (v.x + 1) / 2 * W, py = (1 - v.y) / 2 * H; x0 = Math.min(x0, px); x1 = Math.max(x1, px); y0 = Math.min(y0, py); y1 = Math.max(y1, py); }
      ch.head.getWorldPosition(v); v.y += R; v.project(cam); const rpx = Math.min(H * 2, Math.abs((1 - v.y) / 2 * H - hy)) + 8;
      y0 = Math.min(y0, hy - rpx * 1.3);
      const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, rx = (x1 - x0) / 2 * 1.3 + rpx * 1.6, ry = (y1 - y0) / 2 * 1.25 + rpx * 1.3;
      if (cx + rx < 0 || cx - rx > W || cy + ry < 0 || cy - ry > H) continue;
      x.save(); x.translate(cx, cy); x.scale(rx / ry, 1);
      const g = x.createRadialGradient(0, 0, ry * 0.42, 0, 0, ry);
      g.addColorStop(0, `rgba(0,0,0,${k})`); g.addColorStop(1, 'rgba(0,0,0,0)');
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, ry, 0, Math.PI * 2); x.fill(); x.restore(); n++;
    }
    if (n) c.drawImage(this.spotC, 0, 0);
  }
  drawTags(c, proj, t) {
    const age = t - this.tags[0];
    for (const [name, txt, col] of [['maman', 'LE FILS', '#13a383'], ['toi', 'MAMAN', '#6d2a6b']]) {
      const p = proj(name); if (!p) continue;
      const s = Math.min(1, age / 0.3);
      c.save(); c.translate(p[0], p[1] - 10); c.scale(s, s);
      c.font = '800 34px Mont'; const tw = c.measureText(txt).width + 58;
      c.beginPath(); c.roundRect(-tw / 2, -30, tw, 52, 26); c.fillStyle = '#161c55'; c.fill(); c.lineWidth = 4; c.strokeStyle = '#ffffff'; c.stroke();
      c.fillStyle = col; c.beginPath(); c.arc(-tw / 2 + 24, -4, 11, 0, 7); c.fill();
      c.fillStyle = '#ffffff'; c.textAlign = 'center'; c.fillText(txt, 12, 8);
      c.restore();
    }
  }
  stage(s, t, u, lt) {
    const E = this.E;
    for (const g of Object.values(E.sets)) g.visible = false;
    const set = E.sets[s.set || 'kitchen']; set.visible = true;
    E.applyLight(set);
    const L = set.userData.light;
    if (s.light) { const o = s.light; if (o.hemi !== undefined) E.hemi.intensity = o.hemi; if (o.sun !== undefined) E.sun.intensity = o.sun; if (o.sky) E.hemi.color.set(o.sky); if (o.sunC) E.sun.color.set(o.sunC); if (o.fill !== undefined) E.fill.intensity = o.fill; }
    if (s.flicker) { const f = (Math.sin(t * 53) + Math.sin(t * 31.7) + Math.sin(t * 77.1)) / 3; const k = f > 0.2 ? 0.25 : 1; E.hemi.intensity *= k; E.sun.intensity *= k; }
    E.ambient.intensity = s.amb ?? 0.15;
    if (set.userData.dyn.night) for (const m of set.userData.dyn.night) m.visible = !!s.night;
    this.off = set.position;
    const all = [...Object.values(E.cast), ...E.extras.kid, ...E.extras.adult];
    for (const c of all) c.root.visible = false;
    for (const [k, p] of Object.entries(this.props)) { p.obj.visible = false; }
    // cast
    const cs = s.cast || {};
    for (const [name, d0] of Object.entries(cs)) this.placeChar(E.cast[name], name, d0, t, u, lt, s);
    for (const x of (s.extras || [])) this.placeChar(E.extras[x.kind || 'kid'][x.i], 'x', x, t, u, lt, s);
    // props
    for (const [k, pd] of Object.entries(s.props || {})) this.placeProp(k, pd, t, u, lt);
    // puff fx
    this.puffs.forEach(m => m.visible = false);
    if (s.puff) {
      const pf = s.puff, age = t - (pf.t0 ?? (s.start + (pf.at || 0)));
      if (pf.smoke && age >= 0) {
        const base = V(pf.p).add(this.off), R = pf.r || 1, grow = ease.out(cl(age / 1.2));
        this.puffs.forEach((m, i) => {
          const ph = (i * 0.137 + age * 0.22) % 1, a = i * 2.4 + age * 0.3, r = (0.1 + ph * 0.45) * R;
          m.visible = true; m.position.set(base.x + Math.cos(a) * r * 0.6, base.y + ph * 1.4 * R * 0.6, base.z + Math.sin(a) * r * 0.35 + ph * 0.3);
          m.scale.setScalar((0.07 + ph * 0.2) * R * grow);
          m.material.opacity = (pf.op ?? 0.8) * Math.min(1, (1 - ph) * 1.6) * grow;
          m.material.color.set(pf.color || '#666'); m.material.emissive.set(pf.color || '#666');
        });
      } else if (age >= 0 && age < (pf.dur || 1.0)) {
        const k = age / (pf.dur || 1.0), base = V(pf.p).add(this.off);
        this.puffs.forEach((m, i) => {
          const a = i * 2.4, r = (0.25 + (i % 5) * 0.12) * ease.out(k) * (pf.r || 1);
          m.visible = true; m.position.set(base.x + Math.cos(a) * r, base.y + Math.sin(i * 1.7) * r * 0.6 + k * 0.3, base.z + Math.sin(a) * r * 0.6);
          m.scale.setScalar((0.12 + (i % 3) * 0.06) * (pf.r || 1) * (1 - k * 0.6) * ease.back(cl(k * 4)));
          m.material.opacity = (1 - cl((k - 0.5) * 2)) * (pf.op ?? 1);
          m.material.color.set(pf.color || '#ffffff'); m.material.emissive.set(pf.color || '#ffffff');
        });
      }
    }
    if (s.dyn) s.dyn(E, u, t, lt, this);
  }
  placeChar(ch, name, d0, t, u, lt, s) {
    if (!ch) return;
    const d = typeof d0 === 'function' ? d0(u, lt) : d0;
    ch.root.visible = true;
    let p = d.p || [0, 0];
    let p3 = p.length === 3 ? p : [p[0], 0, p[1]];
    let walk = 0, r = d.r ?? 0, walkDist = 0, stride = 0;
    if (d.to) {
      const [a, b] = d.walkSpan || [0, 1]; const k = cl((u - a) / (b - a));
      const q = d.to.length === 3 ? d.to : [d.to[0], 0, d.to[1]];
      const E_ = d.ease === 'lin' ? (x => x) : ease.inout;
      const kk = E_(k);
      const p0 = p.length === 3 ? p : [p[0], 0, p[1]];
      p3 = p3.map((v, i) => lerp(v, q[i], kk));
      const dist = Math.hypot(q[0] - p0[0], q[2] - p0[2]);
      const sdur = Math.max(0.05, (s.end - s.start) * (b - a));
      const avg = dist / sdur;
      const dk = 0.04 / sdur, k2 = cl(k + dk), k1 = cl(k - dk);
      const v = dist * (E_(k2) - E_(k1)) / Math.max(1e-4, (k2 - k1) * sdur);
      if (!d.slide && dist > 0.05 && k > 0 && k < 1) {
        walk = (d.walk ?? 1) * Math.min(1, v / Math.max(0.12, 0.45 * avg));
        const LL = ch.P ? ch.P.legLen : 0.6, S0 = 1.25 * LL * (d.scale ?? 1);
        stride = Math.min(2.1 * S0, Math.max(0.65 * S0, S0 * (0.7 + 0.3 * avg / 0.9), avg / 1.7));
        walkDist = dist * kk;
      }
      if (dist > 0.35 && d.faceMove !== false) {
        const my = Math.atan2(q[0] - p0[0], q[2] - p0[2]) / D2R;
        const tw = d.faceMove ? (k < 1 ? ease.inout(cl(k / 0.12)) : 0) : ease.inout(cl(k / 0.14)) * (1 - ease.inout(cl((k - 0.86) / 0.14)));
        const dlt = ((my - r + 540) % 360) - 180;
        r = r + dlt * tw;
      }
    }
    if (d.hop) p3 = [p3[0], p3[1] + Math.abs(Math.sin(lt * d.hop * Math.PI)) * 0.15, p3[2]];
    ch.root.position.set(p3[0] + this.off.x, p3[1] + this.off.y, p3[2] + this.off.z);
    const rr = d.r2 !== undefined ? lerp(r, d.r2, ease.inout(cl((u - (d.rAt ?? 0.3)) / 0.25))) : r;
    ch.root.rotation.set((d.rx || 0) * D2R, rr * D2R, 0, 'YXZ');
    ch.root.scale.setScalar(d.scale ?? 1);
    // pose blending
    let pose = d.pose || 'idle', pose2 = null, blend = 0;
    if (d.pose2) { const at = d.at2 ?? 0.5; blend = ease.inout(cl((u - at) / (d.blendDur ?? 0.12))); pose2 = d.pose2; }
    if (d.pose3) { const at = d.at3 ?? 0.8; const b3 = ease.inout(cl((u - at) / 0.12)); if (b3 > 0) { pose = pose2 || pose; pose2 = d.pose3; blend = b3; } }
    let expr = d.expr; if (d.expr2 && u >= (d.ex2 ?? 0.5)) expr = d.expr2; if (d.expr3 && u >= (d.ex3 ?? 0.8)) expr = d.expr3;
    let talk = d.talk === false ? 0 : (name === 'x' ? 0 : this.talkOf(name, t));
    if (d.mouth) talk = d.mouth(u, lt);
    // head look at
    let headAdd = d.head ? [...d.head] : [0, 0, 0], look = d.look || [0, 0];
    if (d.at) {
      let target = null;
      if (d.at === 'cam') target = this.E.camera.position.clone();
      else if (Array.isArray(d.at)) target = V(d.at).add(this.off);
      else if (this.E.cast[d.at]) { this.E.cast[d.at].root.getWorldPosition(this.tmp); target = this.tmp.clone(); target.y += this.E.cast[d.at].P.legLen + this.E.cast[d.at].P.torsoH + 0.25; }
      if (target) {
        const hp = ch.root.position.clone(); hp.y += ch.P.legLen + ch.P.torsoH + ch.P.R;
        const dir = target.sub(hp);
        const yaw = Math.atan2(dir.x, dir.z) - rr * D2R;
        let yw = ((yaw / D2R + 540) % 360) - 180; yw = cl(yw, -70, 70);
        const pitch = -Math.atan2(dir.y, Math.hypot(dir.x, dir.z)) / D2R;
        headAdd = [headAdd[0] + cl(pitch, -30, 30) * 0.8, headAdd[1] + yw * 0.85, headAdd[2]];
        if (!d.look) look = [cl(yw / 60, -1, 1) * 0.6, cl(pitch / 40, -1, 1) * 0.5];
      }
    }
    if (d.shake) { headAdd[1] += Math.sin(lt * d.shake * 6.28) * 12; }
    if (d.nod) { headAdd[0] += Math.sin(lt * d.nod * 6.28) * 10; }
    const tl = (name === 'x' || d.gest === false || (d.mouth && !d.gest)) ? 0 : this.tlOf(name, t);
    ch.update({ t: t + (ch.seed || 0) * 0.1, pose, pose2, blend, expr, look, talk, walk, walkDist, stride, headAdd, over: d.over, noIdle: d.noIdle, seatH: d.seatH, blink: d.blink, tl, gest: typeof d.gest === 'number' ? d.gest : 1 });
    if (ch.root && d.lean !== undefined) ch.spine.rotation.x += d.lean * D2R;
  }
  placeProp(k, pd, t, u, lt) {
    const P = this.props[k]; if (!P) return; const o = P.obj; o.visible = true;
    const d = typeof pd === 'function' ? pd(u, lt) : pd;
    if (d.on) {
      const ch = this.E.cast[d.on]; const hand = d.hand === 'head' ? ch.head : ch.arms[d.hand || 'R'].hand;
      if (o.parent !== hand) hand.add(o);
      o.position.set(...(d.off || [0, -0.12, 0.03])); o.rotation.set(...(d.rot || [0, 0, 0]).map(x => x * D2R)); o.scale.setScalar(d.scale || 1);
    } else {
      if (o.parent !== this.E.scene) this.E.scene.add(o);
      const p = d.p; o.position.set(p[0] + this.off.x, p[1] + this.off.y, p[2] + this.off.z);
      o.rotation.set(...(d.rot || [0, 0, 0]).map(x => x * D2R)); o.scale.setScalar(d.scale || 1);
    }
    if (d.spin !== undefined && o.userData.spin) o.userData.spin(t, typeof d.spin === 'function' ? d.spin(u) : d.spin);
    if (d.draw && P.draw) P.draw(d.draw, u, lt);
  }
  styleOf(s, i) {
    if (s._st) return s._st;
    let h = 2166136261; for (const ch of (s.id || 'x') + ':' + i) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); }
    const r = (k) => { let x = Math.imul(h ^ Math.imul(k + 1, 0x9e3779b1), 2246822519); x ^= x >>> 13; x = Math.imul(x, 3266489917); x ^= x >>> 16; return (x >>> 0) / 4294967296; };
    const dur = (s.end ?? s.start + 2) - s.start;
    const st = { a: 0.1 + 0.13 * r(1), hand: r(2) < 0.12 ? 3.2 : 1.6, pan: 0, tilt: 0, segs: [0], vy: r(7) < 0.5 ? -1 : 1, whip: 0 };
    if (r(3) < 0.035) st.a = -0.1;
    const rp = r(4);
    if (rp < 0.2) st.pan = (r(5) < 0.5 ? -1 : 1) * (5 + 5 * r(6)); else if (rp < 0.28) st.tilt = (r(5) < 0.5 ? -1 : 1) * (3 + 3 * r(6));
    const c = s.cam || {};
    if (dur > 2.5 && !s.split && !s.noCover && !c.ots && !c.spin && !c.roll && !c.tight) {
      const n = Math.max(2, Math.round(dur / 1.6));
      for (let j = 1; j < n; j++) st.segs.push((j + (r(10 + j) - 0.5) * 0.4) / n);
    }
    return (s._st = st);
  }
  segIdx(st, u) { let k = 0; for (let j = 1; j < st.segs.length; j++) if (u >= st.segs[j]) k = j; return k; }
  applyVar(p, tg, st) {
    const rel = p.clone().sub(tg), d = rel.length(), tight = d > 1.7;
    rel.multiplyScalar(tight ? 0.66 : 1.42).applyAxisAngle(new THREE.Vector3(0, 1, 0), st.vy * (tight ? 9 : 14) * D2R);
    return tg.clone().add(rel);
  }
  camBase(s, c, t, u) {
    const E = this.E;
    let p, tg;
    const k = c.e === 'lin' ? u : (c.e === 'out' ? ease.out(u) : ease.inout(u));
    if (c.ots) {
      const ha = new THREE.Vector3(), hb = new THREE.Vector3();
      E.cast[c.ots[0]].head.getWorldPosition(ha); E.cast[c.ots[1]].head.getWorldPosition(hb);
      const dir = ha.clone().sub(hb); dir.y = 0; const dl = dir.length(); dir.normalize();
      const right = new THREE.Vector3(dir.z, 0, -dir.x), side = c.side ?? 1;
      p = ha.clone().addScaledVector(dir, c.back ?? 0.8).addScaledVector(right, side * (c.off ?? 0.5)); p.y = Math.max(ha.y, hb.y) + (c.h ?? 0.18);
      tg = hb.clone(); tg.y += (c.ty ?? -0.12); tg.addScaledVector(right, side * 0.1);
      p.lerp(tg, (c.a ?? (s._st ? s._st.a * 0.8 : 0.08)) * k);
    } else if (c.on) {
      const ch = E.cast[c.on];
      const hp = new THREE.Vector3(); ch.head.getWorldPosition(hp);
      hp.y += (c.ty ?? 0) - (c.wide ? 0.45 : 0);
      const yaw = (ch.root.rotation.y / D2R + (c.yaw ?? 0) + (c.orbit ? c.orbit * (k - 0.5) : 0)) * D2R;
      const dist = lerp(c.d ?? 1.4, c.d2 ?? (c.d ?? 1.4) * (1 - (c.a ?? (s._st ? s._st.a : 0.08))), k);
      p = new THREE.Vector3(hp.x + Math.sin(yaw) * dist, hp.y + (c.h ?? 0.05), hp.z + Math.cos(yaw) * dist);
      tg = hp.clone();
      if (c.side) { const right = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw)); tg.addScaledVector(right, -c.side * dist * 0.35); }
    } else {
      const p1 = V(c.p || [0, 1.5, 5]), t1 = V(c.t || [0, 1, 0]);
      let p2 = c.p2 ? V(c.p2) : null, t2 = c.t2 ? V(c.t2) : t1.clone();
      if (!p2) { const a = c.a ?? (s._st ? s._st.a : 0.07); p2 = p1.clone().lerp(t1, a); }
      p = p1.lerp(p2, k).add(this.off); tg = t1.lerp(t2, k).add(this.off);
      if (c.orbit) { const ang = c.orbit * (k - 0.5) * D2R; const rel = p.clone().sub(tg); rel.applyAxisAngle(new THREE.Vector3(0, 1, 0), ang); p = tg.clone().add(rel); }
    }
    return { p, tg, k };
  }
  // heads the camera must not sit in / look through (everyone but the subject)
  camHeads(skip) {
    const E = this.E, out = [];
    const add = (ch) => { if (!ch.root.visible || !ch.head || !ch.P) return; const h = new THREE.Vector3(); ch.head.getWorldPosition(h); out.push([h, ch.P.R]); };
    for (const [k, ch] of Object.entries(E.cast)) if (k !== skip) add(ch);
    for (const xs of Object.values(E.extras || {})) xs.forEach(add);
    return out;
  }
  camBad(q, tg, heads, los) {
    let w = 0; const seg = new THREE.Vector3(), d = new THREE.Vector3();
    for (const [h, R] of heads) {
      const dd = h.distanceTo(q); if (dd < R * (los ? 2.0 : 1.5)) w = Math.max(w, R * (los ? 2.0 : 1.5) - dd);
      if (!los) continue;
      seg.subVectors(tg, q); const L = seg.length(); seg.divideScalar(L); d.subVectors(h, q); const tt = d.dot(seg);
      if (tt > 0.05 && tt < L - 0.3) { const dist = d.addScaledVector(seg, -tt).length(); if (dist < R * 1.1) w = Math.max(w, R * 1.1 - dist); }
    }
    return w;
  }
  // pick one yaw offset for the whole shot (deterministic: sampled at fixed points of the shot)
  findClear(s, c, t, u, lt, xf) {
    const UP = new THREE.Vector3(0, 1, 0), cands = [0, 10, -10, 20, -20, 30, -30, 40, -40, 52, -52], sc = cands.map(() => 0);
    const ray = new THREE.Raycaster(), setM = [], sg = this.E.sets[s.set];
    if (c.on && sg) sg.traverseVisible(o => { if (o.isMesh && !o.material.isShaderMaterial && !o.material.transparent && o.material.side !== THREE.BackSide) setM.push(o); });
    for (const us of [0.08, 0.5, 0.92]) {
      const ts = s.start + (s.end - s.start) * us;
      this.stage(s, ts, us, ts - s.start);
      let { p, tg } = this.camBase(s, c, ts, us); if (xf) p = xf(p, tg); const heads = this.camHeads(c.on), rel = p.clone().sub(tg);
      cands.forEach((a, i) => {
        const q = tg.clone().add(rel.clone().applyAxisAngle(UP, a * D2R));
        let b = this.camBad(q, tg, heads, !!c.on);
        if (c.on && setM.length) { // set geometry (poles, walls) between camera and subject
          const dir = tg.clone().sub(q), L = dir.length(); ray.set(q, dir.divideScalar(L)); ray.far = L - 0.3;
          const h = ray.intersectObjects(setM, false)[0]; if (h) b = Math.max(b, 0.2 + (L - h.distance) * 0.05);
        }
        sc[i] = Math.max(sc[i], b);
      });
    }
    this.stage(s, t, u, lt);
    const z = sc.findIndex(v => v === 0); if (z >= 0) return cands[z];
    let bi = 0; sc.forEach((v, i) => { if (v < sc[bi]) bi = i; }); return cands[bi];
  }
  placeCam(s, t, u, lt) {
    const E = this.E, cam = E.camera, c = s.cam || {};
    const st = s._st || this.styleOf(s, 0), UP = new THREE.Vector3(0, 1, 0);
    let { p, tg, k } = this.camBase(s, c, t, u);
    const V = !s._sub && this.segIdx(st, u) % 2 === 1;
    if (V) p = this.applyVar(p, tg, st);
    if (!c.ots && !s._sub && c.clear !== false) {
      const key = V ? '_clrV' : '_clr';
      if (s[key] === undefined) s[key] = this.findClear(s, c, t, u, lt, V ? (pp, tt) => this.applyVar(pp, tt, st) : null);
      if (s[key]) { const rel = p.clone().sub(tg).applyAxisAngle(UP, s[key] * D2R); p = tg.clone().add(rel); }
    }
    if (!s._sub) {
      // slow pan / tilt (look direction turns while the camera holds position)
      if (st.pan || st.tilt) { const rel = tg.clone().sub(p); if (st.pan) rel.applyAxisAngle(UP, st.pan * (k - 0.5) * D2R); if (st.tilt) { const rt = new THREE.Vector3().crossVectors(rel, UP).normalize(); rel.applyAxisAngle(rt, st.tilt * (k - 0.5) * D2R); } tg = p.clone().add(rel); }
      // whip-in at the head of a new scene
      if (st.whip && lt < 0.24) { const w = 1 - ease.out(Math.min(1, lt / 0.24)); const rel = tg.clone().sub(p).applyAxisAngle(UP, st.whip * 40 * w * D2R); tg = p.clone().add(rel); }
    }
    // handheld + shake
    const hh = c.hand ?? st.hand, dist = p.distanceTo(tg);
    let nx = (Math.sin(t * 0.9) * 0.6 + Math.sin(t * 2.3 + 1) * 0.4) * 0.006 * hh * dist;
    let ny = (Math.sin(t * 1.1 + 2) * 0.6 + Math.sin(t * 2.9) * 0.4) * 0.005 * hh * dist;
    if (hh > 2) { nx += (Math.sin(t * 7.3) * 0.6 + Math.sin(t * 11.9 + 2) * 0.4) * 0.0022 * dist; ny += (Math.sin(t * 8.7 + 1) * 0.6 + Math.sin(t * 13.1) * 0.4) * 0.0018 * dist; }
    p.x += nx; p.y += ny;
    // impact jolts (hits, stomps, shouts): 2-5 frames, decaying
    if (this.jolts) {
      let jx = 0, jy = 0;
      for (const [tj, a] of this.jolts) { const dt = t - tj; if (dt < 0) break; if (dt > 0.32) continue; const e = a * Math.exp(-dt / 0.075); jx += e * Math.sin(dt * 71 + tj * 7); jy += e * Math.cos(dt * 83 + tj * 3); }
      if (jx || jy) { const rt = new THREE.Vector3().crossVectors(tg.clone().sub(p), UP).normalize(); const off = rt.multiplyScalar(jx * 0.032 * dist).addScaledVector(UP, jy * 0.025 * dist); p.add(off); tg.addScaledVector(off, 0.5); }
    }
    if (c.shake) { const sa = typeof c.shake === 'function' ? c.shake(u, lt) : c.shake * Math.max(0, 1 - lt / (c.shakeDur || 0.6)); p.x += Math.sin(t * 71) * sa * 0.08; p.y += Math.sin(t * 83 + 1) * sa * 0.06; tg.x += Math.sin(t * 57) * sa * 0.05; }
    cam.position.copy(p); cam.lookAt(tg);
    if (c.roll) cam.rotateZ(c.roll * D2R * (c.rollAnim ? Math.sin(lt * 2) : 1));
    if (c.spin) cam.rotateZ(c.spin * ease.inout(u) * D2R);
    cam.fov = lerp(c.fov ?? 32, c.fov2 ?? (c.fov ?? 32), k); cam.updateProjectionMatrix();
    if (!c.tight && !s.split) this.autoFrame(s, c, cam, tg);
  }
  // safety: a face looking at the camera must never fill more than ~60% of the frame, nor be cut at the top
  autoFrame(s, c, cam, tg) {
    const E = this.E, fwd = new THREE.Vector3(); cam.getWorldDirection(fwd);
    const hp = new THREE.Vector3(), hd = new THREE.Vector3(), v = new THREE.Vector3();
    let need = cam.fov, top = null, back = 0, worst = null;
    const tanH = Math.tan(cam.fov * 0.5 * D2R);
    for (const n of Object.keys(s.cast || {})) {
      const ch = E.cast[n]; if (!ch || !ch.head || !ch.root.visible) continue;
      if (c.ots && c.ots[0] === n) continue;
      ch.head.getWorldPosition(hp); v.copy(hp).sub(cam.position);
      const depth = v.dot(fwd); if (depth < 0.15) continue;
      const vn = v.clone().normalize(); if (vn.dot(fwd) < Math.cos((cam.fov * 0.62) * D2R)) continue;
      ch.head.getWorldDirection(hd); if (-hd.dot(vn) < 0.15) continue; // back of head = over-the-shoulder, fine
      const R = (ch.P?.R ?? 0.3) * 1.15;
      const f = 2 * Math.atan((2 * R / 0.6) / (2 * depth)) / D2R;
      if (f > need) need = f;
      const bk = (2 * R / 0.6) / (2 * tanH) - depth; if (bk > back) { back = bk; worst = { w: 2 * R / 0.6, depth }; }
      if (!top || depth < top.depth) top = { depth, y: hp.y + R, hp: hp.clone() };
    }
    // too close: back the camera off first (the push-in simply stops), widen the lens only for what is left
    if (need > cam.fov) {
      const mv = Math.min(back, 0.6); cam.position.addScaledVector(fwd, -mv);
      if (top) top.depth += mv;
      if (back > mv && worst) { const f = 2 * Math.atan(worst.w / (2 * (worst.depth + mv))) / D2R; cam.fov = Math.min(Math.max(cam.fov, f), 68); }
      cam.updateProjectionMatrix();
    }
    if (top) {
      const pt = new THREE.Vector3(top.hp.x, top.y, top.hp.z).project(cam);
      if (pt.y > 0.9 && pt.y < 1.6) {
        cam.rotateX(Math.atan((pt.y - 0.86) * Math.tan(cam.fov * 0.5 * D2R)));
      }
    }
  }
}
