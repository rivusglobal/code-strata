// Renders tools/social.html (or the html given) to docs/social-preview.png (or the path given), 1280x640, GitHub's social preview size.
// usage: node tools/social.mjs [page.html out.png]
import { writeFileSync } from "node:fs";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { launch, sleep } from "./cdp.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const [page = "social.html", out = "../docs/social-preview.png"] = process.argv.slice(2);
const c = await launch({ width: 1280, height: 640 });
await c.send("Page.navigate", { url: "file://" + resolve(here, page) });
await sleep(1200);
const r = await c.send("Page.captureScreenshot", { format: "png" });
writeFileSync(resolve(here, out), Buffer.from(r.result.data, "base64"));
c.close();
