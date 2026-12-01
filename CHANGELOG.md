# Changelog

## Unreleased

- Redesigned page: graphite and lime palette with neutral layer colours, embedded Instrument Sans and IBM Plex Mono, light and dark themes, one large break count, narrow-screen layout.
- Larger generated sample (148 modules, 6 layers, 14 planted breaks, one module that five layers import up into) and a scripted tour (GIF, mp4, webm) for the README.
- GitHub Pages demo from `docs/index.html`.
- `build --max-breaks N` exits 1 when more than N imports break the rules.
- JS/TS scanner reads `compilerOptions.paths` from the root tsconfig.json as aliases.
- CI runs the Go scanner against a real `go list` on a small fixture module.
- `init` prints each drafted band with its module count, imports sent and received, and the folders placed in it.
- Layers tab: the interaction hint sits in the header instead of over the first layer row.
- CI installs the package into a clean venv and runs the `code-strata` command.
- Real-project examples: Django (739 modules, 63 breaks, with a recording of the rings view) and Flask (24 modules, 6 breaks), each with a hand-written layers.json.
- Dark theme: ordinary import edges are drawn at about a third opacity instead of a tenth, so the graph is readable; README stills, Django recording and example pages re-captured.
- JS/TS scanner: a `./x.js` specifier resolves to `x.ts` / `x.tsx` (the TypeScript ESM convention), and a tsconfig `paths` target such as `./src/*.ts` is accepted. On openclaw/openclaw this takes unresolved imports from 175,501 to 4,108 and internal imports from 39,916 to 221,052.
- JS/TS scanner: a tsconfig `paths` entry without `*` (for example `"@pkg/core": ["packages/core/src/index.ts"]`) now resolves when the import is exactly that specifier.
- `tools/record.mjs` takes an optional story file.

## 0.1.0

- First release: `init`, `scan`, `build`; Python (ast), JS/TS (regex) and Go (`go list`) scanners.
- One self-contained HTML page: Rings 3D tab, Layers DAG tab, live Rules editor, Trace breaks.
- Unresolved and external import counts so a weak scan is visible.
