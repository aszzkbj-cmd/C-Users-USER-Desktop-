import json
FF='''@font-face{font-family:PT;src:url(fonts/Pretendard-Light.woff2);font-weight:300}@font-face{font-family:PT;src:url(fonts/Pretendard-Medium.woff2);font-weight:500}@font-face{font-family:PT;src:url(fonts/Pretendard-Bold.woff2);font-weight:700}@font-face{font-family:PT;src:url(fonts/Pretendard-Black.woff2);font-weight:900}
@font-face{font-family:GG;src:url(fonts/gaegu-latin-700-normal.woff2)}@font-face{font-family:GGK;src:url(fonts/gaegu-korean-700-normal.woff2)}
@font-face{font-family:NS;src:url(fonts/noto-serif-kr-korean-900-normal.woff2)}
@font-face{font-family:DH;src:url(fonts/do-hyeon-korean-400-normal.woff2)}
*{margin:0;box-sizing:border-box}body{overflow:hidden;font-family:PT}.c{display:flex;align-items:center;justify-content:center;flex-direction:column}.ab{position:absolute}'''
P={}
def pg(k,w,h,b):P[k]=(w,h,b)
SAFE='position:relative;width:1546px;height:423px;display:flex;align-items:center'
def banner(bg,inner,deco=''):
    return f'<div class="c" style="width:2560px;height:1440px;{bg};position:relative;overflow:hidden">{deco}<div style="{SAFE}">{inner}</div></div>'

# ⑥ 뷰티 매거진 커버형 (검정+골드, 명조 마스트헤드)
INK,GD='#141414','#c9a46a'
pg('6_매거진커버_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;background:{INK}">
<div style="font-family:NS;font-size:300px;line-height:1;color:#fff">쉬</div>
<div style="font-weight:700;font-size:34px;letter-spacing:.45em;color:{GD};margin:28px 0 0 .45em">EASY SKIN</div></div>''')
pg('6_매거진커버_배너',2560,1440,banner(f'background:{INK}',f'''
<div style="width:100%;padding:0 60px;display:flex;align-items:center;justify-content:space-between;color:#fff">
<div><div style="font-weight:700;font-size:34px;letter-spacing:.4em;color:{GD}">EASY SKIN MAGAZINE</div>
<div style="font-family:NS;font-size:230px;line-height:1.05;margin-top:6px">쉬운피부</div></div>
<div style="border-left:3px solid {GD};padding-left:50px;font-size:42px;line-height:1.7">
<div style="font-weight:900;font-size:54px">일반인을 위한 뷰티채널</div>
<div style="font-weight:300">이번 주 쉬운 꿀팁 5가지</div>
<div style="font-weight:700;color:{GD}">VOL. 매주 수 · 일</div></div></div>''',
f'<div class="ab" style="left:120px;right:120px;top:120px;bottom:120px;border:2px solid rgba(201,164,106,.35)"></div>'))

# ⑦ 화장품 플랫레이형 (일러스트 화장품이 배너를 둘러쌈)
def bottle(x,y,r,kind,s=1):
    t=f'position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg) scale({s})'
    if kind=='toner': return f'<div style="{t}"><div style="width:70px;height:60px;margin:0 auto;background:#f2b8c6;border-radius:10px 10px 0 0"></div><div style="width:180px;height:330px;background:#ffe3ea;border:6px solid #f2b8c6;border-radius:30px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:34px;color:#d07a92">TONER</div></div>'
    if kind=='jar': return f'<div style="{t}"><div style="width:260px;height:70px;background:#9fd3c7;border-radius:16px"></div><div style="width:260px;height:150px;background:#e4f5f1;border:6px solid #9fd3c7;border-top:0;border-radius:0 0 40px 40px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:32px;color:#5aa596">CREAM</div></div>'
    if kind=='tube': return f'<div style="{t}"><div style="width:150px;height:360px;background:#fff6d6;border:6px solid #f2cf6b;border-radius:20px 20px 60px 60px;display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;font-weight:900;font-size:32px;color:#c9a33a">SUN CREAM</div><div style="width:80px;height:50px;margin:0 auto;background:#f2cf6b;border-radius:0 0 12px 12px"></div></div>'
    if kind=='drop': return f'<div style="{t}"><div style="width:44px;height:110px;margin:0 auto;background:#b9a6e8;border-radius:22px 22px 6px 6px"></div><div style="width:130px;height:200px;background:#efe9fb;border:6px solid #b9a6e8;border-radius:26px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:28px;color:#8a76c4">SERUM</div></div>'
    if kind=='pad': return f'<div style="{t};width:150px;height:150px;border-radius:50%;background:#fff;border:6px solid #e8dccd"></div>'
CR='background:#faf6f0'
pg('7_플랫레이_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;{CR};position:relative;overflow:hidden">
{bottle(70,150,-12,'toner',.9)}{bottle(520,420,14,'jar',.9)}{bottle(560,60,18,'drop',.8)}
<div class="c" style="position:relative;background:#fff;border-radius:40px;padding:40px 50px;box-shadow:0 12px 40px rgba(0,0,0,.08)">
<div style="font-family:DH;font-size:150px;line-height:1;color:#3a3330">쉬운<br>피부</div></div></div>''')
pg('7_플랫레이_배너',2560,1440,banner(CR,'''
<div style="width:100%;text-align:center"><div style="display:inline-block;background:#fff;border-radius:50px;padding:40px 110px;box-shadow:0 16px 50px rgba(0,0,0,.07)">
<div style="font-family:DH;font-size:200px;line-height:1;color:#3a3330">쉬운피부</div>
<div style="font-weight:700;font-size:46px;color:#8a7a70;margin-top:18px">내 파우치 속 화장품으로 쉽게 · 매주 수 · 일</div></div></div>''',
bottle(130,330,-14,'toner')+bottle(420,880,8,'jar')+bottle(2060,300,12,'tube')+bottle(2200,860,-10,'drop')+bottle(1700,1100,0,'pad')+bottle(700,120,0,'pad',.7)))

# ⑧ 손글씨 다이어리형 (모눈 노트 + 형광펜 + 낙서)
NOTE='background-color:#fffdf7;background-image:linear-gradient(#e9eef5 2px,transparent 2px),linear-gradient(90deg,#e9eef5 2px,transparent 2px);background-size:{s}px {s}px'
DOOD='''<svg width="{w}" height="{w}" viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px"><path d="{d}" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
star='M50 8 L61 38 L93 38 L67 57 L77 89 L50 70 L23 89 L33 57 L7 38 L39 38Z'
heart='M50 85 C10 55 15 20 38 20 C46 20 50 28 50 32 C50 28 54 20 62 20 C85 20 90 55 50 85Z'
spark='M50 10 L50 90 M10 50 L90 50 M22 22 L78 78 M78 22 L22 78'
pg('8_손글씨다이어리_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;{NOTE.format(s=50)};position:relative">
<div style="position:relative"><div class="ab" style="left:-20px;right:-20px;bottom:30px;height:90px;background:#ffe66d;transform:rotate(-2deg)"></div>
<div style="position:relative;font-family:GG,GGK;letter-spacing:-.09em;font-size:200px;line-height:1;color:#2c3e63;text-align:center">쉬운<br>피부</div></div>
{DOOD.format(w=110,x=600,y=110,d=heart,c='#ff7a8a')}{DOOD.format(w=90,x=110,y=600,d=star,c='#5fb3f0')}</div>''')
pg('8_손글씨다이어리_배너',2560,1440,banner(NOTE.format(s=64),'''
<div style="width:100%;text-align:center;position:relative">
<div style="position:relative;display:inline-block"><div class="ab" style="left:-30px;right:-30px;bottom:24px;height:100px;background:#ffe66d;transform:rotate(-1.5deg)"></div>
<div style="position:relative;font-family:GG,GGK;letter-spacing:-.09em;font-size:230px;line-height:1;color:#2c3e63">쉬운피부 노트</div></div>
<div style="font-family:GG,GGK;letter-spacing:-.09em;font-size:70px;color:#ff6b7f;margin-top:22px">오늘 배운 피부 꿀팁, 바로 따라 하기 ✓</div>
<div style="font-family:GG,GGK;letter-spacing:-.09em;font-size:52px;color:#6b7a99;margin-top:8px">일반인을 위한 뷰티채널 · 매주 수 · 일</div></div>''',
DOOD.format(w=160,x=520,y=560,d=heart,c='#ff7a8a')+DOOD.format(w=130,x=1900,y=540,d=star,c='#5fb3f0')+DOOD.format(w=100,x=2000,y=860,d=spark,c='#ffc23d')+DOOD.format(w=90,x=600,y=860,d=spark,c='#7cc98f')))

# ⑨ 비포·애프터 스플릿형 (어렵게 → 쉽게)
pg('9_비포애프터_프로필',800,800,'''<div style="width:800px;height:800px;position:relative;background:linear-gradient(135deg,#cfd3d8 50%,#ffd6c2 50%)">
<div class="c ab" style="inset:0"><div class="c" style="width:520px;height:520px;border-radius:50%;background:#fff;box-shadow:0 10px 40px rgba(0,0,0,.1)">
<div style="font-weight:900;font-size:140px;line-height:1.05;color:#2b2b2b;text-align:center;letter-spacing:-.04em">쉬운<br><span style="color:#ff7a50">피부</span></div></div></div></div>''')
pg('9_비포애프터_배너',2560,1440,'''<div style="width:2560px;height:1440px;position:relative;overflow:hidden;background:linear-gradient(90deg,#d5d8dd 0 50%,#ffdcc9 50% 100%)">
<div class="ab" style="left:0;width:1280px;top:0;bottom:0;background-image:radial-gradient(#bfc3c9 3px,transparent 3px);background-size:40px 40px;opacity:.6"></div>
<div class="ab" style="left:1280px;right:0;top:0;bottom:0;background:radial-gradient(circle at 70% 50%,rgba(255,255,255,.7),transparent 60%)"></div>
<div class="c ab" style="left:507px;top:508px;width:1546px;height:423px;flex-direction:row;justify-content:space-between">
<div style="width:560px;text-align:center"><div style="font-weight:700;font-size:44px;color:#7a8089">BEFORE</div><div style="font-weight:900;font-size:96px;color:#5c626b;text-decoration:line-through;text-decoration-thickness:8px">어려운 피부</div><div style="font-weight:500;font-size:38px;color:#7a8089;margin-top:10px">10단계 · 비싼 템 · 헷갈림</div></div>
<div class="c" style="width:200px;height:200px;border-radius:50%;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.12);font-weight:900;font-size:110px;color:#ff7a50">→</div>
<div style="width:620px;text-align:center"><div style="font-weight:700;font-size:44px;color:#ff7a50">AFTER</div><div style="font-weight:900;font-size:130px;line-height:1.05;color:#2b2b2b;letter-spacing:-.04em">쉬운피부</div><div style="font-weight:700;font-size:38px;color:#b35a3a;margin-top:10px">일반인을 위한 뷰티채널 · 수 · 일</div></div></div></div>''')

# ⑩ 3단계 체크리스트형 (네이비+라임, 정보 채널 느낌)
NV,LM='#1f2a5a','#c8f26b'
pg('10_체크리스트_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;background:{NV}">
<div class="c" style="width:250px;height:250px;border-radius:60px;background:{LM};margin-bottom:40px"><svg width="160" height="160" viewBox="0 0 100 100"><path d="M18 52 L42 76 L84 26" fill="none" stroke="{NV}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div style="font-weight:900;font-size:120px;color:#fff;letter-spacing:-.04em">쉬운피부</div></div>''')
def step(n,t,on=True):
    return f'<div style="display:flex;align-items:center;gap:22px;margin:10px 0"><div class="c" style="width:76px;height:76px;border-radius:20px;background:{LM if on else "transparent"};border:5px solid {LM}"><svg width="48" height="48" viewBox="0 0 100 100"><path d="M18 52 L42 76 L84 26" fill="none" stroke="{NV}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-weight:700;font-size:50px;color:#fff">{t}</div></div>'
pg('10_체크리스트_배너',2560,1440,banner(f'background:{NV}',f'''
<div style="width:100%;padding:0 60px;display:flex;align-items:center;justify-content:space-between">
<div><div style="font-weight:700;font-size:44px;color:{LM}">일반인을 위한 뷰티채널</div>
<div style="font-weight:900;font-size:220px;line-height:1.05;color:#fff;letter-spacing:-.05em">쉬운피부</div>
<div style="font-weight:500;font-size:42px;color:#aab4dd">매주 수 · 일, 따라 하기만 하면 되는 피부 관리</div></div>
<div>{step(1,'오늘 고민 고르기')}{step(2,'꿀팁 5가지 보기')}{step(3,'내 피부에 해 보기')}</div></div>''',
f'<div class="ab" style="right:-200px;top:-200px;width:700px;height:700px;border-radius:50%;border:60px solid rgba(200,242,107,.12)"></div><div class="ab" style="left:-150px;bottom:-250px;width:600px;height:600px;border-radius:50%;border:60px solid rgba(200,242,107,.12)"></div>'))

for k,(w,h,b) in P.items():
    open(k+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{FF}</style><body style="width:{w}px;height:{h}px">{b}</body>')
json.dump({k:[w,h] for k,(w,h,b) in P.items()},open('pages.json','w'),ensure_ascii=False)
