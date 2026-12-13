# 귀문 (Gwimun) — 홍보 팩트 시트

- 녹화 기준: Mike-kor/go-dokkaebi master ff7cc26 (2026-12-13).
  - 게임 레포는 손대지 않고 레포 밖 복사본에서 녹화했습니다.
  - 게임에 들어 있는 녹화 기능을 썼습니다: `autoplay seed=7 quality=high`, 보스 장면은 `cine`(HUD 없음).
  - Godot 4.7.2 `--write-movie`, 30fps, 1280x720입니다.
- 플랫폼: Android (com.indangsoft.gwimun, 0.1.0 / code 6). 레포에 Play 스토어 주소는 없습니다(아직 비공개로 보임).
- 언어: 한국어·영어만 있습니다 (game/i18n/loc.gd, `lang=` 인자, main.gd:316). **일본어가 없어 ja 녹화는 없습니다.**
- 광고·인앱결제 코드가 없습니다. 가격은 문서에 없습니다.

## 머리 문구 (스토어 초안 그대로, marketing/store_listing_ko.md)
- 앱 이름: 귀문: 너, 죽은 거 알고 있어?
- 짧은 설명: 내 장례식장에서 눈을 떴다. 49일 안에 지옥계단을 올라, 팔려 간 동생을 되찾아라.
- 영어 스토어 문구는 아직 없습니다. 영어 한 줄 소개는 docs/GAME_BRIEF.md "One line"을 참고하세요.

## 셀링 포인트와 근거
| 포인트 | 근거 | 클립 |
|---|---|---|
| 끝에서 시작: 심장이 멈추고, 내 장례식장에서 눈을 뜬다 | GAME_BRIEF.md "Why it pulls you in" 1, 프롤로그 표 | 01–05 |
| 영정 두 장, 웃는 새엄마, 트럭, 저승 명부 "강윤슬 — 팔림" | store_listing_ko.md, GAME_BRIEF 프롤로그 | 02–05 |
| 층마다 처음 보는 귀신과 그 몸에 맞춘 싸움 | ghost_book.gd:20-29, GAME_BRIEF 2 | 07, 10, 12, 13, 15 |
| 사연 조각을 모아 귀신의 생전을 밝히는 추리 | GAME_BRIEF 3 | 06 |
| 퇴마·동료·성불 중 선택, 에피소드 카드 등급 | GAME_BRIEF 4, EPISODES.md | 09 |
| 귀신마다 진혼 영상 (생전 이야기) | main.gd 진혼, 로그 `GWIMUN_REQUIEM` | 08, 16 |
| 방마다 숨은 괴담: 도깨비 잔 게임 등 | docs/LANDING_TALES.md | 11 |
| 남매의 과거 회상 | `skip=memory` | 17 |
| 귀신 도감 | ghost_book.gd | 18 |

## 쓰면 안 되는 것 / 조건
- 숫자가 문서마다 다릅니다.
  - README는 9층·귀신 45, 스토어 초안은 "지옥 9층"·"도감 50칸"입니다.
  - 코드는 10층입니다 (ghost_book.gd:13-14).
  - 층 수나 도감 칸 수는 형님 확인 전에 홍보에 쓰지 마세요.
- 엔딩 스포일러를 피하세요.
  - 피날레(`skip=finale`)는 녹화만 하고 클립에서 뺐습니다.
  - 16번(10층 진혼, '무명동자' 이름이 드러남)도 결말에 가까우니 신중히 쓰세요.
- 아이콘은 game-icons.net CC BY 3.0입니다. 스토어나 영상 설명에 이 문구를 넣어야 합니다: "Icons by Lorc, Delapouite and Zeromancer, from game-icons.net, CC BY 3.0" (docs/ASSET_LICENSES.md:19-20)
- 폰트는 OFL, VRM 모델은 CC0, 음악은 게임 안에서 합성한 자작곡입니다.
- *KPop Demon Hunters*를 연상시키는 표현(혼문, 사자 보이즈 등)은 쓰지 않습니다 (README IP 규칙).
- 녹화는 자동 플레이 봇입니다.
  - 보스전 슬로모션 연출은 봇 플레이에서 빠집니다 (main.gd:2687).
  - 실제 플레이에서는 더 극적으로 보일 수 있지만, 홍보에 "실제 플레이 화면"이라고 쓸 때 이 점을 참고하세요.
