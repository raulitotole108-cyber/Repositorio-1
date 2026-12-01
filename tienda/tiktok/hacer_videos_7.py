"""21 · Ivana dorado sobre el vídeo original del proveedor (sin marca), con la marca Ines Olmedo y textos de venta.
Estructura de impulso: DOLOR («¿Nochevieja y aún sin vestido?») -> la prenda como solución (pedrería, un hombro,
drapeado que estiliza: todo de la ficha) -> oferta y urgencia REALES (-40 %, 74,90 € antes 125,90 €, Black Friday
hasta el 6/12) -> garantía (envío gratis, 30 días) -> llamada a la acción. Sin audio: el sonido se pone en la app.
Uso: python3 hacer_videos_7.py <video_origen.mp4>"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
from hacer_videos import W, H, FPS, fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, back, precio

EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
ROJO = (200, 16, 46)
TINTA = (20, 18, 16)

def emoji(c, alto):
    lienzo = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(lienzo).text((0, 0), c, font=fuente(EMOJI, 109), embedded_color=True)
    lienzo = lienzo.crop(lienzo.getbbox())
    return lienzo.resize((int(lienzo.width * alto / lienzo.height), alto), Image.LANCZOS)

LOGO = Image.open(LOGO_N).convert("RGBA")
LOGO = LOGO.resize((520, int(LOGO.height * 460 / LOGO.width)), Image.LANCZOS)
_sombra = Image.new("RGBA", (LOGO.width + 40, LOGO.height + 40), (0, 0, 0, 0))
_sombra.paste((255, 255, 255, 170), (20, 20), LOGO)
SOMBRA_LOGO = _sombra.filter(ImageFilter.GaussianBlur(8))

def rotulo(capa, y, txt, f, fondo, color, a, pad=(30, 16), radio=18, emo=None):
    """Rótulo tipo TikTok: caja redondeada con texto centrado; 'a' (0-1) anima entrada."""
    if a <= 0:
        return y
    d = ImageDraw.Draw(capa)
    w = d.textlength(txt, font=f)
    ew = 0
    if emo:
        e = emoji(emo, int(f.size * 0.95)); ew = e.width + 12
    bb = f.getbbox("ÁHgy")
    alto = bb[3] - bb[1] + 2 * pad[1]
    s = max(0.2, back(a))
    x0 = (W - (w + ew + 2 * pad[0])) / 2
    dy = int((1 - min(a * 1.4, 1)) * 30)
    al = int(255 * min(1, a * 1.6))
    d.rounded_rectangle((x0, y + dy, x0 + w + ew + 2 * pad[0], y + dy + alto), radius=radio, fill=fondo + (int(al * 0.96),))
    d.text((x0 + pad[0], y + dy + pad[1] - bb[1]), txt, font=f, fill=color + (al,))
    if emo:
        capa.alpha_composite(e, (int(x0 + pad[0] + w + 12), int(y + dy + pad[1] - 2)))
    return y + alto + 12

def tachado(capa, y, txt, f, color, a):
    if a <= 0:
        return
    d = ImageDraw.Draw(capa)
    w = d.textlength(txt, font=f)
    x = (W - w) / 2
    al = int(255 * a)
    d.text((x + 2, y + 2), txt, font=f, fill=(0, 0, 0, int(al * 0.5)))
    d.text((x, y), txt, font=f, fill=color + (al,))
    bb = f.getbbox(txt)
    ym = y + (bb[1] + bb[3]) / 2
    d.line((x - 6, ym, x + w + 6, ym), fill=ROJO + (al,), width=5)

def capa_textos(t, total):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # marca siempre arriba
    # marca en una banda crema justo encima de los rótulos (nunca tapa la cara)
    d0 = ImageDraw.Draw(c)
    x0, y0 = (W - LOGO.width) // 2 - 34, 1030
    d0.rounded_rectangle((x0, y0, x0 + LOGO.width + 68, y0 + LOGO.height + 32), radius=(LOGO.height + 32) // 2, fill=(246, 241, 234, 235))
    c.alpha_composite(LOGO, ((W - LOGO.width) // 2, y0 + 16))
    Y = 1180
    # 1 · gancho: el dolor (0 - 3,0 s). Visible desde el primer fotograma.
    if t < 3.0:
        a = 1.0 if t < 2.7 else 1 - (t - 2.7) / 0.3
        y = rotulo(c, Y, "¿Nochevieja y aún", fuente(F_BLACK, 70), (255, 255, 255), TINTA, a)
        rotulo(c, y, "sin vestido?", fuente(F_BLACK, 70), (255, 255, 255), TINTA, a, emo="😩")
    # 2 · la solución (3,0 - 6,2 s)
    elif t < 6.2:
        a = ease((t - 3.0) / 0.35) if t < 5.9 else 1 - (t - 5.9) / 0.3
        y = rotulo(c, Y, "Pedrería que brilla", fuente(F_BLACK, 66), (255, 255, 255), TINTA, a)
        y = rotulo(c, y, "toda la noche", fuente(F_BLACK, 66), (255, 255, 255), TINTA, a, emo="✨")
        a2 = ease((t - 3.6) / 0.35) if t < 5.9 else a
        rotulo(c, y + 6, "Un hombro · drapeado que estiliza", fuente(F_MED, 38), TINTA, (255, 255, 255), a2, pad=(24, 12))
    # 3 · oferta y urgencia reales (6,2 - 9,4 s)
    elif t < 9.4:
        a = ease((t - 6.2) / 0.3) if t < 9.1 else 1 - (t - 9.1) / 0.3
        y = rotulo(c, Y - 40, "BLACK FRIDAY  -40 %", fuente(F_BLACK, 52), ROJO, (255, 255, 255), a, pad=(28, 14))
        y = rotulo(c, y + 4, precio(74.90), fuente(F_BLACK, 104), (255, 255, 255), TINTA, ease((t - 6.45) / 0.3) * (a if t >= 9.1 else 1), pad=(34, 10), radio=22)
        y2 = rotulo(c, y + 2, "antes " + precio(125.90), fuente(F_BOLD, 42), (255, 255, 255), (120, 112, 104), ease((t - 6.8) / 0.3) * (a if t >= 9.1 else 1), pad=(24, 10))
        if t > 6.9:
            d = ImageDraw.Draw(c); f = fuente(F_BOLD, 42); w = d.textlength("antes " + precio(125.90), font=f)
            ym = y + 2 + 10 + 24
            d.line(((W - w) / 2 - 4, ym, (W + w) / 2 + 4, ym), fill=ROJO + (int(255 * (a if t >= 9.1 else 1)),), width=5)
        rotulo(c, y2 + 2, "Solo hasta el 6 de diciembre", fuente(F_BOLD, 38), TINTA, (255, 255, 255), ease((t - 7.2) / 0.3) * (a if t >= 9.1 else 1), pad=(24, 12))
    # 4 · garantía y llamada a la acción (9,4 s - final)
    else:
        a = ease((t - 9.4) / 0.3)
        y = rotulo(c, Y - 20, "Envío gratis · 30 días para devolverlo", fuente(F_BOLD, 40), (255, 255, 255), TINTA, a, pad=(26, 14))
        y = rotulo(c, y + 2, "Tallas XS a XXL", fuente(F_BOLD, 40), (255, 255, 255), TINTA, ease((t - 9.6) / 0.3), pad=(26, 14))
        b = ease((t - 9.9) / 0.35)
        rotulo(c, y + 14, "Cómpralo en inesolmedo.com", fuente(F_BLACK, 50), ROJO, (255, 255, 255), b, pad=(34, 18), radio=40, emo="👉")
    return c

def main(origen, nombre="21-ivana-proveedor"):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", origen]))
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", origen, "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{nombre}.mp4"
    escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                                "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n = 0
    tam = W * H * 3
    portada = None
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        t = n / FPS
        fr = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
        fr.alpha_composite(capa_textos(t, dur))
        fr = fr.convert("RGB")
        if n == int(7.5 * FPS):
            portada = fr.copy()
        escribe.stdin.write(fr.tobytes())
        n += 1
    escribe.stdin.close(); escribe.wait(); lee.wait()
    if portada:
        portada.save(SALIDA / f"{nombre}-portada.jpg", quality=92)
    print(out.name, f"{n / FPS:.1f} s")

if __name__ == "__main__":
    main(sys.argv[1])
