# Changelog

## Unreleased

- Rename all remaining legacy-named asset and production-source paths to `foxi`, and use `foxi` as the local ID for new installations. Preserve the original production source bytes; legacy installations are not modified.

- Remove seven redundant distribution ZIP archives; retain all 231 extracted source files and verify their original blob identities with a source inventory.

- Rename the canonical V2 PNG to `foxi-v2.png`; its byte content and SHA-256 remain unchanged. Update active references; preserve historical archives and the local pet ID.

- Rename the public pet identity to Foxi (فوكسي), retaining existing asset paths and local pet ID for compatibility; the repository was renamed to Foxi-pet.

- Add local Windows and macOS installers and installer smoke tests. Required CI now runs the Windows installer smoke test and structural validation only, by maintainer decision. Windows local loading was confirmed; macOS live loading remains untested.

- Add community standards and separate software/artwork licenses.
- Document canonical assets, archive preservation and validation boundaries.
- Replace one-time archive extraction automation with read-only validation and tests.
- Normalize the root quality report path without changing historical archived reports.
- Document release acceptance requirements.

## Sprite V2 (existing asset)

- Transparent PNG, 1536 × 2288 pixels; nine animation states and sixteen look directions.
- Existing visual QA reports record no errors and reviewed warnings.
- No live-client acceptance or formal versioned GitHub release is asserted.
