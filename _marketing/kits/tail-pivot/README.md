# 말랑펫 스토어 키트 (2026-12-11)

| 언어 | 스토어 스크린샷 | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | ✅ 6장 `ko/screenshots/` | ✅ `ko/trailer/` | 기존 등록정보 |
| 영어 | ✅ 6장 `en/screenshots/` | ✅ `en/trailer/` | 기존 등록정보 |
| 일본어 | ✅ 6장 `ja/screenshots/` | ✅ `ja/trailer/` | 기존 등록정보 |

- 스토어에는 지금 세 언어 모두 같은 스샷 2장뿐이다. 이 6장으로 언어별로 바꿔 넣으면 된다.
- 화면은 전부 실제 게임 녹화. en/ja 별 색은 레몬, ko 는 라일락(뽑기라 다름).
- 트레일러는 게임 소리 없이 자체 합성 BGM. 유튜브에 올린 뒤 Play 등록정보 '동영상'에 링크를 넣는다 (게시 전 대표 승인).

다시 만들기: `_marketing/games/tail-pivot-store-shots.yml` + `pipeline/store_shots.py`, `_marketing/shorts/tail-pivot/t001-trailer/short.yml` + `render_short.py --no-voice` → `pipeline/landscape.sh`.

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko,en,ja
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/tail-pivot-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
