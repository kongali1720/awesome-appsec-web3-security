# Security Control Evidence Assessment

Version: 1.0.0

## Purpose

This assessment engine maintains a structured evidence registry for
28 security controls across API, payment, Web3, and infrastructure domains.

It validates evidence metadata and generates machine-readable and
human-readable assessment reports.

## Scope

| Domain | Controls |
|---|---:|
| API | 5 |
| Payment | 7 |
| Web3 | 8 |
| Infrastructure | 8 |
| **Total** | **28** |

## Assessment statuses

| Status | Meaning |
|---|---|
| PASS | Evidence has been supplied and verification metadata recorded. |
| FAIL | Assessment identified a control failure. |
| NOT_IMPLEMENTED | Control has not been implemented. |
| NOT_APPLICABLE | Control does not apply; rationale is required. |
| NOT_VERIFIED | Evidence has not yet been independently verified. |

## Evidence requirements

A PASS entry requires:

- At least one evidence reference.
- `verified_by` identifying the reviewer.
- `verified_at` recording the verification timestamp.

A NOT_APPLICABLE entry requires a documented rationale.

Evidence references should identify reviewable artifacts, such as:

- Source code paths and line references.
- Test reports and execution logs.
- Configuration files.
- Security scan reports.
- Architecture and operational documents.

Do not store secrets, private keys, passwords, access tokens, or
sensitive personal information in the evidence registry.

## Files

- `scripts/security_control_audit.py`
- `tests/security/test_security_control_audit.py`
- `reports/security/control-evidence.json`
- `reports/security/assessment-report.json`
- `reports/security/assessment-report.md`

## Run locally

```bash
python scripts/security_control_audit.py
python -m unittest discover -s tests/security -p "test_security_control_audit.py" -v
Limitations
This engine validates registry structure and evidence metadata only.

A PASS status is not proof that a security control is effective.
Independent technical testing and reviewer judgment remain necessary.

The initial registry intentionally sets all 28 controls to NOT_VERIFIED.
