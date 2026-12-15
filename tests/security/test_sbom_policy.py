import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "scripts" / "sbom_policy.py"


def sample_package(name="example", spdx_id="SPDXRef-example",
                   purl="pkg:pypi/example@1.0"):
    return {
        "name": name,
        "SPDXID": spdx_id,
        "licenseDeclared": "MIT",
        "licenseConcluded": "MIT",
        "externalRefs": [
            {
                "referenceCategory": "PACKAGE-MANAGER",
                "referenceType": "purl",
                "referenceLocator": purl
            }
        ]
    }


class SBOMPolicyTests(unittest.TestCase):

    def run_policy(self, packages, policy):
        sbom = {
            "spdxVersion": "SPDX-2.3",
            "dataLicense": "CC0-1.0",
            "SPDXID": "SPDXRef-DOCUMENT",
            "name": "test-sbom",
            "documentNamespace": "https://example.test/sbom",
            "creationInfo": {"creators": ["Tool: unittest"]},
            "packages": packages
        }

        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            sbom_path = temp / "test.spdx.json"
            policy_path = temp / "policy.json"

            sbom_path.write_text(json.dumps(sbom), encoding="utf-8")
            policy_path.write_text(json.dumps(policy), encoding="utf-8")

            return subprocess.run(
                [
                    sys.executable,
                    str(ENGINE),
                    "--sbom", str(sbom_path),
                    "--policy", str(policy_path)
                ],
                capture_output=True,
                text=True,
                check=False
            )

    def test_valid_package_passes(self):
        result = self.run_policy(
            [sample_package()],
            {"blocked_license_ids": []}
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_blocked_license_fails(self):
        result = self.run_policy(
            [sample_package()],
            {"blocked_license_ids": ["MIT"]}
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("blocked license", result.stdout)

    def test_repeated_purl_with_consistent_identity_warns(self):
        result = self.run_policy(
            [
                sample_package("example", "SPDXRef-first"),
                sample_package("example", "SPDXRef-second")
            ],
            {"blocked_license_ids": []}
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("repeated Package URL", result.stdout)
        self.assertIn("SBOM POLICY: PASS", result.stdout)

    def test_conflicting_identity_for_same_purl_fails(self):
        result = self.run_policy(
            [
                sample_package("first", "SPDXRef-first"),
                sample_package("second", "SPDXRef-second")
            ],
            {"blocked_license_ids": []}
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("conflicting package identity", result.stdout)

    def test_missing_purl_fails_when_required(self):
        package = sample_package()
        package["externalRefs"] = []

        result = self.run_policy(
            [package],
            {
                "blocked_license_ids": [],
                "require_package_purl": True
            }
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Package URL is required", result.stdout)


if __name__ == "__main__":
    unittest.main()
