#!/bin/bash
echo "Verifying offline capability for: $1"
echo "======================================="

HERE="$(dirname "$0")"
if [ "$0" = "" ]; then
  HERE="$(pwd)"
fi
TOOLS_DIR="$HERE/tools"
TOOL_FILE="$TOOLS_DIR/$1.md"

[ -e "$TOOL_FILE" ] || { echo "Tool not found: $1"; exit 1; }

echo
echo "Checking offline status..."
grep -i "offline" "$TOOL_FILE" | head -1

echo
echo "Checking license..."
grep -i "license" "$TOOL_FILE" | head -1

echo
echo "Checking link..."
grep -i "link" "$TOOL_FILE" | head -1

echo
echo "Done."
