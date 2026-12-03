# NUMERON: Vector Survival — 확인된 사실

코드: Mike-kor/numeron origin/master 5f933c0 (1.9.3, code 24 — 넓은 화면 꽉 채우기 cd6582b 포함), 읽기 전용. 패키지 com.mikekor.numeron.
녹화: git archive 복사본 + 녹화 드라이버(게임 함수로 숫자 노드를 골라 수식을 맞춤, 무적·점수 조작 없음), 별도 HOME, 세이브 없는 새 시작. 게임 코드 수정 없음.
화면: 기준 1080x1920 세로, stretch aspect=expand — 녹화 창 720x1280 에서 위아래·좌우 꽉 참 (검은 띠 없음).

## 무엇인가
- 실시간 산수 서바이벌 + 네온 벡터 액션 퍼즐. 가운데 코어로 다가오는 숫자 도형 두세 개를 이어 TARGET 을 만들면 터진다 (README, main.gd). 녹화 03·06.
- 맞으면 충격파·콤보, 연속으로 맞히면 피버 (OVERDRIVE). 틀리면 실드 → HP 감소. 필드 숫자로 못 만드는 TARGET 은 안 나옴 (MathGenerator).
- **첫 실행 "내 별"**: "당신이 태어난 해는?" → 태어난 해의 빛이 지금 지구에 닿는 별을 찾아 줌 (MyStar.gd, LocalizationExtra MYSTAR_*). 녹화 01: 1990 → Denebola 35.9광년 "이 빛은 1990년에 출발했어요. 당신이 태어난 해예요." "그런데 그 빛이 꺼지고 있어요."
- **튜토리얼 "내 광년" 퍼즐**: 올해 − 태어난 해 = 나이 = 그 별까지 광년 (TutorialDirector.gd:333-353 light_puzzle). 녹화 02 "2026 − 1990 = 36", 별이 이어짐. 이어서 3개 잇기 4+1+3=8.
- 은하 정복: 항성마다 수식 10개(1–20번) → 다이슨 스피어 건설 완료·별 3개 평가 → 다음 항성 워프 (GalaxyManager.gd:244-250). 실제 별 목록 155개 (data/real_stars_catalog.json: Sol, Proxima Centauri, Barnard's Star, Wolf 359 …) 뒤로 생성 항성, 총 10,000개 (GalaxyManager.gd:6).
- **보스**: 5번째 항성마다 점령자가 있음 — 격자를 부숴 "탈환 완료!" (GalaxyManager.gd:20,40-43). 녹화 05 Barnard's Star, 07 Ross 128. 보스 뒤 이야기 한 장 ("부서진 점령자가 남긴 말", "우리보다 먼저 온 자들").
- 무한 모드: 기록 갱신용, 웨이브 중 스킬 카드 고르기 (체인 볼트·나노 쉴드·프리즘 하모닉·크로노 필드·택티컬 포커스, Progression.gd:21-45). 녹화 09.
- 은하 성도(지도), 업적 50개 (Achievements.gd), 일일 임무, 힌트, 로컬 랭킹, 코어 스킨·이펙트, 동반자 AI "IO" 대사.
- 언어 14개 (LocalizationManager.gd:9): ko en ja zh es ru id hi fr de pt vi th tr. 처음엔 폰 언어, 설정에서 바꿈.

## 돈
- 광고 제거 영구 ₩4,900 / 30일 ₩1,900, 스타터 팩 ₩1,900, 미네랄 ₩1,200 / ₩3,900 / ₩9,900 (StoreCatalogData.gd, USD 0.99–7.99).
- 보상형 광고: 정복 보상 "광고 보고 미네랄 2배" 등 (녹화 04 끝 정복 패널).

## 온라인 기능 (녹화 때 안 씀)
- Google 로그인 클라우드 저장 (CloudAccountService.gd), 결제 확인 서버 (PremiumStore.gd). 녹화 중 HTTPRequest 2개는 죽은 로컬 프록시로 돌려 아무것도 안 나감. AdMob 은 데스크톱에서 안 뜸.

## 언어 섞임 (2026-12-04 확인, 5f933c0)
- 번역 키 705개는 ko/en/ja 모두 다 있음 (헤드리스 검사).
- ⚠️ 워프 화면 (WarpTransition.gd:113-133): 헤더·"분광형"·위험도 글이 코드에 한국어로 박혀 있어 en/ja 에서도 한국어. 별 설명은 별 목록의 영어 문장 그대로라 ko 에서도 영어 ("An extremely faint red dwarf flare star…").
- ⚠️ 항성 정보 창 전투 유형 (StarInfoPanel.gd:116-125) 한국어 고정.
- 계정 대화상자 (main.gd:366-369) 한국어 고정.
- 클립은 이 화면들을 피해서 잘랐음 (워프 카드 끝난 뒤부터).
- 화면의 "TARGET", "QUANTUM RESONANCE LOG", "AWAITING QUANTUM NUMERICAL INPUT" 같은 영어 장식 글은 모든 언어에 그대로 나오는 디자인.

## 홍보에서 말하면 안 되는 것
- 실제 별 10,000개 (실제 목록은 155개, 나머지는 생성) / 모든 항성이 실제 별
- 내 별이 정확히 태어난 해 빛 (가까운 별이면 "태어날 무렵"으로 나옴, MYSTAR_LINE_NEAR) / 별이 진짜로 꺼지고 있다는 천문 사실
- 온라인 대전·실시간 랭킹 (랭킹은 이 기기 기록)
- 완전 오프라인 / 광고 없음 / 무료로 모든 것
- 녹화 속 점수·콤보 (봇이 빨리 풂 — 사람 손 속도 아님)
- 워프 화면·항성 정보 창이 그 나라 말 (위 ⚠️)
