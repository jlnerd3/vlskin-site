#!/bin/sh
# Rebuild the site's HTML into ./publish, then apply the Jost font swap.
set -e
cd "$(dirname "$0")"
python3 build.py
find publish -type f \( -name '*.html' -o -name '*.css' \) -exec sed -i \
  -e 's/Montserrat-var\.woff2/Jost-var.woff2/g' -e 's/"Montserrat"/"Jost"/g' -e "s/'Montserrat'/'Jost'/g" \
  -e 's/vl\.css?v=1/vl.css?v=2/g' {} +
rm -f publish/fonts/Montserrat-var.woff2
echo "Built into ./publish"
