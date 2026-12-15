# SBOM Quality & Supply Chain Intelligence

## Overview

AppSec v1.6.0 extends the existing SPDX generation and provenance
pipeline with measurable metadata quality and dependency intelligence.

The workflow produces:

- `sbom.spdx.json`
- `sbom.spdx.json.sha256`
- `reports/sbom-quality/sbom-quality.json`
- `reports/sbom-quality/sbom-quality.md`

## Inventory Metrics

The quality engine measures:

- Total valid package records.
- Package URL coverage and unique PURL count.
- Version metadata coverage.
- Supplier metadata coverage.
- Declared or concluded license metadata coverage.
- Unknown license metadata count.
- License metadata distribution.

Coverage is calculated against valid package objects in the SPDX document.

## Dependency Graph

Direct and transitive classification uses SPDX relationships:

- `DESCRIBES` identifies document root packages.
- `DEPENDS_ON` defines package dependency edges.
- Dependencies at depth one are classified as direct.
- Dependencies at depth two or greater are classified as transitive.

If the SPDX document does not provide sufficient root and dependency
relationships, the report marks graph classification as
`unavailable_or_incomplete`. Missing graph data is never represented
as zero dependencies.

## Metadata Completeness Score

The score is the arithmetic mean of:

- PURL coverage.
- Version coverage.
- License metadata coverage.
- Supplier metadata coverage.

The score measures metadata completeness only. It is not a vulnerability
rating, security certification, or proof that all dependencies were found.

## Quality Policy

`sbom-quality-policy.json` defines package and metadata coverage thresholds.

Threshold enforcement is report-only by default. Organizations can
explicitly enable `fail_on_threshold_breach` after establishing suitable
baselines for their repositories.

## License Intelligence

License distribution is derived from `licenseDeclared`, falling back
to `licenseConcluded`. Missing or unasserted license values are counted
as `UNKNOWN`; they are not assumed to be permissive or prohibited.

Automated metadata is not a substitute for legal license review.

## Limitations

- Inventory completeness depends on Syft catalogers and available manifests.
- Transitive dependency depth requires usable SPDX relationships.
- Supplier and license metadata may be absent or incomplete.
- A high completeness score does not mean the software is vulnerability-free.
- OSV vulnerability scanning remains a separate control.
- Reports describe the generated SBOM and do not independently prove
  source dependency reproducibility.

## Validation

The quality engine is covered by tests for metadata coverage,
direct/transitive relationship classification, unavailable graph data,
unknown license metadata, threshold enforcement, and empty inventories.
