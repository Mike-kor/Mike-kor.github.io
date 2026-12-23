#!/usr/bin/env python3
"""출시 대기 신작 프레스 키트 생성기.
_marketing/kits/<kit>/<lang>/ 원본에서 /press/ 아래 공개용 JPG·썸네일·ZIP·index.html 을 만든다.
아이콘은 assets/app-icons/<slug>.png 가 있으면 사용한다.
실행: python3 _marketing/press/build.py  (레포 루트에서)
"""
import json, os, re, zipfile, html, glob
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
KITS = os.path.join(ROOT, '_marketing', 'kits')
OUT = os.path.join(ROOT, 'press')
GAMES = json.load(open(os.path.join(os.path.dirname(__file__), 'games.json')))
LANG_LABEL = {'ko': '한국어', 'en': 'English', 'ja': '日本語'}
SIZE_RE = re.compile(r'^(\d\d-[a-z0-9-]+?)-(\d+x\d+)\.png$')


def save_jpg(src, dst, quality=90, width=None):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = Image.open(src).convert('RGB')
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if dst.endswith('.webp'):
        im.save(dst, 'WEBP', quality=quality, method=4)
    else:
        im.save(dst, 'JPEG', quality=quality, optimize=False, progressive=True)


def build_game(g):
    slug = g['slug']
    g['assets'] = {}
    icon = os.path.join(ROOT, g['icon'].lstrip('/')) if g.get('icon') else os.path.join(ROOT, 'assets', 'app-icons', slug + '.png')
    g['icon'] = '/' + os.path.relpath(icon, ROOT) if os.path.exists(icon) else ''
    g['portfolio'] = g.get('art') or f'/assets/promotions/{slug}-portfolio.webp'
    g['play'] = f"https://play.google.com/store/apps/details?id={g['package']}"
    for lang in g.get('langs', []):
        kit = os.path.join(KITS, g['kit'], lang)
        dst = os.path.join(OUT, slug, lang)
        banners = {}
        bdir = os.path.join(kit, 'banners')
        for f in (sorted(os.listdir(bdir)) if os.path.isdir(bdir) else []):
            m = SIZE_RE.match(f)
            if not m:
                continue
            key, size = m.groups()
            save_jpg(os.path.join(kit, 'banners', f), os.path.join(dst, 'banners', f'{key}-{size}.jpg'), 92)
            banners.setdefault(key, []).append(size)
            if size == '1920x1080':
                save_jpg(os.path.join(kit, 'banners', f), os.path.join(dst, 'thumbs', f'{key}.webp'), 80, 960)
        shots = []
        srcs = sorted(glob.glob(os.path.join(kit, g['shots'], '*.png')))
        if not srcs and g.get('capture'):
            srcs = [f for f in sorted(glob.glob(os.path.join(ROOT, '_marketing', 'captures', g['capture'], 'shots', '*.jpg')))
                    if 'SENSITIVE' not in f][:8]
        for f in srcs:
            name = os.path.splitext(os.path.basename(f))[0]
            save_jpg(f, os.path.join(dst, 'screenshots', name + '.jpg'), 90)
            save_jpg(f, os.path.join(dst, 'thumbs', 'shot-' + name + '.webp'), 78, 640)
            w, h = Image.open(f).size
            shots.append({'name': name, 'w': w, 'h': h})
        zpath = os.path.join(OUT, slug, f'{slug}-press-kit-{lang}.zip')
        with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_STORED) as z:
            for sub in ('banners', 'screenshots'):
                for f in (sorted(os.listdir(os.path.join(dst, sub))) if os.path.isdir(os.path.join(dst, sub)) else []):
                    z.write(os.path.join(dst, sub, f), f'{slug}-{lang}/{sub}/{f}')
            if g['icon']:
                z.write(icon, f'{slug}-{lang}/icon' + os.path.splitext(icon)[1])
            z.writestr(f'{slug}-{lang}/README.txt', readme(g, lang))
        g['assets'][lang] = {
            'banners': [{'key': k, 'sizes': sorted(v, key=lambda s: -int(s.split('x')[0]))} for k, v in banners.items()],
            'shots': shots,
            'zip': f'/press/{slug}/{slug}-press-kit-{lang}.zip',
            'zipMB': round(os.path.getsize(zpath) / 1048576, 1),
        }
    return g


def readme(g, lang):
    yt = g['youtube'].get(lang)
    lines = [f"{g['name']} ({g['en']})" if g['en'] else g['name'], '',
             g['desc'], '', f"Android package: {g['package']}", f"Google Play: {g['play']}" + ('' if g['stage'] == 'live' else ' (정식 출시 후 열림)')]
    if yt:
        lines.append(f'Trailer (YouTube): https://youtu.be/{yt}')
    lines += [f"Press page: https://mike-kor.github.io/press/#{g['slug']}", 'Contact: indangsoft@gmail.com', '',
              'banners/ : 가로형 홍보 이미지 (1920x1080 / 1200x628 SNS / 1024x500 Play 그래픽)',
              'screenshots/ : 게임 스크린샷']
    if g.get('note'):
        lines += ['', g['note']]
    return '\n'.join(lines) + '\n'


def e(s):
    return html.escape(s, quote=True)


def yt_block(g, lang, cls=''):
    vid = g['youtube'].get(lang)
    if not vid:
        return ''
    v = ' is-vertical' if g.get('vertical') else ''
    banners = g['assets'].get(lang, {}).get('banners')
    poster = (f'/press/{g["slug"]}/{lang}/thumbs/{banners[0]["key"]}.webp' if banners and not g.get('vertical')
              else f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg')
    return (f'<button type="button" class="yt-lite{v} {cls}" data-yt="{vid}" aria-label="{e(g["name"])} 트레일러 재생">'
            f'<img src="{poster}" alt="" loading="lazy"><span class="yt-play" aria-hidden="true"></span></button>')


def game_section(i, g):
    slug = g['slug']
    langs = g.get('langs', [])
    title_en = f'<small>{e(g["en"])}</small>' if g['en'] else ''
    icon = (f'<img class="pk-icon" src="{g["icon"]}" alt="{e(g["name"])} 아이콘" width="72" height="72" loading="lazy">'
            if g['icon'] else '<span class="pk-icon pk-icon-missing" aria-hidden="true">ICON</span>')
    tabs = ''
    if len(langs) > 1:
        tabs = '<div class="pk-langs" role="group" aria-label="자료 언어">' + ''.join(
            f'<button type="button" data-lang="{l}" aria-pressed="{str(j == 0).lower()}">{LANG_LABEL[l]}</button>'
            for j, l in enumerate(langs)) + '</div>'
    panes = ''
    for j, lang in enumerate(langs):
        a = g['assets'][lang]
        base = f'/press/{slug}/{lang}'
        bann = ''.join(
            f'<figure class="pk-banner"><a href="{base}/banners/{b["key"]}-1920x1080.jpg" target="_blank" rel="noopener">'
            f'<img src="{base}/thumbs/{b["key"]}.webp" alt="{e(g["name"])} 홍보 배너 {b["key"][3:]}" loading="lazy" width="960" height="540"></a>'
            f'<figcaption>' + ''.join(f'<a href="{base}/banners/{b["key"]}-{s}.jpg" download>{s}</a>' for s in b['sizes']) +
            '</figcaption></figure>' for b in a['banners'])
        shots = ''.join(
            f'<a class="pk-shot{" is-tall" if s["h"] > s["w"] else ""}" href="{base}/screenshots/{s["name"]}.jpg" target="_blank" rel="noopener">'
            f'<img src="{base}/thumbs/shot-{s["name"]}.webp" alt="{e(g["name"])} 스크린샷 {k + 1}" loading="lazy"></a>'
            for k, s in enumerate(a['shots']))
        yt = g['youtube'].get(lang)
        trailer = ''
        if yt:
            trailer = (f'<div class="pk-trailer">{yt_block(g, lang)}<p>트레일러 · <a href="https://youtu.be/{yt}" target="_blank" rel="noopener">youtu.be/{yt}</a>'
                       f'<button type="button" class="pk-copy" data-copy="https://youtu.be/{yt}">링크 복사</button></p></div>')
        panes += (f'<div class="pk-pane" data-pane="{lang}"{"" if j == 0 else " hidden"}>{trailer}'
                  f'<h4>가로형 홍보 이미지 <span>{len(a["banners"])}종 · 크기별 다운로드</span></h4><div class="pk-banners">{bann}</div>'
                  f'<h4>스크린샷 <span>{len(a["shots"])}장 · 원본 해상도</span></h4><div class="pk-shots">{shots}</div>'
                  f'<a class="pk-zip" href="{a["zip"]}" download>{LANG_LABEL[lang]} 자료 한 번에 받기 (ZIP · {a["zipMB"]}MB) ↓</a></div>')
    if not langs:
        panes = (f'<div class="pk-pane"><figure class="pk-banner pk-banner-solo"><img src="{g["portfolio"]}" alt="{e(g["name"])} 공식 배너" loading="lazy" width="820" height="400">'
                 f'<figcaption><a href="{g["portfolio"]}" download>{g.get("artSize", "820x400")}</a></figcaption></figure>'
                 '<p class="pk-pending">트레일러·고해상도 배너·스크린샷은 준비되는 대로 이 자리에 추가됩니다.</p></div>')
    facts = (f'<dl class="pk-facts"><div><dt>플랫폼</dt><dd>Android (Google Play)</dd></div>'
             f'<div><dt>패키지</dt><dd><code>{e(g["package"])}</code></dd></div>'
             f'<div><dt>상태</dt><dd>{"Google Play 출시 중" if g["stage"] == "live" else "정식 출시 준비 중"}</dd></div>'
             f'<div><dt>언어 자료</dt><dd>{" · ".join(LANG_LABEL[l] for l in langs) or "준비 중"}</dd></div></dl>')
    note = f'<p class="pk-note">{e(g["note"])}</p>' if g.get('note') else ''
    return (f'<section class="pk-game" id="{slug}"><header class="pk-head"><span class="pk-no">{i:02d}</span>{icon}'
            f'<div><p class="pk-genre">{e(g["genre"])}</p><h3>{e(g["name"])}{title_en}</h3><p class="pk-desc">{e(g["desc"])}</p></div></header>'
            f'<div class="pk-body"><aside>{facts}<a class="pk-play" href="{g["play"]}" target="_blank" rel="noopener">Google Play 페이지 ↗</a>'
            f'<button type="button" class="pk-copy" data-copy="https://mike-kor.github.io/press/#{slug}">이 게임 자료 링크 복사</button>{note}{tabs}</aside>'
            f'<div class="pk-main">{panes}</div></div></section>')


def page(games):
    def short(n):
        return e(re.split(r'[:(]', n)[0].strip())
    live = [g for g in games if g['stage'] == 'live']
    up = [g for g in games if g['stage'] != 'live']
    nav = ''.join(f'<a href="#{g["slug"]}">{short(g["name"])}</a>' for g in live) + \
        '<a class="jump-sep" href="#upcoming">출시 예정 ↓</a>'
    body = (f'<h2 class="pk-group" id="live">Google Play 출시 중 <span>{len(live)}종</span></h2>' +
            ''.join(game_section(i + 1, g) for i, g in enumerate(live)) +
            f'<h2 class="pk-group" id="upcoming">출시 예정 신작 <span>{len(up)}종 · 정식 출시 준비 중</span></h2>' +
            ''.join(game_section(i + 1, g) for i, g in enumerate(up)))
    tpl = open(os.path.join(os.path.dirname(__file__), 'template.html'), encoding='utf-8').read()
    return tpl.replace('{{NAV}}', nav).replace('{{GAMES}}', body).replace('{{LIVE}}', str(len(live))).replace('{{UP}}', str(len(up)))


def main():
    games = [build_game(dict(g)) for g in GAMES]
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page(games))
    showcase = [{k: g[k] for k in ('slug', 'name', 'en', 'genre', 'desc', 'icon', 'portfolio', 'youtube', 'stage', 'play')} |
                {'vertical': bool(g.get('vertical')),
                 'banners': [f'/press/{g["slug"]}/ko/thumbs/{b["key"]}.webp' for b in g['assets'].get('ko', {}).get('banners', [])]}
                for g in games]
    json.dump(showcase, open(os.path.join(OUT, 'showcase.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', len(games))


if __name__ == '__main__':
    main()
