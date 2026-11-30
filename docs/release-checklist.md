# Release readiness

Before a versioned GitHub Release:

- Confirm rights to all included assets and third-party notices; apply the documented separate licenses.
- Identify the exact approved commit and successful validation CI run.
- Verify the original PNG and SHA-256 against the quality report.
- Follow the [conditional V2 visual QA decision](visual-qa.md): preserve all 16 warnings; verify live motion and appearance before final acceptance.
- Test installation in a supported V2 upload dialog; record client, platform, version when available, observed results and relevant limitations. Test desktop separately if claiming desktop compatibility.
- Verify accessibility guidance and the still-image alternative.
- Attach the exact V2 PNG, checksum and license/attribution information to the release; keep existing root download paths working.
- Obtain maintainer approval before tagging or publishing. Do not describe the nine animation states or sixteen directions as independently tested merely because the file passed structural checks.

No release or tag is created by the validation workflow.
