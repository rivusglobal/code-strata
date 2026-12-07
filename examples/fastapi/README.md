# FastAPI: how its parts import each other

A Python framework for building web APIs. A map of [fastapi/fastapi](https://github.com/fastapi/fastapi) at commit [`0124309`](https://github.com/fastapi/fastapi/commit/0124309edd2a59c8413716739e267c4f4e6e2d14). It is not a check: no rule is applied and nothing is marked right or wrong.
FastAPI is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/fastapi/index.html)**: 63 import lines between parts, 54 modules.

The parts are the folders of fastapi/: `middleware`, `security`, `openapi`, `telemetry`, `_compat`, `dependencies`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/fastapi/layers.json --modules examples/fastapi/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
