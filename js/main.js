/* tea Apotheca renewal — interactions */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var body = document.body;
  var BASE = window.TA_BASE || "";            // 아임웹 삽입 시 자산 절대 경로
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia("(hover:hover) and (pointer:fine)").matches;

  /* ---------- 부드러운 스크롤 (Lenis + ScrollTrigger) ---------- */
  var lenis = null;
  if (window.gsap && window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  if (window.Lenis && !reduce) {
    lenis = new Lenis({ lerp: 0.075, wheelMultiplier: 0.9, smoothWheel: true });
    window.__lenis = lenis;
    if (window.ScrollTrigger) lenis.on("scroll", ScrollTrigger.update);
    if (window.gsap) {
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
    } else {
      (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(0);
    }
    lenis.stop();
  }
  function scrollToEl(el) {
    if (lenis) lenis.scrollTo(el, { offset: 0, duration: 1.8 });
    else el.scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
  }
  $$('a[href^="#"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var t = $(a.getAttribute("href"));
      if (!t) return;
      e.preventDefault();
      closeNav();
      scrollToEl(t);
    });
  });

  /* ---------- 로더 → 오픈 ---------- */
  var opened = false;
  function open() {
    if (opened) return; opened = true;
    body.classList.remove("is-loading");
    setTimeout(function () { body.classList.add("open"); if (lenis) lenis.start(); }, 350);
  }
  var poster = $(".vis__poster, .subvis__img img");
  var minT = new Promise(function (r) { setTimeout(r, reduce ? 0 : body.classList.contains("sub") ? 500 : 1300); });
  var imgT = new Promise(function (r) { if (!poster || poster.complete) r(); else { poster.onload = r; poster.onerror = r; } });
  Promise.all([minT, imgT]).then(open);
  setTimeout(open, 4500);

  /* ---------- 아임웹 삽입: 기본 헤더 대신 시안 헤더를 쓰고, 로그인·장바구니 상태만 가져옴 ---------- */
  if (window.TA_EMBED) (function () {
    var root = $(".ta-root"), promo = document.getElementById("ta-promo");
    function setPromo() { root.style.setProperty("--promo", (promo && promo.offsetParent !== null ? Math.round(promo.getBoundingClientRect().height) : 0) + "px"); }
    setPromo(); window.addEventListener("resize", setPromo);
    if (promo && window.ResizeObserver) new ResizeObserver(setPromo).observe(promo);
    var logged = body.classList.contains("loggedin");
    $$('[data-ta="login"]').forEach(function (a) {
      if (logged) {                                      // 로그인한 회원: LOGIN 자리에 MY PAGE, LOGOUT 은 모바일 메뉴와 푸터에 (PC 메뉴는 자리가 좁아 로고와 겹침)
        var out = a.cloneNode(true), inNav = !!a.closest(".hd__nav");
        a.textContent = "MY PAGE"; a.href = "/shop_mypage";
        if (inNav) return;
        out.removeAttribute("data-ta"); out.textContent = "LOGOUT"; out.href = "/logout.cm?back_url=" + encodeURIComponent(btoa(location.pathname));
        a.parentNode.insertBefore(out, a.nextSibling);
        return;
      }
      a.addEventListener("click", function (e) {
        var n = $$("#doz_header_wrap a").filter(function (x) { return /openLogin/.test(x.getAttribute("onclick") || ""); })[0];
        if (!n) return;
        e.preventDefault(); closeNav(); n.click();
      });
    });
    if (logged) [].slice.call(document.querySelectorAll(".ta-root .ft .pol")).forEach(function (pol) {      // 푸터 약관 줄에 로그아웃
      var o = document.createElement("a"); o.textContent = "로그아웃"; o.href = "/logout.cm?back_url=" + encodeURIComponent(btoa(location.pathname)); pol.appendChild(o);
    });
    var badge = document.querySelector("._shop_cart_badge_cnt_wrap");
    function cart() { var n = badge ? parseInt(badge.textContent, 10) || 0 : 0; $$('[data-ta="cart"] i').forEach(function (i) { i.textContent = n ? " (" + n + ")" : ""; }); }
    cart(); if (badge && window.MutationObserver) new MutationObserver(cart).observe(badge, { childList: true, characterData: true, subtree: true });
  })();

  /* ---------- 혜택 띠 ---------- */
  var px = $(".promo__x");
  try { if (sessionStorage.getItem("ta_promo_x")) body.classList.add("promo-off"); } catch (e) {}
  if (px) px.addEventListener("click", function () {
    body.classList.add("promo-off");
    try { sessionStorage.setItem("ta_promo_x", "1"); } catch (e) {}
    if (window.ScrollTrigger) ScrollTrigger.refresh();
  });

  /* ---------- 헤더 ---------- */
  var hd = $(".hd"), lastY = 0, accDown = 0, accUp = 0, hidden = false;
  var solid = !!hd && hd.hasAttribute("data-solid");       // 타이틀 사진이 없는 페이지: 처음부터 밝은 헤더
  function onScroll() {
    var y = window.scrollY;
    body.classList.toggle("scrolled", y > window.innerHeight * 0.6);
    if (!hd) { lastY = y; return; }
    hd.classList.toggle("bl", solid || y > 60);
    if (solid) { var pr = document.getElementById("ta-promo"); hd.style.top = Math.max(0, (pr ? pr.offsetHeight : 0) - y) + "px"; }
    var seq = $(".seq"), inSeq = false;
    if (seq) { var r = seq.getBoundingClientRect(); inSeq = r.top < 10 && r.bottom > window.innerHeight * 0.6; }
    // 숨김/보임은 한 방향으로 충분히(40px) 움직였을 때만 바꿈 — 스크롤 끝자락의 잔떨림으로 깜빡이지 않게
    var dy = y - lastY;
    if (dy > 0) { accDown += dy; accUp = 0; } else if (dy < 0) { accUp -= dy; accDown = 0; }
    if (body.classList.contains("nav-on") || y <= 500) hidden = false;
    else if (accDown > 40) hidden = true;
    else if (accUp > 40) hidden = false;
    hd.classList.toggle("hide", hidden || inSeq);
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var ham = $(".hd__ham"), mnav = $(".mnav");
  function closeNav() {
    body.classList.remove("nav-on");
    if (ham) ham.setAttribute("aria-expanded", "false");
    if (mnav) mnav.setAttribute("aria-hidden", "true");
    if (lenis && opened) lenis.start();
  }
  if (ham) ham.addEventListener("click", function () {
    var on = !body.classList.contains("nav-on");
    if (!on) return closeNav();
    body.classList.add("nav-on");
    ham.setAttribute("aria-expanded", "true");
    mnav.setAttribute("aria-hidden", "false");
    if (lenis) lenis.stop();
  });

  /* ---------- 등장 모션 (.mo) ---------- */
  var mos = $$(".mo, .lib__list");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting || e.boundingClientRect.bottom < 0) { e.target.classList.add("active"); io.unobserve(e.target); } });   // 빠르게 지나친 요소도 표시
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.05 });
    mos.forEach(function (el) { io.observe(el); });
    // 한 번에 건너뛴 구간(앵커 이동·End 키)의 요소는 관찰자가 놓치므로 스크롤 때 직접 표시
    var sweepT = 0;
    window.addEventListener("scroll", function () {
      if (sweepT) return;
      sweepT = setTimeout(function () {
        sweepT = 0;
        mos = mos.filter(function (el) {
          if (el.classList.contains("active")) return false;
          if (el.getBoundingClientRect().bottom < 0) { el.classList.add("active"); io.unobserve(el); return false; }
          return true;
        });
      }, 200);
    }, { passive: true });
  } else mos.forEach(function (el) { el.classList.add("active"); });
  $$(".lib__list li").forEach(function (li, i) { li.style.transitionDelay = (i * 0.055) + "s, " + (i * 0.055) + "s, 0s"; });

  /* ---------- 히어로 유튜브 배경 (고객 제작 영상) ---------- */
  var ytBox = $("#heroYT");
  function loadYT(cb) {
    if (window.YT && YT.Player) return cb();
    var prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = function () { if (prev) prev(); cb(); };
    if (!$("#yt-api")) { var s = document.createElement("script"); s.id = "yt-api"; s.src = "https://www.youtube.com/iframe_api"; document.head.appendChild(s); }
  }
  if (ytBox && location.protocol !== "file:") {
    loadYT(function () {
      var portrait = window.innerWidth / window.innerHeight < 0.8;
      var id = portrait ? ytBox.dataset.ytPortrait : ytBox.dataset.yt, holder = document.createElement("div");
      ytBox.classList.toggle("pt", portrait);
      ytBox.appendChild(holder);
      var p = new YT.Player(holder, {
        videoId: id, host: "https://www.youtube-nocookie.com",
        playerVars: { autoplay: 1, mute: 1, controls: 0, loop: 1, playlist: id, playsinline: 1, rel: 0, modestbranding: 1, disablekb: 1, iv_load_policy: 3, fs: 0 },
        events: {
          onReady: function (e) { e.target.mute(); e.target.playVideo(); },
          onStateChange: function (e) {
            if (e.data === 1) setTimeout(function () { ytBox.classList.add("on"); }, 900);
            if (e.data === 0) { e.target.seekTo(0); e.target.playVideo(); }
          }
        }
      });
      window.__heroYT = p;
      var visEl = $(".vis");
      if ("IntersectionObserver" in window) new IntersectionObserver(function (es) {
        if (!p.playVideo) return;
        if (es[0].isIntersecting) p.playVideo(); else p.pauseVideo();
      }, { threshold: 0.05 }).observe(visEl);
    });
  }

  /* ---------- 필름 팝업 ---------- */
  var film = $(".film"), fif = film && $("iframe", film);
  function closeFilm() {
    film.classList.remove("on"); film.setAttribute("aria-hidden", "true"); body.classList.remove("film-on");
    setTimeout(function () { fif.src = "about:blank"; }, 400);
    if (lenis) lenis.start();
  }
  $$("[data-film]").forEach(function (b) {
    b.addEventListener("click", function () {
      fif.src = "https://www.youtube-nocookie.com/embed/" + b.dataset.film + "?autoplay=1&rel=0&playsinline=1";
      film.classList.add("on"); film.setAttribute("aria-hidden", "false"); body.classList.add("film-on");
      if (lenis) lenis.stop();
    });
  });
  if (film) {
    $(".film__x", film).addEventListener("click", closeFilm);
    $(".film__dim", film).addEventListener("click", closeFilm);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") { if (film.classList.contains("on")) closeFilm(); closeNav(); } });
  }

  /* ---------- 패럴랙스 ---------- */
  if (window.gsap && window.ScrollTrigger && !reduce) {
    $$("[data-parallax]").forEach(function (el) {
      gsap.fromTo(el, { yPercent: -9 }, { yPercent: 9, ease: "none", scrollTrigger: { trigger: el.parentElement, start: "top bottom", end: "bottom top", scrub: true } });
    });
    if ($(".subvis")) gsap.to(".subvis__txt", { yPercent: -24, opacity: 0, ease: "none", scrollTrigger: { trigger: ".subvis", start: "top top", end: "bottom 25%", scrub: true } });
    if ($(".vis")) gsap.to(".vis__txt", { yPercent: -30, opacity: 0, ease: "none", scrollTrigger: { trigger: ".vis", start: "top top", end: "bottom 30%", scrub: true } });
    if ($(".vis")) gsap.to(".vis__media", { yPercent: 14, ease: "none", scrollTrigger: { trigger: ".vis", start: "top top", end: "bottom top", scrub: true } });
    if ($(".roast")) gsap.from(".roast__txt .tit-en em", { xPercent: -12, ease: "none", scrollTrigger: { trigger: ".roast", start: "top bottom", end: "center center", scrub: true } });
  }

  /* ---------- 스크롤 프레임 시퀀스 ---------- */
  (function () {
    var sec = $(".seq"); if (!sec) return;
    var cv = $(".seq__cv"), ctx = cv.getContext("2d");
    var N = 121, frames = new Array(N), loaded = 0, cur = -1, want = 0;
    var caps = $$(".seq__caps li"), bar = $(".seq__bar i");
    function src(i) { return BASE + "assets/seq/f_" + String(i + 1).padStart(3, "0") + ".webp"; }
    function draw(i) {
      var im = frames[i];
      if (!im || !im.complete || !im.naturalWidth) {            // 가장 가까운 로드된 프레임
        for (var d = 1; d < N; d++) { var a = frames[i - d], b = frames[i + d]; if (a && a.complete && a.naturalWidth) { im = a; break; } if (b && b.complete && b.naturalWidth) { im = b; break; } }
        if (!im || !im.complete) return;
      }
      var cw = cv.width, ch = cv.height, s = Math.max(cw / im.naturalWidth, ch / im.naturalHeight);
      var w = im.naturalWidth * s, h = im.naturalHeight * s;
      ctx.drawImage(im, (cw - w) / 2, (ch - h) / 2, w, h);
      cur = i;
    }
    function size() {
      var dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      cv.width = Math.round(cv.clientWidth * dpr); cv.height = Math.round(cv.clientHeight * dpr);
      cur = -1; draw(want);
    }
    function load(i) {
      if (frames[i]) return;
      var im = new Image(); im.decoding = "async";
      im.onload = function () { loaded++; if (i === want || cur === -1) draw(want); };
      im.src = src(i); frames[i] = im;
    }
    load(0);
    var started = false;
    function loadAll() {
      if (started) return; started = true;
      var order = []; for (var st = 8; st >= 1; st = st >> 1) for (var i = 0; i < N; i += st) if (order.indexOf(i) < 0) order.push(i);
      var k = 0; (function next() { for (var c = 0; c < 6 && k < order.length; c++) load(order[k++]); if (k < order.length) setTimeout(next, 60); })();
    }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { loadAll(); o.disconnect(); } }, { rootMargin: "150% 0px" }).observe(sec);
    else loadAll();

    function setP(p) {
      want = Math.min(N - 1, Math.max(0, Math.round(p * (N - 1))));
      if (want !== cur) draw(want);
      var ci = Math.min(caps.length - 1, Math.floor(p * caps.length * 0.999));
      caps.forEach(function (c, i) { c.classList.toggle("on", i === ci && p > 0.02); });
      if (bar) bar.style.transform = "scaleY(" + p + ")";
    }
    window.addEventListener("resize", size); size();
    if (reduce) { loadAll(); want = N - 1; return; }
    if (window.ScrollTrigger) {
      ScrollTrigger.create({ trigger: sec, start: "top top", end: "bottom bottom", scrub: 0.4, onUpdate: function (s) { setP(s.progress); } });
    } else {
      window.addEventListener("scroll", function () { var r = sec.getBoundingClientRect(); setP(Math.min(1, Math.max(0, -r.top / (r.height - window.innerHeight)))); }, { passive: true });
    }
    setP(0);
  })();

  /* ---------- 3D 틸트 카드 ---------- */
  if (fine && !reduce) $$(".tilt").forEach(function (el) {
    var host = el.closest(".card") || el;
    host.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.classList.add("live");
      el.style.setProperty("--ry", ((x - 0.5) * 14).toFixed(2) + "deg");
      el.style.setProperty("--rx", ((0.5 - y) * 12).toFixed(2) + "deg");
      el.style.setProperty("--gx", (x * 100).toFixed(1) + "%");
      el.style.setProperty("--gy", (y * 100).toFixed(1) + "%");
    });
    host.addEventListener("pointerleave", function () {
      el.classList.remove("live"); el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg");
    });
  });

  /* ---------- 원료 ↔ 우림 비교 슬라이더 ---------- */
  (function () {
    var s = $(".ba__slider"); if (!s) return;
    var inp = $("input", s), touched = false;
    function set(v) { s.style.setProperty("--p", v + "%"); }
    inp.addEventListener("input", function () { touched = true; set(inp.value); });
    set(inp.value);
    if (window.gsap && window.ScrollTrigger && !reduce) {            // 첫 진입 때 한 번 흔들어 조작 가능함을 알림
      ScrollTrigger.create({ trigger: s, start: "top 65%", once: true, onEnter: function () {
        var o = { v: 50 };
        gsap.timeline({ onUpdate: function () { if (!touched) { inp.value = o.v; set(o.v); } } })
          .to(o, { v: 22, duration: 1.1, ease: "power2.inOut" }).to(o, { v: 70, duration: 1.3, ease: "power2.inOut" }).to(o, { v: 50, duration: 1, ease: "power2.inOut" });
      } });
    }
  })();

  /* ---------- 블렌드 라이브러리: 미리보기 + 드래그 레일 ---------- */
  (function () {
    var items = $$(".lib__list li"), track = $(".lib__track"), rail = $(".lib__rail"); if (!track) return;
    function pic(i) { return BASE + "assets/img/lib_" + String(i).padStart(2, "0") + ".jpg"; }
    var html = "";
    for (var r = 0; r < 2; r++) items.forEach(function (li) {
      html += '<figure' + (r ? ' aria-hidden="true"' : "") + '><div class="ph"><img src="' + pic(li.dataset.i) + '" alt="' + (r ? "" : $("em", li).textContent + " 블렌드 원료") + '" loading="lazy" draggable="false"></div><figcaption><b>' + $("span", li).textContent + "</b><span>" + $("em", li).textContent + "</span></figcaption></figure>";
    });
    track.innerHTML = html;
    var x = 0, half = 0, vel = -0.5, drag = false, sx = 0, lx = 0, visible = false;
    function measure() { half = track.scrollWidth / 2 + 13; }
    measure(); window.addEventListener("resize", measure); window.addEventListener("load", measure);
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(rail); else visible = true;
    rail.addEventListener("pointerdown", function (e) { drag = true; sx = lx = e.clientX; rail.classList.add("drag"); rail.setPointerCapture(e.pointerId); });
    rail.addEventListener("pointermove", function (e) { if (!drag) return; var d = e.clientX - lx; lx = e.clientX; x += d; vel = d; });
    function up() { drag = false; rail.classList.remove("drag"); }
    rail.addEventListener("pointerup", up); rail.addEventListener("pointercancel", up);
    (function tick() {
      if (visible && half) {
        if (!drag) { x += vel; vel += ((vel < 0 ? -0.5 : 0.5) - vel) * 0.04; if (reduce) vel = 0; }
        if (x <= -half) x += half; if (x > 0) x -= half;
        track.style.transform = "translate3d(" + x.toFixed(1) + "px,0,0)";
      }
      requestAnimationFrame(tick);
    })();

    var peek = $(".lib__peek"), stage = $(".lib__stage");
    if (peek && fine) {
      var pimg = $("img", peek), tx = 0, ty = 0, cx = 0, cy = 0, on = false;
      items.forEach(function (li) {
        li.addEventListener("pointerenter", function () { pimg.src = pic(li.dataset.i); peek.classList.add("on"); on = true; });
        li.addEventListener("pointerleave", function () { peek.classList.remove("on"); on = false; });
      });
      stage.addEventListener("pointermove", function (e) { var r = stage.getBoundingClientRect(); tx = e.clientX - r.left + 170; ty = e.clientY - r.top; });
      (function loop() { cx += (tx - cx) * 0.12; cy += (ty - cy) * 0.12; if (on || Math.abs(tx - cx) > 0.5) peek.style.left = cx + "px", peek.style.top = cy + "px"; requestAnimationFrame(loop); })();
    }
  })();

  /* ---------- B2B: 항목에 올리면 사진 전환 ---------- */
  (function () {
    var rows = $$(".svc__list li"), imgs = $$(".svc__img img"); if (!rows.length) return;
    function pick(i) { rows.forEach(function (r, k) { r.classList.toggle("on", k === i); }); imgs.forEach(function (m, k) { m.classList.toggle("on", k === i); }); }
    rows.forEach(function (r, i) { ["pointerenter", "focus", "click"].forEach(function (ev) { r.addEventListener(ev, function () { pick(i); }); }); });
  })();

  /* ---------- SHOP: 카테고리 필터 ---------- */
  (function () {
    var tabs = $$(".shop__tabs button"), list = $(".shop__list"); if (!tabs.length || !list) return;
    var items = $$("li", list), empty = $(".shop__empty");
    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        var c = t.dataset.cat, n = 0;
        tabs.forEach(function (o) { o.setAttribute("aria-pressed", o === t ? "true" : "false"); });
        items.forEach(function (li) {
          var show = c === "all" || li.dataset.cat === c;
          li.classList.toggle("off", !show); li.classList.remove("in");
          if (show) { li.classList.add("active"); void li.offsetWidth; li.style.animationDelay = (n * 0.08) + "s"; li.classList.add("in"); n++; }
        });
        if (empty) empty.classList.toggle("on", n === 0);
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      });
    });
  })();

  /* ---------- SHOP: 가로 스크롤 블렌드 (데스크톱은 고정 후 가로 이동, 모바일은 스와이프) ---------- */
  (function () {
    var hz = $(".hz"); if (!hz) return;
    var wrap = $(".hz__wrap", hz), track = $(".hz__track", hz), bar = $(".hz__bar i", hz), cnt = $(".hz__count b", hz), n = $$(".hz__item", hz).length;
    function setP(p) { if (bar) bar.style.transform = "scaleX(" + p + ")"; if (cnt) cnt.textContent = String(Math.min(n, Math.floor(p * n * 0.999) + 1)).padStart(2, "0"); }
    if (window.gsap && window.ScrollTrigger && !reduce && fine && window.innerWidth > 1100) {
      hz.classList.add("hz--pin");
      var dist = function () { return Math.max(0, track.scrollWidth - window.innerWidth); };
      gsap.to(track, { x: function () { return -dist(); }, ease: "none", scrollTrigger: { trigger: hz, start: "top top", end: function () { return "+=" + dist(); }, pin: true, scrub: 0.6, invalidateOnRefresh: true, onUpdate: function (st) { setP(st.progress); } } });
    } else {
      wrap.addEventListener("scroll", function () { var m = wrap.scrollWidth - wrap.clientWidth; setP(m > 0 ? wrap.scrollLeft / m : 0); }, { passive: true });
    }
    setP(0);
  })();

  window.addEventListener("load", function () { if (window.ScrollTrigger) ScrollTrigger.refresh(); });
})();
