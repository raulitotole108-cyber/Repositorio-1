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


if __name__ == "__main__":
    hacer_4x5()
    hacer_9x16()
