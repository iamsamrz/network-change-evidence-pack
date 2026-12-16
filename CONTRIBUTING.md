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
