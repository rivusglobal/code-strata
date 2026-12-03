# Changelog

## Unreleased

- The README stills and the eleven tracked `examples/*/strata.html` snapshots are re-shot with the red break palette, so the poster, hero, rules panel and example pages match the live demo. The PyTorch poster source (`examples/pytorch/rings-dark.png`) is regenerated too.
- Broken rules are marked in red and labelled: the break count and the imports that cross a rule draw in red rather than the lime accent, on the rings view, the layers view and the rules matrix, in both themes. The line under the count reads "import lines that break the layer rule, from N components...", and the gallery says the number counts import lines, not components: a component can contain several, so it is not a count of badly designed components.
- Examples on three projects that are popular now, each against a rule it states itself: Langflow (49 imports from `lfx` into `langflow`, against `docs/agents/ARCHITECTURE.md`), RAGFlow (40 imports from shared web code into `src/pages`, against `web/AGENTS.md`) and OpenSRE (23 imports across its package tiers, matching its `.importlinter` debt list). Pages in the gallery. The candidates list gains the trending projects tried for these, most of which enforce their rule and scan at or near 0.
- Example: Diffusers (25 imports from modular pipeline blocks into `diffusers.pipelines`, against its own `.ai/references/modular.md`). Kubernetes' `AGENTS.md` staging rule added to the candidates list (0).

## 0.2.0 - 2026-12-01

Real projects:

- Examples on fourteen open-source projects, each with a hand-written layers.json, the commit it was run on, the import graph (`modules.json`) and what the scan misses. Each count is the number of imports that cross the rule as written, for the maintainers to judge.
  - Against a rule the project wrote itself: PostHog (580), Apache Airflow (149), Saleor (73), Hermes Agent (260), Ray (67), Univer (116), PyTorch (31 imports from `torch._inductor.runtime` back into the compiler, against its own README), Gitea (50) and Excalidraw (52).
  - Against layers read from the code: Home Assistant (48), scikit-learn (14), Apache Superset (34), Django (63, with a recording of the rings view) and Flask (6).
- `docs/real-project-candidates.md` lists every project tried, ranked by GitHub stars, with the rule found (or not) and why each was kept or dropped.
- README opens with real-project results, has a table of every example, and a section on why a break matters. VS Code is not an example.
- README media is about 0.9 MB instead of 5.7 MB: a WebP poster first, WebP stills, and GIFs at 640 px. The terminal GIF at the top (`docs/img/try-it.gif`) shows `init` and `build` on the sample.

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
- `tools/record.mjs` takes an optional story file.

## 0.1.0 - 2026-11-30

- First release: `init`, `scan`, `build`; Python (ast), JS/TS (regex) and Go (`go list`) scanners.
- One self-contained HTML page: Rings 3D tab, Layers DAG tab, live Rules editor, Trace breaks.
- Unresolved and external import counts so a weak scan is visible.
- Graphite and lime palette with neutral layer colours, embedded Instrument Sans and IBM Plex Mono, light and dark themes, one large break count, narrow-screen layout.
- Generated sample (148 modules, 6 layers, 14 planted breaks, one module that five layers import up into) and a scripted tour (GIF, mp4, webm) for the README.
- GitHub Pages demo from `docs/index.html`.
