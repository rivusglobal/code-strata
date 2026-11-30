// Renders tools/social.html to docs/social-preview.png (1280x640, GitHub's social preview size).
import { writeFileSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { launch, sleep } from "./cdp.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const c = await launch({ width: 1280, height: 640 });
await c.send("Page.navigate", { url: "file://" + resolve(here, "social.html") });
await sleep(1200);
const r = await c.send("Page.captureScreenshot", { format: "png" });
writeFileSync(resolve(here, "../docs/social-preview.png"), Buffer.from(r.result.data, "base64"));
c.close();
