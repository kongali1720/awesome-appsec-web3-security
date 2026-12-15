# SBOM Integrity Controls

## Purpose

This document describes the SBOM integrity controls introduced
in AppSec v1.4.0, signed artifact provenance introduced in
v1.4.1, and automated consumer verification introduced in v1.4.2.

## Generation

The repository generates an SPDX JSON Software Bill of Materials
using Anchore Syft.

## Validation

The generation workflow validates:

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

The generation workflow requires:

- `id-token: write`
- `attestations: write`

The SBOM remains available as a GitHub Actions artifact
for 30 days. The attestation is stored separately by GitHub.

## Consumer Verification

Consumers can download and extract the SBOM artifact, then verify
its signed provenance using GitHub CLI.

Example:

```bash
gh attestation verify sbom.spdx.json \
  --repo kongali1720/awesome-appsec-web3-security \
  --signer-workflow kongali1720/awesome-appsec-web3-security/.github/workflows/sbom.yml
```

Use GitHub CLI v2.50.0 or newer with access to the repository
attestation data.

A successful verification confirms that the attestation matches
the expected repository and signer workflow identity.

If verification fails, do not treat the SBOM as trusted
until the issue has been investigated.

## Automated Consumer Verification

The repository includes:

`.github/workflows/sbom-consumer-verification.yml`

The workflow listens for completion of `SBOM Generation`
on the `main` branch and proceeds only when the generation
workflow succeeds.

It performs these checks:

1. Downloads the SBOM artifact from the originating workflow run.
2. Confirms that the SBOM and checksum files exist.
3. Verifies the SHA-256 checksum.
4. Verifies the signed SLSA provenance attestation.
5. Confirms the expected repository and signer workflow.
6. Creates a separate modified SBOM copy and confirms that
   attestation verification rejects the modified digest.

The negative test never modifies the original downloaded SBOM.

The consumer verification workflow uses read-only permissions:

- `actions: read`
- `attestations: read`
- `contents: read`

A failure in any required verification step fails the workflow.

## Security Limitations

- A checksum alone does not establish authenticity or provenance.
- An attestation establishes provenance of the SBOM file,
  not the completeness or correctness of its package inventory.
- Provenance does not independently guarantee that source
  dependencies are safe.
- Consumer verification confirms the attested artifact identity
  and provenance, not the safety of every listed dependency.
- SBOM completeness depends on the components and dependency
  data detected by the generator.
- The negative test checks digest binding and rejection of a
  modified artifact; it does not test every possible attack.

## Artifact Retention

The SBOM and checksum are retained as GitHub Actions artifacts
for 30 days.

GitHub artifact attestations are stored separately through
the GitHub attestations service.

## Future Work

- Release artifact provenance
- Dependency lockfile reproducibility
- SBOM policy enforcement
- Automated SBOM quality and completeness assessment
