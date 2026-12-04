code-strata 0.2.0 is a skill you give your AI coding agent: it checks the architecture it is changing and shows you where the layers break.
It reads a Python, JS/TS or Go repo's imports, places modules in layers you write down, and lists every import that breaks a layer rule on one HTML page.

## Install

In Claude Code (needs Python 3.11+):

```
/plugin marketplace add rivusglobal/code-strata
/plugin install code-strata@rivusglobal
```

Then ask your agent: "Use the code-strata skill to check the layers of this repo. Show me the layers.json before you build."

By hand:

```
git clone https://github.com/rivusglobal/code-strata
cd code-strata
python3 -m code_strata build examples/sample --out strata.html
# or install the command, without cloning:
pip install git+https://github.com/rivusglobal/code-strata
```

Python 3.11 or newer, standard library only.

## What is new since 0.1.0

Agent skill

- The skill is a loop: draft `layers.json` and confirm it with you, build, read the breaks, explain then fix or flag each, rebuild and compare.
- Installable as a Claude Code plugin; the skill runs from the installed plugin.

Command line

- `build` prints the five worst layer pairs and example imports.
- `build --max-breaks N` exits 1 when more than N imports break the rules, for CI.
- `init` prints each drafted band with its module count, imports sent and received, and folders.

Scanners

- JS/TS reads `compilerOptions.paths` from the root tsconfig.json, and resolves `./x.js` to `x.ts` / `x.tsx` (on openclaw/openclaw, unresolved imports go from 175,501 to 4,108).
- CI runs the Go scanner against a real `go list`.

Page

- Rule breaks are drawn in red, and the count says it counts import lines, not components.
- Large graphs open on the breaks only.
- Ordinary import edges are visible in the dark theme; layer names are lowercase; the Layers tab hint moved into the header.

Packaging

- PyPI metadata and a Trusted Publishing workflow.

## Eighteen real projects

56,039 modules scanned, 1,680 import lines that break a rule. Each count is the imports that cross the rule as written, for the maintainers to judge. They are not bugs, and no blame is meant.

Against a rule the project wrote itself (12):

PostHog 580, Hermes Agent 260, Apache Airflow 149, Univer 116, Saleor 73, Ray 67, Gitea 50, Langflow 49, RAGFlow 40, PyTorch 31, Diffusers 25, OpenSRE 23.

Against layers read from the code or package manifests, our reading and not a rule the project states (6):

Django 63, Excalidraw 52, Home Assistant 48, Apache Superset 34, scikit-learn 14, Flask 6.

Interactive pages: https://rivusglobal.github.io/code-strata/

## Limits

- Static scan of import statements: no dynamic imports, plugins loaded by name, dependency injection or runtime wiring.
- A count of zero is not proof the layering is clean; check the unresolved count.
- JS/TS is read with regular expressions, not a parser.
- The Go scanner needs the `go` toolchain.
- Windows is untested (CI runs on Linux and macOS).
- It makes breaks visible; no claim is made that it improves what an agent writes.

Full list of changes: https://github.com/rivusglobal/code-strata/blob/main/CHANGELOG.md
