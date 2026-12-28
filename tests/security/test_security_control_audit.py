import copy
import json
import unittest
from pathlib import Path

from scripts.security_control_audit import validate

REGISTRY = Path("reports/security/control-evidence.json")


class SecurityControlAuditTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_registry_has_exactly_28_controls(self):
        self.assertEqual(len(self.data["controls"]), 28)

    def test_all_initial_controls_are_not_verified(self):
        self.assertTrue(
            all(c["status"] == "NOT_VERIFIED" for c in self.data["controls"])
        )

    def test_initial_registry_is_valid(self):
        self.assertEqual(validate(self.data), [])

    def test_pass_requires_evidence(self):
        data = copy.deepcopy(self.data)
        control = data["controls"][0]
        control["status"] = "PASS"
        control["verified_by"] = "auditor"
        control["verified_at"] = "2026-12-28T00:00:00Z"

        errors = validate(data)
        self.assertTrue(any("PASS requires evidence" in e for e in errors))

    def test_not_applicable_requires_rationale(self):
        data = copy.deepcopy(self.data)
        data["controls"][0]["status"] = "NOT_APPLICABLE"

        errors = validate(data)
        self.assertTrue(
            any("NOT_APPLICABLE requires rationale" in e for e in errors)
        )

    def test_invalid_status_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["controls"][0]["status"] = "UNKNOWN"

        errors = validate(data)
        self.assertTrue(any("invalid status" in e for e in errors))

    def test_duplicate_ids_are_rejected(self):
        data = copy.deepcopy(self.data)
        data["controls"][1]["id"] = data["controls"][0]["id"]

        errors = validate(data)
        self.assertTrue(any("Duplicate control id" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
