# opencode: how its parts import each other

An open-source AI coding agent. A map of [anomalyco/opencode](https://github.com/anomalyco/opencode) at commit [`b22c3fd`](https://github.com/anomalyco/opencode/commit/b22c3fd34bb5b5bc3a510ec73f74383df08cae39). It is not a check: no rule is applied and nothing is marked right or wrong.
opencode is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/opencode/index.html)**: 4,146 import lines between parts, 5,393 modules.

The parts are the packages under packages/: `gui-plugins`, `app`, `cli-rs`, `core`, `tui`, `ui`, `ai`, `session-ui`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/opencode/layers.json --modules examples/opencode/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 393 imports did not resolve: mostly test fixtures and package subpaths the scan could not map.
