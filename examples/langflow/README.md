# Langflow: `lfx` imports that reach up into `langflow`

`layers.json` here is for [langflow-ai/langflow](https://github.com/langflow-ai/langflow) at commit
`3863c7fbf4e2b95c1261edb84133c5468e5c1d8a` (2,303 Python modules: `src/lfx`, `src/backend/base`, `src/sdk` and the 28 bundle
packages under `src/bundles`; tests and examples excluded). Langflow is MIT licensed; nothing of its source is copied here, only module
names and the import graph between them.

![Rings view for Langflow: the bundles on top, langflow-base below them, lfx under that and the SDK at the bottom, the 49 imports from lfx up into langflow in lime](rings-dark.png)

## The rule

Langflow states it in its agent architecture guide,
[`docs/agents/ARCHITECTURE.md`](https://github.com/langflow-ai/langflow/blob/3863c7fbf4e2b95c1261edb84133c5468e5c1d8a/docs/agents/ARCHITECTURE.md#L26-L32),
under "Dependency rules": *"**`lfx` MUST NOT import `langflow.*`.** (`langflow-base` installs the `langflow` import package.) If LFX code
needs a service, define an interface inside `lfx` and inject the implementation from the application. Existing upward imports are known
violations; do not add more."* The same list says `langflow-base` may import `lfx`, and that the standalone `lfx-*` extensions *"MUST NOT
import application services from `langflow-base`"*.

The layers here are those sentences: the bundles (`lfx_*` packages under `src/bundles`) may import `lfx` and the SDK;
`langflow-base` (the `langflow` package) may import everything below it; `lfx` may import the SDK (`langflow_sdk`, which `lfx` depends
on). `lfx` importing a bundle is allowed here because the rule does not name it (it adds 4: `lfx.base.models.model_input_constants`
imports three vendor model components, and one `lfx` component imports `lfx_toolguard`). I found no lint or CI check for the rule, and the
guide itself calls the existing imports known violations.

## What it finds

2,214 imports cross between the four layers; **49 go from `lfx` up into `langflow`**, from 20 `lfx` modules. No bundle imports
`langflow`. These are imports that cross the rule as written, for the Langflow maintainers to judge; they are not bugs, and no blame is meant.

- By `lfx` area: `lfx.components` 16, `lfx.mcp` 11, `lfx.base` 8, `lfx.graph` 4, `lfx.helpers` 4, `lfx.interface` 3, then `custom`,
  `memory` and `services` (1 each).
- By target: `langflow.services.database` (11), `langflow.agentic.services` (10, all from the MCP flow-builder tools),
  `langflow.services.deps` (5), `langflow.api.utils` (4).
- Most are guarded: 32 sit inside a `try:` block that falls back when `langflow` is not installed (for example `lfx.helpers`, which
  imports the full `langflow.helpers` and falls back to its own), 15 are inside a function, and 2 are at module level.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/langflow/layers.json --modules examples/langflow/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/langflow/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions and `try:` blocks count.
- 17 imports are unresolved: names imported from a module path that no longer exists (for example `lfx.components.ollama.ollama`, whose
  component now lives in a bundle). None of them names `langflow`.
- The frontend (TypeScript, talks to the backend over HTTP) and `src/langflow-stepflow` are not scanned.

## The 49 imports

### lfx imports langflow-base (49)

- `lfx.base.knowledge_bases.knowledge_base_utils` -> `langflow.services.database.models.knowledge_base`
- `lfx.base.knowledge_bases.knowledge_base_utils` -> `langflow.services.deps`
- `lfx.base.mcp.util` -> `langflow.services.database.models.flow.model`
- `lfx.base.models.unified_models.build_config` -> `langflow.services.variable.service`
- `lfx.base.models.unified_models.credentials` -> `langflow.services.auth.utils`
- `lfx.base.models.unified_models.credentials` -> `langflow.services.deps`
- `lfx.base.models.unified_models.credentials` -> `langflow.services.variable.service`
- `lfx.base.tools.run_flow` -> `langflow.helpers.flow`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.api.utils.ingestion_run_service`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.api.utils.kb_helpers`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.api.utils.knowledge_base_service`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.services.database.models.jobs.model`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.services.database.models.knowledge_base.model`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.services.database.models.user.crud`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.services.deps`
- `lfx.components.files_and_knowledge.knowledge` -> `langflow.services.knowledge_base_storage.runtime`
- `lfx.components.files_and_knowledge.memory_retrieval` -> `langflow.api.utils.kb_helpers`
- `lfx.components.files_and_knowledge.memory_retrieval` -> `langflow.services.database.models.memory_base.model`
- `lfx.components.files_and_knowledge.memory_retrieval` -> `langflow.services.database.models.user.crud`
- `lfx.components.files_and_knowledge.memory_retrieval` -> `langflow.services.memory_base.kb_path_helpers`
- `lfx.components.files_and_knowledge.save_file` -> `langflow.api.v2.files`
- `lfx.components.files_and_knowledge.save_file` -> `langflow.services.database.models.user.crud`
- `lfx.components.models_and_agents.mcp_component` -> `langflow.api.v2.mcp`
- `lfx.components.models_and_agents.mcp_component` -> `langflow.services.database.models.user.crud`
- `lfx.custom.validate` -> `langflow`
- `lfx.graph.utils` -> `langflow.services.database.models.vertex_builds.crud`
- `lfx.graph.utils` -> `langflow.services.database.models.vertex_builds.model`
- `lfx.graph.utils` -> `langflow.services.deps`
- `lfx.graph.utils` -> `langflow.services.event_manager`
- `lfx.helpers` -> `langflow.helpers.base_model`
- `lfx.helpers` -> `langflow.helpers.custom`
- `lfx.helpers` -> `langflow.helpers.data`
- `lfx.helpers` -> `langflow.helpers.flow`
- `lfx.interface.components` -> `langflow.services.deps`
- `lfx.interface.components` -> `langflow.services.telemetry.schema`
- `lfx.interface.utils` -> `langflow.interface.importing.utils`
- `lfx.mcp.flow_builder_tools._state` -> `langflow.agentic.services.user_components_overlay`
- `lfx.mcp.flow_builder_tools.mutate_tools` -> `langflow.agentic.services.user_components_context`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.agent_run_context`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.assistant_service`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.component_events`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.file_events`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.flow_preparation`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.flow_run`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.flow_types`
- `lfx.mcp.flow_builder_tools.run_tools` -> `langflow.agentic.services.user_components_context`
- `lfx.mcp.flow_builder_tools.template_tools` -> `langflow.agentic.utils.template_search`
- `lfx.memory` -> `langflow.memory`
- `lfx.services.settings.groups.database` -> `langflow`
