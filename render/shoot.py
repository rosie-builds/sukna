#!/usr/bin/env python3
"""Render design screens with headless Chrome. usage: shoot.py spec.txt
spec lines: html_path|hash|width|height|out.png"""
import subprocess, sys, os

def shoot(html, hash_, w, h, out):
    url = "file://" + html + ("#" + hash_ if hash_ else "")
    cmd = ["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
           "--hide-scrollbars", "--force-device-scale-factor=2",
           "--virtual-time-budget=12000", "--window-size=%d,%d" % (w, h),
           "--screenshot=" + out, url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    ok = os.path.exists(out) and os.path.getsize(out) > 5000
    print(("OK  " if ok else "FAIL"), out, os.path.getsize(out) if os.path.exists(out) else 0)
    if not ok:
        print(r.stderr[-800:])
    return ok

if __name__ == "__main__":
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split("|")
        shoot(p[0], p[1], int(p[2]), int(p[3]), p[4])
