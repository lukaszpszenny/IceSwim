#!/usr/bin/env python3
"""Ikony, favicon i obraz OG dla Ice Swim (z assets/img/logo.svg i zrzutów ekranu aplikacji)."""
import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent; IMG=ROOT/"assets/img"
logo=(IMG/"logo.svg").read_text()
def og_html(lang):
    P=lang=="pl"
    watch=IMG/"screens"/f"plywanie-venu.webp"
    watch2=IMG/"screens"/f"bezpieczenstwo-fenix.webp"
    return f'''<meta charset="utf-8"><body style="margin:0;width:1200px;height:630px;overflow:hidden;font-family:Inter,sans-serif;color:#eaf8ff;
    background:radial-gradient(900px 500px at 85% 20%,#1d6a99 0,transparent 60%),radial-gradient(700px 500px at 0% 100%,#0d3a5e 0,transparent 55%),#04101d;position:relative">
    <div style="position:absolute;inset:0;opacity:.18;background:repeating-linear-gradient(0deg,transparent 0 58px,#6fd8ff 58px 60px)"></div>
    <div style="position:absolute;left:70px;top:64px;display:flex;align-items:center;gap:18px"><div style="width:84px;height:84px">{logo.replace('<svg ','<svg style="width:84px;height:84px" ',1)}</div><b style="font-size:34px;letter-spacing:-.02em">Ice Swim</b></div>
    <div style="position:absolute;left:70px;top:190px;width:560px">
      <div style="font-size:54px;line-height:1.08;font-weight:800;letter-spacing:-.03em">{"Pływanie lodowe na zegarku Garmin" if P else "Ice swimming on your Garmin watch"}</div>
      <div style="margin-top:22px;font-size:24px;color:#9fc4d8">{"Dystanse Ice Cup, korekta dystansu, temperatura wody, miejsce i statystyki." if P else "Ice Cup distances, distance correction, water temperature, place and stats."}</div>
      <div style="margin-top:34px;display:inline-block;padding:12px 24px;border-radius:99px;border:2px solid #6fd8ff;color:#6fd8ff;font-size:24px;font-weight:700">{"Aplikacja Connect IQ · wersja 1.0" if P else "Connect IQ app · version 1.0"}</div></div>
    <img src="{watch2.as_uri()}" style="position:absolute;right:290px;top:190px;width:300px;transform:rotate(-6deg);border-radius:50%;box-shadow:0 0 0 6px #1b2b3a">
    <img src="{watch.as_uri()}" style="position:absolute;right:30px;top:220px;width:350px;transform:rotate(5deg);border-radius:50%;box-shadow:0 0 0 8px #1b2b3a">
    <div style="position:absolute;right:30px;bottom:18px;font-size:15px;color:#7ea3b8">{"zrzuty ekranu aplikacji" if P else "app screenshots"}</div></body>'''
def main():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=b.new_page(viewport={"width":512,"height":512})
        svg_block=logo.replace("<svg ",'<svg style="display:block" ',1)
        pg.set_content('<body style="margin:0;background:transparent">'+svg_block+'</body>')
        pg.screenshot(path=str(IMG/"icon-512.png"),omit_background=True)
        big=Image.open(IMG/"icon-512.png").convert("RGBA")
        big.resize((192,192),Image.LANCZOS).save(IMG/"icon-192.png")
        big.resize((180,180),Image.LANCZOS).save(IMG/"apple-touch-icon.png")
        big.resize((32,32),Image.LANCZOS).save(IMG/"favicon-32.png")
        big.save(IMG/"favicon.ico",sizes=[(16,16),(32,32),(48,48)])
        big.resize((72,72),Image.LANCZOS).save(IMG/"logo.webp",quality=90)
        for lang in ("pl","en"):
            pg2=b.new_page(viewport={"width":1200,"height":630}); tf=ROOT/f"preview/_og-{lang}.html"; tf.write_text(og_html(lang),encoding="utf-8"); pg2.goto(tf.as_uri()); pg2.wait_for_timeout(500)
            pg2.screenshot(path=str(IMG/f"og-{lang}.jpg"),type="jpeg",quality=88); pg2.close(); tf.unlink()
        b.close()
main()
