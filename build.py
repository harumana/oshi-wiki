#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""최애 위키 정적 사이트 빌드.

`data_members.json` · `data_episodes.json` · `data_glossary.json` · `articles/*.json`을
읽어 GitHub Pages(`docs/`)에서 백엔드 없이 도는 사이트를 만든다.

    python3 build.py

- `docs/index.html`  : `app.html`(화면)에 초기 데이터와 `oshi-static.js`를 붙여 만든다. 손으로 고치지 않는다.
- `docs/oshi-static.js` : 피클 백엔드의 `api/...` 호출을 `data/...` 정적 JSON으로 바꿔 주는 얇은 로더.
- `docs/data/`       : `load.json` · `member/<id>.json` · `episode/<id>.json` · `compare.json` · `search-index.json`
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")
ORDER = ["haru", "mana", "taiga", "sunny", "kanae", "kanato", "seraph", "ruelle", "robuste"]

# 공개 레포에 나가면 안 되는 개인 표현은 빌드할 때 중립 문장으로 바꾼다.
SCRUB = [
    ("연주 님(쭈)의 최애 위키", "최애 9인 위키"),
    ("연주 님은 마나·하루·타이가 것을 주로 모은다", "마나·하루·타이가 것을 주로 모은다"),
]


def load_data():
    members = json.load(open(os.path.join(HERE, "data_members.json"), encoding="utf-8"))
    glossary = json.load(open(os.path.join(HERE, "data_glossary.json"), encoding="utf-8"))
    episodes = json.load(open(os.path.join(HERE, "data_episodes.json"), encoding="utf-8"))
    art_dir = os.path.join(HERE, "articles")
    for m in members.get("members", []):
        path = os.path.join(art_dir, "%s.json" % m.get("id"))
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                m["article"] = json.load(f)
    data = {
        "meta": {
            "title": "최애 9인 위키",
            "built": "2026-12-17",
            "note": "최애 9인의 위키 + 방송 해설. 하루·마나·타이가·써니·카나에에 카나토·세라프·쌍둥이(뤼에르·로뷔스트)를 더했다. 각 인물 문서는 실제 유튜브 방송 자막에서 확인한 날짜·타임스탬프·발언을 1차 자료로 삼아 개요·방송·밈·에피소드·관계·의상·음악을 채웠다.",
            "order": ORDER,
        }
    }
    data.update(members)
    data.update(glossary)
    data.update(episodes)
    data["members"].sort(key=lambda m: ORDER.index(m["id"]) if m["id"] in ORDER else 99)
    data["episodes"].sort(key=lambda e: (ORDER.index(e["member"]) if e.get("member") in ORDER else 99,
                                         e.get("date") or "", e.get("no") or 0))
    return scrub(data)


def scrub(obj):
    if isinstance(obj, str):
        for a, b in SCRUB:
            obj = obj.replace(a, b)
        return obj
    if isinstance(obj, list):
        return [scrub(x) for x in obj]
    if isinstance(obj, dict):
        return {k: scrub(v) for k, v in obj.items()}
    return obj


def index_member(m):
    return {k: v for k, v in m.items() if k not in ("article", "profile")}


def index_episode(e):
    keys = ("id", "member", "show", "no", "date", "weekday", "title",
            "duration", "videoId", "status", "status_label", "lead")
    return {k: e.get(k) for k in keys}


def article_chunks(a):
    """app.py와 같은 단위로 문서를 잘라 검색 색인을 만든다."""
    if not a:
        return []
    out = []
    if a.get("lead"):
        out.append(("개요", a["lead"]))
    for o in a.get("overview", []):
        out.append((o.get("h", "개요"), " ".join([o.get("h", ""), o.get("p", "")])))
    for q in a.get("quick", []):
        out.append((q.get("k", "프로필"), "%s %s" % (q.get("k", ""), q.get("v", ""))))
    st = a.get("streaming") or {}
    if st.get("lead"):
        out.append(("방송", st["lead"]))
    for o in st.get("items", []):
        out.append((o.get("h", "방송"), " ".join([o.get("h", ""), o.get("p", "")])))
    for x in a.get("memes", []):
        out.append((x.get("term", "밈"), " ".join([x.get("term", ""), x.get("ja", ""), x.get("desc", ""), x.get("origin", "")])))
    for x in a.get("episodes", []):
        out.append((x.get("title", "에피소드"), " ".join([x.get("title", ""), x.get("body", ""), x.get("src", "")])))
    for x in a.get("relations", []):
        out.append((x.get("name", "관계"), " ".join([x.get("name", ""), x.get("ja", ""), x.get("role", ""), x.get("desc", "")])))
    vis = a.get("visual") or {}
    for x in vis.get("outfits", []):
        out.append((x.get("name", "의상"), " ".join([x.get("name", ""), x.get("note", "")])))
    mus = a.get("music") or {}
    for key in ("original", "albums", "lives", "covers"):
        for x in mus.get(key, []):
            out.append((x.get("title", "음악"), " ".join([x.get("title", ""), x.get("note", "")])))
    return out


def build_search_index(data):
    recs = []

    def add(kind, title, text, path, blob, w=1, bonus=0):
        recs.append({"k": kind, "t": title, "x": text, "p": path,
                     "s": blob.lower(), "w": w, "b": bonus})

    for m in data.get("members", []):
        mid = m.get("id", "")
        name = m.get("name_ko", "")
        for g in m.get("profile", []):
            for it in g.get("items", []):
                blob = " ".join(str(it.get(k, "")) for k in ("k", "v", "src", "note", "q"))
                add("프로필", "%s · %s" % (name, it.get("k", "")), it.get("v", ""), "#/m/" + mid, blob, w=2)
        blob = " ".join([m.get("tagline", ""), m.get("one_line", ""), m.get("intro", "")])
        add("라이버", name, m.get("tagline", "") + " — " + m.get("one_line", ""), "#/m/" + mid, blob)
        for label, text in article_chunks(m.get("article")):
            add("위키 본문", "%s · %s" % (name, label), text[:300], "#/m/" + mid, text, w=1, bonus=1)
    for g in data.get("glossary", []):
        term = g.get("term", "")
        title = term + (" (" + g["ja"] + ")" if g.get("ja") else "")
        blob = " ".join([term, g.get("ja", ""), g.get("desc", "")])
        add("용어", title, g.get("desc", ""), "#/glossary", blob)
    for e in data.get("episodes", []):
        chunks = [e.get("title", ""), e.get("lead", ""), e.get("source", "")]
        for s in e.get("sections", []):
            chunks.append(s.get("h", ""))
            chunks.append(s.get("body", ""))
            for it in s.get("items", []):
                chunks.append(it.get("text", ""))
        for q in e.get("quotes", []):
            chunks.append(q.get("ja", "") + " " + q.get("ko", ""))
        for t in e.get("terms", []):
            chunks.append(t.get("term", "") + " " + t.get("desc", ""))
        blob = " ".join(chunks)
        text = "%s · %s" % (e.get("date") or "날짜 없음", (e.get("lead") or "")[:180])
        add("방송", e.get("title", ""), text, "#/ep/" + e.get("id", ""), blob)
    return recs


SHIM = r"""
<script src="./oshi-static.js"></script>
"""


def build_index_html(load):
    with open(os.path.join(HERE, "app.html"), encoding="utf-8") as f:
        html = f.read()
    payload = json.dumps(load, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    bootstrap = ('<script>window.initialData=' + payload + ';</script>\n' + SHIM)
    marker = "<script>\n(function(){"
    if marker not in html:
        marker = "<script>"
    if marker not in html:
        raise SystemExit("app.html에서 스크립트 시작 지점을 찾지 못했습니다.")
    html = html.replace(marker, bootstrap + "\n" + marker, 1)
    title_old = "<title>최애 위키</title>"
    html = html.replace(title_old, "<title>최애 9인 위키</title>", 1)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_json(rel, obj):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


def main():
    data = load_data()
    load = {
        "meta": data.get("meta", {}),
        "order": data.get("meta", {}).get("order", ORDER),
        "members": [index_member(m) for m in data.get("members", [])],
        "glossary": data.get("glossary", []),
        "relations": data.get("relations", {}),
        "episodes": [index_episode(e) for e in data.get("episodes", [])],
    }
    write_json("data/load.json", load)
    write_json("data/compare.json", [
        {"id": m.get("id"),
         "profile": [{"group": g.get("group"),
                      "items": [{"k": it.get("k"), "v": it.get("v")} for it in g.get("items", [])]}
                     for g in m.get("profile", [])]}
        for m in data.get("members", [])
    ])
    for m in data.get("members", []):
        write_json("data/member/%s.json" % m["id"], m)
    for e in data.get("episodes", []):
        write_json("data/episode/%s.json" % e["id"], e)
    idx = build_search_index(data)
    write_json("data/search-index.json", idx)

    build_index_html(load)
    shim_src = os.path.join(HERE, "oshi-static.js")
    with open(shim_src, encoding="utf-8") as f:
        shim = f.read()
    with open(os.path.join(OUT, "oshi-static.js"), "w", encoding="utf-8") as f:
        f.write(shim)
    open(os.path.join(OUT, ".nojekyll"), "w").close()

    total = 0
    for dirpath, _d, files in os.walk(OUT):
        for fn in files:
            total += os.path.getsize(os.path.join(dirpath, fn))
    print("docs/index.html      %7d B" % os.path.getsize(os.path.join(OUT, "index.html")))
    print("docs/data/load.json  %7d B" % os.path.getsize(os.path.join(OUT, "data/load.json")))
    print("docs/data/search     %7d B" % os.path.getsize(os.path.join(OUT, "data/search-index.json")))
    print("docs total           %7d B" % total)
    print("members %d · episodes %d · glossary %d · search records %d"
          % (len(load["members"]), len(load["episodes"]), len(load["glossary"]), len(idx)))


if __name__ == "__main__":
    main()
