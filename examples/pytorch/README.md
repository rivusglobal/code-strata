# PyTorch: how its parts import each other

A deep learning framework used to build and train AI models. A map of [pytorch/pytorch](https://github.com/pytorch/pytorch) at commit [`dda1c90`](https://github.com/pytorch/pytorch/commit/dda1c907ad430a353606c7dfcd98e61c7b763f49). It is not a check: no rule is applied and nothing is marked right or wrong.
PyTorch is licensed BSD-3-Clause; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/pytorch/index.html)**: 5,294 import lines between parts, 2,606 modules.

The parts are the folders of torch/: `_inductor`, `distributed`, `ao`, `utils`, `nn`, `_dynamo`, `testing`, `fx`, `other folders`, `top-level files`.

Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/pytorch/layers.json --modules examples/pytorch/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 747 imports did not resolve.
- The source uses Python 3.14 syntax, so scanning it yourself needs Python 3.14.
