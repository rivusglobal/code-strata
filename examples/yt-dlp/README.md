# yt-dlp: how its parts import each other

A command-line audio and video downloader. A map of [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) at commit [`8a9aca7`](https://github.com/yt-dlp/yt-dlp/commit/8a9aca7067428e6f51179854f51da86d2c8dfab9). It is not a check: no rule is applied and nothing is marked right or wrong.
yt-dlp is licensed Unlicense; nothing of its source is copied here, only module names and the import graph between them.

**[Open the map](https://rivusglobal.github.io/code-strata/demo/yt-dlp/index.html)**: 1,447 import lines between parts, 1,042 modules.

The parts are the folders of yt_dlp/: `extractor`, `downloader`, `networking`, `postprocessor`, `utils`, `compat`, `__pyinstaller`, `dependencies`, `top-level files`.

`modules.json` here keeps only the imports that go from one part to another. Rebuild the page without a checkout:
`python3 -m code_strata build . --config examples/yt-dlp/layers.json --modules examples/yt-dlp/modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- 3 imports did not resolve: a generated or vendored module.
