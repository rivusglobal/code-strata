# Ray: the libraries and `ray._private`

`layers.json` here is for [ray-project/ray](https://github.com/ray-project/ray) at commit
`8ac9c86ee5dc101bb73844675381fa28e15e6e5b` (2,270 Python modules under `python/`, tests and examples excluded). Ray is Apache-2.0
licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Ray: the five libraries on top, Ray core in the middle, ray._private at the bottom, the 67 imports from the libraries into ray._private in lime](rings-dark.png)

## The rule

Ray states it in [`python/ray/_common/README.md`](https://github.com/ray-project/ray/blob/8ac9c86ee5dc101bb73844675381fa28e15e6e5b/python/ray/_common/README.md#L5):
*"All dependencies by the libraries on non-public APIs in the repo should live here. Libraries should _not_ depend on `ray._private`."*

The layers here are that sentence. "The libraries" is my mapping, taken from Ray's own overview, which names
[*"Ray's five native libraries"*](https://github.com/ray-project/ray/blob/8ac9c86ee5dc101bb73844675381fa28e15e6e5b/doc/source/ray-overview/index.md#L103):
Data, Train, Tune, Serve and RLlib (`ray.data`, `ray.train`, `ray.tune`, `ray.serve`, `ray.rllib`). They are one layer; `ray._private`
is another; the rest of `ray` (core, `ray._common`, `ray.llm`, `ray.air`, the dashboard, ...) is a third that anything may import.
I found no CI check for the rule (no import-linter config, no lint hook that names `ray._private`), so it is a written rule.

## What it finds

1,964 imports cross between the three layers; **67 go from a library into `ray._private`**, from 49 modules. These are imports that
cross the rule as written, for Ray's maintainers to judge; they are not bugs, and no blame is meant.

- By library: `ray.train` 34 (17 of them in `train.v2`), `ray.data` 21, `ray.serve` 6, `ray.tune` 6. RLlib has none.
- By target: `ray._private.ray_constants` (21), `ray._private.worker` (6), the copy of `tabulate` vendored under `ray._private.thirdparty` (6), `ray._private.dict` and `ray._private.event.export_event_logger`
  (5 each), `ray._private.state` (3), then accelerators, `utils`, `internal_api`, `grpc_utils` and others.
- The move the README asks for is under way: the same libraries already import `ray._common` 210 times.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/ray/layers.json --modules examples/ray/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/ray/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 558 imports are unresolved: generated protobuf modules (`ray.core.generated`, `ray.serve.generated`, 354) and the compiled Cython
  module `ray._raylet` (189) are not in the source tree. Five point at `ray._private` modules that are not on disk or are test helpers.
- Tests (`tests/`, `test_*.py`) and examples are excluded, so `ray._private.test_utils` is not in the graph. Vendored code under
  `ray._private.thirdparty` is included: it lives in `ray._private`, so a library that imports it counts.

## The 67 imports

### libraries import ray._private (67)

- `ray.data._internal.arrow_ops.transform_pyarrow` -> `ray._private.utils`
- `ray.data._internal.cluster_autoscaler.util` -> `ray._private.state`
- `ray.data._internal.datasource.parquet_datasink` -> `ray._private.utils`
- `ray.data._internal.execution.block_ref_counter` -> `ray._private.worker`
- `ray.data._internal.execution.interfaces.resource_request` -> `ray._private.ray_constants`
- `ray.data._internal.execution.operators.hash_shuffle` -> `ray._private.ray_constants`
- `ray.data._internal.execution.operators.map_operator` -> `ray._private.ray_constants`
- `ray.data._internal.experimental.execution.operators.actor_pool_map_operator` -> `ray._private.runtime_env.redaction`
- `ray.data._internal.metadata_exporter` -> `ray._private.event.export_event_logger`
- `ray.data._internal.operator_event_exporter` -> `ray._private.event.export_event_logger`
- `ray.data._internal.operator_schema_exporter` -> `ray._private.event.export_event_logger`
- `ray.data._internal.planner.exchange.interfaces` -> `ray._private.worker`
- `ray.data._internal.planner.exchange.pull_based_shuffle_task_scheduler` -> `ray._private.ray_constants`
- `ray.data._internal.planner.exchange.push_based_shuffle_task_scheduler` -> `ray._private.ray_constants`
- `ray.data._internal.usage.collector` -> `ray._private.worker`
- `ray.data._internal.utils.cached_ray_internals` -> `ray._private.internal_api`
- `ray.data._internal.utils.cached_ray_internals` -> `ray._private.state`
- `ray.data.context` -> `ray._private.worker`
- `ray.data.dataset` -> `ray._private.internal_api`
- `ray.data.dataset` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.data.read_api` -> `ray._private.auto_init_hook`
- `ray.serve` -> `ray._private.worker`
- `ray.serve._private.haproxy` -> `ray._private.authentication.authentication_utils`
- `ray.serve._private.haproxy` -> `ray._private.authentication.http_token_authentication`
- `ray.serve._private.replica` -> `ray._private.grpc_utils`
- `ray.serve._private.request_router.replica_wrapper` -> `ray._private.grpc_utils`
- `ray.serve.schema` -> `ray._private.label_utils`
- `ray.train._internal.backend_executor` -> `ray._private.accelerators.amd_gpu`
- `ray.train._internal.backend_executor` -> `ray._private.accelerators.neuron`
- `ray.train._internal.backend_executor` -> `ray._private.accelerators.npu`
- `ray.train._internal.backend_executor` -> `ray._private.accelerators.nvidia_gpu`
- `ray.train._internal.backend_executor` -> `ray._private.ray_constants`
- `ray.train._internal.checkpoint_manager` -> `ray._private.dict`
- `ray.train._internal.checkpoint_manager` -> `ray._private.ray_constants`
- `ray.train._internal.state.state_actor` -> `ray._private.event.export_event_logger`
- `ray.train._internal.syncer` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.train.base_trainer` -> `ray._private.dict`
- `ray.train.constants` -> `ray._private.ray_constants`
- `ray.train.constants` -> `ray._private.worker`
- `ray.train.data_parallel_trainer` -> `ray._private.ray_constants`
- `ray.train.data_parallel_trainer` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.train.health.nccl_ras.check` -> `ray._private.ray_constants`
- `ray.train.torch.config` -> `ray._private.accelerators.tpu`
- `ray.train.torch.config` -> `ray._private.ray_constants`
- `ray.train.v2._internal.callbacks.accelerators` -> `ray._private.accelerators.nvidia_gpu`
- `ray.train.v2._internal.callbacks.accelerators` -> `ray._private.ray_constants`
- `ray.train.v2._internal.constants` -> `ray._private.ray_constants`
- `ray.train.v2._internal.execution.checkpoint.checkpoint_manager` -> `ray._private.ray_constants`
- `ray.train.v2._internal.execution.controller.controller` -> `ray._private.ray_constants`
- `ray.train.v2._internal.execution.worker_group.poll` -> `ray._private.ray_logging`
- `ray.train.v2._internal.execution.worker_group.worker` -> `ray._private.ray_constants`
- `ray.train.v2._internal.execution.worker_group.worker_group` -> `ray._private.accelerators`
- `ray.train.v2._internal.execution.worker_group.worker_group` -> `ray._private.ray_constants`
- `ray.train.v2._internal.execution.worker_group.worker_group` -> `ray._private.state`
- `ray.train.v2._internal.logging.logging` -> `ray._private.log`
- `ray.train.v2._internal.logging.patch_print` -> `ray._private.ray_constants`
- `ray.train.v2._internal.state.state_actor` -> `ray._private.event.export_event_logger`
- `ray.train.v2._internal.state.state_actor` -> `ray._private.ray_constants`
- `ray.train.v2.api.data_parallel_trainer` -> `ray._private.ray_constants`
- `ray.train.v2.jax.config` -> `ray._private.accelerators.tpu`
- `ray.train.v2.jax.config` -> `ray._private.ray_constants`
- `ray.tune.cli.commands` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.tune.experimental.output` -> `ray._private.dict`
- `ray.tune.experimental.output` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.tune.progress_reporter` -> `ray._private.dict`
- `ray.tune.progress_reporter` -> `ray._private.thirdparty.tabulate.tabulate`
- `ray.tune.utils.util` -> `ray._private.dict`
