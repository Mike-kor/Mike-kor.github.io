#!/usr/bin/env bash
# 쇼츠 렌더용 무료 폰트(OFL)를 캐시 폴더에 내려받는다. 레포에는 폰트를 넣지 않는다.
set -euo pipefail
DIR="${FONT_DIR:-$HOME/.cache/indang-shorts/fonts}"
mkdir -p "$DIR"
base="https://raw.githubusercontent.com/google/fonts/main/ofl"
get(){ [ -s "$DIR/$2" ] || curl -fsSL -o "$DIR/$2" "$base/$1"; }
get "blackhansans/BlackHanSans-Regular.ttf" BlackHanSans-Regular.ttf
get "notosanskr/NotoSansKR%5Bwght%5D.ttf" NotoSansKR.ttf
get "notosansjp/NotoSansJP%5Bwght%5D.ttf" NotoSansJP.ttf
echo "$DIR"
