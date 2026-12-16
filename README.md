# Network Change Evidence Pack

[![CLI tests](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/iamsamrz/network-change-evidence-pack?label=release)](https://github.com/iamsamrz/network-change-evidence-pack/releases/latest) [![License: MIT](https://img.shields.io/github/license/iamsamrz/network-change-evidence-pack?label=license)](https://github.com/iamsamrz/network-change-evidence-pack/blob/main/LICENSE) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](#quick-start) [![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fiamsamrz%2Fnetwork-change-evidence-pack%2Frefs%2Fheads%2Fcoverage-badge%2Fcoverage-badge.json)](https://github.com/iamsamrz/network-change-evidence-pack/actions/workflows/tests.yml)

Generate a Markdown checklist from a YAML network change plan. Use it to record what to capture before a change, what to verify afterward, and when to roll back.

[Try the live Evidence Pack demo](https://www.samzemeer.com/#evidence-pack-demo) with the fictional switch uplink migration plan.

## Quick start

Requires Python 3.9 or newer. From the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python evidence_pack.py examples/switch-uplink-migration.yml --output uplink-checklist.md
```

Open `uplink-checklist.md` or attach it to the change ticket. Omit `--output` to print the Markdown in your terminal.

The [fictional uplink migration plan](examples/switch-uplink-migration.yml) shows the input format. The [generated checklist](examples/switch-uplink-migration.md) includes before and after checks, evidence to attach, and three rollback criteria.

## Plan format

Provide `change_id`, `title`, and `scope` as text. Add at least one item to both `before_checks` and `after_checks`, each with a `check` and the `evidence` to attach. Set `rollback_criteria` to a list of conditions that trigger rollback. Quote YAML text if it contains syntax such as a colon followed by a space.

The CLI renders the plan offline. Engineers collect the evidence and make the rollback decision.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for released and upcoming changes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for local tests, coverage, and the checks required to merge a pull request.

## License

[MIT](LICENSE)
