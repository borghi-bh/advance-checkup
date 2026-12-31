# IndexNow — advance-checkup.com

**Prepared:** 2026-12-31 (SEO pack) · **Status:** ready to run — submission happens AFTER the v2.2 deploy is live (the key file must be reachable first).

## What was set up

| Item | Value |
|---|---|
| Key | `4c4315f1d343174c2f97700fe140de38` |
| Key file (site root, part of the deploy) | `4c4315f1d343174c2f97700fe140de38.txt` — content is the key itself |
| Key location URL | https://advance-checkup.com/4c4315f1d343174c2f97700fe140de38.txt |
| URL list | `indexnow-urls.txt` (this folder) — all **34** sitemap URLs (22 existing + 12 new guide pages, EN + AR) |
| Submit script | `indexnow_submit.py` (this folder) |

## How to submit (post-deploy, ~1 minute)

1. Verify the key file is live: open https://advance-checkup.com/4c4315f1d343174c2f97700fe140de38.txt — it must return exactly the key, nothing else.
2. From this folder: `python3 indexnow_submit.py` (use `--dry-run` first if you want to inspect the payload).
3. Expected: HTTP **200** or **202** from `api.indexnow.org`. That single call notifies Bing, Yandex, Naver, Seznam.cz and other IndexNow participants.
4. Re-run the same script after any future deploy that adds/changes URLs — IndexNow is designed for repeat pings; regenerate `indexnow-urls.txt` from the live sitemap first.

## Notes

- **Google does not participate in IndexNow.** Google discovery = Search Console sitemap resubmission + the manual indexing requests (see the post-deploy checklist in `../SEO-PACK-REPORT.md`).
- Do not rotate the key casually: if the key ever changes, the old key file must stay reachable until engines re-verify, and `indexnow_submit.py` + this file must be updated together.
- The key is not a secret credential — IndexNow keys are public by design (they sit in a public .txt file). It grants no access to anything.
