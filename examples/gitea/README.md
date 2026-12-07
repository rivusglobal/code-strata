# A project that publishes its own layers: Gitea

`layers.json` here is for [go-gitea/gitea](https://github.com/go-gitea/gitea) at commit
`3ad403dc09b768812420832b0def5c340211d6e8` (364 Go packages after excluding tests and tools). Gitea is MIT licensed; nothing of its
source is copied here, only package names and the import graph between them.

![Figure for Gitea: the 50 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

Gitea states it itself in `docs/guidelines-backend.md`: *"Dependencies only flow in one direction: `cmd -> routers -> services -> models -> modules`.
A package on the left may import a package on its right, but never the reverse."* The layers here are exactly that sentence, so nothing in this
example is my interpretation.

## What it finds

2,562 imports cross between layers; **50 go the wrong way**. Rebuild the page without a checkout (the graph is in `modules.json`):
`python3 -m code_strata build . --config examples/gitea/layers.json --modules examples/gitea/modules.json`.

- **`modules` imports `models` (47).** `modules` is the bottom layer, but 12 of its packages import `models`: `modules/indexer` (15 imports),
  `modules/templates` (11), `modules/repository` (7), `modules/actions` (4), `modules/private` (3), and a few smaller ones.
- **`modules` imports `services` (2).** `modules/templates` calls `services/gitdiff` and `services/webtheme`.
- **`services` imports `routers` (1).** `services/repository/files` imports `routers/api/v1/utils`.

Not fixed here: the packages are Gitea's, and moving them is a design decision for its maintainers. The page makes the list short and concrete.
The graph came from `go list -json` (with `-e`, since the dependencies were not downloaded), which is how the Go scanner works.

## The 50 imports

### modules imports models (47)

- `modules.actions` -> `models.actions`
- `modules.actions` -> `models.db`
- `modules.actions` -> `models.dbfs`
- `modules.actions` -> `models.git`
- `modules.auth.webauthn` -> `models.auth`
- `modules.auth.webauthn` -> `models.user`
- `modules.badge` -> `models.actions`
- `modules.indexer.code` -> `models.db`
- `modules.indexer.code` -> `models.repo`
- `modules.indexer.code.bleve` -> `models.repo`
- `modules.indexer.code.elasticsearch` -> `models.repo`
- `modules.indexer.code.internal` -> `models.db`
- `modules.indexer.code.internal` -> `models.repo`
- `modules.indexer.internal` -> `models.db`
- `modules.indexer.issues` -> `models.db`
- `modules.indexer.issues` -> `models.issues`
- `modules.indexer.issues` -> `models.repo`
- `modules.indexer.issues.db` -> `models.db`
- `modules.indexer.issues.db` -> `models.issues`
- `modules.indexer.issues.internal` -> `models.db`
- `modules.indexer.stats` -> `models.db`
- `modules.indexer.stats` -> `models.repo`
- `modules.metrics` -> `models.activities`
- `modules.packages.terraform` -> `models.db`
- `modules.packages.terraform` -> `models.packages`
- `modules.private` -> `models.asymkey`
- `modules.private` -> `models.perm`
- `modules.private` -> `models.user`
- `modules.repository` -> `models.db`
- `modules.repository` -> `models.git`
- `modules.repository` -> `models.issues`
- `modules.repository` -> `models.organization`
- `modules.repository` -> `models.pull`
- `modules.repository` -> `models.repo`
- `modules.repository` -> `models.user`
- `modules.session` -> `models.auth`
- `modules.ssh` -> `models.asymkey`
- `modules.system` -> `models.system`
- `modules.templates` -> `models.activities`
- `modules.templates` -> `models.avatars`
- `modules.templates` -> `models.git`
- `modules.templates` -> `models.gituser`
- `modules.templates` -> `models.issues`
- `modules.templates` -> `models.organization`
- `modules.templates` -> `models.renderhelper`
- `modules.templates` -> `models.repo`
- `modules.templates` -> `models.user`

### modules imports services (2)

- `modules.templates` -> `services.gitdiff`
- `modules.templates` -> `services.webtheme`

### services imports routers (1)

- `services.repository.files` -> `routers.api.v1.utils`

