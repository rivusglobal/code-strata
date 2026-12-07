// Opens the gallery, the sample and every demo page at 1280 and 390 px; fails on a console error, horizontal scroll,
// a wrong count, or a broken interaction.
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

for (const width of [1280, 390]) {
  const c = await launch({ width, height: 900 });
  const errors = [];
  c.on(m => {
    if (m.method === "Runtime.exceptionThrown") errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    if (m.method === "Runtime.consoleAPICalled" && m.params.type === "error") errors.push(m.params.args.map(a => a.value).join(" "));
    if (m.method === "Log.entryAdded" && m.params.entry.level === "error") errors.push(m.params.entry.text + " " + (m.params.entry.url || ""));
  });
  await c.send("Runtime.enable"); await c.send("Log.enable");
  const pages = [["gallery", "docs/index.html"], ["sample", "docs/sample/index.html"], ...site.map(p => [p.dir, `docs/demo/${p.dir}/index.html`])];
  for (const [name, file] of pages) {
    errors.length = 0;
    await c.send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: width < 600 });
    await c.send("Page.navigate", { url: pathToFileURL(join(root, file)).href });
    await sleep(900);
    const sw = await c.ev("document.documentElement.scrollWidth");
    const shown = name === "gallery" ? await c.ev("document.querySelectorAll('tbody tr').length") : await c.ev("+document.getElementById('f-brk').textContent.replace(/,/g,'')");
    const h1 = await c.ev("document.querySelector('h1').textContent");
    const want = name === "gallery" ? site.length : name === "sample" ? 14 : (expected[name] ?? recorded[name]);
    const problems = [];
    if (sw > width) problems.push(`horizontal scroll ${sw}>${width}`);
    if (shown !== want) problems.push(`count ${shown} != ${want}`);
    if (errors.length) problems.push(`console: ${errors.join(" | ")}`);
    if (name !== "gallery" && !h1.includes(String(shown))) problems.push(`h1 lacks count: ${h1}`);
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
        document.getElementById('zreset').click(); await s(80); out.reset = vb() === whole;
        return out; })()`);
      if (probe.rows10 !== Math.min(10, shown)) problems.push(`list starts with ${probe.rows10} rows`);
      if (!probe.chip) problems.push("arc click did not filter");
      if (probe.none !== 0) problems.push("filter box ignored");
      if (probe.after !== Math.min(shown, 200)) problems.push(`show all gave ${probe.after}`);
      if (!probe.zoomed || !probe.reset) problems.push("zoom or reset did nothing");
      if (!probe.pinned || !probe.cleared) problems.push("selection did not pin or clear with Esc");
    }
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
