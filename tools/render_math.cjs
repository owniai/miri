// Build only: the reader uses local, pre-rendered formulas and no KaTeX runtime.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { gzipSync, gunzipSync } = require('node:zlib');
const katex = require('katex');
assert.equal(katex.version, '0.19.1');
const dist = path.dirname(require.resolve('katex'));
const assets = path.resolve(__dirname, '../reader/assets');
const check = process.argv[2] === '--check';
assert.ok(check || process.argv.length === 2);
const read = name => fs.readFileSync(path.join(assets, name), 'utf8');
const keys = new Set();
function collect(value) {
  if (typeof value === 'string') {
    for (const m of value.matchAll(/(\${1,2})([^$]+?)\1/g)) keys.add(m[0]);
  } else if (value && typeof value === 'object') Object.values(value).forEach(collect);
}
const db = read('data.js');
assert.ok(db.startsWith('const db = ') && db.endsWith(';\n'));
collect(JSON.parse(db.slice(11, -2)));

function render(raw) {
  const displayMode = raw.startsWith('$$');
  const n = displayMode ? 2 : 1;
  const tex = raw.slice(n, -n);
  let html = katex.renderToString(tex, {
    output: 'htmlAndMathml', displayMode, throwOnError: true, strict: 'error', trust: false,
    macros: { '\\fint': '\\int' }
  }).replace(/<annotation encoding="application\/x-tex">[\s\S]*?<\/annotation>/g, '');
  // KaTeX lacks the mean integral. Bar the visible integral, and use the
  // single mean-integral operator in the accessible MathML representation.
  if (/\\fint\b/.test(tex)) {
    assert.equal((tex.match(/\\fint\b/g) || []).length, 1);
    assert.equal((html.match(/∫/g) || []).length, 2);
    html = html.replace('<mo>∫</mo>', '<mo>⨏</mo>')
      .replace('>∫</span>', '><span class="mean-integral">∫</span></span>');
    assert.ok(html.includes('mean-integral') && html.includes('⨏'));
  }
  assert.ok(html.includes('katex-html') && html.includes('katex-mathml') && !html.includes('katex-error'));
  return html;
}

// Keep the local-file checkout compact. Compare decoded data, not the
// platform-dependent bytes emitted by different versions of zlib.
const table = JSON.stringify([...keys].sort().map(key => [key, render(key)]));
if (check) {
  const packed = read('math.js').match(/^const packedMath = '([A-Za-z0-9+/=]+)';\n$/);
  assert.ok(packed && gunzipSync(Buffer.from(packed[1], 'base64')).toString() === table,
    'Stale formulas: run node tools/render_math.cjs');
} else {
  const packed = gzipSync(table, { level: 9 }).toString('base64');
  fs.writeFileSync(path.join(assets, 'math.js'), `const packedMath = '${packed}';\n`);
}

// Embedded WOFF2 fonts also work when file: documents have opaque origins.
let fonts = 0;
const css = fs.readFileSync(path.join(dist, 'katex.min.css'), 'utf8').replace(
  /src:url\((fonts\/[\w-]+\.woff2)\)[^}]+/g, (_, file) => {
    fonts++;
    return `src:url(data:font/woff2;base64,${fs.readFileSync(path.join(dist, file)).toString('base64')}) format("woff2")`;
  });
assert.ok(fonts && !/url\((?!data:font\/woff2;)/.test(css));
const license = fs.readFileSync(path.join(dist, '../LICENSE'), 'utf8').trim();
const stylesheet = `/* KaTeX ${katex.version} styles and fonts\n${license}\n*/\n${css.trim()}\n`;
if (check) assert.ok(read('katex.css') === stylesheet, 'Stale KaTeX styles or fonts');
else fs.writeFileSync(path.join(assets, 'katex.css'), stylesheet);
console.log(`${keys.size} formulas, ${fonts} local fonts, KaTeX ${katex.version}`);
