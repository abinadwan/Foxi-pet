#!/usr/bin/env bash
set -euo pipefail
root="${CODEX_HOME:-$HOME/.codex}"
pets="$root/pets"
dest="$pets/mudaqqiq"
if [[ -e "$dest" || -L "$dest" ]]; then
  echo "Already exists: $dest. No files overwritten." >&2
  exit 1
fi
if [[ $# -gt 1 ]]; then
  echo 'Usage: bash install-macos.sh [local-sprite.png]' >&2
  exit 2
fi
tmp="$(mktemp -d)"
trap 'rm -f -- "$tmp/spritesheet.png"; rmdir -- "$tmp"' EXIT
if [[ $# -eq 1 ]]; then
  cp -- "$1" "$tmp/spritesheet.png"
else
  curl --fail --silent --show-error --location 'https://raw.githubusercontent.com/abinadwan/mudaqqiq-pet/cf821064b87c6c0cfa699b6970a2a3d616d5c620/mudaqqiq-v2.png' --output "$tmp/spritesheet.png"
fi
actual="$(shasum -a 256 "$tmp/spritesheet.png")"
if [[ "${actual%% *}" != '88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee' ]]; then
  echo 'Sprite checksum mismatch. Nothing installed.' >&2
  exit 1
fi
mkdir -p -- "$pets"
mkdir -- "$dest"
cp -- "$tmp/spritesheet.png" "$dest/spritesheet.png"
cat > "$dest/pet.json" <<'JSON'
{"id":"mudaqqiq","displayName":"Foxi","description":"Curious little fox companion for ChatGPT Work by ABINADWAN","spriteVersionNumber":2,"spritesheetPath":"spritesheet.png"}
JSON
printf 'Installed files in %s. Restart ChatGPT and select Foxi under Settings > Pets if supported.\n' "$dest"
