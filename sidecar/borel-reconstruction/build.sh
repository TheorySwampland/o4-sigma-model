#!/bin/sh
# Standalone XeLaTeX build. Each invocation builds a single document.
set -eu
case "$#" in
    1) document=$1 ;;
    *) printf '%s\n' 'Usage: sh build.sh <document>' >&2; exit 2 ;;
esac
case "$document" in
    paper-en|paper-zh|significance-en|significance-zh) ;;
    *) printf '%s\n' 'Choose paper-en, paper-zh, significance-en or significance-zh.' >&2; exit 2 ;;
esac
cd "$(dirname "$0")/tex"
mkdir -p .aux ../output/pdf
export SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1 TZ=UTC
set -- latexmk -pdf -pdflatex='xelatex -synctex=1 %O %S' -outdir=.aux \
    -interaction=nonstopmode -halt-on-error -file-line-error "$document.tex"
if test -n "${TEX_LOCK-}"; then
    /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 "$@"
else
    "$@"
fi
log=".aux/$document.log"
if grep -E '^(LaTeX|Package .*|Class .*|LaTeX Font) Warning:|^Missing character:|^Overfull |^! ' "$log"; then
    printf '%s\n' "Check $log before using this file." >&2
    exit 1
fi
cp ".aux/$document.pdf" "../output/pdf/$document.pdf"
