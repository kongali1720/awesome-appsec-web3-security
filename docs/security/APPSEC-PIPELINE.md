# AppSec v1.3.0 — Advanced Supply Chain Security

## Overview

AppSec v1.3.0 extends the existing automated security pipeline
with filesystem security analysis and license intelligence.

## Security Controls

| Control | Tool | Purpose |
|---|---|---|
| Secret Detection | Gitleaks | Detect exposed credentials and secrets |
| Workflow Audit | Zizmor | Analyze GitHub Actions security risks |
| Dependency Scanning | OSV-Scanner | Match dependencies against OSV advisories |
| Pull Request Review | Dependency Review | Inspect dependency changes for vulnerabilities |
| SBOM | Syft | Generate SPDX JSON software inventory |
| Supply Chain Assessment | OpenSSF Scorecard | Evaluate repository security practices |
| Dependency Updates | Dependabot | Propose GitHub Actions and Python dependency updates |
| Filesystem Security | Trivy | Scan vulnerabilities, misconfigurations, secrets, and licenses |
| License Intelligence | ScanCode Toolkit | Identify licenses, copyrights, and package metadata |

## Execution

- OSV-Scanner runs on pushes, pull requests, scheduled scans, and manual dispatch.
- Dependency Review runs on pull requests targeting `main`.
- SBOM generation runs on pushes to `main`, weekly schedules, and manual dispatch.
- Trivy runs on pushes, pull requests, weekly schedules, and manual dispatch.
- ScanCode runs on pushes, pull requests, weekly schedules, and manual dispatch.
- Dependabot checks GitHub Actions and Python dependencies weekly.

## Security Reports

Trivy generates:

`trivy-results.json`

ScanCode generates:

`scancode-report.json`

Both reports are uploaded as GitHub Actions artifacts
with a 30-day retention period.

## License Review

ScanCode identifies license expressions, copyright statements,
and package metadata in repository files.

Automated license identification is not legal advice.
Detected license information must be reviewed by a qualified person
before making legal or distribution decisions.

## Dependency Coverage

OSV-Scanner analyzes supported dependency manifests and lockfiles.
Dependency Review evaluates dependency changes represented in pull requests.

The root `requirements.txt` declares ScanCode Toolkit
as a security tooling dependency, not an application runtime dependency.

An SBOM is an inventory of detected components. It is not proof
that every possible dependency or vulnerability has been identified.

## Container Coverage

This repository currently uses filesystem scanning.
Container image scanning is not configured because this repository
does not currently define a container image build target.

## Security Reporting

See the repository root `SECURITY.md` for vulnerability reporting guidance.
