# Home Assistant: how its parts import each other

Home automation software you run yourself. A map of [home-assistant/core](https://github.com/home-assistant/core) at commit [`384b405`](https://github.com/home-assistant/core/commit/384b4052d0ac0aa334574a4f022d125471ed248e). It is not a check: no rule is applied and nothing is marked right or wrong.
Home Assistant is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/home-assistant/index.html)**: 37,544 import lines between parts, 11,258 modules.

The parts are the folders of homeassistant/, with every integration under components/ in one part: `components`, `helpers`, `util`, `auth`, `generated`, `scripts`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/home-assistant/layers.json --modules examples/home-assistant/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 0 imports did not resolve.
- The source uses Python 3.14 syntax, so scanning it yourself needs Python 3.14.
