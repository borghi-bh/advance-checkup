#!/usr/bin/env python3
"""Advance Checkup — store performance measurement (owner red line).

Run after EVERY build/deploy/stocking batch. The budget: listing pages
(/store/, /toyota-files/ and their pagination) must stay <= ~250 KB of
initial HTML; no store page may balloon again.

    python3 measure.py            # local built tree: raw + gzip bytes
    python3 measure.py --live     # live site: HTTP code, bytes, timings
    python3 measure.py --log      # also append a dated table to perf-history.md

Local mode reads the files build.py produced in this directory. Live mode
curls https://advance-checkup.com. The product page measured is the first
entry of stock_products.json.
"""
import gzip
import json
import os
import subprocess
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://advance-checkup.com"
BUDGET = 250 * 1024


def measured_pages():
    with open(os.path.join(ROOT, "stock_products.json"), encoding="utf-8") as f:
        first_pn = json.load(f)[0]["partNumber"].lower()
    return [
        ("/", "index.html"),
        ("/store/", "store/index.html"),
        ("/store/page/2/", "store/page/2/index.html"),
        ("/toyota-files/", "toyota-files/index.html"),
        ("/toyota-files/camry/", "toyota-files/camry/index.html"),
        ("/toyota-files/camry/page/2/", "toyota-files/camry/page/2/index.html"),
        (f"/toyota-files/{first_pn}/", f"toyota-files/{first_pn}/index.html"),
        ("/ar/store/", "ar/store/index.html"),
        ("/ar/toyota-files/", "ar/toyota-files/index.html"),
        ("/ar/toyota-files/camry/", "ar/toyota-files/camry/index.html"),
        ("/search/", "search/index.html"),
        ("/tutorials/", "tutorials/index.html"),
        ("/ar/tutorials/", "ar/tutorials/index.html"),
    ]


LISTING_ROOTS = {"/store/", "/toyota-files/", "/ar/store/", "/ar/toyota-files/",
                 "/toyota-files/camry/", "/toyota-files/camry/page/2/", "/ar/toyota-files/camry/"}


def local_rows():
    rows = []
    for url, rel in measured_pages():
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            rows.append((url, "MISSING", "", "", ""))
            continue
        raw = os.path.getsize(p)
        with open(p, "rb") as f:
            gz = len(gzip.compress(f.read(), 9))
        flag = "OVER BUDGET" if raw > BUDGET and url in LISTING_ROOTS else ""
        rows.append((url, f"{raw:,}", f"{gz:,}", "", flag))
    return rows


def live_rows():
    rows = []
    fmt = "%{http_code} %{size_download} %{time_starttransfer} %{time_total}"
    for url, _rel in measured_pages():
        out = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", fmt, BASE + url],
            capture_output=True, text=True, timeout=60).stdout.split()
        if len(out) != 4:
            rows.append((url, "ERR", "", "", ""))
            continue
        code, size, ttfb, total = out
        flag = "OVER BUDGET" if int(size) > BUDGET and url in LISTING_ROOTS else ""
        rows.append((url, f"{int(size):,} ({code})", f"ttfb {ttfb}s", f"total {total}s", flag))
    return rows


def render(rows, mode):
    when = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [f"## Perf measurement — {when} ({mode})", "",
             "| Page | HTML bytes | gzip / ttfb | total | |",
             "|---|---:|---:|---:|---|"]
    for url, a, b, c, flag in rows:
        lines.append(f"| {url} | {a} | {b} | {c} | {flag} |")
    return "\n".join(lines) + "\n"


def main():
    live = "--live" in sys.argv
    rows = live_rows() if live else local_rows()
    table = render(rows, "live" if live else "local")
    print(table)
    over = [r for r in rows if r[4]]
    if over:
        print(f"WARNING: {len(over)} page(s) over the ~250 KB budget", file=sys.stderr)
    if "--log" in sys.argv:
        hist = os.path.join(ROOT, "perf-history.md")
        with open(hist, "a", encoding="utf-8") as f:
            f.write(table + "\n")
        print(f"Appended to {hist}")


if __name__ == "__main__":
    main()
