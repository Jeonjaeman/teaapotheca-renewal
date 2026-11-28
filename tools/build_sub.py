"""서브페이지(about · shop · class · b2b · community) 생성.
공통 머리·꼬리를 한곳에 두고 본문만 페이지별로 씁니다.
실행: 프로젝트 폴더에서  python tools/build_sub.py
"""
import io

SITE = "https://teaapotheca.com"
KAKAO = "https://pf.kakao.com/_VlxgvX/chat"


def head(title, desc, hero):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#161d2e">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/og.png">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Noto+Serif+KR:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preload" as="image" href="{hero}">
<link rel="stylesheet" href="css/style.css">
</head>
<body class="is-loading sub">
'''


def chrome(cur):
    c = lambda k: ' class="cur" aria-current="page"' if k == cur else ""
    return f'''
<div class="loader" aria-hidden="true">
  <div class="loader__in">
    <img src="assets/img/logo.png" alt="" width="84" height="84">
    <p><span>옛것에 현재를 블렌딩하다</span></p>
    <i></i>
  </div>
</div>

<div class="promo" role="note">
  <p><b>리뉴얼 기념 가입 혜택</b><span class="pc"> · 무료배송 쿠폰 · 단팥차 티백 2개 증정 · 원데이 클래스 5,000원 쿠폰 · 사진 구매평 적립금 1,000원</span><span class="mo"> 무료배송·티백 2개·클래스 쿠폰</span><a href="{SITE}/site_join_pattern_choice">가입하고 받기</a></p>
  <button class="promo__x" aria-label="닫기">×</button>
</div>

<header class="hd">
  <div class="hd__in">
    <p class="hd__logo"><a href="index.html" aria-label="tea Apotheca 홈">
      <img src="assets/img/logo.png" alt="" width="46" height="46">
      <span>tea Apotheca</span>
    </a></p>
    <nav class="hd__nav" aria-label="주 메뉴">
      <ul class="lef">
        <li><a href="about.html"{c("about")}>ABOUT</a></li>
        <li><a href="shop.html"{c("shop")}>SHOP</a></li>
        <li><a href="class.html"{c("class")}>TEA CLASS</a></li>
        <li><a href="index.html#library">BLEND LIBRARY</a></li>
      </ul>
      <ul class="rig">
        <li><a href="b2b.html"{c("b2b")}>B2B</a></li>
        <li><a href="community.html"{c("community")}>COMMUNITY</a></li>
        <li><a data-ta="login" href="{SITE}/login">LOGIN</a></li>
        <li><a data-ta="cart" href="{SITE}/shop_cart">CART<i></i></a></li>
        <li class="tel"><a href="tel:043-715-1541">043-715-1541</a></li>
      </ul>
    </nav>
    <button class="hd__ham" aria-label="메뉴 열기" aria-expanded="false"><i></i><i></i></button>
  </div>
</header>

<div class="mnav" aria-hidden="true">
  <ul>
    <li><a href="index.html">HOME</a></li>
    <li><a href="about.html">ABOUT</a></li>
    <li><a href="shop.html">SHOP</a></li>
    <li><a href="class.html">TEA CLASS</a></li>
    <li><a href="index.html#library">BLEND LIBRARY</a></li>
    <li><a href="b2b.html">B2B</a></li>
    <li><a href="community.html">COMMUNITY</a></li>
    <li class="sm"><a data-ta="cart" href="{SITE}/shop_cart">CART<i></i></a><a data-ta="login" href="{SITE}/login">LOGIN</a><a href="https://teaapotheca-en.imweb.me/">EN</a></li>
  </ul>
  <p>고객센터 043-715-1541 · 평일 10:00–16:00</p>
</div>
'''


def subvis(img, alt, eyebrow, en, ko, path):
    return f'''
<section class="subvis">
  <div class="subvis__img"><img src="{img}" alt="{alt}"></div>
  <div class="subvis__shade"></div>
  <div class="subvis__txt">
    <p class="eyebrow rv"><span>{eyebrow}</span></p>
    <h1 class="subvis__en rv"><span>{en}</span></h1>
    <p class="subvis__ko rv"><span>{ko}</span></p>
  </div>
  <p class="subvis__path"><a href="index.html">HOME</a><i>/</i><span>{path}</span></p>
</section>
'''


def nxt(items):
    out = '\n<section class="next" aria-label="다른 페이지">\n'
    for href, img, small, strong, span in items:
        out += f'  <a href="{href}"><img src="{img}" alt="" loading="lazy"><small>{small}</small><strong>{strong}</strong><span>{span}</span></a>\n'
    return out + "</section>\n"


FOOT = f'''
</main>

<footer class="ft">
  <div class="ft__in">
    <div class="ft__info">
      <ul class="ft__nav">
        <li><a href="index.html">HOME</a></li><li><a href="about.html">ABOUT</a></li><li><a href="shop.html">SHOP</a></li><li><a href="class.html">TEA CLASS</a></li><li><a href="community.html">COMMUNITY</a></li><li><a href="b2b.html">B2B</a></li>
      </ul>
      <p>고객센터 043-715-1541 (평일 10:00–16:00) · <a href="mailto:teaapotheca@naver.com">teaapotheca@naver.com</a></p>
      <p>비즈니스·제휴 <a href="mailto:soyounlee03@gmail.com">soyounlee03@gmail.com</a></p>
      <p>Instagram <a href="https://www.instagram.com/teaapotheca" target="_blank" rel="noopener">@teaapotheca</a> · 블렌더 <a href="https://www.instagram.com/masterteana" target="_blank" rel="noopener">@masterteana</a></p>
      <p class="biz">상호명: 조인젠블렌드 <i>|</i> 대표자: 이소연 <i>|</i> 사업장주소: 충북 청주시 흥덕구 옥산면 가락길 60 (가락리, 흥덕코오롱하늘채아파트) <i>|</i> 연락처: 0437151541<br>사업자등록번호: 834-18-02099 <i>|</i> 통신판매업신고번호: 2024-충북청주-1731 <i>|</i> 대표자 이메일: teaapotheca@naver.com <i>|</i> 호스팅 제공자: (주)아임웹</p>
      <p class="pol"><a href="{SITE}/?mode=policy">이용약관</a><a href="{SITE}/?mode=privacy"><b>개인정보처리방침</b></a><a href="https://teaapotheca-en.imweb.me/">ENGLISH</a></p>
      <p class="copy">Copyright ⓒ 2026 티아포테카 tea Apotheca | 대한명인 이소연의 블렌딩 티 All rights reserved.</p>
    </div>
    <div class="ft__logo">
      <p><em>Blending the present into tradition</em></p>
      <img src="assets/img/logo.png" alt="" width="110" height="110" loading="lazy">
      <strong>tea Apotheca</strong>
      <small>KOREAN BLENDED TEA · SINCE 2004</small>
    </div>
  </div>
</footer>

<a class="kakao" href="{KAKAO}" target="_blank" rel="noopener">카카오톡 문의</a>

<nav class="tab" aria-label="빠른 메뉴">
  <a href="index.html"><span>홈</span></a>
  <a href="shop.html"><span>샵</span></a>
  <a class="cta" href="{SITE}/classtime"><span>클래스 예약</span></a>
  <a href="{KAKAO}" target="_blank" rel="noopener"><span>카톡 문의</span></a>
</nav>

<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.14/dist/lenis.min.js"></script>
<script src="js/main.js"></script>
</body>
</html>
'''

# ------------------------------------------------------------------ ABOUT
MQ = "".join(f"<span>{w}</span>" for w in ["Sweet Red Bean", "Golden Mogwa #24", "Spirit of Amazon", "Fruit Delight", "Sujeonggwa Black Tea", "Signature Earl Grey", "Honey Chamomile", "Vital Mint", "Purple Breeze", "Citric Rose Garden", "All about Lotus", "Jujube Cinnamon"])

ABOUT = subvis("assets/img/sub/hero_about.webp", "", "ABOUT · TEA APOTHECA", "<em>Blending</em> the present", "옛것에 현재를 블렌딩하다", "ABOUT") + f'''
<section class="letter">
  <p class="ver" aria-hidden="true">ABOUT · THE BLENDER</p>
  <div class="letter__img mo">
    <div class="clip"><img src="assets/img/sub/portrait.webp" alt="원료를 살피는 블렌더 이소연" width="786" height="1280"></div>
    <p class="cap">SOYOUN LEE · TEA BLENDING MASTER</p>
  </div>
  <div class="letter__txt">
    <p class="eyebrow mo">ABOUT</p>
    <h2 class="letter__hello lines mo">
      <span class="ln"><span>안녕하세요.</span></span>
      <span class="ln"><span>티아포테카를 만든 블렌더 이소연입니다.</span></span>
    </h2>
    <p class="letter__p mo"><b>2004</b>2004년 차 일을 시작해 하동에서 전통차를 만들고 다례를 가르쳤습니다.<br>깊은 역사와 문화를 지닌 차였지만, 정작 차를 즐기는 사람은 많지 않았습니다.</p>
    <p class="letter__p mo">그래서 차를 잘 모르는 사람도 편하게 들어올 수 있도록<br>‘차’로 향하는 문을 여러 개 열어 두고 싶었고,<br>그 방법이 블렌딩이었습니다.</p>
    <p class="letter__p mo"><b>2018</b>2018년 청주에 티아포테카를 열었고,<br>여러 기업과 카페 브랜드의 제품과 티 메뉴를 개발하고 공급해 왔습니다.</p>
    <p class="letter__p mo">팥과 모과, 유자처럼 우리에게 익숙한 재료로<br>매일 마셔도 질리지 않는 한 잔을 고민합니다.</p>
    <p class="letter__p mo">자연과 사람, 우리가 잊고 지내던<br>소중한 것들의 이야기를 차에 담고 싶습니다.</p>
    <p class="letter__p mo">티아포테카의 한 잔이<br>당신의 하루에 작은 쉼표가 되기를 바랍니다.</p>
    <div class="sign mo">
      <strong>대한명인 차블렌딩명인 이소연</strong>
      <span>SoYoun Lee · Tea Blending Master,<br>Korea Masters Association (No. 23-737)</span>
      <a href="https://www.instagram.com/masterteana" target="_blank" rel="noopener">@masterteana</a>
    </div>
  </div>
</section>

<section class="bleed">
  <div class="bleed__img" data-parallax><img src="assets/img/story.webp" alt="팥과 모과, 유자, 생강, 찻잎이 놓인 블렌딩 재료" loading="lazy"></div>
  <div class="bleed__cap">
    <p class="tit-en light mo">The Old, <em>Blended</em> with Now</p>
    <p class="mo">팥과 모과, 유자처럼 우리에게 익숙한 재료로<br>매일 마셔도 질리지 않는 한 잔을 고민합니다.</p>
  </div>
</section>

<section class="teao" id="teaology">
  <div class="teao__img mo">
    <div class="clip"><img src="assets/img/sub/teaology.webp" alt="그릇에 담긴 찻잎을 나무 숟가락으로 덜어 내는 손" width="800" height="528" loading="lazy"></div>
  </div>
  <div class="teao__txt">
    <p class="eyebrow mo">TEAOLOGY</p>
    <h2 class="tit-en mo"><em>Blended</em> by Hand</h2>
    <h3 class="tit-ko mo">손끝에서 완성되는 블렌딩<br>— 티아포테카</h3>
    <p class="mo">찻잎과 허브, 곡물과 과일을 직접 고르고 덖고 구워 블렌딩합니다. 향미를 해칠 수 있는 것은 하나하나 걸러 내고, 모든 과정은 티마스터의 손끝에서 시작해 손끝에서 마무리됩니다.</p>
    <ol class="steps mo">
      <li><small>01</small><strong>고르고</strong></li>
      <li><small>02</small><strong>덖고</strong></li>
      <li><small>03</small><strong>굽고</strong></li>
      <li><small>04</small><strong>블렌딩</strong></li>
    </ol>
  </div>
</section>

<div class="mq" aria-hidden="true"><div class="mq__in">{MQ}{MQ}</div></div>
''' + nxt([
    ("shop.html", "assets/img/after.webp", "SHOP", "Signature Blends", "티아포테카 제품 보러 가기"),
    ("class.html", "assets/img/class.webp", "TEA CLASS", "Blend Your Own", "나만의 차를 블렌딩하는 원데이 클래스"),
])

# ------------------------------------------------------------------ SHOP
PRODUCTS = [
    ("box", 44, "p_danpatt.jpg", "단팥차 Danpatt", "HOT · 특허 로스팅", "Danpatt", "단팥차 · 15티백", "구운 국산 팥과 나한과, 설탕 없이 달큰한 한 잔"),
    ("box", 60, "p_mogwa.jpg", "골든 모과 #24 Golden Mogwa", "HOT &amp; ICED", "Golden Mogwa #24", "골든 모과 #24 · 15티백", "모과·유자·생강·강황, 가볍고 향긋한 금빛 한 잔"),
    ("iced", 37, "p_fruit.jpg", "프룻 딜라잇 Fruit Delight", "ICED TEA BAG", "Fruit Delight", "프룻 딜라잇 · 리얼 허브 아이스티", "히비스커스와 과일이 어우러진 루비빛 아이스티"),
    ("iced", 38, "p_amazon.jpg", "스피릿 오브 아마존 Spirit of Amazon", "ICED TEA BAG", "Spirit of Amazon", "스피릿 오브 아마존 · 리얼 허브 아이스티", "루이보스·허니부시, 달큰하고 둥근 트로피컬 아이스티"),
]
BLENDS = [
    ("Golden Mogwa #24", "골든 모과 #24", "모과와 유자껍질, 생강에 강황을 더해 금빛으로 우러나는 블렌딩 티입니다. 가볍고 향긋한 단맛이 특징입니다."),
    ("Purple Breeze", "퍼플 브리즈", "부드러운 라벤더 향과 베리류의 단맛이 어우러진 허벌 인퓨전입니다. 하루를 차분하게 마무리하는 저녁 시간에 잘 어울립니다."),
    ("Citric Rose Garden", "시트릭 로즈가든", "제주 진피의 상큼한 시트러스 향에 청량함을 더한 티 블렌드입니다. 기름진 식사 후 입안을 산뜻하게 정돈해 줍니다."),
    ("All about Lotus", "올 어바웃 로터스", "연꽃잎, 연꽃술, 연근까지 연의 모든 것을 블렌딩한 허벌 인퓨전입니다. 은은하고 차분한 향이 특징입니다."),
    ("Jujube Cinnamon", "쥬쥬브 시나몬", "은은한 달콤함이 감도는 시나몬과 대추, 생강이 어우러져 향긋하고 따뜻한 허브 블렌딩 티입니다."),
    ("Spirit of Amazon", "스피릿 오브 아마존", "부드러운 루이보스와 허니부시에 열대 과일의 풍미를 더한 허벌 인퓨전입니다. 카페인이 없어 누구나 편하게 즐기기 좋습니다."),
    ("Fruit Delight", "프룻 딜라잇", "과일의 자연스러운 단맛과 신맛에 플로럴한 아로마가 더해진 허벌 인퓨전입니다."),
    ("Vital Mint", "바이탈 민트", "청량하고 상큼한 느낌의 허벌 인퓨전입니다. 식사 후 입안을 산뜻하게 정돈해 줍니다."),
]
cards = ""
for cat, idx, img, alt, small, strong, em, p in PRODUCTS:
    cards += f'''    <li class="mo" data-cat="{cat}"><a class="card" href="{SITE}/shop_view/?idx={idx}">
      <div class="card__img tilt"><img src="assets/img/{img}" alt="{alt}" loading="lazy"><b class="glare"></b></div>
      <small>{small}</small><strong>{strong}</strong><em>{em}</em>
      <p>{p}</p><span class="price">25,000원</span><span class="go">상세 보기</span>
    </a></li>
'''
blends = ""
for i, (en, ko, p) in enumerate(BLENDS, 1):
    blends += f'''        <article class="hz__item">
          <div class="hz__ph"><img src="assets/img/sub/bl_{i}.webp" alt="{ko} 블렌드 원료" width="560" height="560" loading="lazy"></div>
          <small>{i:02d}</small><strong>{en}</strong><em>{ko}</em>
          <p>{p}</p>
        </article>
'''

SHOP = subvis("assets/img/sub/hero_shop.webp", "파란 바탕 위에 놓인 티아포테카 티백", "SHOP · SIGNATURE BLENDS", "<em>Signature</em> Blends", "티아포테카 제품", "SHOP") + f'''
<section class="shop" id="products">
  <p class="ver" aria-hidden="true">SHOP · TEA APOTHECA</p>
  <div class="sec-head">
    <p class="eyebrow mo">SIGNATURE BLENDS</p>
    <h2 class="tit-ko mo">티아포테카 제품</h2>
  </div>
  <div class="shop__tabs mo" role="group" aria-label="제품 분류">
    <button data-cat="all" aria-pressed="true">All<sup>4</sup></button>
    <button data-cat="box" aria-pressed="false">tea bag box<sup>2</sup></button>
    <button data-cat="iced" aria-pressed="false">Iced tea bag<sup>2</sup></button>
    <button data-cat="gift" aria-pressed="false">Gift Set<sup>0</sup></button>
  </div>
  <ul class="shop__list">
{cards}  </ul>
  <p class="shop__empty" aria-live="polite">해당 카테고리에 상품이 없습니다.</p>
  <p class="shop__note mo">주문·결제는 상세 페이지에서 이어집니다. · 고객센터 043-715-1541 (평일 10:00–16:00)</p>
</section>

<section class="hz" id="blends">
  <div class="hz__head">
    <div>
      <p class="eyebrow gold">HERBAL INFUSION</p>
      <h2 class="tit-en light"><em>Herbal</em> Infusion</h2>
      <h3 class="tit-ko sm light">티아포테카 블렌드</h3>
    </div>
    <p class="hz__count"><b>01</b> / 08</p>
  </div>
  <div class="hz__wrap">
    <div class="hz__track">
{blends}    </div>
  </div>
  <div class="hz__bar" aria-hidden="true"><i></i></div>
</section>

<section class="gift">
  <div class="gift__img"><div data-parallax><img src="assets/img/sub/gift.webp" alt="티아포테카 선물 상자와 티백 구성" loading="lazy"></div></div>
  <div class="gift__txt">
    <p class="eyebrow mo">FOR CAFÉ &amp; BUSINESS</p>
    <h2 class="tit-en mo">For Café <em>&amp;</em> Business</h2>
    <h3 class="tit-ko mo">카페와 기업을 위한<br>블렌딩 티 납품</h3>
    <p class="mo">여러 기업과 카페 브랜드의 제품과 티 메뉴를 개발하고 공급해 온 블렌딩으로, 매장의 메뉴와 브랜드에 맞는 차를 만들어 드립니다. 사업자 전용 도매가는 문의 시 안내해 드립니다.</p>
    <ul class="mo">
      <li><small>SUPPLY</small>티백 · 리프티(벌크) 공급</li>
      <li><small>MENU</small>아이스티 등 음료 메뉴 개발</li>
      <li><small>CUSTOM</small>브랜드 맞춤 블렌딩</li>
      <li><small>GIFT</small>기업 선물 · 대량 주문</li>
    </ul>
    <div class="btns mo">
      <a class="pill pill--navy" href="b2b.html">납품 안내 보기</a>
      <a class="pill pill--line dark" href="mailto:soyounlee03@gmail.com">이메일 문의</a>
    </div>
  </div>
</section>
''' + nxt([
    ("about.html", "assets/img/story.webp", "ABOUT", "The Blender", "블렌더 이소연의 이야기"),
    ("class.html", "assets/img/class.webp", "TEA CLASS", "Blend Your Own", "나만의 차를 블렌딩하는 원데이 클래스"),
])

# ------------------------------------------------------------------ TEA CLASS
WEEK = "".join(f'<li class="on"><span>{d}</span><small>14:00</small></li>' if d in "월수금" else f"<li><span>{d}</span></li>" for d in "일월화수목금토")

CLASS = subvis("assets/img/class.webp", "꽃과 찻잎을 직접 섞어 보는 티 블렌딩 클래스", "TEA CLASS · ONE-DAY CLASS", "<em>Blend</em> Your Own", "나만의 차를 블렌딩하는 티 블렌딩 원데이 클래스", "TEA CLASS") + f'''
<section class="season" id="oneday">
  <div class="season__img mo"><img src="assets/img/sub/class_season.webp" alt="티 블렌딩 원데이 클래스 — 겨울에 어울리는 곡물과 허브 블렌딩" width="750" height="750"></div>
  <div class="season__txt">
    <p class="eyebrow mo">ONE-DAY CLASS</p>
    <h2 class="tit-ko mo">나만의 차를 블렌딩하는<br>티 블렌딩 원데이 클래스</h2>
    <p class="mo">찻잎과 꽃, 곡물과 과일의 향을 직접 맡고 골라 나만의 블렌딩 티를 만들어 보는 시간입니다. 대한명인 차블렌딩명인 이소연이 함께합니다.</p>
    <dl class="info mo">
      <div><dt>일정</dt><dd>월·수·금 오후 2시</dd></div>
      <div><dt>장소</dt><dd>청주시 청주역로 661-4, 1층</dd></div>
      <div><dt>정원</dt><dd>회차당 10명</dd></div>
      <div><dt>수강료</dt><dd>60,000원 (예약금 10,000원)</dd></div>
    </dl>
    <ul class="week mo" aria-label="클래스 요일 — 월·수·금 오후 2시">{WEEK}</ul>
    <div class="btns mo">
      <a class="pill pill--navy" href="{SITE}/classtime">일정 보고 예약하기</a>
      <a class="pill pill--line dark" href="{KAKAO}" target="_blank" rel="noopener">카톡으로 문의</a>
    </div>
    <p class="fine mo">신규 회원은 클래스 5,000원 할인 쿠폰을 받을 수 있어요.</p>
  </div>
</section>

<section class="pro" id="pro">
  <div class="pro__in">
    <div class="pro__txt">
      <p class="eyebrow gold mo">TEA CLASS · 신청하기</p>
      <h2 class="tit-en light mo"><em>Tea Blending</em><br>Course</h2>
      <h3 class="tit-ko light mo">티 블렌딩 실무 전문가<br>양성과정 3급</h3>
      <p class="mo">티와 티 블렌딩에 관한 원리를 이해하고 체계적으로 블렌딩을 배울 수 있는 실무 목적의 교육과정입니다.</p>
      <div class="btns mo">
        <a class="pill pill--gold" href="{SITE}/teaclasscontact">신청서 작성하기</a>
        <a class="pill pill--line" href="{KAKAO}" target="_blank" rel="noopener">카톡으로 문의</a>
      </div>
      <p class="fine mo">* 신청서 작성 시 참고사항 — 반드시 신청서 양식에 맞게 작성해 주세요. 그렇지 않을 경우 누락될 수 있으니 참고 부탁드립니다.</p>
    </div>
    <div class="pro__side">
      <p class="pro__h mo" style="margin-top:0">희망시간 · 수업시간은 3시간입니다</p>
      <ul class="pro__times" style="margin-top:18px">
        <li class="mo tilt"><small>오전타임</small><strong>10:30~</strong><span>수업시간 3시간</span><b class="glare"></b></li>
        <li class="mo tilt"><small>오후타임</small><strong>15:00~</strong><span>수업시간 3시간</span><b class="glare"></b></li>
      </ul>
      <p class="pro__h mo">신청서 항목</p>
      <ol class="pro__form">
        <li class="mo"><small>01</small><span>이름</span></li>
        <li class="mo"><small>02</small><span>연락처</span></li>
        <li class="mo"><small>03</small><span>차 교육을 받은 경험이 있으신가요?<em>있으시다면 어떤 교육을 받으셨는지 작성해 주세요.</em></span></li>
        <li class="mo"><small>04</small><span>어떠한 목적으로 이 수업을 희망하시는지 작성해 주세요.</span></li>
        <li class="mo"><small>05</small><span>현재 직업<em>수업시간을 설정하기 위해 참고 목적으로 쓰입니다. · 공무원 / 직장인 / 자영업 / 대학생 / 직업없음</em></span></li>
        <li class="mo"><small>06</small><span>희망시간<em>오전타임(10:30~) / 오후타임(15:00~)</em></span></li>
      </ol>
    </div>
  </div>
</section>

<section class="contact" id="contact">
  <div class="sec-head">
    <p class="eyebrow mo">CONTACT</p>
    <h2 class="tit-en mo"><em>Visit</em> the Studio</h2>
  </div>
  <ul>
    <li class="mo"><small>TEL</small><strong><a href="tel:+82437151541">+82 (0)43-715-1541</a></strong><em>10:30 - 15:30, Sunday Off</em></li>
    <li class="mo"><small>E-MAIL</small><strong><a href="mailto:teaapotheca@naver.com">teaapotheca@naver.com</a></strong><em>카카오톡 채널로도 문의하실 수 있습니다.</em></li>
    <li class="mo"><small>ADDRESS</small><strong>충북 청주시 흥덕구 청주역로 661-4 1F</strong><em><a class="more" href="https://map.naver.com/p/search/%EC%B2%AD%EC%A3%BC%EC%8B%9C%20%EC%B2%AD%EC%A3%BC%EC%97%AD%EB%A1%9C%20661-4" target="_blank" rel="noopener"><span>지도 보기</span><i></i></a></em></li>
  </ul>
</section>
''' + nxt([
    ("shop.html", "assets/img/after.webp", "SHOP", "Signature Blends", "티아포테카 제품 보러 가기"),
    ("about.html", "assets/img/story.webp", "ABOUT", "The Blender", "블렌더 이소연의 이야기"),
])

# ------------------------------------------------------------------ B2B
LIB = [("Sweet Red Bean", "단팥"), ("Golden Mogwa #24", "골든 모과 #24"), ("Spirit of Amazon", "스피릿 오브 아마존"), ("Fruit Delight", "프룻 딜라잇"), ("Sujeonggwa Black Tea", "수정과 블랙티"), ("Signature Earl Grey", "시그니처 얼그레이"), ("Honey Chamomile", "허니 캐모마일"), ("Grain Coffee", "곡물커피"), ("Vital Mint", "바이탈 민트"), ("Purple Breeze", "퍼플 브리즈"), ("Citric Rose Garden", "시트릭 로즈가든"), ("All about Lotus", "올 어바웃 로터스"), ("Jujube Cinnamon", "쥬쥬브 시나몬")]
libgrid = "".join(f'<li class="mo"><div class="ph"><img src="assets/img/lib_{i:02d}.jpg" alt="{ko} 블렌드 원료" loading="lazy"></div><b>{en}</b><span>{ko}</span></li>' for i, (en, ko) in enumerate(LIB, 1))
SVC = [("SUPPLY", "티백 · 리프티(벌크) 공급", "assets/img/library.webp"), ("MENU", "아이스티 등 음료 메뉴 개발", "assets/img/b2b.webp"), ("CUSTOM", "브랜드 맞춤 블렌딩", "assets/img/before.webp"), ("GIFT", "기업 선물 · 대량 주문", "assets/img/sub/gift.webp")]
svc_img = "".join(f'<img src="{im}" alt="" loading="lazy"{" class=\"on\"" if i == 0 else ""}>' for i, (_, _, im) in enumerate(SVC))
svc_li = "".join(f'<li class="mo{" on" if i == 0 else ""}" data-i="{i}" tabindex="0"><small>{i + 1:02d}</small><div><b>{a}</b><strong>{b}</strong></div></li>' for i, (a, b, _) in enumerate(SVC))

B2B = subvis("assets/img/b2b.webp", "카페 바에 놓인 네 가지 아이스티", "B2B · FOR CAFÉ &amp; BUSINESS", "For Café <em>&amp;</em> Business", "카페와 기업을 위한 블렌딩 티 납품", "B2B") + f"""
<section class="trust" aria-label="티아포테카 소개 요약">
  <ul>
    <li class="mo"><small>MASTER</small><strong>대한명인 차블렌딩명인</strong></li>
    <li class="mo"><small>SINCE 2004</small><strong>2004년부터 차 한 길</strong></li>
    <li class="mo"><small>B2B</small><strong>기업·카페 메뉴 개발과 공급</strong></li>
  </ul>
</section>

<section class="story" id="intro">
  <p class="ver" aria-hidden="true">B2B · TEA APOTHECA</p>
  <div class="story__head">
    <p class="eyebrow mo">FOR CAFÉ &amp; BUSINESS</p>
    <h2 class="tit-ko lines mo">
      <span class="ln"><span>카페와 기업을 위한</span></span>
      <span class="ln"><span>블렌딩 티 납품</span></span>
    </h2>
  </div>
  <div class="story__emblem mo"><img src="assets/img/logo.png" alt="" width="120" height="120"><i class="rule"></i></div>
  <div class="story__body">
    <p class="lead mo">여러 기업과 카페 브랜드의 제품과 티 메뉴를 개발하고 공급해 온 블렌딩으로, <br class="pc">매장의 메뉴와 브랜드에 맞는 차를 만들어 드립니다.</p>
    <p class="mo">사업자 전용 도매가는 문의 시 안내해 드립니다.</p>
  </div>
</section>

<section class="svc" id="service">
  <div class="svc__img mo"><div class="clip">{svc_img}</div></div>
  <div class="svc__txt">
    <p class="eyebrow mo">WHAT WE DO</p>
    <h2 class="tit-en mo"><em>Blending</em> for Business</h2>
    <ol class="svc__list">{svc_li}</ol>
  </div>
</section>

<section class="bgrid" id="library">
  <div class="sec-head">
    <p class="eyebrow gold mo">BLEND LIBRARY</p>
    <h2 class="tit-en light mo"><em>Blend</em> Library</h2>
    <h3 class="tit-ko sm light mo">티아포테카 블렌드 라이브러리</h3>
  </div>
  <ul class="bgrid__list">{libgrid}</ul>
  <p class="lib__note mo">카페·기업 납품용 블렌드입니다. 원료와 배합은 메뉴에 맞게 조정해 드립니다.</p>
</section>

<section class="ask" id="ask">
  <div class="ask__in">
    <p class="eyebrow mo">B2B · 비즈니스 문의</p>
    <h2 class="tit-en mo"><em>Let’s</em> Blend Together</h2>
    <p class="mo">사업자 전용 도매가는 문의 시 안내해 드립니다.</p>
    <div class="btns mo">
      <a class="pill pill--navy" href="{SITE}/b2b">납품 문의하기</a>
      <a class="pill pill--line dark" href="mailto:soyounlee03@gmail.com">이메일 문의</a>
      <a class="pill pill--line dark" href="{KAKAO}" target="_blank" rel="noopener">카톡으로 문의</a>
    </div>
    <ul class="ask__cat mo">
      <li><a href="{SITE}/30"><em>tea bag</em><span>로그인 후 확인</span></a></li>
      <li><a href="{SITE}/31"><em>blended tea</em><span>로그인 후 확인</span></a></li>
    </ul>
    <p class="fine mo">비즈니스·제휴 soyounlee03@gmail.com · 043-715-1541</p>
  </div>
</section>
""" + nxt([
    ("shop.html", "assets/img/after.webp", "SHOP", "Signature Blends", "티아포테카 제품 보러 가기"),
    ("about.html", "assets/img/story.webp", "ABOUT", "The Blender", "블렌더 이소연의 이야기"),
])

# ------------------------------------------------------------------ COMMUNITY
IG = [("reel/DgR7v04OwwJ", 1), ("reel/DgGuQ3AOXgj", 2), ("p/Df_rHgbOVg1", 3), ("reel/DfdWvJtuW3Y", 4), ("reel/DfW5mXpOFNZ", 5), ("reel/DeeL24UOdGl", 6), ("reel/DeDXWJcO6KZ", 7), ("reel/Dd5b3-wOQq3", 8)]
ig = "".join(f'<li class="mo"><a href="https://www.instagram.com/{u}/" target="_blank" rel="noopener"><img src="assets/insta/ig_{i}.jpg" alt="티아포테카 인스타그램 게시물" loading="lazy"></a></li>' for u, i in IG)

COMMUNITY = subvis("assets/img/library.webp", "유리병에 담긴 원료가 가득한 블렌딩 선반", "COMMUNITY · TEA APOTHECA", "<em>Community</em>", "Notice · Q&amp;A · 비즈니스 문의", "COMMUNITY") + f"""
<section class="brd" id="boards">
  <p class="ver" aria-hidden="true">COMMUNITY · TEA APOTHECA</p>
  <div class="sec-head">
    <p class="eyebrow mo">COMMUNITY</p>
    <h2 class="tit-en mo"><em>Notice</em> &amp; Q&amp;A</h2>
  </div>
  <ul class="brd__list">
    <li class="mo"><a href="{SITE}/notice"><small>01</small><strong>Notice</strong><p>게시물이 없습니다.</p><span class="go">Notice 보기</span></a></li>
    <li class="mo"><a href="{SITE}/community-QnA"><small>02</small><strong>Q&amp;A</strong><p>로그인이 필요합니다.</p><span class="go">로그인하고 문의하기</span></a></li>
    <li class="mo"><a href="b2b.html"><small>03</small><strong>비즈니스 문의</strong><p>카페와 기업을 위한 블렌딩 티 납품</p><span class="go">B2B 안내 보기</span></a></li>
  </ul>
</section>

<section class="contact" id="contact" style="background:var(--paper)">
  <div class="sec-head">
    <p class="eyebrow mo">CUSTOMER CENTER</p>
    <h2 class="tit-en mo"><em>Customer</em> Center</h2>
    <h3 class="tit-ko sm mo">고객센터</h3>
  </div>
  <ul>
    <li class="mo"><small>TEL</small><strong><a href="tel:043-715-1541">043-715-1541</a></strong><em>평일 10:00–16:00</em></li>
    <li class="mo"><small>E-MAIL</small><strong><a href="mailto:teaapotheca@naver.com">teaapotheca@naver.com</a></strong><em>비즈니스·제휴 soyounlee03@gmail.com</em></li>
    <li class="mo"><small>KAKAO</small><strong>카카오톡 문의</strong><em><a class="more" href="{KAKAO}" target="_blank" rel="noopener"><span>채널로 문의하기</span><i></i></a></em></li>
  </ul>
</section>

<section class="ig">
  <div class="sec-head">
    <p class="eyebrow mo">INSTAGRAM</p>
    <h2 class="tit-en mo"><em>Daily</em> Life</h2>
    <h3 class="tit-ko sm mo">티아포테카의 일상</h3>
    <p class="ig__ids mo"><a href="https://www.instagram.com/teaapotheca" target="_blank" rel="noopener">@teaapotheca</a><a href="https://www.instagram.com/masterteana" target="_blank" rel="noopener">블렌더 @masterteana</a></p>
  </div>
  <ul class="ig__grid">{ig}</ul>
</section>
""" + nxt([
    ("class.html", "assets/img/class.webp", "TEA CLASS", "Blend Your Own", "나만의 차를 블렌딩하는 원데이 클래스"),
    ("shop.html", "assets/img/after.webp", "SHOP", "Signature Blends", "티아포테카 제품 보러 가기"),
])

PAGES = {
    "about.html": ("about", "블렌더 이소연 | 대한명인 차블렌딩명인 · 티아포테카 tea Apotheca", "2004년부터 차 한 길을 걸어온 대한명인 차블렌딩명인 이소연과 티아포테카의 이야기.", "assets/img/sub/hero_about.webp", ABOUT),
    "shop.html": ("shop", "SHOP | 단팥차·골든 모과·리얼 허브 아이스티 - 티아포테카", "특허 로스팅 단팥차, 골든 모과 #24, 리얼 허브 아이스티백 등 티아포테카 제품.", "assets/img/sub/hero_shop.webp", SHOP),
    "b2b.html": ("b2b", "B2B | 카페와 기업을 위한 블렌딩 티 납품 · 티아포테카 tea Apotheca", "티백·리프티 공급, 음료 메뉴 개발, 브랜드 맞춤 블렌딩, 기업 선물까지 티아포테카의 납품 안내.", "assets/img/b2b.webp", B2B),
    "community.html": ("community", "COMMUNITY | Notice · Q&amp;A · 티아포테카 tea Apotheca", "티아포테카 공지와 문의, 고객센터 안내.", "assets/img/library.webp", COMMUNITY),
    "class.html": ("class", "TEA CLASS | 티 블렌딩 원데이 클래스 · 티아포테카 tea Apotheca", "나만의 차를 블렌딩하는 티 블렌딩 원데이 클래스와 티 블렌딩 실무 전문가 양성과정 3급.", "assets/img/class.webp", CLASS),
}
for name, (cur, title, desc, hero, body) in PAGES.items():
    html = head(title, desc, hero) + chrome(cur) + '\n<main id="top">\n' + body + FOOT
    io.open(name, "w", encoding="utf-8", newline="\n").write(html)
    print(name, len(html))
