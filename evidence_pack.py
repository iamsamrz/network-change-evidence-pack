"""Generate a Markdown evidence checklist from a network change plan."""

import argparse
import sys
from pathlib import Path

import yaml


CHECK_SECTIONS = (
    ("before_checks", "Before the change"),
    ("after_checks", "After the change"),
)


def required_text(value, label):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{label} must be a nonempty, single-line string")
    return value.strip()


def required_items(plan, key):
    items = plan.get(key)
    if not isinstance(items, list) or not items:
        raise ValueError(f"{key} must be a nonempty list")
    return items


def render_checklist(plan):
    if not isinstance(plan, dict):
        raise ValueError("the plan must be a YAML mapping")

    change_id = required_text(plan.get("change_id"), "change_id")
    title = required_text(plan.get("title"), "title")
    scope = required_text(plan.get("scope"), "scope")
    lines = [f"# {change_id} · {title}", "", f"**Scope:** {scope}"]

    for key, heading in CHECK_SECTIONS:
        lines.extend(["", f"## {heading}", ""])
        for index, item in enumerate(required_items(plan, key), 1):
            label = f"{key}[{index}]"
            if not isinstance(item, dict):
                raise ValueError(f"{label} must contain a check and evidence")
            check = required_text(item.get("check"), f"{label}.check")
            evidence = required_text(item.get("evidence"), f"{label}.evidence")
            lines.extend([f"- [ ] {check}", f"  - Evidence to attach: {evidence}"])

    lines.extend(["", "## Rollback criteria", ""])
    lines.extend(
        f"- {required_text(item, f'rollback_criteria[{index}]')}"
        for index, item in enumerate(required_items(plan, "rollback_criteria"), 1)
    )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="YAML change plan")
    parser.add_argument("-o", "--output", type=Path, help="Write Markdown to a file instead of stdout")
    args = parser.parse_args()

    try:
        if args.output is not None and args.output.resolve() == args.plan.resolve():
            raise ValueError("the Markdown output must use a different path from the YAML plan")
        with args.plan.open(encoding="utf-8") as source:
            markdown = render_checklist(yaml.safe_load(source))
        if args.output is None:
            sys.stdout.write(markdown)
        else:
            args.output.write_text(markdown, encoding="utf-8")
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"evidence_pack: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
