#!/usr/bin/env bash
# Writes a JPEG of page 1 of each CV into assets/cv, used by the PRINT CV panel on the site.
set -euo pipefail
cd "$(dirname "$0")/.."
pdftoppm -jpeg -jpegopt quality=85 -r 110 -f 1 -l 1 -singlefile assets/cv/CV_Nur_Adi_Saputra_BRIN.pdf assets/cv/preview-brin
pdftoppm -jpeg -jpegopt quality=85 -r 110 -f 1 -l 1 -singlefile assets/cv/CV_Nur_Adi_Saputra_Formal.pdf assets/cv/preview-formal
pdftoppm -jpeg -jpegopt quality=85 -r 110 -f 1 -l 1 -singlefile assets/cv/CV_Nur_Adi_Saputra_Modern.pdf assets/cv/preview-coloured
ls -la assets/cv
