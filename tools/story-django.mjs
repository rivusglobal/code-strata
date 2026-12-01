// Tour of examples/django/strata.html: the rings view on a real project. usage: node tools/record.mjs <page> <frames> 20 tools/story-django.mjs
const ring = (c, js) => c.ev(`document.getElementById("rings").contentDocument.${js}`);

export default async ({ c, say, fade, move, press, release, click, go, node, sleep }) => {
  await fade(0); await sleep(400);
  await say("Django: 739 modules, drawn as the 8 layers I wrote by hand.");
  await sleep(1200); await say("");
  await move(760, 430, 500); await press(); await move(980, 380, 900, true); await release();
  await say("Drag to rotate. Each ring is a layer, each dot a package.");
  await sleep(900); await say("");
  await go("rings", "#vTop", 500); await click(); await sleep(400);
  await go("rings", "#vSide", 400); await click(); await sleep(400);
  await say("The lime lines are imports that cross the rules I wrote.");
  await go("rings", "#trace", 500); await click(); await sleep(1600); await click();
  await say("");
  await go("rings", "#spin", 400); await click(); await sleep(300);
  await say("Pin a package to see where its imports go.");
  const [nx, ny] = await node("django.db.models -> data"); await move(nx, ny, 700); await click(); await sleep(1100);
  await say(""); await click();
  await go("rings", "#rulesBtn", 500); await click(); await sleep(400);
  await say("Allow a layer pair and the count falls.");
  await go("rings", '#rTbl button[data-a="contrib apps"][data-b="tooling"]', 500); await click(); await sleep(400);
  await go("rings", '#rTbl button[data-a="foundation"][data-b="web"]', 400); await click(); await sleep(700);
  await say("code-strata");
  await sleep(600); await say("");
};
