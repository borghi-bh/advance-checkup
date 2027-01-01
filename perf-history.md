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
