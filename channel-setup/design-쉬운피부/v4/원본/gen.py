import json
FF='''@font-face{font-family:PT;src:url(fonts/Pretendard-Light.woff2);font-weight:300}@font-face{font-family:PT;src:url(fonts/Pretendard-Medium.woff2);font-weight:500}@font-face{font-family:PT;src:url(fonts/Pretendard-Bold.woff2);font-weight:700}@font-face{font-family:PT;src:url(fonts/Pretendard-Black.woff2);font-weight:900}
@font-face{font-family:BH;src:url(fonts/black-han-sans-latin-400-normal.woff2)}@font-face{font-family:BHK;src:url(fonts/black-han-sans-korean-400-normal.woff2)}
@font-face{font-family:JU;src:url(fonts/jua-latin-400-normal.woff2)}@font-face{font-family:JUK;src:url(fonts/jua-korean-400-normal.woff2)}
@font-face{font-family:GB;src:url(fonts/gowun-batang-latin-700-normal.woff2)}@font-face{font-family:GBK;src:url(fonts/gowun-batang-korean-700-normal.woff2)}@font-face{font-family:GBK4;src:url(fonts/gowun-batang-korean-400-normal.woff2)}
*{margin:0;box-sizing:border-box}body{overflow:hidden;font-family:PT}.c{display:flex;align-items:center;justify-content:center;flex-direction:column}.ab{position:absolute}'''
P={}
def pg(k,w,h,b):P[k]=(w,h,b)
SAFE='position:relative;width:1546px;height:423px;display:flex;align-items:center'
def banner(bg,inner,deco=''):
    return f'<div class="c" style="width:2560px;height:1440px;{bg};position:relative;overflow:hidden">{deco}<div style="{SAFE}">{inner}</div></div>'

# 1 볼드 텍스트형 (빨강+연분홍)
R='#e8333c'
pg('1_볼드텍스트_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;background:{R}">
<div style="font-family:BH,BHK;font-size:250px;line-height:.98;color:#fff;text-align:center;letter-spacing:-.02em">쉬운<br>피부</div></div>''')
pg('1_볼드텍스트_배너',2560,1440,banner('background:#ffe9ea',f'''
<div style="width:100%;display:flex;align-items:center;justify-content:space-between">
<div style="font-family:BH,BHK;font-size:270px;line-height:1;color:{R};letter-spacing:-.03em">쉬운피부</div>
<div style="text-align:right">
<div style="display:inline-block;background:{R};color:#fff;font-weight:900;font-size:54px;padding:14px 30px;border-radius:14px">일반인을 위한 뷰티채널</div>
<div style="font-weight:700;font-size:44px;color:#5a2a2d;margin-top:26px">누구나 쉽게, 피부가 좋아지는 법</div>
<div style="font-weight:500;font-size:38px;color:#a04a50;margin-top:14px">매주 수 · 일 저녁 7시</div></div></div>''',
'<div class="ab" style="left:0;right:0;top:0;height:120px;background:#e8333c"></div><div class="ab" style="left:0;right:0;bottom:0;height:120px;background:#e8333c"></div>'))

# 2 가치약속 슬로건형 (마젠타)
M='#d6247a'
pg('2_약속슬로건_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;background:{M}">
<div class="c" style="width:600px;height:600px;border-radius:50%;background:#fff">
<div style="font-family:PT;font-weight:900;font-size:150px;line-height:1.02;color:{M};text-align:center;letter-spacing:-.04em">쉬운<br>피부</div>
<div style="font-weight:700;font-size:30px;letter-spacing:.35em;color:#f08ab8;margin:18px 0 0 .35em">EASY SKIN</div></div></div>''')
pg('2_약속슬로건_배너',2560,1440,banner(f'background:{M}',f'''
<div style="width:100%;text-align:center;color:#fff">
<div style="font-weight:500;font-size:46px;opacity:.9">어려운 피부 관리 말고,</div>
<div style="font-weight:900;font-size:150px;letter-spacing:-.04em;line-height:1.15;margin:6px 0 18px">오늘부터 <span style="background:#fff;color:{M};padding:0 26px;border-radius:24px">쉬운피부</span></div>
<div style="font-weight:700;font-size:46px">일반인을 위한 뷰티채널 · 매주 수 · 일 업로드</div></div>''',
'<div class="ab" style="left:-200px;top:-260px;width:900px;height:900px;border-radius:50%;background:rgba(255,255,255,.08)"></div><div class="ab" style="right:-160px;bottom:-300px;width:1000px;height:1000px;border-radius:50%;background:rgba(255,255,255,.08)"></div>'))

# 3 마스코트형 (수건 쓴 아기물범 + 복숭아색)
SEAL='''<svg viewBox="0 0 400 400" width="{w}" height="{w}" xmlns="http://www.w3.org/2000/svg">
<g stroke="#3b3542" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<ellipse cx="200" cy="300" rx="150" ry="88" fill="#f4f5fa"/>
<ellipse cx="78" cy="318" rx="44" ry="24" fill="#e6e8f2" transform="rotate(-25 78 318)"/>
<ellipse cx="200" cy="200" rx="128" ry="118" fill="#f8f9fd"/>
<path d="M78 170 Q85 70 200 64 Q315 70 322 170 Q300 128 200 124 Q100 128 78 170Z" fill="#ff8fa8"/>
<path d="M100 140 Q200 104 300 140" fill="none" stroke="#e66b88" stroke-width="5"/>
<circle cx="292" cy="78" r="30" fill="#ff8fa8"/>
<path d="M286 300 l30 -78 l26 10 l-30 78z" fill="#8fd9c8"/><path d="M316 222 l26 10 l6 -16 l-26 -10z" fill="#3b3542"/>
<ellipse cx="300" cy="300" rx="44" ry="24" fill="#e6e8f2" transform="rotate(-50 300 300)"/>
</g>
<ellipse cx="152" cy="198" rx="15" ry="19" fill="#2b2733"/><ellipse cx="248" cy="198" rx="15" ry="19" fill="#2b2733"/>
<circle cx="157" cy="191" r="6" fill="#fff"/><circle cx="253" cy="191" r="6" fill="#fff"/>
<ellipse cx="122" cy="236" rx="22" ry="12" fill="#ffb0c0" opacity=".8"/><ellipse cx="278" cy="236" rx="22" ry="12" fill="#ffb0c0" opacity=".8"/>
<path d="M188 222 Q200 216 212 222 Q206 234 200 234 Q194 234 188 222Z" fill="#3b3542"/>
<path d="M200 236 Q192 250 180 246 M200 236 Q208 250 220 246" fill="none" stroke="#3b3542" stroke-width="5" stroke-linecap="round"/>
<g fill="#3b3542"><circle cx="168" cy="240" r="3"/><circle cx="160" cy="232" r="3"/><circle cx="232" cy="240" r="3"/><circle cx="240" cy="232" r="3"/></g>
</svg>'''
PE='#ffd9c9'
pg('3_마스코트_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;background:{PE}">
<div style="margin-top:10px">{SEAL.format(w=600)}</div></div>''')
pg('3_마스코트_배너',2560,1440,banner(f'background:{PE}',f'''
<div style="display:flex;align-items:center;gap:60px;width:100%;justify-content:center">
<div style="margin-top:30px">{SEAL.format(w=400)}</div>
<div><div style="font-family:JU,JUK;font-size:190px;line-height:1;color:#3b3542">쉬운피부</div>
<div style="font-family:JU,JUK;font-size:58px;color:#d9566f;margin-top:22px">물범이랑 같이 쉬운 피부 관리</div>
<div style="font-weight:700;font-size:40px;color:#6b5a5f;margin-top:14px">일반인을 위한 뷰티채널 · 매주 수 · 일</div></div></div>''',
''.join(f'<div class="ab" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:.45"></div>' for x,y,s in [(180,300,60),(420,1080,90),(2200,340,80),(2380,1000,50),(1960,1180,40),(300,760,36)])))

# 4 미니멀 하늘형
SK='background:linear-gradient(180deg,#bcdcf5 0%,#dcecf8 55%,#f6f9fc 100%)'
pg('4_미니멀하늘_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;{SK}">
<div style="font-family:GBK,GB;font-size:140px;line-height:1.1;color:#2d4a66;text-align:center">쉬운<br>피부</div>
<div style="font-family:GB;font-size:34px;letter-spacing:.3em;color:#6f93b5;margin:22px 0 0 .3em">Easy Skin</div></div>''')
cloud=lambda x,y,s,o: f'<div class="ab" style="left:{x}px;top:{y}px;width:{s}px;height:{int(s*.38)}px;border-radius:{s}px;background:#fff;opacity:{o};filter:blur(6px)"></div>'
pg('4_미니멀하늘_배너',2560,1440,banner(SK,'''
<div style="width:100%;text-align:center">
<div style="font-family:GB;font-size:52px;letter-spacing:.4em;color:#6f93b5;margin-left:.4em">Easy Skin</div>
<div style="font-family:GBK,GB;font-size:190px;line-height:1.1;color:#2d4a66;margin:10px 0 20px">쉬운피부</div>
<div style="font-weight:500;font-size:42px;color:#4c6a87;letter-spacing:.06em">일반인이 누구나 쉽게 피부가 좋아지는 채널</div></div>''',
cloud(160,380,520,.8)+cloud(380,470,300,.6)+cloud(1900,330,560,.75)+cloud(2050,440,330,.6)+cloud(700,1050,700,.7)+cloud(1700,1120,600,.65)))

# 5 깅엄 패턴 + 스티커 라벨
G='#7cc4a0'
GING=f'background-color:#fff;background-image:linear-gradient(90deg,rgba(124,196,160,.55) 50%,transparent 50%),linear-gradient(rgba(124,196,160,.55) 50%,transparent 50%);background-size:{{s}}px {{s}}px'
pg('5_깅엄라벨_프로필',800,800,f'''<div class="c" style="width:800px;height:800px;{GING.format(s=120)}">
<div class="c" style="width:560px;height:560px;border-radius:50%;background:#fffdf6;border:10px solid #2f5d48;box-shadow:0 10px 0 #2f5d48">
<div style="font-family:JU,JUK;font-size:150px;line-height:1.05;color:#2f5d48;text-align:center">쉬운<br>피부</div></div></div>''')
pg('5_깅엄라벨_배너',2560,1440,banner(GING.format(s=160),'''
<div style="width:100%;display:flex;justify-content:center">
<div style="background:#fffdf6;border:10px solid #2f5d48;border-radius:60px;box-shadow:0 14px 0 #2f5d48;padding:44px 110px;text-align:center;transform:rotate(-1.5deg)">
<div style="font-family:JU,JUK;font-size:170px;line-height:1;color:#2f5d48">쉬운피부</div>
<div style="font-family:JU,JUK;font-size:52px;color:#e0646e;margin-top:18px">일반인을 위한 뷰티채널 · 매주 수 · 일</div></div></div>'''))

for k,(w,h,b) in P.items():
    open(k+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{FF}</style><body style="width:{w}px;height:{h}px">{b}</body>')
json.dump({k:[w,h] for k,(w,h,b) in P.items()},open('pages.json','w'),ensure_ascii=False)
