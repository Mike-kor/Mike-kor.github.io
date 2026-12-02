#!/usr/bin/env python3
"""완성된 쇼츠를 언어별로 한곳에 모은다 (다른 곳 홍보용 꺼내 쓰기 창고).

  python3 _marketing/pipeline/build_library.py            # 기본: /mnt/project-files/shorts → /mnt/project-files/shorts-by-language

결과
  shorts-by-language/
    INDEX.md                      언어별 목록 (게임·쇼츠·상태·유튜브 주소·파일)
    ko/<게임id>/<쇼츠id>.mp4 .srt .thumb.jpg .upload.md
    en/...  ja/...
원본(shorts/<id>/)은 그대로 두고 복사만 한다. 바뀐 파일만 다시 복사하므로 새 쇼츠 렌더 후 다시 돌리면 된다.
"""
import argparse, csv, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MK = ROOT / "_marketing"
LANGS = ("ko", "en", "ja")
LANG_NAME = {"ko": "한국어", "en": "English", "ja": "日本語"}


def game_map():
    """쇼츠 id → 게임 id, 게임 id → 언어별 이름."""
    sid2game, names = {}, {}
    for y in MK.glob("shorts/*/*/short.yml"):
        m = re.search(r"^id:\s*(\S+)", y.read_text(), re.M)
        if m:
            sid2game[m.group(1).strip("'\"")] = y.parent.parent.name
    for g in MK.glob("games/*.yml"):
        line = next((l for l in g.read_text().splitlines() if l.startswith("name:")), "")
        names[g.stem] = {k: v.strip().strip("'\"") for k, v in re.findall(r"(ko|en|ja):\s*([^,}]+)", line)}
    return sid2game, names


def ledger():
    p = MK / "ledger.csv"
    return {r["id"]: r for r in csv.DictReader(p.open())} if p.exists() else {}


def yt_url(cell, lang):
    for part in (cell or "").split():
        k, _, v = part.partition(":") if part[:3] in ("ko:", "en:", "ja:") else ("ko", "", part)
        if k == lang:
            return v
    return ""


def copy(src, dst):
    if src.exists() and not (dst.exists() and dst.stat().st_size == src.stat().st_size
                             and dst.stat().st_mtime >= src.stat().st_mtime):
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def main(src, out):
    sid2game, names = game_map()
    led = ledger()
    rows = {l: [] for l in LANGS}
    for d in sorted(p for p in src.iterdir() if p.is_dir()):
        sid = d.name
        game = sid2game.get(sid) or (led.get(sid) or {}).get("game") or "etc"
        for lang in LANGS:
            mp4 = d / f"{sid}.{lang}.mp4"
            if not mp4.exists():
                continue
            gdir = out / lang / game
            copy(mp4, gdir / f"{sid}.mp4")
            copy(d / f"{sid}.{lang}.srt", gdir / f"{sid}.srt")
            copy(d / f"thumb.{lang}.jpg", gdir / f"{sid}.thumb.jpg")
            copy(d / f"upload.{lang}.md", gdir / f"{sid}.upload.md")
            r = led.get(sid, {})
            rows[lang].append((names.get(game, {}).get(lang) or game, game, sid,
                               r.get("status", "-"), yt_url(r.get("youtube_url"), lang)))
    lines = ["# 쇼츠 창고 (언어별)", "",
             "다른 곳에 홍보할 때 여기서 꺼내 쓰세요. 폴더: `<언어>/<게임>/<쇼츠id>.mp4` + `.srt`(자막) + `.thumb.jpg`(썸네일) + `.upload.md`(제목·설명·태그·링크).",
             "상태가 `posted`/`approved` 가 아닌 것은 아직 대표 승인 전이라 외부 게시 금지.", ""]
    for lang in LANGS:
        lines += [f"## {LANG_NAME[lang]} (`{lang}/`)", "", "| 게임 | 쇼츠 | 상태 | 유튜브 | 영상 |", "|---|---|---|---|---|"]
        for name, game, sid, st, yt in rows[lang]:
            lines.append(f"| {name} | {sid} | {st} | {yt or '-'} | [{sid}.mp4]({lang}/{game}/{sid}.mp4) |")
        lines.append("")
    out.mkdir(parents=True, exist_ok=True)
    (out / "INDEX.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="/mnt/project-files/shorts")
    ap.add_argument("--out", default="/mnt/project-files/shorts-by-language")
    a = ap.parse_args()
    main(Path(a.src), Path(a.out))
