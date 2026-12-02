#!/usr/bin/env python3
"""short.yml 의 장면별 `voice` 대사를 TTS 작업 목록(JSON)으로 뽑는다.

  python3 _marketing/pipeline/voice_lines.py <short.yml> [--langs ko,en,ja] > lines.json

각 항목: {"lang", "scene", "text", "out", "style"}
  out   : 만들어야 할 wav 경로 (short.yml 폴더/voice/<lang>/<장면번호 2자리>.wav)
  style : short.yml 의 voice_style[lang] (TTS 화자·말투 지시)
TTS 엔진(맥미니 Qwen3-TTS 등)은 이 목록대로 wav 만 만들어 두면 되고,
render_short.py 가 장면 길이를 목소리에 맞춰 늘리고 배경음을 자동으로 낮춘다.
"""
import argparse, json
from pathlib import Path
import yaml

ap = argparse.ArgumentParser()
ap.add_argument("short")
ap.add_argument("--langs", default="ko,en,ja")
a = ap.parse_args()
p = Path(a.short).resolve()
short = yaml.safe_load(p.read_text())
vdir = p.parent / short.get("voice_dir", "voice")
style = short.get("voice_style", {})
items = []
for lang in a.langs.split(","):
    for i, sc in enumerate(short["scenes"], 1):
        v = sc.get("voice")
        text = v.get(lang) if isinstance(v, dict) else v
        if text:
            items.append({"lang": lang, "scene": i, "text": text,
                          "out": str(vdir / lang / f"{i:02}.wav"), "style": style.get(lang, "")})
print(json.dumps(items, ensure_ascii=False, indent=1))
