# Project architecture

Foxi is an animated asset package for ChatGPT Work, not an application or plugin. The host owns installation, rendering, animation timing and accessibility controls.

## Canonical layout

- Root: `foxi-v2.png` is the user-facing V2 sprite. The V2 sprite was renamed from its original filename; source contents are preserved, and all active asset and source paths now use the Foxi name. Root GIFs and PNG previews are derived distribution assets; the root quality report is a portable record of historical visual QA.
- `extracted/foxi-project-*/`: preserved production sources, prompts, frames and QA; not required for installation. `docs/source-inventory.json` records their original Git blob IDs and sizes. The seven duplicate ZIPs are retained only in Git history.
- `scripts/` and `tests/`: read-only structural validation, local installers, and regression/smoke tests. Installer tests use temporary directories.
- `.github/`: contribution templates and read-only validation CI.

The V2 grid is 8 columns by 11 rows of 192 × 208 pixels, giving 1536 × 2288. Rows 0–8 represent nine animation states; rows 9–10 contain sixteen look directions in 22.5° increments. See the [extended manifest](extracted/foxi-project-06/work/pets/foxi/qa/extended-manifest.json).

The desktop installers in `scripts/` package the unchanged canonical V2 asset and manifest; they refuse overwrites and verify a pinned SHA-256. See [installation](docs/installation.md).

## Reproducibility and duplication

The original preview builder in part 06 uses paths spanning the split archive contents and requires Pillow. It is historical production tooling, not the supported installation path. A complete regeneration workflow has not been established; preserve the extracted source files and avoid declaring a clean-room rebuild successful.

The seven original ZIPs were removed from the working tree after prior CI verified byte equality with the extracted copies. Original compressed files remain recoverable from Git history; root previews and historical source materials are retained. This reduces checkout size, not necessarily Git history size.

The original extraction workflow was a one-time import. The replacement validates the preserved source inventory without generating files or pushing commits. Historical production files in extracted sources retain their original bytes, including recorded historical paths and the historical builder's assumptions; the root report uses the portable published asset path.

## Validation boundaries

Structural checks cover checksum, size, PNG integrity/alpha pixels, direction layout metadata, source inventory paths, sizes and Git blob hashes. They do not re-run original visual QA, determine direction semantics or guarantee successful upload or rendering in ChatGPT. The existing warnings require visual review, not a blanket pass.
