[CmdletBinding()]
param([string]$SpritePath)
$ErrorActionPreference = 'Stop'
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
$pets = Join-Path $root 'pets'
$dest = Join-Path $pets 'mudaqqiq'
if (Test-Path -LiteralPath $dest) { throw "Already exists: $dest. No files overwritten." }
$temp = [System.IO.Path]::GetTempFileName()
try {
    if ($SpritePath) {
        Copy-Item -LiteralPath $SpritePath -Destination $temp
    } else {
        Invoke-WebRequest -UseBasicParsing -Uri 'https://raw.githubusercontent.com/abinadwan/mudaqqiq-pet/cf821064b87c6c0cfa699b6970a2a3d616d5c620/mudaqqiq-v2.png' -OutFile $temp
    }
    # Use the framework hash API; Get-FileHash is unavailable on some runners.
    $sha256 = [System.Security.Cryptography.SHA256]::Create()
    $stream = [System.IO.File]::OpenRead($temp)
    try {
        $actual = [System.BitConverter]::ToString($sha256.ComputeHash($stream)).Replace('-', '')
    } finally {
        $stream.Dispose()
        $sha256.Dispose()
    }
    if ($actual -ne '88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee') {
        throw 'Sprite checksum mismatch. Nothing installed.'
    }
    New-Item -ItemType Directory -Path $pets -Force | Out-Null
    New-Item -ItemType Directory -Path $dest -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath $temp -Destination (Join-Path $dest 'spritesheet.png')
    $manifest = '{"id":"mudaqqiq","displayName":"Foxi","description":"Curious little fox companion for ChatGPT Work by ABINADWAN","spriteVersionNumber":2,"spritesheetPath":"spritesheet.png"}'
    [System.IO.File]::WriteAllText((Join-Path $dest 'pet.json'), $manifest, [System.Text.Encoding]::ASCII)
    Write-Host "Installed files in $dest. Restart ChatGPT and select Foxi under Settings > Pets if supported."
} finally {
    Remove-Item -LiteralPath $temp -ErrorAction SilentlyContinue
}
