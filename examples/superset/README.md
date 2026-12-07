# Apache Superset: how its parts import each other

A web app for data dashboards and charts. A map of [apache/superset](https://github.com/apache/superset) at commit [`2954eeb`](https://github.com/apache/superset/commit/2954eeb9fe4c6e64950569222b40a2cfda217939). It is not a check: no rule is applied and nothing is marked right or wrong.
Apache Superset is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/superset/index.html)**: 3,850 import lines between parts, 1,286 modules.

The parts are the folders of superset/, the Python backend: `mcp_service`, `commands`, `utils`, `db_engine_specs`, `views`, `versioning`, `tasks`, `semantic_layers`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/superset/layers.json --modules examples/superset/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 27 imports did not resolve: the `migrations/` and `translations/` folders, which are not scanned.
