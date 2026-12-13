# 매일 뷰티 인기영상 TOP10

짤컷 강의의 '블링 알고리즘 스코어' 기준(구독자 대비 조회수가 높은 최근 영상)을 YouTube Data API로 똑같이 계산해 매일 TOP10을 뽑는다.
블링 사이트는 로그인·화면 렌더링 방식이라 클라우드 예약 작업에서 읽을 수 없어 이 방식을 쓴다.

실행: `YOUTUBE_API_KEY=... python3 top10.py && node topdf.js out/$(date +%F).html`
결과: `out/날짜.pdf` (전체 TOP10 · 쇼츠 TOP5 · 롱폼 TOP5), `out/날짜.json`
키워드·기간은 top10.py 위쪽 KEYWORDS, DAYS에서 바꾼다.

## 정준님 컴퓨터에서 돌리기 (2026-12-13)
- 준비: `setx YOUTUBE_API_KEY "키"` 한 번, `powershell -ExecutionPolicy Bypass -File setup_schedule.ps1` 한 번.
- 작업 스케줄러 'BeautyTOP10'이 평일 17:00·일요일 15:00에 run_nightly.ps1 실행 → claude -p 가 nightly_prompt.md 대로 진행.
- 클라우드에서 비던 칸: 구글 급상승·커뮤니티(agent-reach), 블링(크롬 연결 시), 뜯어보기 첫3초·PESBEA·촬영(watch 스킬).
- 결과: out/날짜.pdf, 바탕화면\뷰티TOP10\날짜_뷰티TOP10.pdf, 저장소 푸시. 로그: logs/날짜.log
