# 슈터 서바이벌 (Shooter Survival): 쇼츠 제작용 사실 정리

- 조사일: 2026-12-02
- 기준 코드: 게임 레포 `Mike-kor/shooter-survival` 의 `origin/main` (커밋 6423ed5, **3.8.7 / versionCode 31**). 맥미니의 로컬 `main` 은 3.8.3 으로 뒤처져 있고, 작업 브랜치에는 커밋 안 된 수정이 있어서 둘 다 쓰지 않았다.
- 근거 경로는 `godot-project/` 기준. 게임 레포는 읽기·실행만 했고 아무것도 수정하지 않았다(실행은 `git archive origin/main` 으로 뽑은 임시 복사본에서).
- **스토어 문구(`play-store-assets/locales/ko-KR.md`)는 옛날 내용이다.** "8종의 전투기"(실제 171종), "진행 데이터는 기기에 저장"(실제는 Google 로그인·클라우드 저장·서버 지갑 있음)은 쓰지 않는다. `HANDOFF.md`·README 앞부분은 옛 WebView 빌드 설명이라 기준으로 삼지 않았다.

## 0. 프로젝트 확인

| 항목 | 값 | 근거 |
|---|---|---|
| 패키지 | `com.shootersurvival.app` | `export_presets.cfg:28` |
| 버전 | 3.8.7 (versionCode 31) | `export_presets.cfg:39-40`, `project.godot` config/version |
| 엔진 | Godot 4.7 (GL Compatibility), 실행 파일 `/Volumes/ex512/vector-mud-toolchain/godot/Godot.app` (4.7.2) | `project.godot` |
| 화면 | 세로 720×1280 (데스크톱 창 450×800) | `project.godot` [display] |
| 앱 이름 | 슈터 서바이벌 / Shooter Survival / シューターサバイバル / 生存射击 | `project.godot:21-28` |
| 언어 | ko, en, ja, zh, es | `scripts/autoload/locale_manager.gd:7` |
| Google Play | https://play.google.com/store/apps/details?id=com.shootersurvival.app | 홈페이지 `install/shooter-survival/index.html` |
| 홈페이지 | 소개 `go/shooter-survival/`, 만화 홍보 `fun/shooter-survival/`, 설치 `install/shooter-survival/` | mike-kor.github.io |
| 아이콘·배너 | `assets/app-icons/shooter-survival.png`, `assets/promotions/shooter-survival-kakao-banner-v1.png` | mike-kor.github.io |

표기: 홈페이지는 "슈터서바이벌"(붙여 씀), 게임 안 이름은 "슈터 서바이벌". 쇼츠 CTA 는 홈페이지와 같이 **슈터서바이벌**.

## 1. 홍보에서 빼거나 조건을 밝혀야 하는 것

**쓰면 안 되는 것**
- 멀티플레이·협동·PvP: 없다. 온라인 요소는 랭킹(스테이지·무한, 닉네임)뿐 (`scripts/autoload/online_service.gd`, `scenes/ui/ranking_screen.gd`).
- "전투기 8종": 옛 스토어 문구. 실제 기체는 171종 (`data/ships.json` 171개, `scripts/data/ships_data.gd:4`).
- "광고 없음": 전면 광고(3판 이상, 4스테이지부터·무한), 보상형 광고(부활·코인 2배) 있음 (`scenes/ui/game_over_modal.gd:438`, `game_manager.gd:404-412`).
- "무료 무제한 배속": 부스터(1.3/1.6/2.0배)는 출격마다 크리스탈 10/15/20 (`scripts/data/booster_data.gd:8-9`). 3.8.3의 무료 배속 버튼은 3.8.4에서 없앴다.
- "무제한 부활": 부활은 한 판에 1번(광고 또는 크리스탈) (`booster_data.gd:5`).
- "완전 오프라인": 크리스탈 사용이 서버를 거칠 수 있고 광고는 네트워크가 필요 (`game_manager.gd:144-146`).
- 보스 체력 수치: 내 DPS에 맞춰 바뀐다(고정 수치 없음) (`scripts/systems/spawn_director.gd:33-38, 438-446`).
- 보스 고유 이름: 화면에는 "헥스 지휘기"(중간 보스)·"게이트 문지기"(최종 보스)로만 나온다 (`locale_manager.gd:100`).
- "1인 개발" 표현.

**조건을 밝혀야 하는 것**
- 진화: 무기 5레벨 + 짝 패시브 1레벨 이상 (`scripts/data/upgrades_data.gd:347-353`).
- 사진 장면 속 숫자(처치 수·생존 시간)는 **이번 녹화 한 판의 결과**다. 일반화("누구나 2400마리")하지 않는다.

## 2. 핵심 플레이

- **자동 조준·자동 사격.** 가장 가까운 적을 겨눈다 (`scenes/player/player.gd:428-438`, `project.godot:29` 설명 "자동 조준·생존형 네온 슈팅 게임").
- **이동은 화면 어디든 누르는 가상 조이스틱** (`scenes/player/virtual_joystick.gd`).
- **위상 도약(블링크)** 버튼: 누르면 시간이 느려지고 원하는 곳으로 순간이동 (`scenes/ui/action_buttons.gd:1-4`, `scripts/data/action_data.gd:8-12`).
- **레벨업 때 카드 3장 중 1장 선택** (`player.gd:1273` `selected.size() >= 3`), 고르는 동안 일시정지 (`game_manager.gd:270-275`). 다시 뽑기 3회 (`player.gd:1169`). "이번 스테이지 자동 선택" 체크 있음 (`scenes/ui/level_up_modal.gd:40-46`).
- **타이머가 0이 되면 최종 보스 등장**, 최종 보스를 잡아야 클리어 (`scenes/ui/hud.gd:279-285`, `spawn_director.gd:227-232`, `game_manager.gd:356`).
- **실드(체력)가 0이면 임무 실패** (`game_manager.gd:309`). 화면 결과 제목 "임무 실패".
- **중간 보스 "헥스 지휘기"**: 2분 넘는 스테이지에서 주기적으로 등장 (`spawn_director.gd:76-80`).
- 실드 위험 경고 "실드 위험" 글씨가 화면에 뜬다(녹화 확인).

## 3. 숫자로 보이는 것 (쇼츠 훅 후보)

| 항목 | 값 | 근거 |
|---|---|---|
| 화면 위 적 최대 | **320마리** (전체 상한) | `spawn_director.gd:15` `TOTAL_ENEMY_CAP := 320` |
| 벌떼(한 방에 죽는 작은 적) 한 무리 | 4 → 최대 **34마리**, 상한 165 | `spawn_director.gd:7-12` |
| 호드 습격 | 링 모양으로 포위, 3스테이지부터 | `spawn_director.gd:199-216`, `sector_events.gd:15` |
| 캠페인 | **100스테이지**, 10섹터 (1-1 ~ 10-10), 각 스테이지가 실제 가까운 별 이름 | `stages_data.gd:6-7`, `data/nearby_stars_100.json` |
| 섹터 게이트 보스 | 10·20·…·100 스테이지 | `scripts/data/sector_events.gd:48-59` |
| 무기 | **12종**, 무기마다 진화형 | `upgrades_data.gd:346` |
| 초월 융합 | **9종** (재료 3개) | `upgrades_data.gd:253-326` |
| 파워 코어 콤보 | 5종: 프리즘 노바, 이지스 버스트, 오버로드, 골드 러시, 블랙홀 | `upgrades_data.gd:411-417` |
| 오버로드 | "10초간 연사 2배 · 무한 관통" | `locale_manager.gd:106` |
| 기체 | **171종** (★3 101, ★4 50, ★5 20) | `ships_data.gd:4`, `data/ships.json` |
| 무한 생존 모드 | 시간이 갈수록 저절로 빨라짐(1분 1.0배 → 5분 1.4배 → 10분 1.7배 → 12분 1.8배) | `stages_data.gd:52-58, 95-99` |
| 무한 모드 설계 목표 | 보통 5분, 잘하면 10분 버티도록 조정 | `stages_data.gd:48-58` 주석 |
| HUD | 처치 수 "☠ N", 연속 처치 "× N"(25 이상), 레벨, 타이머 | `hud.gd:279-304` |
| 결과 화면 | 점수·생존 시간·처치·코인, "보스까지 0:48 남았었어요" 같은 진행 문구 | `scenes/ui/game_over_modal.gd:6-9, 42` |

## 4. 이번 녹화에서 실제로 나온 숫자 (2026-12-02, 맥미니 세이브의 기체 그대로)

| 판 | 결과 | 화면 숫자 |
|---|---|---|
| 1-10 BL Ceti (섹터 게이트) | 3:11 버티고 실드 0 → 임무 실패, **보스까지 0:48 남음** | 처치 2,400, 레벨 31, 점수 70,173, 연속 처치 ×2,398 |
| 무한 생존 | 2:30 에 임무 실패 | 처치 1,483, 레벨 21, 점수 38,866 |

→ 자세한 장면·타임코드는 `inventory.md`.

## 5. 촬영 방법 (코드 수정 없음)

- `git archive origin/main godot-project` 로 임시 폴더에 뽑고, 그 복사본에만 촬영용 SceneTree 스크립트(`tools/mk_capture.gd`, 레포에 없음)를 넣어 `-s` 로 실행.
  - 실제 세이브·실제 기체로 시작(세이브는 미리 `~/Movies/indang-shorts-capture/shooter-survival/_userdata-backup-*` 에 백업 후 촬영 끝나고 되돌림).
  - 이동: 가까운 적을 피하는 단순 봇(`player.move_vector`). 무적·수치 조작 없음.
  - 레벨업: 카드 화면을 1.6초 보여 준 뒤 게임 내장 자동 선택 점수(`LevelUpModal.best_choice`)로 고름.
  - `--fixed-fps 30`, 720×1280 SubViewport 를 매 프레임 JPG 로 저장 → ffmpeg 로 mp4.
- 효과음·BGM 은 녹화하지 않았다(게임 소리 없음).
- 게임 안 테스트 옵션 `-- --test-profile`(전 스테이지 개방, 별도 세이브)도 있다 (`scripts/autoload/save_manager.gd:104-118`). 이번엔 실제 플레이 느낌을 위해 쓰지 않았다.
