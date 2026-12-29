#!/usr/bin/env python3
"""잘된 영상 뜯어보기 표 (35번 PDF 7장 '벤치마킹 방법' 4번 표) — 매일 3편.

  python3 breakdown.py 날짜            -> out/날짜_bd.json
      1장(out/날짜.json) 1·2위 + 2장(out/날짜_ch.json) 1위 중, 예전에 뜯어본 적 없는 영상 3편.
      API로 채우는 칸: 기본, 댓글(좋아요 많은 3개·답 없는 질문), 판매(설명란 링크·가격).
  python3 breakdown.py 날짜 --render [--fill out/날짜_bd_fill.json]
      -> out/날짜.html 끝에 표 한 장을 붙인다.
fill.json: {"영상id": {"first3":"구도·첫 문장·화면 글자", "pesbea":"P(0-3초) ... / E ... / S ... / B ... / E ... / A ...",
            "shoot":"컷 수·장소·비교 방식·자막 색·위치", "pin":"고정 댓글 내용(있으면)"}}
영상을 직접 보지 못하면(스크립트·화면 확인 불가) 그 칸은 비워 두고 '영상 보고 채우기'로 표시된다.
"""
import datetime as dt, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from top10 import get, fmt, is_short

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SHARED_DIR = os.environ.get("BT_SHARED", "/mnt/project-files/beauty-top10")  # 윈도우 실행 땐 run_nightly.ps1이 지정
DONE = os.path.join(SHARED_DIR, "breakdown_done.json")


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def pick(today):
    done = set(load(DONE, []))
    c1 = [r for r in load(os.path.join(OUT, f"{today}.json"), [])]
    c2 = load(os.path.join(OUT, f"{today}_ch.json"), {}).get("rows", [])
    picked = []
    for pool, n in ((c1, 2), (c2, 1)):
        k = 0
        for r in pool:
            if k >= n:
                break
            if r["id"] in done or r["id"] in [p["id"] for p in picked]:
                continue
            picked.append(r)
            k += 1
    return picked, done


def enrich(r):
    v = get("videos", part="snippet,statistics,contentDetails", id=r["id"])["items"][0]
    desc = v["snippet"].get("description", "")
    links = re.findall(r"https?://\S+", desc)
    prices = sorted(set(re.findall(r"\d{1,3}(?:,\d{3})+\s?원|\d+\s?만\s?원|\d{4,6}\s?원", desc)))
    comments, questions = [], []
    try:
        cs = get("commentThreads", part="snippet", videoId=r["id"], order="relevance", maxResults=50, textFormat="plainText")
        items = [(c["snippet"]["topLevelComment"]["snippet"], c["snippet"].get("totalReplyCount", 0)) for c in cs.get("items", [])]
        for s, _ in sorted(items, key=lambda x: -x[0].get("likeCount", 0))[:3]:
            comments.append({"text": s["textDisplay"][:140], "likes": s.get("likeCount", 0)})
        for s, n in items:
            t = s["textDisplay"]
            if n == 0 and ("?" in t or "까요" in t or "나요" in t or "뭐" in t):
                questions.append(t[:120])
    except Exception as e:  # 댓글 꺼짐 등
        comments.append({"text": f"(댓글 못 읽음: {str(e)[:60]})", "likes": 0})
    return {**r, "desc_head": desc[:200], "links": links[:5], "prices": prices[:5],
            "top_comments": comments, "questions": questions[:3],
            "shorts": is_short(v["contentDetails"]["duration"])}


def render(today, rows, fill):
    e = html.escape
    todo = "<span style='color:#c0262d'>영상 보고 채우기</span>"
    blocks = []
    for i, r in enumerate(rows):
        f = fill.get(r["id"], {})
        def cell(k):
            return e(f[k]) if f.get(k) else todo
        com = "<br>".join(f"♥{c['likes']:,} {e(c['text'])}" for c in r["top_comments"]) or "-"
        q = "<br>".join(e(x) for x in r["questions"]) or "답 안 된 질문 없음"
        sale = []
        if f.get("pin"):
            sale.append("고정 댓글: " + e(f["pin"]))
        sale.append("설명란 링크: " + (", ".join(e(l[:60]) for l in r["links"]) or "없음"))
        sale.append("가격 언급: " + (", ".join(e(p) for p in r["prices"]) or "없음"))
        score = f"{r['score']}배" if r.get("score") else "-"
        blocks.append(f"""<h2>{i+1}. <a href="{e(r['url'])}">{e(r['title'])}</a></h2><div class=sub><a style="color:#1a5fd0" href="{e(r['url'])}">{e(r['url'])}</a></div>
<table class=bd>
<tr><th>기본</th><td>{e(r['channel'])} · 구독자 {fmt(r.get('subs',0))} · 조회수 {fmt(r['views'])} · {score} · {r['published']} · {'쇼츠' if r['shorts'] else '롱폼'}</td></tr>
<tr><th>첫 3초</th><td>{cell('first3')}</td></tr>
<tr><th>PESBEA</th><td>{cell('pesbea')}</td></tr>
<tr><th>촬영·편집</th><td>{cell('shoot')}</td></tr>
<tr><th>댓글</th><td><b>좋아요 많은 3개 → 공감 문장 후보</b><br>{com}<br><b>답 안 된 질문 → 다음 주제</b><br>{q}</td></tr>
<tr><th>판매</th><td>{'<br>'.join(sale)}</td></tr>
</table>""")
    return f"""<div style="page-break-before:always"></div>
<style>.bd th{{width:70px;background:#1f2a44;color:#fff;font-size:11px;vertical-align:top}} .bd td{{font-size:10.5px;line-height:1.5}} .bd{{margin-bottom:6px}}</style>
<h1>잘된 영상 뜯어보기 · {today}</h1>
<p class=lead>오늘 TOP10에서 처음 나온 상위 영상 3편. 구도·대사는 확인하되 <b>내용은 베끼지 않고 형식만</b> 가져옵니다.</p>
{''.join(blocks)}"""


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--") and not x.endswith(".json")]
    today = dt.date.fromisoformat(args[0]) if args else (dt.datetime.utcnow() + dt.timedelta(hours=9)).date()
    bp = os.path.join(OUT, f"{today}_bd.json")
    if "--render" in sys.argv:
        rows = load(bp, [])
        fill = load(sys.argv[sys.argv.index("--fill") + 1], {}) if "--fill" in sys.argv else {}
        hp = os.path.join(OUT, f"{today}.html")
        h = open(hp, encoding="utf-8").read().replace("</body>", render(today, rows, fill) + "</body>")
        open(hp, "w", encoding="utf-8").write(h)
        done = load(DONE, [])
        done += [r["id"] for r in rows if r["id"] not in done]
        try:
            json.dump(done, open(DONE, "w"), indent=0)
        except OSError:
            pass
        print(hp)
        return
    picked, _ = pick(today)
    rows = [enrich(r) for r in picked]
    json.dump(rows, open(bp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(bp, len(rows))


if __name__ == "__main__":
    main()
