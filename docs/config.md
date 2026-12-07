# layers.json

One file per repo, at the repo root (or pass `--config`).

```json
{
  "name": "My Project",
  "language": "python",
  "roots": ["."],
  "bands": [
    {"name": "interface", "color": "#FFAD66"},
    {"name": "domain",    "color": "#55A6FF"}
  ],
  "allow": {"interface": ["domain"], "domain": []},
  "place": [
    {"prefix": "app.web",    "band": "interface"},
    {"prefix": "app.models", "band": "domain"},
    {"prefix": "*",          "band": "domain"}
  ],
  "component_depth": 2,
  "fold_below": 4,
  "exclude": ["tests", "node_modules"],
  "aliases": {"@/": "src/"}
}
```

| key | meaning |
|---|---|
| `bands` | Top to bottom. `color` is `#rrggbb`; names use letters, digits, space, `_ . -`. |
| `allow` | For each band, the bands it may import. Same-band imports are always allowed. Missing key = imports nothing else. |
| `place` | `prefix` matches a dotted module name exactly or as a parent (`app.web` matches `app.web.x`, not `app.webx`). First match wins. `*` matches everything (use last). |
| `component_depth` | A box in the diagram is the first N dotted parts of a module. |
| `fold_below` | A component with fewer modules than this in a band folds into `~small <root>`. |
| `exclude` | Folder/file names or globs skipped by the scanner (default: tests, vendored and build dirs). Replaces the default list. |
| `rule`, `source` | Optional. The project's own words about the layering, and the URL of the file that says it; the page quotes them first, with the commit. |
| `map` | Optional. `true` draws a map instead of a check: the bands are the parts of the repo, `allow` is not read, nothing counts as a break, and the page shows the imports between parts in a neutral colour. |
| `roots` | Source roots, relative to the repo; module names are relative to each root (`["src"]` for a src layout). |
| `language` | `python`, `js` or `go`; auto-detected from `go.mod` / `package.json` when omitted. |
| `aliases` | JS/TS import prefixes mapped to folders (added to the `paths` read from the root tsconfig.json; these win on a clash). |

Module names: Python dotted path; JS/TS file path without extension, slashes as dots
(`src/ui/app.ts` is `src.ui.app`; `index` files take the folder name); Go import path minus the
main module path, slashes as dots.
