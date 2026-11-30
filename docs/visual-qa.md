# V2 visual quality review

Date: 2026-11-30

Reviewed baseline: `67f27754313d582003d4de33c5cfa43cd307c8de`. Published sprite Git blob: `374912ab574bd8e11388dd46cec8b220b99eab9e`; SHA-256: `88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee`.

## Decision

Maintainer approved option B: **conditional acceptance of existing V2 artwork**. Preserve the sprite, archives and all recorded warnings. No regeneration or pixel edits are authorized by this decision. Final release acceptance still requires the live-client installation and motion checks below.

## Evidence and findings

- [Structural CI](https://github.com/abinadwan/mudaqqiq-pet/actions/runs/46491512478) passed on the reviewed baseline.
- [Quality report](../mudaqqiq-quality.json) records zero errors and 16 warnings; the historical [extended validation](../extracted/mudaqqiq-project-05/work/pets/mudaqqiq/final/validation-extended.json) reports 73 used and 15 empty cells and zero chroma-key/fringe pixels.
- The [contact sheet](../mudaqqiq-contact-sheet.png) and [direction sheet](../mudaqqiq-directions.png) were inspected as static images. No clear visual defect requiring regeneration was established.
- Twelve alpha warnings occur near the top of look frames (0, 22.5, 45, 67.5, 90, 135, 157.5, 180, 202.5, 225, 247.5 and 270 degrees). The open space between ears is a plausible explanation, not a confirmed false positive. Full-resolution pixel connectivity analysis was blocked because the original binary could not be retrieved through the review connector.
- [Direction semantics](../extracted/mudaqqiq-project-06/work/pets/mudaqqiq/qa/direction-semantics.json) records 14 passes and two warnings (157.5 and 337.5 degrees); both warned poses retain their intended direction.
- [Continuity report](../extracted/mudaqqiq-project-06/work/pets/mudaqqiq/qa/look-continuity.json) records two outlying transitions: 157.5 to 180 degrees (3,993 differing pixels) and 337.5 to 0 degrees (3,465); median 1,629. Motion smoothness has not been independently tested in the live client.

## Live installation evidence

On 2026-11-30 the maintainer reported successful local loading of the approved V2 sprite on Windows using the PowerShell test procedure. Earlier screenshots show a previously installed pet sitting and running. Fresh web upload, macOS live loading, all live animation states and both flagged transitions were not independently verified. See [installation](installation.md).

## Remaining acceptance checks

- Record selection, display and transparency for the tested local V2 client; test web upload separately if claiming web acceptance.
- Observe the transitions above and the animation states available during normal use; record actual observed behavior and any unavailable states.
- If clipping, unexpected holes, or disruptive movement is observed, reopen only the affected finding. Otherwise record maintainer acceptance of the remaining warnings. Do not mark unobserved states as tested.
- Record client/platform, tested asset identity, and outcome; desktop compatibility requires separate evidence if claimed.

The review does not establish a new pixel-level or dynamic QA pass, or authorize a release.
