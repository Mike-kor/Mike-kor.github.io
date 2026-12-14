# 뉴메론 스토어 키트 (2026-12-11)

| 언어 | 스토어 스크린샷 | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | 기존 5장 (스토어) | ✅ 새 판 `ko/trailer/` (스토어엔 기존 영상 있음) | 기존 등록정보 |
| 영어 | 기존 5장 (스토어) | ✅ `en/trailer/` | 기존 등록정보 |
| 일본어 | 기존 6장 (스토어) | ✅ `ja/trailer/` | 기존 등록정보 |

- 한국어로 박힌 워프 카드·정복 패널 장면은 en/ja 트레일러에 쓰지 않았다.

다시 만들기: `_marketing/shorts/numeron/t001-trailer/short.yml` + `render_short.py --no-voice` → `pipeline/landscape.sh`.

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko,en,ja
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/numeron-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
