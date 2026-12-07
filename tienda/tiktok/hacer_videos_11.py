"""31 y 32 · Creativos de Navidad (07/12). Oferta REAL comprobada en Shopify: 2 prendas -15 %, 3 -20 %, 4 -30 %
automático en el carrito y código NAVIDAD10 (-10 % con una prenda), hasta el 31/12 a las 23:59.
31 CENA DE EMPRESA · dolor «¿qué me pongo?» : Andrea corto 64,90 · Noelia 69,90 · Marta corto 69,90 (139,90) ·
   Soraya conjunto 85,90 (162,80)
32 OFERTAS DE NAVIDAD · emoción: estrenar en Nochevieja · Ivana 74,90 (125,90) · Pilar rojo 89,90 (150,90) ·
   Dafne dorado 84,90 (142,90) · Nai 99,90 (167,90)
Uso: python3 hacer_videos_11.py [31 32 posts]"""
import sys
from PIL import Image, ImageDraw
from hacer_videos import W, H, fuente, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, SALIDA
from hacer_videos_2 import recorte, back, precio, tachado, unir, whip, F_BLACK
from hacer_videos_3 import centrar, ajusta
from hacer_videos_4 import top_item
from hacer_videos_5 import dolor, garantia, palabras, AMARILLO
from hacer_videos_10 import prenda, post

def cantidad_nav(dur=3.0):
    filas = [("2 prendas", "-15 %"), ("3 prendas", "-20 %"), ("4 prendas", "-30 %")]
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        centrar(d, 330, "Ofertas de Navidad:", fuente(F_BOLD, 64), BLANCO)
        centrar(d, 420, "cuantas más, más barato", fuente(F_BOLD, 64), BLANCO)
        for i, (a, b) in enumerate(filas):
            e = back((t - 0.25 - 0.25 * i) / 0.35)
            if e <= 0:
                continue
            y = 620 + i * 230
            x0 = 120 + int((1 - min(e, 1)) * 80)
            d.rounded_rectangle((x0, y, W - 120, y + 180), radius=30, fill=ROJO if i == 2 else (40, 40, 40))
            d.text((x0 + 50, y + 42), a, font=fuente(F_BLACK, 80), fill=BLANCO)
            fb = fuente(F_BLACK, 90)
            d.text((W - 170 - d.textlength(b, font=fb), y + 36), b, font=fb, fill=BLANCO)
        if t > 1.4:
            centrar(d, 1360, "¿Solo una prenda? Código NAVIDAD10: -10 %", fuente(F_BOLD, 48), AMARILLO)
        return base
    return render, dur

def cierre(foto, foco, linea, envio, dur=3.6):
    def render(t):
        base = recorte(foto, W, H, 1.05, foco).convert("RGBA")
        base = Image.alpha_composite(base, Image.new("RGBA", (W, H), (0, 0, 0, 175)))
        d = ImageDraw.Draw(base)
        s = back(t / 0.35)
        fl = ajusta(d, linea, F_BLACK, 120, W - 120)
        centrar(d, 420, linea, fuente(F_BLACK, max(8, int(fl.size * max(s, .05)))), BLANCO)
        if t > 0.35:
            s2 = "HASTA EL 31 DE DICIEMBRE"; f2 = ajusta(d, s2, F_BLACK, 76, W - 180); w = d.textlength(s2, font=f2)
            d.rounded_rectangle(((W - w) / 2 - 36, 620, (W + w) / 2 + 36, 740), radius=24, fill=ROJO)
            d.text(((W - w) / 2, 636), s2, font=f2, fill=BLANCO)
        if t > 0.8:
            s3 = "inesolmedo.com"; f3 = fuente(F_BOLD, 66); w = d.textlength(s3, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 44, 860, (W + w) / 2 + 44, 976), radius=58, fill=BLANCO)
            d.text(((W - w) / 2, 876), s3, font=f3, fill=NEGRO)
            centrar(d, 1020, "Envío gratis · 30 días para devolverlo", fuente(F_BOLD, 44), (235, 235, 235))
        if t > 1.3:
            palabras(d, 1250, envio, fuente(F_BLACK, 66), AMARILLO, t, 1.3, 0.08)
        return base.convert("RGB")
    return render, dur

V31 = [
    dolor("andrea-corto", "¡PARA!", "Faltan días para la cena de empresa… y sigues sin saber qué ponerte.",
          "Arreglada, pero sin pasarte.", 3.4, (0.5, 0.35)),
    prenda("andrea-corto", "Andrea", "Lentejuelas que brillan en cada movimiento", 64.90, (0.5, 0.35)),
    prenda("noelia/m8", "Noelia", "Corsé interior que estructura", 69.90, (0.5, 0.45)),
    prenda("marta-corto", "Marta", "Vestido corto con sobrefalda", 69.90, (0.5, 0.4)),
    prenda("soraya", "Soraya", "Conjunto de satén: top + palazzo", 85.90, (0.5, 0.4)),
    cantidad_nav(3.0),
    garantia(1.6),
    cierre("andrea-corto", (0.5, 0.35), "Tu look de cena, resuelto.", "Envíaselo a tu compañera que tampoco sabe qué ponerse"),
]
V32 = [
    dolor("dafne-oro", "¡NO DESLICES!", "Nochevieja solo hay una al año…",
          "¿y vas a estrenar algo?", 3.2, (0.5, 0.4)),
    top_item("ivana/i3", "Ivana", "Vestido largo de pedrería dorado", 74.90, 125.90, 1, 1.8),
    top_item("pilar-rojo", "Pilar", "Vestido largo bardot rojo", 89.90, 150.90, 2, 1.8),
    top_item("dafne-oro", "Dafne", "Vestido largo de pedrería", 84.90, 142.90, 3, 1.8),
    top_item("nai-negro", "Nai", "Vestido con faja integrada", 99.90, 167.90, 4, 1.8),
    cantidad_nav(3.0),
    garantia(1.6),
    cierre("ivana/i1", (0.5, 0.4), "Este año, estrena.", "Envíaselo a tu amiga con la que vas a recibir el año"),
]

def post_navidad():
    PW, PH = 1080, 1350
    base = Image.new("RGB", (PW, PH), NEGRO)
    for k, (f, foco) in enumerate([("ivana/i3", (0.5, 0.35)), ("pilar-rojo", (0.5, 0.35)), ("dafne-oro", (0.5, 0.35))]):
        base.paste(recorte(f, 352, 620, 1.0, foco), (6 + k * 358, 250))
    d = ImageDraw.Draw(base)
    def c(y, s, f, col): d.text(((PW - d.textlength(s, font=f)) / 2, y), s, font=f, fill=col)
    c(45, "OFERTAS DE NAVIDAD", ajusta(d, "OFERTAS DE NAVIDAD", F_BLACK, 104, PW - 60), BLANCO)
    c(180, "Hasta el 31 de diciembre · 23:59", fuente(F_BOLD, 40), AMARILLO)
    for k, (n, vn) in enumerate([("IVANA", 74.90), ("PILAR", 89.90), ("DAFNE", 84.90)]):
        x = 6 + k * 358
        d.rectangle((x, 800, x + 352, 870), fill=(20, 20, 20))
        f = fuente(F_BOLD, 30); s = f"{n}  {precio(vn)}"
        d.text((x + (352 - d.textlength(s, font=f)) / 2, 818), s, font=f, fill=BLANCO)
    for i, (a, b) in enumerate([("2 prendas", "-15 %"), ("3 prendas", "-20 %"), ("4 prendas", "-30 %")]):
        y = 905 + i * 100
        d.rounded_rectangle((120, y, PW - 120, y + 82), radius=20, fill=ROJO if i == 2 else (45, 45, 45))
        d.text((160, y + 16), a, font=fuente(F_BLACK, 46), fill=BLANCO)
        fb = fuente(F_BLACK, 50); d.text((PW - 160 - d.textlength(b, font=fb), y + 13), b, font=fb, fill=BLANCO)
    c(1215, "¿Una sola prenda? Código NAVIDAD10: -10 %", fuente(F_BOLD, 36), AMARILLO)
    c(1270, "inesolmedo.com · Envío gratis · 30 días para devolverlo", fuente(F_MED, 32), (220, 220, 220))
    return base

if __name__ == "__main__":
    q = sys.argv[1:] or ["31", "32", "posts"]
    if "31" in q: montar("31-cena-de-empresa", unir(V31, whip))
    if "32" in q: montar("32-ofertas-navidad", unir(V32, whip))
    if "posts" in q:
        post("¿Cena de empresa y nada que ponerte?", "Arreglada, pero sin pasarte",
             [("andrea-corto", "Andrea", "Lentejuelas", 64.90, (0.5, 0.35)), ("noelia/m8", "Noelia", "Corsé que estructura", 69.90, (0.5, 0.4)),
              ("marta-corto", "Marta", "Con sobrefalda", 69.90, (0.5, 0.35)), ("soraya", "Soraya", "Conjunto de satén", 85.90, (0.5, 0.35))],
             "Navidad: 2 prendas -15 % · 4 prendas -30 %").save(SALIDA / "posts" / "post-cena-de-empresa-4x5.jpg", quality=93)
        post_navidad().save(SALIDA / "posts" / "post-ofertas-navidad-4x5.jpg", quality=93)
        print("posts ok")
