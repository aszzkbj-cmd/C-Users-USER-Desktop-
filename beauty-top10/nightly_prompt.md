# 뷰티 TOP10 — 정준님 컴퓨터(윈도우) 실행용 지시문

run_nightly.ps1 이 `claude -p` 로 이 파일을 넘긴다. 작업 폴더는 저장소의 beauty-top10/ 이고,
오늘 날짜(KST)는 환경변수 BT_DATE, 공유 폴더는 BT_SHARED 에 있다. 파이썬은 `python`.
사람에게 묻지 말고 끝까지 진행한다. 실패한 칸은 비워 두고 다음으로 넘어간다.

**조사 기준 (2026-12-27 정준님): 쉬운피부 시청자 = 40~60대(40대·50대·60대 모두, 여성 중심), 고민 = 건조·잡티(기미)·탄력·민감.** top10.py 검색어가 이 기준이고, 영상마다 제목·설명·태그의 나이·고민 단어로 '40~60 신호'("age")를 붙인다. 시청자 나이는 공개 데이터에 없어 추정이다.

## 1. 데이터 모으기 (API)
1. `python top10.py %BT_DATE%` → out/날짜.json
2. `python channels.py %BT_DATE%` → out/날짜_ch.json
3. out/날짜_ch.json 에서 뷰티가 아닌 영상(식품 공구·결혼·연애·일상 등) id를 골라
   `python channels.py %BT_DATE% --exclude id1,id2`
4. `python breakdown.py %BT_DATE%` → out/날짜_bd.json (뜯어볼 영상 3편)

## 2. 클라우드에서 비던 칸 채우기 (이 컴퓨터에서만 가능)
### 2-1. out/날짜_extra.json
형식: `{"vling":[...], "trends":[...], "community":[...]}`, 각 항목 `{"title","site","note","url"}`. 뷰티·피부·화장품 관련만, 각 5개 이하.
- trends: 구글 트렌드 한국 급상승 RSS `https://trends.google.co.kr/trending/rss?geo=KR` 를 읽고(`agent-reach web read <url>` 또는 WebFetch) 뷰티 관련만.
- community: 인스티즈 인기글(`https://www.instiz.net/pt`), 더쿠 뷰티 핫글 등을 `agent-reach web read` 로 읽어 뷰티 관련만.
- vling: 블링(vling.net) 뷰티 '알고리즘 타는 영상'. Claude in Chrome 이 연결돼 있으면 정준님 크롬(로그인 상태)으로 읽고, 안 되면 비워 둔다. 로그인·비밀번호 입력은 하지 않는다.

### 2-2. out/날짜_bd_fill.json (뜯어보기 표의 첫 3초·PESBEA·촬영 칸)
out/날짜_bd.json 의 영상 3편마다 watch 스킬을 쓴다:
`python "C:\Users\USER\.claude\plugins\cache\claude-video\watch\0.3.2\skills\watch\scripts\watch.py" <url> --question "첫 3초 구도·첫 문장·화면 글자, PESBEA 흐름, 촬영·편집 방식"`
나온 장면 사진(Read로 보기)과 자막으로 채운다:
`{"영상id":{"first3":"구도·첫 문장·화면 글자","pesbea":"P(0-3초) ... / E ... / S ... / B ... / E ... / A ...","shoot":"컷 수·장소·비교 방식·자막 색·위치","pin":"고정 댓글(있으면)"}}`
watch 버전 폴더가 바뀌었으면 `C:\Users\USER\.claude\plugins\cache\claude-video\watch\` 아래 최신 폴더를 쓴다.

### 2-3. out/날짜_ch_analysis.json
채널 TOP10 주제 분석. 형식은 channels.py 맨 위 설명(summary·patterns·topics). 우리 채널은 쉬운피부, 시청자 40~60대(40대·50대·60대 모두). "age" 값이 있는 영상도 함께 보고, topics의 how는 40~60대 시청자에게 맞게 찍는 법으로 쓴다.

### 2-4. out/날짜_scripts.json
오늘 추천 3개 쇼츠 대본. 형식은 scripts.py 맨 위 설명(참고 영상 링크는 source_url에 꼭 넣는다, 2026-12-29 정준님 지침). 40~60대(40대·50대·60대 모두) 시청자에게 가장 맞는 주제를 고른다(40~60 신호 있는 영상 우선, 고민 건조·잡티·탄력·민감). 프로젝트 원칙: PESBEA(문제20·공감10·해결40·이익10·증거5·행동5), 소리 내어 30초 미만, 공감 문장은 좋아요 많은 댓글에서, 과장 후킹 금지, 화장품 효능 단정 금지(비교 촬영으로만), 마지막은 "구독하면 ○○을 계속 알려드릴게요" 식 기대 문장. 나이 불안 표현("늙어 보인다" 등)·의약품 같은 표현·안 써 본 제품 후기 금지.

## 3. PDF 만들기
1. `python top10.py %BT_DATE% --extra out/날짜_extra.json` (1장 다시 그림)
2. `python channels.py %BT_DATE% --render --analysis out/날짜_ch_analysis.json`
3. `python breakdown.py %BT_DATE% --render --fill out/날짜_bd_fill.json`
4. `python scripts.py %BT_DATE% --render out/날짜_scripts.json`
5. `node topdf.js out/날짜.html` → out/날짜.pdf
PDF를 Read로 열어 빈 장·깨진 글자가 없는지 확인한다.

## 4. 끝
마지막 줄에 `RESULT: out/날짜.pdf`, 1장·2장 TOP3 제목과 유튜브 링크(정준님 지침: TOP10 줄 때 링크도 같이) 와 비어 있는 칸(있으면 이유)을 한 줄로 적는다. git 커밋·복사는 run_nightly.ps1 이 한다.
