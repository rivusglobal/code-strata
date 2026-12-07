# OpenClaw: how its parts import each other

A personal AI assistant that runs on your own devices. A map of [openclaw/openclaw](https://github.com/openclaw/openclaw) at commit [`9818094`](https://github.com/openclaw/openclaw/commit/9818094e152319d835cd5e21055940f95a5c5bd9). It is not a check: no rule is applied and nothing is marked right or wrong.
OpenClaw is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/openclaw/index.html)**: 73,771 import lines between parts, 18,954 modules.

The parts are the folders of src/, with packages/ as one part (extensions/ and the apps are not drawn): `agents`, `gateway`, `infra`, `config`, `plugins`, `commands`, `cli`, `auto-reply`, `other folders`, `packages`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/openclaw/layers.json --modules examples/openclaw/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 1,613 imports did not resolve: mostly test helpers and a dependency published outside this repository.
