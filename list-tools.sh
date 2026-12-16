#!/bin/bash
echo "Free Offline Chess Tools Directory"
echo "=============================="

HERE="$(dirname "$0")"
if [ "$0" = "" ]; then
  HERE="$(pwd)"
fi
TOOLS_DIR="$HERE/tools"

echo
echo "Opening Databases:"
for f in "$TOOLS_DIR/opening-databases".md; do
  [ -e "$f" ] || continue
  grep -A1 "^#|^-\|Name:" "$f" | head -3
done
echo
echo "Tactics Trainers:"
for f in "$TOOLS_DIR/tactics-trainers".md; do
  [ -e "$f" ] || continue
  grep -A1 "^#|^-\|Name:" "$f" | head -3
done
echo
echo "Game Analyzers:"
for f in "$TOOLS_DIR/game-analyzers".md; do
  [ -e "$f" ] || continue
  grep -A1 "^#|^-\|Name:" "$f" | head -3
done
echo
echo "Engine UIs:"
for f in "$TOOLS_DIR/engine-UIs".md; do
  [ -e "$f" ] || continue
  grep -A1 "^#|^-\|Name:" "$f" | head -3
done
