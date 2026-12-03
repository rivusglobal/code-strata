"""Placement + diagram data: modules.json + Config -> the dict the HTML pages embed."""

from __future__ import annotations

import collections
import html as html_lib
import base64
import json
import re
from pathlib import Path

from .config import Config

TEMPLATES = Path(__file__).parent / "templates"
FONTS = Path(__file__).parent / "fonts"
FACES = [("Instrument Sans", 400, "instrument-sans-latin-400-normal"), ("Instrument Sans", 600, "instrument-sans-latin-600-normal"), ("IBM Plex Mono", 400, "ibm-plex-mono-latin-400-normal"), ("IBM Plex Mono", 500, "ibm-plex-mono-latin-500-normal")]
EXAMPLES = 3


class UnplacedError(SystemExit):
    pass


def place(modules: dict[str, dict], cfg: Config) -> dict[str, str]:
    band = {m: cfg.band_of(m) for m in modules}
    unplaced = sorted(m for m, b in band.items() if b is None)
    if unplaced:
        raise UnplacedError(
            f"{len(unplaced)} modules match no placement rule (nothing is defaulted), first: "
            f"{unplaced[:15]}\nAdd a rule to layers.json 'place', or run `code-strata init`."
        )
    return {m: b for m, b in band.items() if b is not None}


def comp(module: str, depth: int) -> str:
    return ".".join(module.split(".")[:depth])


def build_data(scan: dict, cfg: Config) -> dict:
    mods = scan["modules"]
    band = place(mods, cfg)
    depth = cfg.component_depth
    per = collections.Counter((comp(m, depth), band[m]) for m in mods)
    ways = collections.Counter(c for c, _ in per)

    def node_of(m: str) -> str:
        c, b = comp(m, depth), band[m]
        return f"{c} -> {b}" if per[(c, b)] >= cfg.fold_below else f"~small {m.split('.')[0]} -> {b}"

    nodes: dict[str, dict] = {}
    for m, info in mods.items():
        nid = node_of(m)
        n = nodes.setdefault(
            nid, {"id": nid, "c": nid.split(" -> ")[0], "band": band[m], "mods": [], "repos": set()}
        )
        n["mods"].append(m)
        n["repos"].add(info["repo"])
    for n in nodes.values():
        n["mods"].sort()
        n["files"] = len(n["mods"])
        n["repo"] = ", ".join(sorted(n.pop("repos")))
        n["split"] = sorted({b for (c, b) in per if c == n["c"] and b != n["band"]})

    edges: dict[tuple[str, str], dict] = collections.defaultdict(lambda: {"n": 0, "ex": []})
    total = 0
    for s, info in mods.items():
        for t in info["imports"]:
            if band[s] != band[t]:
                total += 1
            a, b = node_of(s), node_of(t)
            if a == b:
                continue
            e = edges[(a, b)]
            e["n"] += 1
            if len(e["ex"]) < EXAMPLES:
                e["ex"].append(f"{s} -> {t}")
    allow = cfg.allow
    out_edges, breaks = [], collections.Counter()
    for (a, b), e in edges.items():
        sb, tb = nodes[a]["band"], nodes[b]["band"]
        up = sb != tb and tb not in allow[sb]
        if up:
            breaks[(sb, tb)] += e["n"]
        out_edges.append({"s": a, "t": b, "n": e["n"], "up": up, "ex": e["ex"]})
    band_n = collections.Counter(band.values())
    comps = {n["c"] for n in nodes.values() if not n["c"].startswith("~")}
    return {
        "name": cfg.name,
        "nodes": sorted(nodes.values(), key=lambda n: n["id"]),
        "edges": out_edges,
        "W": [[s, t, c] for (s, t), c in breaks.most_common()],
        "bandN": {b: band_n[b] for b in cfg.bands},
        "allow": allow,
        "tot": total,
        "viol": sum(breaks.values()),
        "modules": len(mods),
        "comps": len(comps),
        "splits": sum(1 for c in comps if ways[c] > 1),
        "external": scan.get("external", 0),
        "unresolved": scan.get("unresolved", 0),
        "unresolvedExamples": scan.get("unresolved_examples", []),
        "order": cfg.bands,
    }


def _fill(text: str, values: dict[str, str]) -> str:
    """One pass, so a substituted value (a module or project name) is never scanned for placeholders."""
    return re.sub(r"__[A-Z_]+__", lambda m: values.get(m.group(0), m.group(0)), text)


def _font_css() -> str:
    return "\n".join(
        f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{base64.b64encode((FONTS / (f + '.woff2')).read_bytes()).decode()}) format('woff2')}}"
        for fam, w, f in FACES
    )


def _json_for_script(data: object) -> str:
    return json.dumps(data).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def render(data: dict, cfg: Config) -> str:
    """One self-contained page: Rings tab (default) + Layers tab, sharing the rules panel."""
    rules_html, rules_js = (TEMPLATES / "rules_snippet.html").read_text().split("<!--JS-->")
    values = {
        "__RULES_HTML__": rules_html,
        "__RULES_JS__": rules_js,
        "__COL__": _json_for_script(cfg.colors),
        "__NAME__": html_lib.escape(cfg.name),
        "__FONTS__": _font_css(),
    }

    # shortcut: the Rings tab never reads n.mods (the module lists are most of the bytes), so it gets the graph without them
    rings_data = {**data, "nodes": [{k: v for k, v in n.items() if k != "mods"} for n in data["nodes"]]}

    def page(filename: str, data: dict) -> str:
        v = {**values, "__DATA__": _json_for_script(data)}
        return _fill(_fill((TEMPLATES / filename).read_text(), {"__RULES_HTML__": rules_html, "__RULES_JS__": rules_js}), v)

    frames = {
        "__RINGS__": html_lib.escape(page("radial_template.html", rings_data)),
        "__LAYERS__": html_lib.escape(page("layers_template.html", data)),
        "__NAME__": values["__NAME__"],
        "__FONTS__": values["__FONTS__"],
    }
    return _fill((TEMPLATES / "combined_template.html").read_text(), frames)
