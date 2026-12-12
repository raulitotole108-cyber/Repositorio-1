"""44 · Imagen de Meta Ads del vestido Sara (terciopelo con encaje brillante), con la foto marrón de protagonista.
Enfoque regalo / cena de Navidad. El texto va aparte, sin tapar la foto.
Precio real que ve hoy la clienta: 59,99 € de ficha con la lista de España al -5 % = 56,99 €; con NAVIDAD10 = 51,29 €
(hasta el 31/12). Sin precio tachado inventado: lo único tachado es el precio de hoy frente al precio con el código.
Salidas: 44-sara-marron-4x5.jpg (feed) y 44-sara-marron-9x16.jpg (Historias, Reels, TikTok).
Uso: python3 hacer_meta_sara.py"""
from PIL import Image, ImageDraw
from hacer_videos import fuente, F_BOLD, F_MED, SALIDA, LOGO_N
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT

CREMA, TINTA, GRANATE, GRIS, ROJO = (246, 241, 234), (24, 21, 18), (123, 30, 44), (120, 112, 104), (200, 16, 46)
F = SALIDA / "prendas/sara"
PRECIO, CODIGO = "56,99 €", "51,29 €"
OTROS = [("sara-rojo.jpg", "Rojo"), ("sara-verde.jpg", "Verde"), ("sara-negro.jpg", "Negro")]


def encaja(nombre, w, h, fy=0.5):
    im = Image.open(F / nombre).convert("RGB")
    esc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = min(max(round(im.height * fy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))


def logo(w):
    lg = Image.open(LOGO_N).convert("RGBA")
    return lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)


def centro(d, x0, ancho, y, txt, f, c):
    d.text((x0 + (ancho - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=c)
    return y + int(f.size * 1.18)


def lineas(d, txt, f, ancho):
    out, act = [], ""
    for p in txt.split():
        prueba = (act + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho:
            act = prueba
        else:
            out.append(act); act = p
    return out + [act]


def bloque(d, x0, ancho, y, txt, f, c):
    for ln in lineas(d, txt, f, ancho):
        y = centro(d, x0, ancho, y, ln, f, c)
    return y


def pastilla(d, x0, ancho, y, txt, f, fondo, color):
    w = d.textlength(txt, font=f) + 36
    bb = f.getbbox("ÁHgy"); alto = bb[3] - bb[1] + 18
    x = x0 + (ancho - w) / 2
    d.rounded_rectangle((x, y, x + w, y + alto), radius=alto // 2, fill=fondo)
    d.text((x + 18, y + 9 - bb[1]), txt, font=f, fill=color)
    return y + alto


def precio(d, x0, ancho, y, k=1.0):
    y = centro(d, x0, ancho, y, CODIGO, fuente(F_BLACK, int(84 * k)), ROJO)
    f = fuente(F_BOLD, int(30 * k)); s = "hoy " + PRECIO
    w = d.textlength(s, font=f); x = x0 + (ancho - w) / 2
    d.text((x, y), "hoy ", font=f, fill=GRIS)
    xx = x + d.textlength("hoy ", font=f)
    d.text((xx, y), PRECIO, font=f, fill=GRIS)
    bb = f.getbbox(PRECIO); ym = y + (bb[1] + bb[3]) / 2
    d.line((xx - 3, ym, xx + d.textlength(PRECIO, font=f) + 3, ym), fill=ROJO, width=3)
    y += int(46 * k)
    y = centro(d, x0, ancho, y, "con el código NAVIDAD10", fuente(F_BOLD, int(28 * k)), TINTA)
    return centro(d, x0, ancho, y, "Solo hasta el 31/12", fuente(F_BLACK, int(30 * k)), ROJO)


def colores(im, d, x0, ancho, y, tw, th):
    hueco = (ancho - 3 * tw) // 4
    for i, (n, nombre) in enumerate(OTROS):
        x = x0 + hueco + i * (tw + hueco)
        im.paste(encaja(n, tw, th, 0.33), (x, y))
        centro(d, x, tw, y + th + 6, nombre, fuente(F_MED, 22), GRIS)
    return y + th + 36


def hacer_4x5():
    W, H, FW = 1080, 1350, 600
    im = Image.new("RGB", (W, H), CREMA)
    im.paste(encaja("sara-marron.jpg", FW, H, 0.42), (0, 0))
    d = ImageDraw.Draw(im)
    x0, ancho = FW + 24, W - FW - 48
    lg = logo(330); im.paste(lg, (x0 + (ancho - lg.width) // 2, 44), lg)
    y = 44 + lg.height + 30
    y = pastilla(d, x0, ancho, y, "REGALOS DE NAVIDAD Y REYES", fuente(F_BLACK, 20), GRANATE, (255, 255, 255)) + 24
    y = bloque(d, x0, ancho, y, "¿Qué te pones en la cena de Navidad?", fuente(F_BLACK, 44), TINTA) + 8
    y = bloque(d, x0, ancho, y, "Terciopelo con encaje que brilla al caminar", fuente(F_CORM_IT, 32), GRANATE) + 6
    y = centro(d, x0, ancho, y, "SARA", fuente(F_ITALIANA, 76), TINTA) + 14
    y = precio(d, x0, ancho, y, 0.86) + 22
    y = centro(d, x0, ancho, y, "También en", fuente(F_BOLD, 22), TINTA) + 4
    y = colores(im, d, x0, ancho, y, 112, 150)
    centro(d, x0, ancho, H - 92, "Envío gratis", fuente(F_BOLD, 26), TINTA)
    centro(d, x0, ancho, H - 58, "30 días para cambiar la talla", fuente(F_MED, 24), GRIS)
    out = SALIDA / "44-sara-marron-4x5.jpg"
    im.save(out, quality=94); print(out.name)


def hacer_9x16():
    W, H, BANDA = 1080, 1920, 620
    im = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(im)
    lg = logo(300); im.paste(lg, ((W - lg.width) // 2, 160), lg)
    y = pastilla(d, 0, W, 285, "REGALOS DE NAVIDAD Y REYES", fuente(F_BLACK, 24), GRANATE, (255, 255, 255)) + 18
    y = centro(d, 0, W, y, "¿Qué te pones en la cena de Navidad?", fuente(F_BLACK, 54), TINTA) + 2
    y = centro(d, 0, W, y, "Sara, terciopelo con encaje que brilla al caminar", fuente(F_CORM_IT, 40), GRANATE) + 6
    fg, fp, fc = fuente(F_BOLD, 30), fuente(F_BLACK, 56), fuente(F_BOLD, 27)
    a, b, c = "hoy " + PRECIO + " ", CODIGO, "con NAVIDAD10 · hasta el 31/12"
    wa, wb, wc = d.textlength(a, font=fg), d.textlength(b, font=fp), d.textlength(c, font=fc)
    x = (W - (wa + 18 + wb + 18 + wc)) / 2
    d.text((x, y + 14), "hoy ", font=fg, fill=GRIS)
    xx = x + d.textlength("hoy ", font=fg); d.text((xx, y + 14), PRECIO, font=fg, fill=GRIS)
    bb = fg.getbbox(PRECIO); ym = y + 14 + (bb[1] + bb[3]) / 2
    d.line((xx - 3, ym, xx + d.textlength(PRECIO, font=fg) + 3, ym), fill=ROJO, width=3)
    d.text((x + wa + 18, y), b, font=fp, fill=ROJO)
    d.text((x + wa + 18 + wb + 18, y + 16), c, font=fc, fill=TINTA)
    # foto marrón protagonista + los otros colores a la derecha, sin texto encima
    FW = 700
    im.paste(encaja("sara-marron.jpg", FW, H - BANDA, 0.45), (0, BANDA))
    x0, ancho = FW, W - FW
    y = BANDA + 30
    y = centro(d, x0, ancho, y, "También en", fuente(F_BOLD, 26), TINTA) + 8
    for n, nombre in OTROS:
        im.paste(encaja(n, 250, 300, 0.33), (x0 + (ancho - 250) // 2, y))
        y = centro(d, x0, ancho, y + 306, nombre, fuente(F_MED, 24), GRIS) + 18
    out = SALIDA / "44-sara-marron-9x16.jpg"
    im.save(out, quality=94); print(out.name)


if __name__ == "__main__":
    hacer_4x5()
    hacer_9x16()
