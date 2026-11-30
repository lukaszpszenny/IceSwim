#!/usr/bin/env python3
"""Zrzuty nowych elementów pod telefony (iPhone UA, 390 px) i kodu QR na komputerze → preview/mobile-*.png, preview/desktop-*.png.
Pokazuje też wariant „ze sklepem” (adres testowy ustawiany tylko w przeglądarce, plik config.js się nie zmienia).
Wymaga serwera:  python -m http.server 8765  w katalogu strony."""
import json, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT/"preview"; OUT.mkdir(exist_ok=True); BASE = "http://127.0.0.1:8765/"
IPH = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1"
TEST_STORE = "https://apps.garmin.com/en-US/apps/12345678-1234-4abc-9def-1234567890ab"   # TYLKO do zrzutu: nieprawdziwy adres
def cfg(c, **over):
    c.route("**/assets/js/config.js*", lambda r: r.fulfill(status=200, content_type="application/javascript", body=(ROOT/"assets/js/config.js").read_text(encoding="utf-8") + "\nObject.assign(window.ICESWIM_CONFIG, %s);" % json.dumps(over)))
def goto(pg, path=""):
    pg.goto(BASE + path, wait_until="networkidle"); pg.add_style_tag(content="html{scroll-behavior:auto!important}"); pg.wait_for_timeout(400)
def at(pg, sel, off=70):
    pg.evaluate("(([s,o])=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-o)})", [sel, off]); pg.wait_for_timeout(700)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ph = dict(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, user_agent=IPH, locale="pl-PL")
    c = b.new_context(**ph); pg = c.new_page(); goto(pg); pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT/"mobile-hero-loop.png"))
    at(pg, ".hero .cta-row", 500); pg.evaluate("window.scrollTo(0,2600)"); pg.wait_for_timeout(600); pg.screenshot(path=str(OUT/"mobile-sticky-bar.png"))
    at(pg, "#features .mfold-btn", 600); pg.screenshot(path=str(OUT/"mobile-folded-section.png"))
    at(pg, "#gallery .shots", 200); pg.screenshot(path=str(OUT/"mobile-gallery-carousel.png"))
    at(pg, "#notify", 70)
    pg.check("#notify input[name=want][value=beta]", force=True); pg.check("#notify input[name=family][value=Venu]", force=True)
    pg.fill("#notify input[name=email]", "jan@example.com"); pg.fill("#notify input[name=model]", "Venu 3"); pg.click("#notify .nf-submit"); pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT/"mobile-notify-form.png"))
    at(pg, "#clubs", 70); pg.screenshot(path=str(OUT/"mobile-clubs.png"))
    pg.evaluate("window.scrollTo(0,0)"); pg.click(".menu summary"); pg.wait_for_timeout(300); pg.screenshot(path=str(OUT/"mobile-menu-open.png"))
    c.close()
    c = b.new_context(**ph); cfg(c, storeUrl=TEST_STORE); pg = c.new_page(); goto(pg); pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT/"mobile-hero-store-on.png"))
    pg.evaluate("window.scrollTo(0,2600)"); pg.wait_for_timeout(600); pg.screenshot(path=str(OUT/"mobile-sticky-bar-store-on.png"))
    c.close()
    d = dict(viewport={"width": 1280, "height": 860}, device_scale_factor=1, locale="pl-PL")
    c = b.new_context(**d); cfg(c, storeUrl=TEST_STORE); pg = c.new_page(); goto(pg); pg.wait_for_selector("[data-store-desktop] svg"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT/"desktop-store-qr.png"))
    at(pg, "#clubs", 70); pg.screenshot(path=str(OUT/"desktop-clubs.png"))
    c.close(); b.close()
print("ok")
