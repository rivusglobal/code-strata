# Apache Airflow: core and the Task SDK keep apart, and 149 imports cross

`layers.json` here is for [apache/airflow](https://github.com/apache/airflow) at commit
`732204be41f30e5de626a63e516464d89eaff49c` (881 Python modules: `airflow-core/src` and `task-sdk/src`, tests and example Dags excluded).
Airflow is Apache-2.0 licensed; nothing of its source is copied here, only module names and the import graph between them.

![Figure for Apache Airflow: the 149 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

Airflow writes the rule in both directions, as checks in its own repo:

- Core must not depend on the SDK. The hook [`check_sdk_imports_in_core.py`](https://github.com/apache/airflow/blob/732204be41f30e5de626a63e516464d89eaff49c/scripts/ci/prek/check_sdk_imports_in_core.py#L25)
  (`check-sdk-imports-in-core` in `airflow-core/.pre-commit-config.yaml`) says: *"Check that no new ``airflow.sdk`` imports are introduced in
  ``airflow-core``"*, and *"core should not gain new runtime dependencies on the Task SDK"*.
- The SDK must not depend on core. The hook [`check-core-imports`](https://github.com/apache/airflow/blob/732204be41f30e5de626a63e516464d89eaff49c/task-sdk/.pre-commit-config.yaml#L27), *"Check for core imports in
  task-sdk files"*, flags [*"airflow-core imports (anything except airflow.sdk)"*](https://github.com/apache/airflow/blob/732204be41f30e5de626a63e516464d89eaff49c/scripts/ci/prek/check_core_imports_in_sdk.py#L37).

The layers here are those two sentences: `airflow.sdk` is one layer, the rest of `airflow` is the other, and neither may import the other.

## What it finds

149 imports cross between the two layers, and **all 149 cross the rule as written**: they are imports for Airflow's maintainers to judge, not bugs,
and no blame is meant. The hooks below keep the number from growing, and their exception lists show the coupling being worked down.

- **core imports sdk (103)** from 62 core modules. Most come from `airflow.serialization` (31), `airflow.dag_processing` (22), `airflow.models` (13),
  `airflow.utils` and `airflow.jobs` (10 each).
- **sdk imports core (46)**. `airflow.sdk.definitions.dag` alone imports 17 core modules (`models.dag`, `models.dagrun`, `jobs.scheduler_job_runner`,
  `executors.base_executor`, `settings`, ...); `execution_time.supervisor`, `task_runner` and `execute_workload` reach for `settings`, `configuration`,
  `dag_processing` and the execution API.

## Why CI does not catch these

Both hooks are enforced, and both have exceptions written into the repo:

- Core's hook is a ratchet: it blocks *new* SDK imports. The 168 existing ones are recorded per file in
  [`generated/known_sdk_imports_in_core.txt`](https://github.com/apache/airflow/blob/732204be41f30e5de626a63e516464d89eaff49c/generated/known_sdk_imports_in_core.txt) (45 files), and an import line can opt out with `# noqa: SDK001`.
- The SDK's hook excludes eight files, with the comment *"TODO: These files need to be refactored to remove core coupling"*, and lines can opt out with
  `# noqa: SDK002`.
- I ran the SDK hook's own check function by hand over every file in `task-sdk/src`. Outside the eight excluded files it flags 43 import statements
  in 9 files (`definitions/dag.py` has 23). The hook runs on the files a commit changes, so these have not been reported; I did not trace why.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/airflow/layers.json --modules examples/airflow/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/airflow/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; Airflow's hooks count some of those, so the two counts differ.
- 460 imports are unresolved: they point into `airflow._shared`, whose packages are symlinks to `shared/` that the scanner does not follow. They stay
  inside one layer either way, so they do not change the count.
- Imports by string (plugins, providers, `import_string`) are not seen. Providers (`providers/`) are not scanned; the rule is about core and the SDK.
- Tests and `example_dags` are excluded (core's hook skips `example_dags` too).

## The 149 imports

### core imports sdk (103)

- `airflow.api_fastapi.execution_api.routes.dag_parsing` -> `airflow.sdk.importers.base`
- `airflow.api_fastapi.execution_api.versions.v2026_04_06` -> `airflow.sdk.serde`
- `airflow.cli.commands.task_command` -> `airflow.sdk.definitions.dag`
- `airflow.cli.commands.task_command` -> `airflow.sdk.definitions.param`
- `airflow.cli.commands.task_command` -> `airflow.sdk.execution_time.task_runner`
- `airflow.configuration` -> `airflow.sdk.log`
- `airflow.dag_processing.api_client` -> `airflow.sdk.api.client`
- `airflow.dag_processing.api_client` -> `airflow.sdk.execution_time.comms`
- `airflow.dag_processing.api_client` -> `airflow.sdk.execution_time.request_handlers`
- `airflow.dag_processing.dagbag` -> `airflow.sdk.exceptions`
- `airflow.dag_processing.dagbag` -> `airflow.sdk.importers`
- `airflow.dag_processing.importer_routing` -> `airflow.sdk.coordinators._dag_importer`
- `airflow.dag_processing.lang_sdk_processor` -> `airflow.sdk.coordinators._subprocess`
- `airflow.dag_processing.lang_sdk_processor` -> `airflow.sdk.execution_time.comms`
- `airflow.dag_processing.lang_sdk_processor` -> `airflow.sdk.execution_time.supervisor`
- `airflow.dag_processing.lang_sdk_processor` -> `airflow.sdk.importers`
- `airflow.dag_processing.manager` -> `airflow.sdk.api.client`
- `airflow.dag_processing.manager` -> `airflow.sdk.execution_time.task_runner`
- `airflow.dag_processing.manager` -> `airflow.sdk.importers`
- `airflow.dag_processing.manager` -> `airflow.sdk.log`
- `airflow.dag_processing.manager` -> `airflow.sdk`
- `airflow.dag_processing.processor` -> `airflow.sdk.api.datamodels._generated`
- `airflow.dag_processing.processor` -> `airflow.sdk.definitions.context`
- `airflow.dag_processing.processor` -> `airflow.sdk.exceptions`
- `airflow.dag_processing.processor` -> `airflow.sdk.execution_time.comms`
- `airflow.dag_processing.processor` -> `airflow.sdk.execution_time.supervisor`
- `airflow.dag_processing.processor` -> `airflow.sdk.execution_time.task_runner`
- `airflow.dag_processing.processor` -> `airflow.sdk.importers`
- `airflow.exceptions` -> `airflow.sdk.exceptions`
- `airflow.executors.base_executor` -> `airflow.sdk.execution_time.callback_supervisor`
- `airflow.executors.base_executor` -> `airflow.sdk.execution_time.connection_test_supervisor`
- `airflow.executors.base_executor` -> `airflow.sdk.execution_time.supervisor`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.api.client`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.api.datamodels._generated`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.bases.xcom`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.definitions.asset`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.execution_time.comms`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.execution_time.context`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.execution_time.request_handlers`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.execution_time.supervisor`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.execution_time.task_runner`
- `airflow.jobs.triggerer_job_runner` -> `airflow.sdk.log`
- `airflow.models.asset` -> `airflow.sdk`
- `airflow.models.connection` -> `airflow.sdk.exceptions`
- `airflow.models.connection` -> `airflow.sdk`
- `airflow.models.dag` -> `airflow.sdk`
- `airflow.models.dagrun` -> `airflow.sdk.definitions.context`
- `airflow.models.dagrun` -> `airflow.sdk.execution_time.task_runner`
- `airflow.models.taskinstance` -> `airflow.sdk.definitions._internal.abstractoperator`
- `airflow.models.taskmixin` -> `airflow.sdk.definitions._internal.mixins`
- `airflow.models.taskmixin` -> `airflow.sdk.definitions._internal.node`
- `airflow.models.trigger` -> `airflow.sdk.serde`
- `airflow.models.variable` -> `airflow.sdk.exceptions`
- `airflow.models.variable` -> `airflow.sdk`
- `airflow.models.xcom_arg` -> `airflow.sdk`
- `airflow.plugins_manager` -> `airflow.sdk.execution_time.macros`
- `airflow.providers_manager` -> `airflow.sdk.definitions.asset`
- `airflow.providers_manager` -> `airflow.sdk.providers_manager_runtime`
- `airflow.secrets` -> `airflow.sdk.execution_time.secrets`
- `airflow.serialization.decoders` -> `airflow.sdk.definitions.callback`
- `airflow.serialization.decoders` -> `airflow.sdk.serde`
- `airflow.serialization.definitions.mappedoperator` -> `airflow.sdk.definitions.mappedoperator`
- `airflow.serialization.definitions.mappedoperator` -> `airflow.sdk`
- `airflow.serialization.encoders` -> `airflow.sdk.bases.timetable`
- `airflow.serialization.encoders` -> `airflow.sdk.definitions.asset`
- `airflow.serialization.encoders` -> `airflow.sdk.definitions.timetables.assets`
- `airflow.serialization.encoders` -> `airflow.sdk.definitions.timetables.simple`
- `airflow.serialization.encoders` -> `airflow.sdk.definitions.timetables.trigger`
- `airflow.serialization.encoders` -> `airflow.sdk.serde`
- `airflow.serialization.encoders` -> `airflow.sdk`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.bases.decorator`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.bases.operator`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions._internal.expandinput`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions._internal.loop`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions._internal.types`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.asset`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.dag`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.deadline`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.external_clear`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.mappedoperator`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.operator_resources`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.param`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.taskgroup`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.definitions.xcom_arg`
- `airflow.serialization.serialized_objects` -> `airflow.sdk.execution_time.context`
- `airflow.serialization.serialized_objects` -> `airflow.sdk`
- `airflow.serialization.stub_arg_bindings` -> `airflow.sdk.definitions.context`
- `airflow.serialization.stub_arg_bindings` -> `airflow.sdk.definitions.mappedoperator`
- `airflow.serialization.stub_arg_bindings` -> `airflow.sdk.definitions.xcom_arg`
- `airflow.serialization.stub_arg_bindings` -> `airflow.sdk`
- `airflow.stats` -> `airflow.sdk.observability.stats`
- `airflow.timetables.simple` -> `airflow.sdk.definitions.asset`
- `airflow.triggers.base` -> `airflow.sdk.definitions._internal.templater`
- `airflow.utils.cli` -> `airflow.sdk.definitions._internal.dag_parsing_context`
- `airflow.utils.context` -> `airflow.sdk.execution_time.context`
- `airflow.utils.context` -> `airflow.sdk`
- `airflow.utils.dag_edges` -> `airflow.sdk`
- `airflow.utils.dot_renderer` -> `airflow.sdk.definitions.mappedoperator`
- `airflow.utils.dot_renderer` -> `airflow.sdk`
- `airflow.utils.edgemodifier` -> `airflow.sdk.definitions.edges`
- `airflow.utils.json` -> `airflow.sdk.serde`
- `airflow.utils.log.watcher_log` -> `airflow.sdk.log`
- `airflow.utils.operator_helpers` -> `airflow.sdk.bases.decorator`

### sdk imports core (46)

- `airflow.sdk.coordinators._subprocess` -> `airflow.dag_processing.bundles.base`
- `airflow.sdk.definitions._internal.types` -> `airflow.serialization.definitions.notset`
- `airflow.sdk.definitions.asset` -> `airflow.triggers.base`
- `airflow.sdk.definitions.dag` -> `airflow.cli.cli_parser`
- `airflow.sdk.definitions.dag` -> `airflow.dag_processing.bundles.manager`
- `airflow.sdk.definitions.dag` -> `airflow.dag_processing.dagbag`
- `airflow.sdk.definitions.dag` -> `airflow.executors.base_executor`
- `airflow.sdk.definitions.dag` -> `airflow.executors.workloads`
- `airflow.sdk.definitions.dag` -> `airflow.jobs.scheduler_job_runner`
- `airflow.sdk.definitions.dag` -> `airflow.models.dag_version`
- `airflow.sdk.definitions.dag` -> `airflow.models.dag`
- `airflow.sdk.definitions.dag` -> `airflow.models.dagbag`
- `airflow.sdk.definitions.dag` -> `airflow.models.dagrun`
- `airflow.sdk.definitions.dag` -> `airflow.serialization.definitions.dag`
- `airflow.sdk.definitions.dag` -> `airflow.serialization.encoders`
- `airflow.sdk.definitions.dag` -> `airflow.serialization.serialized_objects`
- `airflow.sdk.definitions.dag` -> `airflow.settings`
- `airflow.sdk.definitions.dag` -> `airflow.timetables.base`
- `airflow.sdk.definitions.dag` -> `airflow.utils.session`
- `airflow.sdk.definitions.dag` -> `airflow.utils.types`
- `airflow.sdk.definitions.deadline` -> `airflow.models.deadline`
- `airflow.sdk.definitions.decorators.setup_teardown` -> `airflow.decorators`
- `airflow.sdk.definitions.mappedoperator` -> `airflow.triggers.base`
- `airflow.sdk.definitions.task_handlers.loader` -> `airflow.dag_processing.bundles.base`
- `airflow.sdk.definitions.taskgroup` -> `airflow.serialization.serialized_objects`
- `airflow.sdk.execution_time.bundles` -> `airflow.dag_processing.bundles.base`
- `airflow.sdk.execution_time.bundles` -> `airflow.dag_processing.bundles.manager`
- `airflow.sdk.execution_time.callback_supervisor` -> `airflow.dag_processing.bundles.manager`
- `airflow.sdk.execution_time.context` -> `airflow.settings`
- `airflow.sdk.execution_time.coordinator` -> `airflow.dag_processing.bundles.manager`
- `airflow.sdk.execution_time.execute_workload` -> `airflow.executors.base_executor`
- `airflow.sdk.execution_time.execute_workload` -> `airflow.executors.workloads`
- `airflow.sdk.execution_time.execute_workload` -> `airflow.settings`
- `airflow.sdk.execution_time.schema.versions.v2026_10_30` -> `airflow.dag_processing.processor`
- `airflow.sdk.execution_time.schema` -> `airflow.dag_processing.processor`
- `airflow.sdk.execution_time.secrets_masker` -> `airflow.utils.deprecation_tools`
- `airflow.sdk.execution_time.supervisor` -> `airflow.api_fastapi.common.dagbag`
- `airflow.sdk.execution_time.supervisor` -> `airflow.api_fastapi.execution_api.app`
- `airflow.sdk.execution_time.supervisor` -> `airflow.configuration`
- `airflow.sdk.execution_time.supervisor` -> `airflow.models.dagbag`
- `airflow.sdk.execution_time.supervisor` -> `airflow.settings`
- `airflow.sdk.execution_time.task_runner` -> `airflow.dag_processing.bundles.base`
- `airflow.sdk.execution_time.task_runner` -> `airflow.dag_processing.dagbag`
- `airflow.sdk.execution_time.task_runner` -> `airflow.serialization.serialized_objects`
- `airflow.sdk.importers.python_importer` -> `airflow.settings`
- `airflow.sdk.plugins_manager` -> `airflow.settings`
