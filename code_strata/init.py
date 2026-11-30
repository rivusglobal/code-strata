"""`init`: draft a layers.json from the folder structure and the import graph (a starting point)."""

from __future__ import annotations

import collections

from .config import DEFAULT_EXCLUDE

PALETTE = ["#EDEDEA", "#D6D8D9", "#C0C2C5", "#A9ACB0", "#93979C", "#7E8288", "#6A6E74", "#575B61"]
MAX_BANDS = 8


def _groups(modules: dict[str, dict]) -> dict[str, str]:
    """module -> folder prefix. Descends into one folder that holds most of the code (a `src/pkg`
    or single top-level package), then groups by the next level down."""
    pool = list(modules)
    for depth in (1, 2, 3, 4):
        deep = {m: ".".join(m.split(".")[:depth]) for m in pool if len(m.split(".")) > depth}
        counts = collections.Counter(deep.values())
        if len(counts) < 2:
            continue
        top, n = counts.most_common(1)[0]
        if n / len(pool) >= 0.6 and depth < 4:
            pool = [m for m in pool if m.startswith(top + ".")]
            continue
        return deep
    return {m: m.split(".")[0] for m in modules}


def draft(name: str, scan: dict, language: str, roots: list[str]) -> dict:
    mods = scan["modules"]
    group = _groups(mods)
    out: collections.Counter[str] = collections.Counter()
    inn: collections.Counter[str] = collections.Counter()
    for m, g in group.items():
        for t in mods[m]["imports"]:
            if t in group and group[t] != g:
                out[g] += 1
                inn[group[t]] += 1
    size = collections.Counter(group.values())
    ranked = sorted(size, key=lambda g: (-(out[g] / ((out[g] + inn[g]) or 1)), g))
    biggest = set(sorted(size, key=lambda g: (-size[g], g))[:MAX_BANDS])
    kept = [g for g in ranked if g in biggest]
    last = {g: g.rsplit(".", 1)[-1] for g in kept}
    names = {g: (last[g] if list(last.values()).count(last[g]) == 1 else g) for g in kept}
    bands = [{"name": names[g], "color": PALETTE[i % len(PALETTE)]} for i, g in enumerate(kept)]
    place = [{"prefix": g, "band": names[g]} for g in kept]
    if len(ranked) > len(kept) or len(group) < len(mods):
        bands.append({"name": "other", "color": PALETTE[-1]})
        place.append({"prefix": "*", "band": "other"})
    order = [b["name"] for b in bands]
    allow = {b: order[i + 1 :] for i, b in enumerate(order)}  # draft rule: imports run downward
    return {
        "name": name,
        "language": language,
        "roots": roots,
        "bands": bands,
        "allow": allow,
        "place": place,
        "component_depth": 2,
        "fold_below": 4,
        "exclude": DEFAULT_EXCLUDE,
        "_note": "Draft from folder names and import direction. Reorder bands (top = entry, bottom = foundation), then edit allow.",
    }
