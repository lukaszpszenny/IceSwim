#!/usr/bin/env python3
"""Krótki film (~20 s) ze ZRZUTÓW z symulatora Garmin (Venu 2 Plus, v0.2.0), składany przez ffmpeg.
Wynik: assets/video/ice-swim-promo-{pl,en}.mp4 + plakat .jpg. Bez żadnych twierdzeń o wynikach/użytkownikach.
Zrzuty: assets/img/screens/*-venu.webp (tools/real_screens.py)."""
import pathlib, subprocess, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT/"assets/img"; VID = ROOT/"assets/video"; VID.mkdir(parents=True, exist_ok=True)
logo = (IMG/"logo.svg").read_text()
SC = {
 "pl": [("dystans","1","Wybierz dystans ICP","25–1000 m albo „bez celu”"),
        ("bezpieczenstwo","2","Ekran bezpieczeństwa IWSA","Kategoria z temperatury i orientacyjny limit czasu"),
        ("plywanie","3","Płyń","Czas, długości i tętno na żywo"),
        ("ostrzezenie75","4","Wibracja przy 75% limitu","Potem przy 100% i co minutę"),
        ("koniec","5","Zakończyć pływanie?","Zatrzymuje Twój czas — wpisywanie go nie wydłuża"),
        ("korekta","6","Skoryguj dystans","GPS to podpowiedź — Ty ustawiasz faktyczny dystans"),
        ("zapis","7","Zapisz albo wróć do pływania","Zapisz, edytuj, odrzuć lub wróć"),
        ("pb","8","Rekord PB w kategorii temperatury","Różnica do rekordu na tym dystansie"),
        ("statystyki","9","Statystyki","Najlepszy czas w każdej kategorii IWSA")],
 "en": [("dystans","1","Pick an ICP distance","25–1000 m or “no target”"),
        ("bezpieczenstwo","2","IWSA safety screen","Category from the temperature and an indicative time limit"),
        ("plywanie","3","Swim","Time, lengths and live heart rate"),
        ("ostrzezenie75","4","Vibration at 75% of the limit","Then at 100% and every minute"),
        ("koniec","5","Finish the swim?","Freezes your time — entering data doesn't extend it"),
        ("korekta","6","Correct the distance","GPS is a hint — you set the real distance"),
        ("zapis","7","Save or go back to swimming","Save, edit, discard or go back"),
        ("pb","8","PB in the temperature category","The gap to your record at this distance"),
        ("statystyki","9","Stats","Best time in each IWSA category")]}
TXT = {"pl": ("Pływanie lodowe na zegarku Garmin", "Prototyp v0.2.0 · wkrótce w Connect IQ", "Zrzuty z symulatora Garmin (Venu 2 Plus) · v0.2.0 · dane testowe · interfejs po polsku"),
       "en": ("Ice swimming on your Garmin watch", "Prototype v0.2.0 · coming soon to Connect IQ", "Garmin simulator screenshots (Venu 2 Plus) · v0.2.0 · test data · Polish interface")}
CSS = '''body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;color:#eaf8ff;position:relative;
background:radial-gradient(900px 600px at 80% 20%,#1d6a99 0,transparent 60%),radial-gradient(800px 500px at 0% 100%,#0d3a5e 0,transparent 55%),#04101d}
.lanes{position:absolute;inset:0;opacity:.16;background:repeating-linear-gradient(0deg,transparent 0 70px,#6fd8ff 70px 72px)}
.brand{position:absolute;left:70px;top:48px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px}.brand svg{width:56px;height:56px}
.tag{position:absolute;right:36px;bottom:24px;font-size:16px;color:#7ea3b8}
.copy{position:absolute;left:70px;top:200px;width:580px}.num{display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:#6fd8ff;color:#03212f;font-size:34px;font-weight:850}
h1{font-size:54px;line-height:1.05;letter-spacing:-.03em;margin:22px 0 18px}p{font-size:28px;color:#9fc4d8;margin:0}
.w{position:absolute;right:70px;top:150px;width:416px;border-radius:50%;box-shadow:0 0 0 8px #1b2b3a,0 30px 50px rgba(0,0,0,.6)}'''
def scene_html(lang, sc):
    n, num, title, sub = sc
    return f'<style>{CSS}</style><div class="lanes"></div><div class="brand">{logo}Ice Swim</div><div class="copy"><span class="num">{num}</span><h1>{title}</h1><p>{sub}</p></div><img class="w" src="{(IMG/"screens"/f"{n}-venu.webp").as_uri()}"><div class="tag">{TXT[lang][2]}</div>'
def card_html(lang, intro):
    t = TXT[lang]
    small = t[0] if intro else t[1]
    shot = "plywanie" if intro else "pb"
    big_logo = logo.replace("<svg ", '<svg style="width:140px;height:140px" ', 1)
    img = '<img style="position:absolute;right:90px;top:140px;width:440px;border-radius:50%%;box-shadow:0 0 0 8px #1b2b3a,0 30px 50px rgba(0,0,0,.6)" src="%s">' % (IMG/"screens"/f"{shot}-venu.webp").as_uri()
    return ('<style>%s</style><div class="lanes"></div><div style="position:absolute;left:70px;top:150px;width:640px">'
            '<div style="width:140px;height:140px">%s</div><h1 style="font-size:96px;margin:24px 0 14px">Ice Swim</h1><p style="font-size:34px">%s</p></div>%s<div class="tag">%s</div>') % (CSS, big_logo, small, img, t[2])
def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        for lang in ("pl", "en"):
            frames = []
            htmls = [card_html(lang, True)] + [scene_html(lang, s) for s in SC[lang]] + [card_html(lang, False)]
            for i, h in enumerate(htmls):
                hf = tmp/f"{lang}-{i}.html"; hf.write_text(f"<meta charset=\"utf-8\"><body>{h}</body>", encoding="utf-8"); pg.goto(hf.as_uri()); pg.wait_for_timeout(300)
                f = tmp/f"{lang}-{i}.png"; pg.screenshot(path=str(f)); frames.append(f)
            D, X = 2.1, 0.3
            cmd = ["ffmpeg", "-y", "-loglevel", "error"]
            for f in frames: cmd += ["-loop", "1", "-framerate", "30", "-t", str(D), "-i", str(f)]
            fc = []; last = "[0:v]"
            for k in range(1, len(frames)):
                out = f"[v{k}]"
                fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={X}:offset={k*(D-X):.2f}{out}"); last = out
            cmd += ["-filter_complex", ";".join(fc), "-map", last, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "29", "-preset", "slow", "-movflags", "+faststart", "-an", str(VID/f"ice-swim-promo-{lang}.mp4")]
            subprocess.run(cmd, check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(frames[3]), "-q:v", "3", str(VID/f"ice-swim-promo-{lang}.jpg")], check=True)
        b.close()
    print("video ok")
if __name__ == "__main__": main()
