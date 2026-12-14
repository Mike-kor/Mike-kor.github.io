# 집값의 신 스토어 키트 (2026-12-13)

| 언어 | 스토어 스크린샷 | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | 기존 (스토어) | ✅ `ko/trailer/` | 기존 등록정보 |
| 영어·일본어 | — 게임이 한국어 전용 | — | — |

- 트레일러는 실제 게임 녹화 + 자체 합성 BGM (게임 소리·내레이션 없음). 유튜브에 올린 뒤 Play 등록정보 '동영상'에 링크를 넣는다 (게시 전 대표 승인).

다시 만들기: `_marketing/shorts/apt-market/t001-trailer/short.yml` + `render_short.py --no-voice` → `pipeline/landscape.sh`.

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/apt-market-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
