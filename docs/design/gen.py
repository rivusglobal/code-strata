"""Writes the three static design mockups (docs/design/{a,b,c}) from posthog.json and gallery.json.
usage: python3 docs/design/gen.py   (run from the repo root; plain stdlib)"""
import html, json, math
from pathlib import Path

D = Path(__file__).parent
P = json.loads((D / "posthog.json").read_text())
G = json.loads((D / "gallery.json").read_text())
SHA = "f03d255db2d5325d513c4e7c433459032edce6bd"
SRC = f"https://github.com/PostHog/posthog/blob/{SHA}/products/architecture.md"
RULE = ("Each product exposes a facade via the backend/facade/ package — the only place core and other "
        "products may import from (Hoglint’s public-surface rule reports any other import).")
RULE2 = "Core reaches a product’s views only through routes.py."
E = html.escape
N = lambda n: f"{n:,}"
import re
for r in G:
    r["rule"] = re.sub(r"</?code>", "", r["rule"])
G.sort(key=lambda r: -r["n"])
TOT_MODS = sum(int(r["mods"].replace(",", "")) for r in G)
TOT_BREAKS = sum(r["n"] for r in G)
short = lambda p: p.replace("posthog.", "")
M = P["matrix"]
BANDS = P["bands"]
GH = "https://github.com/rivusglobal/code-strata"
FONTS = """@font-face{font-family:"Instrument Sans";font-weight:400;src:url(../fonts/instrument-sans-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Instrument Sans";font-weight:600;src:url(../fonts/instrument-sans-latin-600-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"IBM Plex Mono";font-weight:400;src:url(../fonts/ibm-plex-mono-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"IBM Plex Mono";font-weight:500;src:url(../fonts/ibm-plex-mono-latin-500-normal.woff2) format("woff2");font-display:swap}
"""


def page(title, css, body, desc=""):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{E(title)}</title>\n'
            f'<meta name="description" content="{E(desc)}">\n<style>\n{FONTS}{css}\n</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n')


def matrix_rows():
    out = []
    for a in BANDS:
        cells = []
        for b in BANDS:
            n = M.get(f"{a}>{b}", 0)
            kind = "same" if a == b else ("ok" if b in P["allow"][a] else "break")
            cells.append((b, n, kind))
        out.append((a, cells))
    return out


# ---------- A: chord figure on rings ----------
def ring_figure():
    W, H, cx, cy = 640, 610, 340, 305
    R = {"core": 240, "facade": 195, "internals": 150, "other": 95}
    pairs = P["pairs"]
    pk = {}; pr = {}
    for a, b, n in pairs:
        pk[a] = pk.get(a, 0) + n; pr[b] = pr.get(b, 0) + n
    pkl = sorted(pk, key=lambda k: -pk[k]); prl = sorted(pr, key=lambda k: -pr[k])
    span, gap = 172.0, 1.0
    def layout(lst, tot, start, sign):
        pos, a = {}, start
        k = (span - gap * (len(lst) - 1)) / tot
        for x in lst:
            L = tot_of[x] * k
            pos[x] = (a, sign * L, k); a += sign * (L + gap)
        return pos
    tot_of = pk; cpos = layout(pkl, 580, 270 - 4, -1)   # core: top -> down the left side
    tot_of = pr; ppos = layout(prl, 580, -90 + 4, 1)    # products: top -> down the right side
    def pt(r, deg):
        t = math.radians(deg); return cx + r * math.cos(t), cy + r * math.sin(t)
    # sub-positions inside segments, ordered top->bottom on both sides so lines do not cross within a bundle
    ang_c = {k: cpos[k][0] + cpos[k][1] / 2 for k in pkl}; ang_p = {k: ppos[k][0] + ppos[k][1] / 2 for k in prl}
    cur_c = {k: cpos[k][0] for k in pkl}; cur_p = {k: ppos[k][0] for k in prl}
    chords = []
    for a, b, n in sorted(pairs, key=lambda t: (ang_c[t[0]] * -1, ang_p[t[1]])):
        pass
    by_c = {k: sorted([t for t in pairs if t[0] == k], key=lambda t: ang_p[t[1]]) for k in pkl}
    by_p = {k: sorted([t for t in pairs if t[1] == k], key=lambda t: -ang_c[t[0]]) for k in prl}
    ec, ep = {}, {}
    for k in pkl:
        a0, L, kk = cpos[k]; cur = a0
        for t in by_c[k]:
            w = t[2] * kk; ec[(t[0], t[1])] = cur + (-w / 2); cur -= w
    for k in prl:
        a0, L, kk = ppos[k]; cur = a0
        for t in by_p[k]:
            w = t[2] * kk; ep[(t[0], t[1])] = cur + w / 2; cur += w
    s = [f'<svg viewBox="-40 0 {W + 60} {H}" role="img" aria-labelledby="fig1t" class="fig">',
         '<title id="fig1t">Chord diagram: 580 imports from 24 core packages (outer ring, left) into 42 product internals (inner ring, right); the facade ring between them is untouched.</title>']
    for lay, r in R.items():
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--ring)" stroke-width="1"/>')
    for a, b, n in sorted(pairs, key=lambda t: -t[2]):
        x1, y1 = pt(R["core"], ec[(a, b)]); x2, y2 = pt(R["internals"], ep[(a, b)])
        c1 = (cx + (x1 - cx) * .5, cy + (y1 - cy) * .5); c2 = (cx + (x2 - cx) * .5, cy + (y2 - cy) * .5)
        s.append(f'<path d="M{x1:.1f},{y1:.1f}C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {x2:.1f},{y2:.1f}" '
                 f'fill="none" stroke="var(--break)" stroke-opacity=".42" stroke-width="{max(.5, n * .26):.2f}"/>')
    def arc(r, a0, L):
        x1, y1 = pt(r, a0); x2, y2 = pt(r, a0 + L)
        return f'M{x1:.1f},{y1:.1f}A{r},{r} 0 0 {1 if L > 0 else 0} {x2:.1f},{y2:.1f}'
    for k in pkl:
        a0, L, _ = cpos[k]; s.append(f'<path d="{arc(R["core"], a0, L)}" stroke="var(--ink)" stroke-width="6" fill="none"/>')
    for k in prl:
        a0, L, _ = ppos[k]; s.append(f'<path d="{arc(R["internals"], a0, L)}" stroke="var(--ink)" stroke-width="6" fill="none"/>')
    for i, k in enumerate(pkl[:8]):
        a = ang_c[k]; x, y = pt(R["core"] + 12, a)
        s.append(f'<text x="{x:.0f}" y="{y + 5:.0f}" text-anchor="end" class="lab{" x" if i > 3 else ""}">{E(short(k))} <tspan class="num">{pk[k]}</tspan></text>')
    for i, k in enumerate(prl[:9]):
        a = ang_p[k]; x, y = pt(R["internals"] + 12, a)
        s.append(f'<text x="{x:.0f}" y="{y + 5:.0f}" class="lab{" x" if i > 3 else ""}">{E(k)} <tspan class="num">{pr[k]}</tspan></text>')
    ys = {"core": cy + R["core"] + 22, "facade": cy + R["facade"] + 20, "internals": cy + R["internals"] + 20, "other": cy + R["other"] + 20}
    for lay in R:
        s.append(f'<text x="{cx}" y="{ys[lay]}" text-anchor="middle" class="lay">{lay} · {N(P["band_modules"][lay])}</text>')
    s.append('</svg>')
    return "\n".join(s)


# ---------- C: flow between core packages and products ----------
def flow_figure():
    pairs = P["pairs"]
    pk = {}; pr = {}
    for a, b, n in pairs:
        pk[a] = pk.get(a, 0) + n; pr[b] = pr.get(b, 0) + n
    TOPK = [k for k in sorted(pk, key=lambda k: -pk[k]) if pk[k] >= 28]
    TOPP = [k for k in sorted(pr, key=lambda k: -pr[k]) if pr[k] >= 25]
    gk = lambda k: k if k in TOPK else "more"; gp = lambda k: k if k in TOPP else "more"
    L = TOPK + ["more"]; Rr = TOPP + ["more"]
    lt = {k: 0 for k in L}; rt = {k: 0 for k in Rr}; fl = {}
    for a, b, n in pairs:
        lt[gk(a)] += n; rt[gp(b)] += n; fl[(gk(a), gp(b))] = fl.get((gk(a), gp(b)), 0) + n
    gap, top = 7, 34
    sc = min((440 - gap * (len(L) - 1)) / 580, (440 - gap * (len(Rr) - 1)) / 580)
    xl, xr, wb = 128, 292, 9
    y = top; ly = {}
    for k in L: ly[k] = y; y += lt[k] * sc + gap
    y = top; ry = {}
    for k in Rr: ry[k] = y; y += rt[k] * sc + gap
    H = int(max(ly[L[-1]] + lt[L[-1]] * sc, ry[Rr[-1]] + rt[Rr[-1]] * sc)) + 16
    s = [f'<svg viewBox="0 0 430 {H}" role="img" aria-labelledby="fig1t" class="fig">',
         '<title id="fig1t">Flow diagram: 580 imports from core packages (left) to product internals (right), passing the facade layer without touching it.</title>',
         f'<text x="{xl + wb}" y="14" text-anchor="end" class="lay">core · 24 packages</text>',
         f'<text x="{xr}" y="14" class="lay">internals · 42 products</text>',
         f'<text x="{(xl + wb + xr) / 2:.0f}" y="14" text-anchor="middle" class="lay dim">facade</text>',
         f'<line x1="{(xl + wb + xr) / 2 - 22:.0f}" x2="{(xl + wb + xr) / 2 - 22:.0f}" y1="22" y2="{H - 8}" stroke="var(--rule)"/>',
         f'<line x1="{(xl + wb + xr) / 2 + 22:.0f}" x2="{(xl + wb + xr) / 2 + 22:.0f}" y1="22" y2="{H - 8}" stroke="var(--rule)"/>']
    lc = {k: ly[k] for k in L}; rc = {k: ry[k] for k in Rr}
    for a in L:
        for b in sorted(Rr, key=lambda k: Rr.index(k)):
            n = fl.get((a, b), 0)
            if not n: continue
            h = n * sc; y0, y1 = lc[a], rc[b]; lc[a] += h; rc[b] += h
            x0, x1 = xl + wb, xr; m = (x0 + x1) / 2
            s.append(f'<path d="M{x0},{y0:.1f}C{m},{y0:.1f} {m},{y1:.1f} {x1},{y1:.1f}L{x1},{y1 + h:.1f}C{m},{y1 + h:.1f} {m},{y0 + h:.1f} {x0},{y0 + h:.1f}Z" fill="var(--break)" fill-opacity=".30"/>')
    for k in L:
        h = lt[k] * sc
        s.append(f'<rect x="{xl}" y="{ly[k]:.1f}" width="{wb}" height="{h:.1f}" fill="var(--ink)"/>')
        lab = "24 smaller packages" if k == "more" else short(k)
        nn = lt[k] if k != "more" else lt[k]
        s.append(f'<text x="{xl - 6}" y="{ly[k] + h / 2 + 4:.1f}" text-anchor="end" class="lab">{E(lab if k != "more" else str(len(pk) - len(TOPK)) + " more")} <tspan class="num">{nn}</tspan></text>')
    for k in Rr:
        h = rt[k] * sc
        s.append(f'<rect x="{xr}" y="{ry[k]:.1f}" width="{wb}" height="{h:.1f}" fill="var(--ink)"/>')
        lab = k if k != "more" else f"{len(pr) - len(TOPP)} more"
        s.append(f'<text x="{xr + wb + 6}" y="{ry[k] + h / 2 + 4:.1f}" class="lab">{E(lab)} <tspan class="num">{rt[k]}</tspan></text>')
    s.append("</svg>")
    return "\n".join(s)


def imports_rows():
    return P["breaks"]


# =============== DIRECTION A ===============
A_CSS = """
:root{--ink:#17191c;--mute:#5b626a;--rule:#d9dbde;--ring:#c9ccd0;--paper:#fff;--accent:#00b8d9;--link:#00677b;--break:#b42318;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 "Instrument Sans",system-ui,sans-serif}
a{color:var(--link);text-underline-offset:2px}
.page{max-width:66rem;margin:0 auto;padding:0 16px 64px}
.top{display:flex;gap:20px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--rule);font-size:14px}
.top b{font-weight:600;color:var(--ink);margin-right:auto}
.top a{color:var(--mute)}
h1{font-size:clamp(24px,3.4vw,32px);line-height:1.2;font-weight:600;margin:40px 0 8px;max-width:30em;letter-spacing:-.01em}
.sub{color:var(--mute);margin:0 0 8px;max-width:40rem;font-size:15px}
.num,td.n,.mono{font-family:"IBM Plex Mono",ui-monospace,monospace;font-variant-numeric:tabular-nums}
.row{display:grid;grid-template-columns:minmax(0,44rem) 15rem;gap:0 3rem;margin-top:36px;padding-top:12px;border-top:1px solid var(--rule)}
.row>h2{grid-column:1/-1;font-size:15px;font-weight:600;margin:0 0 10px}
.row>h2 span{color:var(--mute);font-weight:400;margin-right:.6em}
.side{font-size:13px;color:var(--mute);line-height:1.45}
.side p{margin:0 0 .8em}
blockquote{margin:0;padding:0 0 0 16px;border-left:3px solid var(--accent);font-size:18px;line-height:1.5;max-width:36em}
.cite{font-size:13px;color:var(--mute);margin:10px 0 0 19px}
.cite code,code{font:13px "IBM Plex Mono",monospace}
table{border-collapse:collapse;width:100%;font-size:14px}
th{font-weight:400;color:var(--mute);text-align:right;padding:4px 8px;border-bottom:1px solid var(--ink);font-size:13px}
th:first-child,td:first-child{text-align:left;padding-left:0}
td{padding:5px 8px;border-bottom:1px solid var(--rule);text-align:right;vertical-align:baseline}
td.n{font-size:13px}
td.brk{color:var(--break);font-weight:500}
td.same,td.zero{color:#9aa0a6}
td.ok{color:var(--ink)}
.facts td:first-child{color:var(--ink)}
.facts td.n{font-size:14px}
.facts .b{color:var(--break);font-weight:500}
figure{margin:0}
.fig{display:block;width:100%;height:auto;font-family:"Instrument Sans",sans-serif}
.fig .lab{font-size:15.5px;fill:var(--ink);paint-order:stroke;stroke:#fff;stroke-width:4px}
.fig .lab .num{fill:var(--mute);font-size:13px}
.fig .lay{font-size:13.5px;fill:var(--mute);paint-order:stroke;stroke:#fff;stroke-width:4px}
.bar{display:inline-block;height:6px;background:var(--break);vertical-align:middle;margin-right:8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 2rem}
.two td:first-child{white-space:nowrap}
.imp{font:12.5px/1.45 "IBM Plex Mono",monospace;margin-top:14px}
.imp div{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;padding:3px 0;border-top:1px solid var(--rule)}
.imp span{overflow-wrap:anywhere}
.imp span+span::before{content:"→ ";color:var(--mute)}
details summary{cursor:pointer;color:var(--link);margin-top:12px;font-size:14px}
ul.plain{margin:0;padding-left:1.1em;font-size:15px;max-width:40rem}ul.plain li{margin:.25em 0}
.cmd{font:13px/1.5 "IBM Plex Mono",monospace;background:#f4f5f6;padding:10px 12px;overflow-x:auto;margin:8px 0;white-space:pre}
footer{margin-top:48px;padding-top:12px;border-top:1px solid var(--rule);font-size:13px;color:var(--mute);max-width:44rem}
.gal td.n:nth-child(2){white-space:nowrap}
.gal td.proj{font-weight:600}
.gal td.rule{text-align:left;color:var(--ink);min-width:16rem}
.gal td.rule small{display:block;color:var(--mute);font-size:12.5px}
.gal th.l{text-align:left}
@media(max-width:900px){.row{grid-template-columns:minmax(0,1fr);gap:0}.side{margin-top:12px}.two{grid-template-columns:1fr}}
@media(max-width:640px){
 .fig .x{display:none}.fig .lab{font-size:22px}.fig .lab .num{font-size:18px}.fig .lay{font-size:19px}
 .imp div{grid-template-columns:1fr}
 .gal thead{display:none}
 .gal,.gal tbody,.gal tr,.gal td{display:block;width:100%}
 .gal tr{padding:10px 0;border-bottom:1px solid var(--rule)}
 .gal td{border:0;padding:1px 0;text-align:left}
 .gal td.rule{min-width:0}
 .top{gap:14px;flex-wrap:wrap}
}
"""


def a_top(cur):
    return (f'<div class="top"><b>code-strata</b><a href="index.html">Projects</a>'
            f'<a href="posthog.html">PostHog</a><a href="{GH}">Source</a></div>')


def build_a():
    side_note = lambda t: f'<div class="side">{t}</div>'
    mrows = ""
    for a, cells in matrix_rows():
        mrows += f"<tr><td>{a}</td>" + "".join(
            f'<td class="n {k if n else "zero"}">{N(n) if n else "–"}</td>' for b, n, k in cells) + "</tr>"
    head = "".join(f"<th>{b}</th>" for b in BANDS)
    pk = P["by_pkg"][:10]; pr = P["by_prod"][:10]
    mx = pk[0][1]
    pk_rows = "".join(f'<tr><td>{E(short(k))}</td><td class="n"><span class="bar" style="width:{n / mx * 90:.0f}px"></span>{n}</td></tr>' for k, n in pk)
    pr_rows = "".join(f'<tr><td>{E(k)}</td><td class="n"><span class="bar" style="width:{n / mx * 90 * 1.5:.0f}px"></span>{n}</td></tr>' for k, n in pr)
    imps = "".join(f"<div><span>{E(s)}</span><span>{E(t)}</span></div>" for s, t in imports_rows()[:12])
    imps_all = "".join(f"<div><span>{E(s)}</span><span>{E(t)}</span></div>" for s, t in imports_rows()[12:])
    body = f"""<div class="page">
{a_top("posthog")}
<h1>PostHog: 580 imports go from core into product internals</h1>
<p class="sub">Scan of PostHog/posthog at <a href="https://github.com/PostHog/posthog/commit/{SHA}"><span class="mono">f03d255</span></a>: 17,657 Python modules in 4 layers. These imports cross a rule as written; whether each one is a bug is for PostHog’s maintainers to judge.</p>

<section class="row"><h2><span>1</span>The rule</h2>
<div><blockquote>{E(RULE)}</blockquote>
<p class="cite"><a href="{SRC}#L415"><code>products/architecture.md</code>, line 415</a> at <code>f03d255</code>. Also line 348: “{E(RULE2)}”</p>
<p class="sub" style="margin-top:14px">As layers: <b>core</b> (<code>posthog</code>, <code>common</code>) may import a product’s <b>facade</b> and <code>routes.py</code>, but not its <b>internals</b> (the rest of <code>products/</code>). Imports between two products are not judged.</p></div>
{side_note("<p>Layer map: <a href='https://github.com/rivusglobal/code-strata/blob/main/examples/posthog/layers.json'>examples/posthog/layers.json</a>. Tests, migrations and <code>ee/</code> are excluded.</p>")}
</section>

<section class="row"><h2><span>2</span>Result</h2>
<table class="facts"><tbody>
<tr><td>Imports that cross between layers</td><td class="n">23,735</td></tr>
<tr><td>Imports that break the rule</td><td class="n b">580</td></tr>
<tr><td>… from core modules</td><td class="n">254</td></tr>
<tr><td>… into product modules</td><td class="n">263</td></tr>
<tr><td>… into the 48 products PostHog’s own baseline lists as not yet isolated</td><td class="n">498</td></tr>
<tr><td>Imports the scan could not resolve</td><td class="n">98</td></tr>
</tbody></table>
{side_note("<p>The baseline is <code>products/isolation_baseline.txt</code>. The other 82 imports go to products that pass PostHog’s linter, which has allowances this scan does not model; the two were not compared.</p>")}
</section>

<section class="row"><h2><span>3</span>Figure</h2>
<figure>{ring_figure()}</figure>
{side_note("<p><b>Figure 1.</b> The 580 breaking imports. Outer ring: 24 core packages. Inner ring: 42 products. Arc length and line width are proportional to import count.</p><p>The facade ring between them is the sanctioned path. No break touches it: the imports go around it.</p><p>Numbers after names are import counts.</p>")}
</section>

<section class="row"><h2><span>4</span>Imports between layers</h2>
<table><thead><tr><th>from \\ to</th>{head}</tr></thead><tbody>{mrows}</tbody></table>
{side_note("<p><b>Table 1.</b> Import lines from the row layer to the column layer. Red: the pair is not allowed. Grey: same layer, always allowed. This is the allow matrix of <code>layers.json</code>.</p>")}
</section>

<section class="row"><h2><span>5</span>Where they start and where they land</h2>
<div class="two">
<table><thead><tr><th>Core package</th><th>Imports</th></tr></thead><tbody>{pk_rows}</tbody></table>
<table><thead><tr><th>Product</th><th>Imports</th></tr></thead><tbody>{pr_rows}</tbody></table></div>
{side_note("<p><b>Table 2.</b> Top 10 of 24 core packages and of 42 products.</p>")}
</section>

<section class="row"><h2><span>6</span>The 580 imports</h2>
<div><div class="imp">{imps}
<details><summary>Show the other 568</summary>{imps_all}</details></div></div>
{side_note("<p>Importer on the left, imported module on the right. Sorted by importer.</p>")}
</section>

<section class="row"><h2><span>7</span>What this scan misses</h2>
<div><ul class="plain"><li>Imports under <code>if TYPE_CHECKING:</code> are skipped; imports inside functions count.</li>
<li>Django reaches models without imports (<code>apps.get_model</code>, <code>INSTALLED_APPS</code>) and PostHog loads product modules by name. None of that is an import edge here.</li>
<li><code>ee/</code> is not scanned.</li></ul>
<p class="sub" style="margin-top:14px">Rebuild this page from the committed graph:</p>
<div class="cmd">python3 -m code_strata build . --config examples/posthog/layers.json --modules examples/posthog/modules.json</div></div>
</section>
<footer>Static mock, direction A. Rings, trace and rules interactions are not wired in this step.</footer>
</div>"""
    (D / "a").mkdir(exist_ok=True)
    (D / "a" / "posthog.html").write_text(page("PostHog: 580 imports from core into product internals · code-strata", A_CSS, body))
    # gallery
    rows = ""
    mx = G[0]["n"]
    for r in G:
        href = "posthog.html" if r["dir"] == "posthog" else f"../../demo/{r['dir']}/index.html"
        kind = "Rule stated by the project" if r["tag"].startswith("rule") else "Our reading of its folders"
        rows += (f'<tr><td class="proj"><a href="{href}">{E(r["name"])}</a></td><td class="n"><span class="bar" style="width:{max(1, r["n"] / mx * 48):.0f}px"></span>{r["n"]}</td>'
                 f'<td class="rule">{E(r["rule"])}<small>{kind}: <span class="mono">{E(r["src"])}</span></small></td>'
                 f'<td class="n">{r["mods"]}</td><td class="n"><a href="https://github.com/{r["repo"]}/commit/{r["sha"]}">{r["sha"]}</a></td></tr>')
    gbody = f"""<div class="page">
{a_top("index")}
<h1>Imports that break the layer rules of 18 open-source projects</h1>
<p class="sub">code-strata checks a codebase against its own layer rules. You write the layers in <code>layers.json</code>; it scans the imports (Python, JavaScript/TypeScript, Go) and lists each one that crosses a rule. Each project below was scanned at a fixed commit, and its page lists every breaking import.</p>
<div class="cmd">/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal</div>
<p class="sub">{N(TOT_MODS)} modules scanned, {N(TOT_BREAKS)} imports that break a rule. A count is for the maintainers to judge; it is not a verdict on the code.</p>
<table class="gal" style="margin-top:28px"><thead><tr><th class="l">Project</th><th>Breaks</th><th class="l">Rule</th><th>Modules</th><th>Commit</th></tr></thead><tbody>{rows}</tbody></table>
<footer>Each count is import lines, not components. Fixing one means moving the import behind an allowed layer, or allowing the pair in <code>layers.json</code>. Many breaks are deliberate: type-only imports, legacy exceptions. Not in this list: <a href="../../sample/index.html">a synthetic sample repo</a>. Static mock, direction A.</footer>
</div>"""
    (D / "a" / "index.html").write_text(page("code-strata: layer breaks in 18 open-source projects", A_CSS, gbody))


# =============== DIRECTION B ===============
B_CSS = """
:root{--ink:#1d1f21;--mute:#6b6f73;--paper:#f6f5f0;--rule:#cfcdc4;--accent:#00b8d9;--link:#00677b;--break:#b42318;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:13px/1.5 "IBM Plex Mono",ui-monospace,Menlo,monospace}
.page{max-width:90ch;margin:0 auto;padding:16px 16px 64px}
a{color:var(--link)}
pre{margin:0;font:inherit;white-space:pre;overflow-x:auto}
.h{font-weight:500;margin:26px 0 4px}
.h::after{content:"";display:block;border-bottom:1px solid var(--ink);margin-top:2px}
.dim{color:var(--mute)}
.brk{color:var(--break);font-weight:500}
.bar{letter-spacing:-.05em}
.bar.r{color:var(--break)}
.status{position:sticky;bottom:0;background:var(--ink);color:var(--paper);padding:3px 16px;font-size:12px;display:flex;justify-content:space-between;gap:12px}
.status a{color:var(--paper)}
input{font:inherit;border:0;border-bottom:1px solid var(--ink);background:transparent;color:var(--ink);width:24ch;padding:0;outline:0}
input:focus{background:#fff}
.list{overflow:auto;max-height:26em;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.list div{white-space:pre}
.q{margin:0 0 4px}
.wrap{white-space:pre-wrap;overflow-wrap:anywhere}
@media(max-width:640px){body{font-size:12px}.page{padding:12px}}
"""


def bar(n, mx, width, cls=""):
    k = max(1, round(n / mx * width))
    return f'<span class="bar {cls}">{"█" * k}</span>'


def build_b():
    mx = P["by_pkg"][0][1]
    lay = ""
    for a, cells in matrix_rows():
        lay += f"{a:<10}{N(P['band_modules'][a]):>7} "
        for b, n, k in cells:
            t = f"{N(n):>9}" if n else f"{'-':>9}"
            lay += f'<span class="brk">{t}</span>' if k == "break" else (f'<span class="dim">{t}</span>' if k == "same" else t)
        lay += "\n"
    hdr = f"{'':<10}{'modules':>7} " + "".join(f"{b:>9}" for b in BANDS)
    l1 = "core --652--> facade --2,097--> internals"
    c2 = l1.index("internals") + 4
    l2 = " +" + "-" * 13 + " 580 X " + "-" * (c2 - 2 - 13 - 7) + "+"
    diag = l1 + "\n │" + " " * (c2 - 2) + "▲\n" + l2.replace("580 X", '<span class="brk">580 X</span>')
    pkl = "".join(f"{short(k):<20}{n:>4} {bar(n, mx, 20, 'r')}\n" for k, n in P["by_pkg"][:10])
    prl = "".join(f"{k:<20}{n:>4} {bar(n, mx, 20, 'r')}\n" for k, n in P["by_prod"][:10])
    lines = "".join(f"<div>{E(s)}\n    → {E(t)}</div>" for s, t in imports_rows())
    lines = "".join(f'<div data-l="{E(s)} {E(t)}">{E(s)} <span class="dim">→</span> {E(t)}</div>' for s, t in imports_rows())
    body = f"""<div class="page">
<pre>$ python3 -m code_strata build . \\
    --config examples/posthog/layers.json \\
    --modules examples/posthog/modules.json

code-strata 0.2.0   PostHog/posthog @ <a href="https://github.com/PostHog/posthog/commit/{SHA}">f03d255</a>
python · 17,657 modules · 4 layers</pre>

<div class="h">RULE</div>
<div class="wrap q">"{E(RULE)}"</div>
<pre><a href="{SRC}#L415">products/architecture.md:415</a></pre>
<div class="wrap q"><a href="{SRC}#L348">:348</a> "{E(RULE2)}"</div>
<pre class="dim">core may import facade and routes.py, not internals.
imports between two products are not judged.</pre>

<div class="h">RESULT</div>
<pre><span class="brk">580 imports break the rule</span>   (of 23,735 that cross layers)
from 254 core modules into 263 product modules
498 go into the 48 products PostHog's own
baseline lists as not yet isolated.
98 imports unresolved (excluded dirs).</pre>

<div class="h">LAYERS   imports, row → column</div>
<pre>{hdr}
{lay}</pre>
<pre class="dim">red: pair not allowed.  dim: same layer.</pre>

<div class="h">PATH</div>
<pre>{diag}</pre>
<pre class="dim">core → facade is the sanctioned path (652).
580 go around it.</pre>

<div class="h">STARTING IN (core, top 10 of 24)</div>
<pre>{pkl}</pre>
<div class="h">LANDING IN (products, top 10 of 42)</div>
<pre>{prl}</pre>

<div class="h">ALL 580</div>
<pre class="dim">filter: <input id="f" placeholder="e.g. cohorts" autocomplete="off"> <span id="c">580</span> shown</pre>
<div class="list" id="l" style="font-size:12px">{lines}</div>

<div class="h">NOT SEEN BY THIS SCAN</div>
<pre class="wrap dim">if TYPE_CHECKING imports are skipped.
Django apps.get_model / INSTALLED_APPS and
load_product_modules are not import edges.
ee/ is not scanned.</pre>
</div>
<div class="status"><span>posthog.txt  580/580</span><span><a href="index.html">index</a> · <a href="{GH}">source</a></span></div>
<script>
var f=document.getElementById("f"),l=document.getElementById("l").children,c=document.getElementById("c");
f.oninput=function(){{var q=f.value.toLowerCase(),n=0;for(var i=0;i<l.length;i++){{var m=l[i].dataset.l.toLowerCase().indexOf(q)>=0;l[i].style.display=m?"":"none";n+=m}}c.textContent=n}};
</script>"""
    (D / "b").mkdir(exist_ok=True)
    (D / "b" / "posthog.html").write_text(page("PostHog: 580 imports from core into product internals · code-strata", B_CSS, body))
    mxg = G[0]["n"]
    rows = ""
    for r in G:
        href = "posthog.html" if r["dir"] == "posthog" else f"../../demo/{r['dir']}/index.html"
        kind = "stated" if r["tag"].startswith("rule") else "reading"
        rows += (f'<div class="row"><pre><span class="brk">{r["n"]:>4}</span> <a href="{href}">{E(r["name"])}</a>{" " * (15 - len(r["name"]))}{r["mods"]:>7}  {r["sha"]}  {kind}\n'
                 f'<span class="dim">     {E(r["src"])}</span></pre><div class="wrap dim" style="padding-left:5ch">{E(r["rule"])}</div></div>')
    gb = f"""<div class="page">
<pre>code-strata

18 projects · {N(TOT_MODS)} modules</pre>
<pre><span class="brk">{N(TOT_BREAKS)}</span> breaking imports</pre>
<div class="h">ABOUT</div>
<div class="wrap">code-strata checks a codebase against its own layer rules. You write the layers in layers.json; it scans imports (Python, JS/TS, Go) and lists each one that crosses a rule. Each entry is a project scanned at a fixed commit.</div>
<pre class="dim">/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal</pre>
<div class="h">PROJECTS   breaks  project        modules  commit   rule</div>
<div style="margin-top:6px">{rows}</div>
<div class="h">NOTES</div>
<pre class="wrap dim">stated   = a rule the project writes down itself
reading  = our reading of its folders or manifests
Counts are import lines, for the maintainers to judge.
Not in the list: a synthetic sample repo.</pre>
</div>
<div class="status"><span>index.txt</span><span><a href="posthog.html">posthog</a> · <a href="{GH}">source</a></span></div>"""
    gb = gb.replace('<div class="row">', '<div style="margin:0 0 8px">')
    (D / "b" / "index.html").write_text(page("code-strata: layer breaks in 18 open-source projects", B_CSS, gb))


# =============== DIRECTION C ===============
C_CSS = """
:root{--ink:#1b1a17;--mute:#6a665c;--paper:#f5f2ea;--rule:#d6d1c4;--accent:#00b8d9;--link:#1b1a17;--break:#b42318;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 "Instrument Sans",system-ui,sans-serif}
a{color:var(--link);text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:3px}
.serif{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
.mono,.num{font-family:"IBM Plex Mono",ui-monospace,monospace;font-variant-numeric:tabular-nums}
.wrap{max-width:76rem;margin:0 auto;padding:0 16px}
.mast{border-top:4px solid var(--accent);padding:12px 0;display:flex;gap:16px;align-items:center;border-bottom:1px solid var(--ink);font-size:14px}
.mast img{width:22px;height:22px;display:block}
.mast b{font-weight:600;margin-right:auto}
.mast a{color:var(--mute);text-decoration:none}
.grid{display:grid;grid-template-columns:repeat(12,1fr);gap:0 24px}
.lede{grid-column:1/9;padding:36px 0 28px}
h1{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-weight:700;font-size:clamp(28px,4vw,44px);line-height:1.12;margin:0 0 14px;letter-spacing:-.01em}
.dek{font-size:17px;color:var(--mute);margin:0;max-width:38rem}
.rail{grid-column:1/4;border-top:1px solid var(--ink);padding-top:10px;font-size:13px;color:var(--mute)}
.rail h2,.main h2{font-size:12px;font-weight:600;margin:0 0 6px;color:var(--ink)}
.main{grid-column:4/13;border-top:1px solid var(--ink);padding:10px 0 28px}
.rail,.main{margin-top:0}
.pull{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:clamp(19px,2.2vw,25px);line-height:1.38;margin:6px 0 10px;max-width:34em}
.cite{font-size:14px;color:var(--mute);margin:0 0 6px}
.cite code{font:13px "IBM Plex Mono",monospace;color:var(--ink)}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:0 24px;margin:6px 0 0}
.facts div{border-top:1px solid var(--rule);padding:6px 0 0}
.facts b{display:block;font:500 22px/1.2 "IBM Plex Mono",monospace;font-variant-numeric:tabular-nums}
.facts b.r{color:var(--break)}
.facts span{font-size:13px;color:var(--mute);display:block}
.fig{display:block;width:100%;max-width:520px;height:auto;font-family:"Instrument Sans",sans-serif}
.fig .lab{font-size:12.5px;fill:var(--ink)}
.fig .lab .num{fill:var(--mute);font-size:11.5px}
.fig .lay{font-size:11.5px;font-weight:600;fill:var(--ink)}
.fig .lay.dim{fill:var(--mute);font-weight:400}
.figrow{display:grid;grid-template-columns:minmax(0,520px) 1fr;gap:28px;align-items:start}
.note{font-size:14px;color:var(--mute)}.note p{margin:0 0 .8em}
table{border-collapse:collapse;width:100%;font-size:14px;max-width:34rem}
th{text-align:right;font-weight:400;color:var(--mute);padding:3px 8px;border-bottom:1px solid var(--ink);font-size:13px}
th:first-child,td:first-child{text-align:left;padding-left:0}
td{padding:5px 8px;border-bottom:1px solid var(--rule);text-align:right}
td.n{font:13px "IBM Plex Mono",monospace;font-variant-numeric:tabular-nums}
td.brk{background:var(--break);color:#fff;font-weight:500}
td.same{color:#a29d90}td.zero{color:#a29d90}
.lst{margin:0;padding:0;list-style:none;font-size:14px}
.lst li{display:grid;grid-template-columns:11rem 3ch 1fr;gap:0 10px;align-items:center;padding:3px 0;border-bottom:1px solid var(--rule)}
.lst .num{text-align:right;font-size:13px}
.lst i{display:block;max-width:100%;height:8px;background:var(--break)}
.half{display:grid;grid-template-columns:1fr 1fr;gap:0 32px}
.imp{font:12.5px/1.45 "IBM Plex Mono",monospace}
.imp div{padding:3px 0;border-bottom:1px solid var(--rule);overflow-wrap:anywhere}
.imp div em{font-style:normal;color:var(--mute)}
details summary{cursor:pointer;margin-top:10px;font-size:14px}
.cmd{font:13px/1.5 "IBM Plex Mono",monospace;background:#ebe7da;padding:8px 12px;overflow-x:auto;white-space:pre;margin:0 0 6px}
footer{grid-column:4/13;font-size:13px;color:var(--mute);padding:16px 0 56px;border-top:1px solid var(--ink)}
.ent{display:grid;grid-template-columns:1fr 6ch;gap:0 16px;padding:12px 0 10px;border-bottom:1px solid var(--rule)}
.ent h3{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:22px;margin:0;line-height:1.2}
.ent h3 a{text-decoration:none}.ent h3 a:hover{text-decoration:underline}
.ent .c{font:500 20px "IBM Plex Mono",monospace;font-variant-numeric:tabular-nums;text-align:right;color:var(--break)}
.ent p{margin:3px 0 0;font-size:15px}
.ent .m{font-size:12.5px;color:var(--mute);margin-top:3px}
.ent .bl{grid-column:1/-1;height:5px;background:var(--break);margin-top:8px}
@media(max-width:900px){
 .lede,.rail,.main,footer{grid-column:1/-1}.rail{margin-top:0}.facts{grid-template-columns:1fr 1fr}.figrow{grid-template-columns:1fr}.half{grid-template-columns:1fr}
}
@media(max-width:640px){.lst li{grid-template-columns:8.5rem 3ch 1fr}}
"""


def c_mast():
    return (f'<div class="wrap"><div class="mast"><img src="../../img/rivus-logo.svg" alt=""><b>code-strata</b>'
            f'<a href="index.html">Projects</a><a href="posthog.html">PostHog</a><a href="{GH}">Source</a></div></div>')


def build_c():
    mrows = ""
    for a, cells in matrix_rows():
        mrows += f"<tr><td>{a}</td>" + "".join(f'<td class="n {k if n else "zero"}">{N(n) if n else "–"}</td>' for b, n, k in cells) + "</tr>"
    head = "".join(f"<th>{b}</th>" for b in BANDS)
    mx = P["by_pkg"][0][1]
    lst = lambda xs, f, w: "".join(f'<li><span>{E(f(k))}</span><span class="num">{n}</span><i style="width:{n / mx * w:.0f}%"></i></li>' for k, n in xs)
    imps = "".join(f"<div>{E(s)} <em>→</em> {E(t)}</div>" for s, t in imports_rows())
    body = f"""{c_mast()}
<div class="wrap"><div class="grid">
<div class="lede"><h1>PostHog’s core reaches into product internals 580 times</h1>
<p class="dek">Scan at commit <span class="mono">f03d255</span>: 17,657 Python modules, four layers. These imports cross the rule as written; for PostHog’s maintainers to judge, not bugs.</p></div>

<div class="rail"><h2>The rule</h2><p class="cite"><a href="{SRC}#L415"><code>products/architecture.md</code>:415</a><br>commit <code>f03d255</code></p></div>
<div class="main"><p class="pull">“{E(RULE)}”</p>
<p class="cite">Line 348 adds: “{E(RULE2)}” Read as layers: <b>core</b> may import a facade, not <b>internals</b>. Imports between two products are not judged.</p></div>

<div class="rail"><h2>The count</h2></div>
<div class="main"><div class="facts">
<div><b class="r">580</b><span>imports break the rule</span></div>
<div><b>254 → 263</b><span>core modules → product modules</span></div>
<div><b>498</b><span>go into the 48 products PostHog’s baseline lists as not yet isolated</span></div>
<div><b>23,735</b><span>imports cross between layers</span></div></div></div>

<div class="rail"><h2>The picture</h2><div class="note"><p><b>Figure.</b> Each band’s height is its import count. Left: core packages. Right: products. The facade layer sits between them; no break uses it.</p></div></div>
<div class="main"><div class="figrow"><figure style="margin:0">{flow_figure()}</figure>
<div class="note"><p>124 of the 580 start in <span class="mono">posthog.api</span> and 120 in <span class="mono">posthog.temporal</span>; 64 of the temporal ones land in <span class="mono">ai_observability</span>.</p><p>What core reaches for: <span class="mono">backend.models</span> 286, <span class="mono">backend.presentation</span> 37, <span class="mono">backend.hogql_queries</span> 34.</p></div></div></div>

<div class="rail"><h2>Layer pairs</h2></div>
<div class="main"><table><thead><tr><th>from \\ to</th>{head}</tr></thead><tbody>{mrows}</tbody></table></div>

<div class="rail"><h2>Largest sources and targets</h2></div>
<div class="main"><div class="half"><ul class="lst">{lst(P["by_pkg"][:10], short, 100)}</ul><ul class="lst">{lst(P["by_prod"][:10], lambda k: k, 100 * 1.0)}</ul></div></div>

<div class="rail"><h2>Every import</h2></div>
<div class="main"><div class="imp">{imps[:0]}{"".join(f"<div>{E(s)} <em>→</em> {E(t)}</div>" for s, t in imports_rows()[:10])}</div>
<details><summary>Show the other 570</summary><div class="imp">{"".join(f"<div>{E(s)} <em>→</em> {E(t)}</div>" for s, t in imports_rows()[10:])}</div></details></div>

<div class="rail"><h2>Method</h2></div>
<div class="main"><p class="note">Imports under <code>if TYPE_CHECKING:</code> are skipped. Django model lookups and PostHog’s by-name product loading are not import edges. <code>ee/</code> is not scanned. 98 imports were unresolved.</p>
<div class="cmd">python3 -m code_strata build . --config examples/posthog/layers.json --modules examples/posthog/modules.json</div></div>
<footer>Static mock, direction C.</footer>
</div></div>"""
    (D / "c").mkdir(exist_ok=True)
    (D / "c" / "posthog.html").write_text(page("PostHog: 580 imports from core into product internals · code-strata", C_CSS, body))
    ents = ""
    mxg = G[0]["n"]
    for r in G:
        href = "posthog.html" if r["dir"] == "posthog" else f"../../demo/{r['dir']}/index.html"
        kind = "stated by the project" if r["tag"].startswith("rule") else "our reading"
        ents += (f'<div class="ent"><h3><a href="{href}">{E(r["name"])}</a></h3><div class="c">{r["n"]}</div>'
                 f'<p>{E(r["rule"])}</p><div></div><div class="m" style="grid-column:1/-1">{kind} · <span class="mono">{E(r["src"])}</span> · {r["mods"]} modules · '
                 f'<a href="https://github.com/{r["repo"]}/commit/{r["sha"]}" class="mono">{r["sha"]}</a></div>'
                 f'<div class="bl" style="width:{max(.5, r["n"] / mxg * 100):.1f}%"></div></div>')
    ents = ents.replace('<p>', '<p style="grid-column:1/-1">').replace('<div></div>', '')
    gb = f"""{c_mast()}
<div class="wrap"><div class="grid">
<div class="lede"><h1>Where 18 open-source projects break their own layer rules</h1>
<p class="dek">code-strata checks a codebase against the layers you write down. It scans imports (Python, JavaScript/TypeScript, Go) and lists each one that crosses a rule. Every project here was scanned at a fixed commit.</p></div>
<div class="rail"><h2>Install</h2><div class="cmd">/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal</div>
<p style="margin-top:14px"><span class="mono">{N(TOT_MODS)}</span> modules,<br><span class="mono">{N(TOT_BREAKS)}</span> breaking imports.<br>Bars share one scale.</p></div>
<div class="main"><h2>By number of breaking imports</h2>{ents}</div>
<footer>Each count is import lines, not components, and is for the maintainers to judge. Many breaks are deliberate: type-only imports, legacy exceptions. Not listed: <a href="../../sample/index.html">a synthetic sample repo</a>. Static mock, direction C.</footer>
</div></div>"""
    (D / "c" / "index.html").write_text(page("code-strata: layer breaks in 18 open-source projects", C_CSS, gb))


build_a(); build_b(); build_c()
print("ok")
