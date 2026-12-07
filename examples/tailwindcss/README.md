# Tailwind CSS: how its parts import each other

A CSS framework built from small utility classes. A map of [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) at commit [`30cfc52`](https://github.com/tailwindlabs/tailwindcss/commit/30cfc528020405fb69c28d3904758c3cb0e4fd96). It is not a check: no rule is applied and nothing is marked right or wrong.
Tailwind CSS is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/tailwindcss/index.html)**: 148 import lines between parts, 179 modules.

The parts are the packages under packages/, the TypeScript part: `tailwindcss`, `tailwindcss-upgrade`, `tailwindcss-node`, `tailwindcss-cli`, `tailwindcss-browser`, `tailwindcss-postcss`, `tailwindcss-standalone`, `tailwindcss-turbopack`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/tailwindcss/layers.json --modules examples/tailwindcss/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 13 imports did not resolve: CSS files and `package.json`.
