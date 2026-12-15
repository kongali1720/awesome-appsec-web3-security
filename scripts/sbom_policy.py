#!/usr/bin/env python3

import argparse
import json
import re
import sys
from pathlib import Path


LICENSE_TOKEN = re.compile(r"[A-Za-z0-9.+-]+")


def load_json(path):
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def evaluate(sbom, policy):
    errors = []
    warnings = []

    if not isinstance(sbom, dict):
        return ["SBOM root must be a JSON object."], warnings

    packages = sbom.get("packages")

    if not isinstance(packages, list):
        return ["SPDX packages must be a list."], warnings

    minimum = int(policy.get("minimum_package_count", 0))
    if len(packages) < minimum:
        errors.append(
            f"Package count {len(packages)} is below policy minimum {minimum}."
        )

    blocked = set(policy.get("blocked_license_ids", []))
    seen_ids = set()
    seen_purls = {}
    unknown_licenses = 0

    for index, package in enumerate(packages):
        prefix = f"Package[{index}]"

        if not isinstance(package, dict):
            errors.append(f"{prefix}: package entry must be an object.")
            continue

        name = package.get("name")
        spdx_id = package.get("SPDXID")

        if not isinstance(name, str) or not name.strip():
            errors.append(f"{prefix}: missing package name.")

        if not isinstance(spdx_id, str) or not spdx_id.strip():
            errors.append(f"{prefix}: missing SPDXID.")
        elif spdx_id in seen_ids:
            errors.append(f"{prefix}: duplicate SPDXID {spdx_id}.")
        else:
            seen_ids.add(spdx_id)

        external_refs = package.get("externalRefs", [])
        package_purls = []

        if isinstance(external_refs, list):
            for ref in external_refs:
                if not isinstance(ref, dict):
                    continue

                locator = ref.get("referenceLocator")
                ref_type = ref.get("referenceType")

                if (
                    ref_type == "purl"
                    or (
                        isinstance(locator, str)
                        and locator.startswith("pkg:")
                    )
                ):
                    if isinstance(locator, str) and locator.startswith("pkg:"):
                        package_purls.append(locator)

        if policy.get("require_package_purl", False) and not package_purls:
            errors.append(f"{prefix}: Package URL is required but missing.")

        for purl in package_purls:
            identity = (
                (name.strip().casefold() if isinstance(name, str) else None),
                (
                    package.get("versionInfo").strip()
                    if isinstance(package.get("versionInfo"), str)
                    else None
                ),
            )

            previous = seen_purls.get(purl)

            if previous is None:
                seen_purls[purl] = identity
            elif previous == identity:
                warnings.append(
                    f"{prefix}: repeated Package URL with consistent "
                    f"package identity: {purl}."
                )
            else:
                errors.append(
                    f"{prefix}: conflicting package identity for "
                    f"Package URL {purl}: {previous!r} vs {identity!r}."
                )

        license_values = [
            package.get("licenseDeclared"),
            package.get("licenseConcluded"),
        ]

        known_values = [
            value for value in license_values
            if isinstance(value, str)
            and value.strip()
            and value not in ("NOASSERTION", "NONE")
        ]

        if not known_values:
            unknown_licenses += 1
            continue

        for expression in known_values:
            tokens = set(LICENSE_TOKEN.findall(expression))
            violations = sorted(tokens.intersection(blocked))

            if violations:
                errors.append(
                    f"{prefix}: blocked license identifier(s): "
                    + ", ".join(violations)
                )

    if unknown_licenses:
        message = (
            f"{unknown_licenses} package(s) have no asserted license metadata."
        )
        if policy.get("fail_on_unknown_license", False):
            errors.append(message)
        else:
            warnings.append(message)

    return errors, warnings


def main():
    parser = argparse.ArgumentParser(
        description="Validate SPDX SBOM against repository policy."
    )
    parser.add_argument("--sbom", required=True)
    parser.add_argument("--policy", required=True)
    args = parser.parse_args()

    try:
        sbom = load_json(args.sbom)
        policy = load_json(args.policy)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"POLICY ERROR: {exc}", file=sys.stderr)
        return 2

    if not isinstance(policy, dict):
        print("POLICY ERROR: policy root must be a JSON object.")
        return 2

    errors, warnings = evaluate(sbom, policy)

    print("===== SBOM POLICY REPORT =====")
    print(f"Policy version: {policy.get('policy_version', 'unspecified')}")
    print(f"Packages evaluated: {len(sbom.get('packages', []))}")

    for warning in warnings:
        print(f"WARNING: {warning}")

    for error in errors:
        print(f"POLICY VIOLATION: {error}")

    if errors:
        print(f"SBOM POLICY: FAIL ({len(errors)} violation(s))")
        return 1

    print("SBOM POLICY: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
