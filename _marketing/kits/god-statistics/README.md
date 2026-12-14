# 신과 통계 스토어 키트 (2026-12-11)

| 언어 | 스토어 스크린샷 | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | 기존 5장 유지 | ✅ `ko/trailer/` | 기존 등록정보 |
| 영어 | ✅ 6장 `en/screenshots/` | ✅ `en/trailer/` | 기존 등록정보 |
| 일본어 | ✅ 6장 `ja/screenshots/` | ✅ `ja/trailer/` | 기존 등록정보 |

- 스토어 en/ja 는 지금 같은 스샷 2장뿐이다. 이 6장으로 바꿔 넣으면 된다.
- ko 스샷은 새로 안 만들었다: 0.7.1 에서 한국어 모드 글이 영어로 섞여 나온다 (`captures/god-statistics/game-facts.md` 참고). ko 트레일러는 이전 버전 한국어 녹화.
- 트레일러는 게임 소리 없이 자체 합성 BGM. 점수 숫자는 버전마다 달라 자막에 넣지 않았다.

다시 만들기: `_marketing/games/god-statistics-store-shots.yml`, `_marketing/shorts/god-statistics/t001-trailer/short.yml` (+ `pipeline/landscape.sh`).

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko,en,ja
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/god-statistics-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
