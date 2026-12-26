import re,html,datetime
from data import S,AD
F=''.join(f"@font-face{{font-family:{n};src:url({f});font-weight:{w};unicode-range:{r}}}" for n,p,ws in [('N','noto-sans-kr',(400,700,900))] for w in ws for f,r in [(f'{p}-latin-{w}-normal.woff2','U+0000-00FF,U+2000-206F'),(f'{p}-korean-{w}-normal.woff2','U+3000-303F,U+AC00-D7AF,U+1100-11FF,U+3130-318F,U+FF00-FFEF')])
CSS=F+'''@page{size:A4;margin:13mm 13mm}body{font-family:N,"Noto Sans CJK KR",sans-serif;font-size:10pt;line-height:1.6;color:#1a1a1a;margin:0;word-break:keep-all}
h1{font-size:19pt;font-weight:900;margin:0;line-height:1.35;color:#2c3e63}h2{font-size:12.5pt;font-weight:900;margin:16px 0 6px;color:#2c3e63;break-after:avoid}
.sub{color:#555;font-size:9.4pt;margin:3px 0 10px}table{width:100%;border-collapse:collapse;margin:4px 0 8px;font-size:9.2pt}tr{break-inside:avoid}
th,td{border:1px solid #c8cdd8;padding:5px 7px;vertical-align:top;text-align:left}th{background:#eef1f7;font-weight:700}
.sec td{background:#2c3e63;color:#fff;font-weight:900;font-size:10.5pt;break-after:avoid}.sec{break-after:avoid}td.l{font-size:11.6pt;line-height:1.75}td.a{font-size:8.9pt;color:#444}
.k{font-weight:900;color:#c0262d}.y{background:#ffec7a;padding:0 3px;font-weight:700}.box{background:#fff9d9;border:1px solid #ecd873;padding:8px 11px;margin:8px 0;break-inside:avoid}
ul{margin:4px 0;padding-left:18px}li{margin:2px 0}.pb{break-before:page}.th{display:flex;gap:10px}.th div{flex:1;border:1px solid #c8cdd8;background:#fffdf0;text-align:center;font-weight:900;font-size:13pt;padding:14px 4px;line-height:1.4;color:#2c3e63}
a{color:#1f5fbf;word-break:break-all}.s{font-size:8.6pt;color:#555}'''
def m(t):
    t=html.escape(t,quote=False);t=re.sub(r'⟦(.+?)⟧',r'<span class="y">[\1]</span>',t);t=re.sub(r'\*(.+?)\*',r'<span class="k">\1</span>',t);return t.replace('\n','<br>')
def tb(h,rows,w=None,c=None):
    w=w or ['']*len(h);o='<table><tr>'+''.join(f'<th style="width:{a}">{x}</th>' if a else f'<th>{x}</th>' for x,a in zip(h,w))+'</tr>'
    return o+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
def secs(t):
    t=re.sub(r'\n?\(B\..*','',t,flags=re.S);t=re.sub(r'\(A\..*?\) ','',t);return len(re.sub(r'[*⟦⟧]','',t))/5.8+0.8
def page(t,b): return f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>{t}</title><style>{CSS}</style><body>{b}</body></html>'
def ang(z):
    z=re.sub(r'(?:[가-힣]+ ){0,2}가까이',lambda k:'B '+k.group(0).strip(),z);return z.replace('정면','A 정면').replace('위에서','C 위에서')
def fm(x): x=int(round(x));return f'{x//60}:{x%60:02d}'
def total(s): return sum(secs(l) for _,r in s['lines'] for _,l in r)
if __name__=='__main__':
  for s in S:
    T=total(s);b=f'<h1>{s["title"]}</h1><div class="sub">{s["model"]} · 담당 고민: {s["key"]} · 1일째 영상 · 말하는 시간 약 {int(T//60)}분 {int(T%60)//5*5}초 (동작 시간 별도)</div>'
    b+=f'<div class="box"><b>이 영상은</b> {s["one"]}입니다. 외우지 않으셔도 돼요. 뜻만 같으면 평소 말투로 바꿔 말씀하셔도 좋아요. 단, <b>효과를 더 좋게 말하는 문장은 넣지 말아 주세요.</b></div>'
    b+='<h2>1. 촬영 전에 채울 칸</h2><p style="margin:0 0 4px">노란 칸은 <b>본인이 실제로 겪은 것만</b> 넣어 주세요. 좋은 점도 아쉬운 점도 저희가 정해 드리지 않아요.</p>'
    b+=tb(['칸','어떻게 채우나요','내 답'],[(f'<span class="y">{a}</span>',c,'') for a,c in s['fills']],['24%','','26%'])
    b+=f'<h2>2. 준비물</h2><p style="margin:0">{s["props"]}</p>'
    b+='<h2>3. 지켜 주세요</h2><ul><li>가로로 한 번만 찍고, 얼굴과 제품은 화면 가운데에 둡니다. 앵글은 A 정면(가슴 위), B 가까이, C 위에서 세 가지예요. 자세한 설정은 촬영 안내서를 봐 주세요.</li><li>피부 보정, 뷰티 필터, 색 보정은 모두 꺼 주세요.</li><li>14일째, 28일째에도 같은 자리에서 찍습니다. 자리와 조명을 휴대폰 사진으로 남겨 주세요.</li><li>쓰는 도중 따갑거나 빨개지면 바로 씻어 내고 촬영을 멈춘 뒤 알려 주세요.</li><li>출연료를 받았다는 문장은 빼지 말아 주세요.</li></ul>'
    b+='<h2 class="pb">4. 대본</h2><p class="s" style="margin:0 0 4px">빨간 글씨만 살짝 힘주고, 나머지는 친한 언니에게 말하듯 편하게. 한 순서(고민, 사용 장면 등) 안에서는 되도록 끊지 말고 이어서 찍어 주세요.</p><table><tr><th style="width:9%">시간</th><th style="width:25%">동작</th><th>대사</th></tr>'
    t=0
    for sec,rows in s['lines']:
      b+=f'<tr class="sec"><td colspan="3">{sec}</td></tr>'
      for a,l in rows:
        b+=f'<tr><td>{fm(t)}</td><td class="a">{a}</td><td class="l">{m(l)}</td></tr>';t+=secs(l)
    b+='</table>'
    b+='<h2 class="pb">5. 촬영 장면 목록</h2>'+tb(['','장면','찍는 내용','앵글·길이','찍음'],[(i,f'<b>{x}</b>',y,ang(z),'□') for i,(x,y,z) in enumerate(s['shots'],1)],['5%','17%','','25%','8%'])
    b+='<h2>6. 제목 후보 5개</h2><ol style="margin:4px 0;padding-left:20px">'+''.join(f'<li>{x}{" <b>(추천)</b>" if i==0 else ""}</li>' for i,x in enumerate(s['titles']))+f'</ol><p class="s">{s["swap"]}.</p>'
    b+='<h2>7. 썸네일 문구 3개</h2><div class="th">'+''.join('<div>'+x.replace('\n','<br>')+'</div>' for x in s['thumbs'])+'</div>'
    b+=f'<h2>8. 편집할 때 넣을 글씨</h2><p style="margin:0">{m(AD)}<br>협찬이나 자사 제품이면 첫 장면과 제목 앞에 "광고"를 넣고, 대사의 제품 출처도 똑같이 말합니다.</p>'
    open(s['file']+'.html','w').write(page(s['title'],b));print(s['file'],fm(T))
