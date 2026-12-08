// Opens the gallery, the sample, a CLI-built page and every demo page at 1280x800, 1440x900, 1920x1080 and 390x844; fails on a console error, horizontal scroll,
// a wrong count, a figure below the first screen,
// a first screen that hides the next section, or a broken interaction.
// usage: node tools/check_pages.mjs        (needs Chrome; counts come from docs/real-project-candidates.md, else from the "expected" field in docs/site.json)
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { launch, sleep } from "./cdp.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const site = JSON.parse(readFileSync(join(root, "docs/site.json"), "utf8"));
const doc = readFileSync(join(root, "docs/real-project-candidates.md"), "utf8");
const expected = {};
for (const line of doc.split("\n")) {
  const m = line.match(/\*\*(\d+)\*\*.*kept: \[examples\/([a-z-]+)\]/);
  if (m) expected[m[2]] = +m[1];
}
const recorded = Object.fromEntries(site.map(p => [p.dir, p.expected]));
let failed = 0;
const rows = [];

for (const [width, height] of [[1280, 800], [1440, 900], [1920, 1080], [390, 844]]) {
  const c = await launch({ width, height });
  const errors = [];
  c.on(m => {
    if (m.method === "Runtime.exceptionThrown") errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    if (m.method === "Runtime.consoleAPICalled" && m.params.type === "error") errors.push(m.params.args.map(a => a.value).join(" "));
    if (m.method === "Log.entryAdded" && m.params.entry.level === "error") errors.push(m.params.entry.text + " " + (m.params.entry.url || ""));
  });
  await c.send("Runtime.enable"); await c.send("Log.enable");
  const pages = [["gallery", "docs/index.html"], ["sample", "docs/sample/index.html"], ["cli", "examples/posthog/strata.html"], ...site.map(p => [p.dir, `docs/demo/${p.dir}/index.html`])];
  for (const [name, file] of pages) {
    errors.length = 0;
    await c.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: width < 600 });
    await c.send("Page.navigate", { url: pathToFileURL(join(root, file)).href });
    await sleep(900);
    const sw = await c.ev("document.documentElement.scrollWidth");
    const shown = name === "gallery" ? await c.ev("document.querySelectorAll('tbody tr').length") : await c.ev("+document.getElementById('f-brk').textContent.replace(/,/g,'')");
    const h1 = await c.ev("document.querySelector('h1').textContent");
    const want = name === "gallery" ? site.length : name === "sample" ? 14 : name === "cli" ? expected.posthog ?? recorded.posthog : (expected[name] ?? recorded[name]);
    const problems = [];
    if (sw > width) problems.push(`horizontal scroll ${sw}>${width}`);
    if (shown !== want) problems.push(`count ${shown} != ${want}`);
    if (errors.length) problems.push(`console: ${errors.join(" | ")}`);
    const isMap = site.some(p => p.dir === name && p.tag === "map");
    if (name !== "gallery" && !isMap && !h1.includes(String(shown))) problems.push(`h1 lacks count: ${h1}`);
    if (isMap) {
      const judged = await c.ev(`(document.body.innerText.match(/\\bbreaks?\\b|\\bbreaking\\b|forbidden|violat|✕/i) || [""])[0]`);
      const red = await c.ev(`[...document.querySelectorAll('body *')].some(e => ['color','stroke','fill','backgroundColor'].some(k => getComputedStyle(e)[k] === 'rgb(180, 35, 24)'))`);
      if (!h1.endsWith("how its parts import each other")) problems.push(`map h1: ${h1}`);
      if (judged || red) problems.push(`map page reads as a judgement: ${judged || "red"}`);
    }
    if (name !== "gallery" && name !== "sample" && shown > 0) {
      const probe = await c.ev(`(async () => {
        const s = x => new Promise(r => setTimeout(r, x));
        const out = {}; const total = +document.getElementById('f-brk').textContent.replace(/,/g,'');
        out.rows10 = document.querySelectorAll('#imps div').length;
        const arc = document.querySelector('.arc'); arc.dispatchEvent(new MouseEvent('click', {bubbles: true})); await s(50);
        out.chip = !document.getElementById('chip').hidden; out.filtered = document.getElementById('count').textContent;
        document.getElementById('clear').click(); await s(50);
        const q = document.getElementById('q'); q.value = 'zzzz-no-such-module'; q.dispatchEvent(new Event('input')); await s(50);
        out.none = document.querySelectorAll('#imps div').length; q.value = ''; q.dispatchEvent(new Event('input')); await s(50);
        const more = document.getElementById('more'); if (!more.hidden) { more.click(); await s(50); }
        out.after = document.querySelectorAll('#imps div').length; out.total = total;
        const fig = document.getElementById('fig'), vb = () => fig.getAttribute('viewBox'), whole = vb();
        document.getElementById('zin').click(); await s(80); out.zoomed = vb() !== whole;
        arc.dispatchEvent(new MouseEvent('click', {bubbles: true})); await s(50); out.pinned = !!document.getElementById('unpin');
        document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'})); await s(50); out.cleared = !document.getElementById('unpin');
        document.getElementById('zreset').click(); await s(80); out.reset = vb().split(' ').every((v, i) => Math.abs(v - whole.split(' ')[i]) < 0.01); // float noise
        return out; })()`);
      if (probe.rows10 !== Math.min(10, shown)) problems.push(`list starts with ${probe.rows10} rows`);
      if (!probe.chip) problems.push("arc click did not filter");
      if (probe.none !== 0) problems.push("filter box ignored");
      if (probe.after !== Math.min(shown, 200)) problems.push(`show all gave ${probe.after}`);
      if (!probe.zoomed || !probe.reset) problems.push("zoom or reset did nothing");
      if (!probe.pinned || !probe.cleared) problems.push("selection did not pin or clear with Esc");
    }
    const first = await c.ev(`(() => { const r = document.querySelector(${name === "gallery" ? "'.shots img'" : "'#fig'"}).getBoundingClientRect(); return { bottom: r.bottom, width: r.width }; })()`);
    if (first.bottom > height) problems.push(`first figure ends at ${first.bottom}, below the first screen`);
    if (name !== "gallery" && first.width < width - 40) problems.push(`figure is ${first.width} wide`);
    if (name === "gallery") {
      const cut = await c.ev("[...document.querySelectorAll('.shot')].some(a => { const r = a.getBoundingClientRect(); return r.top < innerHeight && r.bottom > innerHeight; })");
      if (!cut) problems.push("nothing is cut by the first screen, so it can look like the whole page");
      const broken = await c.ev(`(async () => { const all = [...document.querySelectorAll('.shots img')]; all.forEach(i => i.loading = 'eager'); await Promise.all(all.map(i => i.decode().catch(() => {}))); return all.filter(i => !i.naturalWidth).length + Math.abs(all.length - ${site.length}); })()`);
      if (broken) problems.push(`${broken} gallery figures missing`);
    } else {
      const next = await c.ev(`(() => {
        scrollTo(0, 0);
        const box = s => document.querySelector(s).getBoundingClientRect(), cue = document.getElementById('cue');
        return { hero: box('.hero').bottom, h2: box('#below h2').bottom, text: box('#below h2 + div').top, hidden: cue.hidden, cueEnd: cue.getBoundingClientRect().bottom, href: cue.getAttribute('href'), tab: cue.tabIndex, early: !!(cue.compareDocumentPosition(document.getElementById('figbox')) & 4) }; })()`);
      if (!next.hidden) {
        if (next.hero > height * .82) problems.push(`first screen ends at ${next.hero}, over 80% of ${height}`);
        if (next.h2 > height || next.text + 55 > height) problems.push(`next section not visible: heading ends ${next.h2}, text starts ${next.text}`);
        if (next.cueEnd > next.hero + 1 || next.href !== '#below' || next.tab !== 0 || !next.early) problems.push("scroll cue missing, outside the first screen or not a link");
        const at = await c.ev("(async () => { document.getElementById('cue').click(); await new Promise(r => setTimeout(r, 100)); const t = document.getElementById('below').getBoundingClientRect().top; history.replaceState(null, '', location.pathname); scrollTo(0, 0); return t; })()");
        if (Math.abs(at - 8) > 2) problems.push(`scroll cue left the next section at ${at}`);
      }
      const full = await c.ev(`(async () => {
        const s = () => new Promise(r => setTimeout(r, 200));
        const $ = id => document.getElementById(id), box = $('figbox'), btn = $('zfull');
        if (box.hidden) return [];
        const esc = () => document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'}));
        const wheel = () => { const e = new WheelEvent('wheel', {deltaY: -100, cancelable: true, bubbles: true}); $('fig').dispatchEvent(e); return e.defaultPrevented; };
        const covers = () => { const r = box.getBoundingClientRect(); return r.top === 0 && r.left === 0 && r.width === innerWidth && r.height === innerHeight; };
        const bad = [];
        if (wheel()) bad.push('plain wheel blocks page scroll');
        for (const native of [true, false]) { // with requestFullscreen (headless Chrome may refuse it), then without (iPhone Safari)
          if (!native) box.requestFullscreen = undefined;
          document.querySelector('.arc').dispatchEvent(new MouseEvent('click', {bubbles: true}));
          btn.focus(); btn.click(); await s();
          if (!covers() || btn.textContent !== 'Exit full screen') bad.push('did not enter full screen');
          if (!wheel()) bad.push('wheel does not zoom in full screen');
          $('zreset').click(); await s();
          esc(); await s();
          if (covers() || document.fullscreenElement || document.querySelector('[inert]')) bad.push('Esc did not leave full screen');
          if (!$('unpin')) bad.push('the same Esc cleared the selection');
          btn.click(); await s(); btn.click(); await s();
          if (covers()) bad.push('button did not leave full screen');
          esc(); await s();
          if ($('unpin')) bad.push('second Esc did not clear');
        }
        return bad; })()`);
      if (full.length) problems.push(full.join(", "));
    }
    const own = await c.ev(`(async () => {
      const s = () => new Promise(r => setTimeout(r, 100)), btn = document.querySelector('.own-btn');
      if (!btn) return { has: false };
      scrollTo(0, 0);
      const r = btn.getBoundingClientRect(), pop = document.getElementById('own'), bad = [], got = [];
      if (r.bottom > innerHeight || r.right > innerWidth) bad.push('button is off the first screen');
      btn.click(); await s();
      if (!pop.matches(':popover-open')) bad.push('button did not open the block');
      const box = pop.getBoundingClientRect();
      if (box.left < 0 || box.right > innerWidth || pop.scrollWidth > pop.clientWidth) bad.push('block does not fit');
      Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => got.push(t) } });
      for (const b of pop.querySelectorAll('.line button')) { b.click(); await s(); if (b.textContent !== 'Copied') bad.push('copy button did not say Copied'); }
      const want = [...pop.querySelectorAll('.line code')].map(e => e.textContent);
      if (got.length !== 3 || got.join() !== want.join()) bad.push('copy gave ' + JSON.stringify(got));
      pop.hidePopover();
      return { has: true, bad };
    })()`);
    if (own.has !== (name !== "cli")) problems.push(`check-your-own-repo block ${own.has ? "on a CLI page" : "missing"}`);
    if (own.bad?.length) problems.push(own.bad.join(", "));
    const shownHidden = () => c.ev("[...document.querySelectorAll('[hidden]')].filter(e => getComputedStyle(e).display !== 'none').map(e => e.id || e.tagName)");
    const leaked = await shownHidden();
    if (name !== "gallery" && !isMap) {
      const rules = await c.ev(`(async () => {
        const s = () => new Promise(r => setTimeout(r, 100)), $ = id => document.getElementById(id), got = [], bad = [];
        const seen = () => getComputedStyle($('copy')).display !== 'none';
        Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => got.push(t) } });
        if (seen()) bad.push('copy rules shows before editing');
        $('edit').click(); await s();
        if (!seen()) bad.push('copy rules missing while editing');
        $('copy').click(); await s();
        if (got.length !== 1 || got[0] !== $('rjson').value || !Object.keys(JSON.parse(got[0] || '{}')).length) bad.push('copy rules gave ' + JSON.stringify(got));
        $('edit').click(); await s();
        if (seen()) bad.push('copy rules shows after editing');
        return bad; })()`);
      if (rules.length) problems.push(rules.join(", "));
    }
    leaked.push(...await shownHidden());
    if (leaked.length) problems.push(`hidden but displayed: ${[...new Set(leaked)].join(", ")}`);
    if (name !== "gallery") {
      const bad = await c.ev(`(() => {
        const fig = document.getElementById('fig'), f = fig.getBoundingClientRect();
        const t = [...fig.querySelectorAll('text')].map(e => [e.textContent, e.getBBox(), e.getBoundingClientRect()]);
        const hit = (a, b) => a.x < b.x + b.width && b.x < a.x + a.width && a.y < b.y + b.height && b.y < a.y + a.height;
        return t.filter(([, a, r], i) => r.left < f.left - 1 || r.right > f.right + 1 || r.top < f.top - 1 || r.bottom > f.bottom + 1 || t.some(([, b], j) => j > i && hit(a, b))).map(x => x[0]); })()`);
      if (bad.length) problems.push(`figure names clipped or overlapping: ${bad.join(", ")}`);
    }
    if (problems.length) failed++;
    rows.push(`${width}  ${name.padEnd(15)} ${String(shown).padStart(4)}  ${problems.length ? "FAIL " + problems.join("; ") : "ok"}`);
  }
  c.close();
}
console.log(rows.join("\n"));
if (failed) { console.log(`${failed} page checks failed`); process.exit(1); }
console.log("all page checks passed");
