# 티아포테카 tea Apotheca — 리뉴얼 시안

현 사이트(https://teaapotheca.com, 아임웹)의 **내용은 그대로 두고** 디자인과 구성만 새로 짠 메인 페이지 시안입니다.
레퍼런스는 코르디아 서울드래곤시티(https://cordia.co.kr)입니다.

- 정적 사이트: `index.html` · `about.html` · `shop.html` · `class.html` · `b2b.html` · `community.html` · `css/style.css` · `js/main.js` · `js/leaves.js`
- 서브페이지 다섯 장은 `python tools/build_sub.py`로 만듭니다(공통 머리·꼬리를 한곳에서 관리). 고칠 때는 이 스크립트를 고친 뒤 다시 실행합니다.
- 로컬 실행: `python -m http.server 4173` 후 http://localhost:4173

## 1. 현 사이트 분석 (2026-11-28 수집)

| 항목 | 내용 |
|---|---|
| 플랫폼 | 아임웹 쇼핑몰 (회원·장바구니·결제·게시판 포함) |
| 색 | 네이비 `#1f2533` · 골드 `#e8c98e` · 아이보리 `#f3efe6` |
| 글꼴 | Libre Baskerville + 나눔스퀘어 |
| 메뉴 | HOME · ABOUT · SHOP(Iced tea bag / tea bag box / Gift Set) · TEA CLASS(신청하기 / Class Time) · COMMUNITY(Notice / Q&A) · B2B |
| 메인 영상 | 유튜브 3편 — 가로 `NLeZOdhKeMc`(달빛 아래, 잎을 문 호랑이), 세로 무음 `Gn0VkexIFtw`, 단팥차 `zYRbbfXxmgQ` |
| 메인 구성 | 히어로 영상 → 신뢰 띠 3칸 → OUR STORY → 대표 블렌드 4종 → 원데이 클래스 → B2B → 블렌드 라이브러리 13종 → 인스타그램 → 푸터 |

수집 원본은 `_research/pages/*.json`(15개 페이지 본문·이미지·링크)에 있습니다.

## 2. 레퍼런스(cordia.co.kr) 분석

| 항목 | 확인한 내용 |
|---|---|
| 기반 | 그누보드 + jQuery 1.12, GSAP 3.12.5 + ScrollTrigger, Locomotive Scroll, Swiper, Vimeo Player |
| 스크롤 | Locomotive `lerp 0.03`(모바일 0.1)의 아주 느린 관성 스크롤, ScrollTrigger는 scrollerProxy로 연결 |
| 히어로 | Vimeo 배경 영상(무음·반복) 전체 화면, 재생 시작 시 `body.open`으로 문구 등장, TEASER FILM 팝업 |
| 등장 모션 | `.mo[data-trigger]` 요소가 화면 0.8 지점에 오면 `active` — 줄 단위 마스크, 실선이 그어지는 연출 |
| 타이포 | 영문 세리프(이탤릭 혼용) 대제목 + 명조 한글 제목 + Pretendard 본문, 제목 다수를 SVG로 처리 |
| 레이아웃 | 가운데 로고 + 좌우 메뉴 + 실선 헤더, 세로쓰기 라벨, 전폭 CG 위 목록, 비교 슬라이더, 2단 정보, 큰 로고 푸터 |
| 색 | 따뜻한 베이지 바탕 + 검정 실선 |
| three.js · 프레임 스크롤 | **쓰지 않습니다.** 캔버스 0개, WebGL 없음 — 입체감은 CG 이미지와 느린 스크롤에서 나옵니다 |

## 3. 시안 구성

| # | 섹션 | 내용(기존 문구 유지) | 연출 |
|---|---|---|---|
| 1 | 히어로 | 옛것에 현재를 블렌딩하다 | **고객 제작 영상 유지** — 가로 화면은 가로 영상, 세로 화면은 세로 영상. BRAND FILM 팝업(소리 포함) |
| 2 | 신뢰 띠 | MASTER / SINCE 2004 / B2B | 순차 등장 |
| 3 | OUR STORY | 한 잔의 차가 하루의 쉼표가 되도록 | 줄 마스크, 실선 드로잉 |
| 4 | 전폭 이미지 | 익숙한 재료 문구 | 패럴랙스 |
| 5 | 블렌더 | ABOUT 페이지 인사말, 대한명인 정보 | 실제 인물 사진 클립 등장 |
| 6 | TEAOLOGY | 손끝에서 완성되는 블렌딩 | **스크롤 프레임 시퀀스**(121프레임 캔버스) |
| 7 | SIGNATURE BLENDS | 대표 4종·가격·상세 링크 | 3D 틸트 + 반사광 |
| 8 | Danpatt | 특허 로스팅 단팥차 | 전폭 이미지, DANPATT FILM 팝업 |
| 9 | Golden Mogwa #24 | 제품 설명 | 원료 ↔ 우림 **비교 슬라이더** |
| 10 | BLEND LIBRARY | 13종 이름 | **three.js 찻잎**, 이름에 올리면 원료 사진, 드래그 레일 |
| 11 | ONE-DAY CLASS | 일정·장소·정원·수강료 | 2단, 정보 표 |
| 12 | B2B | 납품 안내, 4개 항목 | 유리 카드 틸트 |
| 13 | 인스타그램 · 푸터 | 계정, 사업자 정보 | — |

### 서브페이지

| 페이지 | 내용(기존 문구 유지) | 연출 |
|---|---|---|
| `about.html` | ABOUT 인사말 전문, 대한명인 정보, Teaology | 고정 인물 사진 + 연도 숫자(2004·2018), 패럴랙스 전폭 이미지, 흐르는 블렌드 이름 띠 |
| `shop.html` | 대표 4종·가격, 분류(tea bag box / Iced tea bag / Gift Set), 블렌드 8종 설명, 납품 안내 | 분류 필터, 3D 틸트, 화면 고정 가로 스크롤(모바일은 스와이프) |
| `class.html` | 원데이 클래스 일정·장소·정원·수강료, 실무 전문가 양성과정 3급 안내·신청서 항목, 연락처 | 요일 표, 고정 제목 + 흐르는 항목, 시간 카드 틸트 |
| `b2b.html` | 납품 안내 문구, 4개 항목, 블렌드 라이브러리 13종 | 항목에 올리면 사진 전환, 원형 원료 사진 |
| `community.html` | Notice · Q&A · 비즈니스 문의 안내, 고객센터, 인스타그램 | 채워지는 카드 hover |

현 사이트의 B2B 도매 페이지와 Q&A는 로그인해야 열리고 Notice에는 게시물이 없어, 두 페이지는 공개된 문구만으로 구성했습니다.

상세·결제, 클래스 예약 달력, 과정 신청서 작성, 로그인·게시판은 현 사이트(teaapotheca.com) 주소로 연결됩니다.

## 4. 이미지·영상 출처

| 파일 | 출처 |
|---|---|
| `assets/img/p_*.jpg`, `lib_*.jpg`, `blender.jpg`, `logo.png`, `hero_poster.jpg`, `assets/insta/*` | 현 사이트·인스타그램의 기존 자료 |
| `assets/img/story·library·before·after·class·b2b·roast.webp` | sunra(nano-banana-pro, 2K) 생성 |
| `assets/seq/f_001~121.webp` | sunra(seedance-2.0, 1080p 6초) 영상에서 추출 |
| `assets/img/sub/*` | 현 사이트의 기존 자료(블렌드 원료 8종, 분류 배너, ABOUT 사진, 클래스 안내 이미지) |
| 히어로·필름 영상 | 고객 유튜브 영상 임베드 |

sunra 생성물은 분위기용 연출 컷이며, 제품 사진은 모두 기존 실물 사진입니다.

## 5. 아임웹 적용 (2026-11-29 실제 반영)

리뉴얼을 실제 사이트에 반영하고, 기존 페이지는 숨김 페이지(OLD)로 보관했습니다.

| 메뉴 | 주소 | 내용 |
|---|---|---|
| HOME | `/` | 리뉴얼 메인 |
| ABOUT | `/About` | 리뉴얼 ABOUT |
| SHOP | `/teabag` | 리뉴얼 SHOP |
| TEA CLASS 안내 | `/teaclass` | 리뉴얼 클래스 안내 → 신청하기(`/teaclasscontact`) · Class Time(`/classtime`) |
| COMMUNITY 안내 | `/community` | 리뉴얼 커뮤니티 안내 → Notice(`/notice`) · Q&A(`/community-QnA`) · 비즈니스 문의(`/b2b`) |
| B2B 안내 | `/business` | 리뉴얼 납품 안내 → 도매(`/29` `/30` `/31`, 로그인 필요) |
| 보관 | `/old-home` `/old-about` `/old-shop` | 기존 페이지 원본 (메뉴 숨김 · 검색 차단) |

- **본문은 아임웹 코드 위젯에 직접 들어 있습니다**(검색엔진이 읽을 수 있음). 붙여 넣을 코드는 `embed/widget/<페이지>.txt`. 문구를 고치면 `python tools/build_sub.py && python tools/build_embed.py` 후 해당 txt를 위젯에 다시 붙여 넣고 게시합니다.
- 스타일·스크립트·이미지는 `demo.tengtengsoft.kr/teaapotheca-renewal/`에서 불러옵니다. 디자인·동작 수정은 푸시만으로 반영됩니다.
- 신청서·달력·게시판·도매 페이지는 아임웹 기능을 그대로 두고, 맨 아래 코드 위젯(`embed/widget/chrome-*.txt`)이 시안 헤더·타이틀·푸터를 붙입니다.
- 아임웹 기본 헤더·푸터는 코드 위젯이 있는 페이지에서만 숨깁니다. 상품 상세·장바구니·로그인·SHOP 하위 분류 페이지는 기존 모양 그대로입니다.
- 원복: 디자인 모드 메뉴 목록에서 HOME→임의 이름, OLD HOME→`HOME`/`index`(숨김 해제)로 되돌리고 게시합니다. ABOUT·SHOP도 같은 방식입니다.
- 페이지 주소 표는 `tools/build_embed.py`의 `ROUTE`입니다.

### 공통 틀 — 위젯을 놓을 수 없는 페이지 (2026-11-29 추가)
상품 상세(`/shop_view`, `/26/?idx=…`), 장바구니(`/shop_cart`), 로그인(`/login`), SHOP 하위 분류(`/26`, `/teabagbox`, `/md`)는 `embed/site.js`가 리뉴얼 헤더·푸터를 붙입니다. 본문(상품 정보·옵션·구매 버튼)은 아임웹 그대로입니다.
- 넣은 곳: 아임웹 관리자 > 설정 > SEO > 고급 설정 > **Header Code** 맨 끝 두 줄(주석 + `<script async src=".../embed/site.js">`). 디자인 모드 게시와 무관하게 저장 즉시 반영됩니다.
- 대상 주소는 `embed/site.js`의 정규식 한 줄로 정합니다. 회원가입(`/site_join…`)·마이페이지(`/shop_mypage`)도 포함합니다. 결제 단계(`/shop_payment…`)는 일부러 넣지 않았습니다. 새 주소를 넣을 때는 `TRY`에 먼저 넣어 내 브라우저에서만 확인한 뒤 `ON`으로 옮깁니다.
- 로그인한 회원에게는 LOGIN 자리에 MY PAGE가 나오고, 로그아웃은 모바일 메뉴와 푸터 약관 줄에 있습니다. **마이페이지와 로그인 상태 화면은 실제 회원 계정으로 확인하지 못했습니다.**
- 끄기: `embed/site.js`의 `LIVE`를 `false`로 바꿔 올리면 됩니다(10분 안쪽 반영). 완전히 빼려면 Header Code의 두 줄을 지웁니다.
- 내 브라우저에서만 켜고 끄기: 콘솔에서 `localStorage.ta_site="1"` / `"0"`, 지우면 기본값.
- 틀을 7초 안에 못 불러오면 기존 헤더·푸터가 다시 나옵니다.
- 수정 전 Header/Footer Code 원본은 `_research/imweb_seo_code_backup_20261129.json`(커밋하지 않음)에 있습니다.
