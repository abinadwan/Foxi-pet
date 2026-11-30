# Installation

## Desktop: local installation (V2)

The maintainer reported successful Windows local loading on 2026-11-30 using PowerShell and the SHA-256-verified V2 sprite in a separate `mudaqqiq-test` directory. The earlier deep link did not work on that device. The successful test used the former display name Mudaqqiq; the new Foxi installers preserve the asset bytes but use the new local ID `foxi`. Existing installations keep their stored display name unless updated separately. The exact app version was not recorded. On 2026-11-30 the maintainer also approved actual motion in normal use without observed issues; see [visual QA](visual-qa.md). This does not establish a fresh live installation with the renamed local ID.

Do not remove a working pet. The new scripts install under `foxi` and refuse to overwrite an existing Foxi directory. Older installations are left untouched; select the new Foxi entry if both exist.

### Windows

Download [install-windows.ps1](../scripts/install-windows.ps1) using Download raw file, review it, and open PowerShell in the download folder. Run:

```powershell
.\install-windows.ps1
```

If Windows blocks the downloaded file, review it and use `Unblock-File -LiteralPath .\install-windows.ps1` only for that trusted script. Do not change system-wide execution policy.

### macOS (live client not tested)

Download and review [install-macos.sh](../scripts/install-macos.sh). In Terminal, from the download folder, run:

```bash
bash ./install-macos.sh
```

Restart the desktop app, select Foxi under Settings → Pets if supported, and use `/pet`. File installation alone does not guarantee client compatibility. Both scripts retrieve the canonical `foxi-v2.png` from an immutable commit and verify SHA-256 against the approved sprite before writing `pet.json` and `spritesheet.png` under `CODEX_HOME` or the default home-directory `.codex`. No administrator/root access required. Advanced users may supply a local sprite with `-SpritePath <path>` (Windows) or a positional path (macOS). Inspect a partially created directory before retrying; existing pets are never automatically removed.

## Web

The web upload flow is separate. Follow [README](../README.md) only if your account explicitly supports V2 upload. Fresh web upload and macOS live loading remain unverified; web and desktop pets may not sync. Required CI checks Windows installer file behavior and structural asset validation, not the live application. The macOS runner was removed from required CI by maintainer decision; the macOS installer remains available without an ongoing native macOS CI guarantee.
