"""Extract the PostHog figures the mockups need from the checked-in import graph.
usage: python3.13 docs/design/extract.py > docs/design/posthog.json   (run from the repo root)"""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, ".")
from code_strata import core
from code_strata.config import load

cfg = load(Path("examples/posthog/layers.json"), "posthog")
scan = json.loads(Path("examples/posthog/modules.json").read_text())
mods = scan["modules"]
band = core.place(mods, cfg)
mat = collections.Counter()
pk_prod = collections.Counter()
by_pkg = collections.Counter(); by_prod = collections.Counter(); by_dst = collections.Counter()
breaks = []
for s, info in mods.items():
    for t in info["imports"]:
        mat[(band[s], band[t])] += 1
        if band[t] not in cfg.allow[band[s]] and band[s] != band[t]:
            pkg = ".".join(s.split(".")[:2]); prod = t.split(".")[1] if t.startswith("products.") else t
            dst = ".".join(t.split(".")[2:4]) if t.startswith("products.") else t
            pk_prod[(pkg, prod)] += 1; by_pkg[pkg] += 1; by_prod[prod] += 1; by_dst[dst] += 1
            breaks.append([s, t])
out = {
    "bands": cfg.bands,
    "band_modules": collections.Counter(band.values()),
    "matrix": {f"{a}>{b}": n for (a, b), n in sorted(mat.items())},
    "allow": cfg.allow,
    "total_cross": sum(n for (a, b), n in mat.items() if a != b),
    "n_breaks": len(breaks),
    "src_modules": len({s for s, _ in breaks}), "dst_modules": len({t for _, t in breaks}),
    "by_pkg": by_pkg.most_common(), "by_prod": by_prod.most_common(), "by_dst": by_dst.most_common(8),
    "pairs": [[a, b, n] for (a, b), n in pk_prod.most_common()],
    "unresolved": scan["unresolved"],
    "breaks": sorted(breaks),
}
json.dump(out, sys.stdout, indent=0)
