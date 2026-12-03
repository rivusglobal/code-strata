// Clicks through a built page, checks it behaves, and writes stills (dark + light) to the output dir.
// usage: node tools/capture.mjs docs/sample/index.html docs/img      (needs Chrome; CHROME=/path to override)
import { writeFileSync, mkdirSync } from "node:fs";
import { resolve, join } from "node:path";
import { launch, sleep } from "./cdp.mjs";

const page = resolve(process.argv[2]), out = resolve(process.argv[3]);
mkdirSync(out, { recursive: true });
const checks = [];
const check = (what, ok, got) => { checks.push(ok); console.log(ok ? "ok  " : "FAIL", what, got ?? ""); };

async function session(theme, width = 1280, height = 720) {
  const c = await launch({ width, height });
  const errors = [];
  c.on(d => { if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); });
  await c.send("Runtime.enable");
  await c.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: theme }] });
  await c.send("Page.navigate", { url: "file://" + page });
  await sleep(5200);
  const f = id => `document.getElementById("${id}").contentDocument`;
  const shot = async name => { const r = await c.send("Page.captureScreenshot", { format: "png" }); writeFileSync(join(out, name), Buffer.from(r.result.data, "base64")); console.log("shot", name); };
  return { c, f, shot, errors };
}

for (const theme of ["dark", "light"]) {
  const { c, f, shot, errors } = await session(theme);
  const rings = f("rings"), layers = f("layers");
  await c.ev(`${rings}.getElementById("spin").click()`);
  check(`[${theme}] rings tab is open first`, await c.ev(`document.getElementById("rings").classList.contains("on")`));
  const viol = await c.ev(`${rings}.getElementById("viol").textContent`);
  check(`[${theme}] rings shows the break count`, Number(viol) > 0, viol);
  check(`[${theme}] theme applied`, (await c.ev(`${rings}.documentElement.dataset.theme`)) === theme);
  await shot(`hero-${theme}.png`);
  if (theme === "dark") {
    await c.ev(`${rings}.getElementById("trace").click()`); await sleep(900);
    check("trace breaks names an offending import", /BREAK 1\/\d+/.test(await c.ev(`${rings}.getElementById("banner").textContent`)));
    await shot("trace-dark.png"); await c.ev(`${rings}.getElementById("trace").click()`);
    await c.ev(`${rings}.getElementById("rulesBtn").click()`); await sleep(300);
    const before = Number(await c.ev(`${rings}.getElementById("viol").textContent`));
    await shot("rules-dark.png");
    await c.ev(`${rings}.querySelector('#rTbl button[data-a=edge][data-b=adapters]').click()`); await sleep(1100);
    const after = Number(await c.ev(`${rings}.getElementById("viol").textContent`));
    check("allowing a pair lowers the break count", after < before, `${before} -> ${after}`);
    check("copy-JSON box reflects the edit", (await c.ev(`${rings}.getElementById("rJson").value`)).includes("adapters"));
    await c.ev(`${rings}.getElementById("rReset").click()`); await c.ev(`${rings}.getElementById("rClose").click()`); await sleep(900);
  }
  await c.ev(`document.querySelector('nav [data-t=layers]').click()`); await sleep(900);
  check(`[${theme}] layers tab opens`, await c.ev(`document.getElementById("layers").classList.contains("on")`));
  check(`[${theme}] layers shows the same count`, (await c.ev(`${layers}.getElementById("viol").textContent`)) === viol);
  check(`[${theme}] unresolved count is visible`, /unresolved imports/.test(await c.ev(`${layers}.getElementById("stats").textContent`)));
  await shot(`layers-${theme}.png`);
  check(`[${theme}] no script errors`, errors.length === 0, errors.join(" | "));
  c.close();
}
{ // narrow screen: the page must still render and stay usable
  const { c, shot, errors } = await session("dark", 420, 800);
  await shot("mobile-check.png");
  check("[mobile] no script errors", errors.length === 0, errors.join(" | "));
  c.close();
}
if (checks.includes(false)) process.exit(1);
