# Design directions, step 1

Three static mockups of the same two pages: the PostHog page (580 breaking imports) and the gallery index. Same data, same copy rules, three layouts. Nothing here is wired into the build; `code_strata/templates/` and `docs/index.html` are untouched.

| | Name | Open |
|---|---|---|
| a | Figure: technical paper | [a/posthog.html](a/posthog.html), [a/index.html](a/index.html) |
| b | Report: plain text, read in a pager | [b/posthog.html](b/posthog.html), [b/index.html](b/index.html) |
| c | Editorial: strong grid, one accent | [c/posthog.html](c/posthog.html), [c/index.html](c/index.html) |

Each folder has its own README with the principle and what it rejects. Screenshots at 390 and 1280 px are in `shots/`.

Common to all three: content first (rule with source file and commit, then the count, then the picture, then every breaking import); red only for a break; neutral ink plus the Rivus cyan `#00B8D9` from `docs/img/rivus-logo.svg` as the single accent; no gradients, glow, shadows, pills, cards, emoji or hero numerals; fonts are the two already shipped in `code_strata/fonts` (copied to `fonts/` so Pages can serve them); no JavaScript except the filter box in b; light only for now.

Files: `extract.py` (PostHog figures from `examples/posthog`), `posthog.json` and `gallery.json` (its output and the 18 gallery rows parsed from `docs/index.html`), `gen.py` (writes a, b, c), `shoot.mjs` (screenshots through `tools/cdp.mjs`).

Rebuild: `python3.13 docs/design/extract.py > docs/design/posthog.json && python3 docs/design/gen.py && node docs/design/shoot.mjs`.
