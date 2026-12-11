#!/usr/bin/env python3
"""가로 화면 게임용 가로 트레일러(1920x1080). 세로판과 같은 short.yml 을 읽는다.

  python3 _marketing/pipeline/landscape_trailer.py <short.yml> --vertical <세로판.mp4> --out <가로판.mp4> --lang ko

장면마다 녹화 구간을 화면 가득 채우고, 아래쪽에 세로판과 같은 자막을 얹는다 (장면에 land_pos: top 이면 위쪽).
소리는 세로판(render_short.py 결과)의 소리를 그대로 쓴다 — 장면 길이가 같아서 맞는다.
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path

import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from render_short import text_block, tr, resolve  # noqa: E402

LW, LH = 1920, 1080


def caption_png(sc, lang, out):
    im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    plate = (12, 14, 24, 200) if sc.get("caption_style", {}).get("plate") else None
    blocks = []
    if sc.get("caption"):
        blocks.append(text_block(tr(sc["caption"], lang), lang, 70 if lang != "ja" else 62, max_w=LW - 400,
                                 stroke=8, hl=sc.get("highlight"), plate=plate))
    if sc.get("sub"):
        blocks.append(text_block(tr(sc["sub"], lang), lang, 40, kind="body", max_w=LW - 400, stroke=5, color="#ffe9b0"))
    if sc.get("cta"):
        blocks.append(text_block(tr(sc["cta"], lang), lang, 46, color="#211b11", stroke=0, plate=(255, 212, 119, 255)))
    end_card = not sc.get("bg", {}).get(lang, sc.get("bg", {})).get("video")
    total = sum(b.height + 16 for b in blocks)
    y = (LH - total) // 2 if end_card else (90 if sc.get("land_pos") == "top" else LH - 60 - total)
    for b in blocks:
        im.alpha_composite(b, ((LW - b.width) // 2, y))
        y += b.height + 16
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("short")
    ap.add_argument("--vertical", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", default="ko")
    a = ap.parse_args()
    spath = Path(a.short).resolve()
    short = yaml.safe_load(open(spath, encoding="utf-8"))
    base = spath.parent
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, sc in enumerate(short["scenes"]):
            bgs = sc.get("bg", {})
            bgs = bgs.get(a.lang) or bgs.get("ko") or bgs
            cap = Path(tmp) / f"c{i}.png"
            caption_png(sc, a.lang, cap)
            part = Path(tmp) / f"p{i}.mp4"
            d = sc["dur"]
            fill = f"scale={LW}:{LH}:force_original_aspect_ratio=increase,crop={LW}:{LH},setsar=1,fps=30"
            if bgs.get("video"):
                src = ["-ss", str(bgs.get("start", 0)), "-t", str(d), "-i", str(resolve(bgs["video"], base))]
                vf = f"[0:v]{fill},tpad=stop_mode=clone:stop_duration={d}[b]"
            else:
                src = ["-loop", "1", "-t", str(d), "-i", str(resolve(bgs["image"], base))]
                vf = f"[0:v]{fill},boxblur=12:1,eq=brightness=-0.2[b]"
            subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-i", str(cap), "-filter_complex",
                            f"{vf};[b][1:v]overlay=0:0,format=yuv420p", "-t", str(d), "-an",
                            "-c:v", "libx264", "-crf", "20", "-preset", "medium", str(part)], check=True)
            parts.append(part)
        lst = Path(tmp) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", a.vertical,
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest",
                        "-movflags", "+faststart", a.out], check=True)
    print("✓", a.out)


if __name__ == "__main__":
    main()
