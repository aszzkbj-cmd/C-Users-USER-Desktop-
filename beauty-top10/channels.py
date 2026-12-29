#!/usr/bin/env python3
"""플레이보드 뷰티 101개 채널의 최근 영상을 조회수 순으로 모아 '채널 TOP10 주제 분석' 한 장을 만든다.

사용:
  python3 channels.py 날짜 [--resolve N]      -> out/날짜_ch.json (최근 7일 영상, 조회수 순)
  python3 channels.py 날짜 --render [--analysis out/날짜_ch_analysis.json]
        -> out/날짜.html 끝에 두 번째 장으로 붙임 (top10.py 다음에 실행)
채널 ID는 channel_ids.json 에 저장해 다시 찾지 않는다. 이름으로 찾기는 1개당 100단위라
하루 --resolve N개(기본 50)씩만 찾는다.
analysis.json 형식: {"summary":"한 줄 요약", "patterns":["공통점",...], "topics":[{"title":"주제","why":"근거","how":"찍는 법"}]}
"""
import datetime as dt, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from top10 import get, chunks, fmt, is_short, age_signal, age_tag, link_tag

HERE = os.path.dirname(os.path.abspath(__file__))
DAYS = 7


def names():
    with open(os.path.join(HERE, "channels.txt"), encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]


SHARED = os.path.join(os.environ.get("BT_SHARED", "/mnt/project-files/beauty-top10"), "channel_ids.json")  # 실행마다 브랜치가 달라도 유지되게


def load_ids():
    ids = {}
    for p in (os.path.join(HERE, "channel_ids.json"), SHARED):
        if os.path.exists(p):
            ids.update(json.load(open(p, encoding="utf-8")))
    return ids


def save_ids(ids):
    for p in (os.path.join(HERE, "channel_ids.json"), SHARED):
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            json.dump(ids, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        except OSError:
            pass


def resolve(limit):
    ids = load_ids()
    todo = [n for n in names() if n not in ids][:limit]
    for n in todo:
        try:
            r = get("search", part="snippet", q=n, type="channel", maxResults=1, regionCode="KR")
        except Exception as ex:  # 한도 초과·일시 오류면 찾은 데까지 저장하고 멈춤
            print("resolve stopped:", n, ex, file=sys.stderr)
            break
        it = r.get("items", [])
        ids[n] = it[0]["snippet"]["channelId"] if it else None
        if it:
            ids[n + "#title"] = it[0]["snippet"]["title"]
        save_ids(ids)
    save_ids(ids)
    return ids


def collect(today, ids):
    rank = {n: i + 1 for i, n in enumerate(names())}
    chans = {ids[n]: n for n in names() if ids.get(n)}
    uploads, subs = {}, {}
    for part in chunks(list(chans)):
        for c in get("channels", part="contentDetails,statistics", id=",".join(part)).get("items", []):
            uploads[c["id"]] = c["contentDetails"]["relatedPlaylists"]["uploads"]
            subs[c["id"]] = int(c["statistics"].get("subscriberCount", 0) or 0)
    after = (today - dt.timedelta(days=DAYS)).isoformat()
    vids = []
    for cid, pl in uploads.items():
        try:
            r = get("playlistItems", part="contentDetails", playlistId=pl, maxResults=15)
        except Exception:
            continue
        for it in r.get("items", []):
            if it["contentDetails"].get("videoPublishedAt", "")[:10] >= after:
                vids.append(it["contentDetails"]["videoId"])
    rows = []
    for part in chunks(vids):
        for v in get("videos", part="snippet,statistics,contentDetails", id=",".join(part)).get("items", []):
            sn, st = v["snippet"], v["statistics"]
            cid = sn["channelId"]
            views = int(st.get("viewCount", 0))
            rows.append({"id": v["id"], "title": sn["title"], "channel": sn["channelTitle"],
                         "rank": rank.get(chans.get(cid), 0), "published": sn["publishedAt"][:10],
                         "views": views, "likes": int(st.get("likeCount", 0)),
                         "comments": int(st.get("commentCount", 0)), "subs": subs.get(cid, 0),
                         "score": round(views / subs[cid], 2) if subs.get(cid) else 0,
                         "shorts": is_short(v["contentDetails"]["duration"]), "age": age_signal(sn),
                         "url": f"https://www.youtube.com/watch?v={v['id']}"})
    rows.sort(key=lambda r: r["views"], reverse=True)
    return rows, len(chans)


def page(today, rows, covered, analysis, n_ex=0):
    e = html.escape
    trs = "".join(
        f"<tr><td class=rank>{i+1}</td><td><a href=\"{e(r['url'])}\">{e(r['title'])}</a>"
        f"<div class=sub>{e(r['channel'])} (플레이보드 {r['rank']}위) · {r['published']} · "
        f"{'쇼츠' if r['shorts'] else '롱폼'} · 댓글 {r['comments']:,}{age_tag(r)}</div>{link_tag(r)}</td>"
        f"<td class=num><b>{fmt(r['views'])}</b></td><td class=num>{r['score']}배</td></tr>"
        for i, r in enumerate(rows[:10]))
    aged = [r for r in rows if r.get("age")][:5]
    age_trs = "".join(
        f"<tr><td class=rank>{i+1}</td><td><a href=\"{e(r['url'])}\">{e(r['title'])}</a>"
        f"<div class=sub>{e(r['channel'])} · {'쇼츠' if r['shorts'] else '롱폼'}{age_tag(r)}</div>{link_tag(r)}</td>"
        f"<td class=num><b>{fmt(r['views'])}</b></td><td class=num>{r['score']}배</td></tr>"
        for i, r in enumerate(aged))
    age_tbl = (f"<h2>그중 40~60 신호 있는 영상 TOP5</h2><table><tbody>{age_trs}</tbody></table>"
               if aged else "<p class=sub>이번 주 101개 채널 영상 중 제목·설명·태그에 40~60 신호가 있는 영상이 없습니다.</p>")
    a = analysis or {}
    pat = "".join(f"<li>{e(p)}</li>" for p in a.get("patterns", []))
    tops = "".join(f"<li><b>{e(t['title'])}</b><div class=sub>근거: {e(t.get('why',''))} · 찍는 법: {e(t.get('how',''))}</div></li>"
                   for t in a.get("topics", []))
    return f"""<div style="page-break-before:always"></div>
<h1>뷰티 상위 101개 채널 · 이번 주 조회수 TOP10 · {today}</h1>
<p class=lead>플레이보드 11월 뷰티 조회수 순위 101개 채널 중 {covered}개 확인 · 최근 {DAYS}일 업로드 영상 {len(rows)}개를 <b>조회수 순</b>으로.{f' 뷰티가 아닌 영상 {n_ex}개는 뺐습니다.' if n_ex else ''}</p>
<table><thead><tr><th>#</th><th>영상</th><th>조회수</th><th>구독자 대비</th></tr></thead><tbody>{trs}</tbody></table>
{age_tbl}
{f'<h2>TOP10 주제 분석</h2><p>{e(a.get("summary",""))}</p><ol class=ex>{pat}</ol>' if a else ''}
{f'<h2>쉬운피부(40~60대 시청자)에 가져올 주제</h2><ol class=ex>{tops}</ol>' if tops else ''}
"""


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    today = dt.date.fromisoformat(args[0]) if args else (dt.datetime.utcnow() + dt.timedelta(hours=9)).date()
    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    jp = os.path.join(out, f"{today}_ch.json")
    if "--exclude" in sys.argv:
        # 뷰티가 아닌 영상(식품 공구·일상 등) 빼기: --exclude id1,id2 (2026-12-09 정준님 요청)
        d = json.load(open(jp, encoding="utf-8"))
        ex = set(x for x in sys.argv[sys.argv.index("--exclude") + 1].split(",") if x)
        d["excluded"] = [r for r in d["rows"] if r["id"] in ex] + d.get("excluded", [])
        d["rows"] = [r for r in d["rows"] if r["id"] not in ex]
        json.dump(d, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(jp, "뷰티 외", len(ex), "개 제외, 남은", len(d["rows"]))
        return
    if "--render" in sys.argv:
        d = json.load(open(jp, encoding="utf-8"))
        an = None
        if "--analysis" in sys.argv:
            an = json.load(open(sys.argv[sys.argv.index("--analysis") + 1], encoding="utf-8"))
        hp = os.path.join(out, f"{today}.html")
        h = open(hp, encoding="utf-8").read()
        h = h.replace("</body>", page(today, d["rows"], d["covered"], an, len(d.get("excluded", []))) + "</body>")
        open(hp, "w", encoding="utf-8").write(h)
        print(hp)
        return
    n = int(sys.argv[sys.argv.index("--resolve") + 1]) if "--resolve" in sys.argv else 50
    ids = resolve(n)
    rows, covered = collect(today, ids)
    keep = rows[:60] + [r for r in rows[60:] if r["age"]]  # 60위 밖이라도 40~60 신호 영상은 남겨 TOP5에 쓴다
    json.dump({"covered": covered, "rows": keep}, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(jp, covered, len(rows))


if __name__ == "__main__":
    main()
