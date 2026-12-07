# Next.js: how its parts import each other

A framework for building web apps with React. A map of [vercel/next.js](https://github.com/vercel/next.js) at commit [`8bbd2e5`](https://github.com/vercel/next.js/commit/8bbd2e528559533c47f6e4b4c10d8ece6c6e0751). It is not a check: no rule is applied and nothing is marked right or wrong.
Next.js is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/next-js/index.html)**: 2,694 import lines between parts, 1,566 modules.

The parts are the folders of packages/next/src: `server`, `build`, `client`, `next-devtools`, `shared`, `lib`, `cli`, `api`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/next-js/layers.json --modules examples/next-js/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 549 imports did not resolve: mostly the vendored packages under `compiled/`, which are not scanned.
