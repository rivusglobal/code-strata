# PostHog: core imports product internals 449 times

`layers.json` here is for [PostHog/posthog](https://github.com/PostHog/posthog) at commit
`f03d255db2d5325d513c4e7c433459032edce6bd` (17,657 Python modules of `posthog`, `common` and `products`; tests, migrations and `ee/` excluded).
PostHog is MIT licensed outside its `ee/` directory, which has its own license and is not scanned; nothing of the source is copied here, only module
names and the import graph between them.

![Figure for PostHog: the 449 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

PostHog's [`products/architecture.md`](https://github.com/PostHog/posthog/blob/f03d255db2d5325d513c4e7c433459032edce6bd/products/architecture.md#L415) says: *"Each product exposes a facade via the `backend/facade/` package —
the only place core and other products may import from (Hoglint's `public-surface` rule reports any other import)."* The same file adds that
[*"Core reaches a product's views only through `routes.py`"*](https://github.com/PostHog/posthog/blob/f03d255db2d5325d513c4e7c433459032edce6bd/products/architecture.md#L348).

The layers here are the core half of that rule, with the allowances Hoglint's `public-surface` rule gives it in
[`tools/hoglint/presets/posthog.toml`](https://github.com/PostHog/posthog/blob/f03d255db2d5325d513c4e7c433459032edce6bd/tools/hoglint/presets/posthog.toml):

- `core`: `posthog` and `common`.
- `facade`: what a product exports to core (`backend/facade`, `routes.py`, `webhook_consumers.py`, `data_freshness.py`, `scopes.py`, the access
  control mixin modules) and the interfaces the preset declares permanent (the `warehouse_sources` models and database sources, among others).
- `registration`: the core registration points the preset names. They alone may also import `wiring`.
- `wiring`: each product's `temporal`, `hogql_queries`, `max_tools` and `tasks`, and `posthog.temporal.ai_observability`, which the preset
  assigns to a product.
- `internals`: everything else under `products/`.
- `other`: the rest (`tools`, `services`, `packages` and root files), which the rule does not mention, so nothing about it is judged.

Imports between two products are not judged: both sides sit in the same layer here, and code-strata always allows imports inside one layer.

## What it finds

27,171 imports cross between layers; **449 go from core past what a product exports**, from 208 core modules into 189 product modules. These are
imports that cross the rule as written, for PostHog's maintainers to judge; they are not bugs, and no blame is meant.

- What core reaches for: `backend.models` (251), `backend.presentation` (24), `backend.api` (13), `backend.hogql_queries` (10),
  `backend.property_access_control` (10).
- Which core packages: `posthog.api` (112), `posthog.tasks` (56), `posthog.temporal` (51), `posthog.models` (49), `posthog.management` (44),
  `posthog.hogql` (33), `posthog.dags` (28).
- Which products: `cohorts` (56), `event_definitions` (53), `feature_flags` (48), `cdp` (45), `access_control` (28), `exports` (25), `alerts` (25).

## Why CI does not block them

PostHog says the boundary is still being migrated to:

- The same file: *"During migration, existing cross-product model imports stay, and `public-surface` reports them."* `public-surface` only
  reports; it does not block.
- [`products/isolation_baseline.txt`](https://github.com/PostHog/posthog/blob/f03d255db2d5325d513c4e7c433459032edce6bd/products/isolation_baseline.txt) lists the 48 backend products that do not yet pass Hoglint's
  "Isolated" level. **373 of the 449** imports go into one of those 48.
- I did not run Hoglint, so the 449 are not checked against its own output. This scan places whole modules, so it allows an import of any name
  from an allowed module.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/posthog/layers.json --modules examples/posthog/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/posthog/layers.json --out modules.json`
(about a minute). It is a large example: the folder is about 9 MB.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- Django reaches models without imports (`apps.get_model`, `INSTALLED_APPS`, admin autodiscovery), and PostHog loads product modules by name
  (`load_product_modules`). None of that is an import edge, so none of it is counted. The architecture doc says the same about import graphs.
- 98 imports are unresolved: most point into excluded folders (`migrations`, `test`).
- `ee/` is not scanned, so imports from `ee` into products are not counted.
- The frontend (TypeScript) is not scanned; the rule here is the Python one.

## The 449 imports

### core imports internals (423)

- `posthog.admin.admins.cohort_admin` -> `products.cohorts.backend.models.cohort`
- `posthog.admin.admins.conversation_admin` -> `products.posthog_ai.backend.models.assistant`
- `posthog.admin.console.conversation_checkpoints_tool` -> `products.posthog_ai.backend.models.assistant`
- `posthog.api.advanced_activity_logs.viewset` -> `products.exports.backend.models.exported_asset`
- `posthog.api.advanced_activity_logs.viewset` -> `products.exports.backend.source_authentication`
- `posthog.api.cohort` -> `products.cdp.backend.filters`
- `posthog.api.cohort` -> `products.cohorts.backend.cohort_enablement`
- `posthog.api.cohort` -> `products.cohorts.backend.models.calculation_history`
- `posthog.api.cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.api.cohort` -> `products.cohorts.backend.models.dependencies`
- `posthog.api.cohort` -> `products.cohorts.backend.models.leaf_shape`
- `posthog.api.cohort` -> `products.cohorts.backend.models.util`
- `posthog.api.cohort` -> `products.cohorts.backend.models.validation`
- `posthog.api.cohort` -> `products.cohorts.backend.parity.eligibility`
- `posthog.api.cohort` -> `products.cohorts.backend.parity.tzdates`
- `posthog.api.cohort` -> `products.cohorts.backend.realtime_state`
- `posthog.api.cohort` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.api.cohort` -> `products.feature_flags.backend.realtime_targeting`
- `posthog.api.cohort` -> `products.surveys.backend.models`
- `posthog.api.comments` -> `products.conversations.backend.models.ticket`
- `posthog.api.comments` -> `products.conversations.backend.reply_dedupe`
- `posthog.api.debug_ch_queries` -> `products.analytics_platform.backend.models`
- `posthog.api.documentation` -> `products.feature_flags.backend.types`
- `posthog.api.event` -> `products.access_control.backend.property_access_control`
- `posthog.api.event` -> `products.event_definitions.backend.models`
- `posthog.api.event` -> `products.event_definitions.backend.models.property_definition`
- `posthog.api.event_definition` -> `products.event_definitions.backend.models`
- `posthog.api.event_definition` -> `products.event_definitions.backend.models.property_definition`
- `posthog.api.event_definition_generators.base` -> `products.event_definitions.backend.models`
- `posthog.api.event_definition_generators.base` -> `products.event_definitions.backend.models.property_definition`
- `posthog.api.event_definition_generators.golang` -> `products.event_definitions.backend.models`
- `posthog.api.event_definition_generators.python` -> `products.event_definitions.backend.models`
- `posthog.api.event_definition_generators.typescript` -> `products.event_definitions.backend.models`
- `posthog.api.event_schema` -> `products.event_definitions.backend.models`
- `posthog.api.file_system.deletion` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.api.file_system.registrations` -> `products.cdp.backend.internal_events`
- `posthog.api.file_system.registrations` -> `products.cdp.backend.models.hog_functions.utils`
- `posthog.api.integration` -> `products.slack_app.backend.services.slack_auth`
- `posthog.api.livestream` -> `products.access_control.backend.property_access_control`
- `posthog.api.livestream` -> `products.event_definitions.backend.models`
- `posthog.api.llm_prompt` -> `products.ai_observability.backend.activity_logging`
- `posthog.api.llm_prompt` -> `products.ai_observability.backend.api.metrics`
- `posthog.api.llm_prompt` -> `products.ai_observability.backend.models.llm_prompt`
- `posthog.api.llm_prompt` -> `products.ai_observability.backend.prompt_references`
- `posthog.api.llm_prompt_serializers` -> `products.ai_observability.backend.activity_logging`
- `posthog.api.llm_prompt_serializers` -> `products.ai_observability.backend.models.llm_prompt`
- `posthog.api.llm_prompt_serializers` -> `products.ai_observability.backend.prompt_references`
- `posthog.api.materialized_column_slot` -> `products.event_definitions.backend.models`
- `posthog.api.metalytics` -> `products.cdp.backend.models.plugin`
- `posthog.api.my_notifications` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.api.my_notifications` -> `products.cohorts.backend.models.cohort`
- `posthog.api.my_notifications` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.api.object_media_preview` -> `products.event_definitions.backend.models`
- `posthog.api.organization` -> `products.access_control.backend.models.role`
- `posthog.api.organization` -> `products.authorization.backend.presentation.querysets`
- `posthog.api.person` -> `products.access_control.backend.property_access_control`
- `posthog.api.person` -> `products.cohorts.backend.models.cohort`
- `posthog.api.person` -> `products.cohorts.backend.models.util`
- `posthog.api.person` -> `products.event_definitions.backend.models`
- `posthog.api.person` -> `products.workflows.backend.presentation.views.message_assets`
- `posthog.api.project` -> `products.authorization.backend.presentation.querysets`
- `posthog.api.project` -> `products.feature_flags.backend.models`
- `posthog.api.project` -> `products.feature_flags.backend.models.evaluation_context`
- `posthog.api.project` -> `products.feature_flags.backend.session_recording_links`
- `posthog.api.project_secret_api_key` -> `products.conversations.backend.services.signing_secrets`
- `posthog.api.resource_transfer` -> `products.authorization.backend.presentation.querysets`
- `posthog.api.resource_transfer` -> `products.authorization.backend.presentation.resources`
- `posthog.api.role_external_reference` -> `products.access_control.backend.models.role`
- `posthog.api.role_external_reference` -> `products.access_control.backend.models.role_external_reference`
- `posthog.api.routing` -> `products.authorization.backend.presentation.querysets`
- `posthog.api.schema_property_group` -> `products.event_definitions.backend.models`
- `posthog.api.scim.group` -> `products.access_control.backend.models.role`
- `posthog.api.scim.user` -> `products.access_control.backend.models.role`
- `posthog.api.scim.views` -> `products.access_control.backend.models.role`
- `posthog.api.sdk_health` -> `products.growth.backend.constants`
- `posthog.api.sdk_health` -> `products.growth.backend.sdk_health`
- `posthog.api.sdk_health` -> `products.growth.backend.team_sdk_versions`
- `posthog.api.search` -> `products.cohorts.backend.models.cohort`
- `posthog.api.search` -> `products.early_access_features.backend.models`
- `posthog.api.search` -> `products.event_definitions.backend.models`
- `posthog.api.search` -> `products.event_definitions.backend.models.property_definition`
- `posthog.api.search` -> `products.experiments.backend.models.experiment`
- `posthog.api.search` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.api.search` -> `products.notebooks.backend.models`
- `posthog.api.search` -> `products.surveys.backend.models`
- `posthog.api.services.llm_prompt` -> `products.ai_observability.backend.activity_logging`
- `posthog.api.services.llm_prompt` -> `products.ai_observability.backend.models.llm_prompt`
- `posthog.api.services.llm_prompt` -> `products.ai_observability.backend.prompt_references`
- `posthog.api.services.query` -> `products.data_tools.backend.models.join`
- `posthog.api.sharing` -> `products.cohorts.backend.models.cohort`
- `posthog.api.sharing` -> `products.dashboards.backend.presentation.views.dashboard`
- `posthog.api.sharing` -> `products.exports.backend.api.exports`
- `posthog.api.sharing` -> `products.exports.backend.models.exported_asset`
- `posthog.api.sharing` -> `products.exports.backend.url_security`
- `posthog.api.sharing` -> `products.notebooks.backend.models`
- `posthog.api.sharing` -> `products.notebooks.backend.presentation.views.notebook`
- `posthog.api.sharing` -> `products.product_analytics.backend.presentation.insight`
- `posthog.api.sharing_publish_gate` -> `products.notebooks.backend.models`
- `posthog.api.team.conversations_settings` -> `products.conversations.backend.api.ai_context`
- `posthog.api.team.conversations_settings` -> `products.conversations.backend.api.ai_reply_playbook`
- `posthog.api.team.conversations_settings` -> `products.conversations.backend.models.constants`
- `posthog.api.team.integration_config` -> `products.feature_flags.backend.models.evaluation_context`
- `posthog.api.team.integration_config` -> `products.logs.backend.models`
- `posthog.api.team.session_recording_settings` -> `products.feature_flags.backend.session_recording_links`
- `posthog.api.team.team_config` -> `products.feature_flags.backend.models.team_feature_flag_policy_config`
- `posthog.api.team.team_serializer` -> `products.cohorts.backend.realtime_limits`
- `posthog.api.team.team_serializer` -> `products.feature_flags.backend.realtime_targeting`
- `posthog.api.team.team_serializer` -> `products.feature_flags.backend.session_recording_links`
- `posthog.api.team.viewsets` -> `products.authorization.backend.presentation.querysets`
- `posthog.api.user_integration` -> `products.slack_app.backend.feature_flags`
- `posthog.api.user_integration` -> `products.slack_app.backend.services.slack_user_oauth`
- `posthog.api.welcome` -> `products.authorization.backend.presentation.querysets`
- `posthog.caching.organization_serializer_cache` -> `products.access_control.backend.models.access_control`
- `posthog.caching.organization_serializer_cache` -> `products.access_control.backend.models.role`
- `posthog.clickhouse.schema` -> `products.cohorts.backend.models.sql`
- `posthog.clickhouse.schema` -> `products.event_definitions.backend.sql`
- `posthog.cohort_resave` -> `products.cohorts.backend.models.cohort`
- `posthog.cohort_resave` -> `products.cohorts.backend.models.util`
- `posthog.cohort_resave` -> `products.feature_flags.backend.flags_cache`
- `posthog.dags.backfill_internal_test_users_cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.dags.locations.growth` -> `products.growth.dags.ai_enrichment`
- `posthog.dags.locations.growth` -> `products.growth.dags.custom_product_push_campaigns`
- `posthog.dags.locations.growth` -> `products.growth.dags.github_sdk_versions`
- `posthog.dags.locations.growth` -> `products.growth.dags.identity_matching`
- `posthog.dags.locations.growth` -> `products.growth.dags.oauth`
- `posthog.dags.locations.growth` -> `products.growth.dags.product_push_campaigns`
- `posthog.dags.locations.growth` -> `products.growth.dags.sdk_versions_rollup`
- `posthog.dags.locations.growth` -> `products.growth.dags.team_production_event_activation`
- `posthog.dags.locations.revenue_analytics` -> `products.revenue_analytics.dags.exchange_rate`
- `posthog.dags.locations.web_analytics` -> `products.customer_analytics.dags.cache_account_favicons`
- `posthog.dags.locations.web_analytics` -> `products.marketing_analytics.dags.marketing_precompute`
- `posthog.dags.locations.web_analytics` -> `products.marketing_analytics.dags.marketing_sessions_precompute`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.cache_favicons`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.cache_warming`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.clear_oom_pins`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.eager_web_analytics_precompute`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.health_rollups`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.migrate_custom_bot_rules`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_analytics_watchdog`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_dimensional_precompute`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_pre_aggregated_accuracy`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_preaggregated`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_preaggregated_asset_checks`
- `posthog.dags.locations.web_analytics` -> `products.web_analytics.dags.web_preaggregated_team_selection`
- `posthog.dags.postgres_to_clickhouse_etl` -> `products.feature_flags.backend.encrypted_flag_payloads`
- `posthog.dags.property_definitions` -> `products.event_definitions.backend.models.property_definition`
- `posthog.dags.warehouse_object_reads_daily` -> `products.web_analytics.dags.web_preaggregated_utils`
- `posthog.data_freshness` -> `products.event_definitions.backend.models.event_definition`
- `posthog.hogql.autocomplete` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.database.database` -> `products.data_tools.backend.models.expression`
- `posthog.hogql.database.database` -> `products.data_tools.backend.models.join`
- `posthog.hogql.database.database` -> `products.revenue_analytics.backend.views`
- `posthog.hogql.database.database` -> `products.revenue_analytics.backend.views.orchestrator`
- `posthog.hogql.database.schema.cohort_people` -> `products.cohorts.backend.models.cohort`
- `posthog.hogql.database.schema.groups_revenue_analytics` -> `products.revenue_analytics.backend.views`
- `posthog.hogql.database.schema.persons_revenue_analytics` -> `products.revenue_analytics.backend.views`
- `posthog.hogql.database.schema.sessions_v1` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.database.schema.sessions_v2` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.database.schema.sessions_v3` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.database.schema.system` -> `products.event_definitions.backend.models`
- `posthog.hogql.database.schema.util.revenue_analytics` -> `products.revenue_analytics.backend.views.schemas`
- `posthog.hogql.database.schema.util.where_clause_extractor` -> `products.event_definitions.backend.models.event_definition`
- `posthog.hogql.functions.cohort` -> `products.cohorts.backend.models.calculation_history`
- `posthog.hogql.functions.cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.hogql.printer.utils` -> `products.access_control.backend.property_access_control`
- `posthog.hogql.property` -> `products.cohorts.backend.models.cohort`
- `posthog.hogql.property` -> `products.data_tools.backend.models.join`
- `posthog.hogql.property` -> `products.event_definitions.backend.models`
- `posthog.hogql.property` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.property_metadata` -> `products.event_definitions.backend.models`
- `posthog.hogql.query` -> `products.analytics_platform.backend.lazy_computation.lazy_computation_transformer`
- `posthog.hogql.restricted_properties` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.taxonomy_validation` -> `products.event_definitions.backend.models`
- `posthog.hogql.taxonomy_validation` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql.transforms.in_cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.hogql_queries.actor_strategies` -> `products.event_definitions.backend.models`
- `posthog.hogql_queries.actor_strategies` -> `products.event_definitions.backend.models.property_definition`
- `posthog.hogql_queries.ai.suggested_questions_query_runner` -> `products.posthog_ai.backend.models.assistant`
- `posthog.hogql_queries.events_query_runner` -> `products.access_control.backend.property_access_control`
- `posthog.hogql_queries.events_query_runner` -> `products.event_definitions.backend.models`
- `posthog.hogql_queries.hogql_cohort_query` -> `products.cohorts.backend.models.cohort`
- `posthog.hogql_queries.property_values_query_runner` -> `products.access_control.backend.property_access_control`
- `posthog.hogql_queries.property_values_query_runner` -> `products.event_definitions.backend.models`
- `posthog.llm.semantic_enrichment` -> `products.posthog_ai.backend.models.assistant`
- `posthog.management.commands.analyze_flags_cache_sizes` -> `products.feature_flags.backend.flags_cache`
- `posthog.management.commands.calculate_cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.management.commands.change_plugin_config_referenced_plugin` -> `products.cdp.backend.models.plugin`
- `posthog.management.commands.change_plugin_private_access` -> `products.cdp.backend.models.plugin`
- `posthog.management.commands.ensure_migration_defaults` -> `products.growth.backend.models`
- `posthog.management.commands.generate_random_product_tours` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.management.commands.generate_random_product_tours` -> `products.product_tours.backend.models`
- `posthog.management.commands.generate_random_surveys` -> `products.surveys.backend.models`
- `posthog.management.commands.migrate_hooks` -> `products.cdp.backend.api.hooks`
- `posthog.management.commands.migrate_hooks` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.migrate_hooks` -> `products.cdp.backend.models.hook`
- `posthog.management.commands.migrate_legacy_destinations_to_hog_functions` -> `products.cdp.backend.legacy_destination_migration`
- `posthog.management.commands.migrate_legacy_geoip_transformations` -> `products.cdp.backend.models.hog_function_template`
- `posthog.management.commands.migrate_legacy_geoip_transformations` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.migrate_legacy_geoip_transformations` -> `products.cdp.backend.validation`
- `posthog.management.commands.migrate_plugins_to_hog_functions` -> `products.cdp.backend.plugin_migrations`
- `posthog.management.commands.notify_uncompilable_hog_function_filters` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.reencrypt_flag_payloads` -> `products.feature_flags.backend.encrypted_flag_payloads`
- `posthog.management.commands.reencrypt_flag_payloads` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.management.commands.refresh_hog_functions` -> `products.cdp.backend.filters`
- `posthog.management.commands.refresh_hog_functions` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.refresh_hog_functions` -> `products.cdp.backend.validation`
- `posthog.management.commands.resave_cohorts` -> `products.cohorts.backend.realtime_teams`
- `posthog.management.commands.resave_hog_functions` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.run_rbac_migrations` -> `products.access_control.backend.models.organization_resource_access`
- `posthog.management.commands.run_rbac_migrations` -> `products.access_control.backend.models.role`
- `posthog.management.commands.setup_dev` -> `products.cdp.backend.models.plugin`
- `posthog.management.commands.setup_dev` -> `products.event_definitions.backend.models`
- `posthog.management.commands.setup_dev` -> `products.event_definitions.backend.models.event_definition`
- `posthog.management.commands.setup_dev` -> `products.event_definitions.backend.models.property_definition`
- `posthog.management.commands.survey_cohort_bytecode_stl` -> `products.cohorts.backend.models.cohort`
- `posthog.management.commands.sync_feature_flags` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.management.commands.sync_feature_flags_from_api` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.management.commands.sync_hog_function_templates` -> `products.cdp.backend.models.hog_function_template`
- `posthog.management.commands.sync_hog_function_templates` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.sync_hog_function_templates` -> `products.cdp.backend.templates`
- `posthog.management.commands.sync_hog_function_templates` -> `products.cdp.backend.templates.hog_function_template`
- `posthog.management.commands.update_hog_function_code` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.management.commands.update_hog_function_code` -> `products.cdp.backend.validation`
- `posthog.management.commands.verify_flag_definitions_cache` -> `products.feature_flags.backend.local_evaluation`
- `posthog.management.commands.verify_flags_cache` -> `products.feature_flags.backend.flags_cache`
- `posthog.management.commands.warm_flag_definitions_cache` -> `products.feature_flags.backend.local_evaluation`
- `posthog.management.commands.warm_flags_cache` -> `products.feature_flags.backend.flags_cache`
- `posthog.middleware` -> `products.cohorts.backend.models.cohort`
- `posthog.middleware` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.middleware` -> `products.notebooks.backend.models`
- `posthog.models.activity_logging.activity_log` -> `products.cdp.backend.internal_events`
- `posthog.models.activity_logging.activity_log` -> `products.dashboards.backend.models.dashboard`
- `posthog.models.activity_logging.activity_log` -> `products.dashboards.backend.models.dashboard_tile`
- `posthog.models.comment.utils` -> `products.cdp.backend.internal_events`
- `posthog.models.file_system.unfiled_file_saver` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.models.file_system.unfiled_file_saver` -> `products.cohorts.backend.models.cohort`
- `posthog.models.file_system.unfiled_file_saver` -> `products.early_access_features.backend.models`
- `posthog.models.file_system.unfiled_file_saver` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.models.file_system.unfiled_file_saver` -> `products.notebooks.backend.models`
- `posthog.models.file_system.unfiled_file_saver` -> `products.surveys.backend.models`
- `posthog.models.group_usage_metric` -> `products.cdp.backend.filters`
- `posthog.models.materialized_column_slots` -> `products.event_definitions.backend.models`
- `posthog.models.organization_invite` -> `products.access_control.backend.models.access_control`
- `posthog.models.product_intent.product_intent` -> `products.event_definitions.backend.models.event_definition`
- `posthog.models.product_intent.product_intent` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.models.product_intent.product_intent` -> `products.product_tours.backend.models`
- `posthog.models.product_intent.product_intent` -> `products.surveys.backend.models`
- `posthog.models.property.parse` -> `products.cohorts.backend.models.cohort`
- `posthog.models.property.parse` -> `products.cohorts.backend.models.util`
- `posthog.models.remote_config` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.models.remote_config` -> `products.cdp.backend.models.plugin`
- `posthog.models.remote_config` -> `products.cdp.backend.site_functions`
- `posthog.models.remote_config` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.models.remote_config` -> `products.product_tours.backend.models`
- `posthog.models.remote_config` -> `products.surveys.backend.api.survey`
- `posthog.models.remote_config` -> `products.surveys.backend.models`
- `posthog.models.remote_config` -> `products.web_analytics.backend.remote_config`
- `posthog.models.resource_transfer.visitors.cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.early_access_feature` -> `products.early_access_features.backend.models`
- `posthog.models.resource_transfer.visitors.experiment` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.experiment_holdout` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.experiment_saved_metric` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.feature_flag` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.feature_flag` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.models.resource_transfer.visitors.feature_flag` -> `products.feature_flags.backend.reserved_variant_keys`
- `posthog.models.resource_transfer.visitors.insight` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.survey` -> `products.cohorts.backend.models.cohort`
- `posthog.models.resource_transfer.visitors.survey` -> `products.surveys.backend.models`
- `posthog.models.team.logs_retention` -> `products.logs.backend.models`
- `posthog.models.team.team` -> `products.access_control.backend.models.access_control`
- `posthog.models.team.team` -> `products.access_control.backend.models.role`
- `posthog.models.team.team` -> `products.cohorts.backend.models.cohort`
- `posthog.models.team.util` -> `products.ai_observability.backend.models.evaluations`
- `posthog.models.team.util` -> `products.cohorts.backend.models.cohort`
- `posthog.models.team.util` -> `products.cohorts.backend.models.util`
- `posthog.models.team.util` -> `products.early_access_features.backend.models`
- `posthog.models.team.util` -> `products.event_definitions.backend.models`
- `posthog.models.user` -> `products.access_control.backend.models.role`
- `posthog.permissions` -> `products.authorization.backend.presentation.querysets`
- `posthog.permissions` -> `products.authorization.backend.presentation.resources`
- `posthog.plugins.site` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.plugins.site` -> `products.cdp.backend.models.plugin`
- `posthog.session_recordings.queries.session_replay_events` -> `products.access_control.backend.property_access_control`
- `posthog.session_recordings.queries.session_replay_events` -> `products.event_definitions.backend.models.property_definition`
- `posthog.session_recordings.queries.sub_queries.cohort_subquery` -> `products.cohorts.backend.models.cohort`
- `posthog.session_recordings.queries.sub_queries.events_subquery` -> `products.event_definitions.backend.models`
- `posthog.session_recordings.synthetic_playlists` -> `products.exports.backend.models.exported_asset`
- `posthog.storage.gateway_credential_signal_handlers` -> `products.access_control.backend.models.access_control`
- `posthog.storage.gateway_credential_signal_handlers` -> `products.access_control.backend.models.role`
- `posthog.storage.llm_prompt_cache` -> `products.ai_observability.backend.models.llm_prompt`
- `posthog.storage.llm_prompt_cache_payloads` -> `products.ai_observability.backend.models.llm_prompt`
- `posthog.storage.team_metadata_cache` -> `products.cohorts.backend.models.team_access`
- `posthog.storage.team_metadata_cache` -> `products.feature_flags.backend.models.team_feature_flag_policy_config`
- `posthog.storage.team_metadata_cache` -> `products.feature_flags.backend.models.team_feature_flags_config`
- `posthog.storage.team_metadata_signal_handlers` -> `products.cohorts.backend.models.team_access`
- `posthog.storage.team_metadata_signal_handlers` -> `products.feature_flags.backend.models.team_feature_flag_policy_config`
- `posthog.tasks.activity_log` -> `products.cdp.backend.internal_events`
- `posthog.tasks.ai_observability_usage_report` -> `products.ai_observability.backend.offline_evaluation_billing`
- `posthog.tasks.alerts.investigation_notifications` -> `products.alerts.backend.insight_alert_state_machine`
- `posthog.tasks.alerts.investigation_notifications` -> `products.alerts.backend.models.alert`
- `posthog.tasks.alerts.metrics_investigation` -> `products.alerts.backend.models.alert`
- `posthog.tasks.alerts.schedule_restriction` -> `products.alerts.backend.models.alert`
- `posthog.tasks.alerts.trends` -> `products.alerts.backend.evaluation.contract`
- `posthog.tasks.alerts.utils` -> `products.alerts.backend.insight_alert_state_machine`
- `posthog.tasks.alerts.utils` -> `products.alerts.backend.models.alert`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.backfill.finalize`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.backfill.observe`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.backfill.runs`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.models.backfill`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.models.calculation_history`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.models.cohort`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.models.util`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.realtime_teams`
- `posthog.tasks.calculate_cohort` -> `products.cohorts.backend.static_reconciliation`
- `posthog.tasks.early_access_feature` -> `products.early_access_features.backend.models`
- `posthog.tasks.early_access_feature` -> `products.surveys.backend.models`
- `posthog.tasks.email` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.tasks.email` -> `products.cdp.backend.models.plugin`
- `posthog.tasks.email` -> `products.conversations.backend.models`
- `posthog.tasks.exporter` -> `products.exports.backend.models.exported_asset`
- `posthog.tasks.exporter` -> `products.exports.backend.source_authentication`
- `posthog.tasks.hypercache_verification` -> `products.feature_flags.backend.flags_cache`
- `posthog.tasks.hypercache_verification` -> `products.feature_flags.backend.local_evaluation`
- `posthog.tasks.plugin_server` -> `products.cdp.backend.models.plugin`
- `posthog.tasks.process_scheduled_changes` -> `products.approvals.backend.exceptions`
- `posthog.tasks.process_scheduled_changes` -> `products.approvals.backend.scheduled_changes`
- `posthog.tasks.process_scheduled_changes` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.tasks.process_scheduled_changes` -> `products.feature_flags.backend.models.scheduled_change`
- `posthog.tasks.stop_surveys_reached_target` -> `products.surveys.backend.models`
- `posthog.tasks.survey_system_stop` -> `products.surveys.backend.models`
- `posthog.tasks.surveys` -> `products.surveys.backend.models`
- `posthog.tasks.tasks` -> `products.exports.backend.models.exported_asset`
- `posthog.tasks.tasks` -> `products.exports.backend.stuck_exports`
- `posthog.tasks.tasks` -> `products.feature_flags.backend.flag_analytics`
- `posthog.tasks.tasks` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.tasks.update_survey_adaptive_sampling` -> `products.surveys.backend.models`
- `posthog.tasks.update_survey_iteration` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.tasks.update_survey_iteration` -> `products.surveys.backend.internal_targeting`
- `posthog.tasks.update_survey_iteration` -> `products.surveys.backend.models`
- `posthog.tasks.usage_report` -> `products.ai_observability.backend.offline_evaluation_billing`
- `posthog.tasks.usage_report` -> `products.cdp.backend.models.hog_functions.hog_function`
- `posthog.tasks.usage_report` -> `products.cdp.backend.models.plugin`
- `posthog.tasks.usage_report` -> `products.feature_flags.backend.flag_analytics`
- `posthog.tasks.usage_report` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.tasks.usage_report` -> `products.replay_vision.backend.billing`
- `posthog.tasks.usage_report` -> `products.replay_vision.backend.models.replay_scanner`
- `posthog.tasks.usage_report` -> `products.replay_vision.backend.quota`
- `posthog.tasks.usage_report` -> `products.surveys.backend.models`
- `posthog.tasks.usage_report` -> `products.surveys.backend.util`
- `posthog.taxonomy.property_access` -> `products.access_control.backend.property_access_control`
- `posthog.taxonomy.property_access` -> `products.event_definitions.backend.models`
- `posthog.taxonomy.property_definition_api` -> `products.access_control.backend.property_access_control`
- `posthog.taxonomy.property_definition_api` -> `products.event_definitions.backend.models`
- `posthog.taxonomy.property_definition_api` -> `products.event_definitions.backend.models.property_definition`
- `posthog.temporal.ai.anomaly_investigation.evaluated` -> `products.alerts.backend.models.alert`
- `posthog.temporal.ai.anomaly_investigation.evaluated` -> `products.alerts.backend.models.investigation`
- `posthog.temporal.ai.anomaly_investigation.notebook` -> `products.alerts.backend.models.alert`
- `posthog.temporal.ai.anomaly_investigation.runner` -> `products.alerts.backend.models.alert`
- `posthog.temporal.ai.anomaly_investigation.tools` -> `products.alerts.backend.evaluation.detector`
- `posthog.temporal.ai.anomaly_investigation.tools` -> `products.alerts.backend.models.alert`
- `posthog.temporal.ai.anomaly_investigation.workflow` -> `products.alerts.backend.investigation_episode`
- `posthog.temporal.ai.anomaly_investigation.workflow` -> `products.alerts.backend.models.alert`
- `posthog.temporal.ai.anomaly_investigation.workflow` -> `products.alerts.backend.models.investigation`
- `posthog.temporal.ai.chat_agent` -> `products.posthog_ai.backend.models.assistant`
- `posthog.temporal.ai.research_agent` -> `products.posthog_ai.backend.models.assistant`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.evaluation`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.evaluation.contract`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.evaluation.validation`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.insight_alert_state_machine`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.models.alert`
- `posthog.temporal.alerts.activities` -> `products.alerts.backend.models.investigation`
- `posthog.temporal.alerts.alert_firing_signal` -> `products.alerts.backend.models.alert`
- `posthog.temporal.alerts.investigation` -> `products.alerts.backend.investigation_episode`
- `posthog.temporal.alerts.investigation` -> `products.alerts.backend.models.alert`
- `posthog.temporal.cleanup_property_definitions.activities` -> `products.event_definitions.backend.models`
- `posthog.temporal.cleanup_property_definitions.activities` -> `products.event_definitions.backend.models.event_property`
- `posthog.temporal.cleanup_property_definitions.types` -> `products.event_definitions.backend.models.property_definition`
- `posthog.temporal.event_screenshots.activities` -> `products.exports.backend.models.exported_asset`
- `posthog.temporal.exports.activities` -> `products.exports.backend.models.exported_asset`
- `posthog.temporal.health_checks.alerts` -> `products.cdp.backend.internal_events`
- `posthog.temporal.mcp_analytics.intent_clustering.activities` -> `products.mcp_analytics.backend.intent_clustering`
- `posthog.temporal.mcp_analytics.intent_clustering.activities` -> `products.mcp_analytics.backend.models`
- `posthog.temporal.session_replay.rasterize_recording.activities.rasterize` -> `products.exports.backend.analytics`
- `posthog.temporal.session_replay.rasterize_recording.activities.rasterize` -> `products.exports.backend.models.exported_asset`
- `posthog.temporal.session_replay.rasterize_recording.activities.rasterize` -> `products.exports.backend.source_authentication`
- `posthog.temporal.session_replay.rasterize_recording.activities.record_failure` -> `products.exports.backend.models.exported_asset`
- `posthog.temporal.usage_report.aggregator` -> `products.ai_observability.backend.offline_evaluation_billing`
- `posthog.temporal.usage_report.queries` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.temporal.usage_report.queries` -> `products.replay_vision.backend.models.replay_scanner`
- `posthog.temporal.usage_report.queries` -> `products.surveys.backend.models`
- `posthog.temporal.weekly_digest.activities` -> `products.growth.backend.product_push.selection`
- `posthog.temporal.weekly_digest.queries` -> `products.event_definitions.backend.models.event_definition`
- `posthog.temporal.weekly_digest.queries` -> `products.feature_flags.backend.models.feature_flag`
- `posthog.temporal.weekly_digest.queries` -> `products.growth.backend.models`
- `posthog.temporal.weekly_digest.queries` -> `products.surveys.backend.models`
- `posthog.urls` -> `products.ai_observability.backend.api.personal_spend`
- `posthog.urls` -> `products.canvas.backend.presentation.views`
- `posthog.urls` -> `products.cdp.backend.api.hog_function_template`
- `posthog.urls` -> `products.conversations.backend.api.internal`
- `posthog.urls` -> `products.customer_analytics.backend.presentation.views.internal`
- `posthog.urls` -> `products.early_access_features.backend.api`
- `posthog.urls` -> `products.messaging.backend.presentation.views.customerio_webhook`
- `posthog.urls` -> `products.messaging.backend.presentation.views.recipient_preferences`
- `posthog.urls` -> `products.product_tours.backend.api`
- `posthog.urls` -> `products.security.backend.presentation.hub_api`
- `posthog.urls` -> `products.slack_app.backend.api`
- `posthog.urls` -> `products.slack_app.backend.views`
- `posthog.urls` -> `products.slack_app.backend.views.slack_tool_connected`
- `posthog.urls` -> `products.streamlit_apps.backend.presentation.bridge_views`
- `posthog.urls` -> `products.surveys.backend.api.survey`
- `posthog.urls` -> `products.tasks.backend.presentation.views.agent_egress`
- `posthog.urls` -> `products.tasks.backend.presentation.views.artifact_preview`
- `posthog.urls` -> `products.tasks.backend.presentation.views.gateway_generation_requests`
- `posthog.urls` -> `products.warehouse_sources.backend.presentation.views.public_source_configs`
- `posthog.urls` -> `products.workflows.backend.presentation.views.hog_flow`
- `posthog.user_permissions` -> `products.access_control.backend.models.access_control`
- `posthog.user_permissions` -> `products.access_control.backend.models.role`
- `posthog.utils` -> `products.conversations.backend.services.identity`
- `posthog.utils` -> `products.event_definitions.backend.models`
- `posthog.utils` -> `products.event_definitions.backend.models.property_definition`
- `posthog.utils` -> `products.feature_flags.backend.cache_keys`
- `posthog.utils` -> `products.feature_flags.backend.persisted_flags`
- `posthog.utils` -> `products.feature_flags.backend.sdk_cache_provider`

### core imports wiring (24)

- `posthog.api.debug_ch_queries` -> `products.web_analytics.backend.hogql_queries.web_lazy_precompute_common`
- `posthog.api.signup` -> `products.growth.backend.temporal.signup_enrichment.trigger`
- `posthog.api.team.query_modifiers` -> `products.web_analytics.backend.hogql_queries.custom_bot_definitions`
- `posthog.hogql.functions.traffic_type` -> `products.web_analytics.backend.hogql_queries.bot_definitions`
- `posthog.hogql.functions.traffic_type` -> `products.web_analytics.backend.hogql_queries.bot_ip_definitions`
- `posthog.hogql.functions.traffic_type` -> `products.web_analytics.backend.hogql_queries.custom_bot_definitions`
- `posthog.hogql.modifiers` -> `products.web_analytics.backend.hogql_queries.cookieless_flag`
- `posthog.hogql.modifiers` -> `products.web_analytics.backend.hogql_queries.custom_bot_definitions`
- `posthog.hogql.transforms.preaggregated_table_transformation` -> `products.web_analytics.backend.hogql_queries.pre_aggregated.properties`
- `posthog.management.commands.generate_bot_demo_data` -> `products.web_analytics.backend.hogql_queries.bot_ua_fixtures`
- `posthog.models.bot_definition.sql` -> `products.web_analytics.backend.hogql_queries.bot_definitions`
- `posthog.tasks.exporter` -> `products.exports.backend.tasks.csv_exporter`
- `posthog.tasks.exporter` -> `products.exports.backend.tasks.failure_handler`
- `posthog.tasks.exporter` -> `products.exports.backend.tasks.image_exporter`
- `posthog.temporal.ai.chat_agent` -> `products.posthog_ai.backend.temporal.activities`
- `posthog.temporal.ai.chat_agent` -> `products.posthog_ai.backend.temporal.workflows`
- `posthog.temporal.alerts.retry_policy` -> `products.exports.backend.tasks.failure_handler`
- `posthog.temporal.common.internal_logs` -> `posthog.temporal.ai_observability.team_capture`
- `posthog.temporal.exports.activities` -> `products.exports.backend.tasks.failure_handler`
- `posthog.temporal.exports.retry_policy` -> `products.exports.backend.tasks.failure_handler`
- `posthog.temporal.exports.types` -> `products.exports.backend.tasks.failure_handler`
- `posthog.temporal.exports.workflows` -> `products.exports.backend.tasks.failure_handler`
- `posthog.temporal.mcp_analytics.intent_clustering.metrics` -> `posthog.temporal.ai_observability.metrics`
- `posthog.temporal.session_replay.rasterize_recording.activities.record_failure` -> `products.exports.backend.tasks.failure_handler`

### registration imports internals (2)

- `posthog.hogql_queries.query_runner` -> `products.access_control.backend.property_access_control`
- `posthog.hogql_queries.query_runner` -> `products.tracing.backend.logic`
