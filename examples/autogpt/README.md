# AutoGPT: how its parts import each other

A platform for building and running AI agents. A map of [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) at commit [`835eab3`](https://github.com/Significant-Gravitas/AutoGPT/commit/835eab3dfedacd392c73bd48cbdee6ef4187d926). It is not a check: no rule is applied and nothing is marked right or wrong.
AutoGPT is licensed under the Polyform Shield License for `autogpt_platform/`; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/autogpt/index.html)**: 3,819 import lines between parts, 1,906 modules.

The parts are the folders of autogpt_platform/backend/backend/, the platform's server: `copilot`, `blocks`, `api`, `data`, `util`, `integrations`, `notifications`, `executor`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/autogpt/layers.json --modules examples/autogpt/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 104 imports did not resolve: mostly the blocks' test fixtures.
