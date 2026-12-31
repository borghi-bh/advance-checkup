# SEO Pack Report — advance-checkup.com (v2.2)

**Built:** 2026-12-31 · **Scope:** SEO audit + fixes, structured-data upgrades, IndexNow setup, 6 new guide pages (EN+AR), directory submission pack. **Status: files only — NOT deployed.** Deploy goes through the separate browser step using the file list in §6.
**Generator:** `python3 build.py` → `Search index: 115 entries · Catalog: 12 products · Built 36 pages` — clean build, no errors.

---

## 1 · SEO audit of the v2.1 source (baseline) — findings & fixes

Method: every built HTML file parsed for title, meta description, canonical, hreflang set, robots directive and JSON-LD types; sitemap and robots.txt inspected.

**What was already correct (kept, verified):**
- Canonical (self-referencing, absolute https) on all 24 pages; hreflang `en` + `ar` + `x-default` on every page, both directions.
- Unique title + meta description per page; OG/Twitter cards complete; `og:image` correct on all pages (the v2 live-deploy typo is not in the source).
- `robots.txt` allows all and references the sitemap; `sitemap.xml` valid XML with hreflang alternates.
- Search utility pages correctly `noindex` and excluded from the sitemap; 404 correctly `noindex`.
- FAQ pages carry valid FAQPage schema (13 Q&A pairs, EN+AR); service pages carried Service+Offer.
- **No street address anywhere** (pattern scan clean) and no `streetAddress` in any schema — re-verified after this pack (0 hits).

**Findings → fixes applied in the generator:**
| # | Finding | Fix |
|---|---|---|
| F1 | No BreadcrumbList schema anywhere | `page()` now auto-emits a BreadcrumbList (Home → page, localised labels incl. guide labels) on every indexable page |
| F2 | Home schema was a bare `Organization` — no business type, no site search entity | Replaced with an `@graph`: **ProfessionalService** + **WebSite** (see §2) |
| F3 | Service schemas named a plain `Organization` as provider | Provider upgraded to `ProfessionalService` referencing `/#business` on all 10 service blocks (5 pages × 2 languages) |
| F4 | Toyota catalog cards had no Product schema | ItemList of 12 `Product` + `Offer` (price/USD/InStock, seller = the business) added to both Toyota pages |
| F5 | Meta descriptions over length: About EN 185 chars, Toyota EN 172, Tuning EN 161 | Trimmed to 153 / 160 / 138 chars, same meaning, prices untouched |
| F6 | Titles over length: SRS EN 78, ECU EN 76, Toyota EN 85 | Trimmed to 70 / 69 / 73 chars |
| F7 | No crawlable content targeting high-intent informational queries (the queries workshops actually search before buying) | 6 guide pages × 2 languages (§4), interlinked from the footer of every page, in the sitemap and the site search index |
| F8 | No IndexNow key/ping setup (Bing/Yandex discovery was sitemap-only) | Key generated + key file in site root + ready-to-run submission kit (§3) |

**Post-fix audit (re-run on the rebuilt output):** 36 pages — every indexable page has a unique title ≤ 85 chars and description ≤ 160 chars, canonical + full hreflang set, and ≥ 1 valid JSON-LD block (all blocks parse; zero parse errors). Internal-link check across all pages: **zero broken internal links**. Sitemap: **34 URLs**, valid XML.

## 2 · Structured data upgrades (generator/templates)

- **ProfessionalService** (`@id …/#business`, both homepages): name, URL, **email-only contact** (`contactPoint` with email, languages en/ar), `areaServed: Worldwide`, `priceRange: $15-$219` (the published price span), `openingHoursSpecification` Sat–Thu 09:00–21:00, `sameAs` Instagram, and `address` = **PostalAddress with `addressCountry: BH` only — no street, no PO box, nothing else**.
- **WebSite** with `potentialAction: SearchAction` → `https://advance-checkup.com/search/?q={query}` (the site's real search page).
- **Service** schema kept on all service pages (SRS, ECU, file services, tuning, Toyota ×2 languages) with the provider upgraded per F3.
- **FAQPage** unchanged on both FAQ pages (already valid; includes the non-refundable-files Q&A in the schema).
- **Product + Offer**: ItemList of the 12 catalog products on `/toyota-files/` + `/ar/toyota-files/` — name follows the site pattern («ملف معايرة: …» / "Calibration File: …"), Offer carries the catalog price in USD.
- **BreadcrumbList** on every indexable page (F1).
- **Article** schema on each of the 12 guide pages (headline, description, inLanguage, author/publisher = the business).
- All existing verified prices and copy are unchanged — the only copy edits were the F5/F6 length trims.

## 3 · IndexNow

| Item | Value |
|---|---|
| Key | `4c4315f1d343174c2f97700fe140de38` |
| Key file (deploys to site root) | `4c4315f1d343174c2f97700fe140de38.txt` (content = the key) |
| Kit | `staging-seo/INDEXNOW.md` (instructions), `staging-seo/indexnow-urls.txt` (all 34 URLs), `staging-seo/indexnow_submit.py` (ready to run, `--dry-run` supported) |

Submission itself is a post-deploy step (§7) — the key file must be reachable first. One ping to `api.indexnow.org` covers Bing, Yandex, Naver, Seznam; Google does not use IndexNow.

## 4 · New guide pages (12 files, built by the generator)

| Slug (EN + `/ar/` mirror) | Targets | Ends with |
|---|---|---|
| `/srs-crash-data-reset-guide/` | "srs crash data reset", "airbag module crash data" | Mail-in $54/$69 + file $25 CTA → request form |
| `/ecu-cloning-guide/` | "ecu cloning explained", "clone ecu to replacement" | Part-number CTA → request form |
| `/how-to-read-send-ecu-file/` | "how to read ecu file", "send ecu dump file service" | File-request CTA → request form |
| `/stage-1-tuning-guide/` | "stage 1 tuning gains diesel vs petrol" | $15-diagnosis CTA → request form + calculator link |
| `/dpf-egr-adblue-delete-guide/` | "dpf delete file", "egr off", "adblue off" | Calculator/diagnosis CTA; **carries the off-road/motorsport/export disclaimer + the mandatory customer-confirmation note, EN+AR** |
| `/toyota-lexus-calibration-files-guide/` | "89663 calibration file", "89661 part number", "toyota calibration id" | Part-number CTA → request form + library link |

All prices in the guides come from `mail-in-costing.md` §4 only. Stage-1 gains are stated as typical industry ranges with an explicit "no exact figure without seeing your engine" framing — no invented claims, no testimonials, no statistics. Guides are in the sitemap (priority 0.6), in the site search index (+6 entries → 115), and linked from the new footer "Guides & Knowledge / أدلة ومعرفة" strip on every page.

## 5 · Directory submission pack

- `mail-in-expansion/ad-copy-global-en.md` and `ad-copy-gulf-ar.md` **updated**: real service email substituted (no `[SERVICE-EMAIL]` placeholders remain), **provisional prices replaced with the approved list** (SRS $54/$69, clone $99, VIN $84, recovery $159–219, bench $25; return zones 1-unit $10/$20/$36/$48/$62, 2-unit $16/$28/$58/$75/$95; BHD equivalents recomputed at 0.376), and a website line + Toyota-files link added to every version.
- **New:** `mail-in-expansion/directory-submissions-ready.md` — 6 paste-ready body variants (Arabic full / Arabic Dubizzle-safe / English classifieds / MHH / Digital Kaos / Arabic short) + per-platform blocks for all 15 channels (title, body variant, link, category, platform notes), including the two NEEDS-HIM platforms (Haraj, 4Sale) with copy ready and the blocked list (FB Marketplace, Syarah, Etsy).
- `mail-in-expansion/rollout-order.md` step 0.2 marked done, pointing at the new consolidated file.

## 6 · Exact changed/added files (for the deploy step)

**Deploy these (repo root = this folder):**
- All 36 HTML pages — every page changed (breadcrumb + footer guides strip at minimum). Includes the **12 new guide directories**: `srs-crash-data-reset-guide/`, `ecu-cloning-guide/`, `how-to-read-send-ecu-file/`, `stage-1-tuning-guide/`, `dpf-egr-adblue-delete-guide/`, `toyota-lexus-calibration-files-guide/` and their `ar/` mirrors.
- `index.html` and `ar/index.html` (new ProfessionalService/WebSite graph — note the v2.1 lesson: the root `index.html` must be in the patch set).
- `sitemap.xml` (34 URLs), `robots.txt` (regenerated, unchanged content), `404.html` (footer strip).
- `assets/css/style.css` (footer-guides rule appended), `assets/js/search-index.js` (115 entries), `assets/js/catalog.js` (regenerated, unchanged content).
- `4c4315f1d343174c2f97700fe140de38.txt` — **new, IndexNow key file; must land at the site root.**
- `build.py` (generator source — uploaded with the site as before, harmless).

**Do NOT deploy:** `SEO-PACK-REPORT.md`, `BUILD-REPORT.md`, `CHANGED-FILES.md`, `staging-seo/` (IndexNow tooling + instructions), `__pycache__/`.

## 7 · Post-deploy submission checklist (main agent, after the deploy is verified live)

1. **Verify live:** https://advance-checkup.com/4c4315f1d343174c2f97700fe140de38.txt returns exactly the key; spot-check one EN + one AR guide page and the Toyota page's source for the new schema.
2. **IndexNow ping:** `cd staging-seo && python3 indexnow_submit.py` → expect HTTP 200/202 (covers Bing, Yandex, Naver, Seznam).
3. **Bing Webmaster Tools:** confirm the site (if not already), submit/refresh `https://advance-checkup.com/sitemap.xml`, then URL-submit the 12 guide URLs + `/toyota-files/` if quota allows.
4. **Yandex Webmaster:** add/verify the site (HTML-file or meta verification), submit the sitemap under Indexing → Sitemap files; the IndexNow ping in step 2 already notifies Yandex of the new URLs.
5. **Google Search Console:** resubmit the sitemap (Sitemaps → `sitemap.xml`) so the 34-URL version replaces the 22-URL one; then request indexing for the 12 guide pages as the daily quota allows (EN guides first, then AR).
6. **Directory rollout:** post per `mail-in-expansion/rollout-order.md` using `directory-submissions-ready.md` (Phase 1 classifieds first, Phase 2 forums after intro posts).
7. Re-run the IndexNow script after any future URL changes (regenerate `indexnow-urls.txt` from the live sitemap first).
