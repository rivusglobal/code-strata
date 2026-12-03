"""code-strata CLI: init | scan | build."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__, core, scanners
from .config import DEFAULT_EXCLUDE, ConfigError, load, Config
from .init import band_stats, draft

CONFIG = "layers.json"


def _scan(root: Path, cfg_or_none: Config | None, language: str | None) -> tuple[dict, str]:
    lang = language or (cfg_or_none.language if cfg_or_none else None) or scanners.detect(root)
    exclude = cfg_or_none.exclude if cfg_or_none else DEFAULT_EXCLUDE
    roots = cfg_or_none.roots if cfg_or_none else ["."]
    aliases = cfg_or_none.aliases if cfg_or_none else {}
    res = scanners.get(lang)(root, exclude, roots, aliases)
    scan = {
        "modules": res.modules,
        "external": res.external,
        "unresolved": res.unresolved,
        "unresolved_examples": res.unresolved_examples,
        "scanner": lang,
    }
    edges = sum(len(m["imports"]) for m in res.modules.values())
    print(
        f"scan ({lang}): {len(res.modules)} modules, {edges} internal imports, "
        f"{res.external} external, {res.unresolved} unresolved"
    )
    if res.unresolved_examples:
        print("  unresolved examples:", *res.unresolved_examples[:3], sep="\n    ")
    if not res.modules or not edges:
        print("  warning: no modules or no internal imports found; check 'roots', 'language' and 'exclude'")
    return scan, lang


def _config(root: Path, path: Path | None) -> Config:
    p = path or root / CONFIG
    if not p.exists():
        raise SystemExit(f"{p} not found. Run `code-strata init {root}` to draft one.")
    return load(p, root.resolve().name)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="code-strata", description=__doc__)
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, helptext in (
        ("init", "draft a layers.json from the top-level folders"),
        ("scan", "write modules.json (the neutral import graph)"),
        ("build", "scan + place + write one HTML page"),
    ):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("path", nargs="?", type=Path, default=Path("."), help="repo root")
        p.add_argument("--config", type=Path, help=f"path to {CONFIG} (default: <path>/{CONFIG})")
        p.add_argument("--lang", choices=["python", "js", "go"], help="override language detection")
        if name == "init":
            p.add_argument("--out", type=Path, help=f"where to write (default: <path>/{CONFIG})")
            p.add_argument("--force", action="store_true", help="overwrite an existing file")
        if name == "scan":
            p.add_argument("--out", type=Path, default=Path("modules.json"))
        if name == "build":
            p.add_argument("--out", type=Path, default=Path("strata.html"))
            p.add_argument("--modules", type=Path, help="use this modules.json instead of scanning")
            p.add_argument("--max-breaks", type=int, metavar="N", help="exit 1 if more than N imports break the rules")
    args = ap.parse_args(argv)
    root = args.path.resolve()
    try:
        if args.cmd == "init":
            out = args.out or root / CONFIG
            if out.exists() and not args.force:
                raise SystemExit(f"{out} exists; pass --force to overwrite")
            scan, lang = _scan(root, None, args.lang)
            layers = draft(root.name, scan, lang, ["."])
            out.write_text(json.dumps(layers, indent=2) + "\n")
            print("bands, top (entry) first. Order is a guess: bands that mostly send imports go first.")
            for r in band_stats(layers, scan):
                where = "everything else" if r["prefixes"] == ["*"] else ", ".join(r["prefixes"])
                print(f"  {r['band']:<18} {r['modules']:>4} modules  sends {r['sent']:>4}  receives {r['received']:>4}  <- {where}")
            print(f"wrote {out}. It is a draft: check band order and the allow matrix, then run build.")
        elif args.cmd == "scan":
            scan, _ = _scan(root, _config(root, args.config), args.lang)
            args.out.write_text(json.dumps(scan))
            print(f"wrote {args.out}")
        else:
            cfg = _config(root, args.config)
            if args.modules:
                scan = json.loads(args.modules.read_text())
            else:
                scan, _ = _scan(root, cfg, args.lang)
            data = core.build_data(scan, cfg)
            args.out.write_text(core.render(data, cfg), encoding="utf-8")
            print(
                f"build: {len(data['nodes'])} boxes, {data['tot']} cross-layer imports, "
                f"{data['viol']} break the rules -> {args.out}"
            )
            for s, t, n in data["W"][:5]:
                print(f"  {s} -> {t}: {n}")
            shown = sorted((e for e in data["edges"] if e["up"]), key=lambda e: -e["n"])[:5]
            for e in shown:
                print(f"    e.g. {e['ex'][0]}  (x{e['n']} between {e['s']} and {e['t']})")
            if args.max_breaks is not None and data["viol"] > args.max_breaks:
                sys.exit(f"error: {data['viol']} breaks, more than --max-breaks {args.max_breaks}")
    except ConfigError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
