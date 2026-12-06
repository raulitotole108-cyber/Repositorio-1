"""26 y 27 · Más creativos del 06/12 (último día de los descuentos por cantidad y BLACK10, hasta las 23:59).
26 ABRIGOS · dolor: tiritar con el vestido de fiesta. Calipso 109,90 (189,90), Brigitte 99,90 (179,90),
   Úrsula entallado 109,90 (189,90), Lorena chaqueta 64,90 (108,90).
27 LOOK DE 4 PIEZAS · dolor: «no tengo nada que ponerme». Aurora top leopardo 40,90 + Soraya palazzo leopardo 55,90
   + Azucena corsé 45,90 + Abril estola 20,90 = 163,60 € → con el -30 % del carrito (4 prendas) = 114,52 €.
Todos los precios comprobados en Shopify el 06/12. Uso: python3 hacer_videos_9.py"""
from PIL import Image, ImageDraw
from hacer_videos import W, H, ease, fuente, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, SALIDA
from hacer_videos_2 import recorte, back, precio, tachado, unir, whip, F_BLACK
from hacer_videos_3 import centrar
from hacer_videos_4 import top_item
from hacer_videos_5 import dolor, garantia, palabras, AMARILLO
from hacer_videos_8 import cantidad

def final(foto, foco, envio, dur=3.6):
    def render(t):
        base = recorte(foto, W, H, 1.05, foco).convert("RGBA")
        base = Image.alpha_composite(base, Image.new("RGBA", (W, H), (0, 0, 0, 175)))
        d = ImageDraw.Draw(base)
        s = back(t / 0.35)
        centrar(d, 420, "ACABA HOY", fuente(F_BLACK, int(170 * max(s, .05))), BLANCO)
        if t > 0.35:
            s2 = "A LAS 23:59"; f2 = fuente(F_BLACK, 110); w = d.textlength(s2, font=f2)
            d.rounded_rectangle(((W - w) / 2 - 40, 640, (W + w) / 2 + 40, 790), radius=24, fill=ROJO)
            d.text(((W - w) / 2, 655), s2, font=f2, fill=BLANCO)
        if t > 0.8:
            s3 = "inesolmedo.com"; f3 = fuente(F_BOLD, 66); w = d.textlength(s3, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 44, 900, (W + w) / 2 + 44, 1016), radius=58, fill=BLANCO)
            d.text(((W - w) / 2, 916), s3, font=f3, fill=NEGRO)
        if t > 1.3:
            palabras(d, 1200, envio, fuente(F_BLACK, 66), AMARILLO, t, 1.3, 0.08)
        return base.convert("RGB")
    return render, dur

# ---------- 26 · ABRIGOS ----------
ABRIGOS = [
    dolor("calipso", "¡ALTO!", "Vestidazo de fiesta… y tiritando en la puerta del restaurante.",
          "¿Y si el abrigo también es parte del look?", 3.4, (0.5, 0.4)),
    top_item("calipso", "Calipso", "Abrigo largo de paño", 109.90, 189.90, 1, 1.8),
    top_item("brigitte", "Brigitte", "Gabardina de efecto piel", 99.90, 179.90, 2, 1.8),
    top_item("ursula", "Úrsula", "Abrigo largo entallado", 109.90, 189.90, 3, 1.8),
    top_item("lorena", "Lorena", "Chaqueta corta de pelo", 64.90, 108.90, 4, 1.8),
    cantidad(3.0),
    garantia(1.6),
    final("calipso", (0.5, 0.4), "Envíaselo a tu amiga que siempre pasa frío a la salida"),
]

# ---------- 27 · LOOK DE 4 PIEZAS ----------
PIEZAS = [("aurora-leopardo", "Top Aurora", 40.90, (0.5, 0.25)), ("soraya", "Palazzo Soraya", 55.90, (0.5, 0.75)),
          ("azucena", "Corsé Azucena", 45.90, (0.5, 0.3)), ("abril-estola", "Estola Abril", 20.90, (0.5, 0.4))]

def suma(dur=4.6):
    total = sum(p[2] for p in PIEZAS)
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        centrar(d, 120, "4 prendas, mil looks", fuente(F_BLACK, 76), BLANCO)
        cw, ch = 500, 560
        for i, (foto, nom, pv, foco) in enumerate(PIEZAS):
            e = back((t - 0.15 * i) / 0.35)
            if e <= 0:
                continue
            x, y = 26 + (i % 2) * (cw + 28), 260 + (i // 2) * (ch + 110)
            base.paste(recorte(foto, cw, ch, 1.0, foco), (x, y + int((1 - min(e, 1)) * 40)))
            d.text((x + 6, y + ch + 14), nom, font=fuente(F_BOLD, 40), fill=BLANCO)
            fp = fuente(F_BLACK, 40)
            d.text((x + cw - d.textlength(precio(pv), font=fp) - 6, y + ch + 14), precio(pv), font=fp, fill=AMARILLO)
        if t > 1.2:
            a = ease((t - 1.2) / 0.4)
            pan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(pan).rounded_rectangle((60, 1570, W - 60, 1895), radius=34, fill=(200, 16, 46, int(240 * a)))
            base = Image.alpha_composite(base.convert("RGBA"), pan).convert("RGB")
            d = ImageDraw.Draw(base)
            f = fuente(F_MED, 46)
            s = "Las 4 por"
            tachado(d, (W - d.textlength(s + " " + precio(total), font=f)) / 2 + d.textlength(s + " ", font=f), 1590, precio(total), f, (255, 220, 220), 4)
            d.text(((W - d.textlength(s + " " + precio(total), font=f)) / 2, 1590), s, font=f, fill=BLANCO)
            if t > 1.8:
                s2 = back((t - 1.8) / 0.35)
                centrar(d, 1655, precio(round(total * 0.7, 2)), fuente(F_BLACK, int(130 * max(s2, .05))), BLANCO)
            if t > 2.4:
                centrar(d, 1825, "-30 % automático en el carrito", fuente(F_BOLD, 40), BLANCO)
        return base
    return render, dur

LOOK = [
    dolor("soraya", "¡ESPERA!", "«No tengo nada que ponerme»… otra vez, delante del armario lleno.",
          "¿Y si te faltan las piezas, no la ropa?", 3.4, (0.5, 0.4)),
    suma(4.6),
    cantidad(3.0),
    garantia(1.6),
    final("azucena", (0.5, 0.35), "Envíaselo a tu amiga que dice que no tiene nada que ponerse"),
]

def post_look():
    PW, PH = 1080, 1350
    total = sum(p[2] for p in PIEZAS)
    base = Image.new("RGB", (PW, PH), NEGRO)
    d = ImageDraw.Draw(base)
    def c(y, s, f, col): d.text(((PW - d.textlength(s, font=f)) / 2, y), s, font=f, fill=col)
    c(40, "«No tengo nada que ponerme»", fuente(F_BLACK, 62), BLANCO)
    c(120, "Último día: 4 prendas -30 %", fuente(F_BOLD, 44), AMARILLO)
    cw, ch = 515, 420
    for i, (foto, nom, pv, foco) in enumerate(PIEZAS):
        x, y = 17 + (i % 2) * (cw + 16), 200 + (i // 2) * (ch + 70)
        base.paste(recorte(foto, cw, ch, 1.0, foco), (x, y))
        d.text((x + 6, y + ch + 10), nom, font=fuente(F_BOLD, 34), fill=BLANCO)
        fp = fuente(F_BLACK, 34)
        d.text((x + cw - d.textlength(precio(pv), font=fp) - 6, y + ch + 10), precio(pv), font=fp, fill=AMARILLO)
    d.rounded_rectangle((60, 1165, PW - 60, 1290), radius=26, fill=ROJO)
    f = fuente(F_MED, 36); s = "Las 4: " + precio(total)
    tachado(d, (PW - d.textlength(s, font=f)) / 2 + d.textlength("Las 4: ", font=f), 1180, precio(total), f, (255, 220, 220), 3)
    d.text(((PW - d.textlength(s, font=f)) / 2, 1180), "Las 4: ", font=f, fill=BLANCO)
    c(1222, precio(round(total * 0.7, 2)) + " con el -30 % del carrito", fuente(F_BLACK, 46), BLANCO)
    c(1302, "Acaba hoy 23:59 · inesolmedo.com · Envío gratis", fuente(F_MED, 32), (220, 220, 220))
    return base

def post_abrigos():
    PW, PH = 1080, 1350
    base = Image.new("RGB", (PW, PH), NEGRO)
    d = ImageDraw.Draw(base)
    def c(y, s, f, col): d.text(((PW - d.textlength(s, font=f)) / 2, y), s, font=f, fill=col)
    c(40, "¿Tiritando a la salida?", fuente(F_BLACK, 72), BLANCO)
    c(132, "El abrigo también es parte del look", fuente(F_BOLD, 40), AMARILLO)
    items = [("calipso", "CALIPSO", 109.90, 189.90), ("brigitte", "BRIGITTE", 99.90, 179.90),
             ("ursula", "ÚRSULA", 109.90, 189.90), ("lorena", "LORENA", 64.90, 108.90)]
    cw, ch = 515, 430
    for i, (foto, n, vn, va) in enumerate(items):
        x, y = 17 + (i % 2) * (cw + 16), 205 + (i // 2) * (ch + 80)
        base.paste(recorte(foto, cw, ch, 1.0, (0.5, 0.35)), (x, y))
        f = fuente(F_BOLD, 32)
        d.text((x + 6, y + ch + 12), n, font=f, fill=BLANCO)
        fp = fuente(F_BLACK, 34); sp = precio(vn)
        xp = x + cw - d.textlength(sp, font=fp) - 6
        d.text((xp, y + ch + 10), sp, font=fp, fill=AMARILLO)
        tachado(d, xp - d.textlength(precio(va), font=fuente(F_MED, 26)) - 14, y + ch + 16, precio(va), fuente(F_MED, 26), (170, 170, 170), 2)
    d.rounded_rectangle((60, 1200, PW - 60, 1270), radius=22, fill=ROJO)
    c(1212, "Hoy último día: 2 prendas -15 % · 4 prendas -30 %", fuente(F_BOLD, 34), BLANCO)
    c(1295, "Acaba hoy 23:59 · inesolmedo.com · Envío gratis", fuente(F_MED, 32), (220, 220, 220))
    return base

if __name__ == "__main__":
    import sys
    quiero = sys.argv[1:] or ["26", "27", "posts"]
    if "26" in quiero: montar("26-abrigos-frio", unir(ABRIGOS, whip))
    if "27" in quiero: montar("27-look-4-piezas", unir(LOOK, whip))
    if "posts" in quiero:
        post_abrigos().save(SALIDA / "posts" / "post-abrigos-frio-4x5.jpg", quality=93)
        post_look().save(SALIDA / "posts" / "post-look-4-piezas-4x5.jpg", quality=93)
        print("posts ok")
