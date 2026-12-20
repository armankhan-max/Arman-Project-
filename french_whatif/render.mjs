// Drives the page in headless Chromium and pipes frames to ffmpeg.
import { createRequire } from 'module'; const require = createRequire(import.meta.url); const { chromium } = require('playwright');
import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
const ROOT = path.dirname(new URL(import.meta.url).pathname);
const args = Object.fromEntries(process.argv.slice(2).map(a => { const i = a.indexOf('='); return i < 0 ? [a] : [a.slice(0, i), a.slice(i + 1)]; }).map(([k, v]) => [k.replace(/^--/, ''), v ?? true]));
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on('console', m => { if (args.verbose || m.type() === 'error') console.error('[page]', m.text()); });
page.on('pageerror', e => console.error('[pageerror]', e.message));
await page.route('http://app/**', async route => {
  let p = new URL(route.request().url()).pathname;
  let f = p.startsWith('/node_modules/') ? path.join(ROOT, p) : path.join(ROOT, 'web', p);
  if (p.startsWith('/build/')) f = path.join(args.build || '/tmp', p.slice(7));
  if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: 'nf' });
  route.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' } });
});
await page.goto('http://app/index.html' + (args.q ? '?' + args.q : ''));
await page.waitForFunction(() => window.APP_READY === true, null, { timeout: +(args.timeout || 300000) });
const fps = +(args.fps || 25);
if (args.cues) {
  fs.writeFileSync(args.cues, JSON.stringify(await page.evaluate(() => window.CUES)));
  console.log('cues written');
} else if (args.sheet) {
  const list = await page.evaluate(() => window.SHOT_LIST);
  fs.mkdirSync(args.sheet, { recursive: true });
  const sel = args.ids ? String(args.ids).split(',') : null;
  let n = 0;
  for (const [id, a, b] of list) {
    if (sel && !sel.includes(id)) continue;
    const t = +a + (+b - +a) * (+(args.at || 0.6));
    const b64 = await page.evaluate(t => window.renderAt(+t, 'image/jpeg'), t);
    fs.writeFileSync(path.join(args.sheet, `${String(n++).padStart(3, '0')}_${id}.jpg`), Buffer.from(b64, 'base64'));
  }
  fs.writeFileSync(path.join(args.sheet, 'list.json'), JSON.stringify(list));
  console.log('sheet', n);
} else if (args.still) {
  for (const t of String(args.still).split(',')) {
    const b64 = await page.evaluate(t => window.renderAt(+t, 'image/png'), t);
    const out = (args.out || '/tmp/still_%t.png').replace('%t', t);
    fs.writeFileSync(out, Buffer.from(b64, 'base64')); console.log('wrote', out);
  }
} else {
  const f0 = +args.from, f1 = +args.to, out = args.out;
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let f = f0; f < f1; f++) {
    const b64 = await page.evaluate(t => window.renderAt(t, 'image/jpeg'), f / fps);
    const ok = ff.stdin.write(Buffer.from(b64, 'base64'));
    if (!ok) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - f0) % 50 === 0) console.log(`frame ${f} (${f - f0 + 1}/${f1 - f0}) ${((Date.now() - t0) / (f - f0 + 1)).toFixed(0)} ms/f`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log('done', out, ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
await browser.close();
