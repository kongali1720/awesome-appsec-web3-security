# SBOM Integrity Controls

## Purpose

This document describes the SBOM integrity controls introduced
in AppSec v1.4.0 and the signed artifact provenance enhancement
introduced in AppSec v1.4.1.

## Generation

The repository generates an SPDX JSON Software Bill of Materials
using Anchore Syft.

## Validation

The workflow validates:

- SPDX document version metadata
- Document license declaration
- SPDX document identifier
- Document name and namespace
- Creation metadata
- Package collection structure

Invalid or incomplete SBOM documents fail the workflow.

## SHA-256 Integrity Check

The workflow generates a SHA-256 checksum for:

`sbom.spdx.json`

The checksum is verified before the SBOM and checksum are uploaded
as GitHub Actions artifacts.

A checksum helps detect accidental corruption when compared
against a trusted checksum.

## Signed Artifact Provenance

The workflow uses `actions/attest` to generate a signed SLSA
build provenance attestation for `sbom.spdx.json`.

The attestation is bound to the SBOM file digest and records
GitHub Actions provenance information, including the repository,
workflow identity, commit and triggering event.

The attestation is signed through Sigstore and published
to the GitHub artifact attestations service.

The workflow requires:

- `id-token: write`
- `attestations: write`

The SBOM remains available as a GitHub Actions artifact
for 30 days. The attestation is stored separately by GitHub.

## Consumer Verification

Download and extract the SBOM artifact, then install and
authenticate GitHub CLI if required.

Verify the signed provenance with:

```bash
gh attestation verify sbom.spdx.json \
  -R kongali1720/awesome-appsec-web3-security
```

A successful verification confirms that the attestation
is valid and matches the expected repository identity.

If verification fails, do not treat the SBOM as trusted
until the issue has been investigated.

## Security Limitations

- A checksum alone does not establish authenticity or provenance.
- An attestation establishes provenance of the SBOM file,
  not the completeness or correctness of its package inventory.
- Provenance does not independently guarantee that source
  dependencies are safe.
- Consumers must verify attestations before relying on them.
- SBOM completeness depends on the components and dependency
  data detected by the generator.

## Artifact Retention

The SBOM and checksum are retained as GitHub Actions artifacts
for 30 days.

GitHub artifact attestations are stored separately through
the GitHub attestations service.

## Future Work

- SBOM consumer verification automation
- Release artifact provenance
- Dependency lockfile reproducibility
- SBOM policy enforcement
