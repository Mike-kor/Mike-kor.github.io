# 귀환의 서 캡처 자료 목록 (쇼츠 파이프라인용)

- 정리일: 2026-12-02. 맥미니 `~/Movies/indang-shorts-capture/tome-of-return/` 에서 옮김.
- 원본 녹화는 432×768 / 60fps(Godot Movie Maker)였으나 원본 AVI는 이미 지워져 없다. 그래서 1080×1920 확대본을 **540×960** 으로 줄여 재인코딩했다
  (libx264 crf 24, preset slow, yuv420p, AAC 96k, faststart). 게임 소리 포함.
- 00_full-tour(3분 1초)는 넣지 않았다. 원본(1080×1920)은 맥미니에 그대로 있다.
- 장면 설명·홍보 금지 사항은 `game-facts.md` 참고 (젬·PvP·"오프라인" 표현 금지 등).

## 1. 클립 (`*.mp4`, 540×960, 30fps)

| 파일 | 길이 | 원본 파일명 |
|---|---|---|
| 00-highlight.mp4 | 29.7초 | 00_highlight_town-hunt-combat-return-enchant.mp4 |
| 01-title-class.mp4 | 7.0초 | 01_intro-logo-title-class.mp4 |
| 02-tutorial.mp4 | 17.5초 | 02_tutorial-fight-drop-potion-enchant-shatter.mp4 |
| 03-first-battle.mp4 | 5.0초 | 03_worldmap-first-battle-victory.mp4 |
| 04-shop-forge.mp4 | 6.0초 | 04_town-shop-forge-enchant-odds.mp4 |
| 05-mage-aoe-levelup.mp4 | 5.5초 | 05_mage-fireball-aoe-levelup.mp4 |
| 06-golden-monster.mp4 | 7.0초 | 06_golden-monster-hunt.mp4 |
| 07-combo.mp4 | 30.0초 | 07_combat-combo-skills.mp4 |
| 08-worldmap-sail.mp4 | 12.0초 | 08_worldmap-voyage.mp4 |
| 09-town-fishing.mp4 | 18.0초 | 09_towns-fishing-stats-shop.mp4 |
| 10-north-sail.mp4 | 11.0초 | 10_north-voyage-frost.mp4 |

## 2. 타임코드 메모

프레임을 0.2~0.5초 간격으로 뽑아 확인했다. 오차 ±0.25초. 쇼츠 컷 포인트는 ★ 표시.

### 02-tutorial.mp4 (17.5초) — 가장 중요
| 시각 | 내용 |
|---|---|
| 0.0–3.0 | 바닷가, 늙은 어부 대사(튜토리얼 시작) |
| 3.0 | 게(바다 괴물) 등장, 자막 "몬스터를 눌러 베어라!" |
| 3.0–7.0 | 탭 공격, 데미지 숫자 12·16 |
| 7.0 | 게 처치 |
| ★ **7.5–9.0** | **"+6 문양 장검" 드랍** — 칼이 빛나며 떠오름, 하단 "+6 문양 장검 / 획득! 가방에 자동으로 들어왔다". 가장 깔끔한 프레임 ≈ 8.2초 (※ game-facts.md에는 "운명 장검"으로 적혀 있으나 화면 표기는 **문양 장검**) |
| 9.5 | 어부 대사 "…눈을" |
| 10.0 | 늑대 등장 |
| 10.5 | 피격 -126, 화면 붉게 번쩍 |
| 11.0–11.5 | "물약을 눌러 퀵슬롯에 등록하세요" |
| 12.0–12.5 | 퀵슬롯 물약 사용, +180 회복 |
| 13.0–13.5 | 다시 "몬스터를 눌러 베어라!" |
| ★ 14.0 | 강타 1680, 버튼 "주문서를 읽는다" |
| ★ 14.5–15.5 | "+6 문양 장검 / 주문서를 읽는 중…" (마법진 연출) |
| ★ **16.0–16.9** | **"강화 실패… 장비가 증발했다"** (빨간 글씨, 칼이 부서져 흩어짐) |
| 17.0–17.5 | 마법사 튜토리얼로 전환 (게 몬스터) |

### 05-mage-aoe-levelup.mp4 (5.5초)
| 시각 | 내용 |
|---|---|
| 0.0–0.4 | 마을(안개섬 포구) |
| 0.5–1.6 | 기사 Lv2, 잊힌 수로 |
| 1.75–2.6 | 마법사 Lv10, 안개섬 해안, EXP 3149/3150 (99%) |
| 2.8 | "첫 전투" 배너 |
| ★ 3.0 | 화염구 범위 폭발 |
| ★ **3.2–3.8** | **"전투력 상승! 2,059 → 2,693 ▲634"** 수치가 올라감, EXP 100% — 레벨업 순간. ※ 별도의 "LEVEL UP" 문구 배너는 화면에 없다. 레벨업은 이 전투력 상승 팝업과 EXP 바 100%로만 보인다 |
| 4.2–4.6 | "4연속 처치!" 연속 처치 표시, 데미지 159·168 |
| 4.8–5.2 | "다시 오셨군요!" 출석 보상 팝업 |
| 5.25– | 마을 (요정 Lv24) |

### 06-golden-monster.mp4 (7.0초)
| 시각 | 내용 |
|---|---|
| 0.0–0.4 | 현상 의뢰 / 도감·낚시·요리 패널 |
| 0.5–1.0 | 어스름 숲, "전장을 나왔습니다" 대화상자 |
| 1.25–2.0 | 동굴 몬스터 처치, 골드 |
| 2.25–3.4 | 어스름 숲 탐색 중 |
| ★ **3.6** | **"황금 몬스터!" 배너 처음 등장** (3.6–4.0 배너만 보임) |
| ★ 4.2–5.3 | 황금 몬스터(Lv25 성난 나무정령 무리)와 전투: "군집 효과! 몬스터 피해 +30%", 삼연사, 치명타, "+81 골드" |
| 5.5–5.8 | 전투력 상승 빛 연출 |
| 6.0–7.0 | 불꽃 협곡으로 이동 |

### 00-highlight.mp4 (29.7초, 1초 단위)
0–1 마을 · 2 세계 지도 · 3–4 기사 "첫 전투" · 5 마을 · 6–7 마법사 첫 전투 + 전투력 상승 · 8 출석 팝업 · 9–10 어스름 숲 · **11 "황금 몬스터!"** · 12 황금 몬스터 전투(치명타) · 13–14 불꽃 협곡 · 15–21 연속 전투(콤보·스킬) · 22 특별 상점 · 23–24 대장간(강화 장인 보른) · 25 튜토리얼 늑대 · 26–27 "주문서를 읽는 중…" · **28 "강화 실패… 장비가 증발했다"** · 29 마법사 튜토리얼

### 01-title-class.mp4 (7초)
0.0–2.5 인당소프트 로고(페이드) · 3.0–4.0 타이틀 키아트(갑옷 기사) · 4.5 캐릭터 목록 · 5.0 직업 선택(기사·마법사·요정) · 5.5 능력치 분배 · 6.5 첫 마을

### 03-first-battle.mp4 (5초)
0.0–0.5 튜토리얼 끝 화면 · 1.0 섬 세계 지도 · 1.5 사냥터 선택 패널 · 2.0 "사냥터에 도착했습니다" · 2.5–3.0 "첫 전투" · 3.5 "승리!" 보상 팝업 · 4.0 마을 귀환 · 4.5 상점

### 04-shop-forge.mp4 (6초)
0.0 마을 · 0.5 잡화 상점 · 1.0 무기상 · 1.5 특별 상점 · 2.0 설정(Google 계정) · 2.5–3.0 대장간 "강화 장인 보른" · 3.5 마을 · 4.0 대장간 목록 · 4.5 장비 상세(강화 정보) · 5.0– 마을

### 07-combo.mp4 (30초)
불꽃 협곡 요정 Lv24 연속 전투. 3초부터 끝까지 전투. 연타 콤보 숫자가 계속 올라감(약 16초 "16 연속" → 29초 "29 연속"), 치명타·스킬 이펙트, 전투력 상승 빛 연출 7초·13초·27초 부근.

### 08-worldmap-sail.mp4 (12초)
0 전투 화면 · 1–4 세계 지도(섬 → 본토 → 북녘, 확대/이동) · 5–10 범선 항해 장면(해 질 녘 하늘, 하단 항해 문구) · 11 도착 마을

### 09-town-fishing.mp4 (18초)
0–3 마을들(공허의 마을 등, 전투력 표시) · 4 어스름 숲 · 5 마을 안내 대화상자 · **6 낚시(바람의 항구 낚시터, 릴 감기)** · 7 마을 대화상자 · 8–11 여러 마을(설원 포함) · 12 마을 · 13 능력치 화면 · 14 마을 · 15 상점 · 16–17 창고

### 10-north-sail.mp4 (11초)
0 마을(뱃삯 안내) · 1–6 낮 항해 · 7–10 밤 항해. ※ 서리/눈 풍경 화면은 이 클립에 나오지 않는다(배와 바다만).

## 3. 스크린샷 (`shots/`, JPG 품질 85)

| 파일 | 원본 | 내용 |
|---|---|---|
| 01-title-keyart.jpg | ui-00a-title.png (오늘 캡처, 432×768) | 타이틀 키아트 |
| 02-class-select.jpg | ui-01-create-class.png (오늘) | 직업 선택: 기사·마법사·요정 |
| 03-tutorial-big-hit-read-scroll.jpg | ui-02j-tutorial-enchant.png (오늘) | 강타 1680 + "주문서를 읽는다" 버튼 |
| 04-enchant-fail-shatter.jpg | ui-02k-tutorial-shatter.png (오늘) | **강화 실패** "+6 문양 장검 / 강화 실패… 장비가 증발했다" |
| 05-enchant-success-marquee.jpg | ui-03f-town-marquee.png (오늘) | **강화 성공 소식** 상단 전광판 "Lv2 기사 아린 님이 흑룡의 대검 +10 강화에 성공했습니다" |
| 06-enchant-odds-table.jpg | ui-13c-town-enchant-odds.png (오늘) | 강화 확률 표 |
| 07-bag-weight.jpg | ui-09c-town-weight-return.png (오늘) | **가방 무게** "가방이 무거워 자동으로 귀환합니다 — 가방 무게 61%, 귀환 무게 60% 이상", 창고 무게 61% 표시 |
| 08-mage-power-up-kills.jpg | ui-19-mage-levelup.png (오늘) | 레벨업 순간: EXP 100%, 전투력 2,059→2,693 ▲634, 4연속 처치 |
| 09-endless-battlefield-skill.jpg | ui-23b-rush.png (오늘) | 끝없는 전장 1/10파, 요정 스킬 삼연사·폭풍의 화살, 데미지 386 |
| 10-golden-monster-frame.jpg | 06 녹화 4.6초 프레임 (607×1080) | "황금 몬스터!" 전투, 치명타, +81 골드 |
| 11-world-map.jpg | ui-36-world-map.png (오늘) | 세계 지도 |
| 12-plus6-sword-drop-frame.jpg | 02 녹화 8.2초 프레임 (607×1080) | **"+6 문양 장검" 드랍** |

**강화 성공 프레임:** 진짜 강화 의식의 "성공" 화면은 녹화·스크린샷 어디에도 없다.
- `ui-32-enchant-build`, `ui-33-enchant-result`, `ui-33b-enchant-glory`는 이름과 달리 모두 마을 화면에 "전투력 하락 2,126→1,511"이 찍혔다(의식 오버레이가 잡히지 않음, 결과도 실패).
- 성공을 보여 줄 수 있는 것은 `shots/05-enchant-success-marquee.jpg`(전광판 +10 성공 소식)뿐이다.
- 보조 자료: `existing/screens/ui-31e-tier8-look.png`(장비 교체로 "전투력 상승 1,511→1,980 ▲615").

**보스:** 현재 UI의 보스 화면은 없다. `existing/screens/04-combat-boss.png`(잔광의 고룡)는 옛 벡터 프로토타입 UI라 지금 게임과 생김새가 달라 shots/에서 뺐다.

## 4. `existing/` 전체 파일 목록 (239개, 맥미니에만 있음 — 이 폴더에는 복사하지 않음)

- 맥미니 경로: `~/Movies/indang-shorts-capture/tome-of-return/existing/`
- 폴더별: audio 32개 25MB · icons 6개 5.7MB · marketing-shorts 5개 68MB · screens 131개 18MB · store-assets 61개 18MB · store-promo-videos 4개 1.6MB
- 오늘 캡처(2026-12-02) 원본 PNG 117장은 맥미니 `/Volumes/ex512/indang-capture-work/tome-of-return/build/screens/`에 있다. 그중 13장은 existing/에 없는 새 화면(튜토리얼 02f~02l, 07b-quick-picker, 36a-world-map-all).

| 경로 (`existing/` 기준) | 용도 | 추정 출처 |
|---|---|---|
| `audio/amb_sluice.wav` | 마을/지역 앰비언스 (자체 생성 추정) | vector-mud `audio/` |
| `audio/amb_town_greyrock.wav` | 마을/지역 앰비언스 (자체 생성 추정) | vector-mud `audio/` |
| `audio/amb_town_hollowgate.wav` | 마을/지역 앰비언스 (자체 생성 추정) | vector-mud `audio/` |
| `audio/amb_town_moonshade.wav` | 마을/지역 앰비언스 (자체 생성 추정) | vector-mud `audio/` |
| `audio/amb_town_windharbor.wav` | 마을/지역 앰비언스 (자체 생성 추정) | vector-mud `audio/` |
| `audio/bgm_combat.wav` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/bgm_fight.mp3` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/bgm_golden_plaza.mp3` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/bgm_moonlit_forest.mp3` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/bgm_town.wav` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/bgm_wind_harbor.mp3` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `audio/sfx_anvil.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_cast.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_coin.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_crit.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_dodge.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_hit.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_hit_arrow.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_hit_heavy.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_hit_magic.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_impact.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_kill.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_levelup.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_pickup.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_potion.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_slash.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_swing.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sfx_teleport.wav` | 효과음 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sting_battle.wav` | 짧은 효과 징글 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sting_death.wav` | 짧은 효과 징글 (자체 생성 추정) | vector-mud `audio/` |
| `audio/sting_encounter.wav` | 짧은 효과 징글 (자체 생성 추정) | vector-mud `audio/` |
| `audio/town_bgm.mp3` | 배경음악 (출처·라이선스 미확인, 외부 게시 전 확인) | vector-mud `audio/` |
| `icons/adaptive_background_432.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `icons/adaptive_foreground_432.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `icons/icon.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `icons/icon_1024.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `icons/launcher_192.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `icons/tome-of-return-icon-hook-v1.png` | 앱 아이콘/아이콘 콘셉트 | vector-mud `icon.png`, `icons/`, `art/brand/concepts/` |
| `marketing-shorts/귀환의서_쇼츠_15초_시안_v01.mp4` | 기존 쇼츠 시안 영상 | vector-mud `build/marketing/shorts/` |
| `marketing-shorts/귀환의서_쇼츠_15초_자막강화_v02.mp4` | 기존 쇼츠 시안 영상 | vector-mud `build/marketing/shorts/` |
| `marketing-shorts/귀환의서_쇼츠_3초_시안_v01.mp4` | 기존 쇼츠 시안 영상 | vector-mud `build/marketing/shorts/` |
| `marketing-shorts/귀환의서_쇼츠_3초_실제플레이_v02.mp4` | 기존 쇼츠 시안 영상 | vector-mud `build/marketing/shorts/` |
| `marketing-shorts/귀환의서_플레이스토어_한국어_미리보기_v01.mp4` | 기존 쇼츠 시안 영상 | vector-mud `build/marketing/shorts/` |
| `screens/01-hub.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/02-hub-stocked.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/03-combat-wave.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/04-combat-boss.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/05-combat-telegraph.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/06-combat-knight-elite.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/07-combat-mage-wave.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/08-combat-thief-wave.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/08-hub-class-select.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/09-hub-class-select.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/device-vector-mud-clean.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/ui-00-select.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-00-studio-logo.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-00a-title.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-01-create-class.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-02-create-stats.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-02b-story-1.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-02c-story-2.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-02c-story-3.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-02d-story-4.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-02d-story-7.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-02e-story-3.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03-town.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03b-map-beginner.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03c-map-frost.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03d-town-musing.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03e-town-idle.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-03f-town-marquee.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-04-town-travel.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-05-field-hint.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-05b-first-encounter.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-06-field-combat-hint.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-07-field-combat.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-07b-quest-toast.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-08-field-loot.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-09-town-after-return.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-09b-town-potion-return.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-09c-town-weight-return.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-10-town-shop-sell.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-11-town-shop-buy.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-11b-town-shop-gear.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-11c-town-shop-special.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-12-town-stats.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-13-town-settings.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-13b-town-forge.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-13c-town-enchant-odds.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-13d-town-enchant-warning.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-14-town-geared.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-15-sluice-walk-a.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-16-sluice-walk-b.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-17-mage-pack.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-18-mage-pack-aoe.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-19-mage-levelup.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-20-town-veteran.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-21-town-travel-all.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-22-town-bounty.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-23-town-collection.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-23b-rush.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-23c-rush-result.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-24-ashen_mine.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-25-dusk_forest.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-25-ember_canyon.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-26-ember_canyon.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-26-oblivion_tower.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-27-town-rest-reward.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-29-gather-trailing.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-30-gather-swarm.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-31-blacksmith.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-31b-blacksmith-craft.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-31c-craft-info.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-31d-craft-tier7.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-31e-tier8-look.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-32-enchant-build.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-33-enchant-result.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-33b-enchant-glory.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-34-enchant-close.png` | 인게임 스크린샷 432×768 (이전 캡처) | vector-mud `build/screens/` |
| `screens/ui-34-polymorph-forms.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-34b-dark-elf.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-35-town-before-map.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-36-world-map.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-36b-world-map-recommended.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-37-world-map-walk.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-38-field-walking.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-39-world-map-field.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-40-town-moonshade.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-41-town-windharbor.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-41b-fishing.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-41c-cooking.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-41d-fishing-reel.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42-town-greyrock.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42b-town-frostport.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42c-black_citadel.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42c-crystal_cavern.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42c-dragon_lair.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42c-frost_shore.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-42c-giant_gorge.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-43-gold-recount.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-44-town-blessing.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-45-growth-guide.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-46-restore.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-47-power-up.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-48-paper-doll.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-49-tooltip-compare.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-50-shop-grid.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-51-shop-tooltip.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-51b-shop-passes.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-52-storage-grid.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-53-bounty-icons.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-54-field-loot-and-gear.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-54-pet-keeper.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-54b-pet-race.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-54c-race-finish.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-55-loot-drops-air.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-55-pet-battle.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-56-loot-drops-ground.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-56-map-unknown-land.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-57-buff-bar.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-57-mage-shaman.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-58-town-broke.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-59-voyage.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/ui-59b-voyage-north.png` | 인게임 스크린샷 432×768 (오늘 캡처본과 같은 이름) | vector-mud `build/screens/` |
| `screens/v4-01-town.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-02-town-shop.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-03-town-gear.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-04-town-survival.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-05-town-travel.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-06-exploring.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-07-combat.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-08-loot.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-09-returning.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `screens/v4-10-town-after-return.png` | 인게임 스크린샷 — 구버전 UI(벡터 프로토타입), 현재 화면과 다름 | vector-mud `build/screens/` |
| `store-assets/phone-01-town-9x16.png` | 9:16 폰 스크린샷 이미지 | vector-mud `build/store-assets/` |
| `store-assets/phone-02-gear-9x16.png` | 9:16 폰 스크린샷 이미지 | vector-mud `build/store-assets/` |
| `store-assets/phone-03-combat-9x16.png` | 9:16 폰 스크린샷 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/README.md` | 스토어 자료 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/feature-en-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/feature-ja-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/feature-ko-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/feature-zh-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/key-art-source.png` | 키아트 원본 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-en-scene-1.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-en-scene-2.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-en-scene-3.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-en-scene-4.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ja-scene-1.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ja-scene-2.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ja-scene-3.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ja-scene-4.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ko-scene-1.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ko-scene-2.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ko-scene-3.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-ko-scene-4.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-zh-scene-1.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-zh-scene-2.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-zh-scene-3.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/global-v1/trailer-zh-scene-4.png` | 트레일러 장면 이미지 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/README.md` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/generate_landscape.py` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/play-console-publishing-overview.png` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/preview-contact-sheet.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/01-hero-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/02-combat-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/03-gear-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/04-boss-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/05-explore-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/06-loot-en-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/en/feature-en-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/01-hero-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/02-combat-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/03-gear-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/04-boss-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/05-explore-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/06-loot-ja-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ja/feature-ja-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/01-hero-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/02-combat-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/03-gear-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/04-boss-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/05-explore-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/06-loot-ko-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/ko/feature-ko-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/01-hero-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/02-combat-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/03-gear-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/04-boss-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/05-explore-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/06-loot-zh-1920x1080.jpg` | 가로 스토어 리스팅 이미지/생성 스크립트 | vector-mud `build/store-assets/` |
| `store-assets/listing-landscape-2026-11/zh/feature-zh-1024x500.jpg` | 스토어 기능 그래픽 1024×500 | vector-mud `build/store-assets/` |
| `store-assets/promo-newgemhere-2026-11/newgemhere-primary-1920x1080.jpg` | 프로모 쿠폰 이미지 (이름에 gem — 젬 꺼짐, 사용 전 내용 확인) | vector-mud `build/store-assets/` |
| `store-assets/promo-newgemhere-2026-11/newgemhere-square-1080x1080.jpg` | 프로모 쿠폰 이미지 (이름에 gem — 젬 꺼짐, 사용 전 내용 확인) | vector-mud `build/store-assets/` |
| `store-assets/promo-welcomebone-2026-11/welcomebone-primary-1920x1080.jpg` | WELCOMEBONE 쿠폰 프로모 이미지 | vector-mud `build/store-assets/` |
| `store-assets/promo-welcomebone-2026-11/welcomebone-square-1080x1080.jpg` | WELCOMEBONE 쿠폰 프로모 이미지 | vector-mud `build/store-assets/` |
| `store-promo-videos/promo-en-720p.mp4` | 스토어 프로모 영상 1280×720 | vector-mud `build/store-assets/global-v1/` |
| `store-promo-videos/promo-ja-720p.mp4` | 스토어 프로모 영상 1280×720 | vector-mud `build/store-assets/global-v1/` |
| `store-promo-videos/promo-ko-720p.mp4` | 스토어 프로모 영상 1280×720 | vector-mud `build/store-assets/global-v1/` |
| `store-promo-videos/promo-zh-720p.mp4` | 스토어 프로모 영상 1280×720 | vector-mud `build/store-assets/global-v1/` |
