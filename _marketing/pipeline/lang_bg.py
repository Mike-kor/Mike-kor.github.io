#!/usr/bin/env python3
"""short.yml 의 장면 배경(bg)을 언어별로 나눈다: captures/<게임>/<파일> → ko 는 그대로, en/ja 는 captures/<게임>/<lang>/<파일>.

  python3 _marketing/pipeline/lang_bg.py <short.yml> --langs en,ja

설명 언어와 게임 화면 언어를 맞추기 위한 것. 해당 언어 파일이 없는 장면은 바꾸지 않고 경고만 한다.
bg 줄이 한 줄짜리 흐름 매핑(`bg: {video: ..., start: ...}`)일 때만 바꾼다. 이미 언어별이면 건너뛴다.
"""
import argparse, re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("short")
ap.add_argument("--langs", default="en,ja")
a = ap.parse_args()
p = Path(a.short).resolve()
langs = a.langs.split(",")
out = []
for line in p.read_text().splitlines():
    m = re.match(r"^(\s*)bg: \{(video|image): (\S+?/captures/([^/]+)/)([^,}]+)(.*)\}\s*(#.*)?$", line)
    if not m:
        out.append(line); continue
    ind, kind, prefix, game, rel, rest, comment = m.groups()
    src = (p.parent / (prefix + rel)).resolve()
    variants = {}
    for lang in langs:
        if (src.parent.parent / game / lang / rel).exists() or (p.parent / (prefix + lang + "/" + rel)).resolve().exists():
            variants[lang] = f"{{{kind}: {prefix}{lang}/{rel}{rest}}}"
        else:
            print(f"  ! {lang}/{rel} 없음 — 그대로 둠")
    if not variants:
        out.append(line); continue
    out.append(f"{ind}bg:" + (f"   {comment}" if comment else ""))
    out.append(f"{ind}  ko: {{{kind}: {prefix}{rel}{rest}}}")
    for lang, v in variants.items():
        out.append(f"{ind}  {lang}: {v}")
p.write_text("\n".join(out) + "\n")
print("ok")
