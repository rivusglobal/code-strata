# Contributing

- Python 3.11+, standard library only. Do not add a runtime dependency.
- `python -m unittest discover -s tests` must pass. The golden test pins the counts of
  `examples/sample`; if you change the sample or a scanner, update the numbers on purpose.
- A new scanner is one file in `code_strata/scanners/` returning the neutral shape
  (`{module: {repo, imports[]}}`) plus external and unresolved counts, registered in `get()`.
- Sample repo: edit `examples/generate_sample.py`, run it, and update the golden numbers in the test.
- Page changes: rebuild the demo (`python -m code_strata build examples/sample --out docs/index.html`),
  run `node tools/capture.mjs docs/sample/index.html docs/img` (clicks through the page, fails if a check
  breaks), then `node tools/record.mjs docs/index.html /tmp/frames` and `tools/encode.sh /tmp/frames docs/img`
  for the tour (needs Chrome, ffmpeg, gifski). `tools/media.sh` turns the PNG captures into the 880 px WebP stills the README loads (needs cwebp). Keep README media light: every image and GIF under 150 KB. README images use the absolute `https://rivusglobal.github.io/code-strata/img/...` URL: relative paths and raw.githubusercontent.com go through a host that some networks block, and a new file only shows once Pages has deployed it. `tests/test_docs_demo.py` checks both.
- The Pages demo and the README stills come from `examples/sample`; the README recording comes from `examples/django`. `examples/real` and `examples/django` are the
  only places a third-party project appears, as module names and counts only, with its repo and commit cited.
- The Django recording: `python -m code_strata build <django checkout> --config examples/django/layers.json --out examples/django/strata.html`, then `node tools/record.mjs examples/django/strata.html /tmp/frames 20 tools/story-django.mjs` and `tools/encode.sh /tmp/frames examples/django` (tour.mp4; delete the stray tour.webm). The README GIF is `docs/img/tour-django.gif`: `ffmpeg -i examples/django/tour.mp4 -vf fps=5 f/%04d.png`, then `gifski --fps 5 --width 400 --quality 15 -o docs/img/tour-django.gif f/*.png`.
- The README terminal GIF: `PYTHON=python3.13 tools/try-it.sh` (runs init and build on a copy of `examples/sample`, writes `docs/img/try-it.gif`; needs Chrome, ffmpeg, gifski).
- Releases: see [RELEASING.md](RELEASING.md).
