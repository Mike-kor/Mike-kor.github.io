# 골디락스 홍보 키트 (2026-12-14 갱신)

| 언어 | 스토어 스샷 | 배너(4종×3크기) | 트레일러(세로·가로) |
|---|---|---|---|
| 한국어 | 기존 스토어 | ✅ `ko/banners/` | ✅ `ko/trailer/` |
| 영어 | ✅ `en/screenshots/` 8장 (스토어의 한국어 스샷 교체용) | ✅ `en/banners/` | ✅ `en/trailer/` |
| 일본어 | ❌ 게임 번역이 HUD뿐이라 보류 | ❌ | ❌ |

다시 만들기: 트레일러 `shorts/goldilocks/t001-trailer/short.yml` + `render_short.py --no-voice` → `pipeline/landscape.sh`, 스샷 `games/goldilocks-store-shots.yml` + `store_shots.py`, 배너 `games/goldilocks-banners.yml` + `promo_banners.py`.
