import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "scripts" / "sbom_quality.py"


def package(name, spdx_id, purl=None, version="1.0", license_id="MIT"):
    refs = []

    if purl:
        refs.append({
            "referenceCategory": "PACKAGE-MANAGER",
            "referenceType": "purl",
            "referenceLocator": purl
        })

    return {
        "name": name,
        "SPDXID": spdx_id,
        "versionInfo": version,
        "supplier": "Organization: Example",
        "licenseDeclared": license_id,
        "licenseConcluded": license_id,
        "externalRefs": refs
    }


class SBOMQualityTests(unittest.TestCase):

    def run_report(self, sbom, policy=None):
        if policy is None:
            policy = {
                "policy_version": "1.0",
                "minimum_package_count": 1,
                "fail_on_threshold_breach": False
            }

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            sbom_path = root / "sbom.json"
            policy_path = root / "policy.json"
            json_out = root / "report.json"
            md_out = root / "report.md"

            sbom_path.write_text(json.dumps(sbom), encoding="utf-8")
            policy_path.write_text(json.dumps(policy), encoding="utf-8")

            result = subprocess.run(
                [
                    sys.executable, str(ENGINE),
                    "--sbom", str(sbom_path),
                    "--policy", str(policy_path),
                    "--json-out", str(json_out),
                    "--markdown-out", str(md_out)
                ],
                capture_output=True,
                text=True,
                check=False
            )

            report = (
                json.loads(json_out.read_text(encoding="utf-8"))
                if json_out.exists() else None
            )

            markdown = (
                md_out.read_text(encoding="utf-8")
                if md_out.exists() else ""
            )

            return result, report, markdown

    def base_sbom(self, packages, relationships=None):
        return {
            "spdxVersion": "SPDX-2.3",
            "SPDXID": "SPDXRef-DOCUMENT",
            "name": "quality-test",
            "packages": packages,
            "relationships": relationships or []
        }

    def test_metadata_coverage_and_score(self):
        sbom = self.base_sbom([
            package("alpha", "SPDXRef-alpha", "pkg:pypi/alpha@1.0"),
            package("beta", "SPDXRef-beta")
        ])

        result, report, _ = self.run_report(sbom)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(report["metrics"]["package_count"], 2)
        self.assertEqual(report["metrics"]["purl_coverage_percent"], 50.0)
        self.assertEqual(report["quality_score"], 87.5)

    def test_direct_and_transitive_dependency_classification(self):
        packages = [
            package("root", "SPDXRef-root"),
            package("direct", "SPDXRef-direct"),
            package("transitive", "SPDXRef-transitive")
        ]

        relationships = [
            {
                "spdxElementId": "SPDXRef-DOCUMENT",
                "relationshipType": "DESCRIBES",
                "relatedSpdxElement": "SPDXRef-root"
            },
            {
                "spdxElementId": "SPDXRef-root",
                "relationshipType": "DEPENDS_ON",
                "relatedSpdxElement": "SPDXRef-direct"
            },
            {
                "spdxElementId": "SPDXRef-direct",
                "relationshipType": "DEPENDS_ON",
                "relatedSpdxElement": "SPDXRef-transitive"
            }
        ]

        result, report, _ = self.run_report(
            self.base_sbom(packages, relationships)
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        graph = report["dependency_graph"]
        self.assertEqual(graph["status"], "available")
        self.assertEqual(graph["direct_dependencies"], 1)
        self.assertEqual(graph["transitive_dependencies"], 1)

    def test_missing_dependency_relationships_are_not_zero(self):
        sbom = self.base_sbom([
            package("alpha", "SPDXRef-alpha")
        ])

        result, report, _ = self.run_report(sbom)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(
            report["dependency_graph"]["status"],
            "unavailable_or_incomplete"
        )
        self.assertIsNone(
            report["dependency_graph"]["transitive_dependencies"]
        )

    def test_unknown_license_is_counted(self):
        sbom = self.base_sbom([
            package(
                "unknown",
                "SPDXRef-unknown",
                license_id="NOASSERTION"
            )
        ])

        result, report, markdown = self.run_report(sbom)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(report["metrics"]["unknown_license_count"], 1)
        self.assertIn("UNKNOWN", markdown)

    def test_threshold_can_fail_when_explicitly_enabled(self):
        sbom = self.base_sbom([
            package("alpha", "SPDXRef-alpha")
        ])

        policy = {
            "policy_version": "1.0",
            "minimum_package_count": 1,
            "minimum_purl_coverage_percent": 100,
            "fail_on_threshold_breach": True
        }

        result, report, _ = self.run_report(sbom, policy)

        self.assertEqual(result.returncode, 1)
        self.assertTrue(report["policy"]["breaches"])

    def test_empty_package_list_fails(self):
        result, _, _ = self.run_report(self.base_sbom([]))
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
