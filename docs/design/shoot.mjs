// usage: node docs/design/shoot.mjs   -> docs/design/shots/<dir>-<page>-<width>.png (full page)
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { launch, sleep } from "../../tools/cdp.mjs";
const here = dirname(fileURLToPath(import.meta.url)), out = join(here, "shots");
mkdirSync(out, { recursive: true });
const only = process.argv[2];
for (const width of [1280, 390]) {
  const c = await launch({ width, height: 900 });
  for (const d of ["a", "b", "c"]) for (const p of ["posthog", "index"]) {
    if (only && !`${d}-${p}`.startsWith(only)) continue;
    await c.send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: width < 600 });
    await c.send("Page.navigate", { url: pathToFileURL(join(here, d, `${p}.html`)).href });
    await sleep(900);
    const h = await c.ev("Math.ceil(document.documentElement.scrollHeight)");
    const sw = await c.ev("document.documentElement.scrollWidth");
    await c.send("Emulation.setDeviceMetricsOverride", { width, height: Math.min(h, 7000), deviceScaleFactor: 1, mobile: width < 600 });
    await sleep(300);
    const r = await c.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: false });
    writeFileSync(join(out, `${d}-${p}-${width}.png`), Buffer.from(r.result.data, "base64"));
    console.log(d, p, width, "h", h, "scrollW", sw, sw > width ? "OVERFLOW" : "");
  }
  c.close();
}
