# Contributing

- Python 3.11+, standard library only. Do not add a runtime dependency.
- `python -m unittest discover -s tests` must pass. The golden test pins the counts of
  `examples/sample`; if you change the sample or a scanner, update the numbers on purpose.
- A new scanner is one file in `code_strata/scanners/` returning the neutral shape
  (`{module: {repo, imports[]}}`) plus external and unresolved counts, registered in `get()`.
- Sample repo: edit `examples/generate_sample.py`, run it, and update the golden numbers in the test.
- Page changes: edit `code_strata/templates/page.html` (the one page template) and, for the gallery and the SEO tags, `tools/build_site.py`
  with its facts in `docs/site.json`. Run `python3 tools/build_site.py` to rebuild every page under `docs/` and each `examples/<project>/strata.html`
  from the committed graphs, then `node tools/check_pages.mjs` (needs Chrome: opens the gallery, the sample, a CLI-built page and all 18 pages at 1280, 1440, 1920 and 390 px, and
  fails on a console error, horizontal scroll, a wrong count, a figure below the first screen, a first screen that hides the next section or a broken filter, list, figure zoom or full screen). `node tools/check_zoom.mjs` checks the figure's zoom math. `node tools/shots.mjs` writes the README images, the gallery figures (`docs/img/fig/`), each
  `examples/<project>/figure.png` and the launch PNGs (needs Chrome, cwebp, pngquant); `node tools/social.mjs` renders the social card.
  Keep README media light: every image under 150 KB. README images use the absolute `https://rivusglobal.github.io/code-strata/img/...` URL: relative paths and raw.githubusercontent.com go through a host that some networks block, and a new file only shows once Pages has deployed it. `tests/test_docs_demo.py` checks both.
- The Pages demo comes from `examples/sample`; the README images come from `examples/posthog` and `examples/pytorch`. `examples/real` and `examples/django` are the
  only places a third-party project appears, as module names and counts only, with its repo and commit cited.
- Releases: see [RELEASING.md](RELEASING.md).
