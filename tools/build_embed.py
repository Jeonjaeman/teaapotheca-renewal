"""아임웹 삽입용 묶음 생성 (embed/).
- embed/ta.css    : css/style.css 를 .ta-root 안으로 가둔 버전 + 아임웹(부트스트랩) 충돌 방지
- embed/main.html : index.html 본문 조각(자체 헤더·푸터·로더 제외, 경로 절대화)
- embed/test.html : 아임웹 기본 스타일을 불러온 흉내 페이지(로컬 점검용)
아임웹 코드 위젯에는 아래 두 줄만 넣습니다.
  <div id="ta-mount" data-page="main"></div>
  <script src="{BASE}embed/loader.js"></script>
실행: 프로젝트 폴더에서  python tools/build_embed.py
"""
import io, os, re

BASE = "https://demo.tengtengsoft.kr/teaapotheca-renewal/"
SITE = "https://teaapotheca.com"
os.makedirs("embed", exist_ok=True)


# ---------------------------------------------------------------- CSS 가두기
def blocks(css):
    """최상위 (selector, body) 목록."""
    out, depth, start, sel = [], 0, 0, None
    i = 0
    while i < len(css):
        c = css[i]
        if c == "{":
            if depth == 0:
                sel = css[start:i].strip(); bstart = i + 1
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                out.append((sel, css[bstart:i])); start = i + 1
        i += 1
    return out


def scope_sel(s):
    s = s.strip()
    if not s:
        return None
    if s.startswith("html") or s.startswith(".lenis"):
        return s
    if s == ":root" or s == "body":
        return ".ta-root"
    if s == "*":
        return ".ta-root,.ta-root *"
    if s.startswith("body"):
        m = re.match(r"(body[^\s]*)\s*(.*)", s)
        head, rest = m.group(1), m.group(2)
        if any(k in head for k in ("is-loading", "promo-off")):
            return None
        return f"{head} .ta-root {rest}".strip() if rest else head
    return ".ta-root " + s


def scope(css):
    out = []
    for sel, body in blocks(css):
        if sel.startswith("@keyframes"):
            out.append(f"{sel}{{{body}}}")
        elif sel.startswith("@"):
            out.append(f"{sel}{{\n{scope(body)}\n}}")
        else:
            sels = [x for x in (scope_sel(p) for p in sel.split(",")) if x]
            if not sels:
                continue
            if sel.strip() == "body":
                body = body.replace("overflow-x:hidden;", "")     # 가로 넘침 숨김은 sticky 를 깨뜨리므로 clip 으로 대체
            out.append(f"{','.join(sels)}{{{body}}}")
    return "\n".join(out)


src = io.open("css/style.css", encoding="utf-8").read()
src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
GUARD = """/* tea Apotheca — 아임웹 삽입용 (자동 생성: tools/build_embed.py) */
.ta-root{position:relative;width:100%;overflow-x:clip;text-align:left}
.ta-root h1,.ta-root h2,.ta-root h3,.ta-root h4,.ta-root p,.ta-root ul,.ta-root ol,.ta-root dl,.ta-root dd,.ta-root figure{margin:0;padding:0}
.ta-root h1,.ta-root h2,.ta-root h3,.ta-root dt,.ta-root strong,.ta-root b{font-weight:inherit}
.ta-root small{font-size:inherit}
.ta-root a,.ta-root a:hover,.ta-root a:focus{color:inherit;text-decoration:none}
.ta-root img{vertical-align:top;border:0}
.ta-root button{appearance:none;-webkit-appearance:none;border-radius:0;line-height:inherit}
.ta-root canvas{display:block}
body.ta-on #doz_header_wrap,body.ta-on #doz_footer_wrap{display:none!important}
body.ta-on .section_wrap:has(#ta-mount){padding:0!important}
#ta-mount:not(.ta-ready){background:#131a2b;min-height:60vh}
#ta-mount:not(.ta-ready)>.ta-root{visibility:hidden;max-height:100vh;overflow:hidden}
.ta-root .subvis.subvis--s{height:min(54svh,540px);min-height:360px}
.ta-root .subvis.subvis--s .subvis__en{font-size:clamp(44px,6.6vw,108px)}
.ta-root .ta-hero2{display:none!important}
.ta-root .ta-sp{height:70px}
@media(max-width:900px){.ta-root .ta-sp{height:62px}}
body.ta-chrome{background:#efe9df}
body.ta-chrome main{padding-bottom:clamp(60px,8vw,120px)}
"""
io.open("embed/ta.css", "w", encoding="utf-8", newline="\n").write(GUARD + scope(src) + "\n.ta-root.ta-root{--promo:0px}\n")

# ---------------------------------------------------------------- 본문 조각 (페이지별)
# 2026-11-29 실제 메뉴 주소로 교체. B2B 안내는 새 공개 페이지(/business), 기존 /29(도매·로그인)는 그대로 둠.
ROUTE = {"index": "/", "about": "/About", "shop": "/teabag", "class": "/teaclass", "b2b": "/business", "community": "/community"}
PAGES = {"main": "index", "about": "about", "shop": "shop", "class": "class", "b2b": "b2b", "community": "community"}
os.makedirs("embed/widget", exist_ok=True)


def part(html, pat):
    m = re.search(pat, html, re.S)
    return m.group(0) if m else ""


def widget(frag, page):
    """아임웹 코드 위젯에 그대로 붙여 넣는 코드: 본문을 직접 담아 검색엔진이 읽을 수 있게 함."""
    body = "\n".join(l.strip() for l in frag.splitlines() if l.strip())
    return f'<div id="ta-mount" data-page="{page}">\n{body}\n</div>\n<script src="{BASE}embed/loader.js"></script>\n'


def localize(frag):
    for k, v in ROUTE.items():                                  # 페이지 간 이동 주소
        frag = re.sub(rf'href="{k}\.html(#[\w-]+)?"', lambda m, v=v: f'href="{v}{m.group(1) or ""}"', frag)
    frag = frag.replace(f'href="{SITE}/', 'href="/')            # 같은 사이트 안에서는 상대 주소
    return frag.replace('src="assets/', f'src="{BASE}assets/')


sizes = []
for name, src_name in PAGES.items():
    html = io.open(f"{src_name}.html", encoding="utf-8").read()
    head_ = part(html, r'<header class="hd">.*?</header>\n')
    mnav = part(html, r'<div class="mnav".*?\n</div>\n')
    film = part(html, r'<div class="film".*?\n</div>\n')
    foot = part(html, r'<footer class="ft">.*?</footer>\n')
    main = re.search(r'<main id="top">(.*?)</main>', html, re.S).group(1)
    frag = f'<div class="ta-root" id="top">\n{head_}{mnav}{film}{main}{foot}</div>\n'
    frag = localize(frag)
    io.open(f"embed/{name}.html", "w", encoding="utf-8", newline="\n").write(frag)
    io.open(f"embed/widget/{name}.txt", "w", encoding="utf-8", newline="\n").write(widget(frag, name))
    sizes.append(f"{name} {len(frag)}")
    if name == "about":
        CHROME_HEAD, CHROME_MNAV, CHROME_FOOT = head_, mnav, foot

# ---------------------------------------------------------------- 기능 페이지용 틀 (신청서·게시판·도매)
# 아임웹 고유 기능(입력폼·달력·게시판·상품 목록)은 그대로 두고, 위에 시안 헤더와 타이틀을, 아래에 시안 푸터를 붙입니다.
CHROME = {
    "teaclasscontact": ("TEA CLASS", "TEA CLASS · 신청하기", "<em>Tea Blending</em> Course", "티 블렌딩 실무 전문가 양성과정 3급 신청하기", "assets/img/class.webp"),
    "classtime": ("TEA CLASS", "TEA CLASS · CLASS TIME", "<em>Class</em> Time", "클래스 일정", "assets/img/class.webp"),
    "notice": ("COMMUNITY", "COMMUNITY", "<em>Notice</em>", "Notice", "assets/img/library.webp"),
    "qna": ("COMMUNITY", "COMMUNITY", "<em>Q</em>&amp;A", "Q&amp;A", "assets/img/library.webp"),
    "inquiry": ("COMMUNITY", "COMMUNITY · B2B", "<em>Business</em> Inquiry", "비즈니스 문의", "assets/img/b2b.webp"),
    "wholesale": ("B2B", "B2B · FOR CAFÉ &amp; BUSINESS", "For Café <em>&amp;</em> Business", "B2B", "assets/img/b2b.webp"),
    "wholesale-teabag": ("B2B", "B2B", "<em>tea</em> bag", "tea bag", "assets/img/b2b.webp"),
    "wholesale-blended": ("B2B", "B2B", "<em>blended</em> tea", "blended tea", "assets/img/b2b.webp"),
}
for key, (cur, eyebrow, en, ko, img) in CHROME.items():
    hd = CHROME_HEAD.replace(' class="cur" aria-current="page"', "")
    hd = hd.replace(f">{cur}</a>", f' class="cur">{cur}</a>', 1)
    hero = (f'<section class="subvis subvis--s">\n<div class="subvis__img"><img src="{img}" alt=""></div>\n<div class="subvis__shade"></div>\n'
            f'<div class="subvis__txt">\n<p class="eyebrow rv"><span>{eyebrow}</span></p>\n<h1 class="subvis__en rv"><span>{en}</span></h1>\n<p class="subvis__ko rv"><span>{ko}</span></p>\n</div>\n</section>\n')
    frag = localize(f'<div class="ta-root" id="top">\n{hd}{CHROME_MNAV}{hero}</div>\n<div class="ta-root ta-foot">\n{CHROME_FOOT}</div>\n')
    io.open(f"embed/widget/chrome-{key}.txt", "w", encoding="utf-8", newline="\n").write(widget(frag, "chrome"))
    sizes.append(f"chrome-{key} {len(frag)}")

# ---------------------------------------------------------------- 공통 코드로 붙이는 틀 (embed/site.js 가 불러옴)
# 위젯을 놓을 수 없는 시스템 페이지(상품 상세·장바구니·로그인)와 SHOP 하위 분류. 본문은 아임웹 그대로.
SITE_CHROME = {
    "chrome-plain": None,                                         # 타이틀 없이 헤더·푸터만
    "chrome-iced": ("SHOP · ICED TEA BAG", "<em>Iced</em> tea bag", "아이스 티백", "assets/img/sub/hero_shop.webp"),
    "chrome-box": ("SHOP · TEA BAG BOX", "<em>tea bag</em> box", "티백 박스", "assets/img/sub/hero_shop.webp"),
    "chrome-gift": ("SHOP · GIFT SET", "<em>Gift</em> Set", "선물 세트", "assets/img/sub/gift.webp"),
}
for key, v in SITE_CHROME.items():
    hd = CHROME_HEAD.replace(' class="cur" aria-current="page"', "").replace(">SHOP</a>", ' class="cur">SHOP</a>', 1)
    if v is None:
        hd = hd.replace('<header class="hd">', '<header class="hd bl" data-solid>', 1)
        hero = '<div class="ta-sp"></div>\n'
    else:
        eyebrow, en, ko, img = v
        hero = (f'<section class="subvis subvis--s">\n<div class="subvis__img"><img src="{img}" alt=""></div>\n<div class="subvis__shade"></div>\n'
                f'<div class="subvis__txt">\n<p class="eyebrow rv"><span>{eyebrow}</span></p>\n<h1 class="subvis__en rv"><span>{en}</span></h1>\n<p class="subvis__ko rv"><span>{ko}</span></p>\n</div>\n</section>\n')
    frag = localize(f'<div class="ta-root" id="top">\n{hd}{CHROME_MNAV}{hero}</div>\n<div class="ta-root ta-foot">\n{CHROME_FOOT}</div>\n')
    io.open(f"embed/{key}.html", "w", encoding="utf-8", newline="\n").write(frag)
    sizes.append(f"{key} {len(frag)}")

# ---------------------------------------------------------------- 로컬 점검용 흉내 페이지
V = "https://vendor-cdn.imweb.me/css/"
test = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>아임웹 삽입 점검</title>
<link rel="stylesheet" href="{V}site/bootstrap.css"><link rel="stylesheet" href="{V}im_component.css"><link rel="stylesheet" href="{V}site/site.css"><link rel="stylesheet" href="{V}site/site2.css"><link rel="stylesheet" href="{V}tailwind.css">
</head><body>
<div id="ta-promo" style="height:39px;background:#1f2533;color:#e8c98e;font:12px sans-serif;display:flex;align-items:center;justify-content:center">기존 혜택 띠 자리 (흉내)</div>
<header id="doz_header_wrap" style="height:70px;background:#fff;display:flex;gap:20px;align-items:center;justify-content:center;font:14px sans-serif">아임웹 기본 헤더 (숨겨져야 함) <a href="javascript:;" onclick="window.__loginOpened=1;/*openLogin*/">Login</a> <a href="/shop_cart">장바구니<sup class="badge _shop_cart_badge_cnt_wrap">3</sup></a></header>
<main><div class="section_wrap"><div class="inside"><div class="widget">
<div id="ta-mount" data-page="main"></div>
<script>var Q=new URLSearchParams(location.search),q=Q.get("page"),M=document.getElementById("ta-mount");if(Q.get("site")){{M.parentNode.innerHTML='<div style="max-width:1100px;margin:0 auto;padding:60px 20px;font:15px sans-serif;background:#fff;min-height:900px">아임웹 본문 자리 (상품 상세·장바구니 흉내)</div>';window.TA_SITE_PAGE=Q.get("site")}}else if(q)M.dataset.page=q;</script>
<script>if(window.TA_SITE_PAGE)document.write('<script src="site.js"><\\/script>');else document.write('<script src="loader.js"><\\/script>');</script>
</div></div></div></main>
<footer id="doz_footer_wrap" style="padding:60px;background:#f3efe6;font:13px sans-serif;text-align:center">아임웹 기본 푸터 자리 (흉내)</footer>
</body></html>
"""
io.open("embed/test.html", "w", encoding="utf-8", newline="\n").write(test)
print("ta.css", os.path.getsize("embed/ta.css"), "|", ", ".join(sizes))
