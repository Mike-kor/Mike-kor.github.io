#!/usr/bin/env python3
"""스토어 스크린샷(1080x1920) 만들기: 위쪽 문구 띠 + 실제 게임 녹화 프레임.

  python3 _marketing/pipeline/store_shots.py _marketing/games/mukgeom-store-shots.yml --out /mnt/project-files/kits --langs ko,en

yml 형식: game, name{lang}, shots[ {file, clip{lang}, at{lang}, title{lang}, sub{lang}} ]
clip 경로는 레포 루트 기준. 프레임은 ffmpeg 로 뽑는다. 폰트는 fetch_fonts.sh 캐시.
kits/<game>-<lang>/screenshots/ 에 01~NN.png 와 00-all-preview.jpg 를 쓴다.
"""
import argparse, os, subprocess, tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
HEAD = 380
ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = Path(os.environ.get("FONT_DIR", Path.home() / ".cache/indang-shorts/fonts"))
FONT = {"ko": "NotoSansKR.ttf", "en": "NotoSansKR.ttf", "ja": "NotoSansJP.ttf"}


def font(lang, size, weight):
    f = ImageFont.truetype(str(FONT_DIR / FONT.get(lang, "NotoSansKR.ttf")), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def fit_font(draw, text, lang, size, weight, max_w):
    while size > 30:
        f = font(lang, size, weight)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(lang, size, weight)


def grab(clip, at, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(clip),
                    "-frames:v", "1", str(out)], check=True)
    return Image.open(out).convert("RGB")


def make(shot, lang, name, tmp):
    im = Image.new("RGB", (W, H), "#1a1210")
    d = ImageDraw.Draw(im)
    top, bot = (0x4a, 0x2c, 0x24), (0x26, 0x17, 0x13)
    for y in range(HEAD):  # 문구 띠 그라데이션
        k = y / HEAD
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    d.text((40, 48), name, font=font(lang, 32, 400), fill="#b8924a", anchor="lm")
    title, sub = shot["title"][lang], shot["sub"][lang]
    d.text((W // 2, 142), title, font=fit_font(d, title, lang, 92, 500, W - 80),
           fill="#f6ecd2", anchor="mm", stroke_width=2, stroke_fill="#1a0e0a")
    d.text((W // 2, 262), sub, font=fit_font(d, sub, lang, 50, 500, W - 100),
           fill="#d0402f", anchor="mm")
    frame = grab(ROOT / shot["clip"][lang], shot["at"][lang], Path(tmp) / f"{lang}-{shot['file']}.png")
    fw, fh = 846, 1504
    frame = frame.resize((fw, fh), Image.LANCZOS)
    x, y = (W - fw) // 2, HEAD + 8
    im.paste(frame, (x, y))
    d.rectangle([x - 3, y - 3, x + fw + 2, y + fh + 2], outline="#b8924a", width=3)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langs", default="ko,en")
    a = ap.parse_args()
    spec = yaml.safe_load(open(a.spec, encoding="utf-8"))
    for lang in a.langs.split(","):
        out = Path(a.out) / f"{spec['game']}-{lang}" / "screenshots"
        out.mkdir(parents=True, exist_ok=True)
        ims = []
        with tempfile.TemporaryDirectory() as tmp:
            for s in spec["shots"]:
                im = make(s, lang, spec["name"][lang], tmp)
                im.save(out / f"{s['file']}.png", optimize=True)
                ims.append(im)
        pw = 360
        sheet = Image.new("RGB", (pw * len(ims), 640), "#000")
        for i, im in enumerate(ims):
            sheet.paste(im.resize((pw, 640), Image.LANCZOS), (i * pw, 0))
        sheet.save(out / "00-all-preview.jpg", quality=88)
        print(out)


if __name__ == "__main__":
    main()
