"""Rebuilds the Pages site from the committed graphs: docs/demo/<project>/index.html, docs/sample/index.html,
docs/index.html, docs/sitemap.xml and examples/<project>/strata.html (rule pages only).

usage: python3 tools/build_site.py          (from the repo root; Python 3.11+, standard library only)

Per-project facts that are not in layers.json (stars, commit, repo, short rule) live in docs/site.json.
Counts and module numbers on the pages are computed from examples/<project>/modules.json; "expected" is the recorded count tools/check_pages.mjs compares against.
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from code_strata import core, scanners
from code_strata.config import load

PAGES = "https://rivusglobal.github.io/code-strata"
GH = "https://github.com/rivusglobal/code-strata"
E = html.escape
SITE = json.loads((ROOT / "docs/site.json").read_text())
STARS_READ = "2026-12-07"  # the day the "stars" numbers in docs/site.json were read from GitHub


# The three lines the README gives; tests/test_docs_demo.py holds the two together.
OWN_LINES = ["/plugin marketplace add rivusglobal/code-strata", "/plugin install code-strata@rivusglobal",
             "Use the code-strata skill to check the layers of this repo. Show me the layers.json before you build."]
# inline handler: the block is inserted with innerHTML on project pages, where a <script> would not run
OWN_COPY = ("const b=this,t=b.previousElementSibling;(navigator.clipboard?navigator.clipboard.writeText(t.textContent):Promise.reject())"
            ".then(()=>b.textContent='Copied',()=>{getSelection().selectAllChildren(t);b.textContent='Selected'})")
OWN_BUTTON = '<button type="button" class="own-btn" popovertarget="own">Check your own repo</button>'
OWN_CSS = """<style>
.own-btn{font:600 13px/1.4 "Instrument Sans",system-ui,sans-serif;background:var(--ink);color:#fff;border:1px solid var(--ink);padding:3px 10px;cursor:pointer}
#own{width:min(38rem,calc(100% - 32px));max-height:calc(100% - 32px);overflow:auto;padding:16px;border:1px solid var(--ink);background:#fff;color:var(--ink)}
.own h2{font-size:18px;font-weight:600;margin:0 0 6px}.own p{margin:0 0 8px;font-size:14px;max-width:40rem}
.own .line{display:flex;gap:8px;align-items:stretch;margin:0 0 6px}
.own code{flex:1;min-width:0;background:#f4f5f6;padding:8px 10px;font-size:13px;overflow-wrap:anywhere}
.own .line button{flex:none;min-width:5.5em;background:#fff;color:var(--ink);border:1px solid var(--ink);cursor:pointer;font-size:13px}
</style>"""
OWN = (OWN_CSS + '<div class="own"><h2>Check your own repo</h2><p>In Claude Code, type the first two lines one at a time, then paste the prompt.</p>'
       + "".join(f'<div class="line"><code>{E(t)}</code><button type="button" aria-label="Copy line {i}" onclick="{E(OWN_COPY)}">Copy</button></div>'
                 for i, t in enumerate(OWN_LINES, 1))
       + f'<p>Needs Python 3.11+. <a href="{GH}#can-an-ai-coding-agent-run-it">Other agents and the command line: see the README</a>.</p></div>')


def stars(p: dict) -> str:
    return f"{round(p['stars'] / 1000)}k ★"


def head(title: str, desc: str, path: str, ld: dict, og_desc: str = "") -> str:
    url = f"{PAGES}/{path}"
    t, d, od = E(title, quote=True), E(desc, quote=True), E(og_desc or desc, quote=True)
    return "\n".join([
        f'<meta name="description" content="{d}">',
        f'<link rel="canonical" href="{url}">',
        '<meta name="robots" content="index,follow">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="code-strata">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{od}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{PAGES}/social-preview.png">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{t}">',
        f'<meta name="twitter:description" content="{od}">',
        f'<meta name="twitter:image" content="{PAGES}/social-preview.png">',
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>',
    ])


def build(example: str) -> tuple[dict, object]:
    root = ROOT / "examples" / example
    cfg = load(root / "layers.json", example)
    modules = root / "modules.json"
    if modules.exists():
        scan = json.loads(modules.read_text())
    else:
        res = scanners.get(cfg.language or scanners.detect(root))(root, cfg.exclude, cfg.roots, cfg.aliases)
        scan = {"modules": res.modules, "external": res.external, "unresolved": res.unresolved, "unresolved_examples": res.unresolved_examples}
    return core.build_data(scan, cfg), cfg


def project_page(p: dict) -> tuple[dict, str]:
    data, cfg = build(p["example"])
    is_map = p["tag"] == "map"
    n, mods = data["viol"], f"{data['modules']:,}"
    desc = (f"{p['name']} ({p['lang']}): {n} imports break the layer rule “{p['rule']}”. "
            f"Scanned at commit {p['sha']}, {mods} modules; counts are import lines for maintainers to judge.")
    title = f"{p['name']}: {n} imports that break its layer rules | code-strata"
    if is_map:
        desc = (f"A map of {p['name']} ({p['lang']}): {data['tot']:,} import lines between its {len(data['order'])} parts, "
                f"scanned at commit {p['sha']}, {mods} modules. No rule is checked.")
        title = f"{p['name']}: how its parts import each other | code-strata"
    path = f"demo/{p['dir']}/index.html"
    ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": f"{p['name']} import map" if is_map else f"{p['name']} layer map and import breaks",
          "description": desc, "codeRepository": f"https://github.com/{p['repo']}", "programmingLanguage": p["lang"],
          "codeSampleType": "full solution", "isBasedOn": f"https://github.com/{p['repo']}/commit/{p['sha']}",
          "isPartOf": {"@type": "SoftwareApplication", "name": "code-strata", "url": f"{PAGES}/"}, "url": f"{PAGES}/{path}"}
    meta = {"title": p["name"], "pageTitle": title, "head": head(title, desc, path, ld), "repo": p["repo"], "sha": p["sha"],
            "src": p["src"], "srcLabel": p["srcLabel"], "tag": p["tag"], "example": p["example"], "home": "../../index.html", "ownButton": OWN_BUTTON, "own": OWN,
            "about": f"{p['about']} {stars(p)[:-2]} stars on GitHub (read {STARS_READ})."}
    return data, core.render(data, cfg, meta)


def sample_page() -> tuple[dict, str]:
    data, cfg = build("sample")
    desc = (f"A made-up bakery wholesale code base used as the code-strata demo: {data['viol']} imports that break its layer rules, "
            "shown as a figure and tables. Not a real project.")
    title = "Sample: layer violations in a made-up Python repo | code-strata"
    ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": "Crumb Wholesale sample (synthetic)", "description": desc,
          "programmingLanguage": "Python", "codeRepository": GH,
          "isPartOf": {"@type": "SoftwareApplication", "name": "code-strata", "url": f"{PAGES}/"}}
    meta = {"title": "Crumb Wholesale (sample)", "pageTitle": title, "head": head(title, desc, "sample/index.html", ld),
            "example": "sample", "home": "../index.html", "synthetic": True, "ownButton": OWN_BUTTON, "own": OWN}
    return data, core.render(data, cfg, meta)


GALLERY_CSS = """
:root{--ink:#17191c;--mute:#5b626a;--rule:#d9dbde;--link:#00677b;--accent:#00b8d9;--break:#b42318;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.55 "Instrument Sans",system-ui,sans-serif}
a{color:var(--link);text-underline-offset:2px}
.page{padding:0 16px 64px}.doc{max-width:66rem;margin:0 auto}
.shots{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,34rem),1fr));gap:20px 24px;margin-top:12px}
.shots a{display:block;color:var(--ink);text-decoration:none;font-size:14px}.shots a:hover span{text-decoration:underline}
.shots img{display:block;width:100%;height:auto;border:1px solid var(--rule);margin-bottom:6px}
.shots em{font-style:normal;color:var(--break);font-weight:500}.shots small{color:var(--mute);font-size:13px}
.top{display:flex;gap:20px;align-items:baseline;padding:10px 0 8px;border-bottom:1px solid var(--rule);font-size:13px}
.top b{font-weight:600;margin-right:auto}.top b .mk{display:inline-block;width:10px;height:10px;background:var(--accent);margin-right:8px}
.top a{color:var(--mute)}
h1{font-size:clamp(20px,2.4vw,28px);line-height:1.2;font-weight:600;margin:10px 0 6px;letter-spacing:-.01em}
.sub{color:var(--mute);margin:0 0 8px;max-width:40rem;font-size:15px}
code,.n,.mono{font-family:"IBM Plex Mono",ui-monospace,monospace;font-variant-numeric:tabular-nums}code{font-size:.85em}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:28px}
th{font-weight:400;color:var(--mute);text-align:right;padding:4px 8px;border-bottom:1px solid var(--ink);font-size:13px}
th.l{text-align:left}th:first-child,td:first-child{padding-left:0}
td{padding:6px 8px;border-bottom:1px solid var(--rule);text-align:right;vertical-align:baseline}
td.proj{text-align:left;font-weight:600}td.rule{text-align:left;min-width:16rem}
td.rule small{display:block;color:var(--mute);font-size:12.5px}
td.n{font-size:13px;white-space:nowrap}td.b{color:var(--break);font-weight:500}
footer{margin-top:40px;padding-top:12px;border-top:1px solid var(--rule);font-size:13px;color:var(--mute);max-width:44rem}
footer p{margin:0 0 .8em}
@media(max-width:640px){
 thead{display:none}table,tbody,tr,td{display:block;width:100%}
 tr{padding:10px 0;border-bottom:1px solid var(--rule)}td{border:0;padding:1px 0;text-align:left}td.rule{min-width:0}
 .top{gap:14px;flex-wrap:wrap}
}
"""


def gallery(rows: list[tuple[dict, dict]], sample_n: int) -> str:
    rows = sorted(rows, key=lambda r: -r[0]["stars"])
    checks = [d for p, d in rows if p["tag"] != "map"]
    maps = len(rows) - len(checks)
    mods = sum(d["modules"] for _, d in rows)
    breaks = sum(d["viol"] for d in checks)
    body = shots = ""
    for i, (p, d) in enumerate(rows):
        lazy = ' loading="lazy"' if i > 3 else ""
        if p["tag"] == "map":
            kind, what = "Import map", f"{d['tot']:,} import lines between {len(d['order'])} parts"
            cell = f'<td class="n">{d["tot"]:,}</td>'
            note = f'Map of <span class="mono">{E(p["src"])}</span>; no rule checked'
        else:
            kind, what = "Rule check", f"<em>{d['viol']:,}</em> import lines break the layer rule"
            cell = f'<td class="n b">{d["viol"]}</td>'
            note = (f'Rule stated by the project: {E(p["rule"])} '
                    f'(<span class="mono">{E(p["srcLabel"] or p["src"])}</span>)')
        shots += (f'<a href="demo/{p["dir"]}/index.html" class="shot"><img src="img/fig/{p["dir"]}.webp" width="1260" height="945" alt=""{lazy}>'
                  f'<span><b>{E(p["name"])}</b> <small>{stars(p)} · {kind}</small><br>{E(p["about"])}<br>{what}</span></a>')
        body += (f'<tr><td class="proj"><a href="demo/{p["dir"]}/index.html">{E(p["name"])}</a></td><td class="n">{stars(p)}</td>'
                 f'<td class="rule">{E(p["about"])}<small>{kind}. {note}</small></td>{cell}'
                 f'<td class="n">{d["modules"]:,}</td><td class="n"><a href="https://github.com/{p["repo"]}/commit/{p["sha"]}">{p["sha"]}</a></td></tr>')
    title = "code-strata | Vibe code without the spaghetti: a skill that shows where your codebase breaks its own layers"
    desc = (f"{len(rows)} well-known open-source codebases (Python, JS/TS, Go): {len(checks)} checked against a layer rule, with every import that "
            f"breaks it listed, and {maps} drawn as maps of how their parts import each other.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "code-strata", "applicationCategory": "DeveloperApplication",
         "operatingSystem": "Any",
         "description": "Dependency and import rule checker: you write your architecture layers in a JSON file, code-strata lists every import that breaks them and writes one HTML page. Python, JavaScript/TypeScript and Go; also usable as a Claude Code skill.",
         "url": f"{PAGES}/", "codeRepository": GH, "license": "https://opensource.org/licenses/MIT",
         "programmingLanguage": ["Python", "JavaScript", "TypeScript", "Go"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
        {"@type": "ItemList", "name": "Real projects scanned with code-strata", "numberOfItems": len(rows),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": f"{PAGES}/demo/{p['dir']}/index.html"}
                             for i, (p, _) in enumerate(rows)]}]}
    h = head(title, desc, "index.html", ld, f"Vibe code without the spaghetti: a skill that shows where your codebase breaks its own layers. {desc}")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
{h}
<style>
{core._font_css()}
{GALLERY_CSS}</style>
</head>
<body>
<div class="page">
<div class="top"><b><span class="mk"></span>code-strata</b><a href="{GH}">Source</a><a href="{GH}/tree/main/examples">layers.json for each project</a>{OWN_BUTTON}</div>
<div id="own" popover>{OWN}</div>
<h1>{len(rows)} well-known codebases: how their parts import each other</h1>
<p class="sub">Ordered by GitHub stars (read {STARS_READ}). A <b>rule check</b> counts the import lines that break a layer rule the project wrote down. An <b>import map</b> only shows which parts import which: nothing on it is checked or marked right or wrong.</p>
<div class="shots">{shots}</div>
<div class="doc">
<p class="sub">code-strata is a skill for your AI coding agent. It checks a codebase against the layers you write down in <code>layers.json</code>, scans the imports (Python, JavaScript/TypeScript, Go) and lists each import line that crosses a rule, with the rule, the commit and a page you can filter. The pages below are projects scanned at a fixed commit.</p>
{OWN}
<p class="sub"><b>{len(rows)}</b> real projects, <b>{mods:,}</b> modules scanned: {len(checks)} rule checks with <b>{breaks:,}</b> import lines that cross a rule, and {maps} import maps.</p>
<table><thead><tr><th class="l">Project</th><th>Stars</th><th class="l">What it is</th><th>Import lines</th><th>Modules</th><th>Commit</th></tr></thead><tbody>{body}</tbody></table>
<footer>
<p>On a rule check the count is import lines, not components: each break is one import line that breaks the layer rule as written. A component can contain several, so the count is not a count of badly designed components. Fixing one means moving that import behind an allowed layer, or allowing the pair in <code>layers.json</code>. It is not a verdict that the code or its authors are bad: many breaks are deliberate, such as type-only imports or legacy exceptions, and nobody is tagged. Counts are for the maintainers to judge.</p>
<p>Synthetic, not a real project: <a href="sample/index.html">the synthetic sample</a>, a made-up monorepo with hand-written layers ({sample_n} breaking imports), useful for trying the tool before pointing it at yours.</p>
<p>Rebuild any page from its committed graph: <code>code-strata build . --config examples/&lt;project&gt;/layers.json --modules examples/&lt;project&gt;/modules.json --out strata.html</code>. Python 3.11+, standard library only. Until the first PyPI release, install from a clone: <code>pip install git+{GH}</code></p>
</footer>
</div>
</div>
</body>
</html>
"""


def main() -> None:
    built = []
    for p in SITE:
        data, page = project_page(p)
        out = ROOT / "docs/demo" / p["dir"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        built.append((p, data))
        if p["tag"] == "map":  # no second copy of the page under examples/
            print(f"{p['dir']:<16}{data['tot']:>5} between parts  {data['modules']:>6,} modules")
            continue
        cfg = load(ROOT / "examples" / p["example"] / "layers.json", p["example"])
        (ROOT / "examples" / p["example"] / "strata.html").write_text(core.render(data, cfg), encoding="utf-8")
        print(f"{p['dir']:<16}{data['viol']:>5} breaks  {data['modules']:>6,} modules")
    data, page = sample_page()
    (ROOT / "docs/sample").mkdir(exist_ok=True)
    (ROOT / "docs/sample/index.html").write_text(page, encoding="utf-8")
    (ROOT / "docs/index.html").write_text(gallery(built, data["viol"]), encoding="utf-8")
    urls = [f"{PAGES}/", *(f"{PAGES}/demo/{p['dir']}/index.html" for p in SITE), f"{PAGES}/sample/index.html"]
    (ROOT / "docs/sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                           + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print(f"{'sample':<16}{data['viol']:>5} breaks")


if __name__ == "__main__":
    main()
