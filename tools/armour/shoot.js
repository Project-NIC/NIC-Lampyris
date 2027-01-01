// Serves this folder to a headless browser, renders the scene and saves a PNG.
// node shoot.js <out.png> [scale] [json of options]; npm install first
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const root = __dirname;
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
const out = process.argv[2] || path.join(root, 'out.png');
const dpr = Number(process.argv[3] || 1);
const extra = process.argv[4] ? JSON.parse(process.argv[4]) : {};

const server = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});

server.listen(0, '127.0.0.1', async () => {
  const port = server.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ deviceScaleFactor: dpr });
  p.on('console', (m) => console.log('page:', m.text()));
  p.on('pageerror', (e) => { console.log('error:', e.message); process.exit(1); });
  await p.goto(`http://127.0.0.1:${port}/${process.env.PAGE || 'page.html'}?o=${encodeURIComponent(JSON.stringify(extra))}`);
  await p.waitForFunction('window.done === true', null, { timeout: 120000 });
  const el = await p.$('#picture');
  await el.screenshot({ path: out });
  console.log(out);
  await b.close();
  server.close();
});
