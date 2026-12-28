#!/bin/bash
# usage: ocr_page.sh <pdf> <slug> <page>   (resumable: skips finished pages)
pdf="$1"; slug="$2"; p="$3"
out=/home/claude/bok/text/$slug; mkdir -p "$out"
dst=$(printf "%s/p%04d.txt" "$out" "$p")
[ -s "$dst" ] && exit 0
tmp=$(mktemp -d)
# use the embedded text layer when the page has one
pdftotext -layout -f "$p" -l "$p" "$pdf" "$tmp/t.txt" 2>/dev/null
if [ "$(wc -c < "$tmp/t.txt" 2>/dev/null || echo 0)" -gt 200 ]; then
  mv "$tmp/t.txt" "$dst"; rm -rf "$tmp"; exit 0
fi
pdftoppm -r 200 -gray -cropbox -f "$p" -l "$p" -singlefile "$pdf" "$tmp/pg" 2>/dev/null
OMP_THREAD_LIMIT=1 tesseract "$tmp/pg.pgm" "$tmp/o" --psm 3 2>/dev/null
[ -f "$tmp/o.txt" ] || echo "" > "$tmp/o.txt"
printf "\n" >> "$tmp/o.txt"
mv "$tmp/o.txt" "$dst"; rm -rf "$tmp"
