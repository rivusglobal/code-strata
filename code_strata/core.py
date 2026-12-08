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
    """The page's data: modules, their boxes, and every import that crosses a layer (as index pairs)."""
    mods = scan["modules"]
    band = place(mods, cfg)
    depth = cfg.component_depth
    per = collections.Counter((comp(m, depth), band[m]) for m in mods)

    def node_of(m: str) -> str:
        c, b = comp(m, depth), band[m]
        return f"{c} -> {b}" if per[(c, b)] >= cfg.fold_below else f"~small {m.split('.')[0]} -> {b}"

    order = {b: i for i, b in enumerate(cfg.bands)}
    node_ids: dict[str, int] = {}
    nodes: list[dict] = []

    def node(m: str) -> int:
        nid = node_of(m)
        if nid not in node_ids:
            node_ids[nid] = len(nodes)
            nodes.append({"c": nid.split(" -> ")[0], "b": order[band[m]], "files": 0})
        return node_ids[nid]

    for m in mods:
        nodes[node(m)]["files"] += 1
    mod_index: dict[str, int] = {}
    mod_names: list[str] = []
    mod_node: list[int] = []

    def mod(m: str) -> int:
        if m not in mod_index:
            mod_index[m] = len(mod_names)
            mod_names.append(m)
            mod_node.append(node(m))
        return mod_index[m]

    imps: list[int] = []
    same: collections.Counter = collections.Counter()
    for s, info in mods.items():
        for t in info["imports"]:
            if band[s] == band[t]:
                same[band[s]] += 1
            else:
                imps += [mod(s), mod(t)]
    pairs: collections.Counter = collections.Counter()
    worst: dict[tuple[int, int], list] = {}
    for k in range(0, len(imps), 2):
        s, t = imps[k], imps[k + 1]
        bs, bt = band[mod_names[s]], band[mod_names[t]]
        if bt in cfg.allow[bs]:
            continue
        pairs[(bs, bt)] += 1
        e = worst.setdefault((mod_node[s], mod_node[t]), [0, f"{mod_names[s]} -> {mod_names[t]}"])
        e[0] += 1
    band_n = collections.Counter(band.values())
    return {
        "name": cfg.name,
        "order": cfg.bands,
        "allow": cfg.allow,
        "bandN": {b: band_n[b] for b in cfg.bands},
        "same": {b: same[b] for b in cfg.bands},
        "nodes": nodes,
        "mods": mod_names,
        "modNode": mod_node,
        "imps": imps,
        "tot": len(imps) // 2,
        "viol": sum(pairs.values()),
        "W": [[s, t, n] for (s, t), n in pairs.most_common()],
        "worst": sorted(([nodes[a]["c"], nodes[b]["c"], n, ex] for (a, b), (n, ex) in worst.items()), key=lambda r: -r[2])[:5],
        "modules": len(mods),
        "comps": len({n["c"] for n in nodes if not n["c"].startswith("~")}),
        "external": scan.get("external", 0),
        "unresolved": scan.get("unresolved", 0),
        "unresolvedExamples": scan.get("unresolved_examples", []),
        "language": cfg.language or scan.get("scanner", ""),
        "rule": cfg.rule,
        "source": cfg.source,
        "map": cfg.map,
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


def render(data: dict, cfg: Config, meta: dict | None = None) -> str:
    """One self-contained page: the rule, the count, a figure, the layer matrix and every breaking import.

    meta (all optional): title (short project name), pageTitle, repo, sha, src, srcLabel, tag, example, home,
    synthetic, head (extra <head> tags), own and ownButton (HTML of the "check your own repo" block).
    """
    meta = {"title": cfg.name, **(meta or {})}
    title, parts = html_lib.escape(meta["title"]), html_lib.escape(", ".join(data["order"]))
    h1 = f"{title}: how its parts import each other" if cfg.map else f"{title}: {data['viol']:,} import lines break the layer rule"
    unit = "parts" if cfg.map else "layers"
    summary = (
        f"<noscript><h1>{h1}</h1><p>{data['modules']:,} modules in {len(data['order'])} {unit} ({parts}); "
        f"{data['tot']:,} imports cross between {unit}. This page needs JavaScript to list them.</p></noscript>"
    )
    values = {
        "__TITLE__": html_lib.escape(meta.get("pageTitle", f"{meta['title']} · code-strata")),
        "__HEAD__": meta.get("head", ""),
        "__FONTS__": _font_css(),
        "__NOSCRIPT__": summary,
        "__DATA__": _json_for_script(data),
        "__META__": _json_for_script({k: v for k, v in meta.items() if k != "head"}),
    }
    return _fill((TEMPLATES / "page.html").read_text(), values)
