/* 최애 위키 — 정적(GitHub Pages) 로더
 *
 * 피클 미니앱에서는 app.py 백엔드가 /api/... 를 받아 주지만, 정적 호스팅에는 백엔드가 없다.
 * 화면(app.html)은 그대로 두고, fetch('api/...') 호출만 미리 만들어 둔 data/... JSON으로 돌린다.
 *   api/load              -> data/load.json
 *   api/member/<id>       -> data/member/<id>.json
 *   api/episode/<id>      -> data/episode/<id>.json
 *   api/compare           -> data/compare.json
 *   api/search?q=...      -> data/search-index.json 을 브라우저에서 직접 훑는다.
 *                            (내 기록 검색은 공개 사이트에 넣지 않으므로 빈 목록)
 */
(function () {
  "use strict";
  if (window.__oshiStatic || !window.fetch) return;
  window.__oshiStatic = true;

  var base = document.currentScript && document.currentScript.src
    ? document.currentScript.src.replace(/oshi-static\.js(?:\?.*)?$/, "")
    : "./";
  var nativeFetch = window.fetch.bind(window);
  var indexPromise = null;

  function jsonResponse(obj) {
    return Promise.resolve({
      ok: true,
      status: 200,
      json: function () { return Promise.resolve(obj); },
      text: function () { return Promise.resolve(JSON.stringify(obj)); }
    });
  }

  function loadIndex() {
    if (!indexPromise) {
      indexPromise = nativeFetch(base + "data/search-index.json")
        .then(function (r) { return r.json(); })
        .catch(function () { return []; });
    }
    return indexPromise;
  }

  function search(q) {
    var tokens = String(q || "").trim().split(/\s+/).filter(Boolean).slice(0, 6);
    if (!tokens.length) return Promise.resolve({ query: q, results: [], memory: [] });
    return loadIndex().then(function (idx) {
      var out = [];
      for (var i = 0; i < idx.length; i++) {
        var r = idx[i];
        var n = 0;
        for (var j = 0; j < tokens.length; j++) {
          if (r.s.indexOf(tokens[j].toLowerCase()) >= 0) n++;
        }
        if (n) out.push({ kind: r.k, title: r.t, text: r.x, path: r.p, score: n * (r.w || 1) + (r.b || 0) });
      }
      out.sort(function (a, b) { return b.score - a.score; });
      return { query: q, results: out.slice(0, 24), memory: [] };
    });
  }

  window.fetch = function (input, init) {
    var url = typeof input === "string" ? input : (input && input.url) || "";
    var clean = url.split("#")[0];
    var m = clean.match(/(?:^|\/)api\/([^?]*)(\?.*)?$/);
    if (!m) return nativeFetch(input, init);

    var path = m[1].replace(/\/+$/, "");
    var query = m[2] || "";

    if (path === "load") return nativeFetch(base + "data/load.json");
    if (path === "compare") return nativeFetch(base + "data/compare.json");
    if (path.indexOf("member/") === 0) {
      var mid = decodeURIComponent(path.slice(7));
      return nativeFetch(base + "data/member/" + encodeURIComponent(mid) + ".json");
    }
    if (path.indexOf("episode/") === 0) {
      var eid = decodeURIComponent(path.slice(8));
      return nativeFetch(base + "data/episode/" + encodeURIComponent(eid) + ".json");
    }
    if (path === "search") {
      var q = "";
      try { q = new URLSearchParams(query.replace(/^\?/, "")).get("q") || ""; } catch (e) { q = ""; }
      return search(q).then(jsonResponse);
    }
    return nativeFetch(input, init);
  };
})();
