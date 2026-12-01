# VS Code: what a well-governed project looks like

`layers.json` here is for [microsoft/vscode](https://github.com/microsoft/vscode) at commit
`d3562480205f24a5a439f54fea5c41f6aa6e2665` (8,429 TypeScript modules of `src/`, tests excluded). VS Code is MIT licensed; nothing of its source is
copied here, only module names and the import graph between them.

![Rings view for VS Code: five layers, 58,678 imports between them, two in lime](rings-dark.png)

## The rule

VS Code's contributor instructions (`.github/copilot-instructions.md`) describe a *"layered architecture - from `base`, `platform`, `editor`, to `workbench`"*, and the
repo checks it (`pnpm run valid-layers-check`). The layers here are that order, with the launchers (`vs/code`, `vs/server`, `vs/sessions` and the loose
files at the root of `src/`) on top, and `vs/nls` and `vs/amdX`, which every layer uses, in `base`.

## What it finds

58,678 imports cross between layers; **2 go up**: `vs/platform/agentHost/node/diffWorkerMain` imports `vs/editor/common/diff/rangeMapping` and
`defaultLinesDiffComputer`, so a `platform` worker depends on the `editor`. That is 0.003% of the cross-layer imports.

This is the useful contrast with the other examples: a project that enforces its rule in CI ends up with a number you can count on one hand, and a scan like this one
confirms it. I did not check whether VS Code's own checker allows these two on purpose. The same command that finds 31 in PyTorch is, for VS Code, a ratchet
set to `--max-breaks 2`.

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/vscode/layers.json --modules examples/vscode/modules.json`
(it is TypeScript, read by the built-in JS/TS scanner). It is the largest example here: the example folder is about 7 MB.

## The 2 imports

### platform imports editor (2)

- `vs.platform.agentHost.node.diffWorkerMain` -> `vs.editor.common.diff.defaultLinesDiffComputer.defaultLinesDiffComputer`
- `vs.platform.agentHost.node.diffWorkerMain` -> `vs.editor.common.diff.rangeMapping`

