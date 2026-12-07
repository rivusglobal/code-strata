# Playwright: how its parts import each other

A library that drives web browsers for testing and automation. A map of [microsoft/playwright](https://github.com/microsoft/playwright) at commit [`2cfa0bc`](https://github.com/microsoft/playwright/commit/2cfa0bc6777a4b385a39d02c398738c850f03602). It is not a check: no rule is applied and nothing is marked right or wrong.
Playwright is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/playwright/index.html)**: 1,047 import lines between parts, 741 modules.

The parts are the packages under packages/: `playwright-core`, `playwright`, `isomorphic`, `trace-viewer`, `html-reporter`, `utils`, `web`, `injected`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/playwright/layers.json --modules examples/playwright/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 482 imports did not resolve: type declaration files (`channels`, `protocol`, `types/`), which are not scanned.
