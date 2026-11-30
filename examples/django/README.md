# A large real project: Django

![Screen recording of the page built from Django: eight rings in 3D, rotated, viewed from the top and side, the breaking imports traced, one package pinned, then two layer pairs allowed in the rules panel](tour.gif)

The recording is the page in [strata.html](strata.html), driven by [tools/story-django.mjs](../../tools/story-django.mjs). [mp4](tour.mp4).

`layers.json` is written by hand for [django/django](https://github.com/django/django) at commit
`7028aa69a2319c1898a025815c5b7871d462fc3d`, the `django` package: 739 modules. Django is BSD-3-licensed; nothing
of its source is copied here, only module names and the import graph between them
([modules.json](modules.json)).

![Rings view for Django: eight layers, the 63 breaking imports in lime](rings-dark.png)

## What the layers claim

Entry points first. Imports may run down to any lower layer, never up.

| layer | packages |
|---|---|
| tooling | `django.test`, `django.core.management`, `django.core.servers`, `django.__main__` |
| contrib apps | `django.contrib.*` (admin, auth, gis, ...) |
| web | `django.views`, `django.urls`, `django.middleware`, `django.shortcuts`, `django.core.handlers` |
| rendering | `django.template`, `django.templatetags`, `django.forms` |
| http | `django.http` |
| data | `django.db` |
| core services | the rest of `django.core` (cache, files, mail, serializers, checks, ...), `django.tasks` |
| foundation | `django.utils`, `django.conf`, `django.apps`, `django.dispatch`, `django.core.exceptions`, `django.core.signals`, `django.core.validators`, the `django` root |

This is my reading of the folder structure and the import counts between packages, not Django's documented
architecture. Django's own layering is looser than eight clean bands (`django.core` in particular is several
things under one name), so expect a different reader to draw it differently.

## The numbers

Rebuild: `python3 -m code_strata build /path/to/django --config examples/django/layers.json`, or without a
checkout `python3 -m code_strata build . --config examples/django/layers.json --modules examples/django/modules.json`.

- 739 modules in 40 boxes, 3,177 internal imports, 1,657 of them between layers
- 63 imports cross the rule I wrote (3.8% of the cross-layer ones), 0 unresolved, 1,304 external

| layer pair (importer -> imported) | imports | an example |
|---|---|---|
| contrib apps -> tooling | 14 | `contrib.auth` management commands import `core.management.base` |
| core services -> data | 13 | `core.cache.backends.db` imports `django.db` |
| foundation -> web | 10 | `django.conf` imports `django.urls` |
| core services -> web | 4 | `core.checks.security.csrf` imports `middleware.csrf` |
| data -> rendering | 4 | `db.models.fields` imports `django.forms` |
| rendering -> web | 4 | `template.context_processors` imports `middleware.csp` |
| data -> tooling | 3 | `db.migrations.loader` imports `core.management` |
| foundation -> core services | 3 | `utils.cache` imports `core.cache` |
| 7 more pairs | 8 | |

Most of these cross the rule because the rule is coarse: `django.core` is split across three of my layers, and
`core.management` sits on top although `contrib` and `db` both use it. Ten of the 14 in the first row are
`core.management.base` and `core.management.color`; moving those two modules below `contrib` would remove them.
The rules panel shows this kind of change live: allowing `contrib apps -> tooling` takes the count from 63 to 49
in the recording.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped. Function-level imports count, so a lazy import
  inside a function is drawn like a top-level one.
- Django wires a lot through settings and dotted strings (`MIDDLEWARE`, `DATABASES` engines, cache and storage
  backends, `INSTALLED_APPS`, `import_string`). None of that is an import statement, so none of it is drawn.
- The tests, docs, scripts, JS tests and the per-language `conf/locale/*` data modules are left out.
