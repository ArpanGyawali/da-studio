#!/bin/bash
# Run once on the login node: bash setup_blender.sh
# Gets the official Linux Blender 5.3.0 from blender.org, checks its checksum, and unpacks it in the project space.
set -euo pipefail
DEST=/data/gpfs/projects/punim0406/envs; V=blender-5.3.0-linux-x64; URL=https://download.blender.org/release/Blender5.3
mkdir -p "$DEST"; cd "$DEST"
[ -x "$V/blender" ] && { echo "already there: $DEST/$V"; exit 0; }
curl -fLO "$URL/$V.tar.xz"; curl -fLO "$URL/blender-5.3.0.sha256"
grep "$V.tar.xz" blender-5.3.0.sha256 | sha256sum -c -
tar -xJf "$V.tar.xz"; rm "$V.tar.xz"
echo "OK: $DEST/$V"; "$V/blender" --version | head -1
