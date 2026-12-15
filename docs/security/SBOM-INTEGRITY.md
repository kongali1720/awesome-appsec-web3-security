# SBOM Integrity Controls

## Purpose

This document describes the SBOM integrity controls introduced
in AppSec v1.4.0.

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

## Integrity Check

The workflow generates a SHA-256 checksum for:

`sbom.spdx.json`

The checksum is verified before the SBOM and checksum are uploaded
as GitHub Actions artifacts.

## Artifact Retention

The SBOM and checksum are retained as GitHub Actions artifacts
for 30 days.

## Security Limitations

A checksum helps detect accidental corruption when compared
against a trusted checksum.

A checksum alone does not establish authenticity or provenance.
Cryptographic artifact attestations are a separate control.

SBOM completeness depends on the components and dependency data
detected by the generator.

## Future Work

- Release artifact provenance
- Signed SBOM attestations
- SBOM consumer verification
- Dependency lockfile reproducibility
