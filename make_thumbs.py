#!/usr/bin/env python3
"""Advance Checkup — generate card thumbnails for listing pages.

Listing cards display photos at ~400 CSS px, but the source photos are
1200-1600 px wide (170-280 KB). This script writes 640w versions into
assets/img/thumbs/ plus a dims.json manifest ({basename: [w, h]}) that
build.py reads to emit width/height attributes. Product pages keep using
the full-size photos — only card media switches to thumbs.

Run after adding/changing any model photo, then rebuild:
    python3 make_thumbs.py && python3 build.py
"""
import json
import os

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(ROOT, "assets", "img")
THUMB_DIR = os.path.join(IMG_DIR, "thumbs")
THUMB_W = 640
QUALITY = 72


def targets():
    import importlib.util
    spec = importlib.util.spec_from_file_location("sitebuild", os.path.join(ROOT, "build.py"))
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    names = set(b.MODEL_PHOTOS.values()) | set(b.MODEL_IMGS.values())
    names |= {"badge-toyota", "badge-lexus", "lexus"}
    return sorted(names)


def main():
    os.makedirs(THUMB_DIR, exist_ok=True)
    dims = {}
    total_before = total_after = 0
    for name in targets():
        src = os.path.join(IMG_DIR, name + ".webp")
        if not os.path.exists(src):
            print(f"SKIP (missing): {name}.webp")
            continue
        im = Image.open(src)
        w, h = im.size
        if w > THUMB_W:
            im = im.resize((THUMB_W, round(h * THUMB_W / w)), Image.LANCZOS)
        out = os.path.join(THUMB_DIR, name + ".webp")
        im.save(out, "WEBP", quality=QUALITY, method=6)
        dims[name] = list(im.size)
        total_before += os.path.getsize(src)
        total_after += os.path.getsize(out)
        print(f"{name}.webp: {w}x{h} {os.path.getsize(src)//1024} KB -> "
              f"{im.size[0]}x{im.size[1]} {os.path.getsize(out)//1024} KB")
    with open(os.path.join(THUMB_DIR, "dims.json"), "w", encoding="utf-8") as f:
        json.dump(dims, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"\n{len(dims)} thumbs: {total_before//1024} KB -> {total_after//1024} KB total")


if __name__ == "__main__":
    main()
