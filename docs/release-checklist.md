# Release readiness

Before a versioned GitHub Release:

- Confirm rights to all included assets and third-party notices; apply the documented separate licenses.
- Identify the exact approved commit and successful validation CI run.
- Verify the original PNG and SHA-256 against the quality report.
- Follow the [conditional V2 visual QA decision](visual-qa.md): preserve all 16 warnings; verify live motion and appearance before final acceptance.
- Review [installation evidence](installation.md). Windows local loading was maintainer-reported successful; verify new installer smoke tests and record observed client behavior. Web upload and macOS live-client support require separate evidence if claimed.
- Verify accessibility guidance and the still-image alternative.
- Attach the exact V2 PNG, checksum and license/attribution information to the release; verify the canonical `foxi-v2.png` download path.
- Obtain maintainer approval before tagging or publishing. Do not describe the nine animation states or sixteen directions as independently tested merely because the file passed structural checks.

No release or tag is created by the validation workflow.
