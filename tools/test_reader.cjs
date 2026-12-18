// CI only. Reading the local files does not require Node or Playwright.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium, firefox } = require('playwright-core');

// Font boxes include leading. Compare actual pixels with each row hidden
// in turn, without changing the layout or overriding forced colors.
async function inkGap(fraction) {
  await fraction.evaluate(async el => {
    await document.fonts.ready;
    el.scrollIntoView({ block: 'center', inline: 'center' });
  });
  const rows = fraction.locator(':scope > .vlist-t > .vlist-r:first-child > .vlist > span');
  const images = [new Uint8Array(await fraction.screenshot())];
  for (const row of [rows.first(), rows.last()]) {
    await row.evaluate(el => { el.style.visibility = 'hidden'; });
    images.push(new Uint8Array(await fraction.screenshot()));
    await row.evaluate(el => el.style.removeProperty('visibility'));
  }
  return fraction.evaluate(async (_, images) => {
    const canvas = document.createElement('canvas');
    const pixels = [];
    for (const bytes of images) {
      const bitmap = await createImageBitmap(new Blob([bytes], { type: 'image/png' }));
      if (pixels.length && (canvas.width !== bitmap.width || canvas.height !== bitmap.height)) {
        throw new Error('Fraction moved during measurement');
      }
      canvas.width = bitmap.width;
      canvas.height = bitmap.height;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(bitmap, 0, 0);
      bitmap.close();
      pixels.push(ctx.getImageData(0, 0, canvas.width, canvas.height).data);
    }
    const [both, noDenominator, noNumerator] = pixels;
    let top = Infinity, bottom = -Infinity;
    for (let i = 0; i < both.length; i += 4) {
      const y = Math.floor(i / (4 * canvas.width));
      for (let c = i; c < i + 3; c++) {
        if (Math.abs(both[c] - noNumerator[c]) > 64) bottom = Math.max(bottom, y);
        if (Math.abs(both[c] - noDenominator[c]) > 64) top = Math.min(top, y);
      }
    }
    return top - bottom - 1;
  }, images);
}

async function check(browser, url, width, contrast) {
  const page = await browser.newPage({
    viewport: { width, height: 850 }, offline: true,
    forcedColors: contrast ? 'active' : 'none', serviceWorkers: 'block'
  });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('request', request => {
    if (!request.url().startsWith('file:')) errors.push(request.url());
  });
  const fits = async () => {
    const overflow = await page.evaluate(async () => {
      await document.fonts.ready;
      const root = document.documentElement;
      return root.scrollWidth - root.clientWidth;
    });
    assert.equal(overflow, 0, `Page overflow at ${width}px`);
  };
  await page.goto(url);
  await page.locator('#topics .result-link').first().waitFor();
  await fits();
  // A shared lemma is reachable by its ID, but not listed as a separate result.
  const lemma = 'R-J7EC66OV';
  assert.equal(await page.locator(`#goal option[value="${lemma}"]`).count(), 0);
  await page.goto(url + '#' + lemma);
  await page.waitForFunction(id => document.getElementById('goal').value === id, lemma);
  assert.match(await page.locator('#module').innerText(), /Auxiliary lemma/);
  await page.locator('#context .katex-html').first().waitFor();
  await fits();
  await page.goto(url);
  await page.locator('#topics .result-link').first().waitFor();
  await page.selectOption('#goal', 'R-P1FARDBS');
  await page.waitForFunction(() => document.getElementById('goal').value === 'R-P1FARDBS');
  await page.locator('#context .katex-html').first().waitFor();
  if (width < 500) {
    const formula = page.locator('#context .mathwrap.wide').first();
    await formula.waitFor();
    assert.equal(await formula.getAttribute('tabindex'), '0');
    await formula.press('End');
    assert.ok(await formula.evaluate(el => el.scrollLeft > 0 && !window.scrollX));
    await formula.press('Home');
    assert.equal(await formula.evaluate(el => el.scrollLeft), 0);
  }
  await fits();
  for (const [id, selector] of [
    ['R-K0C7P7RH', '#context .katex-html .mfrac'],
    ['R-GANW0YS9', '#argument .display .katex-html .mtable .mfrac']
  ]) {
    await page.goto(url + '#' + id);
    await page.waitForFunction(key => document.getElementById('goal').value === key, id);
    const fractions = page.locator(selector);
    await fractions.first().waitFor();
    const loaded = await page.evaluate(async () => {
      await document.fonts.ready;
      return ['KaTeX_Main', 'KaTeX_Math'].every(name =>
        [...document.fonts].some(face => face.family === name && face.status === 'loaded'));
    });
    assert.ok(loaded, 'Missing local math fonts');
    let gap = Infinity;
    for (const fraction of await fractions.all()) gap = Math.min(gap, await inkGap(fraction));
    assert.ok(Number.isFinite(gap) && gap >= 0, `${id} at ${width}px: fraction gap ${gap}px`);
    console.log(`${id} at ${width}px: fraction gap ${gap}px`);
    assert.equal(await page.locator('#argument code.tex').count(), 0);
    await fits();
  }
  assert.deepEqual(errors, []);
  await page.close();
}

async function main(channel) {
  // On Windows the system temp directory can contain an 8.3 alias.
  const temp = fs.realpathSync.native(process.env.RUNNER_TEMP || os.tmpdir());
  const sandbox = fs.mkdtempSync(path.join(temp, 'miri-'));
  const folder = path.join(sandbox, 'Miri \u6570\u5b66 #1');
  let browser;
  try {
    fs.mkdirSync(path.join(folder, 'assets'), { recursive: true });
    for (const file of ['index.html', 'assets/katex.css', 'assets/reader.css', 'assets/reader.js', 'assets/data.js', 'assets/math.js']) {
      const source = path.resolve(__dirname, '../reader', file);
      const target = path.join(folder, file);
      fs.copyFileSync(source, target);
      assert.ok(fs.readFileSync(source).equals(fs.readFileSync(target)), `Copy failed: ${file}`);
    }
    const url = pathToFileURL(path.join(folder, 'index.html')).href;
    browser = channel === 'firefox' ? await firefox.launch() : await chromium.launch({ channel });
    await check(browser, url, 1280, false);
    await check(browser, url, 390, true);
    console.log(`${process.platform} ${channel} ${browser.version()}: offline checks passed`);
  } finally {
    await browser?.close();
    fs.rmSync(sandbox, { recursive: true, force: true });
  }
}

main(process.argv[2] || 'chrome').catch(error => { console.error(error); process.exitCode = 1; });
