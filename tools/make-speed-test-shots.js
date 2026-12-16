// The pictures of VpnHood! SERVER's speed test page in its docs (/vpnhood-server/docs/speed-test/): the page after a
// test, in each of the site's languages, dark as <lang>.webp and light as <lang>-light.webp, drawn at twice the size
// they are shown. One test is run and its result shown in every language, so all of them show the same numbers.
//
//   node tools/make-speed-test-shots.js https://<server>/speedtest/<key>/
//
// Any server with the speed test on will do, one on this PC too: the page shows it as your-server, the docs' example,
// over a line as fast as LINE. Needs npm ci --prefix tools, and Python with Pillow. Run it again after a change of the
// page; never edit a picture, nor _data/speed_test_shots.yml, where it writes the height each is shown at.
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const LINE = { latency: 24, down: 94, up: 21 }; // milliseconds, then Mbit/s
const WIDTH = 600;
const MARGIN = 24; // below the page's last line
const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, 'assets/images/vpnhood-server/docs/speed-test');

// Pillow's lossless WebP is a quarter of Chromium's
const TO_WEBP = `import io, sys
from PIL import Image
image = Image.open(io.BytesIO(sys.stdin.buffer.read())).convert("RGB")
image.save(sys.argv[1], "WEBP", lossless=True, quality=100, method=6)`;

(async () => {
  const link = new URL(process.argv[2]);
  const browser = await chromium.launch({
    args: [`--host-resolver-rules=MAP your-server ${link.hostname}:${link.port || 443}`],
  });
  const context = await browser.newContext({
    ignoreHTTPSErrors: true, viewport: { width: WIDTH, height: 800 }, deviceScaleFactor: 2,
  });
  const page = await context.newPage();
  const devTools = await context.newCDPSession(page);
  await devTools.send('Network.enable');
  await devTools.send('Network.emulateNetworkConditions', {
    offline: false, latency: LINE.latency, downloadThroughput: LINE.down * 125000, uploadThroughput: LINE.up * 125000,
  });

  await page.goto(`https://your-server${link.pathname}`);
  await page.click('#start');
  await page.waitForSelector('#verdict.ok', { timeout: 120000 }); // any other verdict is no picture for the docs
  await page.evaluate(() => document.activeElement.blur()); // Stop had the focus, and its ring would show
  console.log((await page.innerText('.tiles')).replace(/\s+/g, ' '));

  fs.mkdirSync(OUT, { recursive: true });
  const heights = [];
  for (const lang of fs.readdirSync(path.join(ROOT, '_data/i18n'))) {
    await page.selectOption('#language', lang);
    const height = await page.evaluate(() => Math.ceil(document.querySelector('footer').getBoundingClientRect().bottom)) + MARGIN;
    await page.setViewportSize({ width: WIDTH, height });
    heights.push(`${lang}: ${height}`);

    for (const mode of ['dark', 'light']) {
      await page.emulateMedia({ colorScheme: mode });
      await page.waitForFunction(isDark => document.documentElement.classList.contains('dark') === isDark, mode === 'dark');
      const file = path.join(OUT, `${lang}${mode === 'light' ? '-light' : ''}.webp`);
      execFileSync('python', ['-c', TO_WEBP, file], { input: await page.screenshot() });
    }
  }

  fs.writeFileSync(path.join(ROOT, '_data/speed_test_shots.yml'), `# Written by tools/make-speed-test-shots.js: never edit by hand.
# The height each language's picture of the speed test page is shown at, ${WIDTH} wide; it is drawn at twice that.
${heights.join('\n')}
`);
  await browser.close();
})().catch(error => {
  console.error(error.message);
  process.exit(1);
});
