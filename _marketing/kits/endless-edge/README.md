# 엔드리스 엣지 스토어 키트 (2026-12-11)

| 언어 | 스토어 스크린샷 (가로) | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | ✅ 6장 1920x1080 `ko/screenshots/` | ✅ `ko/trailer/` | 기존 등록정보 |
| 영어 | ✅ 6장 1920x1080 `en/screenshots/` | ✅ `en/trailer/` | 기존 등록정보 |
| 일본어 | — 게임에 일본어 없음 (en 판 사용) | — | 영문 제목 그대로 |

- 가로 게임이라 스샷·트레일러 모두 가로가 기본이다. 가로 트레일러는 화면 가득(`pipeline/landscape_trailer.py`), 세로판은 가운데 띠.
- 녹화는 서버 전송을 막고 찍은 것이라 "너라면 어떻게 했을까?" 집계 숫자는 안 나온다.

다시 만들기: `_marketing/games/endless-edge-store-shots.yml`, `_marketing/shorts/endless-edge/t001-trailer/short.yml`.

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko,en
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/endless-edge-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
