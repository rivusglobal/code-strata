# Gemini CLI: how its parts import each other

Google's open-source AI agent for the terminal. A map of [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) at commit [`8ba1fdb`](https://github.com/google-gemini/gemini-cli/commit/8ba1fdb293b6647f5f66a0a2fe91cb590d16b6f6). It is not a check: no rule is applied and nothing is marked right or wrong.
Gemini CLI is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/gemini-cli/index.html)**: 327 import lines between parts, 1,100 modules.

The parts are the packages under packages/: `cli`, `core`, `a2a-server`, `sdk`, `vscode-ide-companion`, `devtools`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/gemini-cli/layers.json --modules examples/gemini-cli/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 11 imports did not resolve: generated files and test helpers.
