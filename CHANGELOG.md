# Changelog

## Unreleased

- Correction: the PyTorch check was wrong. The sentence it quoted is about the code Inductor generates, not about the files in `torch/_inductor/runtime`. PyTorch is now an import map.
- Every other rule check was re-read against its source. Apache Airflow is now an import map (its core hook forbids only new imports, and every Task SDK import counted is exempt from the SDK hook). Four counts were narrowed to honour exceptions the source states: PostHog 580 to 449, RAGFlow 40 to 27, Diffusers 25 to 21, OpenSRE 23 to 19. The gallery has 10 rule checks (1,131 breaking import lines) and 32 maps. The 0.2.0 entry below keeps the numbers as released.
- The README opens with Hermes Agent.
- "Copy rules as JSON", "Reset to layers.json" and "Show the first 10 only" no longer show when they have nothing to do.
- Every gallery and demo page has a "Check your own repo" button on the first screen, with copy buttons for the two plugin install lines and the prompt, and the same block near the end. Pages the CLI builds do not have it.
- Figure names no longer repeat: small folders are named after their parent ("other agent"), and folders that share a name get their path or layer.
- Six pages whose layers were our own reading, not a rule the project states (Django, Home Assistant, Excalidraw, Apache Superset, scikit-learn, Flask), are now import maps. The Gitea page now quotes the rule it checks.
- The Home Assistant graph now includes the `script` and `brands` integrations and `generated/`, which its excludes had dropped.
- 24 import maps of well-known repositories (which top-level folders or packages import which, with no rule checked). `layers.json` takes `"map": true` to draw one.
- The gallery is one list ordered by GitHub stars, each entry labelled as a rule check or an import map; every card and project page says what the project is, with its star count and the date it was read.
- JS/TS: a package-name alias (`"react": "packages/react"`) now resolves `react` and `react/x` and no longer matches `react-dom`; a CSS `@import` inside a string is no longer read as an import.
- Python: a source file that starts with a byte order mark is scanned.
- The first screen of a page ends at about 80% of the window, so the rule below it shows, with a link to it under the figure. The figure caption and the sample's synthetic note moved below the rule.
- The figure is the first thing on each page and uses the full width of the first screen, with more boxes named where there is room. A Full screen button (Esc leaves it) fills the screen, with an overlay where the browser has no element full screen. The gallery opens with the figures.
- The figure zooms and pans (pinch, ctrl or ⌘ and scroll, drag, or the + − Reset buttons) and names more boxes as you zoom in. Pointing at or tapping an arc or curve shows what it is, and the pinned selection has its own clear button. Names no longer overlap or run off the figure, and a focused arc is highlighted instead of boxed.
- New page design. The page is a plain document on a white background: the rule quoted with its source file and commit, the count, a figure, the layer matrix, the boxes where breaks start and land, and every breaking import, with a filter box and lists that open at 10 lines. The 3D Rings view, the Layers tab, Trace breaks and the dark theme are gone; the figure replaces the rings, and pressing a curve, an arc or a red matrix cell lists its lines. "Edit rules" in the matrix replaces the Rules panel. Pages are about a quarter of their old size (PostHog 0.8 MB, was 3.4 MB).
- `tools/build_site.py` rebuilds the gallery, the sample and the 18 demo pages (with their SEO tags) from the committed graphs; `tools/check_pages.mjs` opens them all at 1280 and 390 px. The terminal GIF, the Django recording and the screen-recording tools are removed.
- `layers.json` may carry `rule` and `source`: the project's own words and the URL of the file, quoted on the page.

## 0.2.0 - 2026-12-04

Agent skill:

- code-strata is positioned as a skill you give your AI coding agent. `skills/code-strata/SKILL.md` is a loop: draft `layers.json` and confirm it with you, build, read the breaks, explain then fix or flag each, rebuild and compare.
- Install in Claude Code with `/plugin marketplace add rivusglobal/code-strata` and `/plugin install code-strata@rivusglobal`. The skill runs the code from the installed plugin, so no clone is needed.
- `build` also prints the five worst layer pairs and example imports.

Examples and gallery:

- Examples on twelve open-source projects (41,913 modules, 1,463 import lines that break a rule), each with a hand-written layers.json, the commit it was run on, the import graph (`modules.json`) and what the scan misses. Each count is the number of imports that cross the rule as written, for the maintainers to judge.
  - Each against a rule the project wrote itself: PostHog (580), Hermes Agent (260), Apache Airflow (149), Univer (116), Saleor (73), Ray (67), Gitea (50), Langflow (49), RAGFlow (40), PyTorch (31), Diffusers (25) and OpenSRE (23).
  - Django, Home Assistant, Excalidraw, Apache Superset, scikit-learn and Flask state no such layer rule; their pages are import maps.
- The Pages site is a gallery of the projects; the synthetic sample is labelled as one.
- `docs/real-project-candidates.md` lists the projects tried, with the rule found (or not) and why each was kept or dropped.

README and site:

- README opens with the agent loop and real-project results, has a table of every example, an FAQ and a section on why a break matters.
- README media is much smaller (WebP poster and stills, GIFs under 150 KB) and loads from GitHub Pages, so it renders on networks that block raw.githubusercontent.com. The terminal GIF (`docs/img/try-it.gif`) shows `init` and `build` on the sample.
- Search and AI answer engines: page titles, descriptions, JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt` and `llms-full.txt`.

Command line:

- `build --max-breaks N` exits 1 when more than N imports break the rules, so it can run in CI.
- `init` prints each drafted band with its module count, imports sent and received, and the folders placed in it.

Scanners:

- JS/TS reads `compilerOptions.paths` from the root tsconfig.json as aliases, including entries without `*` (for example `"@pkg/core": ["packages/core/src/index.ts"]`) and targets with an extension such as `./src/*.ts`.
- JS/TS resolves a `./x.js` specifier to `x.ts` / `x.tsx` (the TypeScript ESM convention). On openclaw/openclaw this takes unresolved imports from 175,501 to 4,108.
- CI runs the Go scanner against a real `go list` on a small fixture module.

Page:

- Rule breaks are drawn in red, not the lime accent, on the rings view, layers view and rules matrix, in both themes, and the count says it counts import lines, not components. README stills and example snapshots are re-shot to match.
- Graphs with more than 300 edge lines open on the breaks only, and demo pages are 12-30% smaller.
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
