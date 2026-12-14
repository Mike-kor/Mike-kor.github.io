# 내가 총사령관 (I Am the Commander) — 홍보 팩트 시트

- 녹화 기준: Mike-kor/hex-war `android-launch` e801915 (0.5.3 / 44, 2026-12-14).
  - 게임 레포는 손대지 않고 레포 밖 복사본에서 녹화했습니다.
  - 게임에 들어 있는 인자를 썼습니다:
    - `prologue=N storyauto`: AI가 양쪽을 플레이합니다.
    - `stagedemo=`: 근접 전투 한 장면입니다.
    - `ordertest=barrage`, `interlude`, `title titlewx=storm clean`, `panel=chapters`
  - Godot 4.7.2 `--write-movie`, 30fps, 1280x720입니다.
- 플랫폼: Android (com.indangsoft.commander). Play 스토어 주소는 레포에 없습니다.
- 언어: 한국어·영어·일본어가 모두 들어 있습니다 (game/ui/txt.gd:7, data/strings.json 688키 × 3). **ko·en·ja 세 언어 모두 녹화했습니다.**
- 수익 모델 (docs/PLAY_RELEASE.md:33-55, 형님이 2026-12-13에 확정):
  - 무료: 콜드 오픈과 1막 전체, 교전 지도 Twin Rivers
  - 정식판 `full_unlock` ₩9,900: 2·3막, 모든 지도, 전면 광고 없음
  - 광고 제거 ₩3,900, 정식판 업그레이드 ₩6,000
  - 배너, 전투 중 광고, 에너지, 뽑기, 유료 능력치는 없습니다.

## 머리 문구 (스토어 초안 그대로, /Volumes/ex512/github/play_release_ko/store_listing_ko.md)
- 앱 이름: 내가 총사령관: 헥스 전략 워게임
- 짧은 설명: 섬을 지키는 마지막 총사령관. 한 수 한 수가 전장을 바꾸는 턴제 헥스 전략, 1막 무료.
- 게임 안 문구: "당신의 전략이 누가 살지 정한다" (콜드 오픈 타이틀, 클립 04)

## 셀링 포인트와 근거
| 포인트 | 근거 | 클립 |
|---|---|---|
| 폭풍 속 구출 작전으로 시작하는 콜드 오픈 | prologue.gd:19 (`prologue=-1`) | 02–04 |
| 지휘관 명령 컷인과 전 포대 포격 | game/rules/command.gd:21-22 | 02, 05 |
| 공격마다 3D 근접 전투 장면, 코믹 말풍선 (0.5.3 신규) | main.gd:4241-4300, `comicall` | 06–11 |
| "완벽한 올킬" / "하프킬" 연출 | main.gd:24-35 allkill_fx | 03, 09, 13 |
| 유닛 31종: 전차, 곡사포, 건십, 철갑룡, 폭탄 와이번 등 | data/units.json | 06–09 |
| 비·폭풍 날씨 전장 | `titlewx=storm`, 3막 4장 | 01, 14 |
| 3막 캠페인과 장 마무리 영상 | data/prologue.json (33판) | 12–15 |

## 쓰면 안 되는 것 / 조건
- **3막도 트레일러·홍보에 다 보여 줘도 됩니다** (형님 확인, 2026-12-14).
  - 안드로이드판: 1막 무료, 2·3막은 정식판 결제로 엽니다.
  - 스팀판: 선결제라 처음부터 전부 열려 있습니다.
  - 안드로이드 스토어 문구에서 "3막까지 무료"처럼 쓰지만 않으면 됩니다.
- PLAY_RELEASE.md:52-54의 "2막 이후는 아직 없음"은 옛 문서입니다 (지금 data/prologue.json에 11–32판이 들어 있음).
- 엔딩(`title dawn`)은 스포일러라 녹화하지 않았습니다.
- 라이선스:
  - 3D 유닛 모델은 CC BY 4.0이고 효과음 일부는 CC BY 3.0입니다 (data/credits.json, assets/models/units/models.json, assets/sfx/CREDITS.md).
  - 영상 설명에 출처 표기가 필요합니다.
  - 폰트는 OFL입니다.
  - 음악은 형님이 Suno로 만든 곡이고, 이번 녹화에 음악 소리가 들어 있습니다.
- 녹화는 AI끼리 싸우는 자동 진행입니다.
  - 근접 전투 장면(06–09)은 연출용 `stagedemo`로, 피해 수치를 정해 두고 찍었습니다.
  - 실제 수치나 승률로 홍보하지 마세요.
