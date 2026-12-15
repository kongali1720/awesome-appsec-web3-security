# Security Policy

## Automated Security Checks

This repository uses automated security checks, including:

- Gitleaks secret detection.
- Zizmor GitHub Actions workflow auditing.
- OSV dependency vulnerability scanning.
- Dependency review for pull requests.
- SPDX SBOM generation with Syft.
- OpenSSF Scorecard.
- Trivy filesystem vulnerability and misconfiguration scanning.
- Trivy secret and license detection.
- ScanCode license, copyright, and package analysis.

## Security Coverage

Automated security checks improve security visibility
and help reduce software supply-chain risks.

They do not guarantee that the repository is free from vulnerabilities.

Dependency scanning coverage depends on supported manifests
and lockfiles. SBOM output reflects components detected
by its generator.

License detection is an automated identification process.
Detected licenses and copyright statements require human review
before legal or distribution decisions are made.

Trivy filesystem scanning does not replace container image scanning.
A separate image workflow is required when container images exist.

## Reporting a Vulnerability

If you discover a security vulnerability, please report it
responsibly to the repository maintainers.

Do not disclose sensitive vulnerability details publicly
before coordinating responsible disclosure.
