"""JS/TS scanner (regex, basic). Relative imports and aliases: those in layers.json plus the
`compilerOptions.paths` of <root>/tsconfig.json. A `./x.js` specifier resolves to `x.ts` or `x.tsx` (the
TypeScript ESM convention) when no `x.js` exists.

Misses: tsconfig `extends`, `baseUrl`-only imports, computed requires, and
anything a bundler resolves by convention. Module name = file path without extension, dots for slashes.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import ScanResult, iter_files

SUFFIXES = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts")
TS_FOR_JS = {".js": (".ts", ".tsx"), ".jsx": (".tsx",), ".mjs": (".mts",), ".cjs": (".cts",)}
SPEC = re.compile(
    r"""(?:(?<!@)\bimport\s+(?:[^'"()]*?\bfrom\s*)?|\bexport\s+[^'"()]*?\bfrom\s*|\brequire\s*\(\s*|\bimport\s*\(\s*)(['"])([^'"\n]+)\1"""
)
BLOCK = re.compile(r"/\*.*?\*/", re.S)
LINE = re.compile(r"^\s*//.*$", re.M)


JSONC = re.compile(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/|,(?=\s*[}\]])', re.S)


def _compiler_options(root: Path) -> dict:
    path = root / "tsconfig.json"
    if not path.exists():
        return {}
    raw = JSONC.sub(lambda m: m.group(1) or "", path.read_text(encoding="utf-8-sig"))
    try:
        return json.loads(raw).get("compilerOptions", {})
    except json.JSONDecodeError as e:
        raise SystemExit(f"{path}: cannot parse ({e}); fix it or list the aliases in layers.json") from None


def tsconfig_aliases(root: Path) -> dict[str, str]:
    """`"@/*": ["src/*"]` -> {"@/": "src/"}, relative to baseUrl. First target of each pattern ending in `*`; a target like
    `src/*.ts` drops the extension, since resolution tries every suffix."""
    opts = _compiler_options(root)
    base = opts.get("baseUrl", ".")
    return {
        pat[:-1]: Path(base, targets[0].rpartition("*")[0]).as_posix()
        for pat, targets in opts.get("paths", {}).items()
        if pat.endswith("*") and pat != "*" and targets and targets[0].rpartition("*")[2] in ("", *SUFFIXES)
    }


def tsconfig_exact(root: Path) -> dict[str, str]:
    """`"@pkg/core": ["packages/core/src/index.ts"]` -> {"@pkg/core": "packages/core/src/index.ts"}: first target of each
    pattern without a `*`, matched only when the import is exactly that specifier."""
    opts = _compiler_options(root)
    base = opts.get("baseUrl", ".")
    return {
        pat: Path(base, targets[0]).as_posix()
        for pat, targets in opts.get("paths", {}).items()
        if "*" not in pat and targets and "*" not in targets[0]
    }


def _name(path: Path, base: Path) -> str:
    parts = list(path.relative_to(base).with_suffix("").parts)
    if parts[-1] == "index" and len(parts) > 1:
        parts.pop()
    return ".".join(p.replace(".", "_") for p in parts)


def specifiers(source: str) -> list[str]:
    return [m.group(2) for m in SPEC.finditer(LINE.sub("", BLOCK.sub("", source)))]


def scan(root: Path, exclude: list[str], roots: list[str], aliases: dict[str, str]) -> ScanResult:
    by_path: dict[Path, str] = {}
    for r in roots:
        base = (root / r).resolve()
        for path in iter_files(base, SUFFIXES, exclude):
            by_path[path.resolve()] = _name(path, base)
    aliases = {**tsconfig_aliases(root), **aliases}
    exact = tsconfig_exact(root)
    result = ScanResult()
    for path, module in sorted(by_path.items(), key=lambda kv: kv[1]):
        edges: set[str] = set()
        for spec in specifiers(path.read_text(encoding="utf-8", errors="replace")):
            # a bare package name as alias ("react") matches itself and "react/x", not "react-dom"
            alias = next((a for a in sorted(aliases, key=len, reverse=True)
                          if spec.startswith(a) and (not a[-1].isalnum() or spec[len(a):][:1] in ("", "/"))), None)
            if spec.startswith("."):
                target = (path.parent / spec).resolve()
            elif spec in exact:
                target = (root / exact[spec]).resolve()
            elif alias:
                target = (root / aliases[alias] / spec[len(alias) :].lstrip("/")).resolve()
            else:
                result.external += 1
                continue
            ts_sources = [target.with_suffix(s) for s in TS_FOR_JS.get(target.suffix, ())]
            hit = next(
                (
                    c
                    for c in [target, *ts_sources, *(Path(f"{target}{s}") for s in SUFFIXES), *(target / f"index{s}" for s in SUFFIXES)]
                    if c in by_path
                ),
                None,
            )
            if hit is None:
                result.miss(module, spec)
            elif by_path[hit] != module:
                edges.add(by_path[hit])
        result.modules[module] = {"repo": root.name, "imports": sorted(edges)}
    return result
