"""Wspólny szkielet generatora stron Ice Swim: head, nagłówek, stopka, build.
Składnia treści: ⟦tekst PL§tekst EN⟧ ; {{R}} = prefiks do assets ; {{link:klucz#kotwica}} = link względny."""
import os, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://lukaszpszenny.github.io/IceSwim/"   # ZAŁOŻENIE: repo nazywa się IceSwim — zmień, jeśli inaczej
EMAIL = "lukasz.pszenny@gmail.com"                  # ten sam adres jest publicznie na stronie Cold Dip
COLDDIP = "https://lukaszpszenny.github.io/ColdDip/"       # strona Cold Dip: EN w korzeniu, PL w /pl/
HEATDIP = "https://lukaszpszenny.github.io/HeatDip/"       # strona Heat Dip: EN w korzeniu, PL w /pl/ (/en/ tylko przekierowuje)
COLDDIP_STORE = "https://apps.garmin.com/en-US/apps/b386c269-1eec-45a3-be73-6c3a3b51d8b0"
HEATDIP_STORE = "https://apps.garmin.com/apps/96ae292c-ebd3-4a0f-be77-13867fdfbe71"
FACE_MORS_STORE = "https://apps.garmin.com/apps/fb505708-8386-4fbe-9d02-ecb85294f434"            # Mors – tarcza (jak na stronie Cold Dip)
FACE_LEVEL_STORE = "https://apps.garmin.com/en-US/apps/fe325c7e-b38d-4a9a-b43e-f5b09780f3a8"     # Mors Level (jak na stronie Cold Dip)
FACE_HEAT_STORE = "https://apps.garmin.com/apps/d3247a43-3e45-467b-ab33-db968f41af99"            # Heat Dip Face – Sauna (jak na stronie Heat Dip)
UPDATED = "2026-12-07"
V = "20261210a"   # wersja assetów (cache-busting)
V_CONFIG = "20261210b"  # osobno config.js — zmienia się sam, bez reszty assetów
EXTRA_LD = {}    # klucz strony -> funkcja(lang) zwracająca dodatkowe <script type="application/ld+json">

def store_btns(cls="btn btn-xl", extra=""):
    """Przycisk sklepu + zapasowa plakietka „Szukaj Ice Swim w Connect IQ Store” (widoczna tylko, gdy storeUrl w assets/js/config.js jest pusty).
    Aplikacja jest w sklepie (od 9.12.2026): przycisk ma od razu w HTML adres sklepu i nie jest ukryty, więc działa też bez JavaScriptu.
    extras.js potem dopasowuje adres (telefon: bez prefiksu języka; komputer: pl-PL / en-US)."""
    return ('<a class="%s" data-store href="https://apps.garmin.com/apps/e45fbc53-3df4-4989-8a03-32d0640432e2" rel="noopener"%s>⟦Pobierz z Connect IQ Store§Get it on Connect IQ Store⟧</a>'
            '<span class="%s btn-soon" data-store-soon hidden role="link" aria-disabled="true">⟦Szukaj „Ice Swim” w Connect IQ Store§Search “Ice Swim” in the Connect IQ Store⟧</span>') % (cls, extra, cls)

PAGES = {
 "home":    {"pl": "index.html", "en": "en/index.html"},
 "support": {"pl": "wsparcie.html", "en": "en/support.html"},
 "privacy": {"pl": "prywatnosc.html", "en": "en/privacy.html"},
 "g1": {"pl": "poradnik/dystanse-icp-i-kategorie-iwsa.html", "en": "en/guides/icp-distances-and-iwsa-categories.html"},
 "g2": {"pl": "poradnik/gps-w-wodzie-i-korekta-dystansu.html", "en": "en/guides/gps-in-water-and-distance-correction.html"},
}
META = {
 "home": ("Ice Swim – pływanie lodowe na zegarku Garmin§Ice Swim – ice swimming on your Garmin watch",
          "Aplikacja Connect IQ dla pływaków lodowych: dystanse Ice Cup 25–1000 m, korekta dystansu, temperatura wody, miejsce i statystyki czasów względem temperatury. Wersja darmowa i Pro.§Connect IQ app for ice swimmers: Ice Cup distances 25–1000 m, distance correction, water temperature, place and time-vs-temperature stats. Free and Pro versions."),
 "support": ("Wsparcie i kontakt – Ice Swim§Support and contact – Ice Swim", "Kontakt z autorem Ice Swim, pomoc i rozwiązywanie problemów.§Contact the Ice Swim author, get help and troubleshoot."),
 "privacy": ("Polityka prywatności – Ice Swim§Privacy policy – Ice Swim", "Ice Swim nie zbiera danych osobowych na własnym serwerze. Dane zostają na zegarku i w Garmin Connect.§Ice Swim does not collect personal data on its own server. Data stays on the watch and in Garmin Connect."),
 "g1": ("Dystanse ICP i kategorie IWSA – poradnik Ice Swim§ICP distances and IWSA categories – Ice Swim guide", "Skrót zasad: dystanse Ice Cup Poland 25–1000 m, kategorie temperatury IWSA A/B/C i limity endurance.§Summary: Ice Cup Poland distances 25–1000 m, IWSA temperature categories A/B/C and endurance limits."),
 "g2": ("GPS w wodzie i ręczna korekta dystansu – poradnik Ice Swim§GPS in water and manual distance correction – Ice Swim guide", "Dlaczego GPS na nadgarstku myli się w wodzie i jak Ice Swim pozwala skorygować dystans.§Why wrist GPS drifts in water and how Ice Swim lets you correct the distance."),
}

def sub_lang(s, lang):
    return re.sub(r"⟦(.*?)§(.*?)⟧", lambda m: m.group(1 if lang == "pl" else 2), s, flags=re.S)
def relto(frm, to):
    return os.path.relpath(to, os.path.dirname(frm) or ".").replace(os.sep, "/")
def pretty(p):
    return (p[:-10] or "./") if p.endswith("index.html") else p
def render(s, lang, cur):
    s = sub_lang(s, lang)
    s = s.replace("{{R}}", relto(cur, "assets/x")[:-len("assets/x")])
    def lk(m):
        return pretty(relto(cur, PAGES[m.group(1)][lang])) + (m.group(2) or "")
    return re.sub(r"\{\{link:(\w+)(#[\w-]+)?\}\}", lk, s)

def head(lang, key, cur):
    i = 0 if lang == "pl" else 1
    t = META[key][0].split("§")[i]; d = META[key][1].split("§")[i]
    def u(l): return SITE + pretty(PAGES[key][l]).replace("./", "")
    og = SITE + f"assets/img/og-{lang}.jpg"
    R = relto(cur, "assets/x")[:-len("assets/x")]
    ld = ""
    if key == "home":
        ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Ice Swim",'
              '"applicationCategory":"SportsApplication","operatingSystem":"Garmin Connect IQ","inLanguage":["pl","en"],'
              '"description":"%s","author":{"@type":"Person","name":"Łukasz Pszenny"}}</script>' % d.replace('"', "'"))
    loc = "pl_PL" if lang == "pl" else "en_US"
    ld += EXTRA_LD[key](lang) if key in EXTRA_LD else ""
    redirect = ""
    if key == "home" and lang == "pl":
        # pierwsza wizyta na polskiej stronie głównej: gdy przeglądarka nie ma polskiego, przejdź na /en/ (bez zapisu czegokolwiek;
        # pomijamy roboty, wejścia z tej samej witryny i wybór zapamiętany po kliknięciu przełącznika języka)
        redirect = ('<script>(function(){try{if(location.protocol==="file:"||/bot|crawl|spider|slurp|lighthouse|pagespeed|facebookexternalhit|preview/i.test(navigator.userAgent))return;'
                    'if(localStorage.getItem("iceswim-lang"))return;if(document.referrer&&new URL(document.referrer).origin===location.origin)return;'
                    'var l=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||"pl"];'
                    'for(var i=0;i<l.length;i++)if(/^pl([-_]|$)/i.test(String(l[i])))return;location.replace("en/"+location.search+location.hash);}catch(e){}})();</script>')
    preload = f'<link rel="preload" as="image" type="image/webp" href="{R}assets/img/screens/plywanie-venu.webp" fetchpriority="high">' if key == "home" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  {redirect}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="author" content="Łukasz Pszenny">
  <meta name="theme-color" content="#04101d">
  <meta name="color-scheme" content="dark">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Ice Swim">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:url" content="{u(lang)}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{loc}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{d}">
  <meta name="twitter:image" content="{og}">
  <meta property="og:image:alt" content="{t}">
  <meta name="apple-mobile-web-app-title" content="Ice Swim">
  <link rel="sitemap" type="application/xml" title="Sitemap" href="{SITE}sitemap.xml">
  {preload}
  <link rel="canonical" href="{u(lang)}">
  <link rel="alternate" hreflang="pl" href="{u('pl')}">
  <link rel="alternate" hreflang="en" href="{u('en')}">
  <link rel="alternate" hreflang="x-default" href="{u('pl')}">
  <link rel="icon" href="{R}assets/img/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{R}assets/img/favicon-32.png" sizes="32x32">
  <link rel="apple-touch-icon" href="{R}assets/img/apple-touch-icon.png">
  <link rel="manifest" href="{R}site.webmanifest">
  <link rel="stylesheet" href="{R}assets/css/style.css?v={V}">
  {ld}
</head>
'''

NAV = [("features", "Funkcje§Features"), ("demo", "Demo§Demo"), ("gallery", "Na zegarku§On the watch"), ("rules", "Zasady§Rules"), ("watches", "Zegarki§Watches"), ("faq", "FAQ§FAQ")]
NAV_MENU_EXTRA = [("pro", "Darmowa i Pro§Free and Pro"), ("apps", "Inne aplikacje§Other apps"), ("notify", "Napisz do mnie§Write to me"), ("clubs", "Dla klubów§For clubs")]
NAV_HL = {"pro", "apps", "clubs"}   # pozycje wyróżnione: menu mobilne + pasek pod nagłówkiem (desktop)
def header(lang):
    def a_nav(a, lbl):
        return '<a href="{{link:home#%s}}"%s>⟦%s⟧</a>' % (a, ' class="nav-hl"' if a in NAV_HL else "", lbl)
    items = "".join('<a href="{{link:home#%s}}">⟦%s⟧</a>' % (a, lbl) for a, lbl in NAV)
    items_menu = items + "".join(a_nav(a, lbl) for a, lbl in NAV_MENU_EXTRA) + '<a href="{{link:support}}">⟦Kontakt§Contact⟧</a>'
    hl_items = "".join(a_nav(a, lbl) for a, lbl in NAV_MENU_EXTRA if a in NAV_HL)
    cur_pl = ' aria-current="page"' if lang == "pl" else ""
    cur_en = ' aria-current="page"' if lang == "en" else ""
    return '''<body>
  <div class="atmosphere" aria-hidden="true"></div>
  <a class="skip" href="#main">⟦Przejdź do treści§Skip to content⟧</a>
  <header class="header">
    <div class="wrap">
      <a class="brand" href="{{link:home}}" aria-label="Ice Swim"><img src="{{R}}assets/img/logo.webp" width="36" height="36" alt="" decoding="async">Ice Swim</a>
      <nav class="nav" aria-label="⟦Główna nawigacja§Main navigation⟧">%s<a href="{{link:support}}">⟦Kontakt§Contact⟧</a></nav>
      %s
      <div class="lang-switch" role="group" aria-label="Language / Język"><a href="{{ALTPL}}" hreflang="pl" lang="pl"%s>PL</a><a href="{{ALTEN}}" hreflang="en" lang="en"%s>EN</a></div>
      <details class="menu"><summary aria-label="Menu"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><div class="menu-panel">%s</div></details>
    </div>
    <nav class="hl-bar" aria-label="⟦Wyróżnione sekcje§Highlighted sections⟧"><div class="wrap">%s</div></nav>
  </header>
''' % (items, store_btns('header-cta', ' target="_blank"').replace('class="header-cta btn-soon"', 'class="header-cta"'), cur_pl, cur_en, items_menu, hl_items)

def footer():
    return '''  <footer class="footer">
    <div class="wrap">
      <div class="footer-top">
        <p>© 2026 Łukasz Pszenny, Bydgoszcz</p>
        <address><a href="mailto:%(mail)s">%(mail)s</a></address>
      </div>
      <p>⟦Poradnik: <a href="{{link:g1}}">Dystanse ICP i kategorie IWSA</a> · <a href="{{link:g2}}">GPS w wodzie i korekta dystansu</a> · <a href="{{link:privacy}}">Polityka prywatności</a> · <a href="{{link:support}}">Wsparcie</a>§Guides: <a href="{{link:g1}}">ICP distances and IWSA categories</a> · <a href="{{link:g2}}">GPS in water and distance correction</a> · <a href="{{link:privacy}}">Privacy policy</a> · <a href="{{link:support}}">Support</a>⟧</p>
      <p class="footer-apps">⟦Inne aplikacje autora: <a href="%(cold)spl/" rel="noopener">Cold Dip</a> (morsowanie · <a href="%(coldstore)s" rel="noopener" target="_blank">Connect IQ</a>) · <a href="%(heat)spl/" rel="noopener">Heat Dip</a> (saunowanie · <a href="%(heatstore)s" rel="noopener" target="_blank">Connect IQ</a>) · <a href="{{link:home#apps}}">tarcze zegarka</a>§More apps by the author: <a href="%(cold)s" rel="noopener">Cold Dip</a> (cold-water dips · <a href="%(coldstore)s" rel="noopener" target="_blank">Connect IQ</a>) · <a href="%(heat)s" rel="noopener">Heat Dip</a> (sauna · <a href="%(heatstore)s" rel="noopener" target="_blank">Connect IQ</a>) · <a href="{{link:home#apps}}">watch faces</a>⟧</p>
      <p class="fine">⟦Ice Swim jest niezależną aplikacją. Nie jest oficjalnym narzędziem ani produktem Ice Cup Poland (<a href="https://www.icp.org.pl" rel="noopener">icp.org.pl</a>), IWSA ani Garmin Ltd. i nie jest z nimi powiązana. Garmin, Connect IQ, Venu, Forerunner i fēnix są znakami towarowymi Garmin Ltd. Aplikacja nie jest wyrobem medycznym i nie zastępuje porady lekarza — pływanie w lodowatej wodzie niesie ryzyko; pływaj rozważnie i najlepiej nie sam.§Ice Swim is an independent app. It is not an official tool or product of Ice Cup Poland (<a href="https://www.icp.org.pl" rel="noopener">icp.org.pl</a>), IWSA or Garmin Ltd., and is not affiliated with them. Garmin, Connect IQ, Venu, Forerunner and fēnix are trademarks of Garmin Ltd. The app is not a medical device and does not replace a doctor's advice — swimming in ice-cold water carries risk; swim sensibly and preferably not alone.⟧</p>
      <p class="fine" data-counter-text="⟦Ta strona liczy wizyty anonimowo w GoatCounter — bez ciasteczek i bez danych osobowych; w przeglądarce zapamiętuje tylko wybór języka, jeśli klikniesz przełącznik PL/EN.§This site counts visits anonymously with GoatCounter — no cookies and no personal data; it only remembers your language choice in the browser if you click the PL/EN switch.⟧"><span data-privacy-site>⟦Ta strona nie używa ciasteczek, trackerów ani zewnętrznych skryptów. W przeglądarce zapamiętuje tylko wybór języka, jeśli klikniesz przełącznik PL/EN.§This site uses no cookies, trackers or external scripts. It only remembers your language choice in the browser if you click the PL/EN switch.⟧</span></p>
    </div>
  </footer>
  <script src="{{R}}assets/js/config.js?v=%(vc)s"></script>
  <script src="{{R}}assets/js/app.js?v=%(v)s"></script>
  <script src="{{R}}assets/js/extras.js?v=%(v)s"></script>
</body>
</html>
''' % {"mail": EMAIL, "cold": COLDDIP, "heat": HEATDIP, "coldstore": COLDDIP_STORE, "heatstore": HEATDIP_STORE, "v": V, "vc": V_CONFIG}

GUIDE_CTA = ('''<aside class="guide-cta"><h2>⟦Ice Swim na zegarku Garmin§Ice Swim on your Garmin watch⟧</h2>
        <p>⟦Aplikacja Connect IQ dla pływaków lodowych: dystanse ICP, ekran bezpieczeństwa IWSA i korekta dystansu.§A Connect IQ app for ice swimmers: ICP distances, the IWSA safety screen and distance correction.⟧</p>
        <div class="btn-row">''' + store_btns("btn", ' data-gc-event="klik-poradnik-sklep"') + '''<a class="btn btn-ghost" href="{{link:home#notify}}">⟦Napisz do autora§Contact the author⟧</a></div></aside>''')

def prose(title_html, inner, crumb, cta=False):
    inner = inner + ("\n      " + GUIDE_CTA if cta else "")
    return '''  <main id="main">
    <div class="wrap prose">
      <p class="crumbs"><a href="{{link:home}}">Ice Swim</a> › %s</p>
      <h1>%s</h1>
%s
    </div>
  </main>
''' % (crumb, title_html, inner)

FOUR = '''<!DOCTYPE html>
<html lang="pl">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Ice Swim – nie znaleziono strony / page not found</title>
<meta name="robots" content="noindex"><meta name="theme-color" content="#04101d">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;text-align:center;background:radial-gradient(900px 500px at 80% 0,#14507a,transparent 60%),#04101d;color:#eaf8ff;font-family:system-ui,sans-serif;padding:24px}
h1{font-size:3rem;margin:0 0 8px}p{color:#93b4c9}a{display:inline-block;margin:6px;background:#6fd8ff;color:#03212f;font-weight:700;padding:12px 22px;border-radius:99px;text-decoration:none}</style></head>
<body><main><h1>Ice Swim</h1><p>Nie znaleziono strony. · This page does not exist.</p>
<p><a id="h" href="/">Strona główna</a><a id="e" href="/en/">English</a></p></main>
<script>/* działa na domenie głównej i w projekcie GitHub Pages (np. /IceSwim/) */
(function(){var seg=location.pathname.split("/")[1],base=(/\\.github\\.io$/.test(location.hostname)&&seg)?"/"+seg+"/":"/";document.getElementById("h").href=base;document.getElementById("e").href=base+"en/";})();</script></body></html>
'''

def build(BODY):
    for key, paths in PAGES.items():
        for lang, cur in paths.items():
            html = head(lang, key, cur) + header(lang) + BODY[key]() + footer()
            for tag, l in (("{{ALTPL}}", "pl"), ("{{ALTEN}}", "en")):
                html = html.replace(tag, pretty(relto(cur, PAGES[key][l])))
            html = render(html, lang, cur)
            out = ROOT / cur; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html, encoding="utf-8")
    (ROOT / "404.html").write_text(FOUR, encoding="utf-8")
    urls = []
    for key, paths in PAGES.items():
        def u(l): return SITE + pretty(paths[l]).replace("./", "")
        for lang in ("pl", "en"):
            urls.append('  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <xhtml:link rel="alternate" hreflang="pl" href="%s"/>\n    <xhtml:link rel="alternate" hreflang="en" href="%s"/>\n  </url>' % (u(lang), UPDATED, u("pl"), u("en")))
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /preview/\n\nSitemap: %ssitemap.xml\n" % SITE, encoding="utf-8")
    (ROOT / "site.webmanifest").write_text('''{
  "name": "Ice Swim",
  "short_name": "Ice Swim",
  "description": "Aplikacja Garmin Connect IQ dla pływaków lodowych.",
  "start_url": "./",
  "scope": "./",
  "display": "browser",
  "background_color": "#04101d",
  "theme_color": "#04101d",
  "lang": "pl",
  "icons": [
    { "src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
''', encoding="utf-8")
    (ROOT / ".nojekyll").write_text("")
    print("OK")
