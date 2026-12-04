# code-strata

**A skill you give your AI coding agent so it checks the architecture it is changing, and shows you where the layers break.**

Coding agents add code fast, and nothing checks the structure as the codebase grows: imports pile up across layers until nobody can say what depends on what. code-strata is the check. You give the agent a layer map, a small `layers.json`; it scans your imports, lists every one that crosses a layer rule you wrote, and opens one HTML page so you can see them. It makes the breaks visible; whether and how to fix each one stays your call.

**Install in Claude Code** (type both at the Claude Code prompt; needs Python 3.11+):

```
/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal
```

Then ask your agent (copy and paste):

```
Use the code-strata skill to check the layers of this repo. Show me the layers.json before you build.
```

**The loop** (the agent follows [`skills/code-strata/SKILL.md`](skills/code-strata/SKILL.md)):

1. The agent runs `init`, drafts a `layers.json` and asks you to confirm the layers.
2. It runs `build` and reads the breaks: the count, the worst layer pairs, example imports.
3. For each one it explains the break, then fixes it or flags it for you. It does not call the repo clean from a count of zero without checking the unresolved count.
4. You open the page and see the rings, the breaks and what changed.

In technical terms, code-strata is a layered-architecture violation checker for Python, JavaScript/TypeScript and Go: you write your layers in a small `layers.json`, and it lists every import that breaks a layer rule and draws them on one HTML page. It is a dependency and import rule checker that shows architecture drift, and a Claude Code skill. It is a static scan: it cannot see dependency injection, reflection or plugins loaded at runtime, and a count of zero is not proof the layering is clean. Install it as a Claude Code plugin, or run it from a clone of this repo; it is not on PyPI.

On real projects, the counts below are imports that cross the rule as written, for the maintainers to judge, not bugs.

Hermes Agent's own `AGENTS.md` says core never imports a specific bundled plugin, and plugins use only the published plugin API; code-strata reads the imports and finds **260** that cross that line. PyTorch's own README says the Inductor runtime *"should not import from other files in `torch._inductor.*`"*; **31** do. PostHog's architecture doc says core may import a product only through its facade; **580** imports go around it. Ray's docs say its libraries should not depend on `ray._private`; **67** imports do.

<a href="https://rivusglobal.github.io/code-strata/"><img alt="Diagram of the PyTorch Inductor code base as three concentric rings, one per layer, with the 31 imports that go from the runtime layer back into the compiler layer drawn as red arcs" src="https://rivusglobal.github.io/code-strata/img/poster-pytorch.webp" width="880" height="495"></a>

<img alt="Terminal recording: code-strata init drafts a layers.json for the sample repo, code-strata build reports 54 imports that break the draft layers, and the generated strata.html page opens in a browser" src="https://rivusglobal.github.io/code-strata/img/try-it.gif" width="640" height="360">

## What does code-strata do?

You describe the layers in a small JSON file. code-strata reads your imports, puts every module in a layer, and writes one HTML file that shows the imports going the wrong way, so a vague "this code is tangled" becomes a list a maintainer can act on. Python 3.11+, standard library only; it reads Python, JS/TS and Go.

[Live demo](https://rivusglobal.github.io/code-strata/) · [eighteen real projects, with every breaking import listed](#which-real-projects-have-layer-violations) · [why a break matters](#why-does-a-layer-violation-matter) · [FAQ](#faq)

<img alt="Screen recording of the Django layer map: eight layers drawn as 3D rings that rotate, the breaking imports stepped through one by one, then two layer pairs switched to allowed in the rules panel" src="https://rivusglobal.github.io/code-strata/img/tour-django.gif" width="400" height="225">

The recording is the page built from [django/django](https://github.com/django/django) (739 modules) with a layers.json written by hand: 8 layers, 63 imports that cross the rules I wrote. The config, the numbers and what the scan misses are in [examples/django](https://github.com/rivusglobal/code-strata/blob/main/examples/django). [mp4](https://github.com/rivusglobal/code-strata/blob/main/examples/django/tour.mp4).

## How do I find imports that break my layers?

```sh
git clone https://github.com/rivusglobal/code-strata
cd code-strata
python3 -m code_strata build examples/sample --out strata.html
open strata.html        # xdg-open on Linux
```

That builds the demo from the sample repo. For your own code:

```sh
python3 -m code_strata init  /path/to/repo      # writes a draft layers.json
python3 -m code_strata build /path/to/repo --out strata.html
```

`init` guesses layers from the top-level folders and from which folders import which. `init` prints each band with its module count and how many imports it sends to and receives from other bands, so you can see why it put a band where it did. The guess is rough. Open `layers.json`, put the layers in order (entry points first, foundations last) and fix the allow matrix. From a checkout, `pip install .` (or `pip install git+https://github.com/rivusglobal/code-strata`) adds a `code-strata` command; it is not on PyPI.

To use it as a CI check, add `--max-breaks N`: the page is still written, and the command exits 1 when more than N imports break the rules.

## What does the layer-violation page show?

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://rivusglobal.github.io/code-strata/img/hero-light.webp">
  <img alt="Rings view of the sample repo: six layers as stacked rings, imports as thin grey arcs, the 14 imports that break the layer rules in red" src="https://rivusglobal.github.io/code-strata/img/hero-dark.webp" width="880" height="495">
</picture>

The Rings tab opens first. Each ring is a layer and each dot is a component. Drag to rotate, hover a dot to light its imports, click to pin it. "Trace breaks" steps through the breaking imports and names each one.

The Layers tab draws the same graph as rows. The list on the right groups the breaks by layer pair; click a pair to isolate it.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://rivusglobal.github.io/code-strata/img/layers-light.webp">
  <img alt="Layers view of the sample repo: modules in horizontal rows by layer, with the layer-rule breaks grouped by layer pair in a list on the right" src="https://rivusglobal.github.io/code-strata/img/layers-dark.webp" width="880" height="495">
</picture>

The Rules button opens the allow matrix. Clicking a cell allows or forbids that layer pair and every count updates, so you can see what a rule change would do before you change it. "Copy rules as JSON" gives you the edited matrix to paste back into `layers.json`.

<img alt="Rules panel: a grid of layer pairs where each cell allows or forbids imports between two layers, and the break counts update on click" src="https://rivusglobal.github.io/code-strata/img/rules-dark.webp" width="880" height="495">

## Which real projects have layer violations?

Each example is a real open-source project, its layers written down, and the list of imports that break them. Nothing is changed in the projects; the page turns "this code feels tangled" into a list a maintainer can act on. Each folder has the layers.json, the commit it was run on, the graph (`modules.json`, so you can rebuild the page without the project), and what the scan misses. Every project tried for these examples, kept or not, is in [docs/real-project-candidates.md](https://github.com/rivusglobal/code-strata/blob/main/docs/real-project-candidates.md).

| project | language | the rule | imports across layers | break it |
|---|---|---|---|---|
| [Hermes Agent](https://github.com/rivusglobal/code-strata/blob/main/examples/hermes-agent) | Python | core never imports a specific bundled plugin, and plugins use only the published plugin API, as Hermes' `AGENTS.md` states and a CI baseline ratchets | 5,980 | **260**: 245 plugins into core internals, 15 core into plugins |
| [PostHog](https://github.com/rivusglobal/code-strata/blob/main/examples/posthog) | Python | core imports a product only through its `backend/facade/`, as PostHog's architecture doc states | 23,735 | **580**: core into product internals, 286 of them into `backend.models` |
| [Apache Airflow](https://github.com/rivusglobal/code-strata/blob/main/examples/airflow) | Python | core and the Task SDK do not import each other, as Airflow's own pre-commit hooks check | 149 | **149**: 103 core to SDK, 46 SDK to core |
| [Saleor](https://github.com/rivusglobal/code-strata/blob/main/examples/saleor) | Python | non-GraphQL code never imports the `graphql` layer, as Saleor's AGENTS.md states | 2,657 | **73**, from 54 domain modules |
| [Univer](https://github.com/rivusglobal/code-strata/blob/main/examples/univer) | TypeScript | inside each plugin, `commands > services > models > common`, as Univer's CONTRIBUTING.md states | 3,950 | **116**: 87 of them services importing commands |
| [Ray](https://github.com/rivusglobal/code-strata/blob/main/examples/ray) | Python | the five libraries do not depend on `ray._private`, as Ray's `_common/README.md` states | 1,964 | **67**: `ray.train` 34, `ray.data` 21 |
| [PyTorch](https://github.com/rivusglobal/code-strata/blob/main/examples/pytorch) | Python | `torch._inductor.runtime` must not import the rest of `torch._inductor`, as PyTorch's own README states | 1,521 | **31** imports back into the compiler, in 12 modules |
| [Diffusers](https://github.com/rivusglobal/code-strata/blob/main/examples/diffusers) | Python | modular pipeline blocks do not import `diffusers.pipelines.*`, as Diffusers' own modular-pipelines reference states | 3,705 | **25** from 19 modules; `ltx2` 8, `cosmos` 4 |
| [Langflow](https://github.com/rivusglobal/code-strata/blob/main/examples/langflow) | Python | `lfx` must not import `langflow.*`, as Langflow's architecture guide states (it calls the existing ones known violations) | 2,214 | **49** from 20 `lfx` modules; `lfx.components` 16, `lfx.mcp` 11 |
| [RAGFlow](https://github.com/rivusglobal/code-strata/blob/main/examples/ragflow) | TypeScript | the shared web layers (`components`, `hooks`, `services`, `utils`) do not import `src/pages`, as RAGFlow's `web/AGENTS.md` states | 3,736 | **40**: 28 into `pages/agent`; 12 from the legacy exception the guide names |
| [OpenSRE](https://github.com/rivusglobal/code-strata/blob/main/examples/opensre) | Python | a lower package tier never imports a higher one, as OpenSRE's `docs/ARCHITECTURE.md` states and import-linter checks against a debt list | 3,248 | **23**, the debt list one for one: 16 `tools` into `integrations` |
| [Home Assistant](https://github.com/rivusglobal/code-strata/blob/main/examples/home-assistant) | Python | integrations depend on the framework, not the other way (my reading) | 36,921 | **48**: framework helpers import specific integrations; `helpers/service` names 19 |
| [Gitea](https://github.com/rivusglobal/code-strata/blob/main/examples/gitea) | Go | `cmd > routers > services > models > modules`, as Gitea's own guide states it | 2,562 | **50**: the bottom layer (`modules`) imports `models` 47 times |
| [scikit-learn](https://github.com/rivusglobal/code-strata/blob/main/examples/scikit-learn) | Python | helpers < `base` < estimators (my reading) | 985 | **14** |
| [Excalidraw](https://github.com/rivusglobal/code-strata/blob/main/examples/excalidraw) | TypeScript | `app > excalidraw > element > math > common`, from the packages' own dependencies | 812 | **52**: `common` imports `math`, which depends on `common` |
| [Apache Superset](https://github.com/rivusglobal/code-strata/blob/main/examples/superset) | Python | `api > commands > daos > models > utils` | 3,086 | **34**: DAOs import their exceptions from `commands`, models import DAOs |
| [Django](https://github.com/rivusglobal/code-strata/blob/main/examples/django) | Python | eight layers I wrote | 1,657 | **63** |
| [Flask](https://github.com/rivusglobal/code-strata/blob/main/examples/real) | Python | five layers I wrote | 57 | **6** |

## Why does a layer violation matter?

A break is not a bug: the code runs. It is a cost on later changes.

- **Circular imports.** Superset's `daos/tag.py` carries a comment that a module must be imported lazily because it imports `TagDAO` back; in Excalidraw, `common` and `math` import each other while `package.json` shows a clean stack. Cycles cause import-order bugs and stop you splitting a package out.
- **A lower layer you cannot use alone.** Gitea's `modules` is meant to be the foundation, but 12 of its packages import `models`, so they cannot be used or tested without the database layer.
- **Changes ripple the wrong way.** When the base depends on a higher layer, editing the higher one can break the base.
- **Rules erode.** Gitea writes its rule down and still has 50 breaks. A rule nobody checks drifts one import at a time until the docs no longer describe the code. Run `build --max-breaks N` in CI with N set to today's count and the number can only go down.

Not every break should be fixed. Some are deliberate (many of Excalidraw's are type-only imports), and for projects where the layers are my reading rather than the project's own, a break only means "differs from my reading".

## How does the import rule check work?

A scanner turns source into a plain graph, `modules.json`: `{"modules": {"pkg.mod": {"repo": "...", "imports": ["pkg.other"]}}, "unresolved": 0}`. Python uses `ast`, JS/TS uses regexes, Go uses `go list -json`. Anything that can write that file can feed `build --modules modules.json`.

Placement maps each module to a layer with the first matching prefix rule in `layers.json`. A module that matches no rule is an error, not a default.

An import between two different layers is a break unless the allow matrix permits that pair. Imports inside one layer are always allowed.

The config is documented in [docs/config.md](https://github.com/rivusglobal/code-strata/blob/main/docs/config.md). The demo repo is written by [examples/generate_sample.py](https://github.com/rivusglobal/code-strata/blob/main/examples/generate_sample.py), and the tests pin its counts.

## What can a static import scan not see?

Static scanning reads written imports. It does not see dependency injection, reflection, string lookups, plugins loaded at runtime, or calls between services. The page shows an unresolved count, which is the number of imports that look like your code but match no module, so a bad scan shows up as a high number. Third-party and standard-library imports are counted in the scan summary and left out of the drawing.

- Python: imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- JS/TS: regex based, not a parser. Whole-line comments are skipped. `compilerOptions.paths` entries ending in `*` in the root tsconfig.json are read as aliases (comments and trailing commas are fine). `extends`, exact entries and `baseUrl`-only imports are not; list those under `aliases`.
- Go: needs the `go` toolchain. Imports that only tests use are not counted.

## Does it upload my code?

It reads your source from disk and writes one file. Nothing is uploaded and the page makes no network requests; the two fonts are embedded. The page does contain your module names, so do not publish it for a private repo.

## Can an AI coding agent run it?

Yes, that is the main way to use it. `skills/code-strata/` is a Claude Code skill, installed with the two lines at the top: the agent runs `init`, asks you to confirm the layers, runs `build`, reads the breaks and the worst layer pairs, explains each one, then fixes it or flags it for you, and you open the page. It is the same scan you run by hand, so the same limits apply. It makes the breaks visible; this repo makes no claim that it improves what an agent writes or prevents a messy codebase.

## FAQ

**What is architecture drift, and how does this catch it?** Drift is code slowly stopping to match the layering you wrote down. Set `--max-breaks N` to today's count in CI and a new breaking import fails the check.

**What is a layer violation?** An import from one layer into another that your allow matrix forbids, for example a foundation module importing an entry-point module.

**Which languages does it support?** Python, JavaScript/TypeScript and Go. Anything that can write `modules.json` can feed it.

**Is it on PyPI?** No. In Claude Code, install the plugin (the two lines at the top); otherwise clone the repo and run `python3 -m code_strata`, or `pip install .` from the checkout.

**Does a break mean a bug?** No. The code runs; a break is an import line that crosses a rule as written, for maintainers to judge.

**Machine-readable summary:** [llms.txt](https://rivusglobal.github.io/code-strata/llms.txt).

## Development

```sh
python3 -m unittest discover -s tests
```

[CONTRIBUTING.md](https://github.com/rivusglobal/code-strata/blob/main/CONTRIBUTING.md) covers the sample repo, the screenshots and the recording. The Claude Code skill is in `skills/code-strata/`.

## License

MIT. The embedded fonts, Instrument Sans and IBM Plex Mono, are under the SIL Open Font License 1.1; their licenses are in `code_strata/fonts/`.
