"""20 · Noelia en estilo «POV» (como el vídeo de referencia del usuario, 01/12): plano de cuerpo entero con luz cálida
de noche, movimiento de cámara en mano, un solo texto «POV» pequeño arriba y, al final, la tarjeta de compra.
Gancho de EMOCIÓN (que te pregunten «¿de dónde es?»), beneficio real de la ficha (corsé interior que estructura),
garantía (envío gratis, 30 días) y precio real (69,90 €, sin descuento inventado).
Uso: python3 hacer_videos_6.py"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from hacer_videos import W, H, FPS, encuadre, fuente, montar, F_MED, F_BOLD, ease
from hacer_videos_2 import PRENDAS, F_ITALIANA, F_CORM_IT, precio

EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
CARPETA = PRENDAS / "noelia"
_cache = {}

def foto(n, aire=0.0):
    """Abre la foto; con aire > 0 alarga la pared por arriba para que el texto no tape la cara."""
    k = (n, aire)
    if k not in _cache:
        im = Image.open(CARPETA / f"{n}.jpg").convert("RGB")
        if aire:
            a = np.asarray(im, np.float32)
            extra = int(im.height * aire)
            banda = a[:40].mean(axis=0)                                   # color de la pared, columna a columna
            pared = np.repeat(banda[None], extra, axis=0)
            pared += np.random.default_rng(1).normal(0, 1.2, pared.shape)
            a = np.concatenate([pared, a], axis=0)
            im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
        _cache[k] = im
    return _cache[k]

# ---------- aspecto «noche en casa»: cálido, tenue, viñeta y grano ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.6)) ** 2)
VINETA = np.clip(1.0 - 0.55 * _d ** 2.2, 0.32, 1.0)[..., None]
TINTE = np.array([1.0, 0.86, 0.69], np.float32)
_rng = np.random.default_rng(7)

def noche(im, t):
    a = np.asarray(im, np.float32) / 255.0
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    a = a * 0.82 + lum[..., None] * 0.18                 # algo menos de saturación
    a = a ** 1.12 * 0.80 * TINTE                         # más oscuro y cálido
    a = a * VINETA + np.array([0.035, 0.025, 0.015])     # negros levantados, como de móvil
    a += _rng.normal(0, 0.018, a.shape[:2])[..., None]   # grano
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def pulso(t, semilla):
    """Movimiento de cámara en mano: suave y sin saltos."""
    s = semilla
    dx = 0.006 * math.sin(1.3 * t + s) + 0.003 * math.sin(3.1 * t + 2 * s)
    dy = 0.004 * math.sin(1.1 * t + 3 * s) + 0.002 * math.sin(2.7 * t + s)
    rot = 0.35 * math.sin(0.9 * t + s)
    return dx, dy, rot

# ---------- textos ----------
def emoji(c, alto):
    f = fuente(EMOJI, 109)
    lienzo = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(lienzo).text((0, 0), c, font=f, embedded_color=True)
    lienzo = lienzo.crop(lienzo.getbbox())
    return lienzo.resize((int(lienzo.width * alto / lienzo.height), alto), Image.LANCZOS)

def texto_sombra(base, xy, txt, f, color=(255, 255, 255), sombra=150):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.text((xy[0], xy[1] + 2), txt, font=f, fill=(0, 0, 0, sombra))
    capa = capa.filter(ImageFilter.GaussianBlur(3))
    ImageDraw.Draw(capa).text(xy, txt, font=f, fill=color + (255,))
    base.alpha_composite(capa)

POV = ["POV: llegas a la cena y todas", "te preguntan «¿de dónde es?»"]

def pov(base):
    f = fuente(F_MED, 40)
    d = ImageDraw.Draw(base)
    y = 300
    for i, ln in enumerate(POV):
        w = d.textlength(ln, font=f)
        extra = 52 if i == len(POV) - 1 else 0
        x = (W - w - extra) / 2
        texto_sombra(base, (x, y), ln, f)
        if extra:
            e = emoji("🤍", 40)
            base.alpha_composite(e, (int(x + w + 12), y + 4))
        y += 54

def etiqueta(base, txt, t, t0=0.25):
    """Etiqueta pequeña abajo, como la que pone la gente en sus vídeos."""
    a = ease((t - t0) / 0.3)
    if a <= 0:
        return
    f = fuente(F_MED, 36)
    d = ImageDraw.Draw(base)
    w = d.textlength(txt, font=f)
    x, y = (W - w) / 2, 1430 + int((1 - a) * 20)
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).rounded_rectangle((x - 26, y - 14, x + w + 26, y + 58), radius=34, fill=(255, 255, 255, int(225 * a)))
    ImageDraw.Draw(capa).text((x, y), txt, font=f, fill=(30, 24, 20, int(255 * a)))
    base.alpha_composite(capa)

# ---------- escenas ----------
def plano(n, dur, foco, z0, z1, semilla, txt=None, aire=0.16):
    im = foto(n, aire)
    def render(t):
        p = t / dur
        dx, dy, rot = pulso(t, semilla)
        z = z0 + (z1 - z0) * p
        fr = encuadre(im, (foco[0] + dx, foco[1] + dy), z * 1.04)
        if rot:
            fr = fr.rotate(rot, resample=Image.BICUBIC, expand=False).crop((0, 0, W, H))
        base = noche(fr, t).convert("RGBA")
        pov(base)
        if txt:
            etiqueta(base, txt, t)
        return base.convert("RGB")
    return render, dur

def tarjeta(dur=3.4):
    pren = foto("m9")
    # el vestido sobre negro, con el mismo tono cálido
    a = np.asarray(pren, np.float32) / 255.0 * np.array([1.0, 0.97, 0.92], np.float32) * 0.95
    lum = a.mean(axis=2)
    mascara = Image.fromarray((np.clip((lum - 0.06) / 0.10, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    pren = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    pren.putalpha(mascara)
    pren = pren.crop(mascara.getbbox())
    ph = 680
    pren = pren.resize((int(pren.width * ph / pren.height), ph), Image.LANCZOS)
    fondo = (14, 11, 9)
    def render(t):
        base = Image.new("RGB", (W, H), fondo)
        s = 1.0 + 0.03 * (t / dur)
        p = pren.resize((int(pren.width * s), int(pren.height * s)), Image.LANCZOS)
        base.paste(p, ((W - p.width) // 2, 290 - (p.height - pren.height) // 2), p)
        d = ImageDraw.Draw(base)
        crema, oro = (244, 236, 224), (205, 172, 120)
        def c(y, txt, f, col, t0):
            a = ease((t - t0) / 0.35)
            if a <= 0:
                return
            col = tuple(int(fondo[i] + (col[i] - fondo[i]) * a) for i in range(3))
            d.text(((W - d.textlength(txt, font=f)) / 2, y + (1 - a) * 16), txt, font=f, fill=col)
        c(1050, "NOELIA", fuente(F_ITALIANA, 120), crema, 0.0)
        c(1190, "vestido corto halter con corsé interior", fuente(F_CORM_IT, 50), oro, 0.15)
        c(1290, precio(69.90), fuente(F_BOLD, 76), crema, 0.35)
        c(1410, "Tallas XS a XXL · Envío gratis · 30 días para devolverlo", fuente(F_MED, 31), (200, 190, 176), 0.55)
        a = ease((t - 0.8) / 0.35)
        if a > 0:
            s2 = "inesolmedo.com"
            f2 = fuente(F_BOLD, 50)
            w = d.textlength(s2, font=f2)
            d.rounded_rectangle(((W - w) / 2 - 46, 1510, (W + w) / 2 + 46, 1606), radius=48,
                                fill=tuple(int(fondo[i] + (crema[i] - fondo[i]) * a) for i in range(3)))
            d.text(((W - w) / 2, 1528), s2, font=f2, fill=fondo)
        return base
    return render, dur

ESCENAS = [
    plano("m8", 3.0, (0.5, 0.47), 1.10, 1.03, 0.0),                                # lo mejor primero: cuerpo entero
    plano("m5", 1.7, (0.5, 0.46), 1.02, 1.08, 1.7),
    plano("m4", 1.9, (0.5, 0.45), 1.00, 1.07, 3.1, "corsé interior que estructura", aire=0.0),
    plano("m2", 1.6, (0.5, 0.45), 1.06, 1.00, 4.6),
    plano("m1", 1.5, (0.5, 0.42), 1.00, 1.06, 5.9, "halter + drapeado en la cadera"),
    tarjeta(3.4),
]

if __name__ == "__main__":
    montar("20-noelia-pov", ESCENAS)
