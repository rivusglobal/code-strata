// README images: phone-sized crops (390 CSS px at 2x, so text stays legible) of the real PostHog and PyTorch pages, plus the try-it GIF.
// usage: PYTHON=python3.13 node tools/shots.mjs   (writes docs/img; needs Python 3.11+, node >= 22, Chrome, cwebp, ffmpeg)
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { launch, sleep } from "./cdp.mjs";

const root = resolve(dirname(fileURLToPath(import.meta.url)), ".."), img = join(root, "docs/img");
const tmp = mkdtempSync(join(tmpdir(), "shots-"));
const run = args => execFileSync(process.env.PYTHON || "python3", ["-m", "code_strata", ...args], { cwd: root, encoding: "utf8" });
const buildArgs = p => ["build", ".", "--config", `examples/${p}/layers.json`, "--modules", `examples/${p}/modules.json`];
const logs = {};
for (const p of ["posthog", "pytorch"]) logs[p] = run([...buildArgs(p), "--out", join(tmp, `${p}.html`)]);

const c = await launch({ width: 390, height: 390 });
async function open(file, width, height) {
  await c.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 2, mobile: false });
  await c.send("Page.navigate", { url: pathToFileURL(file).href });
  await sleep(1500);
}
async function png(name) {
  const r = await c.send("Page.captureScreenshot", { format: "png" });
  const f = join(tmp, `${name}.png`);
  writeFileSync(f, Buffer.from(r.result.data, "base64"));
  return f;
}
function webp(from, name) {
  const to = join(img, `${name}.webp`);
  execFileSync("cwebp", ["-quiet", "-q", "82", "-m", "6", "-sharp_yuv", from, "-o", to]);
  console.log(name, statSync(to).size);
}
// run js inside one tab of the built page, with that tab filling the window
const inTab = (tab, js) => c.ev(`(() => {
  const f = document.getElementById("${tab}");
  f.classList.add("on"); f.style.cssText = "position:fixed;inset:0;width:100%;height:100%;z-index:9";
  return f.contentWindow.eval(${JSON.stringify(js)});
})()`);
const style = css => `document.head.insertAdjacentHTML("beforeend", ${JSON.stringify(`<style>${css}</style>`)});`;

// the rings view: same drawing as the page, with the layer names enlarged and the per-dot labels left out
async function rings(project, title, caption, name) {
  await open(join(tmp, `${project}.html`), 390, 390);
  await inTab("rings", style(`.dock,.hint,.row,.key,aside{display:none!important}.hud{left:18px!important;top:14px!important;width:354px!important}
    h1{font-size:22px!important;color:var(--ink)!important;margin:0!important}.big{font-size:72px!important;line-height:1!important}.sub{font-size:17px!important;line-height:1.3!important;margin:2px 0!important;color:var(--ink)!important}`) + `
    document.querySelector("h1").textContent = ${JSON.stringify(title)};
    document.getElementById("sub").textContent = ${JSON.stringify(caption)};
    const set = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, "font").set;
    Object.defineProperty(ctx, "font", { set(v) { set.call(ctx, v.includes("Instrument") ? v.replace("12px", "17px") : v); } });
    const text = ctx.fillText.bind(ctx);
    ctx.fillText = (s, x, y) => { if (ORDER.includes(s)) text(s, Math.min(x, W - ctx.measureText(s).width - 8), y); };
    spin = false; yaw = .5; pitch = .3; CX = W * .41; CY = H * .7; k = Math.min(W * .3, H * .5 / ((ORDER.length - 1) * sepK + .6)) / RMAX;`);
  await sleep(4500);
  webp(await png(name), name);
}
await rings("posthog", "PostHog", "imports go from core into product internals, around the facade", "posthog-580");
await rings("pytorch", "PyTorch torch._inductor", "imports go from the runtime back into the compiler", "pytorch-31");

// the first step of "Trace breaks": the page's own panel naming one break and its import lines
await open(join(tmp, "posthog.html"), 390, 400);
await inTab("rings", style(`.hud,.dock,.hint,#banner,aside h3:last-child{display:none!important}
  aside{inset:0!important;width:auto!important;max-height:none!important;border:0!important;padding:18px!important;background:var(--bg)!important}
  aside h3{font-size:16px!important;margin:0 0 12px!important}aside h2{font-size:22px!important}aside h2+div,aside p{font-size:17px!important}aside li{font-size:14px!important;padding:5px 0!important}aside li:nth-child(n+3){display:none}`) + `
  startTrace(); clearInterval(traceT);`);
await sleep(600);
webp(await png("posthog-trace"), "posthog-trace");

// the rules matrix, on PostHog's four layers
await open(join(tmp, "posthog.html"), 390, 400);
await inTab("rings", style(`.hud,.dock,.hint,aside{display:none!important}#rules .box{width:100vw!important;max-height:none!important;height:100%;border:0!important;padding:18px 12px!important;box-sizing:border-box}
  #rules p,#rules textarea,#rules .acts,#rules .msg{display:none!important}#rules h2{font-size:22px!important;margin-bottom:10px!important}
  #rules th{font-size:13px!important;padding:6px 3px!important}#rules td button{font:600 14px var(--mono)!important;padding:16px 0!important;white-space:nowrap}#rules .tot{font-size:17px!important}`) + `
  document.getElementById("rulesBtn").click();`);
await sleep(900);
webp(await png("posthog-rules"), "posthog-rules");

// try-it: the real build command and its real output on the checked-in PyTorch graph, then the picture it produces
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const shown = logs.pytorch.split("\n").slice(0, 3).join("\n").replace(/-> \/.*$/m, "-> strata.html").replace(/ {2}\(x\d+ between.*$/gm, "").replace("e.g. ", "e.g.\n  ").replace(" -> torch._inductor.cache_key", "\n  -> torch._inductor.cache_key");
const cmd = "$ cd code-strata\n$ python3 -m code_strata build . \\\n  --config examples/pytorch/layers.json \\\n  --modules examples/pytorch/modules.json";
const frames = [];
for (const [i, out] of ["", shown].entries()) {
  const f = join(tmp, `term${i}.html`);
  writeFileSync(f, `<meta charset="utf-8"><body style="margin:0;padding:18px 14px;background:#0C0D0F;color:#E9E9E6;font:14px/1.6 Menlo,monospace;white-space:pre-wrap;overflow-wrap:anywhere">${esc(cmd)}\n\n${esc(out).replace(/31 break the rules/, '<b style="color:#FF6B6B">31 break the rules</b>')}`);
  await open(f, 390, 390);
  frames.push(await png(`term${i}`));
}
c.close();
const last = join(tmp, "last.png");
execFileSync("ffmpeg", ["-loglevel", "error", "-y", "-i", join(tmp, "pytorch-31.png"), last]);
const list = join(tmp, "list.txt");
writeFileSync(list, [[frames[0], 2], [frames[1], 5], [last, 5], [last, 0.1]].map(([f, d]) => `file '${f}'\nduration ${d}`).join("\n"));
execFileSync("ffmpeg", ["-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", list,
  "-vf", "scale=600:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none", "-fps_mode", "vfr", join(img, "try-pytorch.gif")]);
console.log("try-pytorch.gif", statSync(join(img, "try-pytorch.gif")).size);
rmSync(tmp, { recursive: true, force: true });
