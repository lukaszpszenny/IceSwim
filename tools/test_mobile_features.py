# Testy funkcji pod telefony (wczytywane przez test_site.py w jego zasięgu: b, check, BASE, ROOT).
import json
IPH = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1"
AND = "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
UUID = "12345678-1234-4abc-9def-1234567890ab"
PHONE = dict(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
def ctx(ua=None, phone=False, locale="pl-PL", **kw):
    a = dict(PHONE) if phone else dict(viewport={"width": 1280, "height": 900})
    if ua: a["user_agent"] = ua
    a.update(kw); return stub_counter(b.new_context(locale=locale, **a))
def with_cfg(c, **over):
    def h(route):
        body = open(ROOT / "assets/js/config.js", encoding="utf-8").read() + "\nObject.assign(window.ICESWIM_CONFIG, %s);" % json.dumps(over)
        route.fulfill(status=200, content_type="application/javascript", body=body)
    c.route("**/assets/js/config.js*", h)
def page(c, path=""):
    pg = c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto(BASE + path, wait_until="networkidle"); pg.add_style_tag(content="html{scroll-behavior:auto!important}"); pg.wait_for_timeout(300); return pg
def vis(pg, sel): return pg.locator(sel + ":visible").count()

# --- domyślnie: sklep Connect IQ włączony (storeUrl w config.js od 10.12.2026) i licznik GoatCounter (iceswim)
REAL_STORE = "https://apps.garmin.com/apps/e45fbc53-3df4-4989-8a03-32d0640432e2"
c = ctx(); ext = []
c.on("request", lambda r: ext.append(r.url) if not r.url.startswith(BASE) and "gc.zgo.at" not in r.url and "goatcounter.com" not in r.url else None)
pg = page(c)
check("[domyślnie] przycisk „Pobierz z Connect IQ Store” widoczny i prowadzi do sklepu, plakietka „Szukaj” ukryta", vis(pg, ".hero [data-store]") == 1 and vis(pg, "[data-store-soon]") == 0 and pg.get_attribute(".hero [data-store]", "href") in (REAL_STORE, REAL_STORE.replace("apps.garmin.com/", "apps.garmin.com/pl-PL/")), pg.get_attribute(".hero [data-store]", "href"))
for _f in ("index.html", "en/index.html"):
    _src = (ROOT / _f).read_text(encoding="utf-8")
    _m = re.search(r'<a class="btn btn-xl" data-store([^>]*)>', _src)
    check(f"[domyślnie/{_f}] w samym HTML (bez JS) przycisk w hero ma link do sklepu i nie jest ukryty", _m and f'href="{REAL_STORE}"' in _m.group(1) and " hidden" not in _m.group(1), _m and _m.group(1))
    _soons = re.findall(r'<span class="[^"]*" data-store-soon([^>]*)>', _src)
    check(f"[domyślnie/{_f}] w samym HTML plakietki „Szukaj” są ukryte", _soons and all(" hidden" in x for x in _soons), _soons)
pg.goto(BASE, wait_until="networkidle")
check("[domyślnie] brak zewnętrznych żądań poza GoatCounter", not ext, ext[:3])
check("[domyślnie] GoatCounter: konto iceswim", pg.get_attribute("script[data-goatcounter]", "data-goatcounter") == "https://iceswim.goatcounter.com/count")
_ft = pg.inner_text("footer")
check("[domyślnie] stopka mówi o liczniku GoatCounter", "GoatCounter" in _ft and "trackerów" not in _ft, _ft[-220:])
check("[domyślnie] blok „postaw kawę” ukryty", vis(pg, "#support") == 0)
check("[domyślnie] komputer: kod QR sklepu narysowany (lokalny qr.js)", pg.locator("[data-store-desktop] svg path").count() == 1)
check("[domyślnie] komputer: brak paska pobierania", vis(pg, ".mobile-cta-bar") == 0)
check("[domyślnie] komputer: brak wideo w hero (nie ładuje pętli)", pg.evaluate("!document.querySelector('video.loop-video').getAttribute('src')"))
c.close()

# --- <head> pod wyszukiwarki i telefony
c = ctx(); pg = page(c)
check("[head] apple-mobile-web-app-title + sitemap + theme-color", pg.locator("meta[name='apple-mobile-web-app-title']").count() == 1 and pg.locator("link[rel='sitemap']").count() == 1 and pg.locator("meta[name='theme-color']").count() == 1)
ld = pg.evaluate("[...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s=>JSON.parse(s.textContent))")
faq = [x for x in ld if x.get("@type") == "FAQPage"]
check("[head] FAQPage JSON-LD z pytaniami", len(faq) == 1 and len(faq[0]["mainEntity"]) >= 14 and not any("<" in q["acceptedAnswer"]["text"] for q in faq[0]["mainEntity"]))
check("[head] SoftwareApplication JSON-LD", any(x.get("@type") == "SoftwareApplication" for x in ld))
c.close()

# --- automatyczny wybór języka (pierwsza wizyta na polskiej stronie głównej)
for loc, want_en in (("en-US", True), ("de-DE", True), ("pl-PL", False)):
    c = ctx(locale=loc); pg = c.new_page(); pg.goto(BASE, wait_until="networkidle")
    check(f"[język] przeglądarka {loc} → {'/en/' if want_en else 'zostaje PL'}", pg.url.endswith("/en/") == want_en, pg.url); c.close()
c = ctx(locale="en-US", user_agent="Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"); pg = c.new_page(); pg.goto(BASE, wait_until="networkidle")
check("[język] robot wyszukiwarki nie jest przekierowywany", not pg.url.endswith("/en/")); c.close()
c = ctx(locale="en-US"); pg = c.new_page(); pg.goto(BASE + "en/", wait_until="networkidle"); pg.click(".lang-switch a[hreflang=pl]"); pg.wait_for_load_state("networkidle")
check("[język] po kliknięciu PL wybór jest zapamiętany", pg.evaluate("localStorage.getItem('iceswim-lang')") == "pl" and not pg.url.endswith("/en/"))
pg.goto(BASE, wait_until="networkidle"); check("[język] zapamiętane PL: brak ponownego przekierowania", not pg.url.endswith("/en/")); c.close()
c = ctx(locale="en-US"); pg = c.new_page(); pg.goto(BASE + "wsparcie.html", wait_until="networkidle"); pg.click(".brand"); pg.wait_for_load_state("networkidle")
check("[język] wejście z tej samej witryny nie przekierowuje", not pg.url.endswith("/en/"), pg.url); c.close()

# --- sklep włączony jedną stałą (storeUrl): telefon vs komputer, QR, pasek
for name, ua, ph in (("iPhone", IPH, True), ("Android", AND, True)):
    c = ctx(ua=ua, phone=ph); with_cfg(c, storeUrl="https://apps.garmin.com/en-US/apps/" + UUID); pg = page(c)
    hrefs = pg.evaluate("[...document.querySelectorAll('[data-store]')].filter(a=>a.offsetParent!==null||a.closest('.header')).map(a=>a.getAttribute('href'))")
    allh = pg.evaluate("[...document.querySelectorAll('[data-store]')].map(a=>a.getAttribute('href'))")
    check(f"[sklep/{name}] link do aplikacji Connect IQ bez prefiksu języka", allh and all(h == "https://apps.garmin.com/apps/" + UUID for h in allh), allh[:2])
    check(f"[sklep/{name}] plakietki „Szukaj w Connect IQ Store” ukryte, przycisk widoczny", vis(pg, "[data-store-soon]") == 0 and vis(pg, ".hero [data-store]") == 1)
    check(f"[sklep/{name}] wskazówka „otworzy się w aplikacji”, brak QR", vis(pg, "[data-store-phone]") == 1 and vis(pg, "[data-store-desktop]") == 0)
    pg.evaluate("window.scrollTo(0,2500)"); pg.wait_for_timeout(500)
    check(f"[sklep/{name}] pasek na telefonie prowadzi do sklepu", pg.evaluate("(()=>{const b=document.querySelector('.mobile-cta-bar');return b.classList.contains('is-on')&&b.querySelector('a').href==='https://apps.garmin.com/apps/%s'})()" % UUID))
    c.close()
for lang, path, pref in (("pl", "", "pl-PL"), ("en", "en/", "en-US")):
    c = ctx(); with_cfg(c, storeUrl=UUID); pg = page(c, path)   # samo UUID też działa
    h = pg.get_attribute(".hero [data-store]", "href")
    check(f"[sklep/komputer/{lang}] link z prefiksem języka {pref}", h == f"https://apps.garmin.com/{pref}/apps/{UUID}", h)
    pg.wait_for_selector("[data-store-desktop] svg", timeout=4000)
    check(f"[sklep/komputer/{lang}] kod QR się rysuje i wskazuje adres bez prefiksu", pg.locator("[data-store-desktop] svg path").count() == 1 and len(pg.get_attribute("[data-store-desktop] svg path", "d")) > 500)
    check(f"[sklep/komputer/{lang}] wskazówka „szukaj w aplikacji” widoczna", vis(pg, "[data-store-note]") == 1)
    c.close()
c = ctx(permissions=["clipboard-read", "clipboard-write"]); with_cfg(c, storeUrl="https://apps.garmin.com/pl-PL/apps/" + UUID); pg = page(c)
pg.click("[data-copy-store]"); pg.wait_for_timeout(300)
check("[sklep] „Kopiuj link” kopiuje adres bez prefiksu języka", pg.evaluate("navigator.clipboard.readText()") == "https://apps.garmin.com/apps/" + UUID); c.close()
c = ctx(); with_cfg(c, storeUrl="javascript:alert(1)"); pg = page(c)
check("[sklep] niepoprawny storeUrl jest ignorowany (zostaje plakietka)", vis(pg, "[data-store]") == 0 and vis(pg, "[data-store-soon]") >= 2); c.close()
c = ctx(phone=True, ua=IPH); with_cfg(c, storeUrl=UUID); pg = page(c, "poradnik/gps-w-wodzie-i-korekta-dystansu.html")
check("[sklep] CTA w poradniku też przełącza się na przycisk", vis(pg, ".guide-cta [data-store]") == 1 and vis(pg, ".guide-cta [data-store-soon]") == 0); c.close()

# --- pasek „pobierz” na telefonie bez sklepu → zapis na powiadomienie
c = ctx(phone=True, ua=IPH); with_cfg(c, storeUrl=""); pg = page(c)
check("[pasek] na górze strony ukryty", not pg.evaluate("document.querySelector('.mobile-cta-bar').classList.contains('is-on')"))
pg.evaluate("window.scrollTo(0,2500)"); pg.wait_for_timeout(500)
check("[pasek] po przewinięciu pojawia się i prowadzi do #notify", pg.evaluate("document.querySelector('.mobile-cta-bar').classList.contains('is-on')") and pg.get_attribute(".mobile-cta-bar a", "href") == "#notify")
pg.evaluate("document.getElementById('notify').scrollIntoView()"); pg.wait_for_timeout(600)
check("[pasek] przy formularzu znika (nie zasłania pól)", not pg.evaluate("document.querySelector('.mobile-cta-bar').classList.contains('is-on')"))
check("[pasek] pole w body.has-mobile-cta (miejsce na dole)", pg.evaluate("document.body.classList.contains('has-mobile-cta')")); c.close()

# --- pętla wideo w hero (telefon) i reduced-motion
c = ctx(phone=True, ua=IPH, extra_http_headers={}); pg = page(c); pg.wait_for_timeout(1500)
st = pg.evaluate("(()=>{const v=document.querySelector('.hero-loop video');return [v.currentSrc.endsWith('ice-swim-loop.mp4'), v.paused, v.muted, v.loop]})()")
check("[wideo hero] telefon: pętla ładuje się i gra bez dźwięku", st[0] and not st[1] and st[2] and st[3], st)
check("[wideo hero] telefon: widoczna pętla, schowane trio zegarków", vis(pg, ".hero-loop") == 1 and vis(pg, ".hero-stage-wrap") == 0); c.close()
c = ctx(phone=True, ua=IPH, reduced_motion="reduce"); pg = page(c); pg.wait_for_timeout(800)
st = pg.evaluate("(()=>{const v=document.querySelector('.hero-loop video');return [v.paused, v.controls]})()")
check("[wideo hero] reduced-motion: bez autoodtwarzania, z kontrolkami", st[0] and st[1], st); c.close()

# --- galeria jako karuzela, zwijanie sekcji, dotyk, brak przewijania poziomego (telefon)
c = ctx(phone=True, ua=IPH); pg = page(c)
check("[galeria] telefon: przesuwana karuzela (scroll-snap)", pg.evaluate("(()=>{const s=document.querySelector('.shots');const cs=getComputedStyle(s);return s.scrollWidth>s.clientWidth*2&&cs.overflowX==='auto'&&cs.scrollSnapType.startsWith('x')})()"))
check("[zwijanie] funkcje: 6 kart + przycisk", vis(pg, "#features .card") == 6 and vis(pg, "#features .mfold-btn") == 1)
pg.click("#features .mfold-btn"); check("[zwijanie] przycisk rozwija wszystkie karty", vis(pg, "#features .card") == 13 and vis(pg, "#features .mfold-btn") == 0)
check("[zwijanie] FAQ: pierwsze 6 pytań", vis(pg, "#faq details") == 6)
check("[zwijanie] zasady i status zwinięte", vis(pg, "#rules table") == 0 and vis(pg, "#status .timeline") == 0)
pg.goto(BASE + "#rules", wait_until="networkidle"); pg.wait_for_timeout(300)
check("[zwijanie] link z kotwicą #rules rozwija sekcję", vis(pg, "#rules table") >= 1)
pg.goto(BASE, wait_until="networkidle"); pg.click(".menu summary"); pg.click(".menu-panel a[href$='#faq']"); pg.wait_for_timeout(500)
check("[zwijanie] link z menu do #faq rozwija sekcję", vis(pg, "#faq details") > 6)
pg.goto(BASE, wait_until="networkidle")
sizes = pg.evaluate("""(()=>{const h=s=>document.querySelector(s).getBoundingClientRect();return {lang:h('.lang-switch a').height,menu:h('.menu summary').height,chip:h('.nf-chip span').height,faq:h('.faq summary').height}})()""")
check("[dotyk] cele dotyku ≥ 42–44 px (język, menu, chipy, FAQ)", sizes["lang"] >= 42 and sizes["menu"] >= 44 and sizes["chip"] >= 44 and sizes["faq"] >= 44, sizes)
check("[dotyk] pola formularza ≥ 16 px (iOS nie powiększa)", pg.evaluate("[...document.querySelectorAll('.notify-form input[type=text],.notify-form input[type=email],.notify-form textarea')].every(e=>parseFloat(getComputedStyle(e).fontSize)>=16)"))
for path in ("", "en/", "wsparcie.html", "prywatnosc.html", "poradnik/dystanse-icp-i-kategorie-iwsa.html"):
    pg.goto(BASE + path, wait_until="networkidle"); check(f"[telefon] brak przewijania poziomego: /{path}", pg.evaluate("document.documentElement.scrollWidth") <= 390)
c.close()
c = ctx(phone=True, ua=IPH); with_cfg(c, storeUrl=UUID); pg = page(c)
check("[telefon] brak przewijania poziomego także ze sklepem", pg.evaluate("document.documentElement.scrollWidth") <= 390); c.close()

# --- e-mail: kopiuj + Gmail, kopiowanie tekstu dla klubów, udostępnianie
c = ctx(permissions=["clipboard-read", "clipboard-write"]); pg = page(c)
check("[e-mail] przycisk Napisz ma „Kopiuj adres” i „Gmail”", pg.locator("#contact .mail-copy").count() == 1 and pg.get_attribute("#contact .mail-gmail", "href").startswith("https://mail.google.com/mail/?view=cm") and "to=lukasz.pszenny%40gmail.com" in pg.get_attribute("#contact .mail-gmail", "href"))
pg.locator("#contact .mail-copy").click(); pg.wait_for_timeout(200); check("[e-mail] „Kopiuj adres” kopiuje adres", pg.evaluate("navigator.clipboard.readText()") == "lukasz.pszenny@gmail.com")
pg.click("[data-copy-target]"); pg.wait_for_timeout(200)
check("[kluby] „Kopiuj tekst” kopiuje tekst z linkiem do strony", "IceSwim/" in pg.evaluate("navigator.clipboard.readText()") and "Ice Swim" in pg.evaluate("navigator.clipboard.readText()"))
txt = pg.input_value("#club-text"); check("[kluby] tekst nie twierdzi o oficjalności ani nie podaje liczb", "oficjaln" not in txt.lower() and "użytkowni" not in txt.lower() and "garmin" in txt.lower())
check("[kluby] pliki do pobrania istnieją (plakat PDF/PNG, grafika 4:5)", all((ROOT / f).stat().st_size > 10000 for f in ("assets/posters/ice-swim-plakat-pl.pdf", "assets/posters/ice-swim-plakat-pl.png", "assets/posters/ice-swim-plakat-en.pdf", "assets/img/share/ice-swim-post-pl.jpg", "assets/img/share/ice-swim-post-en.jpg", "assets/video/ice-swim-loop.mp4")))
c.close()
c = ctx(); c.add_init_script("window.__shared=null;navigator.share=function(d){window.__shared=d;return Promise.resolve()}"); pg = page(c)
pg.click("[data-share]"); pg.wait_for_timeout(200); sh = pg.evaluate("window.__shared")
check("[udostępnianie] Web Share API dostaje adres kanoniczny", sh and sh["url"].endswith("/IceSwim/") and sh["text"], sh); c.close()
c = ctx(permissions=["clipboard-read", "clipboard-write"]); c.add_init_script("Object.defineProperty(navigator,'share',{value:undefined})"); pg = page(c)
pg.click("[data-share]"); pg.wait_for_timeout(200); check("[udostępnianie] bez Web Share kopiuje link", pg.evaluate("navigator.clipboard.readText()").endswith("/IceSwim/")); c.close()

# --- formularz „Napisz do mnie”
c = ctx(); pg = page(c)
def fill(pg, email="jan@example.com", fam="Venu", model="Venu 3", msg="Test"):
    pg.fill("#notify input[name=email]", email); pg.fill("#notify input[name=model]", model); pg.fill("#notify textarea", msg)
    if fam: pg.check(f"#notify input[name=family][value='{fam}']", force=True)
pg.click("#notify .nf-submit"); check("[formularz] brak zegarka → komunikat", "zegarka" in pg.inner_text("#notify .nf-status").lower())
fill(pg, email="zly", fam="Venu"); pg.click("#notify .nf-submit"); check("[formularz] zły e-mail → komunikat", "e-mail" in pg.inner_text("#notify .nf-status").lower())
fill(pg); pg.uncheck("#notify input[name=want][value=notify]", force=True); pg.click("#notify .nf-submit"); check("[formularz] bez wyboru celu → komunikat", pg.inner_text("#notify .nf-status").strip() != "" and pg.get_attribute("#notify form", "data-last-mailto") is None)
pg.check("#notify input[name=want][value=bug]", force=True); pg.click("#notify .nf-submit")
mt = pg.get_attribute("#notify form", "data-last-mailto") or ""
check("[formularz] bez konta: gotowy mailto z danymi, bez wysyłki na serwer", mt.startswith("mailto:lukasz.pszenny@gmail.com?subject=") and "jan%40example.com" in mt and "bug" in mt and "pocztowy" in pg.inner_text("#notify .nf-status"), mt[:80])
c.close()
for status_code, ok_expected in ((201, True), (500, False)):
    c = ctx(); with_cfg(c, notifyUrl="https://example.invalid/rest/v1/iceswim_notify", notifyKey="test-publishable-key"); got = {}
    def mk(status_code):
      def h(route):
        r = route.request
        if r.method != "OPTIONS": got["body"] = r.post_data; got["key"] = r.headers.get("apikey"); got["method"] = r.method
        route.fulfill(status=status_code, body="", headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*"}) if r.method != "OPTIONS" else route.fulfill(status=204, headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"})
      return h
    c.route("https://example.invalid/**", mk(status_code)); pg = page(c); fill(pg); pg.click("#notify .nf-submit"); pg.wait_for_timeout(700)
    stt = pg.inner_text("#notify .nf-status")
    if ok_expected:
        body = json.loads(got.get("body") or "{}")
        check("[formularz/Supabase] POST z kluczem publicznym i polami", got.get("method") == "POST" and got.get("key") == "test-publishable-key" and body.get("email") == "jan@example.com" and body.get("family") == "Venu" and body.get("lang") == "pl" and "want" in body, got)
        check("[formularz/Supabase] sukces czyści formularz i pokazuje podziękowanie", "Dziękuję" in stt and pg.input_value("#notify input[name=email]") == "")
    else:
        check("[formularz/Supabase] błąd serwera → komunikat z adresem e-mail, dane zostają", "lukasz.pszenny@gmail.com" in stt and pg.input_value("#notify input[name=email]") == "jan@example.com")
    c.close()
c = ctx(); with_cfg(c, notifyUrl="https://example.invalid/rest/v1/x", notifyKey="k"); hit = []
c.route("https://example.invalid/**", lambda r: hit.append(1) or r.fulfill(status=201, body="", headers={"access-control-allow-origin": "*"})); pg = page(c); fill(pg); pg.evaluate("document.querySelector('.nf-hp').value='http://spam'"); pg.click("#notify .nf-submit"); pg.wait_for_timeout(400)
check("[formularz] pułapka (honeypot) nie wysyła niczego", not hit); c.close()

errs[:] = [e for e in errs if "status of 500" not in e]   # oczekiwany błąd z testu odpowiedzi 500
# --- GoatCounter + zdarzenia kliknięć (po ustawieniu kodu)
c = ctx(); with_cfg(c, goatcounterCode="testcode"); loaded = []
c.route("**://gc.zgo.at/**", lambda r: loaded.append(r.request.url) or r.fulfill(status=200, content_type="application/javascript", body="window.goatcounter={count:function(o){(window.__gc=window.__gc||[]).push(o.path)}}"))
pg = page(c); pg.wait_for_timeout(300)
check("[GoatCounter] z kodem: skrypt się ładuje, stopka mówi o liczniku", loaded and "GoatCounter" in pg.inner_text("footer") and pg.get_attribute("script[data-goatcounter]", "data-goatcounter") == "https://testcode.goatcounter.com/count", loaded)
pg.evaluate("document.querySelector('.lang-switch a[hreflang=en]').addEventListener('click',e=>e.preventDefault())")
pg.click("#contact .mail-copy"); pg.click("[data-copy-target]"); pg.click(".lang-switch a[hreflang=en]"); pg.wait_for_timeout(300)
ev = pg.evaluate("window.__gc || []")
check("[GoatCounter] zdarzenia: kopiuj mail, kopiuj tekst klubu, język", "klik-kopiuj-mail" in ev and "klik-kopiuj-tekst-klub" in ev and "klik-jezyk-en" in ev, ev); c.close()
c = ctx(); with_cfg(c, goatcounterCode="bad code!"); loaded = []; c.on("request", lambda r: loaded.append(r.url) if "zgo.at" in r.url else None); pg = page(c)
check("[GoatCounter] niepoprawny kod nie ładuje skryptu", not loaded); c.close()
c = ctx(); with_cfg(c, showSupport=True, supportUrl="https://example.org/kawa"); pg = page(c)
check("[support] blok „postaw kawę” włącza się flagą + URL", vis(pg, "#support") == 1 and pg.get_attribute("#support-link", "href") == "https://example.org/kawa"); c.close()
c = ctx(); with_cfg(c, showSupport=True, supportUrl=""); pg = page(c)
check("[support] flaga bez URL = nadal ukryty", vis(pg, "#support") == 0); c.close()

# --- poradniki: CTA i nagłówek na telefonie
c = ctx(phone=True, ua=AND); pg = page(c, "en/guides/gps-in-water-and-distance-correction.html")
check("[poradnik] CTA na końcu + link do #notify", vis(pg, ".guide-cta") == 1 and "#notify" in pg.get_attribute(".guide-cta a.btn-ghost", "href")); c.close()
