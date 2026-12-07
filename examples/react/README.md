# React: how its parts import each other

A library for building web and native user interfaces. A map of [react/react](https://github.com/react/react) at commit [`1b7f0e2`](https://github.com/react/react/commit/1b7f0e2940856d3bf7aaf4be97b5f236691feec3). It is not a check: no rule is applied and nothing is marked right or wrong.
React is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/react/index.html)**: 1,246 import lines between parts, 1,240 modules.

The parts are the packages under packages/: `react-devtools-shared`, `react-reconciler`, `react-dom-bindings`, `react-server`, `react-dom`, `react-server-dom-webpack`, `react`, `react-devtools-shell`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/react/layers.json --modules examples/react/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 309 imports did not resolve: stylesheets and the `cjs/` and `dist/` files the build writes.
