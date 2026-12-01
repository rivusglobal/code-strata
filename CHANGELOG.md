# Changelog

## Unreleased

- Examples checked against a rule each project wrote itself: Hermes Agent (260 crossings of its core/plugin boundary), Univer (116 imports up its per-plugin folder order) and Ray (67 imports from its libraries into `ray._private`). `docs/real-project-candidates.md` now ranks every project tried by GitHub stars.

## 0.2.0 - 2026-12-01

Real projects:

- Examples on eight open-source projects, each with a hand-written layers.json, the commit it was run on, the import graph (`modules.json`) and what the scan misses: PyTorch (31 imports from `torch._inductor.runtime` back into the compiler, against its own README), Home Assistant (48), Gitea (50 against its own stated rule), scikit-learn (14), Excalidraw (52), Apache Superset (34), Django (63, with a recording of the rings view) and Flask (6).
- README opens with real-project results, has a table of every example, and a section on why a break matters.

Command line:

- `build --max-breaks N` exits 1 when more than N imports break the rules, so it can run in CI.
- `init` prints each drafted band with its module count, imports sent and received, and the folders placed in it.

Scanners:

- JS/TS reads `compilerOptions.paths` from the root tsconfig.json as aliases, including entries without `*` (for example `"@pkg/core": ["packages/core/src/index.ts"]`) and targets with an extension such as `./src/*.ts`.
- JS/TS resolves a `./x.js` specifier to `x.ts` / `x.tsx` (the TypeScript ESM convention). On openclaw/openclaw this takes unresolved imports from 175,501 to 4,108.
- CI runs the Go scanner against a real `go list` on a small fixture module.

Page:

- Dark theme draws ordinary import edges at about a third opacity instead of a tenth, so the graph is readable.
- Layer names are shown in lowercase.
- Layers tab: the interaction hint sits in the header instead of over the first layer row.

Packaging:

- Ready for PyPI as `code-strata`: full metadata (license expression, classifiers, project URLs), and a `publish` workflow that uploads with Trusted Publishing when a GitHub release is published. See RELEASING.md.
- CI installs the package into a clean venv and runs the `code-strata` command.
- README links and images use absolute URLs so they also work on PyPI.
- `tools/record.mjs` takes an optional story file; `tools/try-it.mjs` records the terminal GIF at the top of the README.

## 0.1.0 - 2026-11-30

- First release: `init`, `scan`, `build`; Python (ast), JS/TS (regex) and Go (`go list`) scanners.
- One self-contained HTML page: Rings 3D tab, Layers DAG tab, live Rules editor, Trace breaks.
- Unresolved and external import counts so a weak scan is visible.
- Graphite and lime palette with neutral layer colours, embedded Instrument Sans and IBM Plex Mono, light and dark themes, one large break count, narrow-screen layout.
- Generated sample (148 modules, 6 layers, 14 planted breaks, one module that five layers import up into) and a scripted tour (GIF, mp4, webm) for the README.
- GitHub Pages demo from `docs/index.html`.
