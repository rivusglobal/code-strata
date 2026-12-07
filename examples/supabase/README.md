# Supabase: how its parts import each other

A hosted backend built on the Postgres database. A map of [supabase/supabase](https://github.com/supabase/supabase) at commit [`32593d3`](https://github.com/supabase/supabase/commit/32593d33b74989393ba7bd3e3fba1fe34a5af9b9). It is not a check: no rule is applied and nothing is marked right or wrong.
Supabase is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/supabase/index.html)**: 9,302 import lines between parts, 4,112 modules.

The parts are the folders of apps/studio/, the dashboard: `components`, `data`, `routes`, `lib`, `hooks`, `state`, `types`, `fonts`, `top-level files`, `other folders`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/supabase/layers.json --modules examples/supabase/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, mocks, stories and `.d.ts` files are not scanned.
- 127 imports did not resolve: mostly a generated API type file and test helpers.
