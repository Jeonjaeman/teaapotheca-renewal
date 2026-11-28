/* tea Apotheca — 아임웹 삽입 로더
   코드 위젯:  <div id="ta-mount" data-page="main"></div><script src=".../embed/loader.js"></script>
   스타일 → 본문 조각 → 라이브러리 → 스크립트 순서로 불러옵니다. */
(function () {
  "use strict";
  var me = document.currentScript;
  var base = me.src.replace(/embed\/loader\.js.*$/, "");
  var mount = document.getElementById("ta-mount");
  if (!mount || mount.dataset.done) return;
  mount.dataset.done = "1";
  var page = mount.dataset.page || "main";
  var byPath = location.pathname.match(/\/renewal-([a-z0-9]+)/);     // 주소로 페이지를 정함: /renewal-about → about
  if (byPath) page = byPath[1];
  var v = "?v=" + (mount.dataset.v || new Date().toISOString().slice(0, 13));
  window.TA_BASE = base; window.TA_EMBED = true;
  if (mount.dataset.chrome !== "native") {             // 아임웹 기본 헤더·푸터를 이 페이지에서만 숨김 (깜빡임 없이 바로)
    document.body.classList.add("ta-on");
    var st = document.createElement("style");
    st.textContent = "body.ta-on #doz_header_wrap,body.ta-on #doz_footer_wrap{display:none!important}";
    document.head.appendChild(st);
  }

  function css(href) { return new Promise(function (r) { var l = document.createElement("link"); l.rel = "stylesheet"; l.href = href; l.onload = r; l.onerror = r; document.head.appendChild(l); }); }
  function js(src, mod) { return new Promise(function (r) { var s = document.createElement("script"); if (mod) s.type = "module"; s.src = src; s.onload = r; s.onerror = r; document.body.appendChild(s); }); }

  css("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Noto+Serif+KR:wght@400;500;600&display=swap");
  var inline = !!mount.querySelector(".ta-root");       // 본문이 위젯에 직접 들어 있으면 불러오지 않음
  var pre = document.createElement("style");            // 스타일이 오기 전 날것의 본문이 보이지 않게
  pre.textContent = "#ta-mount:not(.ta-ready){background:#131a2b;min-height:60vh}#ta-mount:not(.ta-ready)>.ta-root{visibility:hidden;max-height:100vh;overflow:hidden}";
  document.head.appendChild(pre);
  Promise.all([css(base + "embed/ta.css" + v), inline ? null : fetch(base + "embed/" + page + ".html" + v).then(function (r) { return r.text(); })])
    .then(function (res) {
      if (res[1] != null) mount.innerHTML = res[1];
      var ft = mount.querySelector(".ta-foot"), nf = document.getElementById("doz_footer_wrap");   // 기능 페이지: 푸터를 본문 맨 아래로
      if (ft && nf && nf.parentNode) nf.parentNode.insertBefore(ft, nf);
      if (page === "chrome") {                           // 기능 페이지: 위젯이 어디에 놓였든 타이틀을 본문 맨 위로
        document.body.classList.add("ta-chrome");
        var first = document.querySelector(".section_wrap");
        if (first && first.parentNode && !first.contains(mount)) first.parentNode.insertBefore(mount, first);
        else if (first && first.parentNode) { var sec = mount.closest(".section_wrap"); var top = document.querySelector(".section_wrap"); if (sec && top && sec !== top) top.parentNode.insertBefore(mount, top); else if (sec) sec.parentNode.insertBefore(mount, sec); }
      }
      mount.classList.add("ta-ready");
      return (window.gsap ? Promise.resolve() : js("https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"));
    })
    .then(function () { return window.ScrollTrigger ? null : js("https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"); })
    .then(function () { return (mount.dataset.lenis === "0" || window.Lenis) ? null : js("https://cdn.jsdelivr.net/npm/lenis@1.1.14/dist/lenis.min.js"); })
    .then(function () { if (mount.dataset.lenis === "0") window.Lenis = null; return js(base + "js/main.js" + v); })
    .then(function () { if (document.querySelector(".lib__gl")) js(base + "js/leaves.js" + v, true); })
    .catch(function (e) { console.error("[tea Apotheca] 삽입 실패", e); });
})();
