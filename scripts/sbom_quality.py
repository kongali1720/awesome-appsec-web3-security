#!/usr/bin/env python3

import argparse
import json
import sys
from collections import Counter, deque
from pathlib import Path


UNKNOWN = {"", "NOASSERTION", "NONE"}


def valid_value(value):
    return isinstance(value, str) and value.strip() not in UNKNOWN


def package_purls(package):
    result = set()
    refs = package.get("externalRefs", [])

    if not isinstance(refs, list):
        return result

    for ref in refs:
        if not isinstance(ref, dict):
            continue

        locator = ref.get("referenceLocator")
        if (
            isinstance(locator, str)
            and locator.startswith("pkg:")
        ):
            result.add(locator)

    return result


def dependency_analysis(sbom, package_ids):
    document_id = sbom.get("SPDXID")
    relationships = sbom.get("relationships", [])

    if not isinstance(relationships, list):
        relationships = []

    roots = set()
    graph = {}
    edge_count = 0

    for relation in relationships:
        if not isinstance(relation, dict):
            continue

        source = relation.get("spdxElementId")
        target = relation.get("relatedSpdxElement")
        kind = relation.get("relationshipType")

        if (
            source == document_id
            and kind == "DESCRIBES"
            and target in package_ids
        ):
            roots.add(target)

        if (
            kind == "DEPENDS_ON"
            and source in package_ids
            and target in package_ids
        ):
            graph.setdefault(source, set()).add(target)
            edge_count += 1

    if not relationships or not graph or not roots:
        return {
            "status": "unavailable_or_incomplete",
            "root_packages": len(roots),
            "dependency_edges": edge_count,
            "direct_dependencies": None,
            "transitive_dependencies": None,
            "unreachable_packages": None,
            "note": (
                "SPDX package dependency relationships or document roots "
                "were not sufficient to classify dependency depth."
            )
        }

    distances = {}
    queue = deque()

    for root in roots:
        queue.append((root, 0))

    while queue:
        current, depth = queue.popleft()

        for child in graph.get(current, set()):
            next_depth = depth + 1

            if child not in distances or next_depth < distances[child]:
                distances[child] = next_depth
                queue.append((child, next_depth))

    direct = {
        package_id for package_id, depth in distances.items()
        if depth == 1
    }

    transitive = {
        package_id for package_id, depth in distances.items()
        if depth >= 2
    }

    reachable = set(roots) | set(distances)
    unreachable = package_ids - reachable

    return {
        "status": "available",
        "root_packages": len(roots),
        "dependency_edges": edge_count,
        "direct_dependencies": len(direct),
        "transitive_dependencies": len(transitive),
        "unreachable_packages": len(unreachable),
        "note": (
            "Classification is based only on SPDX DESCRIBES and "
            "DEPENDS_ON relationships present in this document."
        )
    }


def evaluate(sbom, policy):
    if not isinstance(sbom, dict):
        raise ValueError("SBOM root must be a JSON object.")

    packages = sbom.get("packages")
    if not isinstance(packages, list):
        raise ValueError("SPDX packages must be a list.")

    valid_packages = [
        package for package in packages
        if isinstance(package, dict)
    ]

    total = len(valid_packages)

    if total == 0:
        raise ValueError("SBOM contains no valid package objects.")

    package_ids = {
        package["SPDXID"]
        for package in valid_packages
        if isinstance(package.get("SPDXID"), str)
    }

    purl_count = sum(bool(package_purls(p)) for p in valid_packages)
    version_count = sum(
        valid_value(p.get("versionInfo")) for p in valid_packages
    )
    supplier_count = sum(
        valid_value(p.get("supplier")) for p in valid_packages
    )
    license_count = sum(
        valid_value(p.get("licenseDeclared"))
        or valid_value(p.get("licenseConcluded"))
        for p in valid_packages
    )

    def percentage(count):
        return round((count / total) * 100, 2) if total else 0.0

    license_distribution = Counter()

    for package in valid_packages:
        declared = package.get("licenseDeclared")
        concluded = package.get("licenseConcluded")

        if valid_value(declared):
            license_distribution[declared.strip()] += 1
        elif valid_value(concluded):
            license_distribution[concluded.strip()] += 1
        else:
            license_distribution["UNKNOWN"] += 1

    purl_values = [
        purl
        for package in valid_packages
        for purl in package_purls(package)
    ]

    unique_purls = set(purl_values)

    metrics = {
        "package_count": total,
        "packages_with_purl": purl_count,
        "purl_coverage_percent": percentage(purl_count),
        "unique_purl_count": len(unique_purls),
        "packages_with_version": version_count,
        "version_coverage_percent": percentage(version_count),
        "packages_with_license": license_count,
        "license_coverage_percent": percentage(license_count),
        "packages_with_supplier": supplier_count,
        "supplier_coverage_percent": percentage(supplier_count),
        "unknown_license_count": license_distribution["UNKNOWN"],
        "license_distribution": dict(
            sorted(license_distribution.items())
        )
    }

    coverage_keys = [
        "purl_coverage_percent",
        "version_coverage_percent",
        "license_coverage_percent",
        "supplier_coverage_percent"
    ]

    score = round(
        sum(metrics[key] for key in coverage_keys) / len(coverage_keys),
        2
    )

    dependency = dependency_analysis(sbom, package_ids)

    thresholds = {
        "package_count": int(policy.get("minimum_package_count", 0)),
        "purl_coverage_percent": float(
            policy.get("minimum_purl_coverage_percent", 0)
        ),
        "version_coverage_percent": float(
            policy.get("minimum_version_coverage_percent", 0)
        ),
        "license_coverage_percent": float(
            policy.get("minimum_license_coverage_percent", 0)
        ),
        "supplier_coverage_percent": float(
            policy.get("minimum_supplier_coverage_percent", 0)
        )
    }

    breaches = []

    if total < thresholds["package_count"]:
        breaches.append(
            f"Package count {total} is below "
            f"{thresholds['package_count']}."
        )

    for key in coverage_keys:
        if metrics[key] < thresholds[key]:
            breaches.append(
                f"{key} {metrics[key]} is below threshold "
                f"{thresholds[key]}."
            )

    return {
        "report_version": "1.0",
        "sbom_name": sbom.get("name", "unknown"),
        "spdx_version": sbom.get("spdxVersion", "unknown"),
        "quality_score": score,
        "score_method": (
            "Arithmetic mean of PURL, version, license, and supplier "
            "coverage percentages. This is a metadata completeness "
            "indicator, not a security rating."
        ),
        "metrics": metrics,
        "dependency_graph": dependency,
        "policy": {
            "policy_version": policy.get("policy_version", "unspecified"),
            "thresholds": thresholds,
            "breaches": breaches,
            "fail_on_threshold_breach": bool(
                policy.get("fail_on_threshold_breach", False)
            )
        }
    }


def render_markdown(report):
    metrics = report["metrics"]
    dependency = report["dependency_graph"]
    policy = report["policy"]

    lines = [
        "# SBOM Quality & Supply Chain Intelligence",
        "",
        f"**SBOM:** `{report['sbom_name']}`",
        f"**SPDX:** `{report['spdx_version']}`",
        f"**Report version:** `{report['report_version']}`",
        "",
        "## Quality Scorecard",
        "",
        f"**Metadata completeness score: {report['quality_score']} / 100**",
        "",
        report["score_method"],
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Packages | {metrics['package_count']} |",
        f"| PURL coverage | {metrics['purl_coverage_percent']}% |",
        f"| Unique PURLs | {metrics['unique_purl_count']} |",
        f"| Version coverage | {metrics['version_coverage_percent']}% |",
        f"| License coverage | {metrics['license_coverage_percent']}% |",
        f"| Supplier coverage | {metrics['supplier_coverage_percent']}% |",
        f"| Unknown license metadata | {metrics['unknown_license_count']} |",
        "",
        "## License Distribution",
        "",
        "| License metadata | Packages |",
        "|---|---:|"
    ]

    for license_name, count in metrics["license_distribution"].items():
        lines.append(f"| `{license_name}` | {count} |")

    lines.extend([
        "",
        "## Dependency Graph",
        "",
        f"- Status: `{dependency['status']}`",
        f"- Root packages: {dependency['root_packages']}",
        f"- Dependency edges: {dependency['dependency_edges']}",
        f"- Direct dependencies: {dependency['direct_dependencies']}",
        f"- Transitive dependencies: {dependency['transitive_dependencies']}",
        f"- Unreachable packages: {dependency['unreachable_packages']}",
        "",
        dependency["note"],
        "",
        "## Quality Policy",
        "",
        f"- Policy version: `{policy['policy_version']}`",
        f"- Threshold enforcement: `{policy['fail_on_threshold_breach']}`",
        ""
    ])

    if policy["breaches"]:
        lines.append("### Threshold findings")
        lines.extend(f"- {item}" for item in policy["breaches"])
    else:
        lines.append("No configured quality threshold breaches.")

    lines.extend([
        "",
        "## Interpretation",
        "",
        "- The score measures metadata completeness, not vulnerability risk.",
        "- Unknown license metadata is not evidence of a prohibited license.",
        "- Direct and transitive dependency counts require usable SPDX relationships.",
        "- Missing dependency relationships are reported as unavailable, not zero.",
        "- SBOM completeness depends on the generator and detected source inputs.",
        ""
    ])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Generate SBOM metadata quality and dependency intelligence."
    )
    parser.add_argument("--sbom", required=True)
    parser.add_argument("--policy", required=True)
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--markdown-out", required=True)
    args = parser.parse_args()

    try:
        with Path(args.sbom).open(encoding="utf-8") as handle:
            sbom = json.load(handle)

        with Path(args.policy).open(encoding="utf-8") as handle:
            policy = json.load(handle)

        if not isinstance(policy, dict):
            raise ValueError("Quality policy root must be a JSON object.")

        report = evaluate(sbom, policy)

        json_path = Path(args.json_out)
        markdown_path = Path(args.markdown_out)

        json_path.parent.mkdir(parents=True, exist_ok=True)
        markdown_path.parent.mkdir(parents=True, exist_ok=True)

        json_path.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n",
            encoding="utf-8"
        )

        markdown_path.write_text(
            render_markdown(report),
            encoding="utf-8"
        )

        print("===== SBOM QUALITY SCORECARD =====")
        print(f"Packages: {report['metrics']['package_count']}")
        print(f"Metadata score: {report['quality_score']}/100")
        print(
            "PURL coverage: "
            f"{report['metrics']['purl_coverage_percent']}%"
        )
        print(
            "License coverage: "
            f"{report['metrics']['license_coverage_percent']}%"
        )
        print(
            "Dependency graph: "
            f"{report['dependency_graph']['status']}"
        )

        for breach in report["policy"]["breaches"]:
            print(f"QUALITY WARNING: {breach}")

        print(f"JSON report: {json_path}")
        print(f"Markdown report: {markdown_path}")

        if (
            report["policy"]["breaches"]
            and report["policy"]["fail_on_threshold_breach"]
        ):
            print("SBOM QUALITY: FAIL")
            return 1

        print("SBOM QUALITY: PASS")
        return 0

    except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
        print(f"SBOM QUALITY ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
