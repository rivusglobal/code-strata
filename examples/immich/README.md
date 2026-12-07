# Immich: how its parts import each other

A self-hosted photo and video library. A map of [immich-app/immich](https://github.com/immich-app/immich) at commit [`1f33bde`](https://github.com/immich-app/immich/commit/1f33bdee80b8212690de28bb3f30dcee3f90e992). It is not a check: no rule is applied and nothing is marked right or wrong.
Immich is licensed AGPL-3.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/immich/index.html)**: 1,682 import lines between parts, 488 modules.

The parts are the folders of server/src/, the server: `schema`, `repositories`, `services`, `dtos`, `controllers`, `utils`, `commands`, `emails`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/immich/layers.json --modules examples/immich/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 0 imports did not resolve.
