"""5 publicaciones para el feed de Facebook e Instagram (1080x1350), con gancho de dolor/emoción.
Precios comprobados en la tienda el 30/11/2026. Uso: python3 hacer_posts.py"""
from pathlib import Path
from PIL import Image, ImageDraw
from hacer_videos import fuente, NEGRO, BLANCO, ROJO, F_BOLD, F_MED
from hacer_videos_2 import img, recorte, precio, tachado, F_BLACK
from hacer_videos_3 import ajusta

W, H = 1080, 1350
AMARILLO = (255, 214, 0)
SAL = Path(__file__).resolve().parent / "posts"
SAL.mkdir(exist_ok=True)

def centrar(d, y, s, f, c):
    d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=c)

def degradado(base, desde, alpha=230, arriba=False):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    rango = range(0, desde) if arriba else range(desde, H)
    for y in rango:
        p = (desde - y) / desde if arriba else (y - desde) / (H - desde)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(alpha * min(1, p * 1.3))))
    return Image.alpha_composite(base.convert("RGBA"), capa)

def etiqueta(d, x, y, txt, f, fondo, color, pad=(22, 12)):
    w = d.textlength(txt, font=f)
    bb = f.getbbox(txt)
    d.rounded_rectangle((x, y, x + w + 2 * pad[0], y + bb[3] + 2 * pad[1]), radius=12, fill=fondo)
    d.text((x + pad[0], y + pad[1]), txt, font=f, fill=color)
    return x + w + 2 * pad[0]

def marca(d, y=1290, color=BLANCO):
    centrar(d, y, "inesolmedo.com", fuente(F_BOLD, 34), color)

def p1_nai():
    base = recorte("nai-negro", W, H, 1.0, (0.47, 0.42)).convert("RGBA")
    base = degradado(base, 380, 210, arriba=True)
    base = degradado(base, 780, 240)
    d = ImageDraw.Draw(base)
    etiqueta(d, 60, 60, "¿TE PASA?", fuente(F_BLACK, 40), AMARILLO, NEGRO)
    d.text((60, 150), "Ese vestido que te encanta…", font=fuente(F_BLACK, 58), fill=BLANCO)
    d.text((60, 220), "pero lo marca todo.", font=fuente(F_BLACK, 58), fill=BLANCO)
    d.text((60, 900), "Este lleva la faja", font=fuente(F_BLACK, 84), fill=BLANCO)
    d.text((60, 995), "cosida dentro.", font=fuente(F_BLACK, 84), fill=AMARILLO)
    d.text((62, 1110), "NAI · Drapeado que disimula el abdomen · XS a 4XL", font=fuente(F_MED, 32), fill=(230, 230, 230))
    fp = fuente(F_BLACK, 62)
    d.text((60, 1170), precio(99.90), font=fp, fill=BLANCO)
    x = 60 + d.textlength(precio(99.90), font=fp) + 24
    tachado(d, x, 1188, precio(167.90), fuente(F_MED, 40), (190, 190, 190), 3)
    etiqueta(d, W - 330, 1178, "Hasta el 6/12", fuente(F_BOLD, 34), ROJO, BLANCO)
    marca(d)
    return base.convert("RGB")

def p2_repetir():
    base = Image.new("RGB", (W, H), NEGRO)
    half = W // 2
    base.paste(recorte("ivana", half - 6, 980, 1.02), (0, 370))
    base.paste(recorte("lyra", half - 6, 980, 1.02), (half + 6, 370))
    d = ImageDraw.Draw(base)
    centrar(d, 60, "¿Otra vez el mismo vestido", fuente(F_BLACK, 62), BLANCO)
    centrar(d, 140, "en todas las fotos?", fuente(F_BLACK, 62), BLANCO)
    s = "Por lo que costaba uno, llévate dos"
    f = fuente(F_BOLD, 44)
    w = d.textlength(s, font=f)
    d.rounded_rectangle(((W - w) / 2 - 30, 245, (W + w) / 2 + 30, 325), radius=14, fill=AMARILLO)
    centrar(d, 258, s, f, NEGRO)
    for x, n, vn, va in [(30, "IVANA", 74.90, 149.90), (half + 36, "LYRA", 74.90, 149.90)]:
        d.rounded_rectangle((x, 1140, x + half - 66, 1320), radius=18, fill=(15, 15, 15))
        d.text((x + 26, 1158), n, font=fuente(F_BLACK, 48), fill=BLANCO)
        d.text((x + 26, 1222), precio(vn), font=fuente(F_BLACK, 52), fill=(255, 80, 90))
        tachado(d, x + 270, 1236, precio(va), fuente(F_MED, 34), (170, 170, 170), 3)
    # sello -50 %
    d.ellipse((half - 90, 680, half + 90, 860), fill=ROJO, outline=BLANCO, width=6)
    centrar(d, 733, "-50%", fuente(F_BLACK, 60), BLANCO)
    return base

def p3_cesta():
    base = Image.new("RGB", (W, H), (246, 246, 246))
    d = ImageDraw.Draw(base)
    centrar(d, 70, "¿Gastarte más de 140 €", fuente(F_BLACK, 60), NEGRO)
    centrar(d, 150, "en un look de una noche?", fuente(F_BLACK, 60), NEGRO)
    centrar(d, 260, "Mejor así:", fuente(F_MED, 46), (90, 90, 90))
    filas = [("2 prendas", "-15 %"), ("3 prendas", "-20 %"), ("4 prendas", "-30 %")]
    for i, (a, b) in enumerate(filas):
        y = 350 + i * 130
        fondo = ROJO if i == 2 else NEGRO
        d.rounded_rectangle((140, y, W - 140, y + 110), radius=20, fill=fondo)
        d.text((190, y + 22), a, font=fuente(F_BLACK, 58), fill=BLANCO)
        fb = fuente(F_BLACK, 58)
        d.text((W - 190 - d.textlength(b, font=fb), y + 22), b, font=fb, fill=BLANCO)
    tw = 300
    for k, f in enumerate(["azucena", "aurora-ciruela", "regina"]):
        base.paste(recorte(f, tw, 420, 1.08, (0.5, 0.35)), (60 + k * (tw + 30), 760))
    d.text((60, 1200), "Corsé + top + abrigo: 113,36 € (en vez de 141,70 €)", font=fuente(F_BOLD, 36), fill=NEGRO)
    d.text((60, 1252), "Se aplica solo en el carrito · Hasta el 6/12", font=fuente(F_MED, 32), fill=(110, 110, 110))
    marca(d, 1300, NEGRO)
    return base

def p4_estola():
    base = recorte("abril-estola", W, H, 1.0, (0.5, 0.4)).convert("RGBA")
    base = degradado(base, 420, 200, arriba=True)
    base = degradado(base, 900, 235)
    d = ImageDraw.Draw(base)
    etiqueta(d, 60, 60, "¿TIRANTES EN DICIEMBRE?", fuente(F_BLACK, 44), AMARILLO, NEGRO)
    d.text((60, 160), "Que el frío no te", font=fuente(F_BLACK, 66), fill=BLANCO)
    d.text((60, 240), "estropee el look.", font=fuente(F_BLACK, 66), fill=BLANCO)
    d.text((60, 1010), "Estola de chifón", font=fuente(F_BLACK, 70), fill=BLANCO)
    d.text((62, 1095), "Ligera, sobre los hombros o al cuello", font=fuente(F_MED, 36), fill=(230, 230, 230))
    fp = fuente(F_BLACK, 66)
    d.text((60, 1150), precio(20.90), font=fp, fill=AMARILLO)
    tachado(d, 60 + d.textlength(precio(20.90), font=fp) + 24, 1170, precio(35.90), fuente(F_MED, 40), (190, 190, 190), 3)
    etiqueta(d, W - 360, 1162, "12 colores", fuente(F_BOLD, 34), BLANCO, NEGRO)
    marca(d)
    return base.convert("RGB")

def p5_codigo():
    base = recorte("isabela", W, H, 1.0, (0.5, 0.4)).convert("RGBA")
    base = degradado(base, 500, 120)
    d = ImageDraw.Draw(base)
    # tique del código
    x0, y0, x1, y1 = 110, 760, W - 110, 1180
    d.rounded_rectangle((x0, y0, x1, y1), radius=30, fill=BLANCO)
    for yy in range(y0 + 20, y1 - 20, 26):
        d.line([(x0 + 24, yy), (x0 + 24, yy + 12)], fill=(200, 200, 200), width=3)
    centrar(d, y0 + 30, "¿Te llevas solo una prenda?", fuente(F_BOLD, 42), NEGRO)
    s = "BLACK10"
    f = fuente(F_BLACK, 130)
    w = d.textlength(s, font=f)
    d.rectangle(((W - w) / 2 - 24, y0 + 100, (W + w) / 2 + 24, y0 + 270), outline=ROJO, width=6)
    centrar(d, y0 + 110, s, f, NEGRO)
    centrar(d, y0 + 290, "-10 % extra sobre precios ya rebajados", fuente(F_BOLD, 38), ROJO)
    centrar(d, y0 + 345, "Con 2 o más, descuento automático hasta -30 %", fuente(F_MED, 30), (110, 110, 110))
    etiqueta(d, 60, 60, "ÚLTIMOS DÍAS · HASTA EL 6/12", fuente(F_BLACK, 40), ROJO, BLANCO)
    marca(d)
    return base.convert("RGB")

POSTS = {"post1-nai-faja": p1_nai, "post2-mismo-vestido": p2_repetir, "post3-cuantas-mas": p3_cesta,
         "post4-estola-frio": p4_estola, "post5-codigo-black10": p5_codigo}

if __name__ == "__main__":
    for n, fn in POSTS.items():
        fn().save(SAL / f"{n}.jpg", quality=92)
        print(n)
