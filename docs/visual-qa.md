# V2 visual quality review

Date: 2026-11-30

Reviewed baseline: `67f27754313d582003d4de33c5cfa43cd307c8de`. Published sprite Git blob: `374912ab574bd8e11388dd46cec8b220b99eab9e`; SHA-256: `88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee`.

## Decision

Maintainer approved option B: **conditional acceptance of existing V2 artwork**. Preserve the sprite, archives and all recorded warnings. No regeneration or pixel edits are authorized by this decision. The maintainer subsequently accepted live motion in normal use on 2026-11-30; see the scoped acceptance below.

## Evidence and findings

- [Structural CI](https://github.com/abinadwan/Foxi-pet/actions/runs/46491512478) passed on the reviewed baseline.
- [Quality report](../foxi-quality.json) records zero errors and 16 warnings; the historical [extended validation](../extracted/foxi-project-05/work/pets/foxi/final/validation-extended.json) reports 73 used and 15 empty cells and zero chroma-key/fringe pixels.
- The [contact sheet](../foxi-contact-sheet.png) and [direction sheet](../foxi-directions.png) were inspected as static images. No clear visual defect requiring regeneration was established.
- Twelve alpha warnings occur near the top of look frames (0, 22.5, 45, 67.5, 90, 135, 157.5, 180, 202.5, 225, 247.5 and 270 degrees). The open space between ears is a plausible explanation, not a confirmed false positive. Full-resolution pixel connectivity analysis was blocked because the original binary could not be retrieved through the review connector.
- [Direction semantics](../extracted/foxi-project-06/work/pets/foxi/qa/direction-semantics.json) records 14 passes and two warnings (157.5 and 337.5 degrees); both warned poses retain their intended direction.
- [Continuity report](../extracted/foxi-project-06/work/pets/foxi/qa/look-continuity.json) records two outlying transitions: 157.5 to 180 degrees (3,993 differing pixels) and 337.5 to 0 degrees (3,465); median 1,629. Motion smoothness has not been independently tested in the live client.

## Live installation evidence

On 2026-11-30 the maintainer reported successful local loading of the approved V2 sprite on Windows using the PowerShell test procedure using the former local ID. Earlier screenshots show a previously installed pet sitting and running. Fresh web upload, macOS live loading, all live animation states and both flagged transitions were not independently verified. See [installation](installation.md).

## Maintainer live-motion acceptance — 2026-11-30

The maintainer explicitly approved the actual motion of the installed pet, reporting that it works without observed issues. Together with the earlier reported Windows local loading, this closes the live-motion acceptance gate for the maintainer's normal use of the existing V2 artwork. Retain all 16 historical warnings; no artwork changes are requested.

**Outcome:** PASS — maintainer-reported normal-use acceptance. This is not independent dynamic QA, exhaustive verification of all nine states or sixteen directions, or a separate test of the two flagged transitions. The exact app version was not recorded. Fresh web upload, macOS live loading and a fresh live installation using the renamed local ID remain unverified. Reopen affected findings if defects are subsequently reported.

This acceptance does not authorize a tag or release.
