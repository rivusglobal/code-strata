# Search and AI-answer discovery settings

GitHub settings can't be committed; apply these by hand. Name stays `code-strata`.

## Repository description (314 characters, limit 350)

```
Vibe code without the spaghetti: a skill that shows where your codebase breaks its own layers. For your AI coding agent: lists layer violations (imports that break the rules in your layers.json) in a Python, JS/TS or Go repo on one HTML page. Also a CLI with --max-breaks for CI. Static scan, MIT, plugin or clone.
```

## Website

`https://rivusglobal.github.io/code-strata/`

## Topics (18)

```
architecture
layered-architecture
architecture-drift
layer-violations
dependency-rules
import-rules
dependency-graph
dependency-analysis
static-analysis
code-quality
python
javascript
typescript
golang
claude-code
claude-code-skill
ai-coding-agent
visualization
```

## What else is in place

- `docs/llms.txt` and `docs/llms-full.txt` (served at the Pages root): summary, plugin install and clone run steps, limits, real-project table with commit links.
- `docs/sitemap.xml`, `docs/robots.txt`.
- Each Pages page: unique title, meta description, canonical, Open Graph and Twitter tags, JSON-LD (`SoftwareApplication` on the gallery, `SoftwareSourceCode` on each demo).
- The demo pages are generated HTML; their head tags were added in place, so rebuilding a page with `build` drops them (the tags are not in `code_strata/templates/`).
