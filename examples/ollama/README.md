# Ollama: how its parts import each other

A tool to run large language models on your own computer. A map of [ollama/ollama](https://github.com/ollama/ollama) at commit [`5823000`](https://github.com/ollama/ollama/commit/5823000cfc7ce4f4d30b291503eeedd0441a9510). It is not a check: no rule is applied and nothing is marked right or wrong.
Ollama is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/ollama/index.html)**: 198 import lines between parts, 116 modules.

The parts are the top-level Go folders: `mlxrunner`, `app`, `internal`, `api`, `cmd`, `mlx`, `fs`, `model`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/ollama/layers.json --modules examples/ollama/modules.json`.

## What the scan misses

- Imports come from `go list -json`: one box per package, test files left out.
- 0 imports did not resolve.
