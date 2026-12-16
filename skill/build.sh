#!/bin/bash
# Собирает mbc-franchise.zip для франчайзи: скилл + встроенная копия правил из корня репозитория.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$ROOT/dist}"
WORK="$(mktemp -d)"
cp -r "$ROOT/skill/mbc-franchise" "$WORK/"
mkdir -p "$WORK/mbc-franchise/rules"
cp -r "$ROOT/ROUTER.md" "$ROOT/STYLE.md" "$ROOT/VERSION" "$ROOT/designer" "$ROOT/copywriter" "$WORK/mbc-franchise/rules/"
mkdir -p "$OUT"; rm -f "$OUT/mbc-franchise.zip"
(cd "$WORK" && zip -qr "$OUT/mbc-franchise.zip" mbc-franchise)
rm -rf "$WORK"
echo "$OUT/mbc-franchise.zip (v$(cat "$ROOT/VERSION"))"
