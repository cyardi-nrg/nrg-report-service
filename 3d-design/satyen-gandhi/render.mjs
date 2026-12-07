// Version: v1.0 (2026-12-07) — renders the still views (PNG, 1920x1080) for the Satyen Gandhi residence, Vadodara from the
// built viewer, using headless Chromium (Playwright, swiftshader). Framework copied from ../manish-pagar (render.mjs v1.0).
// Stills only — no video for this project unless the owner asks.
//   node build.mjs && node render.mjs            -> output/stills/"Satyen Gandhi - 3D v1.0 - NN <view>.png"
//   node render.mjs --only structure,cabin       -> just those views
// Stops with an error if the layout check in the viewer fails (46 panels as 10/12/24, rows, heights, legs inside their
// terrace / on the cabin roof and clear of the tank, pumps, skylights and outlets, one column per row, frame spacing).
import { mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node22/lib/node_modules/playwright'); }

const VERSION = 'v1.0';
const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'output');
mkdirSync(join(out, 'stills'), { recursive: true });
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const only = opt('--only', null);
const [W, H] = opt('--size', '1920x1080').split('x').map(Number);

const url = pathToFileURL(join(out, `Satyen Gandhi - 3D ${VERSION}.html`)).href + '?capture=1';
const launch = { args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] };
let browser;
try { browser = await playwright.chromium.launch(launch); }
catch { browser = await playwright.chromium.launch({ ...launch, executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' }); }
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
page.on('pageerror', (e) => console.error('PAGE ERROR', e.message));
page.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
await page.goto(url);
await page.waitForFunction(() => window.__nrg3d, null, { timeout: 180000 });
const info = await page.evaluate(() => ({ v: window.__nrg3d.views, f: window.__nrg3d.files, check: window.__nrg3d.check }));
console.log('layout check', JSON.stringify(info.check, null, 1));
if (info.check.problems.length) { console.error('LAYOUT CHECK FAILED — not rendering'); await browser.close(); process.exit(1); }

for (const [i, v] of info.v.entries()) {
  if (only && !only.split(',').includes(v)) continue;
  await page.evaluate((v) => window.__nrg3d.view(v), v);
  const f = join(out, 'stills', `Satyen Gandhi - 3D ${VERSION} - ${info.f[i]}.png`);
  await page.screenshot({ path: f });
  console.log('still', f);
}
await browser.close();
