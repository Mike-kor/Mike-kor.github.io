#!/usr/bin/env python3
"""가로(1920x1080) 트레일러 렌더: render_short.py 를 그대로 쓰고 화면 크기만 바꾼다.

  python3 _marketing/pipeline/render_landscape.py <short.yml> --out <dir> --langs ko,en --no-voice

가로 시나리오에서는 pos_y·big_y 를 1080 안의 값으로 적고, cta 대신 caption/sub 를 쓴다(cta 위치는 세로 기준).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_short as rs  # noqa: E402

rs.W, rs.H = 1920, 1080
_tb = rs.text_block


def text_block(text, lang, size, color="#ffffff", kind="display", max_w=1600, **kw):
    return _tb(text, lang, size, color, kind, max_w, **kw)


rs.text_block = text_block

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("short")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langs", default="ko")
    ap.add_argument("--no-voice", action="store_true")
    a = ap.parse_args()
    for lang in a.langs.split(","):
        rs.render(Path(a.short).resolve(), a.out, lang, use_voice=not a.no_voice)
