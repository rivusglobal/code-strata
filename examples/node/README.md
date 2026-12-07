# Node.js: how its parts import each other

The runtime that runs JavaScript outside the browser. A map of [nodejs/node](https://github.com/nodejs/node) at commit [`066aab8`](https://github.com/nodejs/node/commit/066aab8b91d29c1ef5eb3e660c75ba1f7b2d21c9). It is not a check: no rule is applied and nothing is marked right or wrong.
Node.js is licensed the MIT-style Node.js license; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/node/index.html)**: 1,707 import lines between parts, 435 modules.

The parts are the folders of lib/internal, with the public modules of lib/ as one part: `streams`, `crypto`, `test_runner`, `vfs`, `modules`, `main`, `util`, `zip`, `other folders`, `public modules`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/node/layers.json --modules examples/node/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 27 imports did not resolve: mostly the bundled dependencies under `deps/`.
