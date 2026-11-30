#!/usr/bin/env python3
"""Krótka pętla (~9 s, kwadrat 480 px) do hero na telefonach: prawdziwe zrzuty z symulatora Garmin (Venu 2 Plus, v0.2.0),
płynne przejścia, ostatnia klatka = pierwsza (bez skoku przy zapętleniu). Wynik: assets/video/ice-swim-loop.mp4 + .jpg (plakat)."""
import pathlib, subprocess, tempfile
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT/"assets/img/screens"; VID = ROOT/"assets/video"; VID.mkdir(parents=True, exist_ok=True)
NAMES = ["temperatura", "bezpieczenstwo", "plywanie", "ostrzezenie75", "koniec", "pb"]
S, W = 480, 372
def frame(name, tmp):
    bg = Image.new("RGB", (S, S), "#04101d"); d = ImageDraw.Draw(bg)
    for y in range(0, S, 60): d.line([(0, y), (S, y)], fill="#0a2238", width=2)
    im = Image.open(IMG/f"{name}-venu.webp").convert("RGBA").resize((W, W), Image.LANCZOS)
    ring = Image.new("RGBA", (W + 20, W + 20), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, W + 19, W + 19], fill="#1b2b3a")
    o = (S - W - 20) // 2; bg.paste(ring, (o, o), ring); bg.paste(im, (o + 10, o + 10), im)
    f = tmp/f"{name}.png"; bg.save(f); return f
def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); seq = NAMES + [NAMES[0]]; fr = [frame(n, tmp) for n in seq]
    D, X = 1.7, 0.4; cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for f in fr: cmd += ["-loop", "1", "-framerate", "24", "-t", str(D), "-i", str(f)]
    fc, last = [], "[0:v]"
    for k in range(1, len(fr)):
        fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={X}:offset={k*(D-X):.2f}[v{k}]"); last = f"[v{k}]"
    cmd += ["-filter_complex", ";".join(fc), "-map", last, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "30", "-preset", "slow", "-movflags", "+faststart", "-an", str(VID/"ice-swim-loop.mp4")]
    subprocess.run(cmd, check=True)
    Image.open(fr[2]).convert("RGB").save(VID/"ice-swim-loop.jpg", quality=80)
    print("loop ok")
if __name__ == "__main__": main()
