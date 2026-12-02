# 게임 프로젝트 ↔ 마케팅 촬영 협업 규격

마케팅 쪽은 게임 코드를 고치지 않습니다. 게임 프로젝트가 아래를 제공하면 쇼츠 공장이 자동으로 씁니다.

## 1단계 — 코드 수정 없이 (지금 바로)
- 맥미니에서 게임을 실행해 세로 화면 녹화(엔진의 무비 기록 기능, 예: Godot `--write-movie out.avi --fixed-fps 30`, 또는 화면 녹화).
- 클립 이름은 장면 의미로: `bag-full.mp4`, `potion-low.mp4`, `fight.mp4`, `return-town.mp4`, `classes.mp4`, `upgrade.mp4` …
- 모으는 곳: `/mnt/project-files/captures/<게임>/` (맥에서는 `~/Movies/indang-shorts-capture/<게임>/` 에 모은 뒤 옮김)
- 같이 둘 것: `game-facts.md` (기능과 근거 파일 경로), 사용 가능한 효과음·BGM 목록.

## 2단계 — 재사용 촬영 모드 (게임 레포 수정, 대표님 승인 후)
게임마다 아래 명령줄 옵션 하나만 받으면 됩니다. 출시 빌드에서는 꺼져 있어야 합니다(디버그/에디터 빌드 전용).

| 옵션 | 하는 일 |
|---|---|
| `--marketing-scene=<이름>` | 정해진 상황으로 바로 시작 (예: `bag-full`, `boss`, `upgrade-success`) |
| `--marketing-seed=<n>` | 랜덤 고정 → 같은 장면 재촬영 가능 |
| `--marketing-hide-debug` | 디버그 UI·FPS 표시 숨김 |
| `--marketing-portrait=1080x1920` | 세로 해상도 고정 |
| `--marketing-autoplay=<초>` | 자동 전투로 n초 진행 후 종료 |

장면 상태는 실제 게임 시스템(실제 아이템·실제 몬스터·실제 수치)으로만 만듭니다. 연출용 가짜 UI 금지.

## 3단계 — 자동화
마케팅 스레드가 "오늘의 쇼츠" 시나리오에 필요한 장면 목록을 내면, 맥미니 원격 세션이 2단계 옵션으로 녹화 → 공유폴더 → 렌더 → 승인 요청까지 한 번에.
