#!/usr/bin/env python3
"""Pełne zrzuty strony (desktop + mobile) do preview/ oraz prosty test interakcji i błędów konsoli.
Wymaga lokalnego serwera:  python -m http.server 8765  (w katalogu strony)."""
import sys, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT/"preview"; OUT.mkdir(exist_ok=True)
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
PAGES = {"home": "", "home-en": "en/", "support": "wsparcie.html", "privacy": "prywatnosc.html", "guide-icp-iwsa": "poradnik/dystanse-icp-i-kategorie-iwsa.html", "guide-gps": "poradnik/gps-w-wodzie-i-korekta-dystansu.html"}
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for dev, vp, scale in (("desktop", {"width": 1440, "height": 900}, 1), ("mobile", {"width": 390, "height": 844}, 2)):
        ctx = b.new_context(viewport=vp, device_scale_factor=scale, is_mobile=(dev == "mobile"), has_touch=(dev == "mobile"), locale="pl-PL")
        pg = ctx.new_page()
        pg.on("console", lambda m: errors.append((dev, m.type, m.text)) if m.type in ("error", "warning") else None)
        pg.on("pageerror", lambda e: errors.append((dev, "pageerror", str(e))))
        pg.on("requestfailed", lambda r: errors.append((dev, "requestfailed", r.url)))
        pg.on("response", lambda r: errors.append((dev, "http%d" % r.status, r.url)) if r.status >= 400 else None)
        for name, path in PAGES.items():
            pg.goto(BASE + path, wait_until="networkidle")
            # załaduj leniwe obrazy
            h = pg.evaluate("document.body.scrollHeight")
            for y in range(0, h, 600): pg.evaluate("window.scrollTo(0,%d)" % y); pg.wait_for_timeout(60)
            pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT/f"{name}-{dev}.png"), full_page=True)
        ctx.close()
    b.close()
print("errors:", errors)
