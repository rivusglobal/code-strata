// Self-check of the figure's zoom math, run from the block in the page template.
// usage: node tools/check_zoom.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const page = readFileSync(new URL("../code_strata/templates/page.html", import.meta.url), "utf8");
const block = page.slice(page.indexOf("/* zoom math"), page.indexOf("/* end zoom math */"));
const { clampView, zoomAt, MAXZ } = new Function(block + "return { clampView, zoomAt, MAXZ };")();
const base = { x: -100, y: 0, w: 760, h: 610 };
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} != ${b}`);
const at = (v, fx, fy) => [v.x + fx * v.w, v.y + fy * v.h];

const v = zoomAt(base, base, .3, .7, 2);
near(v.w, base.w / 2);
at(v, .3, .7).forEach((c, i) => near(c, at(base, .3, .7)[i])); // the point under the pointer stays put
const back = zoomAt(v, base, .9, .1, 1 / 100); // zooming out past the whole figure gives exactly the whole figure
["x", "y", "w", "h"].forEach(k => near(back[k], base[k]));
near(zoomAt(base, base, .5, .5, 1000).w, base.w / MAXZ);
const far = clampView({ ...v, x: 1e6, y: -1e6 }, base); // panning stops at the edges
near(far.x + far.w, base.x + base.w);
near(far.y, base.y);
console.log("zoom math ok");
