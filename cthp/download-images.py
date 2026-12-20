#!/usr/bin/env python3
"""Downloads every image used by index.html from coursetrain.org into ./images
Run once (Python 3, no extra packages):   python download-images.py
Then open index.html in a browser (works offline afterwards, except Google Fonts)."""
import os, sys, urllib.request
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "images"); os.makedirs(out, exist_ok=True)
urls = [u.strip() for u in open(os.path.join(here, "images-list.txt"), encoding="utf-8") if u.strip()]
ok = fail = 0
for u in urls:
    name = u.rsplit("/", 1)[1]; dest = os.path.join(out, name)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        ok += 1; continue
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(dest, "wb") as f:
            f.write(r.read())
        ok += 1; print("ok  ", name)
    except Exception as e:
        fail += 1; print("FAIL", name, e)
print(f"\n{ok} images ready, {fail} failed (of {len(urls)}).")
sys.exit(1 if fail else 0)
