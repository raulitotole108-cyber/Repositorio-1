"""46-50 · Vídeos de Flow (Ivana en 4 colores) para redes, con texto en pantalla arriba (nunca encima del vestido)
y su sonido original. Datos reales: 62,99 € en todos los colores, envío gratis, 5-8 días hábiles, pedrería
termofijada y totalmente forrado (de la ficha). Uso: python3 hacer_videos_14.py"""
import subprocess
from PIL import Image
import hacer_videos_7 as h7
from hacer_videos import fuente, ease, F_BOLD, W, H, FPS, SALIDA
from hacer_videos_2 import F_BLACK
U = "/root/.claude/uploads/0bc9e9eb-c9df-5054-b091-9c11860b69cf/"
B, T, R = (255, 255, 255), h7.TINTA, h7.ROJO
FIN = [("Ivana · 62,99 €", 64, B, T), ("4 colores · Envío gratis", 40, T, B)]
VIDEOS = [
    ("d8efa4e2-422151030_1797455228086310.mp4", "46-ivana-giro-colores", [
        (0.0, 5.4, [("¿Con cuál te quedas?", 66, B, T, "👇")]),
        (5.4, 8.0, FIN)]),
    ("aa5007dd-161898935_1797455060169968.mp4", "47-ivana-etiqueta-grupo", [
        (0.0, 1.0, [("Etiqueta a tu grupo", 66, B, T, "👇")]),
        (1.0, 2.0, [("La que brilla", 66, B, T, "✨")]),
        (2.0, 3.0, [("La elegante", 66, B, T, "💚")]),
        (3.0, 4.0, [("La que lía", 66, B, T, "🍷")]),
        (4.0, 5.0, [("La misteriosa", 66, B, T, "🖤")]),
        (5.0, 8.0, FIN)]),
    ("b142bc16-981099406_1797456497656970.mp4", "48-ivana-llegara-a-tiempo", [
        (0.0, 1.75, [("¿Llegará a tiempo", 66, B, T), ("para Nochevieja?", 66, B, T, "😰")]),
        (1.75, 5.0, [("Recíbelo en 5-8 días hábiles", 52, B, T, "📦")]),
        (5.0, 8.0, [("Ivana · 62,99 €", 64, B, T), ("Envío gratis · 30 días de cambio", 38, T, B)])]),
    ("5cc01eb7-673092667_1797456493146958.mp4", "49-tatiana-tres-noches", [
        (0.0, 1.0, [("1 vestido · 3 noches", 66, B, T, "✨")]),
        (1.0, 2.96, [("Boda de noche", 60, B, T)]),
        (2.96, 5.0, [("Gala", 60, B, T)]),
        (5.0, 8.0, [("Noche de fiesta", 60, B, T, "🥂"), ("Tatiana · 62,99 €", 44, T, B)])]),
    ("9224ac8b-726039332_1797456503163114.mp4", "50-ivana-asmr-pedreria", [
        (0.0, 2.0, [("Sube el volumen", 66, B, T, "🔊")]),
        (2.0, 6.0, [("Pedrería termofijada", 56, B, T, "✨"), ("Totalmente forrado: no pica", 40, T, B)]),
        (6.0, 8.0, FIN)]),
]

def capa(t, segs):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for t0, t1, lineas in segs:
        if t0 <= t < t1:
            a = min(ease((t - t0) / 0.18) if t0 > 0 else 1.0, 1.0 if t1 >= 8.0 else min(1.0, (t1 - t) / 0.12))
            y = 210
            for ln in lineas:
                txt, tam, fondo, color = ln[:4]
                emo = ln[4] if len(ln) > 4 else None
                y = h7.rotulo(c, y, txt, fuente(F_BLACK if tam >= 50 else F_BOLD, tam), fondo, color, a,
                              pad=(30, 14) if tam >= 50 else (24, 12), emo=emo)
    return c

def hacer(src, nombre, segs):
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", U + src, "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{nombre}-9x16.mp4"
    esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-i", U + src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium",
                            "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n, tam = 0, W * H * 3
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        fr = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
        fr.alpha_composite(capa(n / FPS, segs))
        esc.stdin.write(fr.convert("RGB").tobytes()); n += 1
    esc.stdin.close(); esc.wait(); lee.wait()
    print(out.name, f"{n / FPS:.1f} s")

if __name__ == "__main__":
    for v in VIDEOS:
        hacer(*v)
