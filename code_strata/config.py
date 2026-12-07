"""layers.json: the one config per repo (bands, allow matrix, placement rules)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_EXCLUDE = [
    ".git", "node_modules", "__pycache__", ".venv", "venv", "build", "dist",
    "vendor", "tests", "test", "__tests__", "*.test.*", "*.spec.*", "*_test.go",
]  # fmt: skip


class ConfigError(ValueError):
    pass


@dataclass(frozen=True)
class Config:
    name: str
    bands: list[str]  # top (entry) first, foundation last
    colors: dict[str, str]
    allow: dict[str, list[str]]
    place: list[tuple[str, str]]  # (dotted prefix or "*", band); first match wins
    component_depth: int = 2
    fold_below: int = 4
    exclude: list[str] = field(default_factory=lambda: list(DEFAULT_EXCLUDE))
    language: str | None = None
    roots: list[str] = field(default_factory=lambda: ["."])
    aliases: dict[str, str] = field(default_factory=dict)
    rule: str = ""  # the project's own words, quoted on the page
    source: str = ""  # URL of the file that says it
    map: bool = False  # parts only, no rule: nothing counts as a break

    def band_of(self, module: str) -> str | None:
        for prefix, band in self.place:
            if prefix == "*" or module == prefix or module.startswith(prefix + "."):
                return band
        return None


def load(path: Path, default_name: str) -> Config:
    raw = json.loads(path.read_text(encoding="utf-8"))
    try:
        bands = [b["name"] for b in raw["bands"]]
        colors = {b["name"]: b["color"] for b in raw["bands"]}
        is_map = bool(raw.get("map", False))
        allow = {b: [t for t in bands if t != b] if is_map else list(raw["allow"].get(b, [])) for b in bands}
        place = [(p["prefix"], p["band"]) for p in raw["place"]]
    except (KeyError, TypeError) as e:
        raise ConfigError(f"{path}: missing or malformed key {e}; see docs/config.md") from e
    odd = [b for b in bands if not re.fullmatch(r"[\w .-]+", b)]
    badc = [c for c in colors.values() if not re.fullmatch(r"#[0-9a-fA-F]{6}", c)]
    if odd or badc:
        raise ConfigError(f"{path}: band names use letters, digits, space, _ . - only {odd}; colors are #rrggbb {badc}")
    if len(set(bands)) != len(bands):
        raise ConfigError(f"{path}: duplicate band names")
    for b, targets in allow.items():
        bad = [t for t in targets if t not in bands]
        if bad:
            raise ConfigError(f"{path}: allow[{b!r}] names unknown bands {bad}")
    bad = sorted({b for _, b in place if b not in bands})
    if bad:
        raise ConfigError(f"{path}: place rules name unknown bands {bad}")
    return Config(
        name=raw.get("name", default_name),
        bands=bands,
        colors=colors,
        allow=allow,
        place=place,
        component_depth=int(raw.get("component_depth", 2)),
        fold_below=int(raw.get("fold_below", 4)),
        exclude=list(raw.get("exclude", DEFAULT_EXCLUDE)),
        language=raw.get("language"),
        roots=list(raw.get("roots", ["."])),
        aliases=dict(raw.get("aliases", {})),
        rule=str(raw.get("rule", "")),
        source=str(raw.get("source", "")),
        map=is_map,
    )
