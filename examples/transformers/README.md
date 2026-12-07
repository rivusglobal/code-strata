# Transformers: how its parts import each other

Hugging Face's library of AI models for text, images and audio. A map of [huggingface/transformers](https://github.com/huggingface/transformers) at commit [`e42188f`](https://github.com/huggingface/transformers/commit/e42188fddd16a63b62cf5c9b35aa1d3aa1f95f64). It is not a check: no rule is applied and nothing is marked right or wrong.
Transformers is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/transformers/index.html)**: 18,206 import lines between parts, 3,326 modules.

The parts are the folders of src/transformers/: `models`, `integrations`, `utils`, `quantizers`, `pipelines`, `generation`, `exporters`, `cli`, `top-level files`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/transformers/layers.json --modules examples/transformers/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 6 imports did not resolve: names loaded lazily under an older module path.
