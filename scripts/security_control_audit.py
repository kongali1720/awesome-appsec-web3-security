#!/usr/bin/env python3
"""Validate a 28-control security evidence registry and generate reports."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

ALLOWED_STATUSES = {
    "PASS",
    "FAIL",
    "NOT_IMPLEMENTED",
    "NOT_APPLICABLE",
    "NOT_VERIFIED",
}

EXPECTED_CONTROLS = 28


def validate(data):
    errors = []
    controls = data.get("controls")

    if not isinstance(controls, list):
        return ["'controls' must be a list"]

    if len(controls) != EXPECTED_CONTROLS:
        errors.append(
            f"Expected exactly {EXPECTED_CONTROLS} controls; found {len(controls)}"
        )

    seen = set()

    for index, control in enumerate(controls):
        prefix = f"controls[{index}]"

        if not isinstance(control, dict):
            errors.append(f"{prefix} must be an object")
            continue

        control_id = control.get("id")
        if not isinstance(control_id, str) or not control_id.strip():
            errors.append(f"{prefix}.id is required")
        elif control_id in seen:
            errors.append(f"Duplicate control id: {control_id}")
        else:
            seen.add(control_id)

        status = control.get("status")
        if status not in ALLOWED_STATUSES:
            errors.append(f"{prefix}: invalid status {status!r}")
            continue

        evidence = control.get("evidence", [])
        if not isinstance(evidence, list):
            errors.append(f"{prefix}.evidence must be a list")
            evidence = []

        if status == "PASS":
            if not evidence:
                errors.append(f"{prefix}: PASS requires evidence")
            if not control.get("verified_by"):
                errors.append(f"{prefix}: PASS requires verified_by")
            if not control.get("verified_at"):
                errors.append(f"{prefix}: PASS requires verified_at")

        if status == "NOT_APPLICABLE" and not control.get("rationale"):
            errors.append(f"{prefix}: NOT_APPLICABLE requires rationale")

    return errors


def generate_markdown(data):
    lines = [
        "# Security Control Evidence Assessment",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "> This report validates evidence metadata. It does not independently",
        "> prove that a security control is effective or that a system is secure.",
        "",
        "| ID | Domain | Control | Status | Evidence count |",
        "|---|---|---|---|---:|",
    ]

    for item in data["controls"]:
        lines.append(
            f"| {item.get('id', '')} | {item.get('domain', '')} | "
            f"{item.get('title', '')} | {item.get('status', '')} | "
            f"{len(item.get('evidence', []))} |"
        )

    lines.extend(["", "## Status summary", ""])

    for status in sorted(ALLOWED_STATUSES):
        count = sum(
            item.get("status") == status for item in data["controls"]
        )
        lines.append(f"- {status}: {count}")

    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        default="reports/security/control-evidence.json",
    )
    parser.add_argument(
        "--output-dir",
        default="reports/security",
    )
    args = parser.parse_args()

    source = Path(args.input)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    data = json.loads(source.read_text(encoding="utf-8"))
    errors = validate(data)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)

    report = {
        "assessment_id": data.get("assessment_id", "UNSPECIFIED"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "control_count": len(data["controls"]),
        "status_counts": {
            status: sum(
                item["status"] == status for item in data["controls"]
            )
            for status in sorted(ALLOWED_STATUSES)
        },
        "validation": "VALID",
        "limitations": [
            "Evidence metadata validation is not independent security verification."
        ],
    }

    (output_dir / "assessment-report.json").write_text(
        json.dumps(report, indent=2) + "\n",
        encoding="utf-8",
    )
    (output_dir / "assessment-report.md").write_text(
        generate_markdown(data),
        encoding="utf-8",
    )

    print("Assessment registry: VALID")
    print(f"Controls: {len(data['controls'])}")
    print(f"Reports: {output_dir}")


if __name__ == "__main__":
    main()
