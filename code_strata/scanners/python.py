"""Python scanner (ast). Runtime imports only: `if TYPE_CHECKING:` bodies are skipped."""

from __future__ import annotations

import ast
from pathlib import Path

from . import ScanResult, iter_files


def _module_name(path: Path, root: Path) -> str:
    parts = list(path.relative_to(root).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts.pop()
    return ".".join(parts)


def _is_type_checking(test: ast.expr) -> bool:
    return (isinstance(test, ast.Name) and test.id == "TYPE_CHECKING") or (
        isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING"
    )


def _imports(tree: ast.Module, package: str) -> list[tuple[str, list[str]]]:
    """(base module, imported names) per import statement; base is absolute."""
    found: list[tuple[str, list[str]]] = []

    def visit(node: ast.AST) -> None:
        if isinstance(node, ast.If) and _is_type_checking(node.test):
            for child in node.orelse:
                visit(child)
            return
        if isinstance(node, ast.Import):
            found.extend((a.name, []) for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                up = package.split(".") if package else []
                up = up[: len(up) - (node.level - 1)] if node.level > 1 else up
                base = ".".join([*up, *([base] if base else [])])
            found.append((base, [a.name for a in node.names]))
        for child in ast.iter_child_nodes(node):
            visit(child)

    visit(tree)
    return found


def scan(root: Path, exclude: list[str], roots: list[str], aliases: dict[str, str]) -> ScanResult:
    files: dict[str, list[Path]] = {}
    for r in roots:
        base = (root / r).resolve()
        for path in iter_files(base, (".py",), exclude):
            module = _module_name(path, base)
            if module:
                files.setdefault(module, []).append(path)
    known = set(files)
    tops = {m.split(".")[0] for m in known}
    result = ScanResult()
    for module in sorted(files):
        edges: set[str] = set()
        for path in files[module]:
            tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
            package = module if path.name == "__init__.py" else module.rpartition(".")[0]
            for base, names in _imports(tree, package):
                if base and base.split(".")[0] not in tops:
                    result.external += 1
                    continue
                # `from pkg import name`: submodule `pkg.name` if it exists, else the package itself
                wanted = [f"{base}.{n}" if base else n for n in names] or [base]
                for want in wanted:
                    target = next((c for c in (want, base) if c in known and (c == want or names)), None)
                    if target is None:
                        result.miss(module, want)
                    elif target != module:
                        edges.add(target)
        result.modules[module] = {"repo": root.name, "imports": sorted(edges)}
    return result
