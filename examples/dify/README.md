# Dify: how its parts import each other

A platform for building AI agents and workflows. A map of [langgenius/dify](https://github.com/langgenius/dify) at commit [`ed99138`](https://github.com/langgenius/dify/commit/ed991388a6d76b8f407c7de683391ab0da793af3). It is not a check: no rule is applied and nothing is marked right or wrong.
Dify is licensed under the Dify Open Source License (Apache-2.0 with added conditions); nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/dify/index.html)**: 9,847 import lines between parts, 2,929 modules.

The parts are the folders of api/, the Python backend: `services`, `core`, `controllers`, `repositories`, `extensions`, `providers`, `tasks`, `configs`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/dify/layers.json --modules examples/dify/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 13 imports did not resolve: modules whose names start with `test_`, which are not scanned.
