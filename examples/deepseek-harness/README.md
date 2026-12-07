# DeepSeek Harness: how its parts import each other

DeepSeek's AI agent harness, built from plugins. A map of [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) at commit [`da0d984`](https://github.com/deepseek-ai/deepseek-harness/commit/da0d9842537f4ce472691d53ad9467eaa5a0b0a8). It is not a check: no rule is applied and nothing is marked right or wrong.
DeepSeek Harness is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/deepseek-harness/index.html)**: 4,061 import lines between parts, 3,860 modules.

The parts are the folders under packages/: `client`, `experimental`, `session`, `api`, `llm`, `core`, `boot`, `util`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/deepseek-harness/layers.json --modules examples/deepseek-harness/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 618 imports did not resolve: mostly CSS modules and generated package entries.
