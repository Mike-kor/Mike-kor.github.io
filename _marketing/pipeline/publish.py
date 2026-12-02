#!/usr/bin/env python3
"""승인된 쇼츠를 공식 API 로 게시한다 (Instagram Reels · Facebook 페이지 릴스 · Threads · X).

맥미니에서 실행 (표준 라이브러리만 사용):
  python3 _marketing/pipeline/publish.py tor-s001-upgrade --lang ko            # 미리보기(아무것도 안 올림)
  python3 _marketing/pipeline/publish.py tor-s001-upgrade --lang ko --go       # 실제 게시
  python3 _marketing/pipeline/publish.py --check                               # 키체인 항목·토큰 유효성 점검
  python3 _marketing/pipeline/publish.py --refresh                             # IG·Threads 장기 토큰 연장(60일)

규칙
- ledger.csv 에서 status 가 approved 인 쇼츠만 게시한다. 나머지는 거부.
- 토큰은 macOS 키체인(service=indang-publish)에서만 읽고, 화면·로그에 찍지 않는다.
    security add-generic-password -U -s indang-publish -a ig_token -w
- 영상은 공개 주소(video_url)로 넘긴다: _marketing/publish/<id>.<lang>.mp4 를 레포에 올려 두면
  raw.githubusercontent.com 주소가 생긴다. X 는 그 파일을 받아서 직접 업로드한다.
- 언어마다 따로 게시한다: --lang ko/en/ja 를 각각 돌리면 upload.<lang>.md 문구와 <id>.<lang>.mp4 로 올라가고,
  대장 칸에는 'ko:URL en:URL ja:URL' 처럼 언어별로 쌓인다.
- YouTube·TikTok 은 API 가 심사 전엔 비공개로만 올라가서 크롬 브라우저로 올린다(여기서 안 함).
"""
import argparse, base64, csv, hashlib, hmac, json, os, subprocess, sys, time, urllib.parse, urllib.request, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "_marketing/ledger.csv"
RAW = "https://raw.githubusercontent.com/Mike-kor/Mike-kor.github.io/master/_marketing/publish"
GRAPH = os.environ.get("META_GRAPH", "https://graph.instagram.com/v22.0")   # Instagram 로그인 방식. 페이스북 로그인 방식이면 graph.facebook.com
FB = "https://graph.facebook.com/v22.0"
THREADS = "https://graph.threads.net/v1.0"
X_API = "https://api.x.com"


# ------------------------------------------------------------------ 공통
def kc(name, required=True):
    r = subprocess.run(["security", "find-generic-password", "-s", "indang-publish", "-a", name, "-w"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        if required:
            raise KeyError(f"키체인에 {name} 이(가) 없습니다")
        return None
    return r.stdout.strip()


def kc_set(name, value):
    subprocess.run(["security", "add-generic-password", "-U", "-s", "indang-publish", "-a", name, "-w", value],
                   check=True, capture_output=True)


def http(method, url, data=None, headers=None, raw=None):
    body = raw if raw is not None else (urllib.parse.urlencode(data).encode() if data else None)
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            txt = r.read().decode() or "{}"
    except urllib.error.HTTPError as e:
        txt = e.read().decode()
        raise RuntimeError(f"{method} {url.split('?')[0]} → {e.code}: {txt[:300]}")
    return json.loads(txt)


def load_upload_text(short_id, lang, platform):
    """render_short.py 가 만든 upload.<lang>.md 에서 플랫폼 블록을 꺼낸다."""
    for base in (Path("/mnt/project-files/shorts"), ROOT / "_marketing/out"):
        p = base / short_id / f"upload.{lang}.md"
        if p.exists():
            md = p.read_text()
            if f"## {platform}" in md:
                blk = md.split(f"## {platform}", 1)[1].split("```", 2)[1]
                return blk.strip()
    import yaml  # 대안: short.yml 에서 직접
    for y in (ROOT / "_marketing/shorts").glob("*/*/short.yml"):
        s = yaml.safe_load(y.read_text())
        if s["id"] == short_id:
            u = s.get("upload", {}).get(platform) or s["upload"]["instagram"]
            t = lambda v: v.get(lang, v.get("ko", "")) if isinstance(v, dict) else (v or "")
            return "\n\n".join(x for x in (t(u.get("title")), t(u.get("text")), t(u.get("tags"))) if x)
    raise FileNotFoundError("업로드 문구를 찾을 수 없습니다")


def utm(text, platform):
    return text.replace("utm_source%3Dinstagram", f"utm_source%3D{platform}").replace("utm_source%3Dyoutube", f"utm_source%3D{platform}")


def wait_container(url, token, field="status_code", ok="FINISHED", tries=40):
    for _ in range(tries):
        st = http("GET", f"{url}?fields={field}&access_token={token}")
        if st.get(field) == ok:
            return
        if st.get(field) == "ERROR":
            raise RuntimeError(f"영상 처리 실패: {st}")
        time.sleep(6)
    raise TimeoutError("영상 처리 대기 시간 초과")


# ------------------------------------------------------------------ 채널
def post_instagram(video_url, caption):
    uid, tok = kc("ig_user_id"), kc("ig_token")
    c = http("POST", f"{GRAPH}/{uid}/media", {"media_type": "REELS", "video_url": video_url,
                                              "caption": caption, "share_to_feed": "true", "access_token": tok})
    wait_container(f"{GRAPH}/{c['id']}", tok)
    m = http("POST", f"{GRAPH}/{uid}/media_publish", {"creation_id": c["id"], "access_token": tok})
    link = http("GET", f"{GRAPH}/{m['id']}?fields=permalink&access_token={tok}").get("permalink")
    return link or f"instagram media {m['id']}"


def post_threads(video_url, text):
    uid, tok = kc("threads_user_id"), kc("threads_token")
    c = http("POST", f"{THREADS}/{uid}/threads", {"media_type": "VIDEO", "video_url": video_url,
                                                  "text": text[:500], "access_token": tok})
    wait_container(f"{THREADS}/{c['id']}", tok, field="status", ok="FINISHED")
    m = http("POST", f"{THREADS}/{uid}/threads_publish", {"creation_id": c["id"], "access_token": tok})
    link = http("GET", f"{THREADS}/{m['id']}?fields=permalink&access_token={tok}").get("permalink")
    return link or f"threads {m['id']}"


def post_facebook(video_url, text):
    pid, tok = kc("fb_page_id"), kc("fb_page_token")
    s = http("POST", f"{FB}/{pid}/video_reels", {"upload_phase": "start", "access_token": tok})
    vid = s["video_id"]
    http("POST", f"https://rupload.facebook.com/video-upload/v22.0/{vid}", raw=b"",
         headers={"Authorization": f"OAuth {tok}", "file_url": video_url})
    http("POST", f"{FB}/{pid}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
                                             "description": text, "access_token": tok})
    return f"https://www.facebook.com/reel/{vid}"


def _oauth1(method, url, params=None):
    ck, cs, at, ats = kc("x_api_key"), kc("x_api_secret"), kc("x_access_token"), kc("x_access_secret")
    q = lambda s: urllib.parse.quote(str(s), safe="~")
    o = {"oauth_consumer_key": ck, "oauth_nonce": uuid.uuid4().hex, "oauth_signature_method": "HMAC-SHA1",
         "oauth_timestamp": str(int(time.time())), "oauth_token": at, "oauth_version": "1.0"}
    allp = {**o, **(params or {})}
    base = "&".join([method, q(url), q("&".join(f"{q(k)}={q(v)}" for k, v in sorted(allp.items())))])
    sig = base64.b64encode(hmac.new(f"{q(cs)}&{q(ats)}".encode(), base.encode(), hashlib.sha1).digest()).decode()
    o["oauth_signature"] = sig
    return "OAuth " + ", ".join(f'{q(k)}="{q(v)}"' for k, v in o.items())


def post_x(video_url, text):
    data = urllib.request.urlopen(video_url, timeout=120).read()
    url = f"{X_API}/2/media/upload"
    init = {"command": "INIT", "media_type": "video/mp4", "total_bytes": str(len(data)), "media_category": "tweet_video"}
    r = http("POST", url, init, {"Authorization": _oauth1("POST", url, init)})
    mid = (r.get("data") or r).get("id") or r.get("media_id_string")
    chunk = 4 * 1024 * 1024
    for i in range(0, len(data), chunk):
        b = uuid.uuid4().hex
        fields = {"command": "APPEND", "media_id": mid, "segment_index": str(i // chunk)}
        body = b"".join(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode() for k, v in fields.items())
        body += f"--{b}\r\nContent-Disposition: form-data; name=\"media\"; filename=\"v.mp4\"\r\nContent-Type: application/octet-stream\r\n\r\n".encode()
        body += data[i:i + chunk] + f"\r\n--{b}--\r\n".encode()
        http("POST", url, raw=body, headers={"Authorization": _oauth1("POST", url),
                                             "Content-Type": f"multipart/form-data; boundary={b}"})
    fin = {"command": "FINALIZE", "media_id": mid}
    r = http("POST", url, fin, {"Authorization": _oauth1("POST", url, fin)})
    info = (r.get("data") or r).get("processing_info")
    while info and info.get("state") in ("pending", "in_progress"):
        time.sleep(info.get("check_after_secs", 5))
        st = {"command": "STATUS", "media_id": mid}
        r = http("GET", f"{url}?{urllib.parse.urlencode(st)}", headers={"Authorization": _oauth1("GET", url, st)})
        info = (r.get("data") or r).get("processing_info")
    turl = f"{X_API}/2/tweets"
    t = http("POST", turl, raw=json.dumps({"text": text[:280], "media": {"media_ids": [mid]}}).encode(),
             headers={"Authorization": _oauth1("POST", turl), "Content-Type": "application/json"})
    return f"https://x.com/i/web/status/{t['data']['id']}"


CHANNELS = {  # 대장 열 이름 → (함수, 업로드 문구 블록, utm_source)
    "instagram_url": (post_instagram, "instagram", "instagram"),
    "threads_url": (post_threads, "youtube", "threads"),     # 링크가 눌리는 곳은 플레이 링크가 든 문구
    "facebook_url": (post_facebook, "youtube", "facebook"),
    "x_url": (post_x, "tiktok", "x"),
}


# ------------------------------------------------------------------ 명령
def check():
    names = ["meta_app_id", "meta_app_secret", "ig_user_id", "ig_token", "fb_page_id", "fb_page_token",
             "threads_user_id", "threads_token", "x_api_key", "x_api_secret", "x_access_token", "x_access_secret"]
    for n in names:
        print(f"  {'✓' if kc(n, False) else '·'} {n}")
    for label, fn in (("Instagram", lambda: http("GET", f"{GRAPH}/me?fields=username&access_token={kc('ig_token')}")),
                      ("Threads", lambda: http("GET", f"{THREADS}/me?fields=username&access_token={kc('threads_token')}")),
                      ("Facebook 페이지", lambda: http("GET", f"{FB}/me?fields=name&access_token={kc('fb_page_token')}")),
                      ("X", lambda: http("GET", f"{X_API}/2/users/me", headers={"Authorization": _oauth1("GET", f"{X_API}/2/users/me")}))):
        try:
            r = fn()
            print(f"  ✓ {label}: {r.get('username') or r.get('name') or (r.get('data') or {}).get('username')}")
        except Exception as e:
            print(f"  ✗ {label}: {str(e)[:120]}")


def refresh():
    for name, url in (("ig_token", f"{GRAPH.rsplit('/', 1)[0]}/refresh_access_token?grant_type=ig_refresh_token"),
                      ("threads_token", f"https://graph.threads.net/refresh_access_token?grant_type=th_refresh_token")):
        tok = kc(name, False)
        if not tok:
            continue
        try:
            r = http("GET", f"{url}&access_token={tok}")
            kc_set(name, r["access_token"])
            print(f"  ✓ {name} 연장 ({int(r.get('expires_in', 0)) // 86400}일)")
        except Exception as e:
            print(f"  ✗ {name}: {str(e)[:120]}")


def lang_url(cell, lang):
    """대장 칸은 언어별 주소를 'ko:URL en:URL' 로 담는다. 접두어 없는 옛 주소는 ko 로 본다."""
    for part in (cell or "").split():
        k, _, v = part.partition(":") if part[:3] in ("ko:", "en:", "ja:") else ("ko", "", part)
        if k == lang:
            return v
    return ""


def set_lang_url(cell, lang, url):
    parts = [p for p in (cell or "").split() if (p[:3] if p[:3] in ("ko:", "en:", "ja:") else "ko:") != f"{lang}:"]
    return " ".join(parts + [f"{lang}:{url}"])


def publish(short_id, lang, go, only):
    rows = list(csv.DictReader(LEDGER.open()))
    row = next((r for r in rows if r["id"] == short_id), None)
    if not row:
        sys.exit(f"대장에 {short_id} 가 없습니다")
    if row["status"] not in ("approved", "posted"):
        sys.exit(f"[거부] {short_id} 상태가 '{row['status']}' 입니다. 대표 승인(approved) 뒤에만 게시합니다.")
    video_url = f"{RAW}/{short_id}.{lang}.mp4"
    for col, (fn, block, src) in CHANNELS.items():
        if only and src not in only:
            continue
        if lang_url(row.get(col), lang):
            print(f"  = {src}({lang}): 이미 게시됨 {lang_url(row[col], lang)}")
            continue
        text = utm(load_upload_text(short_id, lang, block), src)
        if src == "x":  # 짧은 문구 + 플레이 링크
            gy = (ROOT / "_marketing/games" / f"{row['game']}.yml").read_text().splitlines()
            play = next(l.split(": ", 1)[1].strip() for l in gy if l.strip().startswith("play:"))
            text = text.split("\n\n")[0] + "\n" + play + "&referrer=" + urllib.parse.quote(f"utm_source=x&utm_medium=shorts&utm_campaign={short_id}")
        if not go:
            print(f"  [미리보기] {src} ← {video_url}\n    {text[:90]!r}…")
            continue
        try:
            url = fn(video_url, text)
            row[col] = set_lang_url(row.get(col), lang, url)
            print(f"  ✓ {src}({lang}): {url}")
        except KeyError as e:
            print(f"  · {src}: 건너뜀 ({e})")
        except Exception as e:
            print(f"  ✗ {src}: {str(e)[:200]}")
    if go:
        row["status"] = "posted"
        with LEDGER.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        print("  대장(ledger.csv) 갱신. 커밋·푸시는 따로 하세요.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("short_id", nargs="?")
    ap.add_argument("--lang", default="ko")
    ap.add_argument("--go", action="store_true", help="실제로 게시 (없으면 미리보기만)")
    ap.add_argument("--only", help="instagram,threads,facebook,x 중 일부만")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()
    if a.check:
        check()
    elif a.refresh:
        refresh()
    elif a.short_id:
        publish(a.short_id, a.lang, a.go, set(a.only.split(",")) if a.only else None)
    else:
        ap.print_help()
