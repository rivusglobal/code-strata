# Grafana: how its parts import each other

Dashboards for metrics, logs and traces. A map of [grafana/grafana](https://github.com/grafana/grafana) at commit [`eef2d00`](https://github.com/grafana/grafana/commit/eef2d0068381d8b3195815e1db9fd9cf08f0fbbc). It is not a check: no rule is applied and nothing is marked right or wrong.
Grafana is licensed AGPL-3.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/grafana/index.html)**: 3,881 import lines between parts, 992 modules.

The parts are the folders of pkg/, the Go server: `services`, `registry`, `storage`, `plugins`, `infra`, `util`, `api`, `cmd`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/grafana/layers.json --modules examples/grafana/modules.json`.

## What the scan misses

- Imports come from `go list -json`: one box per package, test files left out.
- 4 imports did not resolve: test packages.
- The graph covers every module listed in `go.work`. `code-strata scan` on the checkout lists only the module at the root, so rebuild from the committed graph.
