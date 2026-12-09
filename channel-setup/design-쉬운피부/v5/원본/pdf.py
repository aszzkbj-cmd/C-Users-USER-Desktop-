from gen import FF
S=[('6_매거진커버','⑥ 뷰티 매거진 커버형','검정 + 골드 · 명조','HAENI·Bell.O처럼 글자만 두는 고급 배너를 잡지 표지 형식으로 바꿈. 배너를 "이번 주 꿀팁" 호처럼 운영.','가장 고급스럽고 나중 자사 브랜드로 넘기기 좋음. 프로필 "쉬" 한 글자가 작은 화면에서도 또렷함.','"쉬운" 느낌보다 "고급" 느낌이 강함.'),
('7_플랫레이','⑦ 화장품 플랫레이형','크림 + 파스텔 화장품 그림','빌보·세지 등 제품·소품 배경 배너 유형. 실제 사진 대신 그림 화장품(토너·크림·선크림·세럼)으로 둘러쌈.','첫눈에 "화장품 채널"인 걸 앎. 쿠팡 파트너스·자사몰 판매로 이어지는 분위기.','모바일 안전 영역에선 화장품이 거의 잘려 이름만 보임. 나중에 실제 제품 사진으로 바꾸면 더 좋음.'),
('8_손글씨다이어리','⑧ 손글씨 다이어리형','모눈 노트 + 노란 형광펜','심플뷰티처럼 이름 + 한 줄 설명 구조에, 짤컷 편집 지침의 형광펜 강조를 채널 얼굴로 씀.','친근하고 "일반인 눈높이"가 가장 잘 드러남. 영상 자막·썸네일도 같은 손글씨로 통일 가능.','손글씨 폰트라 아주 작은 화면에선 덜 또렷함.'),
('9_비포애프터','⑨ 비포·애프터 스플릿형','회색 → 복숭아','파우치털이범식 "구독하면 얻는 것" 배너를 비교 화면으로 보여 줌(화장품 효능 주장 없이 "어렵다 → 쉽다"만 비교).','채널 약속(어려운 관리를 쉽게)을 글 안 읽어도 이해. 프로필 대각선 색이 썸네일 비교 컷과 연결.','왼쪽 회색이 칙칙해 보일 수 있음.'),
('10_체크리스트','⑩ 3단계 체크리스트형','네이비 + 라임 체크','스타템픽·츄츄뷰뷰식 굵은 이름에 "따라 하기 3단계"를 붙인 정보형. 체크 표시는 "쉽게 끝낸다"는 뜻.','정보 채널로 믿음이 감. 체크 아이콘 하나로 프로필이 아주 단순해 기억하기 쉬움.','뷰티 채널치고 차가워 보일 수 있음(분홍 계열로 바꿀 수 있음).')]
def page(n,t,c,b,good,bad):
    k=.24;pw=int(2560*k);mw=int(1546*k);h=int(423*k);top=int(508*k);left=int(507*k)
    return f'''<section><h2>{t} <small>{c}</small></h2>
<div class=row style="margin-top:0"><img src="{n}_배너.jpg" style="width:600px;border-radius:6px;box-shadow:0 0 0 1px #ddd">
<div style="flex:1"><div class=lab>프로필 (원형으로 보임)</div><img class=pf src="{n}_프로필.jpg">
<table><tr><th>벤치마킹</th><td>{b}</td></tr><tr><th>좋은 점</th><td>{good}</td></tr><tr><th>아쉬운 점</th><td>{bad}</td></tr></table></div></div>
<div class=row style="margin-top:18px"><div><div class=lab>PC 화면에 보이는 부분 (2560×423)</div><div class=crop style="width:{pw}px;height:{h}px"><img src="{n}_배너.jpg" style="width:{pw}px;margin-top:-{top}px"></div></div>
<div><div class=lab>모바일에 보이는 부분 (1546×423)</div><div class=crop style="width:{mw}px;height:{h}px"><img src="{n}_배너.jpg" style="width:{pw}px;margin:-{top}px 0 0 -{left}px"></div></div></div></section>'''
html=f'''<!doctype html><meta charset=utf-8><style>{FF}
@page{{size:A4 landscape;margin:0}}body{{overflow:visible;font-family:PT;color:#222;font-size:15px}}
section{{width:297mm;height:210mm;padding:12mm 14mm;page-break-after:always;overflow:hidden}}
h1{{font-weight:900;font-size:34px}}h2{{font-weight:900;font-size:24px;margin-bottom:8px}}h2 small{{font-weight:500;font-size:15px;color:#888;margin-left:10px}}
.full{{width:100%;border-radius:6px;display:block;max-height:92mm;object-fit:cover}}
.row{{display:flex;gap:22px;margin-top:10px}}.pf{{width:150px;height:150px;border-radius:50%;box-shadow:0 0 0 1px #ddd}}
.lab{{font-size:12px;color:#777;margin-bottom:4px}}.crop{{overflow:hidden;border-radius:4px;box-shadow:0 0 0 1px #ddd;width:820px}}
table{{border-collapse:collapse;width:100%;margin-top:10px;font-size:13.5px}}th{{width:90px;text-align:left;color:#d6247a;padding:4px 8px;vertical-align:top}}td{{padding:4px 8px;border-bottom:1px solid #eee}}
.k{{display:grid;grid-template-columns:1fr 1fr;gap:10px 26px;margin-top:14px}}.k div{{background:#f7f5f3;border-radius:10px;padding:12px 16px;line-height:1.55}}.k b{{color:#d6247a}}
</style><body>
<section><h1>쉬운피부 유튜브 프로필·채널아트 새 5종 (⑥~⑩)</h1>
<p style="color:#777;margin-top:6px">플레이보드 11월 뷰티 조회수 TOP 101 채널의 프로필 101개 · 채널아트 82개를 직접 모아 보고 만든 시안 · 2026-12-09</p>
<div class=k>
<div><b>프로필:</b> 약 4개 중 3개가 크리에이터 얼굴 사진. 얼굴이 아닌 채널은 ① 굵은 한글 이름(스타템픽·츄츄뷰뷰·심플뷰티) ② 캐릭터(뷰티템 다락방·파우치털이범·한입고래) 두 갈래.</div>
<div><b>채널아트:</b> ① 파스텔 단색에 이름만(Hong's·JINNEW·HAENI) ② 사람 누끼 + 이름 ③ 큰 한글 이름 ④ "구독하면 얻는 것" 한 줄 약속 ⑤ 깅엄·꽃무늬 같은 패턴 배경.</div>
<div><b>공통점:</b> 잘되는 채널은 색이 1~2개, 글자는 이름 + 한 줄이 전부. 배너 글자는 모두 가운데 안전 영역(1546×423) 안에 있음.</div>
<div><b>우리에게 맞게:</b> 어제 ①~⑤(굵은 글자·슬로건·물범·하늘·깅엄)와 겹치지 않게 매거진·제품·손글씨·비교·체크리스트 다섯 방향으로 새로 만듦. 모델 촬영 뒤엔 "모델 누끼 + 이름" 배너를 추가할 수 있음. 다른 채널의 문구·로고는 그대로 쓰지 않음.</div>
</div>
<p style="margin-top:16px;font-size:13px;color:#888">규격: 프로필 800×800(원형으로 잘림), 채널아트 2560×1440(PC는 가운데 2560×423, 모바일은 1546×423만 보임). 각 장 아래쪽에 실제로 보이는 부분을 잘라 넣음.</p>
</section>
{''.join(page(*s) for s in S)}
<section><h2>추천</h2><div class=k>
<div><b>1순위 ⑧ 손글씨 다이어리형</b><br>"일반인이 쉽게"라는 채널 약속과 가장 잘 맞음. 형광펜·손글씨를 썸네일·자막까지 그대로 이어 쓰면 채널 전체가 한 느낌이 됨.</div>
<div><b>2순위 ⑩ 체크리스트형</b><br>프로필이 가장 단순하고 또렷함. 정보 채널 느낌이 필요하면 이쪽.</div>
<div><b>섞기 가능</b><br>예: ⑩ 체크 프로필 + ⑧ 노트 배너, ⑥ "쉬" 프로필 + ⑦ 플랫레이 배너. 어제 ①~⑤와 섞어도 됨. 번호로 말해 주면 바로 맞춤.</div>
<div><b>파일 위치</b><br>channel-setup/design-쉬운피부/v5/ 에 프로필(800) · 채널아트(2560×1440) jpg 10장. 유튜브 스튜디오 → 맞춤설정 → 브랜딩에 바로 올리면 됨.</div>
</div></section></body>'''
open('/tmp/l5/42.html','w').write(html)
