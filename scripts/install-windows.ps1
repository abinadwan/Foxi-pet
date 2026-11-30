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
    if ((Get-FileHash -LiteralPath $temp -Algorithm SHA256).Hash -ne '88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee') {
        throw 'Sprite checksum mismatch. Nothing installed.'
    }
    New-Item -ItemType Directory -Path $pets -Force | Out-Null
    New-Item -ItemType Directory -Path $dest -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath $temp -Destination (Join-Path $dest 'spritesheet.png')
    @{
        id = 'mudaqqiq'
        displayName = 'Foxi'
        description = 'Curious little fox companion for ChatGPT Work by ABINADWAN'
        spriteVersionNumber = 2
        spritesheetPath = 'spritesheet.png'
    } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $dest 'pet.json') -Encoding ASCII
    Write-Host "Installed files in $dest. Restart ChatGPT and select Foxi under Settings > Pets if supported."
} finally {
    Remove-Item -LiteralPath $temp -ErrorAction SilentlyContinue
}
