// Turns the rendered site into one layered SVG per frame, for import into Figma.
// Needs design/ served on port 3200. Usage: node export.mjs
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

const HERE = import.meta.dirname;
const work = mkdtempSync(path.join(tmpdir(), 'svg-'));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${work}`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const port = await new Promise(resolve => chrome.stderr.on('data', d => { const m = /ws:\/\/127\.0\.0\.1:(\d+)\//.exec(d); if (m) resolve(m[1]); }));
const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let seq = 0; const waiting = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m); waiting.delete(m.id); });
const cdp = (method, params = {}) => new Promise(resolve => { const id = ++seq; waiting.set(id, m => resolve(m.result)); ws.send(JSON.stringify({ id, method, params })); });
const js = async expression => { const r = await cdp('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception.description); return r.result.value; };

const art = Object.fromEntries(['hero', 'morning-tide', 'quiet-harbor', 'high-meadow'].map(n => [n, readFileSync(path.join(HERE, `../design/art/${n}.svg`), 'utf8')]));

// Runs inside the page.
function toSvg(art, frame) {
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const n = v => Math.round(v * 100) / 100;
  const paint = (value, attr) => {
    const m = value.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const [r, g, b, a = 1] = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    if (!a) return null;
    return `${attr}="#${[r, g, b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('')}"` + (a < 1 ? ` ${attr}-opacity="${n(a)}"` : '');
  };
  const text = (str, x, y, cs, extra = '') => {
    const family = cs.fontFamily.split(',')[0].replace(/"/g, '');
    const spacing = parseFloat(cs.letterSpacing) || 0;
    const t = cs.textTransform === 'uppercase' ? str.toUpperCase() : str;
    return `<text x="${n(x)}" y="${n(y)}" font-family="${family}" font-size="${parseFloat(cs.fontSize)}" font-weight="${cs.fontWeight}" ${spacing ? `letter-spacing="${n(spacing)}"` : ''} ${paint(cs.color, 'fill') || ''} ${extra}>${esc(t)}</text>`;
  };
  const baseline = (rect, cs) => rect.top + rect.height / 2 + parseFloat(cs.fontSize) * 0.35 + scrollY;
  const lines = (node, cs) => {
    const out = [], range = document.createRange();
    let line = null;
    for (const m of node.textContent.matchAll(/\S+\s*/g)) {
      range.setStart(node, m.index); range.setEnd(node, m.index + m[0].trimEnd().length);
      const r = range.getBoundingClientRect();
      if (line && Math.abs(r.top - line.top) < 3) line.text += m[0];
      else { line = { text: m[0], left: r.left, top: r.top, height: r.height }; out.push(line); }
    }
    return out.map(l => text(l.text.trim(), l.left, baseline(l, cs), cs)).join('');
  };
  const name = el => el.id || [...el.classList].join(' ') || el.tagName.toLowerCase();
  let ids = 0;
  const walk = el => {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.opacity === '0' || ['SCRIPT', 'OUTPUT'].includes(el.tagName)) return '';
    const x = r.left, y = r.top + scrollY, w = r.width, h = r.height;
    if (el.tagName === 'IMG') {
      const svg = art[el.getAttribute('src').split('/').pop().replace('.svg', '')];
      const [, vw, vh] = svg.match(/viewBox="0 0 (\d+) (\d+)"/).map(Number);
      return `<g id="art ${++ids}" transform="translate(${n(x)} ${n(y)}) scale(${n(w / vw)} ${n(h / vh)})">${svg.replace(/^[^>]*>/, '').replace(/<\/svg>\s*$/, '')}</g>`;
    }
    let out = '';
    const fill = paint(cs.backgroundColor, 'fill');
    const bw = parseFloat(cs.borderTopWidth) || 0, stroke = bw && paint(cs.borderTopColor, 'stroke');
    const radius = Math.min(parseFloat(cs.borderTopLeftRadius) || 0, w / 2, h / 2);
    const boxed = stroke && parseFloat(cs.borderLeftWidth) > 0;
    if (w && h && el !== document.body && (fill || boxed))
      out += `<rect x="${n(x + (boxed ? bw / 2 : 0))}" y="${n(y + (boxed ? bw / 2 : 0))}" width="${n(w - (boxed ? bw : 0))}" height="${n(h - (boxed ? bw : 0))}" rx="${n(radius)}" ${fill || 'fill="none"'} ${boxed ? `${stroke} stroke-width="${bw}"` : ''}/>`;
    if (stroke && !boxed) out += `<rect x="${n(x)}" y="${n(y)}" width="${n(w)}" height="${bw}" ${stroke.replace(/stroke/g, 'fill')}/>`;
    const bottom = parseFloat(cs.borderBottomWidth) || 0;
    if (bottom && !boxed && !stroke && paint(cs.borderBottomColor, 'fill')) out += `<rect x="${n(x)}" y="${n(y + h - bottom)}" width="${n(w)}" height="${bottom}" ${paint(cs.borderBottomColor, 'fill')}/>`;
    if (el.tagName === 'INPUT' && el.type === 'email') out += text(el.placeholder, x + 24, y + h / 2 + 6, cs, 'fill-opacity="0.5"');
    // generated content: step numbers and the FAQ plus/minus
    if (el.matches('.steps li')) { const b = getComputedStyle(el, '::before'); out += text('0' + ([...el.parentElement.children].indexOf(el) + 1), x, y + 60, b); }
    if (el.tagName === 'SUMMARY') out += text(el.parentElement.open ? '−' : '+', x + w - 16, y + 21, getComputedStyle(el, '::after'));
    for (const child of el.childNodes) {
      if (child.nodeType === 3 && child.textContent.trim()) out += lines(child, cs);
      else if (child.nodeType === 1 && !(el.tagName === 'DETAILS' && !el.open && child.tagName !== 'SUMMARY')) out += walk(child);
    }
    const group = el.matches('.nav, section, footer, .hero, .intro, .card, .plan, .cta, .signup, .btn, .steps li, details, .head, .chips label, .facts li, .logo');
    return group && out ? `<g id="${esc(name(el))} ${++ids}">${out}</g>` : out;
  };
  const W = innerWidth, H = Math.ceil(document.documentElement.scrollHeight);
  return { W, H, svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><g id="${frame}"><rect width="${W}" height="${H}" ${paint(getComputedStyle(document.body).backgroundColor, 'fill')}/>${[...document.body.children].map(walk).join('')}</g></svg>` };
}

await cdp('Page.enable');
for (const [file, label] of [['index', 'Home'], ['subscribe', 'Subscribe']]) {
  for (const [width, kind] of [[1280, 'Desktop'], [375, 'Mobile']]) {
    await cdp('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: false });
    await cdp('Page.navigate', { url: `http://127.0.0.1:3200/${file}.html` });
    await sleep(1000);
    await js(`document.fonts.ready.then(() => { document.querySelector('.nav').style.position = 'static'; })`);
    await sleep(800);
    const { W, H, svg } = await js(`(${toSvg})(${JSON.stringify(art)}, ${JSON.stringify(`${label} - ${kind}`)})`);
    writeFileSync(path.join(HERE, `${label.toLowerCase()}-${kind.toLowerCase()}.svg`), svg);
    console.log(`${label} ${kind} ${W}x${H} ${(svg.length / 1024).toFixed(0)} KB`);
  }
}
ws.close(); chrome.kill(); await sleep(800);
rmSync(work, { recursive: true, force: true, maxRetries: 3 });
