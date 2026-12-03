# Search and AI-answer discovery settings

GitHub settings can't be committed; apply these by hand. Name stays `code-strata`.

## Repository description (312 characters, limit 350)

```
Layered-architecture violation checker for Python, JS/TS and Go. Write your layers in layers.json; it lists every import that breaks a layer rule and draws them on one HTML page. Catches architecture drift in CI (--max-breaks). Also a Claude Code skill for AI coding agents. Static scan, MIT, clone-only for now.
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

- `docs/llms.txt` and `docs/llms-full.txt` (served at the Pages root): summary, clone-only run steps, limits, real-project table with commit links.
- `docs/sitemap.xml`, `docs/robots.txt`.
- Each Pages page: unique title, meta description, canonical, Open Graph and Twitter tags, JSON-LD (`SoftwareApplication` on the gallery, `SoftwareSourceCode` on each demo).
- The demo pages are generated HTML; their head tags were added in place, so rebuilding a page with `build` drops them (the tags are not in `code_strata/templates/`).
