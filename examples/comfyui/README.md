# ComfyUI: how its parts import each other

A node-based app for generating images and video with AI models. A map of [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) at commit [`237920d`](https://github.com/Comfy-Org/ComfyUI/commit/237920dcce5b5c100e91789f9058c486ceeb60cc). It is not a check: no rule is applied and nothing is marked right or wrong.
ComfyUI is licensed GPL-3.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/comfyui/index.html)**: 814 import lines between parts, 763 modules.

The parts are the top-level folders: `comfy`, `comfy_extras`, `comfy_api_nodes`, `app`, `comfy_api`, `comfy_execution`, `api_server`, `utils`, `top-level files`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/comfyui/layers.json --modules examples/comfyui/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 4 imports did not resolve: compiled or optional modules.
