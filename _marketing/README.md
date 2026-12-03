# INDANG SOFT 마케팅 스튜디오 (`_marketing/`)

게임마다 따로 만들지 않고, **모든 인당소프트 게임이 같이 쓰는 쇼츠 공장**입니다.
`_`로 시작하는 폴더라 홈페이지(GitHub Pages)에는 공개되지 않습니다.

```
_marketing/
  games/<게임>.yml          게임별 '확인된 사실' 카드 (기능·링크·에셋·홍보 각도)
  shorts/<게임>/<id>/short.yml   쇼츠 시나리오 (장면·자막 3개 국어·효과음·업로드 문구)
  pipeline/render_short.py  시나리오 → 언어별 세로 mp4 + srt + 썸네일 + 업로드 문구
  pipeline/fetch_fonts.sh   무료 폰트(OFL) 캐시 받기
  capture/CAPTURE_SPEC.md   게임 프로젝트와의 촬영 협업 규격
  captures/<게임>/          실제 플레이 녹화 클립·스크린샷·game-facts.md·inventory.md(타임코드)
  ledger.csv                콘텐츠 대장 (상태·승인·게시 링크·성과)
```

결과물(mp4 등 완성본)은 레포가 아니라 프로젝트 공유폴더 `/mnt/project-files/shorts/<id>/` 에 둡니다.
렌더가 끝나면 `python3 _marketing/pipeline/build_library.py` 로 **언어별 창고** `/mnt/project-files/shorts-by-language/<ko|en|ja>/<게임>/` 를 갱신합니다(목록은 `INDEX.md`). 다른 곳 홍보용 영상·자막·썸네일·문구는 여기서 꺼내 씁니다.
실제 플레이 녹화(540x960 압축본)와 스크린샷은 `captures/<게임>/` 에 둡니다. 게임당 30MB 안팎으로 유지하고, 원본 고화질은 맥미니 `~/Movies/indang-shorts-capture/` 에 있습니다.
`captures/<게임>/game-facts.md` 는 게임 소스에서 확인한 기능·수치(근거 파일 경로 포함), `inventory.md` 는 클립별 타임코드입니다.

## 하루 운영 흐름

1. **각도 고르기**: `games/<게임>.yml` 의 `angles`(성장·성취·경쟁심·호기심·이득) 중 하나, 지난 성과(ledger) 참고.
2. **시나리오 쓰기**: `shorts/<게임>/<id>/short.yml`. 첫 2초에 가장 바쁜 화면 + 질문형 훅, 마지막은 댓글 투표 유도.
   `claims` 에는 `games/<게임>.yml` facts 의 id 만 쓸 수 있고, 없으면 렌더가 거부됩니다(없는 기능 홍보 방지).
3. **촬영 소스**: 장면별 `bg.video` 에 실제 플레이 녹화를 연결. 녹화가 아직 없으면 `fallback_image` 로 대신하고
   화면에 "이미지: 홍보 일러스트" 표기가 자동으로 붙습니다.
4. **렌더**:
   ```bash
   bash _marketing/pipeline/fetch_fonts.sh
   python3 _marketing/pipeline/render_short.py _marketing/shorts/tome-of-return/s001-upgrade/short.yml \
       --out /mnt/project-files/shorts --langs ko,en,ja
   ```
   → `<id>.<lang>.mp4`, `<id>.<lang>.srt`, `thumb.<lang>.jpg`, `upload.<lang>.md`(플랫폼별 제목·설명·태그·UTM 링크)
5. **승인**: 대표님이 mp4 를 보고 OK → `ledger.csv` 의 status 를 `approved` 로. **승인 전에는 절대 게시하지 않습니다.**
6. **게시**: 승인된 것만 YouTube Shorts / Instagram Reels / TikTok 에 올리고 게시 링크를 ledger 에 기록.
7. **성과 수집**: 게시 후 1일·7일에 조회수·평균 시청 비율·좋아요·댓글, Play Console 의 utm_campaign 별 설치를 ledger 에 기록.
8. **반영**: 성과가 좋은 각도·훅 형태를 다음 시나리오에 재사용, 나쁜 건 이유를 ledger `notes` 에 남김.

## 승인이 필요한 일 (사람이 직접 OK)

| 일 | 이유 |
|---|---|
| SNS·유튜브 게시 | 외부 공개, 되돌리기 어려움 |
| 게임 레포 코드 수정 (촬영 모드 추가 등) | 상용 코드 |
| 유료 광고·유료 TTS/음악/API | 비용 발생 |
| 새 사실(facts) 등록 | 근거 확인 필요 |

## 지켜야 할 원칙

- 실제 게임 화면이 아닌 이미지는 "홍보 일러스트"로 표기. 없는 기능·확인 안 된 수치·순위 금지.
- "1인 개발", "1인 인디" 표현 쓰지 않기. 안드로이드(Google Play) 게임임을 분명히.
- 광고 티보다 밈·공감·질문. 게임 이름과 링크는 마지막에.
- **설명 언어 = 게임 화면 언어.** en/ja 판은 게임을 그 언어로 바꿔 찍은 화면(`captures/<게임>/en/`, `ja/`)으로만 만든다. 그 언어를 지원하지 않는 게임은 그 언어판을 만들지 않는다.
- 링크는 늘 플랫폼별 UTM(`utm_source=<플랫폼>&utm_medium=shorts&utm_campaign=<id>`).

## 시나리오에 쓰는 연출 키

`bg.video`(+`start`, `end`: 그 시점 이후는 정지 화면, `zoom`·`focus`: 확대해서 일부만, `fit: fit` 이면 가로 영상을 가운데 띠로) / `bg.image`(+`move` zoom_in·zoom_out·pan_left·pan_right, `focus`, `zoom`) / `caption`·`sub`·`big`(+`big_at`, `big_size`) / `highlight` / `pos`·`pos_y` / `caption_style.plate` / `choice`(투표 버튼) / `meter`(게이지) / `cta` / `note` / `sfx`(whoosh·ding·boom·alarm·pop, `boom@1.5` 처럼 시점 지정) / `hide_brand` / `thumbnail`.
모든 문구는 `{ko, en, ja}` 로 쓰면 언어별로 렌더됩니다.
`bg` 도 `{ko: {video: …}, en: {video: …}, ja: {video: …}}` 로 쓰면 언어별 게임 화면(게임 안 언어로 녹화한 클립)을 씁니다. 빠진 언어는 ko 를 씁니다.

`pipeline/lang_bg.py <short.yml>` 는 배경을 언어별(`captures/<게임>/en/`, `ja/`)로 나눠 준다(같은 파일 이름으로 재녹화했을 때).

## 음성

내레이션은 맥미니의 Qwen3-TTS(VoiceDesign 1.7B, Apache-2.0)로 만듭니다.
1. 장면마다 `voice: {ko, en, ja}` 대사와 `voice_style`(말투 지시)을 short.yml 에 적는다.
2. 맥미니에서 `voice_lines.py` → `tts_qwen3.py` 로 `voice/<lang>/<장면번호>.wav` 생성 (실행법은 tts_qwen3.py 맨 위 주석).
3. 렌더러가 장면 길이를 목소리에 맞춰 늘리고, 목소리 나오는 동안 배경음을 자동으로 낮춘다. `--no-voice` 로 끌 수 있다.
숫자(+7, 33%)는 ko/ja 에서 읽는 소리로 바꿔 합성한다(자막은 그대로). 게임 녹화 속 소리는 BGM 라이선스 확인 전까지 넣지 않는다.
다음 단계: Suno 내레이션/음악은 차근차근 검토.

## 게시

| 채널 | 방법 |
|---|---|
| YouTube Shorts, TikTok | 맥 크롬(Browser 1) 로그인 세션으로 업로드 (API 는 심사 전 비공개로만 올라감) |
| Instagram Reels, Facebook 페이지 릴스, Threads, X | `pipeline/publish.py` 가 공식 API 로 게시. 토큰은 맥 키체인(service `indang-publish`) |

1. 대표 "올려" → `ledger.csv` status 를 `approved` 로
2. 완성 mp4 를 `_marketing/publish/<id>.<lang>.mp4` 로 올림 (API 가 raw.githubusercontent 주소로 영상을 가져감)
3. 맥미니에서 `python3 _marketing/pipeline/publish.py <id> --lang ko` 로 미리보기 → `--go` 로 게시
4. 키체인 점검 `--check`, IG·Threads 토큰 60일 연장 `--refresh`
**언어별 게시**: ko·en·ja 는 각각 따로 올린다. **영상 속 게임 화면도 그 언어여야 한다**(게임이 그 언어를 지원 안 하면 그 언어판은 만들지도 올리지도 않는다). 영상·제목·설명·태그 모두 그 언어(`<id>.<lang>.mp4`, `upload.<lang>.md`)로.
- API 채널: `--lang ko`, `--lang en`, `--lang ja` 를 차례로 실행. 대장 칸에 `ko:URL en:URL ja:URL` 로 쌓인다.
- YouTube: 언어마다 쇼츠 1개씩. 스튜디오 '자세히 보기 → 언어 및 자막'에서 **동영상 언어**를 그 언어(한국어/English/日本語)로 맞추고, 제목·설명은 `upload.<lang>.md` 의 youtube 블록을 쓴다.
- TikTok: 언어별로 올리되 문구는 `upload.<lang>.md` 의 tiktok 블록.
승인 안 된 항목은 스크립트가 거부하고, 토큰 값은 화면·로그에 찍지 않는다.

## 다른 게임 추가하기

`games/<새게임>.yml` 하나와 `shorts/<새게임>/<id>/short.yml` 만 만들면 같은 렌더러로 바로 돌아갑니다.
게임 쪽 촬영 협업은 `capture/CAPTURE_SPEC.md` 참고.

## 앞으로 확장

- SNS 텍스트(X·Threads)는 `upload.<lang>.md` 를 바탕으로, 커뮤니티(레딧·디시·디스콰이엇)는 `/mnt/project-files/kits/promo-sites.md` 목록을 따라.
- 성과 대시보드: ledger.csv 를 읽는 정적 페이지 하나면 충분(필요해지면 추가).
