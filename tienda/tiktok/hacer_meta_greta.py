"""35 · Imagen de Meta Ads del corsé Greta: 3 fotos del proveedor (de frente grande a la izquierda, de lado y de
espalda pequeñas a la derecha).
- 4:5 (1080x1350) para el feed de Facebook e Instagram.
- 9:16 (1080x1920) para Historias y Reels: el texto va arriba, debajo de la zona que tapa el perfil (14 %), y las
  fotos llegan hasta abajo, donde Meta pone el texto y el botón (solo tapan las piernas).
Sin precio tachado (Greta nunca ha costado más) y sin fotos de primer plano del escote (Meta limita los anuncios
que se centran en partes del cuerpo). Datos reales de la ficha: 49,99 €, negro, marrón y burdeos, tallas S a L,
envío gratis y 30 días.
Uso: python3 hacer_meta_greta.py"""
from PIL import Image, ImageDraw
from hacer_videos import fuente, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_ITALIANA, F_CORM_IT, F_BLACK

CREMA, TINTA, GRANATE, GRIS = (246, 241, 234), (24, 21, 18), (123, 30, 44), (120, 112, 104)
FOTOS = SALIDA / "prendas/greta"
FRENTE, LADO, ESPALDA = (FOTOS / "greta-1.jpg", 0.50), (FOTOS / "greta-3.jpg", 0.55), (FOTOS / "greta-2.jpg", 0.48)
HUECO = 8


def encaja(ruta, fx, w, h, fy=0.5):
    """Recorta la foto para llenar w x h sin deformarla, centrada en (fx, fy)."""
    im = Image.open(ruta).convert("RGB")
    im = im.crop((0, 0, im.width, im.height - 14))      # las fotos traen una franja negra abajo
    esc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = min(max(round(im.width * fx - w / 2), 0), im.width - w)
    y = min(max(round(im.height * fy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))


def logo(ancho):
    lg = Image.open(LOGO_N).convert("RGBA")
    return lg.resize((ancho, int(lg.height * ancho / lg.width)), Image.LANCZOS)


def collage(lienzo, y0, y1, ancho_izq):
    alto = y1 - y0
    lienzo.paste(encaja(*FRENTE, ancho_izq, alto, 0.42), (0, y0))
    wd = lienzo.width - ancho_izq - HUECO
    hd = (alto - HUECO) // 2
    lienzo.paste(encaja(*LADO, wd, hd, 0.45), (ancho_izq + HUECO, y0))
    lienzo.paste(encaja(*ESPALDA, wd, alto - hd - HUECO, 0.45), (ancho_izq + HUECO, y0 + hd + HUECO))


def centrado(d, y, txt, f, color, W=1080):
    d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=color)


def hacer_4x5():
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), CREMA)
    lg = logo(330)
    im.paste(lg, ((W - lg.width) // 2, (110 - lg.height) // 2 + 4), lg)
    collage(im, 110, 1190, 664)
    d = ImageDraw.Draw(im)
    d.text((48, 1204), "GRETA", font=fuente(F_ITALIANA, 74), fill=TINTA)
    d.text((50, 1290), "Corsé efecto piel · negro, marrón y burdeos", font=fuente(F_CORM_IT, 34), fill=GRANATE)
    f = fuente(F_BLACK, 64); p = "49,99 €"
    d.text((W - 48 - d.textlength(p, font=f), 1210), p, font=f, fill=TINTA)
    f = fuente(F_BOLD, 24); s = "Envío gratis · 30 días"
    d.text((W - 48 - d.textlength(s, font=f), 1296), s, font=f, fill=GRIS)
    out = SALIDA / "35-greta-3-fotos-4x5.jpg"
    im.save(out, quality=94)
    print(out.name)


def hacer_9x16():
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(im)
    lg = logo(300)
    im.paste(lg, ((W - lg.width) // 2, 290), lg)
    centrado(d, 290 + lg.height + 22, "GRETA", fuente(F_ITALIANA, 96), TINTA)
    centrado(d, 290 + lg.height + 140, "Corsé efecto piel · 49,99 €", fuente(F_CORM_IT, 46), GRANATE)
    collage(im, 600, H, 664)
    out = SALIDA / "35-greta-3-fotos-9x16.jpg"
    im.save(out, quality=94)
    print(out.name)


# --- 36 · Versión con urgencia. Solo descuentos REALES: el código NAVIDAD10 (-10 % en todo, activo hasta el
# 31/12 a las 23:59). 49,99 € es el precio real de hoy y 44,99 € lo que se paga con el código.
ROJO = (200, 16, 46)
ANTES, AHORA, AHORRO = "49,99 €", "44,99 €", "Ahorras 5,00 € con el código NAVIDAD10"


def tachado(d, x, y, txt, f, color, grosor=4):
    d.text((x, y), txt, font=f, fill=color)
    bb = f.getbbox(txt); w = d.textlength(txt, font=f); ym = y + (bb[1] + bb[3]) / 2
    d.line((x - 4, ym, x + w + 4, ym), fill=ROJO, width=grosor)


def pastilla_roja(d, x, y, txt, f, pad=(20, 11)):
    w = d.textlength(txt, font=f); bb = f.getbbox("ÁHgy"); alto = bb[3] - bb[1] + 2 * pad[1]
    d.rounded_rectangle((x, y, x + w + 2 * pad[0], y + alto), radius=alto // 2, fill=ROJO)
    d.text((x + pad[0], y + pad[1] - bb[1]), txt, font=f, fill=(255, 255, 255))
    return w + 2 * pad[0], alto


def urgencia_4x5():
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), CREMA)
    lg = logo(300)
    im.paste(lg, (40, (110 - lg.height) // 2 + 4), lg)
    collage(im, 110, 1170, 664)
    d = ImageDraw.Draw(im)
    f = fuente(F_BLACK, 26); txt = "SOLO HASTA EL 31/12"
    wp = d.textlength(txt, font=f) + 40
    pastilla_roja(d, W - 40 - wp, 34, txt, f)
    d.text((48, 1182), "GRETA", font=fuente(F_ITALIANA, 70), fill=TINTA)
    d.text((50, 1262), "Corsé efecto piel · 3 colores", font=fuente(F_CORM_IT, 32), fill=GRANATE)
    d.text((50, 1306), "Envío gratis · 30 días", font=fuente(F_BOLD, 22), fill=GRIS)
    fa = fuente(F_BLACK, 70); wa = d.textlength(AHORA, font=fa)
    d.text((W - 44 - wa, 1176), AHORA, font=fa, fill=ROJO)
    fb = fuente(F_BOLD, 36); wb = d.textlength(ANTES, font=fb)
    tachado(d, W - 44 - wa - 26 - wb, 1204, ANTES, fb, GRIS)
    fc = fuente(F_BOLD, 22); wc = d.textlength(AHORRO, font=fc)
    d.text((W - 44 - wc, 1268), AHORRO, font=fc, fill=TINTA)
    out = SALIDA / "36-greta-urgencia-4x5.jpg"
    im.save(out, quality=94)
    print(out.name)


def urgencia_9x16():
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(im)
    lg = logo(280)
    im.paste(lg, ((W - lg.width) // 2, 280), lg)
    centrado(d, 280 + lg.height + 14, "GRETA", fuente(F_ITALIANA, 88), TINTA)
    y = 280 + lg.height + 130
    fa = fuente(F_BLACK, 84); fb = fuente(F_BOLD, 44)
    wa = d.textlength(AHORA, font=fa); wb = d.textlength(ANTES, font=fb)
    x = (W - (wb + 30 + wa)) / 2
    tachado(d, x, y + 26, ANTES, fb, GRIS, 5)
    d.text((x + wb + 30, y), AHORA, font=fa, fill=ROJO)
    centrado(d, y + 108, AHORRO, fuente(F_BOLD, 28), TINTA)
    f = fuente(F_BLACK, 30); txt = "SOLO HASTA EL 31/12"
    wp = d.textlength(txt, font=f) + 40
    pastilla_roja(d, (W - wp) / 2, y + 160, txt, f)
    collage(im, y + 250, H, 664)
    out = SALIDA / "36-greta-urgencia-9x16.jpg"
    im.save(out, quality=94)
    print(out.name)


if __name__ == "__main__":
    hacer_4x5()
    hacer_9x16()
    urgencia_4x5()
    urgencia_9x16()
