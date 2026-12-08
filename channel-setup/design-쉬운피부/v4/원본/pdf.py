from gen import FF
S=[('1_볼드텍스트','① 볼드 텍스트형','빨강 + 연분홍','스타템픽 · 츄츄뷰뷰 · 심플뷰티처럼 얼굴 없이 굵은 한글 이름 하나로 기억시키는 방식.','작은 화면(구독 목록·댓글)에서 가장 잘 읽힘. 색 하나라 썸네일·쇼츠 자막과 맞추기 쉬움.','개성은 약함. 빨강은 "세일" 느낌이 날 수 있음.'),
('2_약속슬로건','② 약속 슬로건형','마젠타 + 흰색','파우치털이범처럼 배너에 "시청자가 얻는 것"을 한 줄로 크게 쓰는 방식. 문구는 우리 말로 새로 씀.','배너만 봐도 채널이 뭘 주는지 바로 앎(짤컷 "시청자 기준 한 줄 브랜딩"과 같음).','글자가 많아 모바일에선 슬로건이 작아짐.'),
('3_마스코트','③ 마스코트형','복숭아 + 수건 쓴 아기물범','뷰티템 다락방(토끼) · 파우치털이범(고양이) · 한입고래(고래)처럼 캐릭터로 얼굴을 대신하는 방식.','모델이 바뀌어도 채널 얼굴이 유지됨. 스티커·굿즈·쇼츠 리액션에 재사용.','캐릭터를 영상마다 쓰지 않으면 힘이 약함. 최종본은 전문 일러스트로 다듬는 것을 권장.'),
('4_미니멀하늘','④ 미니멀 감성형','하늘 그라데이션 + 세리프','Hong\'s · JINNEW · HAENI · Bell.O처럼 파스텔 배경에 이름만 얇게 두는 방식.','고급·깨끗한 인상, 나중에 자사 브랜드(제품)로 이어가기 좋음.','"쉽다"는 느낌보다 "예쁘다"에 가까움. 작은 프로필에선 얇은 글자가 약함.'),
('5_깅엄라벨','⑤ 패턴 + 스티커 라벨형','민트 깅엄 + 크림 라벨','빌보(깅엄) · 세지(꽃무늬)처럼 배경 패턴으로 분위기를 만들고 이름을 라벨로 붙이는 방식.','친근하고 생활 밀착형. 패턴을 썸네일 테두리·자막 바에 그대로 씀.','패턴이 쇼츠 화면에선 산만할 수 있어 포인트로만 써야 함.')]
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
<section><h1>쉬운피부 유튜브 프로필·채널아트 5종</h1>
<p style="color:#777;margin-top:6px">플레이보드 11월 뷰티 조회수 TOP 101 채널의 프로필 101개 · 채널아트 82개를 직접 모아 보고 만든 시안 · 2026-12-08</p>
<div class=k>
<div><b>프로필:</b> 약 4개 중 3개가 크리에이터 얼굴 사진. 얼굴이 아닌 채널은 ① 굵은 한글 이름(스타템픽·츄츄뷰뷰·심플뷰티) ② 캐릭터(뷰티템 다락방·파우치털이범·한입고래) 두 갈래.</div>
<div><b>채널아트:</b> ① 파스텔 단색에 이름만(Hong's·JINNEW·HAENI) ② 사람 누끼 + 이름 ③ 큰 한글 이름 ④ "구독하면 얻는 것" 한 줄 약속 ⑤ 깅엄·꽃무늬 같은 패턴 배경.</div>
<div><b>공통점:</b> 잘되는 채널은 색이 1~2개, 글자는 이름 + 한 줄이 전부. 배너 글자는 모두 가운데 안전 영역(1546×423) 안에 있음.</div>
<div><b>우리에게 맞게:</b> 아직 얼굴(모델)이 없으니 이번 5종은 얼굴 없는 유형으로 만듦. 모델 촬영 뒤엔 "모델 누끼 + 이름" 배너를 추가로 만들 수 있음. 다른 채널의 문구·로고는 그대로 쓰지 않음.</div>
</div>
<p style="margin-top:16px;font-size:13px;color:#888">규격: 프로필 800×800(원형으로 잘림), 채널아트 2560×1440(PC는 가운데 2560×423, 모바일은 1546×423만 보임). 각 장 아래쪽에 실제로 보이는 부분을 잘라 넣음.</p>
</section>
{''.join(page(*s) for s in S)}
<section><h2>추천</h2><div class=k>
<div><b>1순위 ③ 마스코트형</b><br>모델 외주라 사람이 바뀔 수 있는데, 캐릭터가 채널 얼굴을 지켜 줌. 쇼츠 리액션·고정 댓글·굿즈까지 이어짐. 뽑히면 캐릭터를 다듬어 표정 몇 개를 더 만듦.</div>
<div><b>2순위 ① 볼드 텍스트형</b><br>제일 잘 읽히고 바로 쓸 수 있음. 마스코트가 부담되면 이걸로 시작.</div>
<div><b>섞기 가능</b><br>예: ③ 프로필 + ② 슬로건 배너, ① 프로필 + ⑤ 패턴 배너. 번호로 말해 주면 그 조합으로 바로 맞춤.</div>
<div><b>파일 위치</b><br>channel-setup/design-쉬운피부/v4/ 에 프로필(800) · 채널아트(2560×1440) jpg 10장. 유튜브 스튜디오 → 맞춤설정 → 브랜딩에 바로 올리면 됨.</div>
</div></section></body>'''
open('41.html','w').write(html)
