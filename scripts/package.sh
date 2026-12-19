#!/usr/bin/env bash
# Build dist/<skill>.skill (a zip with the skill folder at the top level).
# Usage: scripts/package.sh [skill-name ...]   (default: all skills)
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$root/dist"
cd "$root/skills"
names=("$@")
[ ${#names[@]} -eq 0 ] && names=(*/) && names=("${names[@]%/}")
for name in "${names[@]}"; do
  rm -f "$root/dist/$name.skill"
  zip -qr "$root/dist/$name.skill" "$name" -x '*/evals/*' '*.DS_Store'
  echo "built dist/$name.skill"
done
