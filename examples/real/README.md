# Flask: how its parts import each other

A small Python web framework. A map of [pallets/flask](https://github.com/pallets/flask) at commit [`49943b5`](https://github.com/pallets/flask/commit/49943b5a94413a530761350f04e896f76e8d620e). It is not a check: no rule is applied and nothing is marked right or wrong.
Flask is licensed BSD-3-Clause; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/flask/index.html)**: 19 import lines between parts, 24 modules.

The parts are the two folders of flask/ (sansio and json), with its other modules in one part: `json`, `sansio`, `other modules`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/real/layers.json --modules examples/real/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
