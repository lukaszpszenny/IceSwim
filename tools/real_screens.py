#!/usr/bin/env python3
"""Zrzuty z SYMULATORA Garmin (Ice Swim v0.3.0) -> okrągłe WebP dla strony.
Źródło: /workspace/ice-swim-app/media/{venu2plus,fenix7}/NN_nazwa.png (416 px i 260 px).
Wynik: assets/img/screens/<nazwa>-venu.webp i <nazwa>-fenix.webp (okrągła maska alfa).
UI na zrzutach jest po polsku (strona EN pokazuje te same zrzuty)."""
import pathlib
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parent.parent
MEDIA = pathlib.Path("/workspace/ice-swim-app/media"); OUT = ROOT/"assets/img/screens"; OUT.mkdir(parents=True, exist_ok=True)
SCREENS = {  # nazwa -> plik źródłowy
 "home": "01_home", "rodzaj": "02_rodzaj", "dystans": "04_dystans", "temperatura": "06_temperatura",
 "bezpieczenstwo": "08_bezpieczenstwo", "plywanie": "11_plywanie-dlugosci", "ostrzezenie75": "12_plywanie-ostrzezenie-75",
 "limit": "13_plywanie-limit-iwsa", "koniec": "14_koniec-pytanie", "korekta": "16_korekta-ustawiona", "zapis": "19_zapis",
 "pb": "20_podsumowanie-pb", "free-historia": "36_free-historia-5", "pro-blokada": "38_free-statystyki-zablokowane", "pro-odblokowane": "40_pro-odblokowane-kodem-klubowym", "historia": "22_historia", "jednostki-f": "44_jednostki-f-bezpieczenstwo", "statystyki": "25_statystyki-szczegoly", "ow": "34_ow-plywanie",
}
def circ(im):
    im = im.convert("RGBA"); s = im.size[0]
    m = Image.new("L", (s * 4, s * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, s * 4 - 1, s * 4 - 1), fill=255)
    im.putalpha(m.resize((s, s), Image.LANCZOS)); return im
for name, src in SCREENS.items():
    for dev, kind in (("venu2plus", "venu"), ("fenix7", "fenix")):
        im = Image.open(MEDIA/dev/f"{src}.png"); circ(im).save(OUT/f"{name}-{kind}.webp", quality=84, method=6)
print(len(SCREENS) * 2, "obrazów")
