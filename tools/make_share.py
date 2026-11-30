#!/usr/bin/env python3
"""Materiały dla klubów i grup: plakat A4 z kodem QR (PDF + PNG) oraz grafika 4:5 do postów — PL i EN.
Prawdziwe zrzuty z symulatora (Venu 2 Plus, v0.3.0). QR prowadzi na adres strony (SITE z tools/common.py).
Wynik: assets/posters/ice-swim-plakat-{pl,en}.{pdf,png}, assets/img/share/ice-swim-post-{pl,en}.jpg"""
import sys, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import segno
from playwright.sync_api import sync_playwright
from common import SITE
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT/"assets/img"; POS = ROOT/"assets/posters"; SH = IMG/"share"
POS.mkdir(parents=True, exist_ok=True); SH.mkdir(parents=True, exist_ok=True)
logo = (IMG/"logo.svg").read_text()
def qr_svg(url):
    q = segno.make(url, error="m", micro=False)
    n = q.symbol_size(scale=1, border=0)[0]; b = 3; d = ""
    for y, row in enumerate(q.matrix):
        for x, v in enumerate(row):
            if v: d += f"M{x+b},{y+b}h1v1h-1z"
    t = n + 2*b
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {t} {t}" shape-rendering="crispEdges"><rect width="{t}" height="{t}" fill="#fff"/><path d="{d}" fill="#04101d"/></svg>'
def sc(n): return (IMG/"screens"/f"{n}-venu.webp").as_uri()
TXT = {
 "pl": dict(sub="Pływanie lodowe na zegarku Garmin", url=SITE.replace("https://", ""),
   b=["Dystanse Ice Cup 25–1000 m, basen i otwarta woda", "Ekran bezpieczeństwa IWSA: kategoria, orientacyjny limit, wibracja przy 75% i 100%", "Korekta dystansu po pływaniu — GPS to tylko podpowiedź", "Rekordy PB wg dystansu, trybu i temperatury wody"],
   badge="Prototyp v0.3.0 · testy w symulatorze · wkrótce w Connect IQ Store", scan="Zeskanuj, żeby wejść na stronę",
   fine="Niezależna aplikacja — niepowiązana z Ice Cup Poland, IWSA ani Garmin. Zrzuty z symulatora Garmin, dane testowe. Nie jest wyrobem medycznym.",
   post="Ice Swim", post2="Dystanse Ice Cup, ekran bezpieczeństwa IWSA, korekta dystansu, rekordy PB.", post3="Prototyp · testy w symulatorze · wkrótce"),
 "en": dict(sub="Ice swimming on your Garmin watch", url=SITE.replace("https://", "") + "en/",
   b=["Ice Cup distances 25–1000 m, pool and open water", "IWSA safety screen: category, indicative limit, vibration at 75% and 100%", "Distance correction after the swim — GPS is only a hint", "Personal bests by distance, mode and water temperature"],
   badge="Prototype v0.3.0 · tested in the simulator · coming soon to Connect IQ Store", scan="Scan to open the website",
   fine="Independent app — not affiliated with Ice Cup Poland, IWSA or Garmin. Garmin simulator screenshots, test data (Polish interface). Not a medical device.",
   post="Ice Swim", post2="Ice Cup distances, IWSA safety screen, distance correction, personal bests.", post3="Prototype · tested in the simulator · coming soon")}
BASE = '''<meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;color:#eaf8ff;background:radial-gradient(900px 600px at 85% 0,#1d6a99 0,transparent 60%),radial-gradient(700px 500px at 0 100%,#0d3a5e 0,transparent 55%),#04101d;position:relative;overflow:hidden}
.lanes{position:absolute;inset:0;opacity:.14;background:repeating-linear-gradient(0deg,transparent 0 78px,#6fd8ff 78px 80px)}
.brand{display:flex;align-items:center;gap:16px;font-weight:850}.brand svg{width:72px;height:72px}
.circ{border-radius:50%;box-shadow:0 0 0 6px #1b2b3a,0 20px 40px rgba(0,0,0,.55)}
.badge{display:inline-block;border:1px solid rgba(111,216,255,.5);color:#6fd8ff;border-radius:99px;padding:8px 18px;font-weight:700}
</style>'''
def poster(t, qr):
    return BASE + f'''<style>body{{width:794px;height:1123px;padding:56px 60px}}.brand{{font-size:46px}}h1{{font-size:46px;line-height:1.08;margin:26px 0 8px;letter-spacing:-.03em}}
.row{{display:flex;justify-content:center;align-items:center;margin:26px 0 20px}}.row img:nth-child(1),.row img:nth-child(3){{width:180px;margin:0 -14px;position:relative}}.row img:nth-child(2){{width:262px;z-index:2;position:relative}}
ul{{font-size:21px;line-height:1.32;padding-left:26px;margin:0 0 18px}}li{{margin-bottom:6px}}
.qr{{display:flex;align-items:center;gap:26px;background:rgba(7,26,45,.8);border:1px solid rgba(111,216,255,.35);border-radius:22px;padding:16px}}.qr svg{{width:170px;height:170px;border-radius:10px;flex:none}}
.qr b{{font-size:26px;display:block}}.qr span{{font-size:22px;color:#6fd8ff}}.fine{{position:absolute;left:60px;right:60px;bottom:26px;font-size:13px;color:#7ea3b8}}.badge{{font-size:16px;margin-top:12px}}</style>
<div class="lanes"></div><div class="brand">{logo}Ice Swim</div><h1>{t["sub"]}</h1><span class="badge">{t["badge"]}</span>
<div class="row"><img class="circ" src="{sc("bezpieczenstwo")}"><img class="circ" src="{sc("plywanie")}"><img class="circ" src="{sc("pb")}"></div>
<ul>{"".join("<li>%s</li>" % b for b in t["b"])}</ul>
<div class="qr">{qr}<div><b>{t["scan"]}</b><span>{t["url"]}</span></div></div><div class="fine">{t["fine"]}</div>'''
def post(t):
    return BASE + f'''<style>body{{width:1080px;height:1350px;padding:80px}}.brand{{font-size:64px}}.brand svg{{width:104px;height:104px}}h1{{font-size:78px;line-height:1.05;margin:56px 0 16px;letter-spacing:-.035em}}
.row{{display:flex;justify-content:center;align-items:center;margin:48px 0}}.row img:nth-child(1),.row img:nth-child(3){{width:300px;margin:0 -20px}}.row img:nth-child(2){{width:430px;z-index:2;position:relative}}
p{{font-size:36px;color:#b9d7e8;margin:0 0 22px;line-height:1.35}}.badge{{font-size:26px}}.url{{position:absolute;left:80px;bottom:70px;font-size:34px;color:#6fd8ff;font-weight:700}}</style>
<div class="lanes"></div><div class="brand">{logo}{t["post"]}</div><h1>{t["sub"]}</h1><p>{t["post2"]}</p><span class="badge">{t["post3"]}</span>
<div class="row"><img class="circ" src="{sc("bezpieczenstwo")}"><img class="circ" src="{sc("plywanie")}"><img class="circ" src="{sc("pb")}"></div><div class="url">{t["url"]}</div>'''
def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for lang, t in TXT.items():
            ctx = b.new_context(viewport={"width": 794, "height": 1123}, device_scale_factor=2); pg = ctx.new_page()
            f = tmp/f"p-{lang}.html"; f.write_text(poster(t, qr_svg(SITE if lang == "pl" else SITE + "en/")), encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            pg.screenshot(path=str(POS/f"ice-swim-plakat-{lang}.png")); pg.pdf(path=str(POS/f"ice-swim-plakat-{lang}.pdf"), width="794px", height="1123px", print_background=True, page_ranges="1")
            ctx.close()
            ctx = b.new_context(viewport={"width": 1080, "height": 1350}); pg = ctx.new_page()
            f = tmp/f"s-{lang}.html"; f.write_text(post(t), encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            pg.screenshot(path=str(SH/f"ice-swim-post-{lang}.jpg"), type="jpeg", quality=82); ctx.close()
        b.close()
    print("share ok")
if __name__ == "__main__": main()
