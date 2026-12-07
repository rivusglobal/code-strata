# n8n: how its parts import each other

A workflow automation tool with a visual editor. A map of [n8n-io/n8n](https://github.com/n8n-io/n8n) at commit [`2b45ed4`](https://github.com/n8n-io/n8n/commit/2b45ed4ef3129ec4187c383358a5125c7694c624). It is not a check: no rule is applied and nothing is marked right or wrong.
n8n is licensed under the Sustainable Use License (files marked `.ee`, under n8n's enterprise license, are not scanned); nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/n8n/index.html)**: 14,978 import lines between parts, 13,836 modules.

The parts are the folders under packages/ (files marked .ee left out): `n8n libraries`, `nodes-base`, `cli`, `frontend`, `modules`, `quality`, `core`, `workflow`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/n8n/layers.json --modules examples/n8n/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 1,140 imports did not resolve: mostly files marked `.ee` and package subpaths that exist only after a build.
