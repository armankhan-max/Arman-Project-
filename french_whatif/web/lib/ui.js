// 2D overlays drawn on top of the 3D frame: labels, rule cards, phone UI, notes, bubbles, flashes, vignette.
const INK = '#2a1838';
const NAVY = '#161c55';
export const ease = {
  out: t => 1 - Math.pow(1 - t, 3),
  back: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  inout: t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  elastic: t => t === 0 ? 0 : t === 1 ? 1 : Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * (2 * Math.PI) / 3) + 1,
};
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));

function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function wrap(c, text, maxW) {
  const words = text.split(' '); const lines = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (c.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur); return lines;
}
function popScale(age, dur = 0.35) { return ease.back(cl(age / dur)); }

export function drawUI(c, items, t, W, H, proj) {
  for (const it of items) {
    const age = t - it.t0, left = it.t1 - t;
    if (age < 0 || left < 0) continue;
    const fadeOut = cl(left / 0.15);
    c.save();
    c.globalAlpha = fadeOut * (it.alpha ?? 1);
    (R[it.type] || (() => {}))(c, it, age, W, H, proj, t);
    c.restore();
  }
}

const R = {
  stamp(c, it, age, W, H) {
    const s = popScale(age);
    c.translate(70, 70); c.scale(s, s);
    c.font = '700 54px Mont'; const tw = c.measureText(it.text).width;
    rr(c, 0, 0, tw + 120, 96, 22); c.fillStyle = NAVY; c.fill(); c.lineWidth = 6; c.strokeStyle = '#ffffff'; c.stroke();
    // clock icon
    c.strokeStyle = '#fff'; c.lineWidth = 6; c.beginPath(); c.arc(50, 48, 24, 0, 7); c.stroke();
    const a = age * 6; c.beginPath(); c.moveTo(50, 48); c.lineTo(50 + Math.sin(a) * 16, 48 - Math.cos(a) * 16); c.moveTo(50, 48); c.lineTo(62, 48); c.stroke();
    c.fillStyle = '#fff'; c.fillText(it.text, 92, 68);
  },
  rule(c, it, age, W, H) {
    const s = popScale(age, 0.3);
    const cx = it.x ?? W / 2, cy = it.y ?? H * 0.78;
    c.translate(cx, cy); c.rotate((it.rot ?? -2) * Math.PI / 180); c.scale(s, s);
    c.font = '800 64px Mont';
    const head = it.head || '', body = it.text;
    c.font = '800 46px Mont'; const hw = c.measureText(head).width;
    c.font = '64px Kalam'; const bw = c.measureText(body).width;
    const w = Math.max(hw, bw) + 90, h = head ? 190 : 120;
    c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 24; c.shadowOffsetY = 10;
    rr(c, -w / 2, -h / 2, w, h, 26); c.fillStyle = it.bg || '#fffdf2'; c.fill(); c.shadowColor = 'transparent';
    c.lineWidth = 8; c.strokeStyle = it.border || '#c0203a'; c.stroke();
    c.textAlign = 'center';
    if (head) { c.font = '800 46px Mont'; c.fillStyle = it.border || '#c0203a'; c.fillText(head, 0, -h / 2 + 66); }
    c.font = '64px Kalam'; c.fillStyle = INK;
    const shown = it.typing ? body.slice(0, Math.floor(cl((age - 0.15) / (it.typing)) * body.length)) : body;
    c.fillText(shown, 0, head ? 58 : 22);
    if (it.strike && age > it.strike) { const p = cl((age - it.strike) / 0.25); c.strokeStyle = '#c0203a'; c.lineWidth = 10; c.beginPath(); c.moveTo(-bw / 2 - 10, 36); c.lineTo(-bw / 2 - 10 + (bw + 20) * p, 36); c.stroke(); }
  },
  title(c, it, age, W, H) {
    const s = popScale(age, 0.4);
    c.translate(W / 2, it.y ?? H * 0.45); c.scale(s, s); c.rotate((it.rot ?? -3) * Math.PI / 180);
    c.textAlign = 'center'; c.font = `${it.size || 110}px ${it.font || 'Archivo'}`;
    c.lineJoin = 'round'; c.lineWidth = 22; c.strokeStyle = INK; c.strokeText(it.text, 0, 0);
    c.fillStyle = it.color || '#ffd23a'; c.fillText(it.text, 0, 0);
    if (it.sub) { c.font = `52px Kalam`; c.lineWidth = 12; c.strokeText(it.sub, 0, 80); c.fillStyle = '#fff'; c.fillText(it.sub, 0, 80); }
  },
  sfx(c, it, age, W, H) { // comic onomatopoeia
    const s = ease.elastic(cl(age / 0.5)) * (1 + age * 0.1);
    c.translate(it.x * W, it.y * H); c.rotate((it.rot ?? -8) * Math.PI / 180); c.scale(s, s);
    c.textAlign = 'center'; c.font = `${it.size || 150}px Marker`;
    c.lineJoin = 'round'; c.lineWidth = 24; c.strokeStyle = INK; c.strokeText(it.text, 0, 0);
    c.fillStyle = it.color || '#ffffff'; c.fillText(it.text, 0, 0);
  },
  label(c, it, age, W, H, proj) {
    let x = it.x * W, y = it.y * H;
    const who = it.on || (typeof it.at === 'string' ? it.at : null); if (who && proj) { const p = proj(who); if (!p) return; x = p[0]; y = p[1]; }
    const s = popScale(age, 0.3);
    c.font = `800 ${it.size || 40}px Mont`; const tw = c.measureText(it.text).width;
    x = cl(x, tw / 2 + 50, W - tw / 2 - 50); y = cl(y, 70, H - 70);
    c.translate(x, y); c.scale(s, s);
    rr(c, -tw / 2 - 26, -36, tw + 52, 66, 33); c.fillStyle = it.bg || NAVY; c.fill(); c.lineWidth = 5; c.strokeStyle = '#fff'; c.stroke();
    c.fillStyle = it.color || '#fff'; c.textAlign = 'center'; c.fillText(it.text, 0, 12);
    if (it.arrow) { c.fillStyle = it.bg || NAVY; c.beginPath(); c.moveTo(-14, 30); c.lineTo(14, 30); c.lineTo(0, 52); c.fill(); }
  },
  bubble(c, it, age, W, H, proj) {
    let x = it.x * W, y = it.y * H;
    const who = it.on || (typeof it.at === 'string' ? it.at : null); if (who && proj) { const p = proj(who); if (!p) return; x = p[0]; y = p[1] - 40; }
    const s = popScale(age, 0.3);
    c.font = '46px Kalam';
    const lines = wrap(c, it.text, 620); const w = Math.max(...lines.map(l => c.measureText(l).width)) + 70, h = lines.length * 56 + 44;
    c.translate(x, y); c.scale(s, s);
    const bx = cl(-w / 2, -x + 30, W - x - w - 30), by = -h - 40;
    rr(c, bx, by, w, h, 34); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke();
    c.beginPath(); c.moveTo(-20, by + h - 3); c.lineTo(0, -4); c.lineTo(22, by + h - 3); c.fill(); c.beginPath(); c.moveTo(-20, by + h); c.lineTo(0, -4); c.lineTo(22, by + h); c.stroke();
    c.fillStyle = INK; lines.forEach((l, i) => c.fillText(l, bx + 35, by + 62 + i * 56));
  },
  phone(c, it, age, W, H) {
    const s = ease.out(cl(age / 0.35));
    const pw = 560, ph = 980, x = (it.x ?? 0.5) * W - pw / 2, y = H - ph * s + 120;
    c.translate(x, y); c.rotate((it.rot ?? 3) * Math.PI / 180);
    c.shadowColor = 'rgba(0,0,0,0.4)'; c.shadowBlur = 40; rr(c, 0, 0, pw, ph, 70); c.fillStyle = '#16161e'; c.fill(); c.shadowColor = 'transparent';
    rr(c, 22, 22, pw - 44, ph - 44, 52); c.fillStyle = it.bgc || '#f4f5fb'; c.fill();
    c.save(); c.clip();
    // header
    c.fillStyle = '#ffffff'; c.fillRect(22, 22, pw - 44, 150);
    c.fillStyle = it.avatar || '#8c1f3f'; c.beginPath(); c.arc(100, 110, 40, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.font = '800 36px Mont'; c.textAlign = 'center'; c.fillText((it.title || '?')[0], 100, 123); c.textAlign = 'left';
    c.fillStyle = INK; c.font = '800 38px Mont'; c.fillText(it.title || '', 160, 106); c.font = '26px Inter'; c.fillStyle = '#888'; c.fillText(it.subtitle || 'en ligne', 160, 142);
    let yy = 210;
    (it.msgs || []).forEach((m, i) => {
      if (age < (m.at ?? i * 0.25)) return;
      const ms = ease.back(cl((age - (m.at ?? i * 0.25)) / 0.25));
      c.font = '34px Inter'; const lines = wrap(c, m.text, 360); const bw = Math.max(...lines.map(l => c.measureText(l).width)) + 50, bh = lines.length * 44 + 30;
      const bx = m.me ? pw - 44 - bw : 50;
      c.save(); c.translate(bx + bw / 2, yy + bh / 2); c.scale(ms, ms); c.translate(-(bx + bw / 2), -(yy + bh / 2));
      rr(c, bx, yy, bw, bh, 28); c.fillStyle = m.me ? '#2f6bff' : '#ffffff'; c.fill(); if (!m.me) { c.lineWidth = 2; c.strokeStyle = '#ddd'; c.stroke(); }
      c.fillStyle = m.me ? '#fff' : INK; lines.forEach((l, k) => c.fillText(l, bx + 25, yy + 50 + k * 44));
      c.restore();
      yy += bh + 18;
    });
    if (it.badge) { const bs = ease.back(cl((age - (it.badgeAt ?? 0.3)) / 0.3)); c.save(); c.translate(pw / 2, ph / 2 + 60); c.scale(bs, bs); c.textAlign = 'center'; c.fillStyle = '#e0203a'; rr(c, -220, -80, 440, 160, 40); c.fill(); c.fillStyle = '#fff'; c.font = '900 92px Mont'; c.fillText(it.badge, 0, 20); c.font = '700 30px Mont'; c.fillText(it.badgeSub || '', 0, 62); c.restore(); }
    c.restore();
    // thumb
    c.fillStyle = '#f7f4f8'; c.strokeStyle = INK; c.lineWidth = 7; c.beginPath(); c.ellipse(pw - 10, ph * 0.62, 60, 90, -0.4, 0, 7); c.fill(); c.stroke();
  },
  note(c, it, age, W, H) {
    const s = ease.out(cl(age / 0.35));
    const nw = 1100, nh = 760;
    c.translate(W / 2, H / 2 + (1 - s) * 400); c.rotate((it.rot ?? -2) * Math.PI / 180);
    c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 40; c.fillStyle = it.paper || '#fbfbf4'; c.fillRect(-nw / 2, -nh / 2, nw, nh); c.shadowColor = 'transparent';
    c.strokeStyle = '#a8c8ff'; c.lineWidth = 2; for (let i = 0; i < 14; i++) { c.beginPath(); c.moveTo(-nw / 2, -nh / 2 + 110 + i * 48); c.lineTo(nw / 2, -nh / 2 + 110 + i * 48); c.stroke(); }
    c.strokeStyle = '#ff8a8a'; c.beginPath(); c.moveTo(-nw / 2 + 90, -nh / 2); c.lineTo(-nw / 2 + 90, nh / 2); c.stroke();
    if (it.math) { c.fillStyle = '#7a8aa0'; c.font = '40px Kalam'; c.fillText('3x + 7 = 22', -nw / 2 + 120, -nh / 2 + 100); c.fillText('x = 5', nw / 2 - 260, nh / 2 - 60); }
    c.fillStyle = it.ink || '#1f3a9a';
    let y = -nh / 2 + (it.math ? 200 : 150);
    c.font = '58px Kalam'; if (it.title) { const tt = it.title; c.fillText(tt, -nw / 2 + 120, y); c.lineWidth = 4; c.strokeStyle = it.ink || '#1f3a9a'; c.beginPath(); c.moveTo(-nw / 2 + 120, y + 14); c.lineTo(-nw / 2 + 120 + c.measureText(tt).width, y + 14); c.stroke(); y += 100; }
    (it.lines || []).forEach((l, i) => {
      const at = l.at ?? (0.4 + i * 0.5); if (age < at) return;
      const p = cl((age - at) / (l.dur ?? 0.5)); const txt = l.text.slice(0, Math.ceil(p * l.text.length));
      c.font = `${l.size || 56}px Kalam`; c.fillStyle = l.color || it.ink || '#1f3a9a'; c.fillText(txt, -nw / 2 + 140, y + i * 96);
      if (l.circle && p >= 1) { c.strokeStyle = '#e0203a'; c.lineWidth = 6; c.beginPath(); c.ellipse(-nw / 2 + 140 + c.measureText(l.text).width / 2, y + i * 96 - 18, c.measureText(l.text).width / 2 + 30, 50, -0.05, 0, Math.PI * 2 * cl((age - at - l.dur - 0.1) / 0.4)); c.stroke(); }
    });
    if (it.tear) { c.fillStyle = 'rgba(80,140,255,0.35)'; c.beginPath(); c.arc(it.tear[0], it.tear[1], 30, 0, 7); c.fill(); }
  },
  letter(c, it, age, W, H) {
    const s = ease.out(cl(age / 0.3));
    c.translate(W * (it.x ?? 0.5), H / 2 + (1 - s) * 300); c.rotate((it.rot ?? 4) * Math.PI / 180);
    const n = it.stack || 1;
    for (let k = n - 1; k >= 0; k--) {
      c.save(); c.translate(k * 18, k * 14); c.rotate(k * 0.04);
      c.shadowColor = 'rgba(0,0,0,0.3)'; c.shadowBlur = 20; c.fillStyle = '#ffffff'; c.fillRect(-380, -270, 760, 540); c.shadowColor = 'transparent';
      c.fillStyle = '#2a7a3a'; c.fillRect(-380, -270, 760, 70); c.fillStyle = '#fff'; c.font = '800 34px Mont'; c.fillText(it.company || 'GROUPE ' + 'ABCDEF'[k % 6] + '.', -350, -222);
      c.fillStyle = '#333'; c.font = '30px Inter'; c.fillText('Madame,', -340, -130); c.fillStyle = '#bbb'; for (let i = 0; i < 3; i++) c.fillRect(-340, -90 + i * 40, 600 - i * 80, 14);
      c.fillStyle = '#c0203a'; c.font = '700 32px Inter'; c.fillText(it.text || 'nous ne pouvons pas donner suite.', -340, 70);
      c.restore();
    }
  },
  photo(c, it, age, W, H) {
    const s = ease.back(cl(age / 0.4));
    c.translate(W * (it.x ?? 0.5), H * (it.y ?? 0.5)); c.rotate((it.rot ?? -5) * Math.PI / 180); c.scale(s, s);
    const fw = 640, fh = 560;
    c.shadowColor = 'rgba(0,0,0,0.4)'; c.shadowBlur = 40; c.fillStyle = '#f6f2e6'; c.fillRect(-fw / 2, -fh / 2, fw, fh); c.shadowColor = 'transparent';
    if (it.back) {
      c.fillStyle = '#1a1a1a'; c.font = '68px Marker'; c.textAlign = 'center';
      const lines = it.back.split('\n'); lines.forEach((l, i) => c.fillText(l, 0, -20 + i * 90 - (lines.length - 1) * 30));
      return;
    }
    c.fillStyle = '#c8b89a'; c.fillRect(-fw / 2 + 30, -fh / 2 + 30, fw - 60, fh - 150);
    c.save(); c.beginPath(); c.rect(-fw / 2 + 30, -fh / 2 + 30, fw - 60, fh - 150); c.clip();
    c.fillStyle = '#e8d8b8'; c.fillRect(-fw / 2, 0, fw, 200);
    // young mom
    c.translate(-60, 0);
    c.fillStyle = '#8c6a9a'; c.beginPath(); c.roundRect(-90, 40, 180, 220, 50); c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke();
    c.fillStyle = '#fbf7f4'; c.beginPath(); c.arc(0, -40, 95, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#4a2a20'; c.beginPath(); c.arc(0, -70, 92, Math.PI * 1.05, Math.PI * 1.95); c.fill(); c.beginPath(); c.arc(0, -150, 34, 0, 7); c.fill();
    c.fillStyle = INK; c.lineWidth = 8; c.beginPath(); c.moveTo(-50, -60); c.lineTo(-20, -52); c.moveTo(50, -60); c.lineTo(20, -52); c.stroke();
    c.beginPath(); c.ellipse(-35, -30, 12, 16, 0, 0, 7); c.ellipse(35, -30, 12, 16, 0, 0, 7); c.fill();
    c.beginPath(); c.arc(0, 15, 18, Math.PI * 1.15, Math.PI * 1.85); c.stroke();
    c.fillStyle = 'rgba(120,200,255,0.9)'; c.fillRect(-42, -18, 12, 50);
    c.translate(60, 0);
    c.fillStyle = '#fff'; c.fillRect(40, 30, 200, 150); c.strokeStyle = '#999'; c.lineWidth = 2; c.strokeRect(40, 30, 200, 150);
    c.fillStyle = '#333'; c.font = '700 22px Inter'; c.fillText('BULLETIN', 70, 62); c.fillStyle = '#e0203a'; c.font = '900 64px Mont'; c.fillText('4/20', 66, 140);
    c.restore();
    c.fillStyle = '#5a4a3a'; c.font = '50px Kalam'; c.textAlign = 'center'; c.fillText(it.caption || 'Nathalie, 1994', 0, fh / 2 - 40);
  },
  flash(c, it, age, W, H) { const d = it.t1 - it.t0; const a = age < 0.06 ? age / 0.06 : cl(1 - (age - 0.06) / Math.max(0.05, d - 0.06)); c.globalAlpha = a * (it.max ?? 1); c.fillStyle = it.color || '#ffffff'; c.fillRect(0, 0, W, H); },
  fade(c, it, age, W, H) { const d = it.t1 - it.t0; const a = it.dir === 'in' ? 1 - cl(age / d) : cl(age / d); c.globalAlpha = a; c.fillStyle = it.color || '#000'; c.fillRect(0, 0, W, H); },
  swirl(c, it, age, W, H) {
    c.translate(W / 2, H / 2); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 60; i++) { const a = i * 0.37 + age * (3 + (i % 5)), r = 80 + ((i * 53) % 700) * (0.6 + 0.4 * Math.sin(age * 2 + i)); c.fillStyle = `hsla(${190 + (i * 7) % 80},100%,${70 + (i % 3) * 10}%,${0.7 * cl(1 - age / (it.t1 - it.t0) + 0.3)})`; c.beginPath(); c.arc(Math.cos(a) * r, Math.sin(a) * r * 0.6, 6 + (i % 4) * 4, 0, 7); c.fill(); }
  },
  card(c, it, age, W, H) { // full-screen colored card with big text (section transitions)
    const s = ease.out(cl(age / 0.3));
    c.fillStyle = it.bg || NAVY; c.globalAlpha *= s; c.fillRect(0, 0, W, H);
    c.globalAlpha = 1; c.translate(W / 2, H / 2); c.scale(0.8 + 0.2 * s, 0.8 + 0.2 * s); c.textAlign = 'center';
    c.font = `${it.size || 120}px Archivo`; c.fillStyle = it.color || '#ffd23a'; c.fillText(it.text, 0, 30);
    if (it.sub) { c.font = '56px Kalam'; c.fillStyle = '#fff'; c.fillText(it.sub, 0, 120); }
  },
  split(c, it, age, W, H) { c.fillStyle = INK; c.save(); c.translate(W / 2, H / 2); c.rotate(0.06); c.fillRect(-9, -H, 18, H * 2); c.restore(); },
  visio(c, it, age, W, H) { // laptop video call with a client
    const s = ease.out(cl(age / 0.35));
    const ww = 1240, wh = 760; c.translate(W / 2, H / 2 + (1 - s) * 500); c.rotate((it.rot ?? -1.5) * Math.PI / 180);
    c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 40; rr(c, -ww / 2, -wh / 2, ww, wh, 30); c.fillStyle = '#20232c'; c.fill(); c.shadowColor = 'transparent';
    c.fillStyle = '#2e323e'; c.fillRect(-ww / 2, -wh / 2 + 30, ww, 50); c.fillStyle = '#e0e4ec'; c.font = '700 30px Inter'; c.fillText('● REC   Visio — Tanaka Corp.', -ww / 2 + 30, -wh / 2 + 66);
    const laugh = it.laughAt !== undefined && age > it.laughAt, signed = it.signAt !== undefined && age > it.signAt;
    // client tile
    c.save(); rr(c, -ww / 2 + 30, -wh / 2 + 100, ww - 60, wh - 190, 20); c.clip();
    c.fillStyle = '#c8d4e4'; c.fillRect(-ww / 2, -wh / 2, ww, wh); c.fillStyle = '#a8b8cc'; for (let i = 0; i < 5; i++) c.fillRect(-ww / 2 + 60 + i * 240, -wh / 2 + 130, 160, 220);
    const bob = laugh ? Math.sin(age * 22) * 10 : Math.sin(age * 2) * 3;
    c.translate(0, 60 + bob); c.lineWidth = 7; c.strokeStyle = INK;
    c.fillStyle = '#2a2d3a'; c.beginPath(); c.roundRect(-210, 90, 420, 320, 90); c.fill(); c.stroke();
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(-50, 90); c.lineTo(0, 200); c.lineTo(50, 90); c.fill(); c.fillStyle = '#c02a3a'; c.fillRect(-14, 110, 28, 90);
    c.fillStyle = '#f6e4d0'; c.beginPath(); c.arc(0, -40, 150, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#1a1a22'; c.beginPath(); c.arc(0, -70, 150, Math.PI * 1.05, Math.PI * 1.95); c.fill();
    c.lineWidth = 6; c.strokeStyle = '#1a1a22'; c.beginPath(); c.arc(-55, -40, 34, 0, 7); c.moveTo(89, -40); c.arc(55, -40, 34, 0, 7); c.moveTo(-21, -40); c.lineTo(21, -40); c.stroke();
    c.fillStyle = INK;
    if (laugh) { c.lineWidth = 7; c.beginPath(); c.arc(-55, -36, 16, Math.PI * 1.1, Math.PI * 1.9); c.moveTo(71, -36); c.arc(55, -36, 16, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.fillStyle = '#7a1a2a'; c.beginPath(); c.ellipse(0, 50, 60, 42 + Math.sin(age * 22) * 10, 0, 0, Math.PI); c.fill(); c.stroke(); }
    else { c.beginPath(); c.ellipse(-55, -40, 10, 14, 0, 0, 7); c.ellipse(55, -40, 10, 14, 0, 0, 7); c.fill(); c.lineWidth = 6; c.beginPath(); c.moveTo(-30, 50); c.lineTo(30, 50); c.stroke(); }
    c.restore();
    if (laugh) { c.save(); c.translate(330, -170); c.rotate(-0.15); c.font = '90px Marker'; c.lineWidth = 16; c.strokeStyle = INK; c.lineJoin = 'round'; c.strokeText('HA HA HA !', 0, 0); c.fillStyle = '#ffd23a'; c.fillText('HA HA HA !', 0, 0); c.restore(); }
    // self view
    rr(c, ww / 2 - 300, wh / 2 - 250, 250, 160, 16); c.fillStyle = '#8c1f3f'; c.fill(); c.fillStyle = '#fbf7f4'; c.beginPath(); c.arc(ww / 2 - 175, wh / 2 - 175, 45, 0, 7); c.fill(); c.fillStyle = '#4a2a20'; c.beginPath(); c.arc(ww / 2 - 175, wh / 2 - 190, 44, Math.PI, 0); c.fill();
    c.fillStyle = '#fff'; c.font = '700 22px Inter'; c.fillText('Nathalie', ww / 2 - 290, wh / 2 - 100);
    c.fillStyle = '#e0203a'; c.beginPath(); c.arc(0, wh / 2 - 45, 26, 0, 7); c.fill();
    if (signed) { const k = ease.back(cl((age - it.signAt) / 0.35)); c.save(); c.translate(-150, 120); c.rotate(-0.18); c.scale(k * 1.0, k * 1.0); rr(c, -330, -80, 660, 160, 24); c.fillStyle = 'rgba(255,255,255,0.92)'; c.fill(); c.lineWidth = 12; c.strokeStyle = '#2a9a4a'; c.stroke(); c.fillStyle = '#2a9a4a'; c.font = '900 76px Mont'; c.textAlign = 'center'; c.fillText('CONTRAT SIGNÉ ✔', 0, 26); c.restore(); }
  },
  game(c, it, age, W, H) { // retro game screen + win counter
    const s = ease.out(cl(age / 0.3));
    const gw = 1100, gh = 680; c.translate(W * (it.x ?? 0.5), H / 2 + (1 - s) * 400); c.rotate((it.rot ?? 1.5) * Math.PI / 180);
    c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 40; rr(c, -gw / 2 - 26, -gh / 2 - 26, gw + 52, gh + 52, 30); c.fillStyle = '#16161c'; c.fill(); c.shadowColor = 'transparent';
    c.save(); c.beginPath(); c.rect(-gw / 2, -gh / 2, gw, gh); c.clip();
    const g = c.createLinearGradient(0, -gh / 2, 0, gh / 2); g.addColorStop(0, '#2a1a5a'); g.addColorStop(1, '#5a2a8a'); c.fillStyle = g; c.fillRect(-gw / 2, -gh / 2, gw, gh);
    const cols = ['#ff4a6a', '#4ad0ff', '#ffd23a', '#6aff7a', '#c07aff'];
    for (let i = 0; i < 40; i++) { const x = -gw / 2 + 60 + ((i * 137) % 900), y = -gh / 2 + ((i * 71 + age * 260 * (1 + i % 3)) % (gh + 60)) - 30; c.fillStyle = cols[i % 5]; c.fillRect(x, y, 44, 44); c.strokeStyle = 'rgba(0,0,0,0.4)'; c.lineWidth = 4; c.strokeRect(x, y, 44, 44); }
    c.restore();
    const n = Math.round((it.from ?? 0) + ((it.to ?? 27) - (it.from ?? 0)) * cl((age - 0.3) / (it.countDur ?? 2.4)));
    c.textAlign = 'center'; c.font = '900 64px Mont'; c.lineJoin = 'round'; c.lineWidth = 14; c.strokeStyle = INK; c.strokeText('VICTOIRES', 0, -120); c.fillStyle = '#ffffff'; c.fillText('VICTOIRES', 0, -120);
    const pk = 1 + 0.15 * Math.max(0, Math.sin(age * 12)) * (n < (it.to ?? 27) ? 1 : 0);
    c.save(); c.scale(pk, pk); c.font = '260px Archivo'; c.lineWidth = 26; c.strokeText(String(n), 0, 120); c.fillStyle = '#ffd23a'; c.fillText(String(n), 0, 120); c.restore();
    if (it.sub) { c.font = '700 44px Mont'; c.lineWidth = 10; c.strokeText(it.sub, 0, 250); c.fillStyle = '#6aff7a'; c.fillText(it.sub, 0, 250); }
  },
  stink(c, it, age, W, H) { // wavy smell lines
    c.lineCap = 'round';
    for (let i = 0; i < 7; i++) {
      const x0 = W * (it.x ?? 0.5) + (i - 3) * 110, a = cl((age - i * 0.06) / 0.3);
      c.strokeStyle = `rgba(120,190,60,${0.75 * a})`; c.lineWidth = 16; c.beginPath();
      for (let k = 0; k <= 20; k++) { const y = H * (it.y ?? 0.8) - k * 24 - (age * 90) % 24; const x = x0 + Math.sin(k * 0.6 + age * 5 + i) * 24; k ? c.lineTo(x, y) : c.moveTo(x, y); }
      c.stroke();
    }
  },
  clock(c, it, age, W, H) { // time card, top-left (like stamp but with a sub-caption)
    const s = popScale(age);
    c.translate(70, 70); c.scale(s, s);
    c.font = '700 54px Mont'; const tw = c.measureText(it.text).width; c.font = '40px Kalam'; const sw = it.sub ? c.measureText(it.sub).width : 0;
    rr(c, 0, 0, Math.max(tw + 120, sw + 60), it.sub ? 150 : 96, 22); c.fillStyle = it.bg || NAVY; c.fill(); c.lineWidth = 6; c.strokeStyle = '#ffffff'; c.stroke();
    c.strokeStyle = '#fff'; c.lineWidth = 6; c.beginPath(); c.arc(50, 48, 24, 0, 7); c.stroke();
    const a = age * 6; c.beginPath(); c.moveTo(50, 48); c.lineTo(50 + Math.sin(a) * 16, 48 - Math.cos(a) * 16); c.moveTo(50, 48); c.lineTo(62, 48); c.stroke();
    c.fillStyle = '#fff'; c.font = '700 54px Mont'; c.fillText(it.text, 92, 68);
    if (it.sub) { c.font = '40px Kalam'; c.fillStyle = '#ffd23a'; c.fillText(it.sub, 30, 128); }
  },
  password(c, it, age, W, H) {
    const s = ease.back(cl(age / 0.3));
    c.translate(W / 2, H * 0.5); c.scale(s, s);
    rr(c, -460, -150, 920, 300, 30); c.fillStyle = '#ffffff'; c.fill(); c.lineWidth = 8; c.strokeStyle = INK; c.stroke();
    c.fillStyle = '#555'; c.font = '700 40px Mont'; c.fillText('Mot de passe', -400, -70);
    rr(c, -400, -40, 800, 110, 18); c.fillStyle = '#f0f2f6'; c.fill(); c.lineWidth = 4; c.strokeStyle = it.state === 'ok' ? '#2a9a4a' : it.state === 'bad' ? '#e0203a' : '#9aa'; c.stroke();
    const shown = it.text.slice(0, Math.ceil(cl((age - 0.15) / (it.typeDur ?? 0.6)) * it.text.length));
    c.fillStyle = INK; c.font = '56px Kalam'; c.fillText(shown, -370, 34);
    if (it.state && age > (it.typeDur ?? 0.6) + 0.3) {
      c.font = '900 80px Mont'; c.fillStyle = it.state === 'ok' ? '#2a9a4a' : '#e0203a'; c.fillText(it.state === 'ok' ? '✔' : '✖', 330, 44);
    }
  },
};

export function vignette(c, W, H, strength = 0.38) {
  const g = c.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.05);
  g.addColorStop(0, 'rgba(20,10,30,0)'); g.addColorStop(1, `rgba(20,10,30,${strength})`);
  c.fillStyle = g; c.fillRect(0, 0, W, H);
}
