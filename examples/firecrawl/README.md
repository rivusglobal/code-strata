# Firecrawl: how its parts import each other

A service that turns websites into data for AI agents. A map of [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) at commit [`60e708c`](https://github.com/firecrawl/firecrawl/commit/60e708c9588cdd027f24cd1b6de29abc0c6c3cb0). It is not a check: no rule is applied and nothing is marked right or wrong.
Firecrawl is licensed AGPL-3.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/firecrawl/index.html)**: 775 import lines between parts, 219 modules.

The parts are the folders of apps/api/src/, the API server: `lib`, `scraper`, `services`, `controllers`, `service`, `exports`, `search`, `routes`, `top-level files`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/firecrawl/layers.json --modules examples/firecrawl/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 0 imports did not resolve.
