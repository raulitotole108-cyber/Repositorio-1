"""22 · Anuncio de Meta (feed 4:5, 1080x1350) de Ivana dorado con el vídeo del proveedor.
Regla: el texto NUNCA va encima del vestido. El vídeo va entero a la izquierda (760x1350) y todo el texto en una
columna crema a la derecha. Datos reales de la ficha: -40 %, 74,90 € (antes 125,90 €), Black Friday hasta el 6/12,
envío gratis, 30 días, tallas XS a XXL.
Uso: python3 hacer_meta_ivana.py <video_origen.mp4> <musica.wav>"""
import subprocess, sys
from PIL import Image, ImageDraw
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT, precio

W, H, FPS = 1080, 1350, 30
VW = 760                         # ancho del vídeo escalado (9:16 a 1350 de alto)
VX, VC = 50, 650                 # recorte: se quita pared vacía a los lados, nunca el vestido
PX0, PW = VC, W - VC             # columna de texto (430 px)
CREMA, TINTA, GRANATE, ROJO = (246, 241, 234), (24, 21, 18), (123, 30, 44), (200, 16, 46)
GRIS = (120, 112, 104)

LOGO = Image.open(LOGO_N).convert("RGBA")
LOGO = LOGO.resize((PW - 90, int(LOGO.height * (PW - 90) / LOGO.width)), Image.LANCZOS)

def lineas(d, txt, f, ancho):
    out, cur = [], ""
    for p in txt.split():
        prueba = (cur + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho or not cur:
            cur = prueba
        else:
            out.append(cur); cur = p
    out.append(cur)
    return out

def bloque(d, y, txt, f, color, a, ancho=PW - 48, inter=1.18, centro=True):
    """Texto en varias líneas dentro de la columna, con aparición suave."""
    alto = int(f.size * inter)
    for i, ln in enumerate(lineas(d, txt, f, ancho)):
        if a > 0:
            col = tuple(int(CREMA[k] + (color[k] - CREMA[k]) * a) for k in range(3))
            x = PX0 + (PW - d.textlength(ln, font=f)) / 2 if centro else PX0 + 24
            d.text((x, y + i * alto + (1 - a) * 12), ln, font=f, fill=col)
    return y + len(lineas(d, txt, f, ancho)) * alto

def pastilla(d, y, txt, f, fondo, color, a, pad=(18, 10), radio=14):
    if a <= 0:
        return y
    w = d.textlength(txt, font=f); bb = f.getbbox("ÁHgy"); alto = bb[3] - bb[1] + 2 * pad[1]
    x0 = PX0 + (PW - w - 2 * pad[0]) / 2
    fo = tuple(int(CREMA[k] + (fondo[k] - CREMA[k]) * a) for k in range(3))
    co = tuple(int(fo[k] + (color[k] - fo[k]) * a) for k in range(3))
    d.rounded_rectangle((x0, y, x0 + w + 2 * pad[0], y + alto), radius=radio, fill=fo)
    d.text((x0 + pad[0], y + pad[1] - bb[1]), txt, font=f, fill=co)
    return y + alto

def columna(t):
    c = Image.new("RGB", (PW, H), CREMA)
    base = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(base)
    base.paste(LOGO, (PX0 + 45, 48), LOGO)
    d.line((PX0 + 60, 48 + LOGO.height + 26, W - 60, 48 + LOGO.height + 26), fill=(214, 204, 190), width=2)

    # zona 1: gancho (0-3,4 s) y después nombre y beneficios de la ficha
    y = 175
    if t < 3.4:
        a = 1.0 if t < 3.1 else 1 - (t - 3.1) / 0.3
        y = bloque(d, y + 20, "¿Nochevieja y aún sin vestido?", fuente(F_BLACK, 56), TINTA, a)
        bloque(d, y + 24, "Este brilla toda la noche.", fuente(F_CORM_IT, 44), GRANATE, a)
    else:
        a = ease((t - 3.4) / 0.4)
        y = bloque(d, y, "IVANA", fuente(F_ITALIANA, 84), TINTA, a)
        y = bloque(d, y + 2, "vestido largo de pedrería dorado", fuente(F_CORM_IT, 38), GRANATE, a)
        y += 20
        for i, txt in enumerate(["Un solo hombro", "Cintura marcada", "Drapeado que estiliza"]):
            ai = ease((t - 3.8 - 0.25 * i) / 0.35)
            if ai > 0:
                col = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * ai) for k in range(3))
                f = fuente(F_MED, 34)
                w = d.textlength(txt, font=f)
                x = PX0 + (PW - w - 26) / 2
                d.ellipse((x, y + 15, x + 12, y + 27), fill=col)
                d.text((x + 26, y), txt, font=f, fill=tuple(int(CREMA[k] + (TINTA[k] - CREMA[k]) * ai) for k in range(3)))
            y += 50
    # zona 2 (y 640-930): precio y urgencia reales, visibles desde el segundo 0,6
    a = ease((t - 0.6) / 0.4)
    y = pastilla(d, 640, "BLACK FRIDAY  -40 %", fuente(F_BLACK, 34), ROJO, (255, 255, 255), a)
    y = bloque(d, y + 14, precio(74.90), fuente(F_BLACK, 84), TINTA, a)
    s = "antes " + precio(125.90); f = fuente(F_BOLD, 34)
    if a > 0:
        col = tuple(int(CREMA[k] + (GRIS[k] - CREMA[k]) * a) for k in range(3))
        w = d.textlength(s, font=f); x = PX0 + (PW - w) / 2
        d.text((x, y + 4), s, font=f, fill=col)
        bb = f.getbbox(s); ym = y + 4 + (bb[1] + bb[3]) / 2
        d.line((x - 4, ym, x + w + 4, ym), fill=tuple(int(CREMA[k] + (ROJO[k] - CREMA[k]) * a) for k in range(3)), width=4)
    bloque(d, y + 58, "Solo hasta el 6 de diciembre", fuente(F_BOLD, 30), GRANATE, ease((t - 1.0) / 0.4))

    # zona 3 (y 1000-1310): garantía y llamada a la acción (desde 6 s)
    a = ease((t - 6.0) / 0.4)
    y = 1000
    for i, txt in enumerate(["Envío gratis", "30 días para devolverlo", "Tallas XS a XXL"]):
        ai = ease((t - 6.0 - 0.2 * i) / 0.35)
        bloque(d, y + i * 46, txt, fuente(F_BOLD, 32), TINTA, ai)
    b = ease((t - 6.8) / 0.4)
    if b > 0:
        f = fuente(F_BLACK, 38); s = "COMPRAR AHORA"
        w = d.textlength(s, font=f)
        fo = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * b) for k in range(3))
        d.rounded_rectangle((PX0 + 30, 1166, W - 30, 1254), radius=43, fill=fo)
        d.text((PX0 + (PW - w) / 2, 1188), s, font=f, fill=tuple(int(fo[k] + (255 - fo[k]) * b) for k in range(3)))
        bloque(d, 1268, "inesolmedo.com", fuente(F_MED, 28), GRIS, b)
    return base.crop((PX0, 0, W, H))

def main(origen, musica, nombre="22-ivana-meta-4x5"):
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", origen, "-vf",
                            f"fps={FPS},scale={VW}:-2:flags=lanczos,crop={VC}:{H}:{VX}:0,unsharp=5:5:0.5",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = SALIDA / f"{nombre}.mp4"
    escribe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", "-i", musica, "-map", "0:v", "-map", "1:a",
                                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)],
                               stdin=subprocess.PIPE)
    tam = VC * H * 3; n = 0; portada = None
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        t = n / FPS
        fr = Image.new("RGB", (W, H), CREMA)
        fr.paste(Image.frombytes("RGB", (VC, H), buf), (0, 0))
        fr.paste(columna(t), (PX0, 0))
        if n == int(7.6 * FPS):
            portada = fr.copy()
        escribe.stdin.write(fr.tobytes())
        n += 1
    escribe.stdin.close(); escribe.wait(); lee.wait()
    portada.save(SALIDA / f"{nombre}-portada.jpg", quality=92)
    print(out.name, f"{n / FPS:.1f} s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
