// Stills of the built pages: README images, the per-example figure.png, the launch PNGs and the social card art.
// usage: node tools/shots.mjs [readme|stills|launch|social|all]   (needs Chrome, cwebp, pngquant; run tools/build_site.py first)
// LAUNCH_DIR overrides where the launch PNGs go (default ~/.orca/bots/opensource-manager/launch-images).
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, readFileSync, statSync, writeFileSync, renameSync } from "node:fs";
import { homedir, tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { launch, sleep } from "./cdp.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), ".."), img = join(root, "docs/img");
const site = JSON.parse(readFileSync(join(root, "docs/site.json"), "utf8"));
const tmp = mkdtempSync(join(tmpdir(), "shots-"));
const what = process.argv[2] || "all";
const page = dir => join(root, "docs/demo", dir, "index.html");

// the 1280x720 still: title and rule on the left, the figure on the right
const WIDE = `.top,footer,#app>section:not(:first-of-type):not(#figsec),#figcap,#figsec>h2,#edited{display:none!important}
.page{max-width:none;padding:28px 40px}#app{display:grid;grid-template-columns:480px 1fr;gap:0 40px;align-items:start}
#app>h1{grid-column:1;margin:0 0 12px;font-size:34px}#app>.sub{grid-column:1}
#app>section:first-of-type{display:block;grid-column:1;margin-top:8px;border:0;padding:0}#app>section:first-of-type .side{display:none}
#app>#figsec{display:block;grid-column:2;grid-row:1/span 6;border:0;margin:0;padding:0}.row{display:block}`;
// the square still for the README: title above the figure
const SQUARE = `.top,#app>*:not(h1):not(#figsec),#figcap,#figsec>h2{display:none!important}
.fig .x{display:none}.fig .lab{font-size:22px}.fig .lab .num{font-size:18px}.fig .lay{font-size:19px}
.page{padding:16px 20px}#app>h1{margin:0 0 8px;font-size:26px}#app>#figsec{display:block;border:0;margin:0;padding:0}.row{display:block}`;

const c = await launch({ width: 1280, height: 720 });
async function open(file, width, height, dsf, css = "") {
  await c.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: dsf, mobile: width < 600 });
  await c.send("Page.navigate", { url: pathToFileURL(file).href });
  await sleep(1200);
  if (css) await c.ev(`(() => { const s = document.createElement("style"); s.textContent = ${JSON.stringify(css)}; document.head.appendChild(s); })()`);
  await sleep(200);
}
async function shot(name, clip) {
  const r = await c.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: !!clip, ...(clip ? { clip: { ...clip, scale: 1 } } : {}) });
  const f = join(tmp, `${name}.png`);
  writeFileSync(f, Buffer.from(r.result.data, "base64"));
  return f;
}
const box = sel => c.ev(`(() => { const r = document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return { x: r.left, y: r.top + scrollY, width: r.width, height: r.height }; })()`);
function webp(from, to, q = 82) {
  execFileSync("cwebp", ["-quiet", "-q", String(q), "-m", "6", from, "-o", to]);
  const kb = statSync(to).size / 1000;
  if (kb > 150) throw new Error(`${to} is ${kb} KB, over the 150 KB README limit`);
  console.log(to.replace(root + "/", ""), `${kb.toFixed(0)} KB`);
}
function png(from, to, limit) {
  execFileSync("pngquant", ["--quality", "70-95", "--force", "--output", to, from]);
  const kb = statSync(to).size / 1000;
  if (kb > limit) throw new Error(`${to} is ${kb} KB, over ${limit} KB`);
  console.log(to.replace(/^.*\/(examples|launch-images|docs|tools)/, "$1"), `${kb.toFixed(0)} KB`);
}

if (what === "readme" || what === "all") {
  await open(page("posthog"), 640, 640, 2, SQUARE);
  const b = await box("#figsec");
  webp(await shot("posthog-580", { x: 0, y: 0, width: 640, height: Math.ceil(b.y + b.height + 16) }), join(img, "posthog-580.webp"));
  await open(page("pytorch"), 640, 640, 2, SQUARE);
  const p = await box("#figsec");
  webp(await shot("pytorch-31", { x: 0, y: 0, width: 640, height: Math.ceil(p.y + p.height + 16) }), join(img, "pytorch-31.webp"));
  await open(page("posthog"), 390, 800, 2);
  const m = await box("#mx");
  webp(await shot("posthog-rules", { x: 0, y: m.y - 70, width: 390, height: m.height + 120 }), join(img, "posthog-rules.webp"));
  await c.ev(`document.querySelector('.chord').dispatchEvent(new MouseEvent('click', {bubbles: true}))`);
  await sleep(200);
  const l = await box("#chip");
  webp(await shot("posthog-list", { x: 0, y: l.y - 60, width: 390, height: 520 }), join(img, "posthog-list.webp"));
}
if (what === "stills" || what === "all") {
  for (const p of site) {
    await open(page(p.dir), 1280, 720, 1, WIDE);
    png(await shot(`${p.dir}-figure`), join(root, "examples", p.example, "figure.png"), 150);
  }
}
if (what === "launch" || what === "all") {
  const out = process.env.LAUNCH_DIR || join(homedir(), ".orca/bots/opensource-manager/launch-images");
  mkdirSync(out, { recursive: true });
  for (const d of ["ray", "airflow", "univer", "saleor", "pytorch", "posthog"]) {
    await open(page(d), 1280, 720, 1, WIDE);
    png(await shot(`${d}-launch`), join(out, `${d}-figure-1280x720.png`), 300);
  }
}
if (what === "social" || what === "all") {
  await open(page("posthog"), 700, 640, 1, `.top,#app>*:not(#figsec),#figcap,#figsec>h2{display:none!important}.page{padding:0}#app>#figsec{display:block;border:0;margin:0;padding:0}.row{display:block}`);
  const b = await box("#figsec");
  renameSync(await shot("social-figure", { x: 0, y: 0, width: 700, height: Math.ceil(b.height) }), join(root, "tools/social-posthog.png"));
  console.log("tools/social-posthog.png");
}
c.close();
