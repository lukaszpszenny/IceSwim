#!/usr/bin/env python3
"""Krótki film promocyjny (~18 s) zrobiony z MAKIET ekranów (nie z symulatora) przez ffmpeg.
Wynik: assets/video/ice-swim-promo-{pl,en}.mp4 + plakat .jpg. Bez żadnych twierdzeń o wynikach/użytkownikach.
Gdy będą prawdziwe nagrania z symulatora, podmień te pliki (te same nazwy)."""
import pathlib, subprocess, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT/"assets/img"; VID = ROOT/"assets/video"; VID.mkdir(parents=True, exist_ok=True)
logo = (IMG/"logo.svg").read_text()
SC = {
 "pl": [("distance","venu","1","Wybierz dystans ICP","25–1000 m, z pamięcią ostatniego wyboru"),
        ("swim","venu","2","Płyń","Na basenie długości zaliczasz przyciskiem"),
        ("finish","venu","3","Koniec — czas zatrzymany","Wpisywanie na brzegu nie wydłuża Twojego czasu"),
        ("correct","fenix","4","Skoryguj dystans","GPS to podpowiedź — Ty ustawiasz faktyczny dystans"),
        ("temp","venu","5","Wpisz temperaturę wody","Krok 0,1 °C"),
        ("place","venu","6","Wybierz miejsce","Lista z ustawień w Garmin Connect Mobile"),
        ("summary","venu","7","Zapisz","Tempo i porównanie z poprzednim razem"),
        ("stats","fenix","8","Czas a temperatura","Statystyki z poprawionego dystansu · dane przykładowe")],
 "en": [("distance","venu","1","Pick an ICP distance","25–1000 m, remembers your last choice"),
        ("swim","venu","2","Swim","In the pool you count lengths with a button"),
        ("finish","venu","3","Finish — time stopped","Entering data on the shore doesn't add to your time"),
        ("correct","fenix","4","Correct the distance","GPS is a hint — you set the real distance"),
        ("temp","venu","5","Enter the water temperature","0.1 °C steps"),
        ("place","venu","6","Choose the place","List from the settings in Garmin Connect Mobile"),
        ("summary","venu","7","Save","Pace and comparison with your last time"),
        ("stats","fenix","8","Time vs temperature","Stats from the corrected distance · sample data")]}
TXT = {"pl": ("Pływanie lodowe na zegarku Garmin", "Wkrótce w Connect IQ", "Makiety ekranów — zrzuty z symulatora wkrótce"),
       "en": ("Ice swimming on your Garmin watch", "Coming soon to Connect IQ", "Screen mockups — simulator screenshots coming soon")}
CSS = '''body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;color:#eaf8ff;position:relative;
background:radial-gradient(900px 600px at 80% 20%,#1d6a99 0,transparent 60%),radial-gradient(800px 500px at 0% 100%,#0d3a5e 0,transparent 55%),#04101d}
.lanes{position:absolute;inset:0;opacity:.16;background:repeating-linear-gradient(0deg,transparent 0 70px,#6fd8ff 70px 72px)}
.brand{position:absolute;left:70px;top:48px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px}.brand svg{width:56px;height:56px}
.tag{position:absolute;right:36px;bottom:24px;font-size:16px;color:#7ea3b8}
.copy{position:absolute;left:70px;top:200px;width:580px}.num{display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:#6fd8ff;color:#03212f;font-size:34px;font-weight:850}
h1{font-size:54px;line-height:1.05;letter-spacing:-.03em;margin:22px 0 18px}p{font-size:28px;color:#9fc4d8;margin:0}
.w{position:absolute;right:50px;top:100px;width:520px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))}'''
def scene_html(lang, sc):
    n, kind, num, title, sub = sc
    return f'<style>{CSS}</style><div class="lanes"></div><div class="brand">{logo.replace("<svg ", "<svg ", 1)}Ice Swim</div><div class="copy"><span class="num">{num}</span><h1>{title}</h1><p>{sub}</p></div><img class="w" src="{(IMG/"screens"/f"{n}-{kind}-{lang}.webp").as_uri()}"><div class="tag">{TXT[lang][2]}</div>'
def card_html(lang, intro):
    t = TXT[lang]
    small = t[0] if intro else t[1]
    shot = "swim" if intro else "summary"
    big_logo = logo.replace("<svg ", '<svg style="width:140px;height:140px" ', 1)
    img = '<img style="position:absolute;right:70px;top:110px;width:520px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55))" src="%s">' % (IMG/"screens"/f"{shot}-venu-{lang}.webp").as_uri()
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
            D, X = 2.2, 0.4
            cmd = ["ffmpeg", "-y", "-loglevel", "error"]
            for f in frames: cmd += ["-loop", "1", "-framerate", "30", "-t", str(D), "-i", str(f)]
            fc = []; last = "[0:v]"
            for k in range(1, len(frames)):
                out = f"[v{k}]"
                fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={X}:offset={k*(D-X):.2f}{out}"); last = out
            cmd += ["-filter_complex", ";".join(fc), "-map", last, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "24", "-preset", "slow", "-movflags", "+faststart", "-an", str(VID/f"ice-swim-promo-{lang}.mp4")]
            subprocess.run(cmd, check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(frames[2]), "-q:v", "3", str(VID/f"ice-swim-promo-{lang}.jpg")], check=True)
        b.close()
    print("video ok")
if __name__ == "__main__": main()
