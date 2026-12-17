"""51-52 · Anuncios de Mireia (blusa de encaje, 29,99 €) generados en Flow, con rótulos y en 9:16 y 4:5.
Datos reales de la ficha: encaje en escote y mangas, puños elásticos, caída suelta, 3 colores, S a 3XL,
envío gratis, 30 días de cambio. NAVIDAD10 vale hasta el 31/12. Uso: python3 hacer_videos_15.py"""
import subprocess
from PIL import Image
import hacer_videos_7 as h7
from hacer_videos import fuente, ease, F_BOLD, W, H, FPS, SALIDA
from hacer_videos_2 import F_BLACK
U = "/root/.claude/uploads/0bc9e9eb-c9df-5054-b091-9c11860b69cf/"
B, T = (255, 255, 255), h7.TINTA
FIN = [("Mireia · 29,99 €", 64, B, T), ("Envío gratis · 30 días de cambio", 38, T, B),
       ("10 % extra con NAVIDAD10", 38, T, B)]
VIDEOS = [
    ("4e2f9bbb-844872080_1797530232405608.mp4", "51-mireia-fotos-cena", [
        (0.0, 1.5, [("¿Odias tus fotos", 66, B, T), ("de la cena?", 66, B, T, "📸")]),
        (1.5, 3.0, [("Encaje floral en el escote", 54, B, T)]),
        (3.0, 4.46, [("Mangas de encaje", 58, B, T), ("con puños elásticos", 40, T, B)]),
        (4.46, 6.5, [("Caída suelta: no marca", 56, B, T)]),
        (6.5, 8.0, FIN)]),
    ("ed7e939a-651419013_1797531736594550.mp4", "52-mireia-brazos", [
        (0.0, 1.5, [("Adiós a la chaqueta", 66, B, T, "👋")]),
        (1.5, 2.96, [("Encaje que cubre", 60, B, T), ("sin agobiar", 60, B, T)]),
        (2.96, 4.5, [("Puños elásticos", 58, B, T)]),
        (4.5, 6.42, [("3 colores · S a 3XL", 56, B, T)]),
        (6.42, 8.0, FIN)]),
]
FORMATOS = {"9x16": (1920, 210, 1470), "4x5": (1350, 1120, 1060)}  # alto, y rótulos, y del cierre

def capa(t, segs, alto, y0, yf):
    c = Image.new("RGBA", (W, alto), (0, 0, 0, 0))
    for t0, t1, lineas in segs:
        if t0 <= t < t1:
            a = min(ease((t - t0) / 0.18) if t0 > 0 else 1.0, 1.0 if t1 >= 8.0 else min(1.0, (t1 - t) / 0.12))
            y = yf if t1 >= 8.0 else y0
            for ln in lineas:
                txt, tam, fondo, color = ln[:4]
                emo = ln[4] if len(ln) > 4 else None
                y = h7.rotulo(c, y, txt, fuente(F_BLACK if tam >= 50 else F_BOLD, tam), fondo, color, a,
                              pad=(30, 14) if tam >= 50 else (24, 12), emo=emo)
    return c

def hacer(src, nombre, segs, fmt):
    alto, y0, yf = FORMATOS[fmt]
    vf = f"fps={FPS},scale={W}:{H}:flags=lanczos" + (f",crop={W}:{alto}:0:{(H-alto)//2}" if alto != H else "")
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", U + src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    out = SALIDA / f"{nombre}-{fmt}.mp4"
    esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{alto}",
                            "-r", str(FPS), "-i", "-", "-i", U + src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                            "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                            "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n, tam = 0, W * alto * 3
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        fr = Image.frombytes("RGB", (W, alto), buf).convert("RGBA")
        fr.alpha_composite(capa(n / FPS, segs, alto, y0, yf))
        esc.stdin.write(fr.convert("RGB").tobytes()); n += 1
    esc.stdin.close(); esc.wait(); lee.wait()
    print(out.name, f"{n / FPS:.1f} s")

if __name__ == "__main__":
    for v in VIDEOS:
        for f in FORMATOS:
            hacer(*v, f)
