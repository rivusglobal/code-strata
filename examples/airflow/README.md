# Apache Airflow: how its parts import each other

A platform that schedules and monitors data pipelines. A map of [apache/airflow](https://github.com/apache/airflow) at commit [`732204b`](https://github.com/apache/airflow/commit/732204be41f30e5de626a63e516464d89eaff49c). It is not a check: no rule is applied and nothing is marked right or wrong.
Apache Airflow is licensed Apache-2.0; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/airflow/index.html)**: 1,609 import lines between parts, 881 modules.

The parts are the folders of airflow/ in airflow-core, with the Task SDK (airflow.sdk) as one part: `task sdk`, `api_fastapi`, `migrations`, `utils`, `models`, `cli`, `serialization`, `dag_processing`, `ti_deps`, `other folders`, `top-level files`.

Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/airflow/layers.json --modules examples/airflow/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 460 imports did not resolve.
