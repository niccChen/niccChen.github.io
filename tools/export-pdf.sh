#!/bin/bash
# Export the whole site to one PDF (print styles in style.css).
# usage: tools/export-pdf.sh [site dir] [out pdf]   (needs Google Chrome + Python pypdf)
set -e
SITE="${1:-$(cd "$(dirname "$0")/.." && pwd)}"; OUT="${2:-$SITE/export/Yiyun-Chen-website.pdf}"; mkdir -p "$(dirname "$OUT")"; T=$(mktemp -d)
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGES="index research epi-sst atsolver projects patent-agent emory-compass ranklab ecg-reconstruction when-charts-lie data-masking experience activities"
i=10; files=()
for p in $PAGES; do
  f="$T/$i-$p.pdf"
  "$CH" --headless=new --disable-gpu --no-pdf-header-footer --run-all-compositor-stages-before-draw --virtual-time-budget=8000 --print-to-pdf="$f" "file://$SITE/$p.html" >/dev/null 2>&1
  files+=("$p=$f"); i=$((i+1))
done
python3 "$(dirname "$0")/merge_pdf.py" "$SITE" "$OUT" "${files[@]}"
rm -rf "$T"
