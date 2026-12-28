#!/bin/bash
# usage: ocr_page_r.sh <pdf> <slug> <page> <dpi>   (as ocr_page.sh, with a chosen render resolution; resumable)
pdf="$1"; slug="$2"; p="$3"; r="$4"
out=/home/claude/bok/text/$slug; mkdir -p "$out"
dst=$(printf "%s/p%04d.txt" "$out" "$p")
[ -s "$dst" ] && exit 0
tmp=$(mktemp -d)
pdftoppm -r "$r" -gray -cropbox -f "$p" -l "$p" -singlefile "$pdf" "$tmp/pg" 2>/dev/null
OMP_THREAD_LIMIT=1 tesseract "$tmp/pg.pgm" "$tmp/o" --psm 3 2>/dev/null
[ -f "$tmp/o.txt" ] || echo "" > "$tmp/o.txt"
printf "\n" >> "$tmp/o.txt"
mv "$tmp/o.txt" "$dst"; rm -rf "$tmp"
