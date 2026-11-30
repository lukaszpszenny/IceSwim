#!/usr/bin/env python3
"""Test dymny strony (Playwright + Chrome): interakcje, wideo, błędy konsoli, martwe linki wewnętrzne.
Wymaga serwera:  python -m http.server 8765  w katalogu strony."""
import re, sys, pathlib, urllib.request
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:8765/"; ROOT = pathlib.Path(__file__).resolve().parent.parent
ok = True
def check(name, cond, info=""):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name, info if not cond else "")
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    for lang, path in (("pl", ""), ("en", "en/")):
        pg = b.new_context(viewport={"width": 1280, "height": 900}, locale="pl-PL").new_page()
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(BASE + path, wait_until="networkidle"); T = lang
        def iw(v):
            pg.fill("#temp-num", str(v)); return pg.inner_text("#temp-out")
        check(f"[{T}] IWSA -1 → A (8 min)", iw(-1).startswith("A") and "8 min" in iw(-1))
        check(f"[{T}] IWSA 0,0 → A (granica jak w aplikacji)", iw(0).startswith("A"))
        check(f"[{T}] IWSA 5,0 → B, 5,1 → C", iw(5).startswith("B") and iw(5.1).startswith("C"))
        r = iw(2.4); check(f"[{T}] IWSA 2.4 → B, 15 min, 75% = 11:15", r.startswith("B") and "15 min" in r and "11:15" in r, r)
        check(f"[{T}] IWSA 7 → C (30 min)", iw(7).startswith("C") and "30 min" in iw(7))
        check(f"[{T}] IWSA 12 → D (bez limitu)", iw(12).startswith("D"))
        check(f"[{T}] IWSA 16 → D (zakres do 25 °C)", iw(16).startswith("D") and iw(25).startswith("D"))
        check(f"[{T}] IWSA -5 → A, -5,1 i 25,1 → poza zakresem (−5…25)", iw(-5).startswith("A") and iw(-5.1).startswith("?") and iw(25.1).startswith("?"))
        check(f"[{T}] kalkulator: suwak −5…25", pg.evaluate("[document.getElementById('temp-range').min, document.getElementById('temp-range').max].join()") == "-5,25")
        pg.click("#tab-pace")
        pg.fill("#pace-time", "3:48"); check(f"[{T}] tempo 250 m / 3:48 = 1:31", "1:31" in pg.inner_text("#pace-out"))
        pg.fill("#pace-real", "287"); check(f"[{T}] korekta 287 m → 1:19", "1:19" in pg.inner_text("#pace-out"), pg.inner_text("#pace-out"))
        pg.click("#dist-chips button[data-d='1000']"); pg.fill("#pace-real", ""); pg.fill("#pace-time", "26:00")
        check(f"[{T}] limit 25:00 przekroczony", ("25:00" in pg.inner_text("#pace-out")) and ("Powyżej" in pg.inner_text("#pace-out") or "Over" in pg.inner_text("#pace-out")))
        pg.click("#tab-stats"); pg.wait_for_selector("#chart circle")
        n = pg.locator("#chart circle").count(); pg.locator("#chart circle").nth(3).click()
        check(f"[{T}] wykres: {n} punktów, klik pokazuje szczegóły", n == 8 and "°C" in pg.inner_text("#chart-out"))
        pg.click("#chart-dist button[data-d='500']"); check(f"[{T}] wykres 500 m", pg.locator("#chart circle").count() == 8)
        pg.click("[data-bezel='fenix']"); pg.wait_for_function("document.querySelector('.shot img').naturalWidth>0"); check(f"[{T}] przełącznik fēnix", "fenix" in pg.get_attribute(".shot img", "src") and pg.evaluate("document.querySelector('.shot img').naturalWidth") == 260)
        pg.click("[data-bezel='venu']")
        pg.locator(".shot button").nth(2).scroll_into_view_if_needed(); pg.locator(".shot button").nth(2).click()
        check(f"[{T}] lightbox otwarty", pg.evaluate("document.getElementById('lightbox').open"))
        c1 = pg.inner_text("#lb-cap"); pg.click("#lb-next"); c2 = pg.inner_text("#lb-cap"); check(f"[{T}] lightbox następny", c1 != c2)
        pg.keyboard.press("Escape"); check(f"[{T}] lightbox Esc", not pg.evaluate("document.getElementById('lightbox').open"))
        pg.fill("#model-q", "venu 3"); check(f"[{T}] sprawdzarka Venu 3", pg.locator("#model-list li").count() >= 1)
        pg.fill("#model-q", "swim 2"); check(f"[{T}] Swim 2 nieobsługiwany", pg.locator(".st-n").count() == 1)
        pg.fill("#model-q", "fr55"); check(f"[{T}] alias fr55 → Forerunner 55 (sym.)", pg.locator("#model-list li").count() == 1 and pg.locator(".st-s").count() == 1)
        pg.fill("#model-q", "venu sq"); check(f"[{T}] Venu Sq odłożony", pg.locator(".st-p").count() >= 1)
        pg.fill("#model-q", "fenix e"); check(f"[{T}] fēnix E na liście", pg.locator("#model-list li").count() >= 1)
        pg.fill("#model-q", "xyz"); check(f"[{T}] brak modelu", pg.locator("#model-list li").count() == 0 and len(pg.inner_text("#model-out")) > 10)
        d = pg.locator(".faq details").first; d.locator("summary").click(); check(f"[{T}] FAQ rozwija", d.evaluate("e=>e.open"))
        # wideo
        pg.locator(".player").scroll_into_view_if_needed(); pg.click(".player-big")
        pg.wait_for_timeout(2500); ct = pg.evaluate("document.querySelector('.player video').currentTime"); dur = pg.evaluate("document.querySelector('.player video').duration")
        check(f"[{T}] wideo gra (t={ct:.1f}s, dł. {dur:.1f}s)", ct > 1 and 15 < dur < 25)
        pg.click(".player-btn"); check(f"[{T}] wideo pauza", pg.evaluate("document.querySelector('.player video').paused"))
        check(f"[{T}] brak napisów o makietach", not re.search(r"makiet|mockup", pg.content(), re.I))
        check(f"[{T}] galeria: 19 prawdziwych zrzutów", pg.locator(".shot").count() == 19 and all(pg.evaluate("[...document.querySelectorAll('.shot img')].map(i=>i.complete && i.naturalWidth>0)")))
        # Free vs Pro (tabela, FAQ, kluby)
        _b = pg.locator("body").text_content()
        check(f"[{T}] v0.3.0 na stronie, nigdzie v0.2.0 ani zakres −2…15", "v0.3.0" in _b and "0.2.0" not in _b and not re.search(r"od −2 do 15|from −2 to 15|−2…15 °C", _b))
        check(f"[{T}] treść v0.3.0: nazwa aktywności, cofnięcie 5 s, °F/yd/mi, 30 s, godzina", all(re.search(x, _b) for x in (r"Pływanie lodowe", r"5 s", r"°F", r"yd", r"30 s", r"12 / 24")))
        check(f"[{T}] tabela Free vs Pro (10 wierszy, kolumny Free/Pro)", pg.locator("#pro .pro-table tbody tr").count() == 10 and pg.locator("#pro .pro-table thead th").count() == 3)
        check(f"[{T}] tabela Pro: Free 5 pływań, Pro do 100, miejsca 3/8", all(x in pg.inner_text("#pro .pro-table") for x in ("3", "8")) and bool(re.search(r"5 ostatnich|last 5", pg.inner_text("#pro .pro-table"))) and bool(re.search(r"do 100|up to 100", pg.inner_text("#pro .pro-table"))))
        ft = pg.locator(".faq").text_content()
        check(f"[{T}] FAQ: odblokowanie Pro i kod klubowy, cena wkrótce", all(x in ft for x in ("kzl.io/code", "Kod klubowy")) and bool(re.search(r"cena wkrótce|coming soon", ft, re.I)))
        check(f"[{T}] FAQ: bez fałszywej ceny", not re.search(r"\d+[.,]\d{2}\s*(USD|EUR|PLN|zł|€|\$)|\$\s*\d|\d\s*(USD|EUR|PLN|zł)", pg.content()))
        check(f"[{T}] kluby: kod klubowy + mail", pg.locator("#clubs a[href*='kod%20klubowy']").count() == 2)
        check(f"[{T}] JSON-LD FAQ zawiera Pro", "kzl.io/code" in pg.evaluate("[...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s=>s.textContent).join('')"))
        pg.close()
    # mobile menu
    m = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True, locale="pl-PL").new_page()
    m.goto(BASE, wait_until="networkidle"); m.click(".menu summary"); check("[mobile] menu otwiera się", m.locator(".menu-panel").is_visible())
    m.click(".menu-panel a >> nth=1"); m.wait_for_timeout(400); check("[mobile] menu zamyka się po kliknięciu", not m.locator(".menu-panel").is_visible())
    check("[mobile] brak przewijania poziomego", m.evaluate("document.documentElement.scrollWidth") <= 390)
    exec(open(ROOT / "tools" / "test_mobile_features.py", encoding="utf-8").read())
    b.close()
# martwe linki wewnętrzne i zasoby
bad = []
for f in ROOT.rglob("*.html"):
    if ".git" in f.parts or "preview" in f.parts: continue
    html = f.read_text(encoding="utf-8")
    for m in re.finditer(r'(?:href|src|poster)="([^"#?]+)', html):
        u = m.group(1)
        if re.match(r"^(https?:|mailto:|data:|/)", u): continue
        t = (f.parent / u).resolve()
        if u.endswith("/") or t.is_dir(): t = t / "index.html"
        if not t.exists(): bad.append((str(f.relative_to(ROOT)), u))
    for m in re.finditer(r'href="[^"]*#([\w-]+)"', html):
        pass
check("brak martwych linków/zasobów wewnętrznych", not bad, bad[:10])
# Pro: strona prywatności wspomina KiezelPay; kod klubowy nigdy nie jest publikowany
import hashlib
pri = [ROOT / "prywatnosc.html", ROOT / "en" / "privacy.html"]
for f in pri:
    t = f.read_text(encoding="utf-8")
    check(f"prywatność ({f.name}): KiezelPay + kod klubowy lokalnie", "KiezelPay" in t and bool(re.search(r"lokalnie|locally", t)), str(f))
pro_mc = pathlib.Path("/workspace/ice-swim-app/code/source/Pro.mc")
leak = []
if pro_mc.exists():
    hashes = re.findall(r'"([0-9a-f]{64})"', pro_mc.read_text(encoding="utf-8"))
    for f in ROOT.rglob("*"):
        if f.suffix in (".html", ".md", ".py", ".js", ".json", ".txt", ".xml") and ".git" not in f.parts:
            try: t = f.read_text(encoding="utf-8")
            except Exception: continue
            if any(h in t for h in hashes) or re.search(r"KOD-[A-Z0-9]{3,}|iceswim\.club", t): leak.append(str(f.relative_to(ROOT)))
check("strona nie zawiera kodu klubowego ani jego hasha", not leak, leak[:5])
check("brak błędów JS/konsoli", not errs, errs[:5])
print("WYNIK:", "OK" if ok else "BŁĘDY"); sys.exit(0 if ok else 1)
