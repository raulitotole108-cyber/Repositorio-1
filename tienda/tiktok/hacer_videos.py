"""Vídeos verticales para TikTok / Reels de Ines Olmedo (1080x1920, 30 fps, sin audio:
el sonido en tendencia se pone en la app). Solo usa fotos propias de la marca."""
import subprocess, sys, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
FOTOS = RAIZ / "tienda/logo/redes"
LOGO_B = RAIZ / "tienda/logo/final/cabecera-blanco.png"
LOGO_N = RAIZ / "tienda/logo/final/cabecera-negro.png"
SALIDA = Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 30
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
NEGRO, BLANCO, ROJO, BEIS = (17, 17, 17), (255, 255, 255), (200, 16, 46), (246, 241, 234)

_fuentes = {}
def fuente(ruta, t):
    k = (ruta, t)
    if k not in _fuentes:
        _fuentes[k] = ImageFont.truetype(ruta, t)
    return _fuentes[k]

def foto(nombre, foco=(0.5, 0.4)):
    im = Image.open(FOTOS / nombre).convert("RGB")
    return im, foco

def encuadre(im, foco, zoom):
    """Recorta la foto a 9:16 alrededor del foco y la escala a W x H (con zoom >= 1)."""
    iw, ih = im.size
    r = W / H
    if iw / ih > r:
        ch = ih / zoom; cw = ch * r
    else:
        cw = iw / zoom; ch = cw / r
    cx = min(max(foco[0] * iw, cw / 2), iw - cw / 2)
    cy = min(max(foco[1] * ih, ch / 2), ih - ch / 2)
    return im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.LANCZOS)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def texto_centrado(d, y, txt, f, color, sombra=False):
    w = d.textlength(txt, font=f)
    x = (W - w) / 2
    if sombra:
        d.text((x + 3, y + 4), txt, font=f, fill=(0, 0, 0, 120))
    d.text((x, y), txt, font=f, fill=color)
    return w

def caja(d, y, txt, f, fondo, color, pad=(34, 18)):
    w = d.textlength(txt, font=f)
    a = f.getbbox("ÁHg")
    h = a[3] - a[1]
    x = (W - w) / 2
    d.rectangle((x - pad[0], y - pad[1], x + w + pad[0], y + h + pad[1] + 8), fill=fondo)
    d.text((x, y - a[1] + 4), txt, font=f, fill=color)

def logo(base, negro=False, y=1700, ancho=640):
    lg = Image.open(LOGO_N if negro else LOGO_B).convert("RGBA")
    lg = lg.resize((ancho, int(lg.height * ancho / lg.width)), Image.LANCZOS)
    base.paste(lg, ((W - ancho) // 2, y), lg)

_velos = {}
def velo(img, alpha=110, abajo=True):
    if (alpha, abajo) in _velos:
        return Image.alpha_composite(img.convert("RGBA"), _velos[(alpha, abajo)])
    v = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(v)
    for i in range(H):
        if abajo:
            a = int(alpha * (0.35 + 0.65 * (i / H) ** 1.4))
        else:
            a = alpha
        d.line([(0, i), (W, i)], fill=(0, 0, 0, a))
    _velos[(alpha, abajo)] = v
    return Image.alpha_composite(img.convert("RGBA"), v)

# ---------- escenas: cada una devuelve una función t(0..dur) -> Image ----------

def escena_foto(nombre, foco, lineas, dur, z0=1.0, z1=1.12, velo_a=120):
    im, f = foto(nombre, foco)
    def render(t):
        p = t / dur
        base = encuadre(im, f, z0 + (z1 - z0) * p).convert("RGBA")
        base = velo(base, velo_a)
        d = ImageDraw.Draw(base)
        for (txt, tam, y, tipo, entra) in lineas:
            a = ease((t - entra) / 0.25)
            if a <= 0:
                continue
            dy = int((1 - a) * 40)
            if tipo == "rojo":
                caja(d, y + dy, txt, fuente(F_BOLD, tam), ROJO, BLANCO)
            elif tipo == "blanco_caja":
                caja(d, y + dy, txt, fuente(F_BOLD, tam), BLANCO, NEGRO)
            elif tipo == "fino":
                texto_centrado(d, y + dy, txt, fuente(F_MED, tam), BLANCO, sombra=True)
            elif tipo == "logo":
                logo(base, y=y)
            else:
                texto_centrado(d, y + dy, txt, fuente(F_BOLD, tam), BLANCO, sombra=True)
        return base.convert("RGB")
    return render, dur

def escena_texto(fondo, color, lineas, dur):
    def render(t):
        base = Image.new("RGB", (W, H), fondo)
        d = ImageDraw.Draw(base)
        for (txt, tam, y, tipo, entra) in lineas:
            a = ease((t - entra) / 0.22)
            if a <= 0:
                continue
            dy = int((1 - a) * 50)
            if tipo == "rojo":
                caja(d, y + dy, txt, fuente(F_BOLD, tam), ROJO, BLANCO)
            elif tipo == "fino":
                texto_centrado(d, y + dy, txt, fuente(F_MED, tam), color)
            elif tipo == "linea":
                d.line([(W / 2 - 160 * a, y), (W / 2 + 160 * a, y)], fill=color, width=3)
            elif tipo == "logo":
                logo(base, negro=(fondo != NEGRO), y=y)
            else:
                texto_centrado(d, y + dy, txt, fuente(F_BOLD, tam), color)
        return base
    return render, dur

def montar(nombre, escenas):
    out = SALIDA / f"{nombre}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = 0
    portada = None
    for render, dur in escenas:
        n = int(round(dur * FPS))
        for i in range(n):
            fr = render(i / FPS)
            if portada is None and i == int(0.9 * FPS):
                portada = fr.copy()
            p.stdin.write(fr.tobytes())
        total += dur
    p.stdin.close(); p.wait()
    portada.save(SALIDA / f"{nombre}-portada.jpg", quality=92)
    print(out.name, f"{total:.1f} s")

A = ("banner-modelo.jpg", (0.27, 0.45))      # americana beige, recostada
B = ("historia-modelo-2.jpg", (0.52, 0.45))  # jersey de punto beige, sentada
C = ("historia-modelo.jpg", (0.45, 0.4))     # primer plano americana

VIDEOS = {
    # 1) Black Friday: lo más bestia (el -50 %) en el primer segundo y final que enlaza con el principio
    "01-black-friday": [
        escena_foto(*C, [("BLACK FRIDAY", 118, 520, "bold", 0.0), ("HASTA -50 %", 92, 700, "rojo", 0.15),
                         ("en toda la tienda", 54, 880, "fino", 0.35)], 1.8, 1.05, 1.15),
        escena_texto(NEGRO, BLANCO, [("Y si te llevas más...", 58, 560, "fino", 0.0),
                                     ("2 prendas  -15 %", 92, 760, "bold", 0.25),
                                     ("3 prendas  -20 %", 92, 900, "bold", 0.55),
                                     ("4 prendas  -30 %", 92, 1040, "rojo", 0.85),
                                     ("extra, aplicado en el carrito", 46, 1230, "fino", 1.1)], 2.6),
        escena_foto(*B, [("ENVÍO GRATIS", 112, 1180, "bold", 0.0), ("a toda España", 60, 1330, "fino", 0.15)], 1.8, 1.0, 1.1),
        escena_texto(BLANCO, NEGRO, [("30 días", 150, 640, "bold", 0.0), ("para devolverlo", 66, 830, "fino", 0.12),
                                     ("", 0, 990, "linea", 0.3), ("Pago 100 % seguro", 66, 1060, "bold", 0.4)], 1.8),
        escena_foto(*A, [("Acaba el 6 de diciembre", 72, 1060, "bold", 0.0), ("inesolmedo.com", 60, 1190, "blanco_caja", 0.3),
                         ("", 0, 1380, "logo", 0.5), ("¿Lo dejas pasar?", 64, 420, "bold", 1.3)], 2.4, 1.15, 1.05),
    ],
    # 2) Consejos: 3 errores de invitada en una boda de invierno (pregunta en cadena + petición de envío)
    "02-boda-invierno": [
        escena_foto(*B, [("¿BODA EN INVIERNO?", 84, 470, "bold", 0.0),
                         ("3 errores que se ven", 60, 620, "fino", 0.2), ("en todas las fotos", 60, 700, "fino", 0.3)], 1.9, 1.05, 1.15),
        escena_texto(NEGRO, BLANCO, [("ERROR 1", 54, 640, "rojo", 0.0), ("Ir de blanco", 110, 780, "bold", 0.15),
                                     ("Es el color de la novia.", 54, 960, "fino", 0.45), ("Aunque sea un detalle.", 54, 1040, "fino", 0.6)], 2.3),
        escena_foto(*C, [("ERROR 2", 54, 1040, "rojo", 0.0), ("Tirantes y nada encima", 78, 1170, "bold", 0.15),
                         ("Una estola de chifón lo arregla", 52, 1310, "fino", 0.5)], 2.4, 1.0, 1.1),
        escena_texto(BLANCO, NEGRO, [("ERROR 3", 54, 620, "rojo", 0.0), ("Tacón de aguja", 104, 760, "bold", 0.15),
                                     ("en una finca", 104, 890, "bold", 0.25), ("Elige tacón ancho: no se clava en el césped.", 44, 1080, "fino", 0.55)], 2.4),
        escena_foto(*A, [("Vestidos de invitada", 76, 980, "bold", 0.0), ("hasta -50 %", 76, 1090, "rojo", 0.15),
                         ("inesolmedo.com", 58, 1260, "blanco_caja", 0.35),
                         ("Envíaselo a tu amiga que va de boda", 50, 420, "bold", 1.0)], 2.6, 1.12, 1.02),
    ],
    # 3) Fórmula de look: total beige (lo que lleva la modelo), en 2 combinaciones
    "03-total-beige": [
        escena_foto(*A, [("ELEGANTE", 128, 470, "bold", 0.0), ("en 1 minuto", 76, 630, "fino", 0.15),
                         ("(sin pensar qué ponerte)", 50, 740, "fino", 0.4)], 1.9, 1.05, 1.14),
        escena_texto(BEIS, NEGRO, [("La fórmula:", 64, 640, "fino", 0.0), ("TODO BEIS", 132, 760, "bold", 0.15),
                                   ("+ un toque negro", 80, 950, "bold", 0.5)], 2.0),
        escena_foto(*C, [("LOOK 1", 54, 1040, "rojo", 0.0), ("Americana beis", 84, 1170, "bold", 0.15),
                         ("+ top negro", 84, 1280, "bold", 0.35)], 2.0, 1.0, 1.1),
        escena_foto(*B, [("LOOK 2", 54, 1040, "rojo", 0.0), ("Jersey de punto", 84, 1170, "bold", 0.15),
                         ("+ pantalón ancho", 84, 1280, "bold", 0.35)], 2.0, 1.0, 1.1),
        escena_texto(NEGRO, BLANCO, [("¿Cuál te pones?", 92, 700, "bold", 0.0), ("1 o 2", 150, 860, "rojo", 0.25),
                                     ("Dímelo en comentarios", 56, 1080, "fino", 0.55), ("inesolmedo.com", 56, 1300, "fino", 0.8),
                                     ("", 0, 1420, "logo", 0.9)], 2.4),
    ],
}

if __name__ == "__main__":
    elegidos = sys.argv[1:] or list(VIDEOS)
    for n in elegidos:
        montar(n, VIDEOS[n])
