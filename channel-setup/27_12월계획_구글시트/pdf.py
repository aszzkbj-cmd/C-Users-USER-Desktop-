import json,html,re
from data import *
eps=json.load(open('eps.json')); summ=json.load(open('summary.json'))
E=html.escape
CH={'간큰남편':'#FCE4D6','제휴':'#E2EFDA','화장품':'#FFF2CC','점검':'#EDEDED','음악 유튜브':'#E4DFEC','쉼':'#F2F2F2'}
def chan(t):
    if t.startswith('음악'): return '음악 유튜브'
    if t.startswith('쉼'): return '쉼'
    if '제휴' in t: return '제휴'
    if '화장품 조사' in t: return '화장품'
    if '점검' in t and not ('롱폼' in t or '쇼츠' in t): return '점검'
    return '간큰남편'
css="""@font-face{font-family:N;src:url(fonts/noto-sans-kr-korean-400-normal.woff2)}@font-face{font-family:N;font-weight:700;src:url(fonts/noto-sans-kr-korean-700-normal.woff2)}
@page{size:A4 landscape;margin:12mm}body{font-family:N,sans-serif;font-size:9.5pt;color:#222}
h1{font-size:18pt;margin:0 0 4px}h2{font-size:13pt;margin:18px 0 6px;page-break-after:avoid}.sub{color:#666;margin-bottom:10px}
table{border-collapse:collapse;width:100%;margin-bottom:8px}td,th{border:1px solid #bbb;padding:4px 5px;vertical-align:top}th{background:#1F3864;color:#fff}
.wk td{height:34px;font-size:8.5pt;width:13%}.wk td:first-child{width:8%;font-weight:700;text-align:center}
.ep{page-break-inside:auto}.eph{color:#fff;padding:5px 8px;font-weight:700;margin-top:14px}.meta{background:#D9E1F2;padding:5px 8px;font-size:8.5pt;margin-bottom:4px}
.y{background:#FFFF00}.br{page-break-before:always}tr{page-break-inside:avoid}"""
o=[f"<html><head><meta charset=utf-8><style>{css}</style></head><body>"]
o.append("<h1>12월 계획 · 할 일 목록</h1><div class=sub>12/1 ~ 1/3 · 토요일은 쉼 · 음악 유튜브 칸은 직접 채워 쓰세요 · 구글 시트와 같은 내용</div>")
o.append("<table><tr><th>날짜</th><th>요일</th><th>시간</th><th>채널</th><th>할 일</th><th>완료</th></tr>")
for d,w,t,c,todo in TODO:
    o.append(f"<tr><td>{d}</td><td>{w}</td><td>{t}</td><td style='background:{CH[c]}'>{c}</td><td>{E(todo)}</td><td style='width:5%'>☐</td></tr>")
o.append("</table>")
o.append("<h1 class=br>12월 주간 계획표</h1><div class=sub>한 주 약 6시간 · 평일 07~18시 본업 · 주황 간큰남편 · 초록 제휴 · 노랑 화장품 조사 · 회색 점검 · 보라 음악 유튜브(내용은 직접)</div>")
for i,(title,dates,cells) in enumerate(WEEKS):
    if i in (2,4): o.append("<div class=br></div>")
    o.append(f"<h2>{title}</h2><table class=wk><tr><th>시간</th>"+"".join(f"<th>{d} ({w})</th>" for d,w in zip(dates,DAYS))+"</tr>")
    rest=[k[0] for k in cells if k[1]=='*']
    for si,s in enumerate(SLOTS):
        o.append(f"<tr><td>{s}</td>")
        for di in range(7):
            if di in rest:
                if si==0: o.append(f"<td rowspan={len(SLOTS)} style='background:#F2F2F2;text-align:center;vertical-align:middle;color:#888'>쉼</td>")
                continue
            v=cells.get((di,s))
            o.append(f"<td style='background:{CH[chan(v)]}'>{E(v)}</td>" if v else "<td></td>")
        o.append("</tr>")
    o.append("</table>")
o.append("<h1 class=br>간큰남편 대본</h1><div class=sub>노란 칸 [직접 해 보니]는 실제 경험으로 채우기 · 3문장 이상 내 말로 고쳐 녹음 · 효능 단정 금지</div>")
o.append("<table><tr><th>편</th><th>제목</th><th>촬영·녹음</th><th>공개일</th></tr>"+"".join(f"<tr><td>{a}</td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a,b,c,d in summ)+"</table>")
for ep,(key,name,shoot,pub) in zip(eps,summ):
    col='#C55A11' if key.startswith('롱폼') else '#2F5597'
    o.append(f"<div class='ep{' br' if key in ('롱폼 #1','롱폼 #2','롱폼 #3','쇼츠 #1') else ''}'><div class=eph style='background:{col}'>{key} · {E(name)} · 공개 {E(pub)}</div>")
    for m in ep['meta']: o.append(f"<div class=meta>{E(m)}</div>")
    o.append("<table><tr><th style='width:8%'>시간</th><th style='width:30%'>찍을 장면</th><th style='width:40%'>녹음 대사</th><th>화면 글</th></tr>")
    for t,a,l,s in ep['rows'][1:]:
        y=" class=y" if '직접 해 보니' in l else ""
        o.append(f"<tr><td>{E(t)}</td><td>{E(a)}</td><td{y}>{E(l)}</td><td>{E(s)}</td></tr>")
    o.append("</table></div>")
o.append("</body></html>")
open('plan.html','w').write("".join(o))
