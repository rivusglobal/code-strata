# Real-project candidates

Every project tried for an example that checks a project against a rule it wrote itself (December 2026). A candidate needed a public repo,
a permissive license, an import or layering rule stated in the project's own docs or config (quoted, with its file), enough code for a count to mean
something, and a language code-strata reads. Each count is the number of imports that cross the rule as written, for the project's maintainers to
judge; a low count is a result, not a failure. Projects whose layers are my own reading (Django, scikit-learn, Home Assistant, Superset, Flask) are
not in this table.

| project | license | the rule, in the project's words | breaks | kept? |
|---|---|---|---|---|
| [PostHog](https://github.com/PostHog/posthog) @ `f03d255` | MIT outside `ee/` (`ee/` not scanned) | `products/architecture.md`: "Each product exposes a facade via the `backend/facade/` package — the only place core and other products may import from" | **580** (core into product internals) | kept: [examples/posthog](../examples/posthog) |
| [Apache Airflow](https://github.com/apache/airflow) @ `732204b` | Apache-2.0 | `scripts/ci/prek/check_sdk_imports_in_core.py`: "core should not gain new runtime dependencies on the Task SDK"; `task-sdk/.pre-commit-config.yaml`: "Check for core imports in task-sdk files" | **149** (103 core to SDK, 46 SDK to core) | kept: [examples/airflow](../examples/airflow) |
| [Saleor](https://github.com/saleor/saleor) @ `d2f08ad` | BSD-3-Clause | `AGENTS.md`: "Non-GraphQL code must never import from the `graphql` layer." | **73** | kept: [examples/saleor](../examples/saleor) |
| [Ghost](https://github.com/TryGhost/Ghost) @ `111d2f1` | MIT | `.dependency-cruiser.cjs`: "Invalid require of core/server from core/frontend. Cross only via the proxy seam"; "The server must not depend on the frontend rendering layer"; "Invalid require of core/server or core/frontend from core/shared" | 13 | dropped: low count. All 13 come from files the config's own allowlists name, so the scan agrees with Ghost's CI |
| [Prefect](https://github.com/PrefectHQ/prefect) @ `8efb12f` | Apache-2.0 | `src/prefect/server/AGENTS.md`: "Server and client code should not mix" | 11 (10 server to client, 1 client to server) | dropped: low count |
| [Dify](https://github.com/langgenius/dify) @ `0176725` | Dify Open Source License (Apache-2.0 with added conditions) | `api/.importlinter`, contract `backend-layers`: "Backend transport and application modules depend only toward shared libraries" (`controllers > services > libs`) | 3 | dropped: low count (import-linter runs in CI with 83 listed exceptions); license has extra conditions |
| [pip](https://github.com/pypa/pip) @ `0d0a297` | MIT | `src/pip/_internal/exceptions/__init__.py`: "This package MUST NOT try to import from anything within `pip._internal` to operate." | 3 | dropped: low count, small package |
| [pandas](https://github.com/pandas-dev/pandas) @ `86df64e` | BSD-3-Clause | `pandas/_config/__init__.py`: "pandas._config is considered explicitly upstream of everything else in pandas, should have no intra-pandas dependencies." | 1 | dropped: low count |
| [Kubernetes](https://github.com/kubernetes/kubernetes) @ `7a108ae9` | Apache-2.0 | `pkg/.import-restrictions`: "prevent pkg/ from depending on cmd/" (checked by import-boss) | 0 | dropped: 0 in 1,030 packages. The staging repos are separate Go modules, so a scan of the main module cannot see that rule |
| [Vitess](https://github.com/vitessio/vitess) @ `93dcbcd` | Apache-2.0 | `.golangci.yml` depguard: "mysql package should not depend on servenv - this component should be usable as a library without server infrastructure dependencies" (same for `sqlparser`, `schemadiff`, `vindexes`) | 0 | dropped: 0, enforced by golangci-lint |
| [TypeScript](https://github.com/microsoft/TypeScript) | Apache-2.0 | none found: the repo is now the Go port, and its depguard rule only bans `encoding/json` | not run | dropped: no layering rule |
| [Angular](https://github.com/angular/angular) | MIT | none found in the docs; package boundaries are enforced by the build | not run | dropped: no quotable rule |
| [Grafana](https://github.com/grafana/grafana) | AGPL-3.0 | `.golangci.yml` depguard: "apimachinery is not allowed to import grafana core" | not run | dropped: license |
| [Mattermost](https://github.com/mattermost/mattermost) | AGPL-3.0 for most source (Apache-2.0 for `server/public` and `webapp`) | not checked | not run | dropped: license |
| [Sentry](https://github.com/getsentry/sentry) | FSL-1.1-Apache-2.0 | not checked | not run | dropped: license |
| [Odoo](https://github.com/odoo/odoo) | LGPL-3.0 | module dependencies are per addon (`__manifest__.py`), not layers | not run | dropped: license, and the rule does not fit layers |
| [Ansible](https://github.com/ansible/ansible) | GPL-3.0 | `module_utils` may import only `module_utils` (checked by `ansible-test sanity`) | not run | dropped: license |
| [Zulip](https://github.com/zulip/zulip) | Apache-2.0 | none found | not run | dropped: no rule |
| [MLflow](https://github.com/mlflow/mlflow) | Apache-2.0 | `mlflow/__init__.py`: APIs "must not depend on dependencies that are not part of `mlflow-tracing` package" (third-party packages, not layers) | not run | dropped: not an internal layering rule |
| SQLAlchemy, Sphinx, Twisted, NumPy, Scrapy, Wagtail, NetBox, mypy | MIT, BSD or Apache | docs grepped for "must not import", "should not depend on" and similar: only notes about circular imports, and a NetBox rule for plugin GraphQL modules | not run | dropped: no layering rule |
| Moby, Temporal, Prometheus, containerd, Cilium, Traefik, Ollama | Apache-2.0 or MIT | their golangci depguard rules ban third-party or standard-library packages (for example "Use go.uber.org/atomic instead of sync/atomic"), not imports between their own packages | not run | dropped: no layering rule |

How a count was made: the project's rule written as a `layers.json`, a shallow clone at the commit shown, then
`python3 -m code_strata scan <checkout> --config layers.json --out modules.json` and `build --modules modules.json`. The kept examples carry the
config, the graph and the full list of imports; the dropped ones were not kept, so their counts are from these runs only.
