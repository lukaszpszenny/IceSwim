#!/usr/bin/env python3
"""MAKIETY (mockups) ekranów Ice Swim — NIE są to prawdziwe zrzuty z symulatora.
Generuje SVG (assets/img/mockups-src/) i PNG/WebP (assets/img/screens/) dla okrągłych zegarków
w stylu Venu i fēnix, w wersjach PL i EN. Gdy pojawią się prawdziwe zrzuty (np. w
/workspace/ice-swim-app/media/), podmień pliki w assets/img/screens/ pod tymi samymi nazwami.
Uruchomienie:  python tools/mockups.py   (wymaga playwright + Chrome, patrz README)."""
import math, os, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT/"assets/img/mockups-src"; OUT = ROOT/"assets/img/screens"
SRC.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)

BG="#06121f"; ACC="#6fd8ff"; TXT="#eaf8ff"; MUT="#8fb0c4"; DEEP="#0d2a44"; OK="#7ff0c8"
FONT="Inter, 'Noto Sans', Arial, sans-serif"

def t(x,y,s,size=28,w=600,fill=TXT,anchor="middle",extra=""):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'
def pill(cx,cy,w,h,fill=ACC,stroke=None):
    s = f' stroke="{stroke}" stroke-width="3"' if stroke else ''
    return f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"{s}/>'
def circ_btn(cx,cy,label,r=34):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{DEEP}" stroke="{ACC}" stroke-opacity=".5" stroke-width="2"/>'+t(cx,cy+13,label,38,600,ACC)
def logo(cx,cy,s=1.0):
    # prosty znak: kryształ lodu nad falą
    g=f'<g transform="translate({cx},{cy}) scale({s})" fill="none" stroke="{ACC}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
    for a in (0,60,120):
        r=math.radians(a-90); g+=f'<line x1="{-28*math.cos(r):.1f}" y1="{-28*math.sin(r):.1f}" x2="{28*math.cos(r):.1f}" y2="{28*math.sin(r):.1f}"/>'
    g+=f'<path d="M-40 34 q10 -12 20 0 t20 0 t20 0 t20 0" stroke="{TXT}"/></g>'
    return g
def ring(frac,r=214):
    a=2*math.pi*frac; x=227+r*math.sin(a); y=227-r*math.cos(a); large=1 if frac>.5 else 0
    return (f'<circle cx="227" cy="227" r="{r}" fill="none" stroke="{DEEP}" stroke-width="8"/>'
            f'<path d="M227 {227-r} A{r} {r} 0 {large} 1 {x:.1f} {y:.1f}" fill="none" stroke="{ACC}" stroke-width="8" stroke-linecap="round"/>')

S = {  # nazwa -> {lang: svg group (współrzędne 454x454)}
}
def L(pl,en): return {"pl":pl,"en":en}

def screens(lang):
    P = lang=="pl"
    d = {}
    d["start"] = (logo(227,108,1.05)+t(227,198,"Ice Swim",44,800)+
        pill(227,258,250,58)+t(227,277,"Basen" if P else "Pool",30,700,"#03202e")+
        pill(227,330,250,58,DEEP,ACC)+t(227,349,"Otwarta woda" if P else "Open water",28,600,TXT)+
        t(227,405,"Statystyki ▾" if P else "Stats ▾",22,500,MUT))
    d["pool"] = (t(227,98,"Długość basenu" if P else "Pool length",26,500,MUT)+
        t(227,252,"25 m",80,800,ACC)+
        t(227,310,"25 · 50 · własna" if P else "25 · 50 · custom",24,500,MUT)+
        circ_btn(64,225,"−")+circ_btn(390,225,"+")+
        pill(227,372,170,50)+t(227,390,"OK ▸",26,700,"#03202e"))
    d["distance"] = (t(227,88,"Dystans ICP" if P else "ICP distance",26,500,MUT)+
        t(227,148,"100 m",34,500,MUT)+
        pill(227,236,280,124,DEEP,ACC)+t(227,246,"250 m",62,800,ACC)+
        t(227,282,"endurance" ,22,500,MUT)+
        t(227,345,"500 m",34,500,MUT)+t(227,380,"750 · 1000 ▾",22,500,"#4f7088"))
    d["swim"] = (ring(.62)+t(227,106,("BASEN · 250 m" if P else "POOL · 250 m"),24,600,MUT)+
        t(227,238,"03:12",104,800,TXT)+
        t(227,298,("Długości 6 / 10" if P else "Lengths 6 / 10"),30,600,ACC)+
        t(227,346,"150 m",28,500,MUT)+t(227,392,("▲ długość" if P else "▲ lap"),20,500,"#4f7088"))
    d["finish"] = (t(227,100,"Koniec" if P else "Finish",30,700,ACC)+
        t(227,150,"Czas zatrzymany" if P else "Time stopped",22,500,MUT)+
        t(227,255,"3:48",110,800,TXT)+
        t(227,310,("10 długości" if P else "10 lengths"),28,600,MUT)+
        pill(227,373,230,50,DEEP,ACC)+t(227,391,("Dalej ▸ korekta" if P else "Next ▸ correct"),22,600,TXT))
    d["correct"] = (t(227,96,"Dystans" if P else "Distance",26,500,MUT)+
        t(227,238,"250 m",70,800,ACC)+
        circ_btn(62,225,"−5",32)+circ_btn(392,225,"+5",32)+
        t(227,292,("zegarek GPS: 287 m" if P else "watch GPS: 287 m"),24,500,MUT)+
        t(227,326,("ustaw faktyczny" if P else "set the real one"),22,500,MUT)+
        pill(227,382,150,46)+t(227,399,"OK",26,700,"#03202e"))
    d["temp"] = (t(227,96,"Temperatura wody" if P else "Water temperature",26,500,MUT)+
        t(227,242,("2,4 °C" if P else "2.4 °C"),66,800,ACC)+
        circ_btn(62,225,"−")+circ_btn(392,225,"+")+
        t(227,298,("krok 0,1 °C" if P else "step 0.1 °C"),24,500,MUT)+
        pill(227,372,150,46)+t(227,389,"OK",26,700,"#03202e"))
    names=[("Zalew – plaża","Lake – beach"),("Jezioro – pomost","Lake – jetty"),("Basen miejski","City pool")]
    d["place"] = (t(227,92,"Miejsce" if P else "Place",26,500,MUT)+
        pill(227,172,300,64,DEEP,ACC)+t(227,184,names[0][0 if P else 1],30,700,ACC)+
        t(227,262,names[1][0 if P else 1],28,500,MUT)+t(227,320,names[2][0 if P else 1],28,500,MUT)+
        t(227,382,("▼ więcej w Ustawieniach" if P else "▼ more in Settings"),20,500,"#4f7088"))
    d["summary"] = (t(227,92,("Zapisano ✓" if P else "Saved ✓"),28,700,OK)+
        t(227,160,"250 m",42,800,TXT)+t(227,248,"3:48",80,800,ACC)+
        t(227,284,("1:31 /100 m" if P else "1:31 /100 m"),28,600,TXT)+
        t(227,324,("2,4 °C · Zalew – plaża" if P else "2.4 °C · Lake – beach"),24,500,MUT)+
        t(227,364,("−0:06 vs ostatnio" if P else "−0:06 vs last time"),24,600,OK))
    # wykres czas vs temperatura
    pts=[(1.0,252),(1.8,247),(2.4,228),(3.1,236),(4.0,229),(4.6,221),(5.8,216),(6.7,213)]
    x0,x1,y0,y1=96,358,330,176
    def px(tp): return x0+(tp-0.5)/(7.5-0.5)*(x1-x0)
    def py(sec): return y0+(sec-205)/(260-205)*(y1-y0)*-1*-1 if False else y1+(sec-205)/(260-205)*(y0-y1)
    ch=f'<line x1="{x0}" y1="{y0+6}" x2="{x1+10}" y2="{y0+6}" stroke="{MUT}" stroke-opacity=".5"/><line x1="{x0-6}" y1="{y1-10}" x2="{x0-6}" y2="{y0+6}" stroke="{MUT}" stroke-opacity=".5"/>'
    for tp in (2,4,6): ch+=t(px(tp),y0+34,str(tp),18,500,MUT)
    for i,(tp,sec) in enumerate(pts):
        cur = i==2
        ch+=f'<circle cx="{px(tp):.1f}" cy="{py(sec):.1f}" r="{9 if cur else 6}" fill="{ACC if cur else "#3b8fb0"}"/>'
    ch+=t(x1+22,y0+34,"°C",18,500,MUT)
    d["stats"] = (t(227,92,"250 m: czas vs temp." if P else "250 m: time vs temp.",24,600,MUT)+ch+
        t(227,137,("dziś: 3:48 przy 2,4 °C" if P else "today: 3:48 at 2.4 °C"),22,600,ACC)+
        t(227,400,("przykładowe dane" if P else "sample data"),18,500,"#4f7088"))
    return d

def wrap_screen(inner):
    return (f'<defs><clipPath id="c"><circle cx="227" cy="227" r="227"/></clipPath>'
            f'<radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#0d2a44"/><stop offset="1" stop-color="{BG}"/></radialGradient></defs>'
            f'<g clip-path="url(#c)"><rect width="454" height="454" fill="url(#bg)"/>{inner}</g>')

def watch(inner, kind):
    W=640; c=W/2
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" width="{W}" height="{W}">'
    s+=('<defs><linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9aa7b2"/><stop offset=".5" stop-color="#3b434b"/><stop offset="1" stop-color="#8a97a2"/></linearGradient>'
        '<linearGradient id="btn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#58626b"/><stop offset="1" stop-color="#9aa7b2"/></linearGradient></defs>')
    if kind=="venu":
        s+=f'<rect x="{W-42}" y="{c-70}" width="24" height="70" rx="8" fill="url(#btn)"/>'
        s+=f'<rect x="{W-34}" y="{c+30}" width="14" height="46" rx="6" fill="#2d343b"/>'
        s+=f'<circle cx="{c}" cy="{c}" r="290" fill="url(#rim)"/><circle cx="{c}" cy="{c}" r="280" fill="#0a0d11"/>'
        s+=f'<circle cx="{c}" cy="{c}" r="246" fill="#000"/>'
    else:
        for y in (c-110,c-10,c+90):
            s+=f'<rect x="{W-40}" y="{y}" width="26" height="46" rx="8" fill="url(#btn)"/>'
        for y in (c-70,c+30):
            s+=f'<rect x="14" y="{y}" width="26" height="46" rx="8" fill="url(#btn)"/>'
        s+=f'<circle cx="{c}" cy="{c}" r="296" fill="#222a31"/><circle cx="{c}" cy="{c}" r="288" fill="url(#rim)"/><circle cx="{c}" cy="{c}" r="262" fill="#14191e"/>'
        for i in range(60):
            a=math.radians(i*6); r1,r2=(240,258) if i%5==0 else (248,258)
            s+=f'<line x1="{c+r1*math.sin(a):.1f}" y1="{c-r1*math.cos(a):.1f}" x2="{c+r2*math.sin(a):.1f}" y2="{c-r2*math.cos(a):.1f}" stroke="#7d8892" stroke-width="{3 if i%5==0 else 1.5}"/>'
        s+=f'<circle cx="{c}" cy="{c}" r="236" fill="#000"/>'
    s+=f'<g transform="translate({c-227},{c-227})">{wrap_screen(inner)}</g>'
    # delikatny refleks szkła
    s+=f'<path d="M{c-200} {c-120} A230 230 0 0 1 {c+60} {c-215}" stroke="#fff" stroke-opacity=".08" stroke-width="22" fill="none" stroke-linecap="round"/>'
    return s+'</svg>'

def main():
    from playwright.sync_api import sync_playwright
    jobs=[]
    for lang in ("pl","en"):
        for name,inner in screens(lang).items():
            for kind in ("venu","fenix"):
                fn=f"{name}-{kind}-{lang}"
                (SRC/f"{fn}.svg").write_text(watch(inner,kind),encoding="utf-8"); jobs.append(fn)
    from PIL import Image
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=b.new_page(viewport={"width":640,"height":640},device_scale_factor=1.25)
        for fn in jobs:
            svg=(SRC/f"{fn}.svg").read_text(encoding="utf-8")
            pg.set_content(f'<body style="margin:0;background:transparent">{svg}</body>')
            png=OUT/f"{fn}.png"; pg.screenshot(path=str(png),omit_background=True,clip={"x":0,"y":0,"width":640,"height":640})
            im=Image.open(png); im.save(OUT/f"{fn}.webp",quality=88,method=6); png.unlink()
        b.close()
    print(len(jobs),"mockups")
if __name__=="__main__": main()
