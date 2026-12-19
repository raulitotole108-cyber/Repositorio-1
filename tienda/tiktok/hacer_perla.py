"""54-57 · Creativos de Meta Ads de Perla (top de malla con perlas, 19/12).
Datos reales de la ficha: cuello alto, canesú y mangas largas de malla transparente con perlas, cuerpo fruncido y
elástico, ajuste ceñido; negro, rosa y beige; tallas S a XXL; 34,99 € sin precio tachado.
NAVIDAD10 (-10 % en todo, sin mínimo) vale hasta el 31/12 → 31,49 €. Envío gratis y 30 días de cambio.
Sin reseñas, escasez ni plazos inventados.
- 54-perla-nada-que-ponerme (vídeo): dolor «no tengo nada que ponerme» para Nochevieja y las cenas.
- 55-perla-una-sola-noche (vídeo): dolor gastar mucho en un look que te pones una sola noche.
- 56-perla-imagen: imagen fija · 57-perla-collage: collage de los 3 colores.
Uso: python3 hacer_perla.py [54 55 56 57]"""
import sys
from PIL import Image, ImageDraw
import hacer_regalo_videos as r
from hacer_regalo_videos import CREMA, TINTA, GRANATE, GRIS, ROJO, BLANCO, texto, pastilla, tachado, col
from hacer_videos import fuente, ease, F_BOLD, F_MED, SALIDA
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT

PRECIO, CODIGO = "34,99 €", "31,49 €"
F = SALIDA / "prendas/perla"
KICKER = {}

r.VIDEOS["54-perla-nada-que-ponerme"] = dict(
    kicker="NOCHEVIEJA Y CENAS",
    escenas=[
        ("perla/perla-calle.jpg", .5, .45, 1.8, "¿«No tengo nada que ponerme»?", "Tus vaqueros + Perla = look de fiesta", None),
        ("perla/perla-negro.jpg", .5, .40, 1.8, "Perla", "top de malla con perlas", PRECIO),
        ("perla/perla-rosa2.jpg", .5, .40, 1.7, "Con tus vaqueros", "y ya vas arreglada", None),
        ("perla/perla-rosa.jpg", .5, .30, 1.7, "Cuello alto", "y mangas de malla con perlas", None),
        ("perla/perla-beige.jpg", .5, .40, 1.7, "Negro, rosa o beige", "tallas S a XXL", None),
    ],
    final=("perla/perla-negro.jpg", .5, .35, 3.0),
    cta=dict(precio=CODIGO, antes=PRECIO, linea="con el código NAVIDAD10", boton="LO QUIERO"))

r.VIDEOS["55-perla-una-sola-noche"] = dict(
    kicker="UN TOP · MIL LOOKS",
    escenas=[
        ("perla/perla-beige.jpg", .5, .40, 1.8, "¿Otro vestido para una sola noche?", "Este año, no.", None),
        ("perla/perla-negro.jpg", .5, .40, 1.8, "Perla", "top de malla con perlas", PRECIO),
        ("perla/perla-rosa2.jpg", .5, .40, 1.7, "Con vaqueros", "para la cena con amigas", None),
        ("perla/perla-calle.jpg", .5, .45, 1.7, "Con pantalón negro", "para Nochevieja", None),
        ("perla/perla-rosa.jpg", .5, .40, 1.7, "Fruncido elástico", "se adapta a tu figura", None),
    ],
    final=("perla/perla-negro.jpg", .5, .35, 3.0),
    cta=dict(precio=CODIGO, antes=PRECIO, linea="con el código NAVIDAD10", boton="LO QUIERO"))

_panel = r.panel


def panel(d, im, x0, ancho, alto_util, y0, esc, t_esc, cta, t_total, dur_total, es_final, compacto):
    """El panel original con la etiqueta de arriba de cada vídeo en vez de «REGALOS DE NAVIDAD Y REYES»."""
    k = 0.84 if compacto else 1.0
    f = fuente(F_BLACK, int(24 * k))
    bb = f.getbbox("ÁHgy"); alto = bb[3] - bb[1] + 18
    _panel(d, im, x0, ancho, alto_util, y0, esc, t_esc, cta, t_total, dur_total, es_final, compacto)
    w = d.textlength("REGALOS DE NAVIDAD Y REYES", font=f) + 40
    d.rectangle((x0 + (ancho - w) / 2, y0 - 2, x0 + (ancho + w) / 2, y0 + alto + 2), fill=CREMA)
    pastilla(d, x0, ancho, y0, KICKER["txt"], f, GRANATE, BLANCO, 1.0)


r.panel = panel


def encaja(nombre, w, h, fy=0.4):
    im = Image.open(F / nombre).convert("RGB")
    esc = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = min(max(round(im.height * fy - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))


def centro(d, x0, ancho, y, txt, f, c):
    d.text((x0 + (ancho - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=c)
    return y + int(f.size * 1.18)


def bloque(d, x0, ancho, y, txt, f, c):
    for ln in r.lineas(d, txt, f, ancho):
        y = centro(d, x0, ancho, y, ln, f, c)
    return y


def precio(d, x0, ancho, y, k=1.0):
    y = centro(d, x0, ancho, y, CODIGO, fuente(F_BLACK, int(84 * k)), ROJO)
    f = fuente(F_BOLD, int(30 * k)); s = "hoy " + PRECIO
    x = x0 + (ancho - d.textlength(s, font=f)) / 2
    d.text((x, y), "hoy ", font=f, fill=GRIS)
    tachado(d, x + d.textlength("hoy ", font=f), y, PRECIO, f, GRIS, ROJO)
    y += int(46 * k)
    y = centro(d, x0, ancho, y, "con el código NAVIDAD10", fuente(F_BOLD, int(28 * k)), TINTA)
    return centro(d, x0, ancho, y, "Solo hasta el 31/12", fuente(F_BLACK, int(30 * k)), ROJO)


def imagen():
    # 4:5 · foto negra de protagonista y el texto en una columna, sin tapar la foto
    W, H, FW = 1080, 1350, 600
    im = Image.new("RGB", (W, H), CREMA)
    im.paste(encaja("perla-negro.jpg", FW, H, 0.45), (0, 0))
    d = ImageDraw.Draw(im)
    x0, ancho = FW + 24, W - FW - 48
    lg = r.logo(330); im.paste(lg, (x0 + (ancho - lg.width) // 2, 44), lg)
    y = 44 + lg.height + 30
    y = pastilla(d, x0, ancho, y, "NOCHEVIEJA Y CENAS", fuente(F_BLACK, 22), GRANATE, BLANCO, 1.0) + 24
    y = bloque(d, x0, ancho, y, "¿«No tengo nada que ponerme»?", fuente(F_BLACK, 46), TINTA) + 8
    y = bloque(d, x0, ancho, y, "Tus vaqueros + Perla = look de fiesta", fuente(F_CORM_IT, 34), GRANATE) + 6
    y = centro(d, x0, ancho, y, "PERLA", fuente(F_ITALIANA, 76), TINTA)
    y = centro(d, x0, ancho, y, "top de malla con perlas", fuente(F_MED, 24), GRIS) + 12
    y = precio(d, x0, ancho, y, 0.86) + 22
    y = centro(d, x0, ancho, y, "También en", fuente(F_BOLD, 22), TINTA) + 4
    tw, th = 170, 210
    for i, (n, nombre) in enumerate([("perla-rosa.jpg", "Rosa"), ("perla-beige.jpg", "Beige")]):
        x = x0 + (ancho - 2 * tw - 24) // 2 + i * (tw + 24)
        im.paste(encaja(n, tw, th, 0.35), (x, y))
        centro(d, x, tw, y + th + 6, nombre, fuente(F_MED, 22), GRIS)
    centro(d, x0, ancho, H - 92, "Envío gratis · tallas S a XXL", fuente(F_BOLD, 26), TINTA)
    centro(d, x0, ancho, H - 58, "30 días para cambiar la talla", fuente(F_MED, 24), GRIS)
    im.save(SALIDA / "56-perla-imagen-4x5.jpg", quality=94)
    # 9:16 · texto arriba (bajo el perfil), foto grande y los otros colores a la derecha
    W, H, BANDA = 1080, 1920, 640
    im = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(im)
    lg = r.logo(300); im.paste(lg, ((W - lg.width) // 2, 160), lg)
    y = pastilla(d, 0, W, 285, "NOCHEVIEJA Y CENAS", fuente(F_BLACK, 24), GRANATE, BLANCO, 1.0) + 18
    y = centro(d, 0, W, y, "¿«No tengo nada que ponerme»?", fuente(F_BLACK, 56), TINTA) + 2
    y = centro(d, 0, W, y, "Tus vaqueros + Perla = look de fiesta", fuente(F_CORM_IT, 42), GRANATE) + 10
    fg, fp, fc = fuente(F_BOLD, 30), fuente(F_BLACK, 56), fuente(F_BOLD, 27)
    a, b, c = "hoy " + PRECIO + " ", CODIGO, "con NAVIDAD10 · hasta el 31/12"
    wa, wb, wc = d.textlength(a, font=fg), d.textlength(b, font=fp), d.textlength(c, font=fc)
    x = (W - (wa + 18 + wb + 18 + wc)) / 2
    d.text((x, y + 14), "hoy ", font=fg, fill=GRIS)
    tachado(d, x + d.textlength("hoy ", font=fg), y + 14, PRECIO, fg, GRIS, ROJO)
    d.text((x + wa + 18, y), b, font=fp, fill=ROJO)
    d.text((x + wa + 18 + wb + 18, y + 16), c, font=fc, fill=TINTA)
    FW = 700
    im.paste(encaja("perla-negro.jpg", FW, H - BANDA, 0.45), (0, BANDA))
    x0, ancho = FW, W - FW
    y = BANDA + 40
    y = centro(d, x0, ancho, y, "También en", fuente(F_BOLD, 26), TINTA) + 8
    for n, nombre in [("perla-rosa.jpg", "Rosa"), ("perla-beige.jpg", "Beige")]:
        im.paste(encaja(n, 300, 380, 0.38), (x0 + (ancho - 300) // 2, y))
        y = centro(d, x0, ancho, y + 386, nombre, fuente(F_MED, 26), GRIS) + 22
    y = centro(d, x0, ancho, y + 10, "Tallas S a XXL", fuente(F_BOLD, 26), TINTA)
    y = centro(d, x0, ancho, y, "Envío gratis", fuente(F_MED, 25), GRIS)
    centro(d, x0, ancho, y, "30 días de cambio", fuente(F_MED, 25), GRIS)
    im.save(SALIDA / "56-perla-imagen-9x16.jpg", quality=94)


def collage():
    fotos = [("perla-negro.jpg", "Negro", .42), ("perla-rosa.jpg", "Rosa", .42), ("perla-beige.jpg", "Beige", .42)]
    for nombre, W, H, cab, pie in (("4x5", 1080, 1350, 250, 230), ("9x16", 1080, 1920, 470, 330)):
        im = Image.new("RGB", (W, H), CREMA)
        d = ImageDraw.Draw(im)
        y0 = 40 if nombre == "4x5" else 160                 # en 9:16, debajo del nombre del perfil
        lg = r.logo(260); im.paste(lg, ((W - lg.width) // 2, y0), lg)
        y = y0 + lg.height + 22
        y = centro(d, 0, W, y, "¿Cuál te pones en Nochevieja?", fuente(F_BLACK, 54 if nombre == "4x5" else 60), TINTA)
        centro(d, 0, W, y + 2, "Perla · top de malla con perlas", fuente(F_CORM_IT, 38 if nombre == "4x5" else 44), GRANATE)
        gap = 8
        fw = (W - 4 * gap) // 3
        fh = H - cab - pie
        for i, (n, et, fy) in enumerate(fotos):
            x = gap + i * (fw + gap)
            im.paste(encaja(n, fw, fh, fy), (x, cab))
            f = fuente(F_BLACK, 28)
            w = d.textlength(et, font=f) + 36
            d.rounded_rectangle((x + (fw - w) / 2, cab + fh - 64, x + (fw + w) / 2, cab + fh - 18), radius=23, fill=CREMA)
            d.text((x + (fw - w) / 2 + 18, cab + fh - 61), et, font=f, fill=TINTA)
        y = cab + fh + (22 if nombre == "4x5" else 40)
        fg, fp, fc = fuente(F_BOLD, 30), fuente(F_BLACK, 58), fuente(F_BOLD, 27)
        a, b, c = "hoy " + PRECIO + " ", CODIGO, "con NAVIDAD10 · hasta el 31/12"
        wa, wb, wc = d.textlength(a, font=fg), d.textlength(b, font=fp), d.textlength(c, font=fc)
        x = (W - (wa + 18 + wb + 18 + wc)) / 2
        d.text((x, y + 16), "hoy ", font=fg, fill=GRIS)
        tachado(d, x + d.textlength("hoy ", font=fg), y + 16, PRECIO, fg, GRIS, ROJO)
        d.text((x + wa + 18, y), b, font=fp, fill=ROJO)
        d.text((x + wa + 18 + wb + 18, y + 18), c, font=fc, fill=TINTA)
        y += 80
        centro(d, 0, W, y, "Tallas S a XXL · Envío gratis · 30 días de cambio", fuente(F_MED, 28), GRIS)
        im.save(SALIDA / f"57-perla-collage-{nombre}.jpg", quality=94)


if __name__ == "__main__":
    pedidos = sys.argv[1:] or ["54", "55", "56", "57"]
    if "56" in pedidos:
        imagen(); print("56 ok")
    if "57" in pedidos:
        collage(); print("57 ok")
    for nombre, v in r.VIDEOS.items():
        if nombre[:2] in pedidos and "perla" in nombre:
            KICKER["txt"] = v["kicker"]
            for formato in ("9x16", "4x5"):
                r.render(nombre, formato)
