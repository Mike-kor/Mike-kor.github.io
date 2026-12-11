#!/usr/bin/env python3
"""INDANG SOFT 쇼츠 렌더러 (게임 공통)

short.yml(시나리오) 하나로 언어별 세로 쇼츠 mp4 + 자막(srt) + 썸네일 + 업로드 문구를 만든다.

  python3 _marketing/pipeline/render_short.py _marketing/shorts/<game>/<id>/short.yml \
      --out /mnt/project-files/shorts --langs ko,en,ja

필요: python3, numpy, pillow, pyyaml, ffmpeg. 폰트는 fetch_fonts.sh 로 캐시에 받는다.
게임별 사실(기능·링크)은 _marketing/games/<game>.yml 에서 읽고, 시나리오의
`claims` 가 그 파일의 facts id 와 맞지 않으면 렌더를 거부한다(없는 기능 홍보 방지).
"""
import argparse, json, math, os, subprocess, sys, wave
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
ROOT = Path(__file__).resolve().parents[2]  # 레포 루트
FONT_DIR = Path(os.environ.get("FONT_DIR", Path.home() / ".cache/indang-shorts/fonts"))
FONTS = {
    "display": {"ko": "BlackHanSans-Regular.ttf", "en": "BlackHanSans-Regular.ttf", "ja": "NotoSansJP.ttf"},
    "body": {"ko": "NotoSansKR.ttf", "en": "NotoSansKR.ttf", "ja": "NotoSansJP.ttf"},
}


# ---------------------------------------------------------------- 유틸
def font(kind, lang, size, weight=None):
    name = FONTS[kind].get(lang, FONTS[kind]["en"])
    f = ImageFont.truetype(str(FONT_DIR / name), size)
    if name.startswith("NotoSans") and not weight:
        weight = 900  # 가변 폰트는 기본이 Regular → 자막은 굵게
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def tr(v, lang):
    """다국어 값: 문자열이면 그대로, dict면 언어별(없으면 ko)."""
    if isinstance(v, dict):
        return v.get(lang) or v.get("ko") or ""
    return v or ""


def resolve(p, base):
    p = Path(p)
    for cand in (base / p, ROOT / p):
        if cand.exists():
            return cand
    return None


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def wrap(text, f, max_w, draw):
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textlength(test, font=f) <= max_w or not cur:
                cur = test
            else:
                lines.append(cur)
                cur = w
        # 한 단어(한글 붙은 문장)가 너무 길면 글자 단위로 자른다
        while draw.textlength(cur, font=f) > max_w and len(cur) > 1:
            i = len(cur)
            while i > 1 and draw.textlength(cur[:i], font=f) > max_w:
                i -= 1
            lines.append(cur[:i])
            cur = cur[i:]
        lines.append(cur)
    return lines


def text_block(text, lang, size, color="#ffffff", kind="display", max_w=W - 140,
               stroke=10, stroke_color="#111522", hl=None, hl_color="#ffd477", plate=None):
    """외곽선 있는 자막 이미지. hl 에 들어간 줄은 강조색."""
    if kind == "display" and lang != "ja":  # BlackHanSans 에 '…' 글자가 없어 빈칸으로 나옴
        text = text.replace("…", "...")
        hl = [h.replace("…", "...") for h in hl] if hl else hl
    f = font(kind, lang, size, 900 if kind == "body" else None)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(text, f, max_w, tmp)
    lh = int(size * 1.22)
    widths = [int(tmp.textlength(l, font=f)) for l in lines]
    bw, bh = max(widths) + stroke * 2 + 40, lh * len(lines) + stroke * 2 + 30
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if plate:
        d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=36, fill=plate)
    y = stroke + 12
    for l, lw in zip(lines, widths):
        c = hl_color if (hl and any(h in l for h in hl)) else color
        d.text(((bw - lw) // 2, y), l, font=f, fill=c, stroke_width=stroke, stroke_fill=stroke_color)
        y += lh
    return im


def paste_center(frame, im, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


# ---------------------------------------------------------------- 배경
class ImageBG:
    """정지 이미지에 천천히 줌/패닝(켄 번즈)."""

    def __init__(self, path, dur, move="zoom_in", focus=(0.5, 0.5), blur_fill=True, zoom=1.0):
        src = Image.open(path).convert("RGB")
        self.dur, self.move, self.focus, self.zoom = dur, move, focus, zoom
        # 세로 화면을 덮도록 1.18배 여유
        s = max(W / src.width, H / src.height) * 1.18
        self.big = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
        self.fill = None
        if blur_fill and src.width / src.height > 1.0:  # 가로/정사각 이미지는 흐린 배경 + 원본 카드
            s2 = W / src.width * 0.94
            self.card = src.resize((int(src.width * s2), int(src.height * s2)), Image.LANCZOS)
            self.fill = self.big.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.55))

    def frame(self, t):
        p = ease(t / self.dur)
        if self.fill is not None:
            z = 1.0 + 0.05 * p
            bg = self.fill.crop(((self.fill.width - W) // 2, (self.fill.height - H) // 2,
                                 (self.fill.width - W) // 2 + W, (self.fill.height - H) // 2 + H)).copy()
            c = self.card.resize((int(self.card.width * z), int(self.card.height * z)), Image.LANCZOS)
            bg.paste(c, ((W - c.width) // 2, (H - c.height) // 2))
            return bg
        z = {"zoom_in": 1.0 + 0.12 * p, "zoom_out": 1.12 - 0.12 * p}.get(self.move, 1.0) * self.zoom
        box_w, box_h = min(self.big.width, W * 1.15 / z), min(self.big.height, H * 1.15 / z)
        fx, fy = self.focus
        if self.move == "pan_left":
            fx = 0.62 - 0.24 * p
        elif self.move == "pan_right":
            fx = 0.38 + 0.24 * p
        elif self.move == "pan_down":
            fy = 0.35 + 0.3 * p
        cx = min(max(fx * self.big.width, box_w / 2), self.big.width - box_w / 2)
        cy = min(max(fy * self.big.height, box_h / 2), self.big.height - box_h / 2)
        return self.big.resize((W, H), Image.BILINEAR, box=(cx - box_w / 2, cy - box_h / 2, cx + box_w / 2, cy + box_h / 2))


class VideoBG:
    """실제 플레이 녹화 클립. 세로로 꽉 채우거나(cover) 흐린 배경 위에 얹는다(fit)."""

    def __init__(self, path, dur, start=0.0, fit="cover", speed=1.0, end=None, zoom=1.0, focus=(0.5, 0.5)):
        """end: 원본 클립에서 여기까지만 쓰고, 장면이 더 길면 마지막 프레임에서 멈춘다(다음 장면 내용이 새어 나오지 않게).
        zoom/focus: cover 에서 화면을 zoom 배 확대해 focus(가로·세로 0~1) 근처를 잘라 보여 준다(작은 UI·행성 키우기)."""
        self.dur = dur
        length = dur * speed + 0.5
        if end is not None:
            length = min(length, max(0.1, end - start))
        vf = {
            "cover": f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
            "fit": (f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,"
                    f"eq=brightness=-0.18[bg];[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
                    f"[bg][fg]overlay=(W-w)/2:(H-h)/2"),
        }[fit]
        if fit == "fit" and zoom and zoom > 1.0:   # 가로 영상: 가운데 띠로 놓되 zoom 배 키워 양옆을 잘라 낸다
            fw = int(W * zoom) // 2 * 2
            fx = focus[0]
            vf = vf.replace(f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg]",
                            f"[b]scale={fw}:-2,crop={W}:ih:{max(0, min(fw - W, int(fw * fx - W / 2)))}:0[fg]")
            if focus[1] != 0.5:   # 띠의 세로 위치 (0~1)
                vf = vf.replace("overlay=(W-w)/2:(H-h)/2", f"overlay=(W-w)/2:(H-h)*{focus[1]}")
        if fit == "cover" and zoom and zoom > 1.0:
            zw, zh = int(W * zoom) // 2 * 2, int(H * zoom) // 2 * 2
            fx, fy = focus
            vf += (f",scale={zw}:{zh},crop={W}:{H}:{max(0, min(zw - W, int(zw * fx - W / 2)))}:"
                   f"{max(0, min(zh - H, int(zh * fy - H / 2)))}")
        if speed != 1.0:
            vf = f"setpts=PTS/{speed}," + vf
        cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(path), "-t", str(length),
               "-filter_complex" if fit == "fit" else "-vf", vf + f",fps={FPS}" if fit != "fit" else vf + f",fps={FPS}",
               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
        self.last = Image.new("RGB", (W, H), "#11192d")

    def frame(self, t):
        buf = self.p.stdout.read(W * H * 3)
        if len(buf) == W * H * 3:
            self.last = Image.frombuffer("RGB", (W, H), buf)
        return self.last.copy()

    def close(self):
        self.p.kill()


class ColorBG:
    def __init__(self, color="#11192d", dur=1):
        top = Image.new("RGB", (W, H), color)
        g = Image.linear_gradient("L").resize((W, H))
        self.im = Image.composite(Image.new("RGB", (W, H), "#05070d"), top, g.point(lambda v: int(v * 0.6)))

    def frame(self, t):
        return self.im.copy()


# ---------------------------------------------------------------- 오버레이 위젯
def draw_meter(frame, spec, t, dur, lang):
    """게이지 연출(예: 가방 무게). 수치는 연출용이며 게임 UI 를 흉내 내지 않는다."""
    p = ease(t / max(0.01, dur * spec.get("fill_time", 0.8)))
    v = spec["from"] + (spec["to"] - spec["from"]) * p
    x0, y0, bw, bh = 140, spec.get("y", 1340), W - 280, 64
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle([x0 - 8, y0 - 8, x0 + bw + 8, y0 + bh + 8], 40, fill=(10, 14, 26, 220))
    col = "#7be3a1" if v < 70 else ("#ffd477" if v < 90 else "#ff6b5b")
    d.rounded_rectangle([x0, y0, x0 + int(bw * v / 100), y0 + bh], 32, fill=col)
    f = font("display", lang, 46)
    label = f"{tr(spec.get('label'), lang)}  {int(v)}%"
    tw = d.textlength(label, font=f)
    d.text((W / 2 - tw / 2, y0 - 78), label, font=f, fill="#ffffff", stroke_width=8, stroke_fill="#111522")
    if v >= 90 and int(t * 6) % 2 == 0:
        d.rounded_rectangle([x0 - 8, y0 - 8, x0 + bw + 8, y0 + bh + 8], 40, outline="#ff6b5b", width=6)


def draw_choice(frame, spec, t, lang):
    """두 갈래 선택 버튼(투표 유도). selected 가 있으면 중간 이후 강조."""
    d = ImageDraw.Draw(frame)
    f = font("display", lang, 58)
    opts = [tr(o, lang) for o in spec["options"]]
    y = spec.get("y", 1300)
    for i, o in enumerate(opts):
        a = ease((t - 0.15 * i) / 0.3)
        if a <= 0:
            continue
        x0 = 110 if i == 0 else W // 2 + 15
        x1 = W // 2 - 15 if i == 0 else W - 110
        sel = spec.get("selected") == i and t > spec.get("select_at", 99)
        fill = "#ffd477" if sel else (27, 41, 71, 235)
        d.rounded_rectangle([x0, y, x1, y + 170], 34, fill=fill, outline="#ffd477", width=5)
        tw = d.textlength(o, font=f)
        d.text(((x0 + x1) / 2 - tw / 2, y + 50), o, font=f, fill="#211b11" if sel else "#ffffff")


def brand_bug(icon, name, lang):
    im = Image.new("RGBA", (W, 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if icon:
        ic = Image.open(icon).convert("RGBA").resize((84, 84), Image.LANCZOS)
        m = Image.new("L", ic.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, 83, 83], 22, fill=255)
        im.paste(ic, (48, 30), m)
    d.text((150, 46), name, font=font("display", lang, 44), fill="#ffffff", stroke_width=6, stroke_fill="#111522")
    return im


# ---------------------------------------------------------------- 오디오
def load_wav(path):
    """wav 를 mono float32 / SR 로 읽는다 (ffmpeg 로 변환해 어떤 포맷이든 허용)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def synth_audio(total, cues, bgm, out, voices=()):
    n = int(total * SR)
    mix = np.zeros(n, np.float32)
    t = np.arange(n) / SR
    if bgm and bgm.get("synth"):
        # 판타지풍 4화음 패드 + 아르페지오 (저작권 걱정 없는 자체 합성)
        bpm = bgm.get("bpm", 112)
        beat = 60 / bpm
        prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
        hz = lambda m: 440 * 2 ** ((m - 69) / 12)
        bar = beat * 4
        for i in range(int(total / bar) + 1):
            ch = prog[i % 4]
            s, e = int(i * bar * SR), min(n, int((i + 1) * bar * SR))
            if s >= n:
                break
            tt = t[s:e] - i * bar
            env = np.minimum(1, tt / 0.3) * np.exp(-tt * 0.25)
            pad = sum(np.sin(2 * np.pi * hz(m - 12) * tt) for m in ch) / 3
            mix[s:e] += 0.16 * pad * env
            for k in range(8):  # 8분음표 아르페지오
                ss = s + int(k * beat / 2 * SR)
                if ss >= e:
                    break
                ln = min(int(0.35 * SR), n - ss)
                at = np.arange(ln) / SR
                note = ch[[0, 1, 2, 1][k % 4]] + 12
                pl = np.sin(2 * np.pi * hz(note) * at) * np.exp(-at * 9)
                pl += 0.3 * np.sin(4 * np.pi * hz(note) * at) * np.exp(-at * 14)
                mix[ss:ss + ln] += 0.11 * pl
            # 킥
            for k in range(4):
                ss = s + int(k * beat * SR)
                ln = min(int(0.18 * SR), n - ss)
                if ln <= 0:
                    continue
                at = np.arange(ln) / SR
                mix[ss:ss + ln] += 0.22 * np.sin(2 * np.pi * (50 + 80 * np.exp(-at * 30)) * at) * np.exp(-at * 18)
        mix *= bgm.get("volume", 0.8)
        fade = int(0.6 * SR)
        mix[-fade:] *= np.linspace(1, 0, fade)
    # 내레이션: 목소리가 나오는 동안 배경음을 낮춘다(덕킹)
    vo = np.zeros(n, np.float32)
    for at, path in voices:
        v = load_wav(path)
        s = int(at * SR)
        ln = min(len(v), n - s)
        if ln > 0:
            vo[s:s + ln] += v[:ln] / (np.max(np.abs(v)) or 1) * 0.9
    if voices:
        env = np.convolve((np.abs(vo) > 0.02).astype(np.float32), np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
        mix *= 1 - 0.65 * np.clip(env * 3, 0, 1)
    rng = np.random.default_rng(7)
    for at, kind in cues:
        s = int(at * SR)
        if s >= n:
            continue
        if kind == "whoosh":
            ln = int(0.35 * SR)
            x = rng.standard_normal(ln).astype(np.float32)
            x = np.convolve(x, np.ones(12) / 12, "same")
            env = np.sin(np.linspace(0, np.pi, ln))
            snd = 0.5 * x * env
        elif kind == "ding":
            ln = int(0.8 * SR)
            a = np.arange(ln) / SR
            snd = 0.35 * (np.sin(2 * np.pi * 1318 * a) + 0.5 * np.sin(2 * np.pi * 1976 * a)) * np.exp(-a * 5)
        elif kind == "boom":
            ln = int(0.7 * SR)
            a = np.arange(ln) / SR
            snd = 0.8 * np.sin(2 * np.pi * (40 + 90 * np.exp(-a * 8)) * a) * np.exp(-a * 4)
        elif kind == "alarm":
            ln = int(0.9 * SR)
            a = np.arange(ln) / SR
            snd = 0.22 * np.sign(np.sin(2 * np.pi * 880 * a)) * (np.sin(2 * np.pi * 6 * a) > 0)
        elif kind == "pop":
            ln = int(0.12 * SR)
            a = np.arange(ln) / SR
            snd = 0.4 * np.sin(2 * np.pi * (600 + 900 * a / 0.12) * a) * np.exp(-a * 30)
        else:
            continue
        ln = min(len(snd), n - s)
        mix[s:s + ln] += snd[:ln]
    peak = np.max(np.abs(mix)) or 1
    mix = np.tanh(mix / peak * 1.2) * (0.55 if voices else 0.85) + vo
    mix = np.clip(mix, -0.98, 0.98)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- 메인 렌더
def srt_time(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def check_claims(short, game):
    facts = {f["id"] for f in game.get("facts", [])}
    bad = [c for c in short.get("claims", []) if c not in facts]
    if bad:
        sys.exit(f"[거부] 시나리오의 claims {bad} 가 games/{short['game']}.yml facts 에 없습니다. 근거부터 등록하세요.")


def render(short_path, out_root, lang, preview=False, use_voice=True):
    base = short_path.parent
    short = yaml.safe_load(short_path.read_text())
    game = yaml.safe_load((ROOT / "_marketing/games" / f"{short['game']}.yml").read_text())
    check_claims(short, game)
    out_dir = Path(out_root) / short["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    icon = resolve(game["assets"]["icon"], base)
    bug = brand_bug(icon, tr(game["name"], lang), lang)

    scenes, t0, cues, subs, voices = [], 0.0, [], [], []
    vdir = base / short.get("voice_dir", "voice") / lang
    for idx, sc in enumerate(short["scenes"], 1):
        d = float(sc["dur"])
        vfile = vdir / f"{idx:02}.wav"
        if use_voice and sc.get("voice") and vfile.exists():
            vat = float(sc.get("voice_at", 0.12))
            vlen = len(load_wav(vfile)) / SR
            d = max(d, vat + vlen + 0.25)  # 목소리가 길면 장면을 늘린다
            voices.append((t0 + vat, vfile))
        scenes.append((t0, d, sc))
        for s in ([sc["sfx"]] if isinstance(sc.get("sfx"), str) else sc.get("sfx", [])):
            name, _, off = s.partition("@")  # "boom@1.4" = 장면 시작 1.4초 뒤
            cues.append((t0 + float(off or 0), name))
        if sc.get("voice") or sc.get("caption"):
            subs.append((t0, t0 + d, tr(sc.get("voice") or sc["caption"], lang).replace("\n", " ")))
        t0 += d
    total = t0

    wav = out_dir / f"_{lang}.wav"
    synth_audio(total, cues, short.get("bgm"), wav, voices)
    if voices:
        print(f"  ♪ 내레이션 {len(voices)}개 ({lang})")
    mp4 = out_dir / f"{short['id']}.{lang}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset",
                           "veryfast" if preview else "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(mp4)],
                          stdin=subprocess.PIPE)
    thumb_done = False
    for (st, d, sc) in scenes:
        bgspec = sc.get("bg", {})
        if any(k in bgspec for k in ("ko", "en", "ja")):  # 언어별 배경: bg: {ko: {...}, en: {...}, ja: {...}}
            bgspec = bgspec.get(lang) or bgspec.get("ko") or {}
        if "video" in bgspec and resolve(bgspec["video"], base):
            bg = VideoBG(resolve(bgspec["video"], base), d, bgspec.get("start", 0), bgspec.get("fit", "cover"),
                         bgspec.get("speed", 1.0), bgspec.get("end"), bgspec.get("zoom", 1.0),
                         tuple(bgspec.get("focus", (0.5, 0.5))))
        elif "image" in bgspec or "fallback_image" in bgspec:
            img = resolve(bgspec.get("image") or bgspec.get("fallback_image"), base) or resolve(bgspec.get("fallback_image", ""), base)
            if "video" in bgspec:  # 실제 플레이 녹화가 아직 없으면 일러스트로 대체하고 화면에 표시
                print(f"  ! 영상 {bgspec['video']} 없음 → 대체 이미지 사용", file=sys.stderr)
                sc = dict(sc, note=sc.get("note") or {"ko": "이미지: 홍보 일러스트", "en": "Image: promotional illustration", "ja": "画像：プロモーションイラスト"})
            bg = ImageBG(img, d, bgspec.get("move", "zoom_in"), tuple(bgspec.get("focus", (0.5, 0.5))),
                         zoom=bgspec.get("zoom", 1.0))
        else:
            bg = ColorBG(bgspec.get("color", "#11192d"))
        cap = None
        if sc.get("caption"):
            cs = sc.get("caption_style", {})
            cap = text_block(tr(sc["caption"], lang), lang, cs.get("size", 92 if lang != "ja" else 80),
                             hl=[tr(h, lang) for h in sc.get("highlight", [])] or None,
                             plate=(10, 14, 26, 170) if cs.get("plate") else None)
        sub = text_block(tr(sc["sub"], lang), lang, 50, kind="body", stroke=7,
                         plate=(10, 14, 26, 170) if sc.get("caption_style", {}).get("plate") else None) if sc.get("sub") else None
        big = text_block(tr(sc["big"], lang), lang, sc.get("big_size", 190 if lang != "ja" else 150), color="#ffd477", stroke=14) if sc.get("big") else None
        note = text_block(tr(sc["note"], lang), lang, 30, kind="body", stroke=4, color="#d7dbe6") if sc.get("note") else None
        nframes = int(round(d * FPS))
        for i in range(nframes):
            t = i / FPS
            fr = bg.frame(t).convert("RGBA")
            # 상하단 그라데이션(가독성)
            if not sc.get("clean"):
                shade = Image.new("RGBA", (W, H))
                g = np.zeros((H, 1), np.uint8)
                g[:520, 0] = np.linspace(150, 0, 520)
                g[-620:, 0] = np.linspace(0, 190, 620)
                shade.putalpha(Image.fromarray(np.repeat(g, W, 1)))
                fr.alpha_composite(shade)
            pos = sc.get("pos_y") or {"top": 360, "center": H // 2, "bottom": 1480}[sc.get("pos", "top")]
            if cap and t >= sc.get("caption_at", 0):
                pop = ease((t - sc.get("caption_at", 0)) / 0.18)
                paste_center(fr, cap, W / 2, pos, 0.8 + 0.2 * pop, pop)
            if big and t >= sc.get("big_at", 0):
                k = ease((t - sc.get("big_at", 0)) / 0.25)
                paste_center(fr, big, W / 2, sc.get("big_y", H // 2 - 40), 1.6 - 0.6 * k, k)
            if sub:
                a = ease((t - 0.25) / 0.25)
                if a > 0:
                    paste_center(fr, sub, W / 2, pos + cap.height / 2 + 70 if cap else pos, 1, a)
            if sc.get("meter"):
                draw_meter(fr, sc["meter"], t, d, lang)
            if sc.get("choice"):
                draw_choice(fr, sc["choice"], t, lang)
            if note:
                fr.alpha_composite(note, (W - note.width - 24, H - note.height - 220))
            if not sc.get("hide_brand"):
                fr.alpha_composite(bug, (0, 70))
            if sc.get("cta"):
                k = ease((t - 0.2) / 0.3)
                if k > 0:
                    cta = text_block(tr(sc["cta"], lang), lang, 58, color="#211b11", stroke=0,
                                     plate=(255, 212, 119, 255))
                    paste_center(fr, cta, W / 2, 1560 + (1 - k) * 60, 1, k)
            if sc.get("thumbnail") and not thumb_done and t >= sc.get("thumb_at", d / 2):
                fr.convert("RGB").save(out_dir / f"thumb.{lang}.jpg", quality=90)
                thumb_done = True
            ff.stdin.write(fr.convert("RGB").tobytes())
        if isinstance(bg, VideoBG):
            bg.close()
    ff.stdin.close()
    ff.wait()
    wav.unlink()
    with open(out_dir / f"{short['id']}.{lang}.srt", "w") as f:
        for k, (a, b, s) in enumerate(subs, 1):
            f.write(f"{k}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n\n")
    # 업로드 문구(게시는 사람이 승인한 뒤에만)
    up = short.get("upload", {})
    links = game["links"]
    md = [f"# {short['id']} · {lang}", "", f"길이 {total:.1f}초 · 상태: **승인 대기** (ledger.csv 에서 approved 로 바꾼 뒤 게시)", ""]
    for plat in ("youtube", "instagram", "tiktok", "x", "threads"):
        if plat not in up:
            continue
        u = up[plat]
        utm = f"utm_source={plat}&utm_medium=shorts&utm_campaign={short['id']}"
        link = links["play"] + "&referrer=" + utm.replace("=", "%3D").replace("&", "%26")
        md += [f"## {plat}", "", "```", tr(u.get("title", ""), lang), "", tr(u.get("text", ""), lang).replace("{link}", link),
               "", " ".join(tr(u.get("tags", ""), lang).split()), "```", ""]
    (out_dir / f"upload.{lang}.md").write_text("\n".join(md))
    print(f"✓ {mp4} ({total:.1f}s)")
    return mp4


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("short")
    ap.add_argument("--out", default=str(ROOT / "_marketing/out"))
    ap.add_argument("--langs", default="ko")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--no-voice", action="store_true", help="내레이션 없이 렌더")
    a = ap.parse_args()
    for lg in a.langs.split(","):
        render(Path(a.short).resolve(), a.out, lg.strip(), a.preview, not a.no_voice)
