#!/usr/bin/env python3
"""오늘의 추천 3개 → 쉬운피부 쇼츠 대본 + 할 일 (2026-12-09 정준님 요청)

  python3 scripts.py 날짜 --render out/날짜_scripts.json  -> out/날짜.html 끝에 붙임
scripts.json: [{"title":"주제","source":"TOP10 몇 장 몇 위에서","source_url":"참고 영상 유튜브 링크(선택)","titles":["제목1","제목2","제목3"],
  "top_text":"상단 문구", "lines":[{"step":"P","sec":"0~3","line":"대사","screen":"화면·자막"} ...],
  "total_sec":28, "empathy":"공감 문장 출처(댓글 등)", "actions":["준비물·촬영·녹음·편집·업로드 할 일" ...]}]
"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STEP = {"P": "문제", "E": "공감", "S": "해결", "B": "이익", "E2": "증거", "A": "행동"}


def page(today, items):
    e = html.escape
    out = []
    for i, it in enumerate(items):
        rows = "".join(
            f"<tr><td class=st>{e(l['step'][0])}<div class=sub>{e(STEP.get(l['step'], ''))}</div></td>"
            f"<td class=num>{e(l.get('sec',''))}초</td><td>{e(l['line'])}</td><td class=sub>{e(l.get('screen',''))}</td></tr>"
            for l in it.get("lines", []))
        acts = "".join(f"<li>☐ {e(a)}</li>" for a in it.get("actions", []))
        titles = " / ".join(e(t) for t in it.get("titles", []))
        out.append(f"""<div class=sc><h2>추천 {i+1}. {e(it['title'])}</h2>
<p class=sub>가져온 곳: {e(it.get('source',''))}{(' <a style="color:#1a5fd0" href="'+e(it['source_url'])+'">'+e(it['source_url'])+'</a>') if it.get('source_url') else ''} · 공감 문장 출처: {e(it.get('empathy',''))} · 읽는 시간 약 {it.get('total_sec','?')}초</p>
<p><b>제목 후보</b> {titles}<br><b>상단 문구</b> {e(it.get('top_text',''))}</p>
<table class=bd><thead><tr><th>단계</th><th>시간</th><th>대사</th><th>화면·자막</th></tr></thead><tbody>{rows}</tbody></table>
<p><b>할 일</b></p><ul class=act>{acts}</ul></div>""")
    return f"""<div style="page-break-before:always"></div>
<style>.st{{font-weight:900;color:#e0245e;width:34px}} .act{{list-style:none;padding-left:4px;margin:2px 0}} .act li{{margin:2px 0}} .sc{{margin-bottom:14px;page-break-inside:avoid}} .sc .bd th:nth-child(1){{width:40px}} .sc .bd th:nth-child(2){{width:60px}} .sc .bd th:nth-child(3){{width:auto}} .sc .bd th:nth-child(4){{width:40%}}</style>
<h1>오늘의 추천 3개 · 대본과 할 일 · {today}</h1>
<p class=lead>쉬운피부 쇼츠용 초안 · <b>40~60대 시청자 기준</b>(40대·50대·60대 모두, 고민: 건조·잡티·탄력·민감, 나이 불안 표현 금지)(PESBEA, 소리 내어 30초 미만). AI 초안이니 3문장 이상 내 말로 고치고 "직접 해 보니" 한 줄을 넣은 뒤 스톱워치로 읽어 보세요. 화장품 효능은 단정하지 않고 비교 촬영으로만 보여 줍니다.</p>
{''.join(out)}"""


def main():
    today = sys.argv[1]
    items = json.load(open(sys.argv[sys.argv.index("--render") + 1], encoding="utf-8"))
    hp = os.path.join(HERE, "out", f"{today}.html")
    h = open(hp, encoding="utf-8").read().replace("</body>", page(today, items) + "</body>")
    open(hp, "w", encoding="utf-8").write(h)
    print(hp)


if __name__ == "__main__":
    main()
