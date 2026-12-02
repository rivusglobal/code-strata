# RAGFlow: shared web code that imports from pages

`layers.json` here is for the web app of [infiniflow/ragflow](https://github.com/infiniflow/ragflow) at commit
`dd7018cd85dcb8b04ef21fb64c6e4783f8624fd8` (1,542 TypeScript modules under `web/`, tests and stories excluded). RAGFlow is Apache-2.0
licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for RAGFlow web: pages on top, the shared layers in the middle, the rest of the app at the bottom, the 40 imports from shared code into pages in lime](rings-dark.png)

## The rule

RAGFlow states it in its web agent guide, [`web/AGENTS.md`](https://github.com/infiniflow/ragflow/blob/dd7018cd85dcb8b04ef21fb64c6e4783f8624fd8/web/AGENTS.md#L150),
under "Module Dependency Direction": *"`src/components/`, `src/hooks/`, `src/services/`, and `src/utils/` are shared layers: **they must
not import from `src/pages/`**. A page may import from shared layers, never the reverse. (Legacy exceptions exist, e.g.
`src/components/pipeline-operator-tabs/`; do not add new ones, and prefer lifting when you touch such code.)"*

The layers here are that sentence: `src/pages` is one layer, the four shared folders are another, and everything else in `src/`
(`interfaces`, `constants`, `lib`, `layouts`, `routes`, ...) is a third that anything may import. The scan is run with `web/` as the
root so the `@/` alias in `web/tsconfig.json` resolves. I found no lint rule for it (the `no-restricted-imports` entries in
`web/.oxlintrc.json` are about select controls), and the guide itself says legacy exceptions exist.

## What it finds

3,736 imports cross between the three layers; **40 go from a shared layer into `src/pages`**, from 20 modules. These are imports that
cross the rule as written, for the RAGFlow maintainers to judge; they are not bugs, and no blame is meant.

- By shared layer: `components` 31, `hooks` 7, `utils` 2, `services` 0.
- By page: `pages/agent` 28, `pages/next-chats` 4, `pages/dataset` 3, `pages/document-viewer` 2, `pages/dataflow-result` 2,
  `pages/next-search` 1.
- 12 of the 40 come from `components/pipeline-operator-tabs`, the legacy exception the guide names; the other 28 come from 18 other modules.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/ragflow/layers.json --modules examples/ragflow/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout>/web --config examples/ragflow/layers.json --out modules.json`.

## What the scan misses

- JS/TS scanning is regex based. `import type` lines count as imports; none of the 40 is written as `import type`.
- 65 imports are unresolved; the ten the scanner prints are all stylesheet imports (`./index.less`, `./index.module.less`).
- The Python backend, `web/src/ee-stub` aliases and anything outside `web/` are not part of this rule and are not drawn.

## The 40 imports

### shared imports pages (40)

- `src.components.document-preview.md` -> `src.pages.document-viewer.file-error`
- `src.components.document-preview.pdf-preview` -> `src.pages.document-viewer.file-error`
- `src.components.file-status-badge` -> `src.pages.dataset.dataset.constant`
- `src.components.floating-chat-widget` -> `src.pages.agent.debug-content`
- `src.components.floating-chat-widget` -> `src.pages.agent.form.begin-form.utils`
- `src.components.floating-chat-widget` -> `src.pages.agent.hooks.use-chat-logic`
- `src.components.floating-chat-widget` -> `src.pages.agent.hooks.use-send-shared-message`
- `src.components.floating-chat-widget` -> `src.pages.next-chats.hooks.use-send-shared-message`
- `src.components.knowledge-base-item` -> `src.pages.agent.hooks.use-get-begin-query`
- `src.components.llm-setting-items.use-watch-change` -> `src.pages.agent.context`
- `src.components.llm-setting-items.use-watch-change` -> `src.pages.agent.store`
- `src.components.metadata-filter.agent-metadata-filter-conditions` -> `src.pages.agent.hooks.use-get-begin-query`
- `src.components.next-message-item` -> `src.pages.agent.context`
- `src.components.next-message-item` -> `src.pages.agent.log-sheet.workflow-timeline`
- `src.components.next-message-item.group-button` -> `src.pages.agent.context`
- `src.components.next-message-item.reference-document-list` -> `src.pages.next-search.document-preview-modal`
- `src.components.originui.timeline` -> `src.pages.dataflow-result.constant`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.constant.pipeline`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.compilation-form`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.extractor-form`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.parser-form`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.title-chunker-form`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.token-chunker-form`
- `src.components.pipeline-operator-tabs.parser-config-validation` -> `src.pages.agent.form.tokenizer-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.compilation-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.extractor-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.parser-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.title-chunker-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.token-chunker-form`
- `src.components.pipeline-operator-tabs.pipeline-operator-form` -> `src.pages.agent.form.tokenizer-form`
- `src.components.web-search-form-field` -> `src.pages.next-chats.chat.web-search-api-key`
- `src.hooks.logic-hooks.navigate-hooks` -> `src.pages.dataflow-result.interface`
- `src.hooks.use-agent-request` -> `src.pages.agent.interface`
- `src.hooks.use-agent-request` -> `src.pages.next-chats.hooks.use-send-shared-message`
- `src.hooks.use-chat-request` -> `src.pages.next-chats.hooks.use-send-shared-message`
- `src.hooks.use-document-request` -> `src.pages.dataset.dataset.use-select-filters`
- `src.hooks.use-document-request` -> `src.pages.dataset.dataset.utils`
- `src.hooks.use-send-message` -> `src.pages.agent.interface`
- `src.utils.pipeline-operator` -> `src.pages.agent.constant.pipeline`
- `src.utils.pipeline-operator` -> `src.pages.agent.utils`
