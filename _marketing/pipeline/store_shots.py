#!/usr/bin/env python3
"""스토어 스크린샷(1080x1920) 만들기: 위쪽 문구 띠 + 실제 게임 녹화 프레임.

  python3 _marketing/pipeline/store_shots.py _marketing/games/mukgeom-store-shots.yml --out /mnt/project-files/kits --langs ko,en

yml 형식: game, name{lang}, theme{bg,top,bot,name,title,stroke,sub,frame}(선택), layout: landscape(선택, 1920x1080), shots[ {file, clip{lang}, at{lang}, title{lang}, sub{lang}} ]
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


THEME = {"bg": "#1a1210", "top": "#4a2c24", "bot": "#261713", "name": "#b8924a",
         "title": "#f6ecd2", "stroke": "#1a0e0a", "sub": "#d0402f", "frame": "#b8924a"}


def rgb(h):
    return tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))


def make(shot, lang, name, tmp, theme=THEME, landscape=False):
    if landscape:
        return make_land(shot, lang, name, tmp, theme)
    im = Image.new("RGB", (W, H), theme["bg"])
    d = ImageDraw.Draw(im)
    top, bot = rgb(theme["top"]), rgb(theme["bot"])
    for y in range(HEAD):  # 문구 띠 그라데이션
        k = y / HEAD
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    d.text((40, 48), name, font=font(lang, 32, 400), fill=theme["name"], anchor="lm")
    title, sub = shot["title"][lang], shot["sub"][lang]
    d.text((W // 2, 142), title, font=fit_font(d, title, lang, 92, 500, W - 80),
           fill=theme["title"], anchor="mm", stroke_width=2, stroke_fill=theme["stroke"])
    d.text((W // 2, 262), sub, font=fit_font(d, sub, lang, 50, 500, W - 100),
           fill=theme["sub"], anchor="mm")
    frame = grab(ROOT / shot["clip"][lang], shot["at"][lang], Path(tmp) / f"{lang}-{shot['file']}.png")
    fw, fh = 846, 1504
    if frame.width > frame.height:  # 가로 화면 게임: 폭에 맞추고 세로 가운데
        fh = round(fw * frame.height / frame.width)
    if theme.get("pixel"):  # 픽셀아트: 원래 해상도로 줄였다가 정수배 nearest
        base = tuple(theme["pixel"])
        k = min(fw // base[0], fh // base[1])
        fw, fh = base[0] * k, base[1] * k
        frame = frame.resize(base, Image.NEAREST).resize((fw, fh), Image.NEAREST)
    else:
        frame = frame.resize((fw, fh), Image.LANCZOS)
    x, y = (W - fw) // 2, HEAD + 8 + (1504 - fh) // 2
    im.paste(frame, (x, y))
    d.rectangle([x - 3, y - 3, x + fw + 2, y + fh + 2], outline=theme["frame"], width=3)
    return im


def make_land(shot, lang, name, tmp, theme):
    """가로 게임용 1920x1080: 위 문구 띠 220 + 아래 실제 화면."""
    LW, LH, LHEAD = 1920, 1080, 220
    im = Image.new("RGB", (LW, LH), theme["bg"])
    d = ImageDraw.Draw(im)
    top, bot = rgb(theme["top"]), rgb(theme["bot"])
    for y in range(LHEAD):
        k = y / LHEAD
        d.line([(0, y), (LW, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    d.text((36, 34), name, font=font(lang, 28, 400), fill=theme["name"], anchor="lm")
    title, sub = shot["title"][lang], shot["sub"][lang]
    d.text((LW // 2, 100), title, font=fit_font(d, title, lang, 84, 500, LW - 160),
           fill=theme["title"], anchor="mm", stroke_width=2, stroke_fill=theme["stroke"])
    d.text((LW // 2, 178), sub, font=fit_font(d, sub, lang, 44, 500, LW - 200), fill=theme["sub"], anchor="mm")
    frame = grab(ROOT / shot["clip"][lang], shot["at"][lang], Path(tmp) / f"{lang}-{shot['file']}.png")
    fh = LH - LHEAD - 24
    fw = round(fh * frame.width / frame.height)
    frame = frame.resize((fw, fh), Image.LANCZOS)
    x, y = (LW - fw) // 2, LHEAD + 8
    im.paste(frame, (x, y))
    d.rectangle([x - 3, y - 3, x + fw + 2, y + fh + 2], outline=theme["frame"], width=3)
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
                im = make(s, lang, spec["name"][lang], tmp, {**THEME, **spec.get("theme", {})},
                          spec.get("layout") == "landscape")
                im.save(out / f"{s['file']}.png", optimize=True)
                ims.append(im)
        pw, ph = (360, 640) if ims[0].height > ims[0].width else (480, 270)
        sheet = Image.new("RGB", (pw * len(ims), ph), "#000")
        for i, im in enumerate(ims):
            sheet.paste(im.resize((pw, ph), Image.LANCZOS), (i * pw, 0))
        sheet.save(out / "00-all-preview.jpg", quality=88)
        print(out)


if __name__ == "__main__":
    main()
