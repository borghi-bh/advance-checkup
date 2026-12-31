#!/usr/bin/env python3
"""IndexNow submission for advance-checkup.com — run AFTER the deploy is live.

Submits every URL in indexnow-urls.txt (same folder) to the IndexNow API,
which fans out to Bing, Yandex, Naver, Seznam and other participating engines.
Google does not use IndexNow — Google discovery stays with Search Console + sitemap.

Prerequisite: https://advance-checkup.com/4c4315f1d343174c2f97700fe140de38.txt
must return the key below (the key file is part of the site deploy).

Usage:  python3 indexnow_submit.py [--dry-run]
"""
import json, sys, urllib.request

HOST = "advance-checkup.com"
KEY = "4c4315f1d343174c2f97700fe140de38"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"

def main():
    dry = "--dry-run" in sys.argv
    with open("indexnow-urls.txt", encoding="utf-8") as f:
        urls = [u.strip() for u in f if u.strip()]
    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls}
    print(f"{len(urls)} URLs prepared for {HOST}")
    if dry:
        print(json.dumps(payload, indent=2)[:600], "...")
        return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow response:", r.status, r.read().decode()[:200])
            print("200/202 = accepted. URLs are now queued with Bing/Yandex/etc.")
    except urllib.error.HTTPError as e:
        print("IndexNow HTTP error:", e.code, e.read().decode()[:300])
        print("403 = key file not reachable/valid yet; 422 = URLs not matching host; 429 = slow down.")

if __name__ == "__main__":
    main()
