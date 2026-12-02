# OpenSRE: imports against its own package tiers

`layers.json` here is for [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) at commit
`804081b3dd58c423b07299e0cf43d6f6096f53fb` (2,307 Python modules in its seven first-party packages, tests excluded). OpenSRE is
Apache-2.0 licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for OpenSRE: surfaces and gateway on top, tools and integrations below, core and infrastructure under them and config at the bottom, the 23 imports that cross a tier rule in lime](rings-dark.png)

## The rule

OpenSRE states it in [`docs/ARCHITECTURE.md`](https://github.com/Tracer-Cloud/opensre/blob/804081b3dd58c423b07299e0cf43d6f6096f53fb/docs/ARCHITECTURE.md#L10-L20),
under "The layer stack": *"Higher tiers may import lower tiers; a lower tier may never import a higher one. Packages on the same tier are
peers"*, with a table of what each package may and must never import: `surfaces` and `gateway` on top and independent of each other;
`tools` and `integrations` below them, and *"Peer of `integrations`: must not import it. Existing edges are listed as debt in
`.importlinter`"*; `core` and `infrastructure`, which may import each other, below those; `config`, which imports nothing first-party, at
the bottom.

The layers here are that table, one layer per package. The rule is checked: `make check-imports` runs import-linter with the contract in
[`.importlinter`](https://github.com/Tracer-Cloud/opensre/blob/804081b3dd58c423b07299e0cf43d6f6096f53fb/.importlinter#L17-L55), whose
`ignore_imports` list carries the known edges as debt (*"Remove ignore_imports entries as refactors land"*).

## What it finds

3,248 imports cross between the seven layers; **23 cross a tier rule**. They match the `ignore_imports` list one for one: the list has
24 entries, and the 24th (`tools.cross_vendor.resolve_merge_conflicts.errors -> integrations.git`) is under `if TYPE_CHECKING:`, which
code-strata skips. So these are known, baselined imports, for the OpenSRE maintainers to judge; they are not bugs, and no blame is meant.

- `tools` into `integrations`: 16, 13 of them from the two cross-vendor workflows (`fix_sentry_issue`, `resolve_merge_conflicts`)
  reaching `integrations.git`, `.github`, `.coding_agent` and `.sentry`.
- `surfaces` into `gateway`: 4, from the three CLI/REPL gateway-command modules the doc names as tracked.
- `infrastructure` into `integrations`: 3 (GitHub identity for analytics, Sentry error reporting, scheduler credentials).

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/opensre/layers.json --modules examples/opensre/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/opensre/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- One import is unresolved (`surfaces.interactive_shell` names `run_repl` through a path the scanner cannot match).
- `main.py` at the repo root, `tests/`, `docs/` and `scripts/` are not scanned. The import-linter contract is transitive; this count is
  direct imports only, which is what the `ignore_imports` list records.

## The 23 imports


### infrastructure imports integrations

- `infrastructure.analytics.github_identity` -> `integrations.github`
- `infrastructure.observability.errors.sentry` -> `integrations.llm_cli`
- `infrastructure.scheduling.scheduler.credentials` -> `integrations.catalog`

### surfaces imports gateway

- `surfaces.cli.commands.gateway` -> `gateway.core.process`
- `surfaces.gateway_entry` -> `gateway.core.lifecycle.controller`
- `surfaces.gateway_entry` -> `gateway.web.web_server`
- `surfaces.interactive_shell.command_registry.gateway_cmds` -> `gateway.core.process`

### tools imports integrations

- `tools.cross_vendor.fix_sentry_issue.context` -> `integrations.sentry`
- `tools.cross_vendor.fix_sentry_issue.context` -> `integrations.sentry.issue_url`
- `tools.cross_vendor.fix_sentry_issue.runner` -> `integrations.coding_agent`
- `tools.cross_vendor.fix_sentry_issue.runner` -> `integrations.git`
- `tools.cross_vendor.fix_sentry_issue.runner` -> `integrations.github`
- `tools.cross_vendor.fix_sentry_issue.ship` -> `integrations.coding_agent`
- `tools.cross_vendor.fix_sentry_issue.ship` -> `integrations.git`
- `tools.cross_vendor.fix_sentry_issue.ship` -> `integrations.github`
- `tools.cross_vendor.resolve_merge_conflicts.runner` -> `integrations.coding_agent`
- `tools.cross_vendor.resolve_merge_conflicts.runner` -> `integrations.git`
- `tools.cross_vendor.resolve_merge_conflicts.runner` -> `integrations.github`
- `tools.cross_vendor.resolve_merge_conflicts.tool` -> `integrations.git`
- `tools.cross_vendor.resolve_merge_conflicts.tool` -> `integrations.github`
- `tools.interactive_shell.implementation.claude_code_executor` -> `integrations.llm_cli`
- `tools.interactive_shell.shell.merge_guard` -> `integrations.git`
- `tools.system.python_execution_tool.credentials` -> `integrations.github`
