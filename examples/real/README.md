# A real project: Flask

`layers.json` here is written by hand for [pallets/flask](https://github.com/pallets/flask) at commit
`49943b5a94413a530761350f04e896f76e8d620e` (the `src/flask` package, 24 modules). Flask is BSD-3-licensed;
nothing of its source is copied here, only module names and the import graph between them.

- [layers.json](layers.json): the rules I wrote
- [strata.html](strata.html): the generated page, self-contained
- [figure.png](figure.png): a still of its page
- [modules.json](modules.json): the scanned graph, so the numbers below can be rebuilt without Flask

![Figure for Flask: the 6 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## What the layers claim

I read the imports and the module names and wrote down the layering I believe Flask intends,
entry points first:

| layer | modules | the claim |
|---|---|---|
| facade | `flask` (`__init__`), `flask.__main__` | re-exports the public API, nothing inside the package should need it |
| application | `app`, `blueprints`, `cli`, `testing` | the concrete WSGI app and its tooling |
| request handling | `ctx`, `sessions`, `templating`, `views`, `wrappers`, `debughelpers`, `logging` | per-request machinery used by the app |
| sansio core | `sansio.*` | the part of the app and blueprints that does no I/O |
| support | `globals`, `helpers`, `signals`, `json`, `config`, `typing` | small shared pieces |

Imports may run down to any lower layer, never up. These are my reading, not Flask's documented rules; a
maintainer could reasonably draw them differently (for example `config` and `helpers` in other layers).

## The numbers

Rebuild: `python3 -m code_strata build /path/to/flask --config examples/real/layers.json`
(or `--modules examples/real/modules.json` without a checkout).

- 24 modules, 20 boxes, 71 internal imports, 57 of them between layers
- 6 imports cross the rule I wrote (10.5% of the cross-layer ones), 0 unresolved, 201 external (stdlib and third party)

| import | what it is |
|---|---|
| `sansio.app` -> `ctx`, `logging`, `templating` | the sans-I/O app imports pieces I placed in request handling |
| `sansio.scaffold` -> `templating` | same |
| `debughelpers` -> `blueprints` | a debugging helper imports the blueprint class |
| `cli` -> `flask` | function-level `from . import Flask`, which resolves to the package `__init__` |

Four of the six come from one choice of mine: putting `ctx`, `logging` and `templating` above `sansio`.
With those three in a layer between `sansio` and `support`, the four go away and one new break appears,
so 3 remain. That is the use of the rules panel: it shows how much of a result is the config and how much
is the code.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped. Flask uses them a lot (`app`, `sessions`, `ctx` and others
  import each other for annotations), so the runtime graph is smaller than the typed one.
- Function-level imports count. That is why `cli` -> `flask` shows up.
- Anything resolved at runtime is invisible: `import_string`, entry points, extensions, the templates.
- Only `src/flask` is read; the tests, docs and examples in the repo are not.
