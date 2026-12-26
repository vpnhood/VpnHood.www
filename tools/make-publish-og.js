// The share pictures of BUILDER's docs (/vpnhood-builder/docs/), the one each page shows when its link is posted:
// assets/images/vpnhood-builder/docs/og/<name>.jpg, 1200x630. The night sky, the hood and the words are laid
// out as on the site's own share picture (assets/images/og-image.png); the title, the numbers and the drawing are the
// page's, read from its English copy and its front matter. GENERATED: change the copy or the drawing and run it again.
//
//   node tools/make-publish-og.js                  # all of them
//   node tools/make-publish-og.js hub windows      # these alone
//
// Needs npm ci --prefix tools. _includes/header.html writes their size and their alt.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const IMAGES = path.join(ROOT, 'assets/images');
const OUT = path.join(IMAGES, 'vpnhood-builder/docs/og');
const COPY = path.join(ROOT, '_data/i18n/en');
const SHARED = JSON.parse(fs.readFileSync(path.join(COPY, 'vpnhood_builder_docs_shared.json'), 'utf8'));
// the overview shows no numbers of its own; the docs' start page shares its picture
const HUB = [['4', 'stores, which review your app'], ['4', 'web builds, for your own website']];

const dataUrl = (file, type) => `data:${type};base64,${fs.readFileSync(path.join(IMAGES, file)).toString('base64')}`;
const plain = s => s.replace(/<[^>]+>/g, '').replace(/&/g, '&amp;');
const hood = fs.readFileSync(path.join(IMAGES, 'favicon.svg'), 'utf8').match(/<path[^>]*\/>/g).join('').replace(/class="[^"]*"/g, 'fill="#ffffff"');

function pages(folder) {
  return fs.readdirSync(folder, { withFileTypes: true }).flatMap(e => {
    if (e.isDirectory()) return pages(path.join(folder, e.name));
    const source = fs.readFileSync(path.join(folder, e.name), 'utf8');
    const get = re => (source.match(re) || [])[1];
    if (/docs-index\.html/.test(source)) return [];
    const copy = JSON.parse(fs.readFileSync(path.join(COPY, get(/^i18n: (\S+)/m) + '.json'), 'utf8'));
    const kind = get(/publish\/hero\.html [^%]*kind="(\w+)"/);
    const templates = path.basename(folder) === 'texts' && get(/publish\/templates\.html keys="([^"]+)"/).split(',');
    return [{
      name: path.basename(get(/^image: (\S+)/m), '.jpg'),
      art: get(/publish\/hero\.html art="([\w-]+)"/),
      eyebrow: kind ? SHARED['kind_' + kind] : 'Documentation',
      title: copy.title,
      points: copy.fact_1 ? [1, 2].map(i => [copy['fact_' + i], copy[`fact_${i}_label`]])
        : templates ? [[String(templates.length), 'templates to copy and fill in']] : HUB,
    }];
  });
}

const card = p => `<!doctype html><html><head><meta charset="utf-8"><style>
  html, body { margin: 0; }
  .card { width: 1200px; height: 630px; position: relative; overflow: hidden; background: #0b0820; font-family: 'Segoe UI', system-ui, sans-serif; }
  .sky { position: absolute; inset: 0; background: url(${dataUrl('home/banner-bg.webp', 'image/webp')}) center / cover; }
  .shade { position: absolute; inset: 0; background: linear-gradient(90deg, rgba(11, 8, 32, .96) 0%, rgba(11, 8, 32, .9) 48%, rgba(11, 8, 32, .5) 100%); }
  .art { position: absolute; right: 44px; top: 74px; width: 452px; height: 452px; }
  .text { position: absolute; left: 76px; top: 62px; width: 640px; }
  .name { display: flex; align-items: center; gap: 15px; color: #fff; font-size: 42px; font-weight: 700; }
  .name svg { width: 52px; height: 52px; }
  .eyebrow { margin-top: 44px; color: #9f86ff; font-size: 22px; font-weight: 600; letter-spacing: 7px; text-transform: uppercase; }
  .title { margin-top: 12px; color: #fff; font-size: 56px; font-weight: 700; line-height: 1.12; text-wrap: balance; }
  .points { margin-top: 28px; color: #e4dcff; font-size: 27px; line-height: 1.5; }
  .points div { display: flex; align-items: baseline; gap: 14px; }
  .points b { flex: none; min-width: 74px; color: #4af0d2; font-size: 30px; }
  .foot { position: absolute; left: 76px; bottom: 44px; color: #fff; font-size: 21px; font-weight: 600; }
</style></head><body><div class="card">
  <div class="sky"></div><div class="shade"></div>
  <img class="art" src="${dataUrl(`vpnhood-builder/docs/${p.art}.svg`, 'image/svg+xml')}">
  <div class="text">
    <div class="name"><svg viewBox="0 0 32 32">${hood}</svg>VpnHood!</div>
    <div class="eyebrow">${plain(p.eyebrow)}</div>
    <div class="title">${plain(p.title)}</div>
    <div class="points">${p.points.map(([n, label]) => `<div><b>${plain(n)}</b><span>${plain(label)}</span></div>`).join('')}</div>
  </div>
  <div class="foot">www.vpnhood.com</div>
</div></body></html>`;

(async () => {
  const wanted = process.argv.slice(2);
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const p of pages(path.join(ROOT, 'vpnhood-builder/docs'))) {
    if (wanted.length && !wanted.includes(p.name)) continue;
    await page.setContent(card(p));
    await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    // nothing may run under the address at the foot
    const over = await page.evaluate(() => document.querySelector('.text').getBoundingClientRect().bottom > document.querySelector('.foot').getBoundingClientRect().top - 12);
    if (over) throw new Error(`${p.name}: the words don't fit`);
    await page.screenshot({ path: path.join(OUT, p.name + '.jpg'), type: 'jpeg', quality: 90 });
    console.log(p.name, '-', p.title);
  }
  await browser.close();
})();
