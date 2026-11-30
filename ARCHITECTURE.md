# Project architecture

Foxi is an animated asset package for ChatGPT Work, not an application or plugin. The host owns installation, rendering, animation timing and accessibility controls.

## Canonical layout

- Root: `foxi-v2.png` is the user-facing V2 sprite. The V2 sprite was renamed from its original filename; historical archives and other distribution paths are preserved. Root GIFs and PNG previews are derived distribution assets; the root quality report is a portable record of historical visual QA.
- `mudaqqiq-project-01.zip` through `-07.zip`: preserved original production archives, containing mixed artwork, prompts, frames, source and QA.
- `extracted/mudaqqiq-project-*/`: browsable archival copies; files in these folders must match their corresponding ZIP entries. These are not separate canonical releases. Do not delete or edit individual archived copies without an approved migration.
- `scripts/` and `tests/`: read-only structural validation, local installers, and regression/smoke tests. Installer tests use temporary directories.
- `.github/`: contribution templates and read-only validation CI.

The V2 grid is 8 columns by 11 rows of 192 × 208 pixels, giving 1536 × 2288. Rows 0–8 represent nine animation states; rows 9–10 contain sixteen look directions in 22.5° increments. See the [extended manifest](extracted/mudaqqiq-project-06/work/pets/mudaqqiq/qa/extended-manifest.json).

The desktop installers in `scripts/` package the unchanged canonical V2 asset and manifest; they refuse overwrites and verify a pinned SHA-256. See [installation](docs/installation.md).

## Reproducibility and duplication

The original preview builder in part 06 uses paths spanning the split archive contents and requires Pillow. It is historical production tooling, not the supported installation path. A complete regeneration workflow has not been established; preserve the source archives and avoid declaring a clean-room rebuild successful.

Identical assets in archives, extracted folders and root distribution serve different purposes. Retain them for provenance, browsing and stable user links. Git deduplicates identical blobs internally; the logical duplicate size is not the physical Git storage overhead. Consider a separately approved migration only if these purposes can be maintained.

The original extraction workflow was a one-time import. The replacement validates the current archive/extracted pairs without generating files or pushing commits. Historical quality reports inside archives remain unchanged, including historical paths; the root report uses the portable published asset path.

## Validation boundaries

Structural checks cover checksum, size, PNG integrity/alpha pixels, direction layout metadata, ZIP paths/CRC and byte equality of extracted copies. They do not re-run original visual QA, determine direction semantics or guarantee successful upload or rendering in ChatGPT. The existing warnings require visual review, not a blanket pass.
