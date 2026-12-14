#!/usr/bin/env python3
"""가로형 홍보 이미지: 장점 헤드라인 + 실제 게임 녹화 프레임 2~3장.

  python3 _marketing/pipeline/promo_banners.py _marketing/games/mukgeom-v2-banners.yml --out /mnt/project-files/kits --langs ko,en,ja

yml: game, name{lang}, cta{lang}, theme{...}, sizes[[w,h],...], banners[ {file, bg{clip,at}, frames[{clip,at}], head{lang}, sub{lang}, chips{lang:[...]}} ]
clip 은 {lang} 이 들어간 경로 틀 (예: _marketing/captures/mukgeom-v2/{lang}/01-cave-entry.mp4), at 은 숫자 또는 {lang: 숫자}.
kits/<game>-<lang>/banners/<file>-<w>x<h>.png 를 쓴다.
"""
import sys, argparse, os, subprocess, tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = Path(os.environ.get("FONT_DIR", Path.home() / ".cache/indang-shorts/fonts"))
HEAD_FONT = {"ko": ("BlackHanSans-Regular.ttf", None), "en": ("BlackHanSans-Regular.ttf", None), "ja": ("NotoSansJP.ttf", 900)}
BODY_FONT = {"ko": "NotoSansKR.ttf", "en": "NotoSansKR.ttf", "ja": "NotoSansJP.ttf"}


def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONT_DIR / name), size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def head_font(lang, size):
    n, w = HEAD_FONT.get(lang, HEAD_FONT["en"])
    return font(n, size, w)


def body_font(lang, size, weight=600):
    return font(BODY_FONT.get(lang, "NotoSansKR.ttf"), size, weight)


def at_of(v, lang):
    return v.get(lang, v.get("ko")) if isinstance(v, dict) else v


def grab(spec, lang, tmp, cache):
    clip = ROOT / at_of(spec["clip"], lang).format(lang=lang)  # clip 도 {lang: 경로} 가능
    at = at_of(spec["at"], lang)
    key = (str(clip), at)
    if key not in cache:
        out = Path(tmp) / f"f{len(cache)}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(clip), "-frames:v", "1", str(out)], check=True)
        if not out.exists():  # at 이 클립 길이를 넘으면 마지막 프레임
            print(f"  ! {clip.name} {at}s 프레임 없음 → 마지막 프레임", file=sys.stderr)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", str(clip), "-frames:v", "1", str(out)], check=True)
        cache[key] = Image.open(out).convert("RGB")
    return cache[key]


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def fit(draw, text, mk, size, max_w, min_size=20):
    while size > min_size:
        f = mk(size)
        if max(draw.textlength(line, font=f) for line in text.split("\n")) <= max_w:
            return f
        size -= 2
    return mk(min_size)


def make(b, lang, spec, W, H, tmp, cache):
    th = spec["theme"]
    # 배경: 게임 화면을 크게 흐리게 + 왼쪽을 먹색으로
    bg = cover(grab(b["bg"], lang, tmp, cache), W, H).filter(ImageFilter.GaussianBlur(max(W, H) // 60))
    im = Image.blend(bg, Image.new("RGB", (W, H), th["bg"]), 0.55).convert("RGBA")
    shade = Image.new("RGBA", (W, H))
    sd = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(235 * max(0.0, 1 - x / (W * 0.72)) ** 0.8)
        sd.line([(x, 0), (x, H)], fill=(8, 6, 5, a))
    im.alpha_composite(shade)
    d = ImageDraw.Draw(im)
    u = H / 1080  # 1080 기준 비율

    # 오른쪽: 게임 화면 카드
    frames = [grab(f, lang, tmp, cache) for f in b["frames"]]
    lw = max(2, int(3 * u))

    def put(card_im, x, y, w2, h2):
        if th.get("pixel"):  # 픽셀아트는 원래 크기로 줄였다가 nearest
            card = card_im.resize(tuple(th["pixel"]), Image.NEAREST).resize((w2, h2), Image.NEAREST).convert("RGBA")
        else:
            card = card_im.resize((w2, h2), Image.LANCZOS).convert("RGBA")
        glow = Image.new("RGBA", (w2 + 40, h2 + 40), (0, 0, 0, 0))
        ImageDraw.Draw(glow).rectangle([20, 20, w2 + 20, h2 + 20], fill=(0, 0, 0, 200))
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)), (x - 20, y - 14))
        im.alpha_composite(card, (x, y))
        d.rectangle([x - 2, y - 2, x + w2 + 1, y + h2 + 1], outline=th["frame"], width=lw)

    if frames[0].width > frames[0].height:  # 가로 게임: 큰 화면 1장 + 작은 화면 1장 겹치기
        w1 = int(W * 0.55)
        h1 = int(w1 * frames[0].height / frames[0].width)
        if h1 > H * 0.8:
            h1 = int(H * 0.8); w1 = int(h1 * frames[0].width / frames[0].height)
        x1, y1 = W - w1 - int(40 * u), int(H * 0.09)
        put(frames[0], x1, y1, w1, h1)
        if len(frames) > 1:
            w2 = int(w1 * 0.5); h2 = int(w2 * frames[1].height / frames[1].width)
            put(frames[1], x1 - int(w2 * 0.28), min(H - h2 - int(30 * u), y1 + h1 - int(h2 * 0.45)), w2, h2)
            first_x = x1 - int(w2 * 0.28)
        else:
            first_x = x1
        xs = [x1]
    else:  # 세로 게임: 세로 카드 2~3장 (가운데가 크고 앞)
        fh = int(H * 0.86)
        fw = int(fh * 9 / 16)
        n = len(frames)
        gap = int(fw * 0.62)
        right = W - int(36 * u)
        xs = [right - fw - gap * (n - 1 - i) for i in range(n)]
        order = list(range(n)) if n < 3 else [0, 2, 1]
        for i in order:
            scale = 1.0 if (n < 3 and i == n - 1) or (n >= 3 and i == 1) else 0.88
            w2, h2 = int(fw * scale), int(fh * scale)
            put(frames[i], xs[i] + (fw - w2) // 2, (H - h2) // 2, w2, h2)

    # 왼쪽: 문구
    left = int(70 * u)
    text_w = xs[0] - left - int(40 * u)
    y = int(80 * u)
    d.text((left, y), spec["name"][lang], font=body_font(lang, int(34 * u), 500), fill=th["name"], anchor="lt")
    y += int(78 * u)
    head = b["head"][lang]
    hf = fit(d, head, lambda s: head_font(lang, s), int(118 * u), text_w)
    hl = hf.size * 1.18
    for line in head.split("\n"):
        d.text((left, y), line, font=hf, fill=th["title"], stroke_width=max(2, int(4 * u)), stroke_fill="#000000")
        y += int(hl)
    y += int(14 * u)
    sub = b["sub"][lang]
    mk = lambda s: body_font(lang, s, 700)
    sf = fit(d, sub, mk, int(46 * u), text_w, min_size=int(34 * u))
    if d.textlength(sub, font=sf) > text_w:  # 너무 길면 두 줄로
        words = sub.split(" ")
        best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))), default=1)
        sub = " ".join(words[:best]) + "\n" + " ".join(words[best:])
        sf = fit(d, sub, mk, int(46 * u), text_w, min_size=int(22 * u))
    for line in sub.split("\n"):
        d.text((left, y), line, font=sf, fill=th["sub"], stroke_width=max(1, int(2 * u)), stroke_fill="#000000")
        y += int(sf.size * 1.3)
    y += int(sf.size * 0.3)
    # 장점 칩
    chips = b.get("chips", {}).get(lang, [])
    if chips and H >= 600:
        cf = body_font(lang, int(32 * u), 600)
        cx = left
        for c in chips:
            tw = d.textlength(c, font=cf)
            pw, ph = int(tw + 44 * u), int(cf.size * 1.7)
            if cx + pw > left + text_w:
                cx = left
                y += ph + int(14 * u)
            d.rounded_rectangle([cx, y, cx + pw, y + ph], radius=ph // 2, fill=(20, 14, 11, 230), outline=th["frame"], width=max(1, int(2 * u)))
            d.text((cx + pw / 2, y + ph / 2), c, font=cf, fill=th["title"], anchor="mm")
            cx += pw + int(14 * u)
        y += int(cf.size * 1.7) + int(30 * u)
    # 다운로드 버튼
    cta = spec["cta"][lang]
    bf = body_font(lang, int(36 * u), 800)
    tw = d.textlength(cta, font=bf)
    bw, bh = int(tw + 70 * u), int(bf.size * 1.9)
    by = min(H - bh - int(60 * u), max(y, H - bh - int(150 * u)))
    d.rounded_rectangle([left, by, left + bw, by + bh], radius=int(10 * u), fill=th["sub"])
    d.text((left + bw / 2, by + bh / 2), cta, font=bf, fill="#fff8ec", anchor="mm")
    return im.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langs", default="ko,en,ja")
    a = ap.parse_args()
    spec = yaml.safe_load(open(a.spec, encoding="utf-8"))
    for lang in a.langs.split(","):
        out = Path(a.out) / f"{spec['game']}-{lang}" / "banners"
        out.mkdir(parents=True, exist_ok=True)
        cache = {}
        with tempfile.TemporaryDirectory() as tmp:
            for b in spec["banners"]:
                for W, H in spec["sizes"]:
                    make(b, lang, spec, W, H, tmp, cache).save(out / f"{b['file']}-{W}x{H}.png", optimize=True)
        print(out)


if __name__ == "__main__":
    main()
