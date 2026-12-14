# Don't Leave Earth (지구를 떠나지 마) — 홍보 팩트 시트

- 녹화 기준: Mike-kor/afterapocal (로컬 폴더 pixel-slot) main da3550a (2026-12-14).
  - 게임 레포는 손대지 않고 레포 밖 복사본에서 녹화했습니다.
  - 게임에 들어 있는 인자를 썼습니다: `--autoplay` `--stage=N` `--coldopen` `--prologue` `--creeptest` `--cuttest --sharetest`, `ending.tscn --endt=0`
  - Godot 4.5.2 `--write-movie`, 30fps입니다.
  - 원본은 180x320 픽셀아트입니다. 정수배 nearest로 키웠습니다: 레포 540x960, 마스터 1080x1920.
- 플랫폼: Android (com.indangsoft.dontleaveearth). 세로 화면입니다.
- 언어: 한국어·영어·일본어 (scripts/tr_table.gd, `--lang=`). **ko·en·ja 세 언어 모두 녹화했습니다.**
- 수익 모델:
  - AdMob: 보상형 "지구 광고 보고 부활", 3승마다 전면 광고(1–5판 제외), 식민지 지도에만 배너
  - 광고 제거 인앱 1개 (fallback ₩3,300) (ads.gd:2-7, shop.gd:9)
- 등급: **성인(19+), 강한 유혈 표현.** 홍보 채널의 연령 정책을 확인하세요.

## 머리 문구 (store/listing.md 그대로)
- ko: 50만 광년을 날아와서 3분 만에 먹혔다. 5가지 퍼즐과 잔혹한 외계 생존 이야기.
- en 태그라인: Eaten 500,000 light-years from home
- 앱 이름:
  - ko "Don't Leave Earth - 지구를 떠나지 마"
  - en "Don't Leave Earth: Eaten Alive"
  - ja "Don't Leave Earth - 地球を離れるな"

## 셀링 포인트와 근거
| 포인트 | 근거 | 클립 |
|---|---|---|
| 도착하자마자 귀여운 털뭉치가 사람을 먹는 콜드 오픈 | stage.gd:77-113 | 01 |
| 지구 멸망 → 방주 180척 → 광속 비행 → 새 행성 '새터' 프롤로그 | prologue.gd | 02–04 |
| 퍼즐 5종이 번갈아 나옴: 3팡·방울·고물·물길·잔해 | run.gd:253-305, listing.md | 05–09 |
| 5판마다 반전: "복제 실패 37회, 나는 38번째다" | run.gd:61, story.gd | 10 |
| 보스 판, 장마 늪, 최종 보스 아귀어미 | run.gd:270-276 | 11–13 |
| 히죽 웃는 퍼즐 조각 (공포 연출) | creep.gd | 14 |
| 먹힌 순간을 4컷 짤로 저장 | stage.gd:171-185 | 15 |
| 100구역 개척 엔딩 | ending.gd | 16 |

## 쓰면 안 되는 것 / 조건
- 19+ 유혈입니다. 01, 04, 10, 15번에는 피와 먹히는 장면이 있습니다.
- 엔딩 반전(아이의 이빨)은 스포일러라 16번은 앞부분(개척 완료)만 잘랐습니다.
- 광고는 판과 판 사이에만 나옵니다. 퍼즐 도중 광고가 나오는 것처럼 보이게 편집하지 마세요.
- 자동 플레이 봇이라 판이 아주 빨리 끝납니다(2–16수).
  - 실제 난이도와 다르게 보일 수 있습니다.
  - "몇 초 만에 클리어" 같은 문구는 쓰지 마세요.
- 라이선스:
  - 폰트 Galmuri11은 SIL OFL 1.1입니다.
  - 효과음과 음악은 tools/make_sfx.py로 직접 만든 소리입니다.
  - 그림은 코드로 그렸습니다.
- 레포 이름(afterapocal, pixel-slot)은 옛 이름입니다. 홍보에는 쓰지 마세요.
