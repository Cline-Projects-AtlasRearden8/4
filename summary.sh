#!/bin/bash
echo "Summary of Free Offline Chess Tools Directory"
echo "============================================="

HERE="$(dirname "$0")"
if [ "$0" = "" ]; then
  HERE="$(pwd)"
fi

for f in "$HERE/tools"/*.md; do
  [ -e "$f" ] || continue
  echo
  echo "$f:"
  head -5 "$f"
done

echo
echo "Verification: pytest tests/"
