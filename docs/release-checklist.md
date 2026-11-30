# Release readiness

Before a versioned GitHub Release:

- Confirm rights to all included assets and third-party notices; apply the documented separate licenses.
- Identify the exact approved commit and successful validation CI run.
- Verify the original PNG and SHA-256 against the quality report.
- [x] Maintainer accepted live motion in normal use on 2026-11-30 without reported issues; see [visual QA evidence](visual-qa.md). Preserve all 16 historical warnings and the stated limits of acceptance.
- Review [installation evidence](installation.md). Windows local loading was maintainer-reported successful; verify Windows installer smoke tests and record observed client behavior. Native macOS CI is not required by maintainer decision; do not claim continuous macOS validation. Web upload and macOS live-client support require separate evidence if claimed.
- Verify accessibility guidance and the still-image alternative.
- Attach the exact V2 PNG, checksum and license/attribution information to the release; verify the canonical `foxi-v2.png` download path.
- Obtain maintainer approval before tagging or publishing. Do not describe the nine animation states or sixteen directions as independently tested merely because the file passed structural checks.

No release or tag is created by the validation workflow.
