---
name: code-strata
description: Check the architecture of a Python, JS/TS or Go repo while an AI agent changes it. Scans imports against layers the user writes in layers.json, lists every import that breaks a layer rule, explains each and fixes or flags it, and writes one HTML page for the user. Use when asked to check layering, find layer violations, architecture drift, forbidden or circular dependencies, enforce import rules, or review what an agent's changes did to the structure.
---

# code-strata

The code ships with this plugin: nothing to clone or install (Python 3.11+, no dependencies, not on PyPI). `<repo>` is the
user's repo; run the commands from there, as written. `-P` keeps Python from importing modules out of the repo being checked.
If `python3` is older than 3.11, use a newer one such as `python3.12`. If you are reading this file from a checkout of
code-strata and not from the installed plugin, set `PYTHONPATH` to the checkout's root.

Follow these steps in order.

1. **Draft the layers.** `PYTHONPATH="${CLAUDE_PLUGIN_ROOT}" python3 -P -m code_strata init <repo>` writes `<repo>/layers.json` from the top-level folders.
   If the draft puts a large share of modules in `other`, it is too coarse: read which folders import which and propose
   better layers first.
   Show it to the user and confirm band order (top = entry, bottom = foundation) and the allow matrix. Do not build until they agree.
2. **Build.** `PYTHONPATH="${CLAUDE_PLUGIN_ROOT}" python3 -P -m code_strata build <repo> --out strata.html` scans, places and writes the page, and prints the
   `scan:` line, the break count, the worst layer pairs and example imports. A large unresolved count or zero internal
   imports means a weak scan (check `roots`, `language`, `exclude`); fix that before reading breaks.
3. **Read the breaks.** Start with the worst layer pairs. A break is an import line that crosses the rule as written; it is not a bug.
4. **Explain, then fix or flag.** For each break, say in one sentence which import it is and why it crosses the rule.
   Then either fix it (move the code, invert the dependency) or flag it for the user when it needs their decision,
   for example a deliberate exception or a rule that should change. Never fix by editing `layers.json` to allow the pair
   unless the user asks. No blame: describe imports, not people.
5. **Rebuild and compare.** Run `build` again and report the count before and after, and what is still flagged.
6. **Hand over the page.** Tell the user to open `strata.html` (the rule, the count, a figure of the breaks, the layer matrix and every breaking import).

Static scanning misses dependency injection, reflection, string lookups, runtime plugin loading and cross-service calls;
say so in the report. Never claim the layering is "clean" from a count of zero without checking the unresolved count.
This makes breaks visible; do not claim it improves the code or prevents a mess.

Config reference: `${CLAUDE_PLUGIN_ROOT}/docs/config.md`.
