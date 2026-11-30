// node thumbs.js  -> thumbnails/thumb_{A,B,C}_{1920x1080,1280x720}.png  (needs: python3 -m http.server 8765 in web/)
const { chromium } = require('playwright');
const { execSync } = require('child_process');
(async () => {
  const b = await chromium.launch({ headless: false, args: ['--use-gl=angle', '--use-angle=gl', '--ignore-gpu-blocklist', '--enable-gpu', '--window-size=1920,1080'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', (e) => console.log('PAGEERROR', e.message));
  for (const v of (process.argv[2] || 'A,B,C').split(',')) {
    await p.goto(`http://localhost:8765/thumb.html?v=${v}`);
    await p.waitForFunction('window.ready', null, { timeout: 300000 });
    const big = `thumbnails/thumb_${v}_1920x1080.png`;
    await p.screenshot({ path: big });
    execSync(`ffmpeg -v error -y -i ${big} -vf scale=1280:720:flags=lanczos thumbnails/thumb_${v}_1280x720.png`);
    console.log('saved', v);
  }
  await b.close();
})();
