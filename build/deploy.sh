#!/bin/sh
# Rebuild recipes.json, stamp a build id into the page and copy the site to the repo root.
set -e
cd "$(dirname "$0")"
python3 -I build_data.py
B=$(date -u +%Y%m%d%H%M%S)
sed "s/%%BUILD%%/$B/" page.html > site/index.html
printf '{"build":"%s"}\n' "$B" > site/version.json
cp site/index.html site/recipes.json site/version.json ..
echo "build $B"
