# Univer: folder limits inside each plugin

`layers.json` here is for [dream-num/univer](https://github.com/dream-num/univer) at commit
`c15a0c54389b89035316ddf036716ddae41db640` (5,046 TypeScript modules across its packages, tests, mocks and type declarations excluded).
Univer is Apache-2.0 licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Univer: the commands, services, models and common folders of every plugin as four rings over the rest, the 116 imports that go up in lime](rings-dark.png)

## The rule

Univer's [`CONTRIBUTING.md`](https://github.com/dream-num/univer/blob/c15a0c54389b89035316ddf036716ddae41db640/CONTRIBUTING.md#L90-L95) lays out the folders
of a plugin (`common/`, `models/`, `services/`, `commands/`, `controllers/`, `views/`) and says:
*"There are some limits on what paths could a file import from.*
*- common cannot import file in other folders*
*- models can only import files from common*
*- services can only import files from models and common*
*- commands can only import files from common, models and services"*

The layers here are those four lines, applied to the `src/` of every package that has the folders: `commands` over `services` over `models`
over `common`, each importing only the ones below it. Everything else (`controllers`, `views`, `facade`, `basics`, `types`, `utils`,
...) is a fifth layer that may import all four. I found no lint rule for it (the shared ESLint config restricts only `clsx`), so it is a
written rule.

Two judgment calls, both on the low side:

- **Folders the rule does not name.** Read literally, "models can only import files from common" also forbids a model importing
  `types/` or `utils/`. This config allows those and counts only imports that go *up* the four named folders. Forbidding the other folders
  too gives 657; you can see that by forbidding the four `rest` cells in the Rules panel.
- **Other packages.** The rule speaks of paths inside a plugin, so imports of another package (`@univerjs/core`) are not checked. No break
  below crosses packages.

## What it finds

3,950 imports cross between the five layers; **116 go up the named folders**, from 45 modules. These are imports that cross the rule as
written, for Univer's maintainers to judge; they are not bugs, and no blame is meant.

- By pair: services import commands 87 times, models import services 20, common imports services 6, models import commands 2, common
  imports models 1.
- By package: `sheets` 63, `engine-formula` 14, `docs-ui` 7, `thread-comment` 6, `sheets-conditional-formatting` 5, then `docs`, `ui`,
  `sheets-data-validation` and others.
- 56 of the 87 services-to-commands imports are in `sheets`, from its services into its own commands and mutations.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/univer/layers.json --modules examples/univer/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/univer/layers.json --out modules.json`.

## What the scan misses

- The JS/TS scanner is regex based and counts `import type` lines like any other import.
- 138 imports are unresolved: JSON and CSS files, and `*.generated` modules that are built, not committed.
- Tests (`__tests__`, `*.spec.ts`), `__testing__` helpers, mock data and `*.d.ts` files are excluded.

## The 116 imports

### services imports commands (87)

- `packages.docs-hyper-link-ui.src.services.hyper-link-popup_service` -> `packages.docs-hyper-link-ui.src.commands.commands.delete-link_command`
- `packages.docs-ui.src.services.clipboard.clipboard_service` -> `packages.docs-ui.src.commands.commands.clipboard_inner_command`
- `packages.docs-ui.src.services.clipboard.clipboard_service` -> `packages.docs-ui.src.commands.commands.doc-delete_command`
- `packages.docs-ui.src.services.clipboard.clipboard_service` -> `packages.docs-ui.src.commands.commands.inline-format_command`
- `packages.docs-ui.src.services.clipboard.html-to-udm.converter` -> `packages.docs-ui.src.commands.commands.table.table`
- `packages.docs-ui.src.services.doc-popup-manager_service` -> `packages.docs-ui.src.commands.operations.set-doc-zoom-ratio_operation`
- `packages.docs-ui.src.services.doc-zoom` -> `packages.docs-ui.src.commands.operations.set-doc-zoom-ratio_operation`
- `packages.docs-ui.src.services.editor.editor` -> `packages.docs-ui.src.commands.commands.replace-content_command`
- `packages.docs.src.services.doc-layout-executor_service` -> `packages.docs.src.commands.mutations.core-editing_mutation`
- `packages.docs.src.services.doc-layout-executor_service` -> `packages.docs.src.commands.mutations.core-editing_mutation-id`
- `packages.docs.src.services.doc-selection-manager_service` -> `packages.docs.src.commands.operations.text-selection_operation`
- `packages.docs.src.services.doc-state-change-manager_service` -> `packages.docs.src.commands.mutations.core-editing_mutation`
- `packages.engine-formula.src.services.feature-calculation-manager_service` -> `packages.engine-formula.src.commands.mutations.set-feature-calculation_mutation`
- `packages.engine-formula.src.services.formula-calculation-trigger_service` -> `packages.engine-formula.src.commands.mutations.set-formula-calculation_mutation`
- `packages.engine-formula.src.services.formula-result_service` -> `packages.engine-formula.src.commands.mutations.set-array-formula-data_mutation`
- `packages.engine-formula.src.services.formula-result_service` -> `packages.engine-formula.src.commands.mutations.set-formula-calculation_mutation`
- `packages.engine-formula.src.services.formula-result_service` -> `packages.engine-formula.src.commands.mutations.set-image-formula-data_mutation`
- `packages.engine-formula.src.services.formula.formula-calculation-session_service` -> `packages.engine-formula.src.commands.mutations.set-formula-calculation_mutation`
- `packages.engine-formula.src.services.register-other-formula_service` -> `packages.engine-formula.src.commands.mutations.formula_mutation`
- `packages.engine-formula.src.services.register-other-formula_service` -> `packages.engine-formula.src.commands.mutations.set-formula-calculation_mutation`
- `packages.engine-formula.src.services.register-other-formula_service` -> `packages.engine-formula.src.commands.mutations.set-other-formula_mutation`
- `packages.sheets-conditional-formatting.src.services.conditional-formatting_service` -> `packages.sheets-conditional-formatting.src.commands.mutations.add-conditional-rule_mutation`
- `packages.sheets-conditional-formatting.src.services.conditional-formatting_service` -> `packages.sheets-conditional-formatting.src.commands.mutations.delete-conditional-rule_mutation`
- `packages.sheets-data-validation-ui.src.services.data-validation-panel_service` -> `packages.sheets-data-validation-ui.src.commands.operations.data-validation_operation`
- `packages.sheets-data-validation-ui.src.services.dropdown-manager_service` -> `packages.sheets-data-validation-ui.src.commands.operations.data-validation_operation`
- `packages.sheets-drawing.src.services.sheet-drawing-changeset` -> `packages.sheets-drawing.src.commands.mutations.set-drawing-apply_mutation`
- `packages.sheets-sort.src.services.sheets-sort_service` -> `packages.sheets-sort.src.commands.commands.sheets-sort_command`
- `packages.sheets-ui.src.services.canvas-pop-manager_service` -> `packages.sheets-ui.src.commands.operations.scroll_operation`
- `packages.sheets-ui.src.services.canvas-pop-manager_service` -> `packages.sheets-ui.src.commands.operations.set-zoom-ratio_operation`
- `packages.sheets-ui.src.services.sheet-skeleton-manager_service` -> `packages.sheets-ui.src.commands.commands.headersize-changed_command`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.commands.auto-fill_command`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.commands.set-style_command`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.commands.utils.selection-utils`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.mutations.set-range-values_mutation`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.mutations.set-worksheet-row-height_mutation`
- `packages.sheets.src.services.auto-fill.auto-fill_service` -> `packages.sheets.src.commands.operations.selection_operation`
- `packages.sheets.src.services.lazy-execute-schedule_service` -> `packages.sheets.src.commands.mutations.set-range-values_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.commands.insert-row-col_command`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.commands.move-rows-cols_command`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.commands.remove-row-col_command`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.commands.remove-sheet_command`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.commands.set-worksheet-activate_command`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.add-range-protection_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.delete-range-protection_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.insert-row-col_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.move-rows-cols_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.remove-row-col_mutation`
- `packages.sheets.src.services.permission.range-permission.range-protection_ref-range` -> `packages.sheets.src.commands.mutations.set-range-protection_mutation`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.delete-range-move-left_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.delete-range-move-up_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.insert-range-move-down_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.insert-range-move-right_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.insert-row-col_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.move-range_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.remove-row-col_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.reorder-range_command`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.commands.utils.target-util`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.mutations.move-range_mutation`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.mutations.remove-sheet_mutation`
- `packages.sheets.src.services.ref-range.ref-range_service` -> `packages.sheets.src.commands.utils.interface`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.delete-range-move-left_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.delete-range-move-up_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.insert-range-move-down_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.insert-range-move-right_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.insert-row-col_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.move-range_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.move-rows-cols_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.remove-row-col_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.commands.reorder-range_command`
- `packages.sheets.src.services.ref-range.type` -> `packages.sheets.src.commands.mutations.move-rows-cols_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.delete-range-move-left_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.delete-range-move-up_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.insert-range-move-down_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.insert-range-move-right_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.insert-row-col_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.move-range_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.move-rows-cols_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.remove-row-col_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.reorder-range_command`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.commands.utils.target-util`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.mutations.insert-row-col_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.mutations.move-range_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.mutations.move-rows-cols_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.mutations.remove-row-col_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.mutations.remove-sheet_mutation`
- `packages.sheets.src.services.ref-range.util` -> `packages.sheets.src.commands.utils.interface`
- `packages.thread-comment.src.services.thread-comment-api_service` -> `packages.thread-comment.src.commands.commands.comment_command`

### models imports services (20)

- `packages.engine-formula.src.models.external-reference-overlay_model` -> `packages.engine-formula.src.services.formula-reference-data_service`
- `packages.engine-formula.src.models.external-reference-overlay_model` -> `packages.engine-formula.src.services.super-table_service`
- `packages.engine-formula.src.models.formula-data_model` -> `packages.engine-formula.src.services.runtime_service`
- `packages.engine-formula.src.models.formula-data_model` -> `packages.engine-formula.src.services.sheet-row-filtered_service`
- `packages.engine-formula.src.models.host-external-reference_model` -> `packages.engine-formula.src.services.unit-reference-resolver_service`
- `packages.sheets-conditional-formatting.src.models.calculate-unit-v2.highlight-cell-calculate-unit` -> `packages.sheets-conditional-formatting.src.services.conditional-formatting-formula_service`
- `packages.sheets-conditional-formatting.src.models.calculate-unit-v2.utils` -> `packages.sheets-conditional-formatting.src.services.conditional-formatting-formula_service`
- `packages.sheets-conditional-formatting.src.models.conditional-formatting-view-model` -> `packages.sheets-conditional-formatting.src.services.conditional-formatting-formula_service`
- `packages.sheets-data-validation.src.models.sheet-data-validation-model` -> `packages.sheets-data-validation.src.services.dv-cache_service`
- `packages.sheets-data-validation.src.models.sheet-data-validation-model` -> `packages.sheets-data-validation.src.services.dv-custom-formula_service`
- `packages.sheets-data-validation.src.models.sheet-data-validation-model` -> `packages.sheets-data-validation.src.services.dv-formula_service`
- `packages.sheets-filter-ui.src.models.utils` -> `packages.sheets-filter-ui.src.services.sheets-filter-panel_service`
- `packages.sheets.src.models.range-protection-render_model` -> `packages.sheets.src.services.permission.range-permission.util`
- `packages.sheets.src.models.range-protection_cache` -> `packages.sheets.src.services.permission.permission-point`
- `packages.sheets.src.models.range-protection_cache` -> `packages.sheets.src.services.permission.permission-point.range.delete-protection`
- `packages.sheets.src.models.range-protection_cache` -> `packages.sheets.src.services.permission.permission-point.range.manage-collaborator`
- `packages.sheets.src.models.range-protection_cache` -> `packages.sheets.src.services.permission.range-permission.util`
- `packages.sheets.src.models.range-theme-model` -> `packages.sheets.src.services.sheet-interceptor.interceptor-const`
- `packages.sheets.src.models.range-theme-model` -> `packages.sheets.src.services.sheet-interceptor.sheet-interceptor_service`
- `packages.thread-comment.src.models.thread-comment_model` -> `packages.thread-comment.src.services.tc-datasource_service`

### common imports services (6)

- `packages.sheets-drawing.src.common.rotate-enabled` -> `packages.sheets-drawing.src.services.sheet-drawing_service`
- `packages.thread-comment.src.common.tc-resource` -> `packages.thread-comment.src.services.tc-datasource_service`
- `packages.thread-comment.src.common.tc-resource` -> `packages.thread-comment.src.services.thread-comment-api_service`
- `packages.ui.src.common.menu-merge-configs` -> `packages.ui.src.services.menu.menu`
- `packages.ui.src.common.object-permission-menu` -> `packages.ui.src.services.menu.menu`
- `packages.ui.src.common.object-permission-menu` -> `packages.ui.src.services.workbench.workbench_service`

### models imports commands (2)

- `packages.docs-find-replace.src.models.docs-find_model` -> `packages.docs-find-replace.src.commands.commands.docs-replace_command`
- `packages.thread-comment.src.models.thread-comment_model` -> `packages.thread-comment.src.commands.mutations.comment_mutation`

### common imports models (1)

- `packages.thread-comment.src.common.tc-resource` -> `packages.thread-comment.src.models.thread-comment_model`

