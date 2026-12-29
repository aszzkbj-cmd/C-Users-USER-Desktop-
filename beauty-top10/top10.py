#!/usr/bin/env python3
"""매일 뷰티 인기영상 TOP10 (국내, 쉬운피부: 40~60대 시청자 기준, 2026-12-27 정준님 요청)

짤컷 지침의 주제 탐색 기준을 따른다:
- 블링 '알고리즘 타는 영상'처럼 구독자 대비 조회수(아웃라이어 점수)가 높은 영상
- 최근 영상만 (기본 30일)
- 국내(한국어, KR)만

필요: 환경변수 YOUTUBE_API_KEY (YouTube Data API v3, 무료 하루 10,000 단위)
사용: python3 top10.py [YYYY-MM-DD]  -> out/YYYY-MM-DD.json, .html
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://www.googleapis.com/youtube/v3/"
KEY = os.environ.get("YOUTUBE_API_KEY", "")

# 시드 키워드 (내 장르). 검색 1회 = 100단위라 10개 이하로 유지.
KEYWORDS = [   # 2026-12-27: 40~60대 시청자 기준 (12/9 일반 기준 9개 대체)
    "40대 피부관리",
    "50대 피부관리",
    "60대 피부관리",
    "중년 스킨케어",
    "갱년기 피부",
    "기미 잡티",
    "피부 탄력 관리",
    "건조한 피부 보습",
    "민감성 피부 관리",
]
# 유튜브 공개 데이터에는 영상별 시청자 나이가 없다. 그래서 제목·설명·태그에
# 아래 단어가 있으면 '40~60 신호'로 표시한다(검색어와 별개로 영상마다 확인).
AGE_WORDS = ["40대", "50대", "60대", "4050", "5060", "중년", "갱년기", "엄마", "어머니", "시어머니",
             "주름", "탄력", "기미", "잡티", "검버섯", "처짐", "팔자", "목주름", "노화", "동안", "안티에이징"]


def age_signal(sn):
    text = " ".join([sn.get("title", ""), sn.get("description", "")[:600], " ".join(sn.get("tags", []))])
    # '3년 동안', '그동안', '하는 동안'처럼 기간을 뜻하는 '동안'은 나이 신호가 아니다
    text = re.sub(r"(?:\d|몇|두|세|일) ?(?:초|분|시간|일|주|달|개월|년)(?:간)? ?동안|(?:그|오랫|한 ?|한 해 |년 ?|개월 ?|시간 ?|며칠 |[는은] )동안(?!\s?(?:피부|얼굴|비결|미녀|관리))|가격\s?탄력성?", " ", text)
    return [w for w in AGE_WORDS if w in text]


DAYS = 30            # 최근 며칠 안에 올라온 영상
MIN_VIEWS = 10_000   # 너무 작은 영상 제외
MIN_SUBS = 100       # 구독자 비공개·0 채널 제외


def get(path, **params):
    params["key"] = KEY
    url = API + path + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def chunks(xs, n=50):
    for i in range(0, len(xs), n):
        yield xs[i:i + n]


def collect(today):
    after = (today - dt.timedelta(days=DAYS)).strftime("%Y-%m-%dT00:00:00Z")
    found = {}
    for kw in KEYWORDS:
        res = get("search", part="snippet", q=kw, type="video", maxResults=50,
                  order="viewCount", regionCode="KR", relevanceLanguage="ko",
                  publishedAfter=after)
        for it in res.get("items", []):
            vid = it["id"]["videoId"]
            found.setdefault(vid, set()).add(kw)

    videos = []
    for ids in chunks(list(found)):
        for v in get("videos", part="snippet,statistics,contentDetails",
                     id=",".join(ids)).get("items", []):
            videos.append(v)

    ch_ids = list({v["snippet"]["channelId"] for v in videos})
    subs = {}
    for ids in chunks(ch_ids):
        for c in get("channels", part="statistics", id=",".join(ids)).get("items", []):
            s = c["statistics"]
            subs[c["id"]] = 0 if s.get("hiddenSubscriberCount") else int(s.get("subscriberCount", 0))

    rows = []
    for v in videos:
        sn, st = v["snippet"], v["statistics"]
        views = int(st.get("viewCount", 0))
        sub = subs.get(sn["channelId"], 0)
        if views < MIN_VIEWS or sub < MIN_SUBS:
            continue
        lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "ko")
        if not lang.startswith("ko"):
            continue
        dur = v["contentDetails"]["duration"]  # ISO8601
        rows.append({
            "id": v["id"],
            "title": sn["title"],
            "channel": sn["channelTitle"],
            "published": sn["publishedAt"][:10],
            "views": views,
            "likes": int(st.get("likeCount", 0)),
            "comments": int(st.get("commentCount", 0)),
            "subs": sub,
            "score": round(views / sub, 1),
            "shorts": is_short(dur),
            "keywords": sorted(found[v["id"]]),
            "age": age_signal(sn),
            "url": f"https://www.youtube.com/watch?v={v['id']}",
            "thumb": sn["thumbnails"].get("medium", {}).get("url", ""),
        })
    rows.sort(key=lambda r: r["score"], reverse=True)
    return rows


def is_short(iso):
    # PT#M#S -> 60초 이하면 쇼츠로 간주
    import re
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    if not m:
        return False
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s <= 60


def fmt(n):
    if n >= 10_000:
        return f"{n/10_000:.1f}만".replace(".0만", "만")
    return f"{n:,}"


def extra_html(extra):
    """extra.json: {"trends":[{"title","note","url"}], "community":[{"title","site","note","url"}]}
    예약 작업이 구글 트렌드 RSS·인스티즈 등을 읽어 뷰티 관련 항목만 넣는다."""
    if not extra:
        return ""
    e = html.escape
    out = []
    for key, head in (("vling", "블링 알고리즘 타는 영상 (뷰티)"),
                      ("trends", "구글 인기 급상승 (오늘, 뷰티 관련)"),
                      ("community", "커뮤니티 인기글 (뷰티 관련)")):
        items = extra.get(key) or []
        if not items:
            continue
        lis = "".join(
            f"<li><a href=\"{e(i.get('url',''))}\">{e(i['title'])}</a>"
            f"<span class=sub> {e(i.get('site',''))} {e(i.get('note',''))}</span></li>" for i in items)
        out.append(f"<h2>{head}</h2><ol class=ex>{lis}</ol>")
    return "".join(out)


def link_tag(r):
    u = r.get("url", "")
    short = "youtu.be/" + r["id"] if r.get("id") else u
    return f"<div class=sub><a style='color:#1a5fd0;font-weight:400' href=\"{html.escape(u)}\">{html.escape(short)}</a></div>"


def age_tag(r):
    a = r.get("age") or []
    return f" · <b style='color:#e0245e'>40~60 신호: {html.escape(', '.join(a[:4]))}</b>" if a else ""


def render(today, rows, extra=None):
    top = rows[:10]
    shorts = [r for r in rows if r["shorts"]][:5]
    longs = [r for r in rows if not r["shorts"]][:5]

    def card(i, r):
        e = html.escape
        kind = "쇼츠" if r["shorts"] else "롱폼"
        return f"""<tr><td class=rank>{i}</td>
<td><a href="{e(r['url'])}">{e(r['title'])}</a><div class=sub>{e(r['channel'])} · {r['published']} · {kind} · 키워드: {e(', '.join(r['keywords']))}{age_tag(r)}</div>{link_tag(r)}</td>
<td class=num><b>{r['score']}배</b></td><td class=num>{fmt(r['views'])}</td><td class=num>{fmt(r['subs'])}</td></tr>"""

    def table(title, rs):
        if not rs:
            return ""
        body = "".join(card(i + 1, r) for i, r in enumerate(rs))
        return f"""<h2>{title}</h2><table><thead><tr><th>#</th><th>영상</th><th>구독자 대비</th><th>조회수</th><th>구독자</th></tr></thead><tbody>{body}</tbody></table>"""

    return f"""<!doctype html><html lang=ko><head><meta charset=utf-8><title>뷰티 TOP10 {today}</title>
<style>
@font-face{{font-family:N;font-weight:400;src:url(fonts/noto-sans-kr-korean-400-normal.woff2)}}
@font-face{{font-family:N;font-weight:400;src:url(fonts/noto-sans-kr-latin-400-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:N;font-weight:700;src:url(fonts/noto-sans-kr-korean-700-normal.woff2)}}
@font-face{{font-family:N;font-weight:700;src:url(fonts/noto-sans-kr-latin-700-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:N;font-weight:900;src:url(fonts/noto-sans-kr-korean-900-normal.woff2)}}
body{{font-family:N,sans-serif;color:#1a1a1a;margin:0;padding:28px 32px;font-size:11.5px}}
h1{{font-weight:900;font-size:22px;margin:0 0 4px}} h2{{font-size:15px;margin:22px 0 6px;border-left:4px solid #e0245e;padding-left:8px}}
.lead{{color:#555;margin:0 0 10px}} table{{width:100%;border-collapse:collapse}}
th{{text-align:left;font-size:10.5px;color:#777;border-bottom:1.5px solid #222;padding:4px}}
td{{border-bottom:1px solid #e5e5e5;padding:6px 4px;vertical-align:top}} a{{color:#111;text-decoration:none;font-weight:700}}
.sub{{color:#777;font-size:10px;margin-top:2px}} .rank{{font-weight:900;font-size:15px;color:#e0245e;width:22px}}
.ex li{{margin:4px 0}} .num{{text-align:right;white-space:nowrap}} .note{{margin-top:18px;color:#666;font-size:10px;line-height:1.6}}
</style></head><body>
<h1>오늘의 뷰티 인기영상 TOP10 · {today}</h1>
<p class=lead><b>40~60대 시청자 기준</b> · 국내 · 최근 {DAYS}일 업로드 · 조회수 {fmt(MIN_VIEWS)} 이상 · <b>구독자 대비 조회수(아웃라이어)</b> 높은 순. 후보 {len(rows)}개 중 선별.</p>
{table("전체 TOP10", top)}
{table("쇼츠 TOP5", shorts)}
{table("롱폼 TOP5", longs)}
{extra_html(extra)}
<p class=note>보는 법: "구독자 대비 5배"는 채널 구독자보다 조회수가 5배 많다는 뜻으로, 알고리즘이 밀어 준 영상(블링의 '알고리즘 타는 영상'과 같은 기준)입니다.
<b>40~60대 판단 기준:</b> 유튜브 공개 데이터에는 영상별 시청자 나이가 없어서, ① 검색어를 40~60대가 찾는 말(나이·중년·갱년기·기미·탄력 등)로 정하고 ② 영상마다 제목·설명·태그에 나이·고민 단어({html.escape(', '.join(AGE_WORDS[:10]))} 등)가 있으면 빨간 '40~60 신호'로 표시했습니다. 실제 시청자 나이는 그 채널 주인만 스튜디오에서 볼 수 있어 추정입니다. TOP10 중 신호 있는 영상 {sum(1 for r in top if r.get('age'))}개.
주제·후킹·댓글만 참고하고 내용은 베끼지 않습니다(짤컷 지침). 검색 키워드: {html.escape(', '.join(KEYWORDS))}.</p>
</body></html>"""


def main():
    if not KEY:
        sys.exit("YOUTUBE_API_KEY가 없습니다.")
    args = [a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".json")]
    today = dt.date.fromisoformat(args[0]) if args else \
        (dt.datetime.utcnow() + dt.timedelta(hours=9)).date()
    rows = collect(today)
    extra = None
    if "--extra" in sys.argv:
        with open(sys.argv[sys.argv.index("--extra") + 1], encoding="utf-8") as f:
            extra = json.load(f)
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "out")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, f"{today}.json"), "w", encoding="utf-8") as f:
        json.dump(rows[:30], f, ensure_ascii=False, indent=1)
    page = render(today, rows, extra).replace("url(fonts/", "url(../fonts/")
    with open(os.path.join(out, f"{today}.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(os.path.join(out, f"{today}.html"))


if __name__ == "__main__":
    main()
