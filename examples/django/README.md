# Django: how its parts import each other

A Python web framework. A map of [django/django](https://github.com/django/django) at commit [`7028aa6`](https://github.com/django/django/commit/7028aa69a2319c1898a025815c5b7871d462fc3d). It is not a check: no rule is applied and nothing is marked right or wrong.
Django is licensed BSD-3-Clause; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/django/index.html)**: 1,681 import lines between parts, 739 modules.

The parts are the folders of django/: `contrib`, `db`, `core`, `utils`, `template`, `views`, `middleware`, `forms`, `other folders`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/django/layers.json --modules examples/django/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
