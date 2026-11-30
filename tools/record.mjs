// Scripted tour of a built page -> numbered JPEG frames at a fixed fps (then encode with tools/encode.sh).
// usage: node tools/record.mjs page.html frames_dir [fps] [story.mjs]   (default story: the sample tour)
import { mkdirSync, writeFileSync, rmSync } from "node:fs";
import { resolve, join } from "node:path";
import { launch, sleep } from "./cdp.mjs";

const page = resolve(process.argv[2]), dir = resolve(process.argv[3]), FPS = Number(process.argv[4] || 20);
rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
const c = await launch({ width: 1280, height: 720 });
await c.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: "dark" }] });
const frames = [];
c.on(async d => {
  if (d.method !== "Page.screencastFrame") return;
  frames.push({ t: d.params.metadata.timestamp, data: d.params.data });
  c.send("Page.screencastFrameAck", { sessionId: d.params.sessionId });
});
await c.send("Page.navigate", { url: "file://" + page });
await sleep(1200);
await c.ev(`(() => {
  const mk = (id, css) => { const d = document.createElement("div"); d.id = id; d.style.cssText = css; document.body.appendChild(d); return d; };
  const cap = mk("cap", "position:fixed;left:20px;bottom:46px;z-index:99;padding:9px 16px;border-radius:5px;font:600 19px 'Instrument Sans',system-ui,sans-serif;color:#E8ECEF;background:#0B1015;border:1px solid rgba(255,255,255,.22);opacity:0;transition:opacity .35s;white-space:nowrap;pointer-events:none");
  mk("cur", "position:fixed;z-index:100;left:-40px;top:-40px;width:20px;height:26px;background:url(data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20width=%2720%27%20height=%2726%27%3E%3Cpath%20d=%27M2%201v20l5-5%204%209%203-1.5-4-8.5h7z%27%20fill=%27white%27%20stroke=%27black%27%20stroke-width=%271.4%27%20stroke-linejoin=%27round%27/%3E%3C/svg%3E) no-repeat;pointer-events:none;transform-origin:2px 1px;transition:transform .12s");
  mk("fade", "position:fixed;inset:0;z-index:200;background:#05070A;opacity:1;transition:opacity .9s;pointer-events:none");
  window.say = t => { cap.style.opacity = 0; setTimeout(() => { cap.textContent = t; cap.style.opacity = t ? 1 : 0; }, t ? 300 : 0); };
})()`);
// start the screencast before the fade lifts so the loop starts from a dark frame
await c.send("Page.startScreencast", { format: "jpeg", quality: 90, everyNthFrame: 1 });
const say = t => c.ev(`say(${JSON.stringify(t)})`);
const fade = o => c.ev(`document.getElementById("fade").style.opacity = ${o}`);
let cx = 640, cy = 360;
const mouse = (type, x, y, extra = {}) => c.send("Input.dispatchMouseEvent", { type, x, y, button: "left", buttons: type === "mouseReleased" ? 0 : 1, clickCount: 1, ...extra });
const cur = (x, y) => c.ev(`(() => { const e = document.getElementById("cur"); e.style.left = ${x} + "px"; e.style.top = ${y} + "px"; })()`);
const ease = u => (u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
async function move(x, y, ms, down = false) {
  const x0 = cx, y0 = cy, t0 = Date.now();
  for (;;) {
    const u = Math.min(1, (Date.now() - t0) / ms), e = ease(u), px = x0 + (x - x0) * e, py = y0 + (y - y0) * e;
    await mouse("mouseMoved", px, py, { buttons: down ? 1 : 0 }); await cur(px, py);
    if (u >= 1) break; await sleep(8);
  }
  cx = x; cy = y;
}
const press = async () => { await c.ev(`document.getElementById("cur").style.transform = "scale(.7)"`); await mouse("mousePressed", cx, cy); };
const release = async () => { await mouse("mouseReleased", cx, cy); await c.ev(`document.getElementById("cur").style.transform = ""`); };
const click = async () => { await press(); await sleep(90); await release(); };
const where = async (frame, sel) => { const r = JSON.parse(await c.ev(`(() => { const f = document.getElementById(${JSON.stringify(frame)}), o = f.getBoundingClientRect(), e = f.contentDocument.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return JSON.stringify([o.left + e.left + e.width / 2, o.top + e.top + e.height / 2]); })()`)); return r; };
const go = async (frame, sel, ms = 700) => { const [x, y] = await where(frame, sel); await move(x, y, ms); return [x, y]; };

const node = async id => JSON.parse(await c.ev(`(() => { const f = document.getElementById("rings"), o = f.getBoundingClientRect(), n = f.contentWindow.eval('byId["${id}"]'); return JSON.stringify([o.left + n.sx, o.top + n.sy]); })()`));
const story = process.argv[5]
  ? (await import(resolve(process.argv[5]))).default
  : async () => {
  await fade(0); await sleep(500);
  await say("14 imports run against the layer rules.");
  await sleep(2800); await say("");
  await move(760, 430, 700); await press(); await move(940, 455, 1500, true); await release();
  await sleep(400);
  await say("One module in the top layer is imported from five lower layers.");
  const [nx, ny] = await node("crumb.backoffice -> edge"); await move(nx, ny, 1100); await click(); await sleep(2400);
  await say(""); await click();
  await go("rings", "#trace", 700); await click(); await sleep(3300); await click();
  await go("rings", "#trace", 10);
  await move(124, 24, 700); await click(); await sleep(1700);
  await say("Allow those pairs and the count falls.");
  await go("layers", "#rulesBtn", 700); await click(); await sleep(700);
  await go("layers", '#rTbl button[data-a=workflows][data-b=edge]', 700); await click(); await sleep(900);
  await go("layers", '#rTbl button[data-a=services][data-b=edge]', 450); await click(); await sleep(1100);
  await go("layers", '#rTbl button[data-a=domain][data-b=edge]', 450); await click(); await sleep(1500);
  await say("code-strata");
  await sleep(1200);
  await say("");
  };
await story({ c, say, fade, move, press, release, click, go, where, node, sleep });
await fade(1); await sleep(1000);
await c.send("Page.stopScreencast");
c.close();

const t0 = frames[0].t, tEnd = frames[frames.length - 1].t, n = Math.floor((tEnd - t0) * FPS);
let j = 0;
for (let i = 0; i < n; i++) {
  while (j + 1 < frames.length && frames[j + 1].t <= t0 + i / FPS) j++;
  writeFileSync(join(dir, `f${String(i).padStart(4, "0")}.jpg`), Buffer.from(frames[j].data, "base64"));
}
console.log(`${frames.length} raw frames -> ${n} frames at ${FPS} fps (${(n / FPS).toFixed(1)}s)`);
