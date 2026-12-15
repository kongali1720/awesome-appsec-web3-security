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

Consumer verification runs as a separate job in the
`SBOM Generation` workflow after the `generate-sbom` job
completes successfully.

The verification job uses the artifact uploaded by the
generation job in the same workflow run. It performs these checks:

1. Downloads the SBOM and checksum artifact.
2. Confirms that both files exist and are non-empty.
3. Verifies the SHA-256 checksum.
4. Verifies the signed SLSA provenance attestation.
5. Checks the expected repository and signer workflow identity.
6. Creates a separate modified SBOM copy and confirms that
   attestation verification rejects the modified digest.

The negative test never modifies the original downloaded SBOM.

The consumer verification job uses read-only permissions:

- `actions: read`
- `attestations: read`
- `contents: read`

The generation and verification jobs are connected through
the workflow's job dependency. The consumer verification job
does not use the `workflow_run` trigger.

A failure in any required verification step fails the workflow.

## SBOM Policy Enforcement

The repository evaluates generated SPDX SBOM documents against
the versioned policy in `sbom-policy.json`.

The policy engine checks:

- Package names and SPDX identifiers.
- Duplicate SPDX package identifiers.
- Repeated Package URLs with consistent package identity are reported as warnings.
- Conflicting package names or versions for the same Package URL fail policy validation.
- Required Package URLs when enabled by policy.
- Explicitly blocked SPDX license identifiers.
- Unknown license metadata, as warning or failure according
  to policy configuration.

The initial policy intentionally has an empty blocked-license
list and does not fail on unknown license metadata. These settings
must be reviewed and configured according to the organization's
actual licensing requirements before enforcing license restrictions.

Policy violations fail the SBOM generation job.

Unit tests cover valid packages, blocked licenses, duplicate
Package URLs, and required Package URL enforcement.

## SBOM Vulnerability Intelligence

After the SBOM has been downloaded and its signed provenance
verified, the consumer job scans that exact SPDX file using
OSV-Scanner v2.7.1.

The scanner checks package information in the SBOM against
the OSV vulnerability database. A vulnerability scan failure
fails the consumer verification job.

This SBOM-level scan complements the repository-level OSV
dependency scan; the two scans have different inputs.

The scanner container uses the versioned image tag
`ghcr.io/google/osv-scanner:v2.7.1`.

The scan does not establish that a package is safe from
vulnerabilities that are absent from the OSV database.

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

### Package URL Identity Policy

A Package URL can appear in multiple SPDX package records when
the SBOM generator represents repeated references to the same
component.

The policy therefore distinguishes repeated metadata from
conflicting package identity:

- Same PURL, same normalized package name and version:
  warning; policy evaluation continues.
- Same PURL, conflicting package name or version:
  policy violation; evaluation fails.
- Duplicate SPDX identifiers remain a policy violation.

This avoids treating repeated component references as separate
vulnerable dependencies while retaining detection of inconsistent
package identity metadata.

## SBOM Quality Intelligence (v1.6.0)

The generation workflow also produces a machine-readable JSON report
and a human-readable Markdown scorecard.

The report measures PURL, version, supplier, and license metadata
coverage, summarizes license metadata, and evaluates dependency depth
when SPDX relationships are available.

Direct and transitive dependencies are classified only from document
`DESCRIBES` roots and package `DEPENDS_ON` edges. If these relationships
are missing or incomplete, the report explicitly marks graph analysis
as unavailable or incomplete.

The metadata completeness score is not a vulnerability score or a
security certification. The OSV scan remains a separate control.

See [SBOM Quality & Supply Chain Intelligence](SBOM-QUALITY-INTELLIGENCE.md)
for methodology and limitations.
