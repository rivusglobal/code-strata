<a href="https://rivus.global"><img alt="Rivus Global logo" src="https://rivusglobal.github.io/code-strata/img/rivus-logo.svg" width="40"></a> [rivus.global](https://rivus.global)

# code-strata

**AI writes code faster than anyone watches the architecture. X-ray any codebase in seconds — and catch every import breaking your layer rules before it turns into spaghetti.**

**Check your own repo.** Install in Claude Code (type both at the Claude Code prompt; needs Python 3.11+):

```
/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal
```

Then ask your agent (copy and paste):

```
Use the code-strata skill to check the layers of this repo. Show me the layers.json before you build.
```

<a href="https://rivusglobal.github.io/code-strata/"><img alt="42 well-known codebases mapped with code-strata: OpenClaw, DeepSeek Harness, Hermes Agent, React, opencode, n8n, Ollama, Transformers, Kubernetes and more" src="https://rivusglobal.github.io/code-strata/img/gallery-42.jpg" width="880"></a>

*We scanned **42 of GitHub's biggest codebases** against the layer rules in their own docs — catching **449** rule-crossing imports in PostHog, **260** in Hermes Agent, **116** in Univer, and **67** in Ray.*

Coding agents add code fast, and nothing checks the structure as the codebase grows: imports pile up across layers until nobody can say what depends on what. **code-strata** is the check. You give the agent a layer map, a small `layers.json`; it scans your imports, lists every one that crosses a layer rule you wrote, and opens one HTML page so you can see them. It makes the breaks visible; whether and how to fix each one stays your call.

**The loop** (the agent follows [`skills/code-strata/SKILL.md`](skills/code-strata/SKILL.md)):

1. The agent runs `init`, drafts a `layers.json` and asks you to confirm the layers.
2. It runs `build` and reads the breaks: the count, the worst layer pairs, example imports.
3. For each one it explains the break, then fixes it or flags it for you. It does not call the repo clean from a count of zero without checking the unresolved count.
4. You open the page and see the rule, the count, a figure of the breaks and every breaking import.

In technical terms, code-strata is a layered-architecture violation checker for Python, JavaScript/TypeScript and Go: you write your layers in a small `layers.json`, and it lists every import that breaks a layer rule and draws them on one HTML page. It is a dependency and import rule checker that shows architecture drift, and a Claude Code skill. It is a static scan: it cannot see dependency injection, reflection or plugins loaded at runtime, and a count of zero is not proof the layering is clean. Install it as a Claude Code plugin, or run it from a clone of this repo; it is not on PyPI.

On real projects, these counts are imports that cross the rule as written, for maintainers to judge — not bugs.

Hermes Agent's own `AGENTS.md` says *"core never imports a specific bundled plugin, and plugins use only the published plugin API"*; code-strata reads the imports and finds **260** that cross that line (the figure below), the existing ones Hermes' CI keeps in a baseline. PostHog's architecture doc says core may import a product only through its facade; **449** imports go around it. Univer's `CONTRIBUTING.md` states `commands > services > models > common` inside each plugin; **116** imports cross it. Ray's docs say its libraries should not depend on `ray._private`; **67** imports do.

<a href="https://rivusglobal.github.io/code-strata/demo/hermes-agent/index.html"><img alt="code-strata on Hermes Agent: the 260 import lines between core and the bundled plugins that cross the rule in its AGENTS.md, drawn as red curves" src="https://rivusglobal.github.io/code-strata/img/hermes-260.webp" width="480"></a>

```
$ python3 -m code_strata build . --config examples/hermes-agent/layers.json --modules examples/hermes-agent/modules.json --out strata.html
build: 114 boxes, 5980 cross-layer imports, 260 break the rules -> strata.html
  plugin modules -> core: 245
  core -> plugin modules: 15
    e.g. plugins.platforms.a2a.adapter -> hermes_cli.profiles  (x50 between plugins.platforms and ~small hermes_cli)
    e.g. plugins.platforms.a2a.adapter -> gateway.session_a2a  (x33 between plugins.platforms and ~small gateway)
    e.g. plugins.platforms.a2a.security -> agent.proxy_bypass  (x27 between plugins.platforms and ~small agent)
    e.g. plugins.platforms.bluebubbles.adapter -> gateway.platforms.media_cache  (x23 between plugins.platforms and gateway.platforms)
    e.g. plugins.disk-cleanup.disk_cleanup -> hermes_cli.source_check  (x16 between ~small plugins and ~small hermes_cli)
```

That run uses the Hermes Agent graph checked into this repo, so you can repeat it from a clone without Hermes Agent.

## What does code-strata do?

You describe the layers in a small JSON file. code-strata reads your imports, puts every module in a layer, and writes one HTML file that shows the imports going the wrong way, so a vague "this code is tangled" becomes a list a maintainer can act on. Python 3.11+, standard library only; it reads Python, JS/TS and Go.

[Live demo](https://rivusglobal.github.io/code-strata/) · [ten real projects checked against their own rules](#which-real-projects-have-layer-violations) · [maps of 32 well-known repositories](#maps-of-well-known-repositories) · [why a break matters](#why-does-a-layer-violation-matter) · [FAQ](#faq)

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

One page, top to bottom: the rule quoted with its source file and commit, the count, a figure, the layer matrix, the boxes where the breaks start and land, and every breaking import. In the figure each ring is a layer, each arc is a box of modules and each red curve is the import lines between two boxes. Hover or focus an arc or curve to light its lines, press it to list them; the list starts at 10 lines, has a filter box and a "Show all" button, and stays quick on large graphs (PostHog: 449 lines). This is the list after pressing the curve from `posthog.management` to `products.cdp` on PostHog:

<img alt="Import list on PostHog filtered to posthog.management importing products.cdp: 22 import lines, with the first rows" src="https://rivusglobal.github.io/code-strata/img/posthog-list.webp" width="480">

The matrix is the allow matrix. "Edit rules" lets you press a cell to allow or forbid that layer pair, and every count updates, so you can see what a rule change would do before you change it. "Copy rules as JSON" gives you the edited matrix to paste back into `layers.json`; a red number in the matrix lists the lines behind it.

<img alt="Layer matrix on PostHog: core, registration, facade, wiring, internals and other, with core importing wiring or internals forbidden and 449 import lines breaking the rule" src="https://rivusglobal.github.io/code-strata/img/posthog-rules.webp" width="480">

## Which real projects have layer violations?

Each example is a real open-source project, a layer rule it wrote down itself, and the list of imports that break it. Nothing is changed in the projects; the page turns "this code feels tangled" into a list a maintainer can act on. Each folder has the layers.json, the commit it was run on, the graph (`modules.json`, so you can rebuild the page without the project), and what the scan misses. Every project tried for these examples, kept or not, is in [docs/real-project-candidates.md](https://github.com/rivusglobal/code-strata/blob/main/docs/real-project-candidates.md).

| project | language | the rule | imports across layers | break it |
|---|---|---|---|---|
| [Hermes Agent](https://github.com/rivusglobal/code-strata/blob/main/examples/hermes-agent) | Python | core never imports a specific bundled plugin, and plugins use only the published plugin API, as Hermes' `AGENTS.md` states and a CI baseline ratchets | 5,980 | **260**: 245 plugins into core internals, 15 core into plugins |
| [PostHog](https://github.com/rivusglobal/code-strata/blob/main/examples/posthog) | Python | core imports a product only through its `backend/facade/`, as PostHog's architecture doc states | 27,171 | **449**: core past what a product exports, 251 of them into `backend.models` |
| [Saleor](https://github.com/rivusglobal/code-strata/blob/main/examples/saleor) | Python | non-GraphQL code never imports the `graphql` layer, as Saleor's AGENTS.md states | 2,657 | **73**, from 54 domain modules |
| [Univer](https://github.com/rivusglobal/code-strata/blob/main/examples/univer) | TypeScript | inside each plugin, `commands > services > models > common`, as Univer's CONTRIBUTING.md states | 3,950 | **116**: 87 of them services importing commands |
| [Ray](https://github.com/rivusglobal/code-strata/blob/main/examples/ray) | Python | the five libraries do not depend on `ray._private`, as Ray's `_common/README.md` states | 1,964 | **67**: `ray.train` 34, `ray.data` 21 |
| [Diffusers](https://github.com/rivusglobal/code-strata/blob/main/examples/diffusers) | Python | modular pipeline blocks do not import `diffusers.pipelines.*`, as Diffusers' own modular-pipelines reference states | 3,780 | **21** from 16 modules; `ltx2` 8 |
| [Langflow](https://github.com/rivusglobal/code-strata/blob/main/examples/langflow) | Python | `lfx` must not import `langflow.*`, as Langflow's architecture guide states (it calls the existing ones known violations) | 2,214 | **49** from 20 `lfx` modules; `lfx.components` 16, `lfx.mcp` 11 |
| [RAGFlow](https://github.com/rivusglobal/code-strata/blob/main/examples/ragflow) | TypeScript | the shared web layers (`components`, `hooks`, `services`, `utils`) do not import `src/pages`, as RAGFlow's `web/AGENTS.md` states, legacy exceptions apart | 3,736 | **27**: 15 into `pages/agent`; the 13 from the legacy folder the guide names are not counted |
| [OpenSRE](https://github.com/rivusglobal/code-strata/blob/main/examples/opensre) | Python | a lower package tier never imports a higher one, as OpenSRE's `docs/ARCHITECTURE.md` states and import-linter checks against a debt list | 3,258 | **19**, all on its debt list: 16 `tools` into `integrations` |
| [Gitea](https://github.com/rivusglobal/code-strata/blob/main/examples/gitea) | Go | `cmd > routers > services > models > modules`, as Gitea's own guide states it | 2,562 | **50**: the bottom layer (`modules`) imports `models` 47 times |

## Maps of well-known repositories

For 32 well-known and trending repositories the gallery has an [import map](https://rivusglobal.github.io/code-strata/): the same figure, showing which top-level folders or packages import which. A map is not a check; nothing on it counts against the project. Stars were read on 2026-12-07.

| map | what it is | stars | import lines between parts | modules |
|---|---|---|---|---|
| [OpenClaw](https://github.com/rivusglobal/code-strata/blob/main/examples/openclaw) | A personal AI assistant that runs on your own devices. | 396k | 73,771 | 18,954 |
| [DeepSeek Harness](https://github.com/rivusglobal/code-strata/blob/main/examples/deepseek-harness) | DeepSeek's AI agent harness, built from plugins. | 292k | 4,061 | 3,860 |
| [React](https://github.com/rivusglobal/code-strata/blob/main/examples/react) | A library for building web and native user interfaces. | 253k | 1,246 | 1,240 |
| [opencode](https://github.com/rivusglobal/code-strata/blob/main/examples/opencode) | An open-source AI coding agent. | 232k | 4,146 | 5,393 |
| [Firecrawl](https://github.com/rivusglobal/code-strata/blob/main/examples/firecrawl) | A service that turns websites into data for AI agents. | 218k | 775 | 219 |
| [yt-dlp](https://github.com/rivusglobal/code-strata/blob/main/examples/yt-dlp) | A command-line audio and video downloader. | 214k | 1,447 | 1,042 |
| [n8n](https://github.com/rivusglobal/code-strata/blob/main/examples/n8n) | A workflow automation tool with a visual editor. | 213k | 14,978 | 13,836 |
| [Ollama](https://github.com/rivusglobal/code-strata/blob/main/examples/ollama) | A tool to run large language models on your own computer. | 189k | 198 | 116 |
| [AutoGPT](https://github.com/rivusglobal/code-strata/blob/main/examples/autogpt) | A platform for building and running AI agents. | 188k | 3,819 | 1,906 |
| [Transformers](https://github.com/rivusglobal/code-strata/blob/main/examples/transformers) | Hugging Face's library of AI models for text, images and audio. | 170k | 18,206 | 3,326 |
| [Dify](https://github.com/rivusglobal/code-strata/blob/main/examples/dify) | A platform for building AI agents and workflows. | 163k | 9,847 | 2,929 |
| [LangChain](https://github.com/rivusglobal/code-strata/blob/main/examples/langchain) | A framework for building apps and agents on language models. | 150k | 1,322 | 1,717 |
| [ComfyUI](https://github.com/rivusglobal/code-strata/blob/main/examples/comfyui) | A node-based app for generating images and video with AI models. | 150k | 814 | 763 |
| [Next.js](https://github.com/rivusglobal/code-strata/blob/main/examples/next-js) | A framework for building web apps with React. | 144k | 2,694 | 1,566 |
| [Excalidraw](https://github.com/rivusglobal/code-strata/blob/main/examples/excalidraw) | An online whiteboard for hand-drawn style diagrams. | 137k | 815 | 513 |
| [Kubernetes](https://github.com/rivusglobal/code-strata/blob/main/examples/kubernetes) | The system that runs and scales containers across many machines. | 129k | 8,294 | 2,574 |
| [Node.js](https://github.com/rivusglobal/code-strata/blob/main/examples/node) | The runtime that runs JavaScript outside the browser. | 124k | 1,707 | 435 |
| [Browser Use](https://github.com/rivusglobal/code-strata/blob/main/examples/browser-use) | A library that lets AI agents use a web browser. | 123k | 104 | 47 |
| [Immich](https://github.com/rivusglobal/code-strata/blob/main/examples/immich) | A self-hosted photo and video library. | 121k | 1,682 | 488 |
| [Supabase](https://github.com/rivusglobal/code-strata/blob/main/examples/supabase) | A hosted backend built on the Postgres database. | 116k | 9,302 | 4,112 |
| [Gemini CLI](https://github.com/rivusglobal/code-strata/blob/main/examples/gemini-cli) | Google's open-source AI agent for the terminal. | 110k | 327 | 1,100 |
| [PyTorch](https://github.com/rivusglobal/code-strata/blob/main/examples/pytorch) | A deep learning framework used to build and train AI models. | 106k | 5,294 | 2,606 |
| [FastAPI](https://github.com/rivusglobal/code-strata/blob/main/examples/fastapi) | A Python framework for building web APIs. | 105k | 63 | 54 |
| [Playwright](https://github.com/rivusglobal/code-strata/blob/main/examples/playwright) | A library that drives web browsers for testing and automation. | 102k | 1,047 | 741 |
| [Tailwind CSS](https://github.com/rivusglobal/code-strata/blob/main/examples/tailwindcss) | A CSS framework built from small utility classes. | 99k | 148 | 179 |
| [Home Assistant](https://github.com/rivusglobal/code-strata/blob/main/examples/home-assistant) | Home automation software you run yourself. | 93k | 37,544 | 11,258 |
| [Django](https://github.com/rivusglobal/code-strata/blob/main/examples/django) | A Python web framework. | 91k | 1,681 | 739 |
| [Grafana](https://github.com/rivusglobal/code-strata/blob/main/examples/grafana) | Dashboards for metrics, logs and traces. | 79k | 3,881 | 992 |
| [Apache Superset](https://github.com/rivusglobal/code-strata/blob/main/examples/superset) | A web app for data dashboards and charts. | 76k | 3,850 | 1,286 |
| [Flask](https://github.com/rivusglobal/code-strata/blob/main/examples/real) | A small Python web framework. | 75k | 19 | 24 |
| [scikit-learn](https://github.com/rivusglobal/code-strata/blob/main/examples/scikit-learn) | A Python machine learning library. | 69k | 1,129 | 344 |
| [Apache Airflow](https://github.com/rivusglobal/code-strata/blob/main/examples/airflow) | A platform that schedules and monitors data pipelines. | 48k | 1,609 | 881 |

To draw one of your own repo, add `"map": true` to `layers.json` ([config](https://github.com/rivusglobal/code-strata/blob/main/docs/config.md)).

## Why does a layer violation matter?

A break is not a bug: the code runs. It is a cost on later changes.

- **Circular imports.** Saleor's `graphql` layer sits on top of the domain code, yet 73 import lines go from domain code back into it. Cycles cause import-order bugs and stop you splitting or testing either side alone.
- **A lower layer you cannot use alone.** Gitea's `modules` is meant to be the foundation, but 12 of its packages import `models`, so they cannot be used or tested without the database layer.
- **Changes ripple the wrong way.** When the base depends on a higher layer, editing the higher one can break the base.
- **Rules erode.** Gitea writes its rule down and still has 50 breaks. A rule nobody checks drifts one import at a time until the docs no longer describe the code. Run `build --max-breaks N` in CI with N set to today's count and the number can only go down.

Not every break should be fixed. Some are deliberate: RAGFlow's own guide says legacy exceptions exist, and OpenSRE's 19 are on the debt list its checker already allows.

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

Yes, that is the main way to use it. `skills/code-strata/` is a Claude Code skill, installed with the two lines at the top: the agent runs `init`, asks you to confirm the layers, runs `build`, reads the breaks and the worst layer pairs, explains each one, then fixes it or flags it for you, and you open the page. It is the same scan you run by hand, so the same limits apply. With another agent, clone this repo and ask it to follow `skills/code-strata/SKILL.md`; without an agent, use [the command line](#how-do-i-find-imports-that-break-my-layers). It makes the breaks visible; this repo makes no claim that it improves what an agent writes or prevents a messy codebase.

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
