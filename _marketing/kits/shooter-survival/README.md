# 슈터 서바이벌 스토어 키트 (2026-12-11)

| 언어 | 스토어 스크린샷 | 트레일러(가로·세로) | 스토어 문구 |
|---|---|---|---|
| 한국어 | 기존 8장 (스토어) | ✅ `ko/trailer/` | 기존 등록정보 |
| 영어 | 기존 8장 (스토어) | ✅ `en/trailer/` | 기존 등록정보 |
| 일본어 | 기존 8장 (스토어) | ✅ `ja/trailer/` | 기존 등록정보 |

- 스샷은 이미 언어별로 올라가 있어 트레일러만 새로 만들었다.
- en/ja 는 게임 언어를 바꿔 찍은 녹화. 일본어판에도 일부 스킬 이름은 영어로 나온다 (게임 번역 그대로).

다시 만들기: `_marketing/shorts/shooter-survival/t001-trailer/short.yml` + `render_short.py --no-voice` → `pipeline/landscape.sh`.

## 2026-12-14 추가: 가로형 홍보 배너·홍보글
- `<언어>/banners/`: 장점 4종 × 3크기 (1920×1080, 1200×628 SNS, 1024×500 Play 그래픽 이미지). 언어: ko,en,ja
- `<언어>/posts.md`: SNS 홍보글
- 다시 만들기: `_marketing/games/shooter-survival-banners.yml` + `pipeline/promo_banners.py` (프레임은 t001-trailer 장면과 같은 시점)
