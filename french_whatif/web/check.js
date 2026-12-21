// numeric QC for poses / walk (no images)
import * as THREE from 'three';
import { POSES } from './lib/rig.js';
export function runCheck(E, names = ['toi', 'maman']) {
  const out = { poses: {}, walk: {} };
  const ray = new THREE.Raycaster();
  const dirs = [new THREE.Vector3(1, 0.13, 0.07).normalize(), new THREE.Vector3(-0.2, 0.31, 1).normalize(), new THREE.Vector3(0.1, -0.2, -1).normalize()];
  const inside = (pt, meshes) => { let ins = 0; for (const d of dirs) { ray.set(pt, d); const h = ray.intersectObjects(meshes, false); if (h.length % 2 === 1) ins++; } return ins >= 2; };
  for (const n of names) {
    const ch = E.cast[n];
    ch.root.visible = true; ch.root.position.set(0, 0, 0); ch.root.rotation.set(0, 0, 0); ch.root.scale.setScalar(1);
    const body = [];
    ch.spine.children[0].traverse(o => { if (o.isMesh && !(o.material.isShaderMaterial)) body.push(o); });
    ch.hips.children.forEach(c => c.traverse(o => { if (o.isMesh && !(o.material.isShaderMaterial) && !c.userData.limb && o.geometry.type === 'LatheGeometry') body.push(o); }));
    const res = {};
    for (const pk of Object.keys(POSES)) {
      ch.update({ t: 0, pose: pk, noIdle: true, expr: 'deadpan' });
      ch.root.updateMatrixWorld(true);
      const r = {};
      for (const k of ['L', 'R']) {
        const a = ch.arms[k]; const L = a.limb;
        const wp = new THREE.Vector3(); a.wr.getWorldPosition(wp);
        const ep = new THREE.Vector3(); a.el.getWorldPosition(ep);
        let pin = 0, cnt = 0;
        for (let i = 4; i < L.P.length; i++) { const q = L.P[i].clone().applyMatrix4(ch.spine.matrixWorld); cnt++; if (inside(q, body)) pin++; }
        r[k] = { wrist: wp.toArray().map(v => +v.toFixed(3)), elbow: ep.toArray().map(v => +v.toFixed(3)), inBody: +(pin / cnt).toFixed(2) };
      }
      res[pk] = r;
    }
    out.poses[n] = res;
    // attachments: hair/head parts must touch the head; outfit details must sit outside the body shell
    ch.update({ t: 0, pose: 'idle', noIdle: true, expr: 'deadpan' }); ch.root.updateMatrixWorld(true);
    const R = ch.P.R, hc = new THREE.Vector3(); ch.head.getWorldPosition(hc);
    const parts = [];
    ch.head.children.forEach((g, gi) => g.traverse(o => {
      if (!o.isMesh || o.material.isShaderMaterial || o.material.isMeshBasicMaterial) return;
      const pa = o.geometry.attributes.position, v = new THREE.Vector3(); let mn = 1e9, mx = 0;
      for (let i = 0; i < pa.count; i += 3) { v.fromBufferAttribute(pa, i).applyMatrix4(o.matrixWorld); const d = v.distanceTo(hc) / R; mn = Math.min(mn, d); mx = Math.max(mx, d); }
      parts.push([gi, o.geometry.type.replace('Geometry', ''), +mn.toFixed(2), +mx.toFixed(2)]);
    }));
    const og = ch.spine.children[0], shell = [og.children[0].userData.main || og.children[0]];
    const det = [];
    og.children.forEach((o, i) => {
      if (i === 0) return; const mm = o.userData.main || (o.isMesh ? o : null); if (!mm) return;
      const pa = mm.geometry.attributes.position, v = new THREE.Vector3(); let outc = 0, cnt = 0;
      for (let k = 0; k < pa.count; k += 2) { v.fromBufferAttribute(pa, k).applyMatrix4(mm.matrixWorld); cnt++; if (!inside(v, shell)) outc++; }
      det.push([i, mm.geometry.type.replace('Geometry', ''), +(outc / cnt).toFixed(2)]);
    });
    // hands: which way do fingers curl and where is the palm facing, relative to the body midline
    const hands = {};
    for (const pk of Object.keys(POSES)) {
      ch.update({ t: 0, pose: pk, noIdle: true, expr: 'deadpan' }); ch.root.updateMatrixWorld(true);
      const hr = {};
      for (const k of ['L', 'R']) {
        const h = ch.arms[k].hand, { fingers, thumb } = h.userData;
        const pc = new THREE.Vector3(); h.children[0].getWorldPosition(pc);
        const tips = fingers.map(([b, j]) => { const v = new THREE.Vector3(0, -0.035 * ch.s, 0); j.localToWorld(v); return v; });
        const bases = fingers.map(([b]) => b.getWorldPosition(new THREE.Vector3()));
        const tt = new THREE.Vector3(0, -0.05 * ch.s, 0); thumb.localToWorld(tt);
        const curl = tips.map((v, i) => +(v.clone().sub(bases[i]).x * Math.sign(pc.x)).toFixed(3));
        // palm normal ~ average (tip - base) cross finger-row direction
        const row = bases[2].clone().sub(bases[0]).normalize(), down = tips[1].clone().sub(bases[1]).normalize();
        const minGap = Math.min(tips[0].distanceTo(tips[1]), tips[1].distanceTo(tips[2]));
        const pin = [pc, ...tips, tt].filter(v => inside(v, body)).length;
        hr[k] = { inBody: pin, palmX: +pc.x.toFixed(3), curlOut: curl, thumbFromPalm: tt.clone().sub(pc).toArray().map(v => +v.toFixed(3)), row: row.toArray().map(v => +v.toFixed(2)), down: down.toArray().map(v => +v.toFixed(2)), minTipGap: +minGap.toFixed(3) };
      }
      hands[pk] = hr;
    }
    out.hands = out.hands || {}; out.hands[n] = hands;
    out.parts = out.parts || {}; out.parts[n] = { head: parts, outfitVisibleFrac: det };
    // walk: stance foot slide + ground + knee
    const LL = ch.P.legLen, S0 = 1.45 * LL, v = 0.9, fps = 25;
    let maxSlide = { L: 1e9, R: 1e9 }, minY = 1e9, maxY = -1e9, prev = {}, slides = { L: [], R: [] }, kneeMin = 1e9, hipMin = 1e9, hipMax = -1e9;
    for (let f = 0; f < 75; f++) {
      const tt = f / fps, x = v * tt;
      ch.root.position.set(0, 0, x);
      ch.update({ t: tt, pose: 'idle', walk: 1, walkDist: x, stride: S0, noIdle: true });
      ch.root.updateMatrixWorld(true);
      for (const k of ['L', 'R']) {
        const ap = new THREE.Vector3(); ch.legs[k].an.getWorldPosition(ap);
        if (prev[k]) slides[k].push(Math.hypot(ap.x - prev[k].x, ap.z - prev[k].z) * fps);
        prev[k] = ap; minY = Math.min(minY, ap.y); maxY = Math.max(maxY, ap.y);
        kneeMin = Math.min(kneeMin, ch.legs[k].kn.rotation.x);
      }
      hipMin = Math.min(hipMin, ch.hips.position.y); hipMax = Math.max(hipMax, ch.hips.position.y);
    }
    const pct = (a, q) => { const b = [...a].sort((x, y) => x - y); return +b[Math.floor(q * (b.length - 1))].toFixed(3); };
    out.walk[n] = { stanceSpeedP10: [pct(slides.L, 0.1), pct(slides.R, 0.1)], speedP90: [pct(slides.L, 0.9), pct(slides.R, 0.9)], ankleY: [+minY.toFixed(3), +maxY.toFixed(3)], kneeMinDeg: +(kneeMin * 57.3).toFixed(1), hips: [+hipMin.toFixed(3), +hipMax.toFixed(3)], legLen: LL };
    ch.root.visible = false;
  }
  return out;
}
