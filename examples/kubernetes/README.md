# Kubernetes: how its parts import each other

The system that runs and scales containers across many machines. A map of [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) at commit [`d576041`](https://github.com/kubernetes/kubernetes/commit/d576041686e15799e3a81389c1164bc1bbff0df7). It is not a check: no rule is applied and nothing is marked right or wrong.
Kubernetes is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/kubernetes/index.html)**: 8,294 import lines between parts, 2,574 modules.

The parts are the folders of pkg/, with the modules under staging/ as one part: `staging`, `registry`, `apis`, `controller`, `kubelet`, `scheduler`, `volume`, `util`, `proxy`, `cmd and plugin`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/kubernetes/layers.json --modules examples/kubernetes/modules.json`.

## What the scan misses

- Imports come from `go list -json`: one box per package, test files left out.
- 90 imports did not resolve: mostly the test helpers of `client-go`.
- The graph covers every module listed in `go.work`. `code-strata scan` on the checkout lists only the module at the root, so rebuild from the committed graph.
