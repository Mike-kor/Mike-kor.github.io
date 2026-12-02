#!/usr/bin/env python3
"""voice_lines.py 가 뽑은 작업 목록(lines.json)을 Qwen3-TTS 로 읽어 wav 로 저장한다.

실행 (맥미니):
  python3 _marketing/pipeline/voice_lines.py <short.yml> > /tmp/lines.json
  $QWEN_TTS_PYTHON _marketing/pipeline/tts_qwen3.py /tmp/lines.json

  QWEN_TTS_PYTHON   qwen-tts 가 설치된 가상환경의 python (Python 3.11, torch, soundfile)
                    맥미니: /Volumes/ex512/github/trivia-pop/.venv_tts/bin/python3
  QWEN_TTS_MODEL    (선택) VoiceDesign 모델 경로 또는 HF id.
                    기본: Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (~/.cache/huggingface 에 받아 둔 것)
  ffmpeg            PATH 에 있어야 함 (말 속도·음량 정규화)

옵션:
  --only ko,ja      해당 언어만 / --scenes 1,3 해당 장면만 (다시 뽑을 때)
  --speed ko=1.1    언어별 말 속도 (atempo, 음높이 유지). 기본 1.0
  --seed ko=123     언어별 시드. 같은 시드 + 같은 style 이면 같은 목소리(화자)가 나온다.
                    한 줄만 바꾸려면 ko07=456 처럼 언어+장면번호.
  --device cpu|mps  기본 cpu (mps 는 빠르지만 일부 연산이 불안정할 수 있음)

모델: Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0). 고정 화자 목록 없이 `style`(말투 지시)
로 목소리를 만든다. 지원 언어: 한·영·일·중·독·불·러·포·서·이.
숫자: "+7", "33%" 같은 표기는 ko/ja 에서 읽는 소리로 바꿔 넣는다 (자막은 그대로).
출력: 모노 24kHz 16bit wav, 앞뒤 무음 0.1초 이내, -16 LUFS 근처로 정규화.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

LANG_NAME = {"ko": "korean", "en": "english", "ja": "japanese", "zh": "chinese",
             "de": "german", "fr": "french", "ru": "russian", "pt": "portuguese",
             "es": "spanish", "it": "italian"}
DEFAULT_MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"
DEFAULT_SEED = 20261202
SR_OUT = 24000
TARGET_LUFS = -16.0
EDGE_PAD_S = 0.08          # 앞뒤로 남겨 둘 무음 (0.1초 이내)


_JA_D = ["", "いち", "に", "さん", "よん", "ご", "ろく", "なな", "はち", "きゅう"]
_JA_100 = {1: "ひゃく", 3: "さんびゃく", 6: "ろっぴゃく", 8: "はっぴゃく"}
_JA_1000 = {1: "せん", 3: "さんぜん", 8: "はっせん"}
_KO_D = ["", "일", "이", "삼", "사", "오", "육", "칠", "팔", "구"]


def ja_num(n: int) -> str:
    if n == 0:
        return "ゼロ"
    if n >= 10000:
        return str(n)
    th, h, t, o = n // 1000, n // 100 % 10, n // 10 % 10, n % 10
    out = _JA_1000.get(th, _JA_D[th] + "せん") if th else ""
    out += _JA_100.get(h, _JA_D[h] + "ひゃく") if h else ""
    out += ("" if t == 1 else _JA_D[t]) + "じゅう" if t else ""
    return out + _JA_D[o]


def ko_num(n: int) -> str:
    if n == 0:
        return "영"
    if n >= 10000:
        return str(n)
    out = ""
    for unit, d in (("천", n // 1000), ("백", n // 100 % 10), ("십", n // 10 % 10)):
        if d:
            out += ("" if d == 1 else _KO_D[d]) + unit
    return out + _KO_D[n % 10]


# 모델이 자주 틀리게 읽는 낱말 → 읽는 소리 (자막은 그대로, TTS 입력만 바꿈)
READINGS = {
    "ja": {"押す派": "おすは", "我慢派": "がまんは", "帰還の書": "きかんのしょ"},
}


def speakable(text: str, lang: str) -> str:
    """TTS 가 잘못 읽기 쉬운 숫자·기호·낱말을 소리 나는 대로 바꾼다 (자막은 그대로)."""
    for src, dst in READINGS.get(lang, {}).items():
        text = text.replace(src, dst)
    if lang == "ja":
        text = re.sub(r"\+(\d+)", lambda m: "プラス" + ja_num(int(m.group(1))), text)
        text = re.sub(r"(\d+)\s*%", lambda m: ja_num(int(m.group(1))) + "パーセント", text)
        text = re.sub(r"\d+", lambda m: ja_num(int(m.group(0))), text)
    elif lang == "ko":
        text = re.sub(r"\+(\d+)", lambda m: "플러스 " + ko_num(int(m.group(1))), text)
        text = re.sub(r"(\d+)\s*%", lambda m: ko_num(int(m.group(1))) + " 퍼센트", text)
        text = re.sub(r"\d+", lambda m: ko_num(int(m.group(0))), text)
    return text


def kv(arg: str | None, cast):
    out = {}
    for part in (arg or "").split(","):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = cast(v.strip())
    return out


def trim_silence(audio: np.ndarray, sr: int, pad_s: float = EDGE_PAD_S) -> np.ndarray:
    """20ms 프레임 RMS 로 말소리 구간을 찾아 앞뒤 무음을 pad_s 만 남기고 자른다."""
    if audio.size == 0:
        return audio
    frame = max(1, int(0.02 * sr))
    n = len(audio) // frame
    if n == 0:
        return audio
    rms = np.sqrt(np.mean(audio[: n * frame].reshape(n, frame) ** 2, axis=1))
    thr = max(0.01, 0.06 * float(np.percentile(rms, 95)))
    active = np.where(rms > thr)[0]
    if active.size == 0:
        return audio
    pad = int(pad_s * sr)
    start = max(0, active[0] * frame - pad)
    end = min(len(audio), (active[-1] + 1) * frame + pad)
    out = audio[start:end].copy()
    fade = min(len(out) // 4, int(0.005 * sr))   # 끝 클릭 방지
    if fade > 0:
        out[:fade] *= np.linspace(0.0, 1.0, fade, dtype=out.dtype)
        out[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=out.dtype)
    return out


def ffmpeg_finish(raw_wav: Path, out_wav: Path, speed: float) -> None:
    """말 속도(atempo) → -16 LUFS 로 음량 맞춤(고정 게인 + 피크 리미터) → 모노 24k 16bit wav.

    짧은 클립은 loudnorm 이 동적 모드로 빠져 목표에서 벗어나므로, ebur128 로 잰
    통합 음량 차이만큼 볼륨을 올리고 alimiter 로 피크(-1.5 dBTP 근처)만 잡는다.
    """
    ff = shutil.which("ffmpeg")
    if not ff:
        raise SystemExit("ffmpeg 가 PATH 에 없습니다")
    pre = f"atempo={max(0.5, min(2.0, speed)):.3f}," if abs(speed - 1.0) > 1e-3 else ""
    probe = subprocess.run([ff, "-hide_banner", "-nostats", "-i", str(raw_wav),
                            "-af", pre + "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    lines = [ln.split() for ln in probe.stderr.splitlines() if ln.strip().startswith("I:")]
    gain = TARGET_LUFS - float(lines[-1][1]) if lines else 0.0
    gain = max(-20.0, min(30.0, gain))
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-y", "-i", str(raw_wav),
                    "-af", f"{pre}volume={gain:.2f}dB,alimiter=limit=0.84:level=false",
                    "-ac", "1", "-ar", str(SR_OUT), "-c:a", "pcm_s16le", str(out_wav)], check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="lines.json → Qwen3-TTS wav")
    ap.add_argument("lines", help="voice_lines.py 출력 JSON")
    ap.add_argument("--model", default=os.environ.get("QWEN_TTS_MODEL", DEFAULT_MODEL))
    ap.add_argument("--only", default="", help="언어 필터, 예: ko,ja")
    ap.add_argument("--scenes", default="", help="장면 번호 필터, 예: 1,3")
    ap.add_argument("--speed", default="", help="언어별 속도, 예: ko=1.1,en=1.05")
    ap.add_argument("--seed", default="", help=f"언어별 시드 (기본 {DEFAULT_SEED})")
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args()

    items = json.loads(Path(a.lines).read_text())
    langs = {x for x in a.only.split(",") if x}
    scenes = {int(x) for x in a.scenes.split(",") if x}
    items = [it for it in items if (not langs or it["lang"] in langs) and (not scenes or it["scene"] in scenes)]
    speeds, seeds = kv(a.speed, float), kv(a.seed, int)
    if not items:
        print("할 일이 없습니다", file=sys.stderr)
        return 0

    import soundfile as sf
    import torch
    from qwen_tts.inference.qwen3_tts_model import Qwen3TTSModel

    print(f"[load] {a.model} ({a.device})", file=sys.stderr, flush=True)
    model = Qwen3TTSModel.from_pretrained(a.model, device_map=a.device)

    report = []
    with tempfile.TemporaryDirectory() as td:
        for it in items:
            lang = it["lang"]
            seed = seeds.get(f"{lang}{it['scene']:02}", seeds.get(lang, DEFAULT_SEED))
            torch.manual_seed(seed)                # 같은 시드·지시문 → 같은 목소리
            wavs, sr = model.generate_voice_design(
                text=speakable(it["text"], lang), instruct=it.get("style") or None,
                language=LANG_NAME.get(lang, lang), non_streaming_mode=True)
            audio = wavs[0]
            if isinstance(audio, torch.Tensor):
                audio = audio.float().cpu().numpy()
            audio = np.asarray(audio, dtype=np.float32)
            if audio.ndim == 2:
                audio = audio[0]
            audio = trim_silence(audio, sr)
            raw = Path(td) / f"{lang}_{it['scene']:02}.wav"
            sf.write(raw, audio, sr)
            out = Path(it["out"])
            ffmpeg_finish(raw, out, speeds.get(lang, 1.0))
            info = sf.info(out)
            dur = info.frames / info.samplerate
            report.append({"lang": lang, "scene": it["scene"], "out": str(out),
                           "duration_s": round(dur, 2), "text": it["text"]})
            print(f"[ok] {lang} {it['scene']:02} {dur:5.2f}s  {it['text']}", file=sys.stderr, flush=True)
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
