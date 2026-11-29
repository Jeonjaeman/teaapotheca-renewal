/* tea Apotheca — 사이트 공통 틀
   아임웹 관리자 > 설정 > SEO > 고급 설정 > Header Code 에 한 줄로 넣습니다:  <script async src=".../embed/site.js"></script>
   코드 위젯을 놓을 수 없는 페이지(상품 상세·장바구니·로그인)와 SHOP 하위 분류에 리뉴얼 헤더·푸터를 붙입니다.
   본문(상품 정보·옵션·결제 버튼)은 아임웹 그대로이며, 결제 단계 페이지는 건드리지 않습니다.
   끄려면 LIVE 를 false 로 바꿔 올리면 됩니다. 미리보기: 브라우저 콘솔에서 localStorage.ta_site="1" (끄기 "0"). */
(function () {
  "use strict";
  var LIVE = true;
  var me = document.currentScript;
  if (!me || window.TA_SITE) return;
  window.TA_SITE = 1;
  var flag = ""; try { flag = localStorage.getItem("ta_site") || ""; if (flag === "1") LIVE = true; if (flag === "0") LIVE = false; } catch (e) {}
  if (!LIVE && !window.TA_SITE_PAGE) return;
  var base = me.src.replace(/embed\/site\.js.*$/, "");
  var p = location.pathname.replace(/\/+$/, "");
  var ON = /^\/(shop_view|shop_cart|login|26|teabagbox|md|site_join[a-z_]*|shop_mypage)$/;   // 켜진 페이지 (결제 단계는 넣지 않음)
  var TRY = /^\/(__none__)$/;                                             // 미리보기(localStorage.ta_site="1")에서만 켜지는 페이지: 새로 넣을 때 여기서 먼저 확인
  var page = window.TA_SITE_PAGE || (ON.test(p) || (flag === "1" && TRY.test(p)) ? "chrome-plain" : "");
  if (!page) return;
  var hide = document.createElement("style");                      // 기존 헤더·푸터가 잠깐 보였다 사라지지 않게 바로 숨김
  hide.textContent = "#doz_header_wrap,#doz_footer_wrap{display:none!important}";
  (document.head || document.documentElement).appendChild(hide);
  function undo() { var m = document.getElementById("ta-mount"); if (!m || !/ta-ready/.test(m.className)) { if (hide.parentNode) hide.parentNode.removeChild(hide); document.body && document.body.classList.remove("ta-on"); } }
  setTimeout(undo, 7000);                                          // 틀을 못 불러오면 기존 헤더·푸터로 되돌림
  function run() {
    if (document.getElementById("ta-mount")) return;               // 이미 위젯으로 붙인 페이지
    var top = document.querySelector(".section_wrap") || document.querySelector("main");
    if (!top || !top.parentNode) return;
    var m = document.createElement("div"); m.id = "ta-mount"; m.setAttribute("data-page", page); m.setAttribute("data-lenis", "0");   // 아임웹 본문 페이지: 부드러운 스크롤을 끔(상품 상세의 고정 탭과 충돌)
    top.parentNode.insertBefore(m, top);
    var s = document.createElement("script"); s.src = base + "embed/loader.js"; document.body.appendChild(s);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
