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
"""
io.open("embed/ta.css", "w", encoding="utf-8", newline="\n").write(GUARD + scope(src) + "\n.ta-root.ta-root{--promo:0px}\n")

# ---------------------------------------------------------------- 본문 조각
html = io.open("index.html", encoding="utf-8").read()
film = re.search(r'<div class="film".*?\n</div>\n', html, re.S).group(0)
head_ = re.search(r'<header class="hd">.*?</header>\n', html, re.S).group(0)
mnav = re.search(r'<div class="mnav".*?\n</div>\n', html, re.S).group(0)
foot = re.search(r'<footer class="ft">.*?</footer>\n', html, re.S).group(0)
main = re.search(r'<main id="top">(.*?)</main>', html, re.S).group(1)
frag = f'<div class="ta-root" id="top">\n{head_}{mnav}{film}{main}{foot}</div>\n'
LINKS = {"about.html": "/About", "shop.html": "/teabag", "class.html#pro": "/teaclasscontact", "class.html": "/teaclass", "b2b.html": "/29", "community.html": "/community", "index.html": "/"}
for k, v in LINKS.items():
    frag = frag.replace(f'href="{k}"', f'href="{v}"')
frag = frag.replace(f'href="{SITE}/', 'href="/')            # 같은 사이트 안에서는 상대 주소
frag = frag.replace('src="assets/', f'src="{BASE}assets/')
io.open("embed/main.html", "w", encoding="utf-8", newline="\n").write(frag)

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
<script src="loader.js"></script>
</div></div></div></main>
<footer id="doz_footer_wrap" style="padding:60px;background:#f3efe6;font:13px sans-serif;text-align:center">아임웹 기본 푸터 자리 (흉내)</footer>
</body></html>
"""
io.open("embed/test.html", "w", encoding="utf-8", newline="\n").write(test)
print("ta.css", os.path.getsize("embed/ta.css"), "main.html", os.path.getsize("embed/main.html"))
