# 눈덩이 대재앙 (SNOWBALL APOCALYPSE): 쇼츠 제작용 사실 정리

- 조사일: 2026-12-03
- 기준 코드: 게임 레포 `Mike-kor/drawsnowball` 의 `origin/main` (커밋 0bd7fb6, **0.2.5 / versionCode 16**). 맥미니 `~/.gemini/antigravity/scratch/drawsnowball/build/drawsnowball-release.aab`(11/29 00:31)가 이 커밋으로 빌드됐다. 맥의 다른 체크아웃(`~/Documents/ChatGPT/usemap1/work/apps/drawsnowball`)은 37커밋 뒤처져 있어 쓰지 않았다.
- 근거 경로는 레포 루트 기준. 게임 레포는 읽기·실행만 했고 고치지 않았다(실행은 `git archive origin/main` 으로 뽑은 복사본).

## 0. 프로젝트 확인

| 항목 | 값 | 근거 |
|---|---|---|
| 패키지 | `com.indangsoft.drawsnowball` | `export_presets.cfg` |
| 버전 | 0.2.5 (versionCode 16) | `export_presets.cfg` |
| 엔진 | Godot 4.7 (`/Volumes/ex512/vector-mud-toolchain/godot/Godot.app` 4.7.2, 릴리스 스크립트와 같은 것) | `tools/release/make_release_aab.sh:17` |
| 화면 | 세로 720×1280 | `project.godot` [display] |
| 앱 이름 | 눈덩이 대재앙 (안드로이드 모든 언어 같은 이름) | `android/build/res/values-*/godot_project_name_string.xml`, `export_presets.cfg:36` |
| 게임 안 제목 | en "❄️ SNOWBALL APOCALYPSE ❄️", ja "❄️ 雪玉アポカリプス ❄️" | `scripts/core/localization_manager.gd:222, 507` |
| 언어 | ko, en, zh, es, ja — 단, 메뉴·크레딧 등 일부만 번역. 배너·오프닝·영수증·보스 대사는 **한국어 하드코딩** | `localization_manager.gd:4`, 개그 대사는 ko 에서만 `scripts/core/gag_lines.gd:139` |
| Google Play | https://play.google.com/store/apps/details?id=com.indangsoft.drawsnowball | |
| 홈페이지 | `go/snowball-apocalypse/` | mike-kor.github.io |

## 1. 홍보에서 빼거나 조건을 밝혀야 하는 것

- **"그려서 굴린다" / "방향 조종"**: 없다. 패키지 이름에 draw 가 있지만 그리기 기능은 코드에 없다. 눈덩이는 혼자 언덕을 굴러가고, 플레이어는 **화면을 탭해서 밀어 주기**만 한다 (`scripts/core/game_manager.gd:1818-1842`, `scripts/simulation/snowball_controller.gd:347-369`). 프로젝트 설명도 "관전형" (`project.godot:14`).
- **오프닝 "지구를 먹는 장면"은 연출 애니메이션**이다(게임 플레이 아님, `scripts/ui/cold_open.gd`). 실제 플레이에서 지구 크기는 9~10 월드, 강화를 많이 해야 간다. 9-3 보스가 "관리비 미납 지구".
- 리더보드·멀티플레이: 없다. 업적 12개는 기기 안에만 (`scripts/core/achievement_system.gd`).
- "광고 없음": 보상형 광고 있음(결과 2배, 부활, 메가 부스트 등). 산타 패스(₩5,900) 구매 시 광고 없이 보상 (`scripts/core/shop_catalog.gd:37-44`). 전면 광고는 코드에서 찾지 못했다.
- "완전 번역": 위 표 참고. 영어·일본어판 쇼츠에서 게임 화면 속 한국어 글씨가 그대로 보인다.
- `tools/capture_screenshots.gd` 의 스토어 문구("등산객", "2배 광고 보상 정산" 등)는 홍보 문구지 기능 설명이 아니다. 그 도구는 크기·콤보 수치를 직접 넣어 찍는다 — 이번 녹화에는 쓰지 않았다.
- "1인 개발" 표현.

## 2. 핵심 플레이

- 시작: 주먹만 한 눈덩이 지름 0.18 m (`scripts/core/game_balance.gd:10`). 언덕을 굴러 내려가며 닿는 것을 **삼키거나(붙음) / 박살 내거나 / 튕겨 나온다**. 판정은 크기 비율 (`game_balance.gd:394` classify_contact). 삼킬 수 있는 비율은 0.42 + 레벨당 0.03, 최대 0.88 (`game_balance.gd:334`).
- 탭 = 앞으로 밀기. 크기에 비례해 0.40 m/s × (1~4배), 0.35초 쿨다운 (`snowball_controller.gd:351-359`).
- 판 끝: 보스 삼킴(클리어) / 내구도 0 / 코스 끝 3200 m / 600초 / 멈춤 (`game_manager.gd:1146-1170`).
- **월드 14개 × 맵 3개 = 42맵, 맵마다 병맛 보스** (`scripts/core/stage_catalog.gd:6-14, 32-90`). 맵 시작 크기가 정해져 있고, 목표 지름까지 키워야 보스를 삼킬 수 있다. 별 ★1 보스 처치, ★2 목표의 1.1배, ★3 맵 물건 70% 삼키기 (`stage_catalog.gd:12-14, 205`).
- 무한 모드(맵 번호 0): 예전 방식의 긴 한 판, 동네 → 도시 → 대륙 → 우주 → 다중우주 (`stage_catalog.gd:18`, `game_balance.gd:99-114`). 끝까지 가면 "🎉 다중우주 정복 완료! 🎉" 크레딧 (`snowball_controller.gd:783`, `scripts/ui/ending_credits_dialog.gd:101`).
- 강화 6종 (`data/upgrades.json`): 끈끈 접착력(최대 17) · 눈 뭉치기(30) · 단단한 눈뭉치(14) · 돌진력(30) · 시작 크기(30) · 산타의 행운(30).

## 3. 숫자·문구 (쇼츠 훅 후보)

| 항목 | 값 | 근거 |
|---|---|---|
| 맵 / 보스 | **42맵, 보스 42명** (14월드×3) | `stage_catalog.gd:6-9, 32-90` |
| 삼키는 물건 | 나사(3 cm)부터 "관측 가능한 우주"(8.8×10²⁶ m)까지 **67종** | `game_balance.gd:118-187` |
| 크기 표기 | cm → m → km → 만 km → 억 km → 광년 → 억 광년 → "∞ 다중우주급" | `game_balance.gd:303` |
| 60초 피버 | 50초 "✨ CHRISTMAS IS COMING... ✨", 56~59초 카운트다운 "🔔 N ! 🔔", 60초 "🎄 FEVER ⏩" 속도 2~3배·코인 2배 | `game_manager.gd:998-1095, 952-955, 1319` |
| 90초 산타 | "🎅 SANTA ACROSS THE SKY! 🎁" 코인 +100 | `game_manager.gd:998-1095` |
| 크기 단계 문구 | "🎉 STAGE UP! %d단계: %s", 10단계 "🌍 지구를 통째로 삼켰다! 이제 우주로!", 14단계 "🌌 은하들이 눈송이처럼 보입니다..." | `game_manager.gd:1600-1622` |
| 1.6배 클 때마다 | "❄️ <크기> ▲" | `game_manager.gd:1100-1110` |
| 사람 삼킴 | "【인간 눈사람】 %s 비명 지르며 접착!", "😱 엄마야! 눈사람이 사람을 먹는다!" 등 6줄 | `game_manager.gd:1350-1374` |
| 보스 | "👑 보스! 지름 %s 필요", 처치 "🎉 보스 처치!" / "🎉 STAGE CLEAR!", 작으면 "😤 너무 작아! 지름 %s 키워와!" | `game_manager.gd:2164-2209` |
| 영수증 | 결과 화면 "🧾 내 눈덩이가 먹은 것 영수증 뽑기" → "눈덩이 대재앙 마트 / 오늘 내 눈덩이가 먹은 것", 합계 금액·"친구한테 자랑하기" | `scripts/ui/result_panel.gd:524`, `scripts/ui/swallow_receipt.gd:18-27, 60, 166, 309-311` |
| 업적 | 12개 ("01. 첫 번째 눈사람" … "12. 은하를 삼킨 눈덩이") | `achievement_system.gd` |

**보스 이름 (일부, `stage_catalog.gd:32-90`)**: 1-1 택배 털이 참새 두목 · 3-3 퇴사한 루돌프("코 빨간 게 죄냐? 나 오늘부로 퇴사다!!") · 6-3 100층 야근 대표이사 · 7-3 헬스 3년차 예티 · 9-3 관리비 미납 지구("공기 관리비 46억 년 치 밀렸어…") · 13-2 먹방 유튜버 블랙홀 · 14-3 **최종보스: "밥 먹어!" 엄마**("너 지금 몇 시야! 우주 다 굴렸으면 밥 먹어!!").

**오프닝(콜드 오픈) 문구** (`scripts/ui/cold_open.gd`): "LIVE · 눈덩이 먹방 | 메뉴: 지구", 시청자 81억 명 → 0명 "(방금 다 먹힘)", 지구 "잠깐!! 나 아직 할부 남았어!!", 달 "난 빠질게", "꿀꺽." "꺼억~", 채팅 "아니 지구를 왜 먹어", "구독 누르면 살려줘?", 그 뒤 "3시간 전" "…얘가 그놈임" "응애" "도토리부터 지구까지". 처음 켤 때 한 번(`intro_cutscene_seen`) 나온다 (`game_manager.gd:803-804`).

## 4. 돈·온라인

- AdMob 보상형 광고(결과 2배, 무료 보급, 메가 부스트, 부활, 출석 2배, 별 상자 2배, 재도전) (`data/ad_config.json`, `scripts/core/ad_manager.gd`).
- 인앱 상품 6개: 스타터 팩 ₩1,200, 산타 패스 ₩5,900, 크리스마스 번들 ₩4,900, 코인 3종 (`shop_catalog.gd:37-44`, 가격은 대체 표기, 실제는 스토어 가격).
- Google 로그인(선택), 구매 확인·앱 설정용 서버. 출석 보상 7일 달력 (`scripts/core/save_manager.gd:444-461`).

## 5. 촬영 방법 (게임 레포 수정 없음)

- `git archive origin/main` 복사본(`/Volumes/ex512/indang-capture-work/snowball-apocalypse/src`)에 녹화용 오토로드 `mk_driver.gd` 한 파일과 `override.cfg`(오토로드 한 줄 + 창 720×1280)만 더했다. 게임 파일은 하나도 고치지 않았다.
- `HOME=/Volumes/ex512/indang-capture-work/snowball-apocalypse/home` 으로 user:// 를 분리했다. 실제 세이브(`~/Library/Application Support/Godot/app_userdata/눈덩이 대재앙 (SNOWBALL APOCALYPSE)/save.json`, 11/7 수정)는 그대로다.
- 드라이버가 하는 일
  - 업그레이드 화면에서 게임의 `start_run(-1, 맵번호)` 로 판을 시작하고, 실제 출발 때처럼 캐릭터 말풍선 `hero_bubble.say("go")` 을 부른다 (`game_manager.gd:851, 1889-1898`).
  - 판 동안 0.3~0.7초마다 화면 아래쪽을 **실제 터치 이벤트로 탭**(`Input.parse_input_event(InputEventScreenTouch)`) → 게임의 `_unhandled_input` → `apply_tap_push()`.
  - 결과 화면에서 몇 판은 영수증 버튼을 누른다.
  - 물리·크기·코인 값은 건드리지 않았다.
- 세이브로 맞춘 것 (실제 게임의 세이브 키 그대로)
  - 출석·별 상자 팝업이 녹화를 가리지 않게 `daily_last_day`·`star_chests_opened` 를 크게, `tutorial_completed`·`intro_cutscene_seen`=true, `language`="ko". 오프닝 녹화만 `intro_cutscene_seen`=false.
  - **강화 레벨**: 맵마다 손으로 정했다 — 3-3: 접착5·나머지8·내구6 / 6-3: 9·14·9 / 9-3: 전부 10 / 13-2: 전부 14 / 14-3: 전부 15 / 무한: 전부 8. 실제 플레이에서 이 맵까지 가려면 앞 맵을 깨고 코인을 모아야 한다(맵 n은 n-1에서 별 1개 이상, `save_manager.gd:253-268`). **"처음부터 지구·우주 맵"처럼 말하지 않는다.**
  - 맵은 `start_run` 에 번호를 바로 넣어 열었다(해금 확인을 거치지 않는 함수, `game_manager.gd:851`).
- `--fixed-fps 30 --write-movie` 로 녹화(Godot 4.7.2), 소리 없음.

## 6. 녹화에서 실제로 나온 것 / 못 찍은 것

- 1-1·3-3·6-3·13-2·14-3 은 보스를 삼키고 클리어. 14-3 은 ★★★, 영수증 합계 "∞원 (계산기 터짐)".
- **9-3 "관리비 미납 지구"는 녹화에서 실패**: 보스에 부딪혀 내구도 0 → "눈덩이 산산조각!!" 부활 제안 화면. 지구 보스를 삼키는 장면은 없다.
- 7-2(헬스 3년차 예티) 녹화는 물건이 거의 안 보이는 빈 구간만 나와서 클립으로 만들지 않았다.
- 무한 모드는 약 90초(산·도시 구간)까지. 60초 피버 진입은 있고, 90초 산타·지구 삼키기·다중우주 엔딩은 없다.
- 게임 소리, 첫 실행 튜토리얼(`first_roll_guide`), 상점·스킨 화면은 찍지 않았다.
