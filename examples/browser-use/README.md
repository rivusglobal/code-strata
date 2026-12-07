# Browser Use: how its parts import each other

A library that lets AI agents use a web browser. A map of [browser-use/browser-use](https://github.com/browser-use/browser-use) at commit [`51b3cf3`](https://github.com/browser-use/browser-use/commit/51b3cf3062e88fb3aec5223ef8ec6e47bf58dac9). It is not a check: no rule is applied and nothing is marked right or wrong.
Browser Use is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/browser-use/index.html)**: 104 import lines between parts, 47 modules.

The parts are the folders of browser_use/: `repl`, `telemetry`, `agent`, `browser`, `mcp`, `skills`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/browser-use/layers.json --modules examples/browser-use/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
