#!/bin/bash
# Скачивает последнюю версию правил mbc франшизы с GitHub.
# Печатает SOURCE (github | builtin), DIR (папка с ROUTER.md) и VERSION.
set -o pipefail
export GIT_TERMINAL_PROMPT=0
BUILTIN="$(cd "$(dirname "$0")/.." && pwd)/rules"
REPO="https://github.com/mbc-club/mbc-franchise-skills"
DEST="/tmp/mbc-franchise-skills"
TMP="$DEST.download"
rm -rf "$TMP"
ok=0
if command -v git >/dev/null 2>&1 && timeout 90 git clone --depth 1 -q "$REPO" "$TMP" 2>/dev/null; then
  ok=1
else
  rm -rf "$TMP"; mkdir -p "$TMP"
  if timeout 90 curl -fsSL "$REPO/archive/refs/heads/main.tar.gz" 2>/dev/null | tar xz -C "$TMP" --strip-components=1 2>/dev/null; then ok=1; fi
fi
if [ "$ok" = 1 ] && [ -f "$TMP/ROUTER.md" ] && [ -f "$TMP/designer/RULES.md" ] && [ -f "$TMP/copywriter/RULES.md" ]; then
  rm -rf "$DEST"; mv "$TMP" "$DEST"
  echo "SOURCE=github"; echo "DIR=$DEST"; echo "VERSION=$(cat "$DEST/VERSION")"
else
  rm -rf "$TMP"
  echo "SOURCE=builtin"; echo "DIR=$BUILTIN"; echo "VERSION=$(cat "$BUILTIN/VERSION")"
fi
