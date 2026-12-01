// Usage:
//   node render.mjs stills OUTDIR t1 t2 ...        (PNG stills at times, seconds)
//   node render.mjs frames OUTDIR START END [scale] (JPEG sequence, frame numbers, 30 fps)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const [mode, outDir, ...rest] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2', '.woff': 'font/woff' };
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(0, r));
const port = server.address().port;
const scale = mode === 'frames' ? (rest[2] || '1') : (process.env.SCALE || '1');
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 400, height: 400 } });
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log('[page]', m.type(), m.text().slice(0, 300)); });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.goto(`http://localhost:${port}/web/index.html?scale=${scale}${process.env.NOCAP ? '&nocap=1' : ''}`);
await page.waitForFunction(() => window.ready || window.bootError, null, { timeout: 120000 });
const be = await page.evaluate(() => window.bootError);
if (be) { console.log('BOOT ERROR', be); process.exit(1); }
const save = (file, dataUrl) => fs.writeFileSync(file, Buffer.from(dataUrl.split(',')[1], 'base64'));
const t0 = Date.now();
if (mode === 'stills') {
  for (const ts of rest) {
    const t = parseFloat(ts);
    const d = await page.evaluate((f) => window.renderFrame(f, 'png'), Math.round(t * 30));
    save(path.join(outDir, `t${t.toFixed(2).padStart(6, '0')}.png`), d);
  }
} else {
  const a = parseInt(rest[0]), b = parseInt(rest[1]);
  for (let f = a; f < b; f++) {
    const d = await page.evaluate((fr) => window.renderFrame(fr, 'jpeg'), f);
    save(path.join(outDir, `f${String(f).padStart(5, '0')}.jpg`), d);
    if ((f - a) % 30 === 0) console.log(`frame ${f} ${((Date.now() - t0) / (f - a + 1)).toFixed(0)} ms/f`);
  }
}
console.log('done', ((Date.now() - t0) / 1000).toFixed(1), 's');
await browser.close(); server.close();
