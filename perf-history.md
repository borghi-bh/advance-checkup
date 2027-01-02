## Perf measurement — 2026-12-31 19:58 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 38,062 | 9,020 |  |  |
| /store/ | 232,754 | 13,040 |  |  |
| /store/page/2/ | 195,639 | 9,968 |  |  |
| /toyota-files/ | 241,952 | 17,129 |  |  |
| /toyota-files/page/2/ | 173,761 | 9,768 |  |  |
| /toyota-files/89170-02d80/ | 32,735 | 6,989 |  |  |
| /ar/store/ | 245,034 | 14,115 |  |  |
| /ar/toyota-files/ | 255,568 | 18,506 |  |  |
| /search/ | 25,516 | 5,613 |  |  |

## Perf measurement — 2026-12-31 19:58 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 38,062 | 9,020 |  |  |
| /store/ | 232,754 | 13,040 |  |  |
| /store/page/2/ | 195,639 | 9,968 |  |  |
| /toyota-files/ | 224,291 | 16,807 |  |  |
| /toyota-files/page/2/ | 156,048 | 9,492 |  |  |
| /toyota-files/89170-02d80/ | 32,735 | 6,989 |  |  |
| /ar/store/ | 245,034 | 14,115 |  |  |
| /ar/toyota-files/ | 237,126 | 18,179 |  |  |
| /search/ | 25,516 | 5,613 |  |  |

## Perf measurement — 2026-12-31 21:30 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 38,062 | 9,020 |  |  |
| /store/ | 232,754 | 13,040 |  |  |
| /store/page/2/ | 195,639 | 9,968 |  |  |
| /toyota-files/ | 63,602 | 12,711 |  |  |
| /toyota-files/camry/ | 154,493 | 10,153 |  |  |
| /toyota-files/camry/page/2/ | 133,956 | 9,160 |  |  |
| /toyota-files/89170-02d80/ | 32,728 | 6,987 |  |  |
| /ar/store/ | 245,034 | 14,115 |  |  |
| /ar/toyota-files/ | 68,966 | 13,721 |  |  |
| /ar/toyota-files/camry/ | 161,042 | 10,860 |  |  |
| /search/ | 25,516 | 5,613 |  |  |

## Perf measurement — 2027-01-01 06:09 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 46,134 | 9,682 |  |  |
| /store/ | 233,414 | 13,142 |  |  |
| /store/page/2/ | 196,299 | 10,071 |  |  |
| /toyota-files/ | 64,262 | 12,809 |  |  |
| /toyota-files/camry/ | 155,153 | 10,258 |  |  |
| /toyota-files/camry/page/2/ | 134,616 | 9,264 |  |  |
| /toyota-files/89170-02d80/ | 33,388 | 7,093 |  |  |
| /ar/store/ | 245,697 | 14,223 |  |  |
| /ar/toyota-files/ | 69,629 | 13,827 |  |  |
| /ar/toyota-files/camry/ | 161,705 | 11,025 |  |  |
| /search/ | 26,176 | 5,712 |  |  |

## Perf measurement — 2027-01-01 06:57 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 45,902 | 9,651 |  |  |
| /store/ | 233,466 | 13,110 |  |  |
| /store/page/2/ | 196,351 | 10,037 |  |  |
| /toyota-files/ | 64,314 | 12,774 |  |  |
| /toyota-files/camry/ | 155,205 | 10,225 |  |  |
| /toyota-files/camry/page/2/ | 134,668 | 9,230 |  |  |
| /toyota-files/89170-02d80/ | 33,440 | 7,079 |  |  |
| /ar/store/ | 245,749 | 14,187 |  |  |
| /ar/toyota-files/ | 69,681 | 13,790 |  |  |
| /ar/toyota-files/camry/ | 161,757 | 10,996 |  |  |
| /search/ | 26,228 | 5,697 |  |  |


### Deploy note — 2027-01-01: YouTube channel wired
- Change: build.py `YT_URL` set to https://www.youtube.com/@advance_checkup (was ""); single-constant change, nothing else touched. All YouTube icons/links + JSON-LD sameAs now point to the live channel; `data-yt-slot="pending"` placeholders gone (EN + AR homepages verified locally).
- Package: deploy-youtube-link-2027-01-01.zip (Codespace route). Commit/Pages/live-verify: recorded by the deploying run.

### Build note — 2027-01-01: Tutorials / تعليم section (bundles) — **NOT DEPLOYED**
- Change (Yousef's corrected model, 2027-01-01): tutorials are sold as one-time video BUNDLES in the store system — NO subscription anywhere (the only "subscription" strings on the pages are negations: "no subscription, nothing renews").
- New: slug `tutorials` in PAGES + NAV (EN "Tutorials" / AR "تعليم", play icon) + a top site-map tile after ECU Cloning (all languages; extra languages fall back to the EN page like ECU Unlock) + landing pages /tutorials/ (30,098 B) and /ar/tutorials/ (32,440 B) + sitemap entries + site-search entry.
- Bundle framework: `TUTORIAL_BUNDLES` table in build.py is the single editable place for bundle data/prices; `_tutorial_card` / `tutorial_page` / `build_tutorial_pages` generate landing cards, per-bundle product pages (/tutorials/<slug>/, EN+AR), sitemap + search entries in the store pattern (ac-buy mount, Add to Cart, 7-day/3-download delivery terms). Table is EMPTY (schema shown as a comment) — the landing pages ship in their "library being prepared" state; no invented titles, prices or counts anywhere. Template dry-run verified with a throwaway bundle (nothing written).
- Note for stocking day: a bundle becomes purchasable only when the same id + price also exists in the backend catalog (Firestore) and its video files sit in the private bucket — same rule as stock files.
- Package: deploy-tutorials-bundles-2027-01-01.zip prepared, awaiting Yousef's approval of the exact piece. NOT deployed.
## Perf measurement — 2027-01-01 07:33 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 46,561 | 9,707 |  |  |
| /store/ | 233,782 | 13,146 |  |  |
| /store/page/2/ | 196,667 | 10,071 |  |  |
| /toyota-files/ | 64,630 | 12,813 |  |  |
| /toyota-files/camry/ | 155,521 | 10,258 |  |  |
| /toyota-files/camry/page/2/ | 134,984 | 9,264 |  |  |
| /toyota-files/89170-02d80/ | 33,756 | 7,112 |  |  |
| /ar/store/ | 246,069 | 14,225 |  |  |
| /ar/toyota-files/ | 70,001 | 13,828 |  |  |
| /ar/toyota-files/camry/ | 162,077 | 11,039 |  |  |
| /search/ | 26,544 | 5,731 |  |  |
| /tutorials/ | 30,098 | 6,835 |  |  |
| /ar/tutorials/ | 32,440 | 7,385 |  |  |


### Build note — 2027-01-01: Tutorials section is now ENGLISH ONLY — **NOT DEPLOYED**
- Change (Yousef's order, 2027-01-01): the Arabic Tutorials page is removed; the section is English only. `ar_tutorials()` deleted from build.py and from the build list; `ar/tutorials/` output removed.
- Mechanism: new `EN_ONLY_SLUGS = {"tutorials"}` + `nav_path()` helper in build.py. The Arabic homepage tile and the Arabic header nav entry (label «تعليم») now link to the English /tutorials/ page; the language menu on /tutorials/ falls back to each language's home; hreflang on /tutorials/ is en + x-default only; sitemap carries exactly ONE tutorials URL (the EN one); the search-index entry URL is the language-neutral "/tutorials/" (no {L} placeholder), so Arabic search results also land on the English page. Tutorial bundle pages/sitemap/search generation are EN-only too (table still empty).
- measure.py: the /ar/tutorials/ row was removed from the measured set.
- Verified locally after rebuild (933 pages, was 934): tutorials/index.html present (30,002 B), ar/tutorials/ absent from the output tree, sitemap tutorials count = 1, no /ar/tutorials/ hrefs on the Arabic homepage, all other Arabic pages untouched. All measured listing pages within the ~250 KB budget.
- Package: deploy-tutorials-en-only-2027-01-01.zip prepared in the same full-tree pattern. NOT deployed — awaiting the deploy run.
## Perf measurement — 2027-01-01 07:52 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 46,561 | 9,707 |  |  |
| /store/ | 233,782 | 13,146 |  |  |
| /store/page/2/ | 196,667 | 10,071 |  |  |
| /toyota-files/ | 64,630 | 12,813 |  |  |
| /toyota-files/camry/ | 155,521 | 10,258 |  |  |
| /toyota-files/camry/page/2/ | 134,984 | 9,264 |  |  |
| /toyota-files/89170-02d80/ | 33,756 | 7,112 |  |  |
| /ar/store/ | 246,066 | 14,226 |  |  |
| /ar/toyota-files/ | 69,998 | 13,830 |  |  |
| /ar/toyota-files/camry/ | 162,074 | 11,041 |  |  |
| /search/ | 26,544 | 5,731 |  |  |
| /tutorials/ | 30,002 | 6,827 |  |  |


## Full multilingual build — 2027-01-01 (local) — NOT DEPLOYED

- Yousef's all-languages-full rule (2027-01-01 11:04 AM): EVERY offered language (EN, AR, ES, FR, DE, RU, TR, PT) is now FULLY translated on EVERY page — no fallbacks, no core-pages-only coverage. New module i18n_full.py carries the complete string tables for es/fr/de/ru/tr/pt (store, tutorials + bundle pages, ECU Unlock, About, Search, Account, all 6 guides, product/category/listing templates); build.py renders every page type in all 8 languages with per-language paths, nav, tiles, sitemap, search index and hreflang.
- Arabic Tutorials restored the same day (reversing the brief EN-only change): /ar/tutorials/ generated again from the recovered original content; AR nav + homepage tile link to it; sitemap + hreflang pairs restored.
- Red-line fix: Russian /ru/store/ reached 255,257 B with the longer strings, so STOCK_PAGE_SIZES["store"] went 38 → 34 (store pagination 10 → 11 pages in every language). Largest page on the whole site is now /ru/store/ at 236,297 B — every listing page within the ~250 KB budget.
- Verified locally after rebuild: 3,480 pages (435 per language = 423 scored pages + 12 redirect stubs). Per-language completeness crawl (visible-text script/stopword scoring, part numbers/brands excluded as data): EN 0 failures, AR 0, ES 0, FR 0, DE 0, RU 0, TR 0, PT 0. No leftover {L}/{M} tokens, no English UI phrases in the extra-language trees, sitemap 3,376 URLs with full 8-language alternates.
- Package: deploy-full-multilingual-2027-01-01.zip prepared in the same full-tree pattern. NOT DEPLOYED — awaiting Yousef's approval via the parent agent.
## Perf measurement — 2027-01-01 08:34 (local)

| Page | HTML bytes | gzip / ttfb | total | |
|---|---:|---:|---:|---|
| / | 46,561 | 9,707 |  |  |
| /store/ | 216,553 | 12,921 |  |  |
| /store/page/2/ | 179,612 | 9,946 |  |  |
| /toyota-files/ | 64,630 | 12,813 |  |  |
| /toyota-files/camry/ | 156,205 | 10,346 |  |  |
| /toyota-files/camry/page/2/ | 135,752 | 9,320 |  |  |
| /toyota-files/89170-02d80/ | 34,512 | 7,169 |  |  |
| /ar/store/ | 228,063 | 13,983 |  |  |
| /ar/toyota-files/ | 70,001 | 13,828 |  |  |
| /ar/toyota-files/camry/ | 162,761 | 11,103 |  |  |
| /search/ | 27,084 | 5,784 |  |  |
| /tutorials/ | 30,674 | 6,888 |  |  |


## 2027-01-01 11:52 AM — Full multilingual build DEPLOYED
- Commit 73bfd4d4310cab880065869f5d80a96d79d4c3a7 on main; GitHub Pages run #119 completed successfully (~50s).
- ZIP SHA-256 verified pre-unzip: 874031a80c9104becb277e8e32fdbe19d9874638b27ded844c11ebdda30a3d7a (34,482,958 B).
- Live-verified: /ar/tutorials/ Arabic; /es/ /fr/ /de/ /ru/ /tr/ /pt/ homepages in-language; ES product page /es/toyota-files/89661-06g40/ fully Spanish; sitemap.xml = 3,376 URLs with full 8-language hreflang.
- Site total: 3,480 pages (435 × 8 languages). Largest measured listing page: /ru/store/ 236,297 B (within the ~250 KB red line).
