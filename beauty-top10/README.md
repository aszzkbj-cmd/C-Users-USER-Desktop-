# 매일 뷰티 인기영상 TOP10

짤컷 강의의 '블링 알고리즘 스코어' 기준(구독자 대비 조회수가 높은 최근 영상)을 YouTube Data API로 똑같이 계산해 매일 TOP10을 뽑는다.
블링 사이트는 로그인·화면 렌더링 방식이라 클라우드 예약 작업에서 읽을 수 없어 이 방식을 쓴다.

실행: `YOUTUBE_API_KEY=... python3 top10.py && node topdf.js out/$(date +%F).html`
결과: `out/날짜.pdf` (전체 TOP10 · 쇼츠 TOP5 · 롱폼 TOP5), `out/날짜.json`
키워드·기간은 top10.py 위쪽 KEYWORDS, DAYS에서 바꾼다.
