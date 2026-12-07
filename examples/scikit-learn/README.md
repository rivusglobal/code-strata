# scikit-learn: how its parts import each other

A Python machine learning library. A map of [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) at commit [`0ec245c`](https://github.com/scikit-learn/scikit-learn/commit/0ec245c90fbcefb733e82a56cb2c6f6fab311546). It is not a check: no rule is applied and nothing is marked right or wrong.
scikit-learn is licensed BSD-3-Clause; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/scikit-learn/index.html)**: 1,129 import lines between parts, 344 modules.

The parts are the folders of sklearn/: `externals`, `utils`, `linear_model`, `metrics`, `datasets`, `ensemble`, `cluster`, `decomposition`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/scikit-learn/layers.json --modules examples/scikit-learn/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 159 imports did not resolve: mostly compiled Cython modules.
- Test-support modules are not scanned.
