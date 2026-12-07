# scikit-learn

`layers.json` here is for [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) at commit
`0ec245c90fbcefb733e82a56cb2c6f6fab311546` (344 Python modules of `sklearn`, tests and benchmarks excluded). scikit-learn is BSD-3-licensed; nothing of its
source is copied here, only module names and the import graph between them.

![Figure for scikit-learn: the 14 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

This is my reading, not one scikit-learn publishes: **the shared helpers (`sklearn.utils`, `exceptions`, `externals`, `_config`) sit below `sklearn.base`, which sits below
the estimator packages** (`linear_model`, `cluster`, `metrics`, `preprocessing`, ...). Test-support modules (`estimator_checks`, `_test_common`, `_testing`, `_mocking`, `discovery`)
are excluded because they import everything on purpose.

## What it finds

985 imports cross between layers; **14 go up**.

- **`utils` imports `base` (4)**: `_array_api`, `_pprint`, `_response` and `metaestimators`.
- **`utils` imports estimator packages (7)**: `utils/class_weight` imports `preprocessing`, `utils/graph` imports `metrics.pairwise`, `utils/_repr_html/estimator` imports `compose`.
- **`base` imports above itself (3)**: `sklearn.base` imports `metrics` and the `callback` package.
- Five of the 14 are imports of the bare `sklearn` root package (for example `from sklearn import get_config`), which the scan places with the estimators, so they are the weakest of the list.

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/scikit-learn/layers.json --modules examples/scikit-learn/modules.json`.
Not fixed here, and given that the rule is mine, treat the list as questions rather than faults.

## The 14 imports

### utils imports base (4)

- `sklearn.utils._array_api` -> `sklearn.base`
- `sklearn.utils._pprint` -> `sklearn.base`
- `sklearn.utils._response` -> `sklearn.base`
- `sklearn.utils.metaestimators` -> `sklearn.base`

### utils imports estimators (7)

- `sklearn.utils._metadata_requests` -> `sklearn`
- `sklearn.utils._repr_html.base` -> `sklearn`
- `sklearn.utils._repr_html.estimator` -> `sklearn`
- `sklearn.utils._repr_html.estimator` -> `sklearn.compose`
- `sklearn.utils.class_weight` -> `sklearn.preprocessing`
- `sklearn.utils.graph` -> `sklearn.metrics.pairwise`
- `sklearn.utils.validation` -> `sklearn`

### base imports estimators (3)

- `sklearn.base` -> `sklearn`
- `sklearn.base` -> `sklearn.callback._callback_support`
- `sklearn.base` -> `sklearn.metrics`

