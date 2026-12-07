# LangChain: how its parts import each other

A framework for building apps and agents on language models. A map of [langchain-ai/langchain](https://github.com/langchain-ai/langchain) at commit [`e33e22f`](https://github.com/langchain-ai/langchain/commit/e33e22fd9fb5c12db39b26fe85f05e7539e16fff). It is not a check: no rule is applied and nothing is marked right or wrong.
LangChain is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/langchain/index.html)**: 1,322 import lines between parts, 1,717 modules.

The parts are the Python packages under libs/: `langchain_classic`, `langchain_core`, `langchain`, `langchain_openai`, `langchain_anthropic`, `langchain_huggingface`, `langchain_text_splitters`, `langchain_fireworks`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/langchain/layers.json --modules examples/langchain/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
