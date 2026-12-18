# 쉬운피부 대본 생성기: 주제별 데이터 → 모델용 대본 HTML + 패스비아 기획 전체 HTML
import re, html, json, sys, importlib

CSS = open('/home/user/gen/style.css').read() + "\ntd.line{font-size:10.2pt}\n"
STAGE_CLS = {'훅':'X','예고':'X','문제':'P','문제·훅':'P','공감':'E','해결':'S','해결 더보기':'S','이익':'B','증거':'V','행동':'A','정리':'X','마무리':'X'}
TONE = {'S':('tS','세게'),'N':('tN','평소'),'Sl':('tSl','느리게'),'F':('tF','빠르게')}

def mk(line):
    """대사 표기: *세게*  ~또박또박~  ⟦노란칸⟧  / 0.3초  // 0.7초  ↗"""
    t = html.escape(line, quote=False)
    t = re.sub(r'⟦(.+?)⟧', r'<span class="y">[\1]</span>', t)
    t = re.sub(r'\*~(.+?)~\*', r'<span class="k u">\1</span>', t)
    t = re.sub(r'\*(.+?)\*', r'<span class="k">\1</span>', t)
    t = re.sub(r'~(.+?)~', r'<span class="u">\1</span>', t)
    t = t.replace(' // ', ' <span class="p2">//</span> ').replace(' / ', ' <span class="p1">/</span> ')
    t = t.replace('↗', '<span class="up">↗</span>')
    return t

def plain(line):
    t = re.sub(r'⟦(.+?)⟧', r'\1', line)
    return re.sub(r'[*~]', '', t).replace(' // ', ' ').replace(' / ', ' ').replace('↗', '')

def muse_voice(line):
    t = re.sub(r'⟦.+?⟧', '(결과 자리: 실촬영)', line)
    t = re.sub(r'\*~?(.+?)~?\*', r'[[\1]]', t)
    return t.replace('~', '')

def tone(t):
    out = re.sub(r'\{(S|N|Sl|F)\}', lambda m: f'<span class="tone {TONE[m.group(1)][0]}">{TONE[m.group(1)][1]}</span>', html.escape(t, quote=False))
    return out

def secs(line):
    n = len(plain(line))
    return max(2, round(n / 8.6))

def timeline(T):
    t = 0.0
    rows = []
    for i, c in enumerate(T['cuts'], 1):
        d = c.get('sec') or secs(c['line'])
        rows.append(dict(c, n=i, start=t, dur=d))
        t += d
    return rows, t

def fmt(t):
    t = int(round(t)); return f"{t//60}:{t%60:02d}"

def part_stats(rows, T):
    out = []
    for key, title in T['parts']:
        if key in ('open', 'close'): continue
        rs = [r for r in rows if r['part'] == key and not r.get('lf')]
        chars = sum(len(plain(r['line'])) for r in rs) + len(plain(T['short_end'][key])) - len(plain(rs[-1]['line']))
        out.append((title, sum(r['dur'] for r in rs), chars))
    return out

def head(title):
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'

def first3_table(T, why=False):
    h = '<table><tr><th style="width:9%">초</th><th style="width:33%">화면</th><th style="width:32%">소리</th>' + ('<th>왜</th>' if why else '') + '</tr>'
    for r in T['first3']:
        h += f'<tr><td class="t">{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td>' + (f'<td>{r[3]}</td>' if why else '') + '</tr>'
    return h + '</table>'

TONE_GUIDE = '''<table>
<tr><th style="width:24%">표시</th><th>읽는 법</th></tr>
<tr><td><span class="k">빨간 굵은 글씨</span></td><td><b>세게</b>: 한 톤 높이고 크게. 그 단어 바로 앞에서 반 박자 멈췄다가 친다. 한 문장에 1~2개만, 나머지는 힘 빼고 친구한테 말하듯 평소대로.</td></tr>
<tr><td><span class="u">밑줄</span></td><td><b>또박또박 느리게</b>: 숫자·제품명·성분명. 한 글자씩 들리게.</td></tr>
<tr><td><span class="p1">/</span> · <span class="p2">//</span></td><td>짧은 쉼 0.3초 · 긴 쉼 0.7초 (화면이 대신 말하는 자리. 편집에서 자르지 않음)</td></tr>
<tr><td><span class="up">↗</span></td><td>끝을 올려 묻듯이 (공감 질문: "~죠↗")</td></tr>
<tr><td>말투 칸 <span class="tone tS">세게</span><span class="tone tN">평소</span><span class="tone tSl">느리게</span><span class="tone tF">빠르게</span></td><td>문제·공감 대사는 0.9배 느리게, 방법(해결) 대사는 1.2배 빠르게 리듬 타며, 숫자는 느리게. 말투 칸의 감정 단어(단호·머쓱·한숨·다정)를 얼굴에도.</td></tr>
</table>'''

def products_table(T, model=True):
    if model:
        h = '<table><tr><th style="width:5%">번호</th><th style="width:40%">제품명 (실제 포장에 적힌 이름 그대로)</th><th style="width:15%">대사에서 부르는 말</th><th>주의</th></tr>'
        for p in T['products']:
            h += f'<tr><td class="c">{p["no"]}</td><td><b>{p["name"]}</b></td><td>{p["call"]}</td><td>{p.get("note_model","")}</td></tr>'
        return h + '</table>'
    h = '<table><tr><th style="width:5%">번호</th><th style="width:30%">정확한 제품명 (대사·자막 그대로)</th><th style="width:16%">대사에서 부르는 말</th><th>뮤즈 지시</th></tr>'
    for p in T['products']:
        h += f'<tr><td class="c">{p["no"]}</td><td>{p["name"]}</td><td>{p["call"]}</td><td>{p.get("muse","실물 사진 첨부")}</td></tr>'
    return h + '</table>'

def model_doc(T):
    rows, total = timeline(T)
    h = head(T['title'] + ' 모델용 대본')
    h += f'<h1>쉬운피부 · {T["title"]} · 모델용 대본</h1>'
    h += f'<div class="sub">약 {fmt(total).replace(":", "분 ")}초 · 컷 {len(rows)}개 · 이 대본 하나로 촬영과 녹음을 해 주세요 · 2026-12-18</div>'
    h += '<h2>1. 준비물</h2>' + products_table(T) + f'<p class="small">{T["tools"]}</p>'
    h += '<h2>2. 촬영 규칙</h2><ul>' + ''.join(f'<li>{x}</li>' for x in T['rules']) + '</ul>'
    h += '<h2>3. 말투 읽는 법</h2>' + TONE_GUIDE + f'<div class="box"><b>강약 연습 예:</b> {T["tone_example"]} <b>세게 아닌 부분까지 힘주면 다 같이 밋밋해져요.</b></div>'
    h += '<h2>4. 첫 3초</h2>' + first3_table(T)
    h += '<h2 class="pb">5. 대본 (컷 순서)</h2><p class="small">회색 줄은 롱폼에만 쓰는 컷이에요. 각 파트 끝 괄호 문장은 숏폼용 마지막 대사로 따로 한 번 더 녹음해 주세요. 노란 칸은 직접 해 본 결과로 채워 읽어 주세요(차이가 안 보이면 "차이 없었다").</p>'
    h += '<table><tr><th style="width:4%">컷</th><th style="width:6%">시간</th><th style="width:22%">화면 (앵글·동작)</th><th style="width:18%">이어지는 법</th><th style="width:38%">대사</th><th>말투</th></tr>'
    cur = None
    for r in rows:
        if r['part'] != cur:
            cur = r['part']; h += f'<tr class="sec"><td colspan="6">{dict(T["parts"])[cur]}</td></tr>'
        cls = ' class="lf"' if r.get('lf') else ''
        line = mk(r['line'])
        if r.get('short_end'):
            line += f'<br/><span class="small">(숏폼용 끝: {mk(T["short_end"][r["part"]])})</span>'
        h += f'<tr{cls}><td class="c">{r["n"]}</td><td class="t">{fmt(r["start"])}<br/>{r["dur"]}초</td><td>{r["screen"]}</td><td>{r["link"]}</td><td class="line">{line}</td><td>{tone(r["tone"])}</td></tr>'
    h += f'<tr><td></td><td class="t">{fmt(total)}</td><td colspan="4">끝</td></tr></table>'
    h += '<h2>6. 녹음</h2><ul><li>촬영 끝나고 따로, 조용한 방에서. 대사 칸 그대로, <b>빨간 글씨만 세게, 나머지는 친구한테 말하듯 평소처럼.</b></li><li>파트마다 두 번: 한 번은 표시대로, 한 번은 빨간 글씨를 조금 더 세게.</li><li>문제·공감은 조금 느리게, 방법(해결)은 조금 빠르게. 숫자·제품명은 또박또박.</li>'
    h += f'<li>{T["no_claim"]} 대본에 없는 말을 덧붙이지 말아 주세요.</li></ul></body></html>'
    return h

def plan_doc(T, model_no):
    rows, total = timeline(T)
    h = head(T['title'] + ' 기획 전체 (패스비아)')
    h += f'<h1>쉬운피부 · {T["title"]} · 기획 전체 문서 (패스비아)</h1>'
    h += f'<div class="sub">작성 2026-12-18 · 모델용 대본({model_no}번)과 한 쌍 · 주제 근거, 기획 요약, 참고 영상, 고정 설정, 말투 표기, 첫 3초, 패스비아 단계별 연출 대본, 뮤즈 시안 방법, 제품·증거 링크 · 약 {fmt(total).replace(":", "분 ")}초</div>'
    h += '<h2>1. 기획 요약</h2><table><tr><th style="width:16%">항목</th><th>내용</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in T['summary']) + '</table>'
    h += '<h3>패스비아 단계 비율 (숏폼 1편 약 30초 기준)</h3><table><tr><th style="width:12%">단계</th><th style="width:8%">비율</th><th>이 영상에서 하는 일</th></tr>'
    for (st, pct, txt) in T['pesbea']:
        h += f'<tr><td><span class="L {STAGE_CLS[st]}">{st}</span></td><td>{pct}</td><td>{txt}</td></tr>'
    h += '</table>'
    st = part_stats(rows, T)
    h += '<p class="small">숏폼으로 자르면(회색 줄 빼고, 숏폼용 끝 대사 넣고) ' + ' · '.join(f'{a.split("(")[0].strip()} 약 {b}초·{c}자' for a, b, c in st) + '. 해결 부분을 빠르게 읽어야 30초 안이에요. 넘치면 근거 숫자 문장을 자막으로만 넣어 주세요.</p>'
    h += '<h2>2. 참고 영상 (TOP10에서 가져온 것)</h2><table><tr><th style="width:30%">영상 (배수·조회수)</th><th style="width:35%">가져온 것</th><th>따라 하지 않은 것</th></tr>'
    for a, b, c in T['refs']:
        h += f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>'
    h += '</table>'
    h += '<h3>공감 문장 출처 (좋아요 많은 댓글)</h3><table><tr><th style="width:12%">좋아요</th><th style="width:48%">댓글 (요약)</th><th>대본에 쓴 줄</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in T['empathy']) + '</table>'
    h += '<h2>3. 고정 설정 (모든 컷 똑같이)</h2><table><tr><th style="width:14%">항목</th><th style="width:43%">모델 촬영</th><th>뮤즈 시안</th></tr>'
    for a, b, c in T.get('fixed', FIXED):
        h += f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>'
    h += '</table><h3>제품 고정 (이것 말고는 화면·대사에 나오면 안 됨)</h3>' + products_table(T, model=False)
    h += '<h2>4. 말투 표기법 (모델·뮤즈 공통)</h2>' + TONE_GUIDE + f'<div class="box"><b>강약 연습 예:</b> {T["tone_example"]}</div>'
    h += f'<h2>5. 첫 3초 ({T["first3_title"]})</h2>' + first3_table(T, why=True)
    h += '<h2 class="pb">6. 패스비아 단계별 연출 대본</h2><p class="small">"이어지는 법" = 앞 컷이 끝나는 동작과 이 컷이 시작하는 동작. 회색 줄은 롱폼만, 숏폼에선 빼요. 노란 칸은 실제 결과로 채워 읽기(안 보이면 "차이 없었다"). 뮤즈 열의 "실물"은 폰으로 직접 찍는 컷, "실촬영"은 결과 컷이라 시안에선 빈 화면.</p>'
    h += '<table><tr><th style="width:4%">컷</th><th style="width:5%">시간</th><th style="width:6%">패스비아 단계</th><th style="width:18%">화면 (앵글·동작)</th><th style="width:14%">이어지는 법</th><th style="width:28%">대사 (강조 표시)</th><th style="width:9%">말투</th><th style="width:12%">자막·근거</th><th style="width:4%">뮤즈</th></tr>'
    cur = None
    for r in rows:
        if r['part'] != cur:
            cur = r['part']; h += f'<tr class="sec"><td colspan="9">{dict(T["parts"])[cur]}</td></tr>'
        cls = ' class="lf"' if r.get('lf') else ''
        line = mk(r['line'])
        if r.get('short_end'):
            line += f'<br/><span class="small">(숏폼용 끝: {mk(T["short_end"][r["part"]])})</span>'
        stl = ''.join(f'<span class="L {STAGE_CLS[s]}">{s}</span> ' for s in r['stage'].split('+'))
        h += f'<tr{cls}><td class="c">{r["n"]}</td><td class="t">{fmt(r["start"])}<br/>{r["dur"]}초</td><td>{stl}</td><td>{r["screen"]}</td><td>{r["link"]}</td><td class="line">{line}</td><td>{tone(r["tone"])}</td><td>{r.get("cap","")}</td><td>{r.get("muse","뮤즈")}</td></tr>'
    h += f'<tr><td></td><td class="t">{fmt(total)}</td><td colspan="7">끝</td></tr></table>'
    # 뮤즈
    h += '<h2 class="pb">7. 뮤즈 시안 만드는 법</h2><div class="gbox">① 컷 하나씩(2~9초) 만들어 편집에서 이어 붙이기. ② 보습템 편과 <b>같은 인물 기준 이미지</b>를 모든 컷에 첨부(채널 얼굴 통일) + 그 컷 제품 실물 사진. ③ 앞 컷 마지막 프레임을 다음 컷 첫 프레임으로. ④ 아래 공통 블록을 모든 프롬프트 맨 앞에. ⑤ 강약이 밋밋하면 목소리 끄고 정준님이 4번 표기대로 폰 녹음해 얹기(최종본은 모델 목소리). ⑥ "실물" 컷은 폰으로 3~4초 직접 찍기, 글자는 전부 편집에서. ⑦ 사람이 움직이는 컷만 뮤즈로(크레딧 원칙 3).</div>'
    h += '<h3>공통 블록 (모든 컷 맨 앞에 복사)</h3><div class="pr">' + html.escape(T['muse_common']) + '</div>'
    h += '<h3>컷별 줄 (뮤즈 컷만, 공통 블록 뒤에 붙이기)</h3><table><tr><th style="width:5%">컷</th><th style="width:52%">화면 프롬프트</th><th>대사 (목소리 켤 때)</th></tr>'
    for r in rows:
        if r.get('muse', '뮤즈').startswith('뮤즈'):
            h += f'<tr><td class="c">{r["n"]}</td><td>{r["screen"]} 시작: {r["link"]}. {r["dur"]}초.</td><td>{html.escape(muse_voice(r["line"]))}</td></tr>'
    h += '</table>'
    h += '<h2>8. 모델에게 넘길 때</h2><ul>' + f'<li>모델에게는 <b>{model_no}번 모델용 대본</b>만 보내기. 이 문서는 내부용이에요.</li>' + ''.join(f'<li>{x}</li>' for x in T['handoff']) + '</ul>'
    h += '<h2 class="pb">9. 제품 링크</h2><table><tr><th style="width:26%">제품</th><th style="width:12%">가격 (촬영 전 매장에서 다시 확인)</th><th style="width:28%">링크</th><th>메모</th></tr>'
    for p in T['products']:
        h += f'<tr><td>{p["name"]}</td><td>{p.get("price","—")}</td><td>{p.get("link","집에 있는 것")}</td><td>{p.get("memo","")}</td></tr>'
    h += '</table><p class="small">가격·재고는 바뀔 수 있어 촬영 전 다시 확인해 주세요. 쿠팡 파트너스로 바꿔 쓸 땐 "쿠팡 파트너스 활동으로 수수료를 받을 수 있음" 문구를 같이 넣어야 해요.</p>'
    h += '<h2>10. 증거 링크</h2><table><tr><th style="width:8%">번호</th><th style="width:42%">대본 속 말</th><th>출처 링크</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in T['evidence']) + '</table>'
    h += f'<p class="small">{T["upload"]}</p></body></html>'
    return h

FIXED = [
 ('사람', '모델 1명, 보습템 편과 같은 사람이면 가장 좋음(채널 얼굴 통일)', '보습템 편 인물 기준 이미지 1장을 모든 컷에 첨부. 컷마다 새 얼굴 생성 금지'),
 ('옷·머리', '흰 반팔 티 + 흰 헤어밴드, 머리 뒤로 묶기, 액세서리 없음. 다음 날 아침 결과 컷도 같은 옷', '"무지 흰 반팔 티, 흰 헤어밴드, 머리 뒤로 묶음, 액세서리 없음"'),
 ('장소', '세면대·화장대 한 곳. 뒤에 거울, 흰 벽(보습템 편과 같은 자리)', '"모든 컷 같은 작고 밝은 욕실 세면대, 흰 타일, 뒤에 둥근 거울"'),
 ('조명', '왼쪽 창문빛 + 스탠드 1개, 위치 표시해 두고 안 옮김', '"왼쪽에서 부드러운 햇빛, 따뜻한 스탠드 하나"'),
 ('앵글 3개만', 'ⓐ 정면(가슴 위) ⓑ 손·얼굴 극접사 ⓒ 탑뷰(위에서 제품). 앵글 바꿀 때만 컷을 나눔', '프롬프트에 앵글을 ⓐⓑⓒ 중 하나로만 지정'),
 ('화면 비율', '세로 9:16 + 가로 16:9 둘 다', '세로 9:16으로 시안'),
 ('글자', '자막·상단 박스는 편집에서', '"화면에 글자·자막·라벨 없음"'),
]

MUSE_COMMON = '''모든 컷에 첨부한 인물 기준 이미지와 같은 사람: 30대 한국 여성, 흰 헤어밴드로 머리를 뒤로 묶음, 무지 흰 반팔 티, 액세서리 없음, 자연스러운 피부 결, 뷰티 필터 없음.
모든 컷 같은 장소: 작고 밝은 욕실 세면대, 흰 타일, 뒤에 둥근 거울, 왼쪽에서 들어오는 부드러운 햇빛 + 따뜻한 스탠드 하나.
세로 9:16, 실제 스마트폰 촬영 느낌, 삼각대 고정, 첫 프레임부터 움직임.
제품: 첨부한 사진 속 제품만, 사진과 똑같이. 제품을 새로 만들거나 이름을 바꾸거나 합치지 말 것. 라벨은 돌려 두거나 흐리게. 화면에 글자·자막·로고 없음. 배경 음악 없음.
목소리(켤 때): 한국어, 친구한테 말하듯 편한 말투. [[ ]] 안의 말은 앞에서 아주 짧게 멈췄다가 더 크고 높게, 나머지는 힘 빼고 평소처럼. "/" = 0.3초 쉼, "//" = 0.7초 쉼, "↗" = 끝을 올려 묻듯이.'''

if __name__ == '__main__':
    mod, out, mno, pno, base = sys.argv[1:6]
    T = importlib.import_module(mod).T
    T.setdefault('muse_common', MUSE_COMMON)
    open(f'{out}/{mno}_{base}_모델용대본.html', 'w').write(model_doc(T))
    open(f'{out}/{pno}_{base}_기획전체_패스비아.html', 'w').write(plan_doc(T, mno))
    rows, total = timeline(T)
    print(base, fmt(total), len(rows), part_stats(rows, T))
