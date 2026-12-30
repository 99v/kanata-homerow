#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

for cfg in layouts/00-caps-esc.kbd layouts/01-core.kbd layouts/02-numpad.kbd layouts/03-extended.kbd layouts/kanata.kbd; do
  echo "Checking $cfg..."
  kanata --cfg "$cfg" --check
done
echo "All layouts valid!"
