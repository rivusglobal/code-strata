# A TypeScript monorepo: Excalidraw

`layers.json` here is for [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) at commit
`4a12effe9a774816dcdaf2cd9d40adf3c246c9b5` (513 TypeScript modules after excluding tests and examples). Excalidraw is MIT licensed; nothing of its
source is copied here, only module names and the import graph between them.

![Figure for Excalidraw: the 52 import lines that break the layer rule, drawn as red curves between the layers](figure.png)

## The rule

The packages declare their dependencies in their `package.json`: `common` has none inside the repo, `math` depends on `common`, `element` on `math`
and `common`, and the `excalidraw` package on all three. I read that as one rule: **imports run down, `app` -> `excalidraw` -> `element` -> `math` ->
`common`**. `@excalidraw/utils` sits next to `excalidraw` because it imports the scene export. The monorepo resolves `@excalidraw/*` through
`tsconfig.json` `paths`, which the scanner reads (this example needed exact `paths` entries, which the scanner gained for it).

## What it finds

812 imports cross between layers; **52 go up**. Rebuild: `python3 -m code_strata build . --config examples/excalidraw/layers.json --modules examples/excalidraw/modules.json`.

- **The bottom package imports the packages above it (11).** `common` declares no dependency on the others, yet `common/src/colors`, `points` and `utils`
  import `@excalidraw/math` (value imports such as `clamp` and `average`), while `math` depends on `common`: a real cycle between two packages that
  `package.json` presents as a clean stack. `common` also imports types from `element` and `excalidraw`.
- **`element` imports from `excalidraw` (41).** Most are `import type { AppState } from "@excalidraw/excalidraw/types"` and the like: the element
  logic is typed by the app's state, so it cannot be used without the app package's types.

Many of the 52 are type-only imports; the scanner counts them because they still tie the packages together at build time. Not fixed here: the packages
are Excalidraw's.

## The 52 imports

### common imports excalidraw (5)

- `packages.common.src.appEventBus` -> `packages.excalidraw.types`
- `packages.common.src.constants` -> `packages.excalidraw.types`
- `packages.common.src.emitter` -> `packages.excalidraw.types`
- `packages.common.src.points` -> `packages.excalidraw.types`
- `packages.common.src.utils` -> `packages.excalidraw.types`

### common imports element (3)

- `packages.common.src.constants` -> `packages.element.src.types`
- `packages.common.src.font-metadata` -> `packages.element.src.types`
- `packages.common.src.utils` -> `packages.element.src.types`

### common imports math (3)

- `packages.common.src.colors` -> `packages.math.src`
- `packages.common.src.points` -> `packages.math.src`
- `packages.common.src.utils` -> `packages.math.src`

### element imports excalidraw (41)

- `packages.element.src.Scene` -> `packages.excalidraw.types`
- `packages.element.src.align` -> `packages.excalidraw.types`
- `packages.element.src.arrowEndpointText` -> `packages.excalidraw.types`
- `packages.element.src.arrows.focus` -> `packages.excalidraw.types`
- `packages.element.src.arrows.helpers` -> `packages.excalidraw.types`
- `packages.element.src.binding` -> `packages.excalidraw.types`
- `packages.element.src.bounds` -> `packages.excalidraw.types`
- `packages.element.src.bounds` -> `packages.utils.src.shape`
- `packages.element.src.collision` -> `packages.excalidraw.types`
- `packages.element.src.comparisons` -> `packages.excalidraw.types`
- `packages.element.src.convertToShape` -> `packages.excalidraw.types`
- `packages.element.src.delta` -> `packages.excalidraw.types`
- `packages.element.src.distribute` -> `packages.excalidraw.types`
- `packages.element.src.dragElements` -> `packages.excalidraw.types`
- `packages.element.src.duplicate` -> `packages.excalidraw.types`
- `packages.element.src.elbowArrow` -> `packages.excalidraw.types`
- `packages.element.src.elementLink` -> `packages.excalidraw.types`
- `packages.element.src.embeddable` -> `packages.excalidraw.types`
- `packages.element.src.flowchart` -> `packages.excalidraw.types`
- `packages.element.src.frame` -> `packages.excalidraw.types`
- `packages.element.src.groups` -> `packages.excalidraw.types`
- `packages.element.src.image` -> `packages.excalidraw.types`
- `packages.element.src.linearElementEditor` -> `packages.excalidraw.types`
- `packages.element.src.linearElementEditor` -> `packages.utils.src.shape`
- `packages.element.src.renderElement` -> `packages.excalidraw.scene.types`
- `packages.element.src.renderElement` -> `packages.excalidraw.types`
- `packages.element.src.resizeElements` -> `packages.excalidraw.types`
- `packages.element.src.resizeTest` -> `packages.excalidraw.types`
- `packages.element.src.selection` -> `packages.excalidraw.types`
- `packages.element.src.shape` -> `packages.excalidraw.scene.types`
- `packages.element.src.shape` -> `packages.excalidraw.types`
- `packages.element.src.shape` -> `packages.utils.src.shape`
- `packages.element.src.showSelectedShapeActions` -> `packages.excalidraw.types`
- `packages.element.src.sizeHelpers` -> `packages.excalidraw.types`
- `packages.element.src.store` -> `packages.excalidraw.components.App`
- `packages.element.src.store` -> `packages.excalidraw.types`
- `packages.element.src.transform` -> `packages.excalidraw.types`
- `packages.element.src.transformHandles` -> `packages.excalidraw.types`
- `packages.element.src.typeChecks` -> `packages.excalidraw.types`
- `packages.element.src.utils` -> `packages.excalidraw.types`
- `packages.element.src.zindex` -> `packages.excalidraw.types`

