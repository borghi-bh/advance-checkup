# Advance Checkup — v2.1 patch: changed files vs deployed v2

Diffed 2026-12-31 against a snapshot of the v2 tree taken immediately before the v2.1 edits (`diff -rq`). Upload every file below to the `borghi-bh/advance-checkup` repo at the same path — this is the complete second deploy round. **No file was deleted; no existing URL changed.**

## NEW files (6)

| File | What it is |
|---|---|
| `toyota-files/index.html` | Toyota & Lexus file library (EN) — sectioned catalog, store cards, How-buying strip |
| `ar/toyota-files/index.html` | Same, Arabic RTL |
| `search/index.html` | Search results page (EN, noindex — utility page) |
| `ar/search/index.html` | Search results page (AR, noindex — utility page) |
| `assets/js/search-index.js` | Generated search index (109 entries, EN+AR titles, section tags) |
| `assets/js/catalog.js` | Generated product catalog (`window.AC_CATALOG`, 12 coverage products) |

## CHANGED files (27)

### Generator / assets
| File | Change |
|---|---|
| `build.py` | Toyota pages + search pages + sectioned catalog data, PayPal helpers/buttons, search-index + catalog generators, FAQ #13 (refund policy), pricing policy notes, `twitter:image` meta, nav/footer updates |
| `assets/js/main.js` | Search module (header dropdown + results page, Arabic/part-number normalization), buy-button states, `AC_PAYPAL_CLIENT_ID` placeholder (top of file), tuning Pay button with shared validation |
| `assets/css/style.css` | Search box/dropdown/results, lib-nav pills, pay rows + PayPal button, buy-button states, product spec lists, policy line, responsive nav/search rules |
| `sitemap.xml` | 22 URLs — added `/toyota-files/` + `/ar/toyota-files/` (search pages intentionally excluded) |

### Pages — global changes on every page
Header search box, "Toyota Files" nav + footer entries, `search-index.js` script tag, `twitter:image` meta. Per-page specifics below.

| File | Specific change beyond the global ones |
|---|---|
| `index.html` | **⭐ og:image RESTORED** — the live-deployed copy carries the malformed `https://advance-checkup.com/assets/img-og-image.jpg` (missing `/` after `img`); this rebuilt file has the correct `https://advance-checkup.com/assets/img/og-image.jpg`. Generator source was already correct — the corruption happened during the v2 browser upload. **This file must be in the patch upload.** Also: Toyota band section added |
| `ar/index.html` | Toyota band section (AR) |
| `online-file-services/index.html` | Section lib-nav strip + a PayPal button in each of the 4 service cards ($25/$49/$39/$15) + PayPal note |
| `ar/online-file-services/index.html` | Same (AR) |
| `tuning-file-service/index.html` | Section lib-nav strip + calculator Pay-with-PayPal button (validated, computed total) |
| `ar/tuning-file-service/index.html` | Same (AR) |
| `srs-airbag-module-reset/index.html` | PayPal pay row — SRS $54 / SRS-MCU $69 with confirm-first copy |
| `ar/srs-airbag-module-reset/index.html` | Same (AR) |
| `ecu-cloning/index.html` | PayPal pay row — clone $99 / VIN $84 with confirm-first copy |
| `ar/ecu-cloning/index.html` | Same (AR) |
| `faq/index.html` | FAQ #13 added — "Are digital files refundable?" (non-refundable after download; wrong/corrupt → replace/repair) + FAQPage JSON-LD updated |
| `ar/faq/index.html` | Same (AR) |
| `pricing/index.html` | "Digital files — delivery & refunds" policy note box |
| `ar/pricing/index.html` | Same (AR) |
| `about/index.html`, `ar/about/index.html` | Global changes only |
| `contact/index.html`, `ar/contact/index.html` | Global changes only |
| `how-it-works/index.html`, `ar/how-it-works/index.html` | Global changes only |
| `404.html` | Global changes (header search + nav) |

## NOT changed
- All images (`assets/img/*`), `robots.txt`, `CNAME` — identical to v2.
- No URL added, removed, or renamed among the v2 pages; the only new crawlable URLs are the two Toyota pages (already in the sitemap above).

---

# v2.2 — SEO pack (2026-12-31)

Full detail: **SEO-PACK-REPORT.md**. Summary of the deploy set:

- **Regenerated (content changed):** all 36 HTML pages (BreadcrumbList on every page, footer "Guides & Knowledge" strip, home ProfessionalService+WebSite schema, Service provider upgraded to ProfessionalService, Toyota pages gain a Product/Offer ItemList, 3 titles + 3 meta descriptions trimmed), `sitemap.xml` (34 URLs), `assets/js/search-index.js` (115 entries), `assets/css/style.css` (footer-guides rule).
- **New:** 12 guide pages (6 EN + 6 AR directories) and the IndexNow key file `4c4315f1d343174c2f97700fe140de38.txt` at site root.
- **Regenerated unchanged:** `robots.txt`, `assets/js/catalog.js`, `CNAME`, `404.html` content (404 gains the footer guides strip via the shared footer — treat as changed).
- **Do NOT deploy:** `SEO-PACK-REPORT.md`, `staging-seo/` (IndexNow tooling), `__pycache__/`.
