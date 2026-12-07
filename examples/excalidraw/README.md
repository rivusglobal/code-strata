# Excalidraw: how its parts import each other

An online whiteboard for hand-drawn style diagrams. A map of [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) at commit [`4a12eff`](https://github.com/excalidraw/excalidraw/commit/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5). It is not a check: no rule is applied and nothing is marked right or wrong.
Excalidraw is licensed MIT; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/excalidraw/index.html)**: 815 import lines between parts, 513 modules.

The parts are the packages under packages/, and the app in excalidraw-app/: `excalidraw`, `element`, `excalidraw-app`, `common`, `math`, `laser-pointer`, `utils`, `fractional-indexing`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/excalidraw/layers.json --modules examples/excalidraw/modules.json`.

## What the scan misses

- Imports are found with a regular expression, not a parser, and type-only imports count. Tests, `.d.ts` and `.js` files are not scanned.
- 322 imports did not resolve: mostly stylesheets and build scripts.
