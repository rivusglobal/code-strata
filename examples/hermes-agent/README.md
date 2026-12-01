# Hermes Agent: core and its bundled plugins

`layers.json` here is for [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) at commit
`3edbb071473066bd8a4e1203135fd6d7febd1bca` (3,139 Python modules of the shipped packages, tests, scripts, docs and skills excluded).
Hermes Agent is MIT licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Hermes Agent: bundled plugin modules on top, the published plugin API in the middle, the rest of core at the bottom, the 260 crossings in lime](rings-dark.png)

## The rule

Hermes states it in its root [`AGENTS.md`](https://github.com/NousResearch/hermes-agent/blob/3edbb071473066bd8a4e1203135fd6d7febd1bca/AGENTS.md#L140-L142):
*"**Don't add core/plugin crossings:** core never imports a specific bundled plugin, and plugins use only the published plugin API
(`hermes_cli/data/plugin_api.json`, `ctx`)."*

The layers here follow the same definitions as Hermes' own checker, [`scripts/boundary_lint.py`](https://github.com/NousResearch/hermes-agent/blob/3edbb071473066bd8a4e1203135fd6d7febd1bca/scripts/boundary_lint.py#L11-L15):

- **plugin modules**: the 98 directories under `plugins/` with a `plugin.yaml` manifest (or a `dashboard/manifest.json`).
- **plugin API**: the modules listed in [`hermes_cli/data/plugin_api.json`](https://github.com/NousResearch/hermes-agent/blob/3edbb071473066bd8a4e1203135fd6d7febd1bca/hermes_cli/data/plugin_api.json)
  (119 entries, with old module paths mapped to where `hermes_agent/compat/moves.py` says they live now).
- **core**: everything else, including the plugin plumbing under `plugins/` (`plugin_loader`, the shared `_common` helpers), which the
  checker also counts as core.

Plugin modules may import the plugin API and nothing else of core; core may not import a plugin module. One part is a judgment call:
`plugin_api.json` can publish a single name (`module:Name`), and code-strata places whole modules, so any module with a listed name
counts as published. That lowers the count; it never raises it.

## What it finds

5,980 imports cross between the three layers; **260 cross the rule as written**. These are imports for Hermes' maintainers to judge;
they are not bugs, and no blame is meant.

- **plugin modules import core internals (245)**, from 99 modules in 62 plugins. The platform adapters account for 146 (Discord 30,
  Telegram 20, Slack 15, then Signal, Matrix, WhatsApp, ...). By target: `hermes_cli` 84, `gateway` 58, `agent` 38, plugin plumbing 28,
  `tools` 26. The most imported internals are `agent.i18n` (16), `hermes_cli.setup_platforms` (13) and `gateway.platform_env` (11).
- **core imports a specific plugin (15)**: the web tools and the dashboard reach `plugins.web.firecrawl.provider` (4 imports),
  `plugins.image_gen.krea`, `plugins.dashboard_auth.*`, `plugins.cron_providers.chronos.verify`, the Matrix, A2A and WhatsApp Cloud
  adapters, and the browser providers.

## What their CI already does

The rule is enforced as a ratchet. `boundary_lint.py` counts every crossing, the committed
[`scripts/boundary_lint_baseline.json`](https://github.com/NousResearch/hermes-agent/blob/3edbb071473066bd8a4e1203135fd6d7febd1bca/scripts/boundary_lint_baseline.json)
records the existing ones, and `tests/scripts/test_boundary_lint.py` fails the suite only when a count rises above the baseline. So the
scan finds what the baseline already lists, not escapes from it:

- The 15 core-to-plugin imports are the 15 entries of the baseline's `core_to_module` section, one for one.
- The baseline's `module_to_core` section counts by imported name (676 crossings in 117 files); the scan counts module pairs, so the same
  coupling shows as 245.

The value of the scan here is the picture: which plugins lean on which internals, in one page.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/hermes-agent/layers.json --modules examples/hermes-agent/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/hermes-agent/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped (the checker skips them too); imports inside functions count.
- Plugins loaded by discovery and the `ctx` object handed to them are runtime wiring, not imports, so they are not in the graph.
- Old module paths that `hermes_agent/compat` redirects at import time would show as unresolved; at this commit there are none (0 unresolved).

## The 260 imports

### plugin modules import core internals (245)

- `plugins.browser.browser_use.provider` -> `plugins.browser._common`
- `plugins.browser.browser_use.provider` -> `tools.managed_tool_gateway`
- `plugins.browser.browser_use.provider` -> `tools.tool_backend_helpers`
- `plugins.browser.browserbase.provider` -> `plugins.browser._common`
- `plugins.browser.firecrawl.provider` -> `plugins.browser._common`
- `plugins.computer_use.cua` -> `bots.desktop.placement`
- `plugins.computer_use.cua` -> `tools.computer_use.cua_backend`
- `plugins.computer_use.cua` -> `tools.computer_use.cua_backend_driver`
- `plugins.config_backends.remote.backend` -> `hermes_cli.config_backend`
- `plugins.config_backends.remote.backend` -> `hermes_cli.config_defaults`
- `plugins.config_backends.remote.backend` -> `hermes_cli.config_migrations`
- `plugins.config_backends.remote.backend` -> `hermes_cli.managed_scope`
- `plugins.config_backends.remote.credentials` -> `tui_gateway.launch_profile_policy`
- `plugins.config_backends.remote.values` -> `hermes_cli.config_backend`
- `plugins.cron_providers.chronos` -> `cron.jobs`
- `plugins.cron_providers.chronos` -> `cron.scheduler_provider`
- `plugins.dashboard_auth.basic` -> `plugins.dashboard_auth._shared`
- `plugins.dashboard_auth.drain` -> `plugins.dashboard_auth._shared`
- `plugins.dashboard_auth.nous` -> `plugins.dashboard_auth._shared`
- `plugins.dashboard_auth.self_hosted` -> `plugins.dashboard_auth._shared`
- `plugins.dashboard_auth.session_token` -> `hermes_cli.web_server_session_token`
- `plugins.dashboard_auth.session_token` -> `plugins.dashboard_auth._shared`
- `plugins.disk-cleanup.disk_cleanup` -> `hermes_cli.source_check`
- `plugins.image_gen.deepinfra` -> `hermes_cli.models`
- `plugins.image_gen.deepinfra` -> `plugins.image_gen._common`
- `plugins.image_gen.fal` -> `plugins.image_gen._common`
- `plugins.image_gen.fal` -> `tools.image_generation_catalog`
- `plugins.image_gen.fal` -> `tools.image_generation_tool`
- `plugins.image_gen.krea` -> `plugins.image_gen._common`
- `plugins.image_gen.krea` -> `tools.managed_tool_gateway`
- `plugins.image_gen.krea` -> `tools.tool_backend_helpers`
- `plugins.image_gen.meta-ai` -> `plugins.image_gen._common`
- `plugins.image_gen.openai` -> `hermes_cli.runtime_provider`
- `plugins.image_gen.openai` -> `plugins.image_gen._common`
- `plugins.image_gen.openai-codex` -> `agent.auxiliary_client`
- `plugins.image_gen.openai-codex` -> `agent.codex_headers`
- `plugins.image_gen.openai-codex` -> `agent.image_routing`
- `plugins.image_gen.openai-codex` -> `plugins.image_gen._common`
- `plugins.image_gen.openrouter` -> `agent.credential_persistence`
- `plugins.image_gen.openrouter` -> `hermes_cli.runtime_provider`
- `plugins.image_gen.openrouter` -> `plugins.image_gen._common`
- `plugins.image_gen.xai` -> `agent.credential_persistence`
- `plugins.image_gen.xai` -> `plugins.image_gen._common`
- `plugins.kanban.dashboard.plugin_api` -> `agent.auxiliary_client`
- `plugins.kanban.dashboard.plugin_api` -> `agent.portal_tags`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.inventory`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_db`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_db_connect`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_db_dispatch`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_db_notify`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_db_workspace`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_diagnostics`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_transfer`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.kanban_workflow`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.profile_describer`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.profiles`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.projects_db`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.web_read_coalescing`
- `plugins.kanban.dashboard.plugin_api` -> `hermes_cli.web_server_chat`
- `plugins.model-providers.anthropic` -> `hermes_cli.models`
- `plugins.model-providers.deepinfra` -> `hermes_cli.models`
- `plugins.model-providers.lmstudio` -> `agent.lmstudio_reasoning`
- `plugins.model-providers.nous` -> `agent.portal_tags`
- `plugins.model-providers.nous` -> `hermes_cli.models`
- `plugins.model-providers.nous` -> `hermes_cli.models_reasoning_caps`
- `plugins.model-providers.opencode-zen` -> `hermes_cli.runtime_provider`
- `plugins.model-providers.openrouter` -> `agent.portal_tags`
- `plugins.model-providers.openrouter` -> `agent.prompt_cache_scope`
- `plugins.model-providers.openrouter` -> `hermes_cli.models`
- `plugins.model-providers.openrouter` -> `hermes_cli.models_reasoning_caps`
- `plugins.platforms.a2a.adapter` -> `gateway.session_a2a`
- `plugins.platforms.a2a.adapter` -> `hermes_cli.profiles`
- `plugins.platforms.a2a.security` -> `agent.proxy_bypass`
- `plugins.platforms.bluebubbles.adapter` -> `gateway.platforms.media_cache`
- `plugins.platforms.bluebubbles.adapter` -> `gateway.platforms.shared_ingress`
- `plugins.platforms.bluebubbles.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.bluebubbles.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.bluebubbles.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.buzz.adapter` -> `gateway.authz_mixin`
- `plugins.platforms.buzz.adapter` -> `gateway.config_loader`
- `plugins.platforms.buzz.adapter` -> `gateway.session_ingress_burst`
- `plugins.platforms.buzz.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.buzz.send_targets` -> `gateway.platforms.send_targets`
- `plugins.platforms.discord.adapter` -> `agent.async_utils`
- `plugins.platforms.discord.adapter` -> `agent.display`
- `plugins.platforms.discord.adapter` -> `agent.i18n`
- `plugins.platforms.discord.adapter` -> `approval.slash_confirm`
- `plugins.platforms.discord.adapter` -> `gateway.channel_directory`
- `plugins.platforms.discord.adapter` -> `gateway.pairing`
- `plugins.platforms.discord.adapter` -> `gateway.run`
- `plugins.platforms.discord.adapter` -> `gateway.warning_notifications`
- `plugins.platforms.discord.adapter` -> `hermes_cli._subprocess_compat`
- `plugins.platforms.discord.adapter` -> `hermes_cli.commands`
- `plugins.platforms.discord.adapter` -> `hermes_cli.commands_platforms`
- `plugins.platforms.discord.adapter` -> `hermes_cli.lifecycle`
- `plugins.platforms.discord.adapter` -> `hermes_cli.model_picker_usage`
- `plugins.platforms.discord.adapter` -> `hermes_cli.model_selection_guards`
- `plugins.platforms.discord.adapter` -> `hermes_cli.profiles`
- `plugins.platforms.discord.adapter` -> `hermes_cli.providers`
- `plugins.platforms.discord.adapter` -> `speech.transcription.transcriber`
- `plugins.platforms.discord.adapter` -> `speech.voice_mode_transcript`
- `plugins.platforms.discord.adapter` -> `tools.tts_tool`
- `plugins.platforms.discord.adapter_authorization` -> `gateway.run`
- `plugins.platforms.discord.adapter_component_auth` -> `gateway.pairing`
- `plugins.platforms.discord.adapter_config_readers` -> `agent.deadline`
- `plugins.platforms.discord.adapter_config_readers` -> `gateway.slash_access`
- `plugins.platforms.discord.adapter_exec_approval_view` -> `agent.i18n`
- `plugins.platforms.discord.adapter_media` -> `agent.i18n`
- `plugins.platforms.discord.ffmpeg_utils` -> `speech.transcription.audio`
- `plugins.platforms.discord.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.discord.onboarding` -> `hermes_cli.setup_platforms`
- `plugins.platforms.discord.onboarding` -> `tools.discord_tool`
- `plugins.platforms.discord.send_targets` -> `gateway.platforms.send_targets`
- `plugins.platforms.email.adapter` -> `agent.async_utils`
- `plugins.platforms.email.adapter` -> `agent.i18n`
- `plugins.platforms.email.adapter` -> `gateway.outbound.send`
- `plugins.platforms.email.adapter` -> `gateway.platforms.send_targets`
- `plugins.platforms.email.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.email.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.google_chat.adapter` -> `agent.async_utils`
- `plugins.platforms.google_chat.adapter` -> `agent.i18n`
- `plugins.platforms.google_chat.adapter` -> `gateway.parked_route_refusal`
- `plugins.platforms.google_chat.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.google_chat.setup_files` -> `agent.i18n`
- `plugins.platforms.irc.adapter` -> `agent.i18n`
- `plugins.platforms.irc.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.line.adapter` -> `agent.i18n`
- `plugins.platforms.line.adapter` -> `gateway.platforms.shared_ingress`
- `plugins.platforms.line.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.matrix.adapter` -> `agent.i18n`
- `plugins.platforms.matrix.adapter` -> `agent.skill_commands`
- `plugins.platforms.matrix.adapter` -> `hermes_cli.commands`
- `plugins.platforms.matrix.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.matrix.adapter` -> `hermes_cli.model_picker_usage`
- `plugins.platforms.matrix.adapter` -> `hermes_cli.providers`
- `plugins.platforms.matrix.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.matrix.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.mattermost.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.mattermost.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.ntfy.adapter` -> `gateway.platforms.send_targets`
- `plugins.platforms.photon.adapter` -> `gateway.platforms.send_targets`
- `plugins.platforms.photon.adapter` -> `gateway.rich_sent_store`
- `plugins.platforms.photon.adapter` -> `hermes_cli._subprocess_compat`
- `plugins.platforms.photon.cli` -> `hermes_cli.colors`
- `plugins.platforms.raft.adapter` -> `hermes_cli.process_identity`
- `plugins.platforms.raft.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.raft.adapter` -> `tools.env_passthrough`
- `plugins.platforms.signal.adapter` -> `agent.i18n`
- `plugins.platforms.signal.adapter` -> `gateway.platforms.media_cache`
- `plugins.platforms.signal.adapter` -> `speech.audio_container`
- `plugins.platforms.signal.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.signal.register` -> `gateway.platforms.send_targets`
- `plugins.platforms.signal.setup` -> `hermes_cli.gateway`
- `plugins.platforms.signal.signal_format` -> `agent.markdown_tables`
- `plugins.platforms.signal.signal_rate_limit` -> `agent.i18n`
- `plugins.platforms.signal.standalone` -> `gateway.outbound.senders`
- `plugins.platforms.simplex.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.slack.adapter` -> `agent.compression_marker`
- `plugins.platforms.slack.adapter` -> `agent.i18n`
- `plugins.platforms.slack.adapter` -> `approval.slash_confirm`
- `plugins.platforms.slack.adapter` -> `gateway.platforms.base_log_safety`
- `plugins.platforms.slack.adapter` -> `gateway.session`
- `plugins.platforms.slack.adapter` -> `hermes_cli.commands`
- `plugins.platforms.slack.adapter` -> `hermes_cli.commands_platforms`
- `plugins.platforms.slack.adapter` -> `hermes_cli.model_picker_usage`
- `plugins.platforms.slack.adapter` -> `hermes_cli.providers`
- `plugins.platforms.slack.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.slack.adapter` -> `hermes_cli.slack_cli`
- `plugins.platforms.slack.adapter_forwarded` -> `agent.compression_marker`
- `plugins.platforms.slack.adapter_slash_payload` -> `hermes_cli.commands_platforms`
- `plugins.platforms.slack.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.slack.send_targets` -> `gateway.platforms.send_targets`
- `plugins.platforms.sms.adapter` -> `gateway.platforms.send_targets`
- `plugins.platforms.sms.adapter` -> `gateway.platforms.shared_ingress`
- `plugins.platforms.sms.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.teams.adapter` -> `agent.i18n`
- `plugins.platforms.teams.adapter` -> `gateway.platforms.base_exec_approval`
- `plugins.platforms.teams.adapter` -> `gateway.platforms.shared_ingress`
- `plugins.platforms.teams.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.teams.summary_writer` -> `agent.i18n`
- `plugins.platforms.telegram.adapter` -> `agent.deadline`
- `plugins.platforms.telegram.adapter` -> `agent.i18n`
- `plugins.platforms.telegram.adapter` -> `approval.slash_confirm`
- `plugins.platforms.telegram.adapter` -> `gateway.authz_mixin`
- `plugins.platforms.telegram.adapter` -> `gateway.rich_sent_store`
- `plugins.platforms.telegram.adapter` -> `gateway.session`
- `plugins.platforms.telegram.adapter` -> `gateway.sticker_cache`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.commands_platforms`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.lifecycle`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.model_picker_usage`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.model_selection_guards`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.models_catalog_static`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.providers`
- `plugins.platforms.telegram.adapter` -> `hermes_cli.setup_platforms`
- `plugins.platforms.telegram.adapter` -> `tools.vision_tools`
- `plugins.platforms.telegram.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.telegram.inline_picker` -> `hermes_cli.commands_platforms`
- `plugins.platforms.telegram.telegram_ids` -> `gateway.platforms.send_targets`
- `plugins.platforms.telegram.telegram_topic_transfer` -> `gateway.session_identity`
- `plugins.platforms.whatsapp.adapter` -> `gateway.platforms.send_targets`
- `plugins.platforms.whatsapp.adapter` -> `gateway.platforms.whatsapp_common`
- `plugins.platforms.whatsapp.adapter` -> `gateway.rich_sent_store`
- `plugins.platforms.whatsapp.adapter` -> `gateway.whatsapp_identity`
- `plugins.platforms.whatsapp.adapter` -> `hermes_cli._subprocess_compat`
- `plugins.platforms.whatsapp.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.whatsapp.adapter` -> `hermes_cli.process_identity`
- `plugins.platforms.whatsapp.gateway_env` -> `gateway.platform_env`
- `plugins.platforms.whatsapp_cloud.adapter` -> `agent.i18n`
- `plugins.platforms.whatsapp_cloud.adapter` -> `gateway.platforms.base_exec_approval`
- `plugins.platforms.whatsapp_cloud.adapter` -> `gateway.platforms.media_cache`
- `plugins.platforms.whatsapp_cloud.adapter` -> `gateway.platforms.shared_ingress`
- `plugins.platforms.whatsapp_cloud.adapter` -> `gateway.platforms.whatsapp_common`
- `plugins.platforms.whatsapp_cloud.adapter` -> `gateway.rich_sent_store`
- `plugins.platforms.whatsapp_cloud.adapter` -> `hermes_cli.gateway`
- `plugins.platforms.whatsapp_cloud.gateway_env` -> `gateway.platform_env`
- `plugins.video_gen.deepinfra` -> `hermes_cli.models`
- `plugins.video_gen.fal` -> `tools.fal_common`
- `plugins.video_gen.fal` -> `tools.managed_tool_gateway`
- `plugins.video_gen.fal` -> `tools.tool_backend_helpers`
- `plugins.video_gen.openrouter` -> `hermes_cli.runtime_provider`
- `plugins.web.brave_free.provider` -> `plugins.web._common`
- `plugins.web.ddgs.provider` -> `plugins`
- `plugins.web.ddgs.provider` -> `plugins.web._common`
- `plugins.web.ddgs.provider` -> `tools.context`
- `plugins.web.exa.provider` -> `plugins.web._common`
- `plugins.web.firecrawl.provider` -> `plugins.web._common`
- `plugins.web.firecrawl.provider` -> `plugins.web.keyless_mcp`
- `plugins.web.firecrawl.provider` -> `tools.context`
- `plugins.web.firecrawl.provider` -> `tools.managed_tool_gateway`
- `plugins.web.firecrawl.provider` -> `tools.tool_backend_helpers`
- `plugins.web.firecrawl.provider` -> `tools.web_tools`
- `plugins.web.firecrawl.provider` -> `tools.website_policy`
- `plugins.web.keenable.provider` -> `plugins.web._common`
- `plugins.web.openai_native.provider` -> `plugins.web._common`
- `plugins.web.parallel.provider` -> `plugins.web._common`
- `plugins.web.perplexity.provider` -> `tools.context`
- `plugins.web.perplexity.provider` -> `tools.managed_tool_gateway`
- `plugins.web.perplexity.provider` -> `tools.tool_backend_helpers`
- `plugins.web.perplexity.provider` -> `tools.web_tools`
- `plugins.web.searxng.provider` -> `plugins.web._common`
- `plugins.web.tavily.provider` -> `plugins.web._common`
- `plugins.web.xai.provider` -> `plugins.web._common`
- `plugins.web.xai.provider` -> `tools.context`

### core imports a plugin module (15)

- `browser.session_cloud` -> `plugins.browser.browser_use.provider`
- `browser.session_cloud` -> `plugins.browser.browserbase.provider`
- `gateway.outbound.senders` -> `plugins.platforms.matrix.adapter`
- `gateway.platforms.api_server` -> `plugins.cron_providers.chronos.verify`
- `gateway.session_a2a` -> `plugins.platforms.a2a.adapter`
- `hermes_cli.dashboard_password` -> `plugins.dashboard_auth.basic`
- `hermes_cli.main_platform_setup` -> `plugins.platforms.whatsapp_cloud.setup_wizard`
- `hermes_cli.web_routers.cron` -> `plugins.cron_providers.chronos.verify`
- `hermes_cli.web_routers.tools` -> `plugins.web.firecrawl.provider`
- `hermes_cli.web_server` -> `plugins.dashboard_auth.nous`
- `plugins.web.keyless_mcp` -> `plugins.web.firecrawl.provider`
- `tools.image_generation_managed` -> `plugins.image_gen.krea`
- `tools.image_generation_tool` -> `plugins.image_gen.krea`
- `tools.web_tools` -> `plugins.web.firecrawl.provider`
- `tools.web_tools_rescue` -> `plugins.web.firecrawl.provider`
