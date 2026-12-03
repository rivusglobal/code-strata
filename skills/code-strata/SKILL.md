---
name: code-strata
description: Find layer violations and architecture drift in a Python, JS/TS or Go repo. Checks import and dependency rules against layers the user writes in layers.json, lists every import that breaks them, and writes one HTML page. Use when asked to check layering, enforce import rules, find forbidden or circular dependencies between layers or packages, map imports to a target architecture, or visualise module dependencies.
---

# code-strata

Run from a checkout of code-strata (Python 3.11+, no dependencies):

1. `python -m code_strata init <repo>` drafts `<repo>/layers.json` from the top-level folders.
   Read it with the user: confirm band order (top = entry, bottom = foundation) and the allow matrix.
2. `python -m code_strata build <repo> --out strata.html` scans, places and writes the page.
   Read the `scan:` line: a large unresolved count or zero internal imports means a weak scan
   (check `roots`, `language`, `exclude`).
3. Report the break count and the worst band pairs. Static scanning misses dependency injection,
   reflection, runtime plugin loading and cross-service calls; say so.

Config reference: `docs/config.md`. Never claim the layering is "clean" from a count of zero without
checking the unresolved count.
