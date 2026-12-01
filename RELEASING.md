# Releasing

Releases go to PyPI from GitHub Actions with Trusted Publishing (`.github/workflows/publish.yml`). There is no stored token. The workflow runs only when a GitHub release is published, checks that the tag is `v` plus the version in `pyproject.toml`, builds the sdist and wheel, runs `twine check`, and uploads.

## One-time setup (owner)

1. On PyPI, signed in as the account that will own the project, open Account settings > Publishing > "Add a new pending publisher" and enter:
   - PyPI project name: `code-strata`
   - Owner: `rivusglobal`
   - Repository name: `code-strata`
   - Workflow name: `publish.yml`
   - Environment name: `pypi`
2. On GitHub, Settings > Environments > New environment, name it `pypi`. Optionally add yourself as a required reviewer so every upload waits for an approval.

The pending publisher turns into a normal one on the first successful upload.

## Each release

1. Bump `version` in `pyproject.toml`, `code_strata/__init__.py` and `.claude-plugin/plugin.json`, and move the CHANGELOG "Unreleased" entries under the new version with the date. Merge that to `main`.
2. Check locally: `python -m build && twine check --strict dist/*`, then install the wheel in a fresh venv and run `code-strata build examples/sample --out /tmp/s.html`.
3. On GitHub, Releases > Draft a new release, create the tag `vX.Y.Z` on `main`, paste the notes and publish. Publishing starts the `publish` workflow; approve it under the `pypi` environment if you set a reviewer.
4. Check https://pypi.org/project/code-strata/ and `pipx run code-strata --help`.
5. After the first upload, change the README line that says code-strata is not on PyPI to `pipx install code-strata`.
