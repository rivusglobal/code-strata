// Story for tools/try-it.sh: a terminal over the built page types init, build and open, then cuts to the page and opens its Layers tab.
import { readFileSync } from "node:fs";
import { join } from "node:path";

const out = f => readFileSync(join(process.env.TRY_IT_DIR, f), "utf8").trimEnd();

export default async ({ c, fade, sleep, move, click }) => {
  await c.ev(`(() => {
    const t = document.createElement("pre"); t.id = "term";
    t.style.cssText = "position:fixed;inset:0;z-index:150;margin:0;padding:36px 44px;overflow:hidden;background:#0C0D0F;color:#C9CDD2;font:400 19px/1.45 'IBM Plex Mono',monospace;white-space:pre";
    document.body.appendChild(t);
    window.tw = (s, cls) => { const e = document.createElement("span"); if (cls) e.style.color = cls; e.textContent = s; t.appendChild(e); t.scrollTop = t.scrollHeight; };
  })()`);
  const prompt = () => c.ev(`tw("~/project $ ", "#D4FF3A")`);
  const type = async cmd => { for (const ch of cmd) { await c.ev(`tw(${JSON.stringify(ch)}, "#E9E9E6")`); await sleep(45); } await sleep(250); await c.ev(`tw("\\n")`); };
  const print = s => c.ev(`tw(${JSON.stringify(s + "\n")})`);
  await prompt(); await fade(0); await sleep(500);
  await type("code-strata init ."); await print(out("init.txt")); await sleep(2200);
  await prompt(); await type("code-strata build ."); await print(out("build.txt")); await sleep(1800);
  await prompt(); await type("open strata.html"); await sleep(200);
  await c.ev(`document.getElementById("term").remove()`);
  // init's draft puts one component in each band, which the Layers tab shows more clearly than the rings
  await sleep(1300); await move(122, 24, 600); await click(); await sleep(3600);
};
