/* tea Apotheca — 사이트 공통 틀
   아임웹 [공통 코드 삽입]에 한 줄로 넣습니다:  <script async src=".../embed/site.js"></script>
   코드 위젯을 놓을 수 없는 페이지(상품 상세·장바구니·로그인)와 SHOP 하위 분류에 리뉴얼 헤더·푸터를 붙입니다.
   본문(상품 정보·옵션·결제 버튼)은 아임웹 그대로이며, 결제 단계 페이지는 건드리지 않습니다.
   끄려면 LIVE 를 false 로 바꿔 올리면 됩니다. 미리보기: 브라우저 콘솔에서 localStorage.ta_site="1" (끄기 "0"). */
(function () {
  "use strict";
  var LIVE = false;
  var me = document.currentScript;
  if (!me || window.TA_SITE) return;
  window.TA_SITE = 1;
  try { var f = localStorage.getItem("ta_site"); if (f === "1") LIVE = true; if (f === "0") LIVE = false; } catch (e) {}
  if (!LIVE && !window.TA_SITE_PAGE) return;
  var base = me.src.replace(/embed\/site\.js.*$/, "");
  var p = location.pathname.replace(/\/+$/, ""), detail = /[?&]idx=\d/.test(location.search);
  var CAT = { "/26": "chrome-over", "/teabagbox": "chrome-over", "/md": "chrome-plain" };   // over: 페이지 자체 배너 위에 투명 헤더
  var page = window.TA_SITE_PAGE || (/^\/(shop_view|shop_cart|login)$/.test(p) ? "chrome-plain" : CAT[p] ? (detail ? "chrome-plain" : CAT[p]) : "");
  if (!page) return;
  function run() {
    if (document.getElementById("ta-mount")) return;               // 이미 위젯으로 붙인 페이지
    var top = document.querySelector(".section_wrap") || document.querySelector("main");
    if (!top || !top.parentNode) return;
    var m = document.createElement("div"); m.id = "ta-mount"; m.setAttribute("data-page", page);
    top.parentNode.insertBefore(m, top);
    var s = document.createElement("script"); s.src = base + "embed/loader.js"; document.body.appendChild(s);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
