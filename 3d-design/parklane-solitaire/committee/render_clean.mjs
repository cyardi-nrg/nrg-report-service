// Parklane Solitaire - clean 3D stills for the committee PDF (render_clean.mjs v1.0, 2026-12-30): same views as render.mjs,
// with the logo, spec box, caption, compass, note and panel-count labels hidden. Writes committee/img/clean/<kind>-<view>.jpg (png).
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let playwright; try { playwright = require('playwright'); } catch { playwright = require('/opt/node22/lib/node_modules/playwright'); }
const here = dirname(fileURLToPath(import.meta.url)), out = join(here, '..', 'output');
const browser = await playwright.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const k of (process.argv.slice(2).length ? process.argv.slice(2) : ['625'])) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await page.goto(pathToFileURL(join(out, `Parklane Solitaire - 3D v1.0 - ${k} Wp.html`)).href + '?capture=1');
  await page.waitForFunction(() => window.__nrg3d, null, { timeout: 180000 });
  await page.addStyleTag({ content: '#brand,#caption,#compass,#spec,#note,#wm,#labels,#ui,#help,#play{display:none!important}' });
  for (const v of await page.evaluate(() => window.__nrg3d.views)) {
    await page.evaluate(v => window.__nrg3d.view(v), v); await page.waitForTimeout(400);
    const f = join(here, 'img', 'clean', `${k}-${v}.png`); await page.screenshot({ path: f }); console.log(f);
  }
  await page.close();
}
await browser.close();
