# Advance Checkup — Service Website v2 · Build Report

**Built:** 2026-12-31 · **Replaces:** the single-page v1 (`mail-in-service-page/index.html`)
**Target:** GitHub Pages repo `borghi-bh/advance-checkup` at https://advance-checkup.com — upload this folder's contents as-is (root = repo root). `CNAME` is included.
**Status:** Files only — NOT deployed (per instructions).

## Page inventory (20 pages + 404)

| EN | AR mirror | Content |
|---|---|---|
| `/` | `/ar/` | Home — hero (real Bosch SRS module photo from his own job video), trust strip, 4 service cards, 5-step summary, honest reviews placeholder (no invented testimonials), FAQ teaser, CTA |
| `/srs-airbag-module-reset/` | ✔ | Full service detail, includes/excludes, $54/$69, zone table, pyro warning |
| `/ecu-cloning/` | ✔ | Clone $99, VIN $84, recovery $159–219, bench fee $25, immo/key from $99 |
| `/online-file-services/` | ✔ | $25 / $49 / $39 / $15-credited, 5-step file flow, 30-day file-deletion policy |
| `/tuning-file-service/` | ✔ | Full menu + working calculator (see QA), deletes disclaimer + mandatory confirmation, human-tuner positioning |
| `/how-it-works/` | ✔ | Payment-first 5 steps, bench timelines by region, packing + never-ship list |
| `/pricing/` | ✔ | Consolidated: mail-in + file services + tuning + return-shipping zones |
| `/faq/` | ✔ | 12 questions each, FAQPage JSON-LD |
| `/about/` | ✔ | Positioning only — no invented history/stats, no street address |
| `/contact/` | ✔ | Google Form CTA, email, WhatsApp +973 3645 5224, hours Sat–Thu 09:00–21:00 GMT+3 |
| `404.html` | — | Brand-styled, links home EN/AR |

Every CTA points to the working request channel: **https://forms.gle/4334N8q6N2Crk7H18**. No street address appears anywhere (verified by pattern scan — the only "Road" hit is "off public roads" in the deletes disclaimer).

## Sources of truth used
- Prices/zones: `mail-in-costing.md` §4 (approved 2026-12-30) — SRS $54, MCU $69, clone $99, VIN $84, recovery $159–219, bench $25; zones 1-unit/2-unit: Bahrain $10/$16, GCC $20/$28, ME $36/$58, Europe $48/$75, USA $62/$95.
- Copy: v1 page's verified EN + AR copy, restructured per `service-website-launch-plan.md` §2 (titles/metas/target terms adopted from the plan).
- Calculator: data attributes + logic copied from v1's verified calculator (identical 31-input data set in both languages, incl. ECO $59, OPF $55/$30, NOx $39/$20, Hardcut $49/$29, TCU single $35, etc.). Adaptation: the send button validates (deletes confirmation + immo use-case) then opens the Google Form — v1 posted to FormSubmit.
- Photos: his real work only — SRS module frame extracted from `source_airbag_2026-11-07.mp4`, bench frames from his reels (ECU board, SRS module, Isuzu job), his real logo badge. OG image = the v2 listing composite. All converted to WebP (total site ≈ 1.1 MB).

## QA performed (all headless-Chromium rendered, HTTP-served)
1. **HTML structure** — parser check on all 21 files: no unclosed/stray tags. 21 unique titles.
2. **Internal links** — all 28 internal href/src targets resolve to files in the folder.
3. **Horizontal overflow (no-clipping rule)** — scrollWidth vs innerWidth measured on 16–21 pages at 360 / 390 / 768 / 1024 / 1280 / 1440 px: **zero overflow everywhere** after fixes. Three real defects were found by screenshot/probe and fixed at the root:
   - Desktop header (10-item nav + CTA) overflowed even 1440 px → full-width header, compact nav, CTA button hidden ≤1500 px, hamburger breakpoint raised to 1240 px.
   - Mobile header: letter-spaced brand subtitle forced a 357 px brand block → subtitle hidden ≤640 px, smaller brand/lang controls.
   - ECU page price table inside a grid cell + long email button on Contact → `min-width:0` on grid children, `overflow-wrap` on mailto/footer links.
4. **Calculator** — the shipped `main.js` executed in Node against the real generated forms: 13/13 scenarios correct in EN and AR (incl. bundle inclusion $99, stage-price switching, Stage-3 "from $199", TCU $49-with-stage). EN/AR numeric data sets identical; every $-figure set matches across all 10 EN/AR page pairs.
5. **SEO pack** — canonical + hreflang (en/ar/x-default) on every page; unique title/meta per the plan; OG/Twitter cards; `sitemap.xml` valid XML with 20 URLs + hreflang alternates; `robots.txt` references it; 12 JSON-LD blocks all parse (Organization, Service+Offer ×4 per language set, FAQPage ×2). No LocalBusiness, no fake ratings/reviews.
6. **Visual** — screenshots inspected: EN home (1440), AR home (390, RTL), tuning (390), SRS (1280), pricing (1440): premium black/gold, real photography, no clipped or overlapping elements.

## Known minor notes
- On the AR mobile home at the very top scroll position, the fixed WhatsApp button can sit over the hero photo's caption badge — it scrolls away with the page (standard floating-button pattern).
- At exactly 1280 px the header brand subtitle wraps to two lines (fits, nothing clipped).
- `build.py` is the generator that produced every HTML file (shared header/footer/components) — keep it with the site so future edits regenerate all pages consistently; it is harmless if uploaded (GitHub Pages serves it as a static file).

## Not verified / not done (by instruction or scope)
- Not deployed; live-domain checks (HTTPS cert, Search Console submission, indexing requests) happen at deployment.
- Real-phone pass still recommended after deployment (standing rule) — headless Chromium at real device widths was used here.
- Reviews section is an honest placeholder until real verified-order reviews exist.

---

# v2.1 — Toyota & Lexus file library, site search, PayPal wiring (2026-12-31)

Orders folded in: Yousef 06:32 (Toyota section + search + index-every-page), 06:34 (sectioned software catalog), 06:35 (PayPal wiring), 06:37 (own-site store, Gumroad rejected), 06:44 (non-refundable digital-file policy), plus the competitor naming pattern ("Calibration File: <partNumber>") and the og:image fix found during the v2 live-deploy QA. **All existing URLs unchanged.** Rebuild: `python3 build.py` → "Search index: 109 entries · Catalog: 12 products · Built 24 pages".

## What changed

### 1 · Toyota & Lexus file library — NEW pages `/toyota-files/` + `/ar/toyota-files/`
- Framed honestly as **coverage**: "files available for these models/ECUs — confirm your exact file by part number / ECU label photo". No invented counts, stock claims, or testimonials.
- **Sectioned catalog** (brand sections at top level — Toyota & Lexus live, structure supports more brands without redesign; category sections inside, with an anchor pill nav): **Original (Stock)** / **Tuning** (Stage 1/2/3, TCU) / **Solutions** (DPF, EGR, AdBlue, DTC off, Vmax — with the standing off-road/motorsport/export-only disclaimer + mandatory confirmation) / **Immobilizer**. The same category names now head the file-services and tuning pages (lib-nav strip) for one consistent language, EN + AR.
- Coverage grid: 15 models (Land Cruiser 300/200, Prado, Hilux, Fortuner, Camry, Corolla, RAV4, Tacoma, Tundra, Lexus LX/LX600, GX, ES, IS, RX) with engines 1GD/2GD/1KD/2KD-FTV, 1GR-FE, 2GR-FKS/FXS, 2TR-FE, 1NR/2ZR, 1VD-FTV, V35A-FTS, F33A-FTV; Denso-focused; per-model "Request this file" CTA → Google Form. Service JSON-LD on the page.

### 2 · Own-site store (PayPal + expiring download links)
- Product cards are driven by **one catalog data structure** (`TOYOTA_PRODUCTS` in build.py → emitted as `assets/js/catalog.js`, `window.AC_CATALOG`: id, brand, model, engine, ecu, partNumber, type, price) which also feeds the search index — adding real inventory later is data entry, not redesign.
- **Naming pattern:** a product's title is **"Calibration File: <partNumber>"** / «ملف معايرة: <رقم>» with model/engine/ECU as supporting specs; the part number is a primary search key (bare number, with or without the dash, hits the product via squash matching). Seed entries are **clearly-marked coverage entries with `partNumber: null`** — no part numbers were invented; their titles render "Calibration File — <Model> · <Engine>" and the spec row reads "Part number: confirmed from your ECU label". The moment a real part number is entered, the title switches to the full pattern automatically. Display price $49 = the standard original-file service price (pending his real inventory/pricing).
- "Buy & Download" buttons are designed for the PayPal Checkout flow (states: default → processing → success→download, verified in QA). **Until the backend + PayPal app exist, buttons link to the request form with the product pre-referenced in the card copy — no fake checkout.** One wiring point: `AC_PAYPAL_CLIENT_ID = "PAYPAL_CLIENT_ID_PLACEHOLDER"` at the top of `assets/js/main.js` — live checkout is a one-line change later.
- **"How buying works" strip** (EN+AR): Pay with PayPal → delivery (in-stock files = instant automatic download; order-sourced files = secure link within a few working hours, same working day; links valid 48 hours, limited downloads) → if the file doesn't match, send your read — we verify and replace/repair the file.
- **Non-refundable policy** («نزّل الملف لا يمكن الاسترجاع») in all three required places: (1) every product card — "Instant download — digital files are non-refundable after download." / «تنزيل فوري — الملفات الرقمية لا تُسترجع بعد التنزيل.»; (2) FAQ Q&A #13 (EN+AR, also in FAQPage JSON-LD): non-refundable once downloaded; wrong/corrupt → verified against the buyer's read → replacement/repair, not a refund; (3) Pricing pages — "Digital files — delivery & refunds" note box (EN+AR).

### 3 · Site-wide search
- Search box in the header of **every page** (EN+AR) with a live dropdown (≤8 results + "Request it" fallback to the form), plus dedicated results pages `/search/` + `/ar/search/` (noindex, deliberately NOT in the sitemap).
- Powered by generated `assets/js/search-index.js` — **109 entries**: all pages/services, mail-in + file services, every tuning option (sectioned Solutions/Immobilizer/Tuning), Toyota categories, 15 models, 13 engine codes, a Denso/part-number entry (89661 / 89663 families), the 12 store products, and all 13 FAQ pairs. Every entry is tagged with its section (shown in results) and carries EN+AR titles.
- Matching normalizes case, Arabic diacritics, إ/أ/آ→ا, ة→ه, ى→ي, Arabic-Indic/Eastern digits → Latin, and does dash-less squash matching for part numbers/engine codes.

### 4 · PayPal wiring (standard payment links, business = yousef93715@hotmail.com, USD)
Every button's amount QA'd against `mail-in-costing.md` §4 (approved price list):

| Where | Item | Amount |
|---|---|---|
| File services | SRS file reset | $25.00 |
| File services | ECU file clone | $49.00 |
| File services | Immo-off / virgin file | $39.00 |
| File services | File diagnosis (credited toward repair) | $15.00 |
| Mail-in SRS | SRS module reset (standard) | $54.00 |
| Mail-in SRS | SRS module reset (MCU) | $69.00 |
| Mail-in ECU | ECU cloning | $99.00 |
| Mail-in ECU | VIN change / virgin | $84.00 |
| Tuning calculator | Computed total + item-name summary of the selection | dynamic |

- File-service buttons use `no_shipping=1`; mail-in buttons carry confirm-first copy ("message us first to confirm support — then pay here") and pay the **service price only** — the zone return-shipping charge is confirmed in writing, per the approved model.
- The tuning calculator's Pay button runs the **same shared `validate()`** as the send flow first (deletes confirmation checkbox + immo use-case field) — QA-verified: blocked with the validation alert and no URL opened until the confirmation is ticked; then opens PayPal with the computed total (verified live: DPF-only selection → `amount=45.00`, correct business/currency/item name).
- Buttons are native to the design system (`.btn-pp`), EN "Pay with PayPal" / AR «ادفع بـPayPal».
- **Note (as instructed):** PayPal standard links carry the amount in the URL (buyer-visible). Acceptable for fixed-price services; the checkout itself still happens on PayPal.

### 5 · Nav, sitemap, indexing readiness
- Nav + footer of all pages gain "Toyota Files / ملفات تويوتا" (EN+AR); sitemap now **22 URLs** (the 2 Toyota pages added at priority 0.9; search pages excluded as noindex utility pages). New pages carry canonicals + hreflang (en/ar/x-default) like all others. Every page remains indexable — no noindex anywhere except the two search utility pages.
- **og:image finding:** the generator source was already correct (`{BASE}/assets/img/og-image.jpg`); the malformed `…/assets/img-og-image.jpg` existed **only in the live-deployed copy** of the root index.html (a "/" dropped during the browser file upload). The v2.1 rebuild regenerates every page correctly, so the patch deploy restores it. Audit of the rebuilt output: **40/40 og:image + twitter:image URLs correct** across all 24 pages (a `twitter:image` meta was also added in `page()` — v2 had none). The patch deploy must include the root `index.html`.

## QA — 105 PASS / 0 FAIL (Playwright, local HTTP server)
- All 24 pages return 200; every internal href/src target resolves (incl. the 4 new pages + 2 new JS assets).
- Zero horizontal overflow at 360/768/1440 on all new/changed key pages (Toyota EN/AR, Search EN/AR, Home EN/AR, Tuning, File services, SRS, ECU).
- Search test set — EN: "hilux", "1gd", "dpf", "srs", "camry", "89661", "89663-0CR00", "896630cr00" (dash-less), "calibration" all return correct results; AR: «هايلكس», «كامري», «تويوتا» return Arabic-titled results; a nonsense query shows the "Request it" form fallback; header dropdown works.
- Calculator: 13/13 EN scenarios (incl. diesel bundle $99, TCU $49-with-stage, Stage-3 "from $199") + AR spot checks — unchanged from v2.
- PayPal: every fixed amount above verified in the built HTML/JS against costing §4; tune-pay validation + URL construction verified live (see §4).
- Buy buttons: default → processing state flow verified; `AC_PAYPAL_CLIENT_ID` placeholder present; catalog.js serves with 12 products.
- EN/AR parity: prices/content unchanged outside the additions; FAQ now 13 pairs in both languages.
- One QA-harness note: an intermittent `alert(null)` in automated runs was traced (stack inspection) to Playwright's own `UtilityScript.evaluate`, not page code; with native dialogs exactly one dialog fires — the correct validation message. Not a site defect.

## Files
Full patch list for the second deploy round: see **CHANGED-FILES.md** (diffed against a pre-v2.1 snapshot of the deployed v2 tree).

## Perf fix — listing pagination + card thumbnails (2026-12-31, owner red line)

- **Problem (measured):** /store/ = 1,656,000 B and /toyota-files/ = 1,687,071 B of HTML
  (AR: 1,731,246 / 1,764,625 B) — all 361 stock cards rendered on one page.
- **Fix:** static pagination in build.py. Page 1 stays on the listing page itself
  (38 cards on /store/, 29 on /toyota-files/); further pages are full static pages at
  /store/page/N/ and /toyota-files/page/N/ (EN+AR), linked in sequence with a pill nav
  and rel=prev/next. Every card remains crawlable HTML; product pages unchanged.
  Card photos now use 640w thumbnails (assets/img/thumbs/, made by make_thumbs.py,
  3,201 KB -> 774 KB across 24 photos) with width/height attributes; product pages
  keep the full-size photos.
- **After (local build):** /store/ 232,754 B · /ar/store/ 245,034 B ·
  /toyota-files/ 224,291 B · /ar/toyota-files/ 237,126 B — all under the ~250 KB
  budget. Sitemap 830 -> 872 URLs (pagination pages added; nothing dropped).
- **Standing gate:** run `python3 measure.py` after every build and
  `python3 measure.py --live --log` after every deploy; history in perf-history.md.
  A listing page over ~250 KB initial HTML is a defect, not a cosmetic issue.

## 2027-01-01 — Toyota Files classified categories (owner's order)

- /toyota-files/ is now a category index (21 model tiles with counts) and every model has its own page(s) under /toyota-files/<model>/ carrying the SAME rich direct-buy cards as /store/ (_stock_card: photo, part-number title, $23 price, PayPal buy mount, Add to Cart). Before: the rich cards were buried under ~110 KB of editorial + request-style coverage cards, in one flat unclassified run (13 pages, mixed models).
- Classification is by model (Camry 71, RAV4 44, Tundra 39, Corolla 33, 86 33, Sequoia 32, Land Cruiser 30, Highlander 15, Prado 13, Avalon 10, FJ Cruiser 7, Tacoma 6, Hilux 6, Yaris 4, Prius 3, Hiace 3, Fortuner 2, Lexus GS 2, Lexus IS 2, C-HR 1, Other/by part number 5 = 361). Engine-level grouping is NOT supported by the data (engine field empty for 353/361) — engine still shows per card where known.
- Category pages paginate at 24/page; largest page (Camry) = 154 KB EN / 161 KB AR — all under the ~250 KB red-line budget. /toyota-files/ itself dropped 224 KB → 64 KB (EN).
- Retired flat /toyota-files/page/2..13/ (EN+AR) are now noindex meta-refresh stubs to the index (kept working, out of the sitemap). Sitemap 872 → 906 URLs; every product keeps its own page and is linked from its category page (361/361 verified). Product pages now link back to their model's category.
- Regression: homepage, /store/ (+pagination), search, FAQ, account, all JS/CSS byte-identical to the 2026-12-31 deploy. Headless: 14/14 checks PASS, zero site JS errors (incl. Add-to-Cart + request modal from a category page).
- measure.py now gates /toyota-files/camry/ (+page/2, AR) instead of the retired flat page 2.

## 2027-01-01 — Header + hero redesign (owner's orders 09:02 + refinement 09:04)

- **Bigger logo:** header logo 72px → **116px** desktop, 88px ≤1240px, 64px ≤640px
  (brand name 1.32rem, sub-line visible at every width; logo.png is 450×450, no upscaling).
- **Hero duo (EN+AR homepages):** the single portrait photo is replaced by two real
  photos side by side — `hero-car.webp` (modern luxury sedan, Pexels, free license)
  and `ecu-board.webp` (the owner's OWN photo of an open ECU in boot mode, board
  exposed), with the «real bench work» badge on the bench photo.
- **Theme evolution (CSS only, black/gold kept):** gradient-gold headline span,
  richer layered hero backdrop, glassy ghost buttons, card/button lift + gold glow
  shadows, eyebrow rule line, focus glow rings, deeper header shadow + stronger blur.
- **Compact header controls:** «More languages» text button → globe icon + language
  code (menu itself unchanged, all 8 languages); «My Account» → person icon button;
  «Cart» → basket icon button with the count badge as a corner pill (same
  data-ac-* hooks; account.js now reflects sign-in state via title/aria-label +
  a gold dot instead of replacing the link text).
- **Section tiles (refined spec):** directly under the hero, a clean 4-tile row —
  Toyota Files · Stock ECU Files (→ /store/) · Software (→ /store/#files) · «More».
  The More tile opens an expandable panel with every remaining nav section
  (11 links EN/AR), one extra tap, nothing removed. In the extra languages the
  Stock/Software tiles link to the English store (the store exists in EN/AR only,
  same as the header behaviour there). Tiles also render on extra-language homepages.
- **Defect found + fixed during QA:** with the compact language button, the language
  popover slid off the left edge at 390px (left = −88px). At ≤1240px the popover now
  anchors to the header itself (verified on-screen at 390/1024/1920, EN+AR).
- **Gates:** measure.py — / 38,062 → 46,134 B (tiles + panel markup); /store/
  232,754 → 233,414 B; /toyota-files/ 63,602 → 64,262 B; every listing page still
  under the ~250 KB budget; sitemap unchanged at 906 URLs; search index 501 entries,
  catalog 373 products (unchanged). Headless Playwright: **30/30 PASS** (390×844 +
  1920 EN, 390 AR RTL, store add-to-cart → badge → drawer flow, More-panel
  click-through to SRS (EN) and ECU Cloning (AR), request modal, language menu),
  zero errors from site JS. NOT deployed — deploy ZIP handed to the parent agent.

## 2027-01-01 — Site-map strip moved under the header + expanded (owner's orders 09:19 + 09:20)

- **Position:** the homepage tiles block now renders FIRST in the body — directly
  under the site header, above the hero — on the EN and AR homepages and the 6
  extra-language homepages (in `core_page` the tiles are emitted before the
  page-hero). Rest of the page order unchanged (hero → trust strip → sections).
- **Expanded strip (09:20 refinement):** the strip is now a visual site map of
  the top-demand destinations, in demand order — Toyota Files · Stock ECU
  Files · Software · SRS Reset · Tuning Files · ECU Unlock · ECU Cloning ·
  Home — plus «More». The tiles were redesigned from photo cards to uniform
  compact icon tiles so all 9 fit tastefully: desktop = a single row of 9;
  ≤1023px = 3 per row; ≤640px = 2 per row × 4 rows, with the Home tile folded
  into the More panel on small screens only (mobile-only panel link; the logo
  still links home, and the panel Home link is hidden above 640px).
- **More panel** now holds exactly the non-tile sections: File Services · Our
  Work · How It Works · Pricing · FAQ · About · Contact (About drops out in
  the extra languages, which have no About page — same as their nav).
  Extra-language fallbacks: Stock/Software → English store (as before); ECU
  Unlock → English page (no core page exists in the extra languages).
- **Mobile fit:** the strip is 389px tall at 390px wide and the hero still
  starts inside the first screen (hero top: EN 801px, AR 668px, of an 844px
  viewport). On ≤640px the strip head keeps only its eyebrow label (the H2
  line shows on tablet/desktop only) to protect that fit. Two cascade fixes
  were needed along the way (`.tile-mob-hide` / `.more-link-mob` needed
  higher-specificity selectors to beat the base `.tile` / `.more-link`
  display rules defined later in the stylesheet).
- **Gates:** measure.py — / 46,134 → 45,806 B; /store/ 233,414 B;
  /toyota-files/ 64,262 B; every listing page still under the ~250 KB budget;
  sitemap unchanged at 906 URLs. Headless Playwright: **35/35 PASS**
  (390×844 EN+AR + 1920 EN): tiles flush under the header and above the hero,
  9 tiles (8 visible on mobile in exactly 4 rows; single row on desktop),
  More panel opens with click-through to Pricing (EN+AR), SRS tile
  click-through (EN+AR), hero images loaded, no tile overlap, no horizontal
  overflow, zero site JS errors (only sandbox proxy noise for external CDNs).
  Screenshots visually inspected. NOT deployed — deploy ZIP handed to the
  parent agent.
