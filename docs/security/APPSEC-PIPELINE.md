# AppSec v1.2.0 — Security Pipeline

## Overview

This release extends the repository's automated security controls
with dependency vulnerability analysis, software inventory generation,
and dependency update monitoring.

## Security Controls

| Control | Tool | Purpose |
|---|---|---|
| Secret Detection | Gitleaks | Detect exposed credentials and secrets |
| Workflow Audit | Zizmor | Analyze GitHub Actions security risks |
| Dependency Scanning | OSV-Scanner | Match dependencies against OSV advisories |
| Pull Request Review | Dependency Review | Inspect dependency changes for vulnerabilities |
| SBOM | Syft | Generate SPDX JSON software inventory |
| Supply Chain Assessment | OpenSSF Scorecard | Evaluate repository security practices |
| Dependency Updates | Dependabot | Propose GitHub Actions dependency updates |

## Execution

- OSV-Scanner runs on pushes, pull requests, scheduled scans, and manual dispatch.
- Dependency Review runs on pull requests targeting `main`.
- SBOM generation runs on pushes to `main`, weekly schedules, and manual dispatch.
- Dependabot checks GitHub Actions dependencies weekly.

## SBOM Artifact

The SBOM workflow generates:

`sbom.spdx.json`

Format: SPDX JSON.

The generated file is uploaded as a GitHub Actions artifact with
a 30-day retention period.

## Dependency Coverage

OSV-Scanner analyzes supported dependency manifests and lockfiles.
Dependency Review evaluates dependency changes represented in pull requests.

If the repository does not contain supported dependency manifests
or lockfiles, these scanners may have no packages to analyze.

An SBOM is an inventory of detected components. It is not proof
that every possible dependency or vulnerability has been identified.

## Security Reporting

See the repository root `SECURITY.md` for vulnerability reporting guidance.
