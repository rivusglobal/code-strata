# A messier real project: Apache Superset

`layers.json` here is written by hand for [apache/superset](https://github.com/apache/superset) at commit
`2954eeb9fe4c6e64950569222b40a2cfda217939`, the `superset` Python package (1,286 modules after excluding tests and migrations). Superset is
Apache-2.0 licensed; nothing of its source is copied here, only module names and the import graph between them.

![Figure for Apache Superset: the 34 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

Superset's AGENTS.md describes the pieces of a feature as `api` (REST endpoints), `commands/` (business logic),
`models/` (SQLAlchemy models) and mentions DAO layers. I read that as one rule: **imports run down, `api` -> `commands` ->
`daos` -> `models` -> `utils`**. This is my reading, not a rule Superset publishes; everything else in the package
(`superset.extensions`, `superset.config`, `db_engine_specs`, feature packages, ...) is put in a `shared` band that anyone may import,
so only the five named layers are judged.

## What it finds

3,086 imports cross between layers; **34 of them go up**. The rule
is mostly kept; the 34 below are the places it is not. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/superset/layers.json --modules examples/superset/modules.json`.

What stands out:

- **DAOs import their exceptions from `commands`.** Seven imports in `superset.daos.*` pull `...exceptions` and helpers from
  `superset.commands.*`. In `daos/tag.py` there is even a comment saying `superset.commands.utils` has to be imported lazily because it
  imports `TagDAO` back: a cycle that a developer worked around instead of removing. The fix is to define those exceptions below
  the DAO layer.
- **Models import DAOs.** `models.dashboard` and `models.slice` import `superset.daos.*`, so the persistence model depends on the
  query layer that is built on top of it.
- **`utils` imports models and commands.** Ten imports from `superset.utils.*` into `superset.models.*`: the "utils" layer is not a leaf.
- **Commands and models import views.** `commands.*` imports `superset.views.utils` / `views.base` in six places, and `models.core` imports `views.base`.

Not fixed here: the changes touch Superset's exception hierarchy and import order and would need its full test suite, which I did not run.
The point of the page is that these 34 imports are now a short, concrete list instead of a feeling that the code is tangled.

## The 34 imports

### daos imports commands (7)

- `superset.daos.chart` -> `superset.commands.chart.exceptions`
- `superset.daos.dashboard` -> `superset.commands.dashboard.exceptions`
- `superset.daos.database` -> `superset.commands.database.ssh_tunnel.exceptions`
- `superset.daos.tag` -> `superset.commands.tag.exceptions`
- `superset.daos.tag` -> `superset.commands.tag.utils`
- `superset.daos.tag` -> `superset.commands.utils`
- `superset.daos.tasks` -> `superset.commands.tasks.exceptions`

### models imports daos (4)

- `superset.models.dashboard` -> `superset.daos.dashboard`
- `superset.models.dashboard` -> `superset.daos.datasource`
- `superset.models.slice` -> `superset.daos.datasource`
- `superset.models.slice` -> `superset.daos.exceptions`

### models imports commands (1)

- `superset.models.core` -> `superset.commands.database.exceptions`

### utils imports models (10)

- `superset.utils.cache` -> `superset.models.cache`
- `superset.utils.dashboard_filter_scopes_converter` -> `superset.models.slice`
- `superset.utils.dashboard_import_export` -> `superset.models.dashboard`
- `superset.utils.database` -> `superset.models.core`
- `superset.utils.dict_import_export` -> `superset.models.core`
- `superset.utils.filters` -> `superset.models.dashboard`
- `superset.utils.filters` -> `superset.models.embedded_dashboard`
- `superset.utils.filters` -> `superset.models.slice`
- `superset.utils.log` -> `superset.models.core`
- `superset.utils.oauth2` -> `superset.models.core`

### utils imports commands (2)

- `superset.utils.date_parser` -> `superset.commands.chart.exceptions`
- `superset.utils.pdf` -> `superset.commands.report.exceptions`

### commands imports api (6)

- `superset.commands.chart.warm_up_cache` -> `superset.views.utils`
- `superset.commands.database.uploaders.base` -> `superset.views.database.validators`
- `superset.commands.explore.get` -> `superset.views.utils`
- `superset.commands.sql_lab.export` -> `superset.views.utils`
- `superset.commands.sql_lab.results` -> `superset.views.utils`
- `superset.commands.tag.delete` -> `superset.views.base`

### daos imports api (1)

- `superset.daos.dataset` -> `superset.views.base`

### models imports api (1)

- `superset.models.core` -> `superset.views.base`

### utils imports api (2)

- `superset.utils.core` -> `superset.views.utils`
- `superset.utils.log` -> `superset.views.core`

