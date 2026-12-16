# Contributing

Run these commands from the repository root. The CLI supports Python 3.9
and later. Use Python 3.12 to match the coverage job.

## Run the tests

Create a virtual environment and install the project dependencies.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

To check minimum-version compatibility locally, create a separate environment
with Python 3.9, install the same dependencies, and run the same test command.

## Check coverage

With the Python 3.12 environment active, run the suite with the same coverage
version used in CI.

```sh
python -m pip install 'coverage==7.15.4'
python -m coverage erase
python -m coverage run -m unittest discover -s tests -v
python -m coverage combine
python -m coverage report -m
python -m coverage json -o - | python -c 'import json, sys; coverage = json.load(sys.stdin)["totals"]["percent_covered"]; sys.exit(0 if coverage >= 95 else "Coverage is below 95%")'
```

The report lists missing lines and branches. The last command checks the
unrounded total against the same 95% minimum that GitHub Actions uses.

## Merge requirements

Open a pull request against `main` and bring the branch up to date with
`main` before merging. Both jobs in the [CLI tests workflow](.github/workflows/tests.yml)
must pass. Select **Enable auto-merge** while the required checks are pending
to let GitHub merge the pull request once it meets the merge requirements.
GitHub automatically deletes eligible head branches after merging.

- **`test (3.9)`** runs the suite on the minimum supported Python version.
- **`test (3.12)`** runs the suite with branch coverage and fails if total
  coverage falls below 95%. The run's `coverage` artifact contains the JSON
  report when coverage collection succeeds.

## Changelog entries

Add a short bullet under [Unreleased](CHANGELOG.md#unreleased) in the same pull
request as any user-facing change. Describe what users will see, such as a new
CLI option, a validation fix, or a change to the generated checklist. Routine
test refactors and formatting-only edits can skip the changelog.

## Preparing a release

1. Add a version heading directly below **Unreleased**. Use the tag, a link to its
   GitHub release, and the release date in YYYY-MM-DD format. Follow the
   [v1.0.0 entry](CHANGELOG.md#v100--2026-12-16) as a format example.
2. Move the bullets included in the release beneath the new heading. Keep the
   **Unreleased** heading at the top for future changes.
3. Merge the changelog update and tag that commit with the matching version.
   When publishing the GitHub release, use the bullets from the versioned section
   as the release notes and verify the heading link opens the published release.
