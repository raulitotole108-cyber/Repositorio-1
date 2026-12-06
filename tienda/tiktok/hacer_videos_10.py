"""28-30 · Creativos de DOLOR que venden ropa (sin depender del Black Friday: valen desde el 07/12).
Precios actuales sin tachar (no se prometen rebajas) y beneficios copiados de cada ficha (06/12):
28 FOTOS DE NOCHEVIEJA (repetir vestido): Ivana 74,90 · Dafne dorado 84,90 · Isabela dorado 89,90 · Andrea corto 64,90
29 «TE MIRAS LA BARRIGA» (figura): Nai 99,90 (faja compresiva cosida dentro) · Noelia 69,90 (corsé interior rígido que
   estructura) · Ivana 74,90 (drapeado en la cadera que estiliza)
30 MIEDO A COMPRAR ONLINE (talla): guía de tallas en cada ficha, «si dudas, pide la más grande», envío gratis,
   30 días para cambios y devoluciones. Pilar rojo 89,90 · Marta largo 74,90 · Nai 99,90
Uso: python3 hacer_videos_10.py [28 29 30 posts]"""
import sys
from PIL import Image, ImageDraw
from hacer_videos import W, H, ease, fuente, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, SALIDA
from hacer_videos_2 import encuadre, img, recorte, back, precio, unir, whip, F_BLACK
from hacer_videos_3 import centrar, ajusta
from hacer_videos_5 import dolor, solucion, garantia, palabras, AMARILLO
from hacer_videos import velo

def prenda(foto, nombre, beneficio, pv, foco=(0.5, 0.4), dur=2.2):
    """Foto de la prenda con su beneficio real y su precio (sin tachar)."""
    def render(t):
        base = encuadre(img(foto), foco, 1.10 - 0.06 * (t / dur)).convert("RGBA")
        base = velo(base, 120)
        d = ImageDraw.Draw(base)
        if t > 0.2:
            e = ease((t - 0.2) / 0.35)
            y = 1330 + int((1 - e) * 60)
            pan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(pan).rounded_rectangle((40, y - 30, W - 40, y + 400), radius=34, fill=(10, 10, 10, int(205 * e)))
            base = Image.alpha_composite(base, pan)
            d = ImageDraw.Draw(base)
            d.text((80, y), nombre.upper(), font=fuente(F_BLACK, 104), fill=BLANCO)
            fb = fuente(F_BOLD, 50)
            yy = y + 135
            linea = ""
            for p in beneficio.split():
                if d.textlength((linea + " " + p).strip(), font=fb) > W - 170:
                    d.text((84, yy), linea, font=fb, fill=AMARILLO); yy += 62; linea = p
                else:
                    linea = (linea + " " + p).strip()
            d.text((84, yy), linea, font=fb, fill=AMARILLO)
            d.text((80, y + 280), precio(pv), font=fuente(F_BLACK, 84), fill=BLANCO)
        return base.convert("RGB")
    return render, dur

def pasos(titulo, lista, dur=3.6):
    def render(t):
        base = Image.new("RGB", (W, H), (246, 241, 234))
        d = ImageDraw.Draw(base)
        centrar(d, 300, titulo, fuente(F_BLACK, 74), NEGRO)
        for i, (a, b) in enumerate(lista):
            e = ease((t - 0.3 - 0.35 * i) / 0.35)
            if e <= 0:
                continue
            y = 520 + i * 290 + int((1 - e) * 40)
            d.ellipse((100, y, 200, y + 100), fill=(123, 30, 44))
            n = str(i + 1); fn = fuente(F_BLACK, 62)
            d.text((150 - d.textlength(n, font=fn) / 2, y + 12), n, font=fn, fill=BLANCO)
            d.text((240, y - 4), a, font=fuente(F_BLACK, 62), fill=NEGRO)
            d.text((242, y + 80), b, font=fuente(F_MED, 44), fill=(90, 80, 72))
        return base
    return render, dur

def cierre(foto, foco, linea, envio, dur=3.4):
    def render(t):
        base = recorte(foto, W, H, 1.05, foco).convert("RGBA")
        base = Image.alpha_composite(base, Image.new("RGBA", (W, H), (0, 0, 0, 170)))
        d = ImageDraw.Draw(base)
        s = back(t / 0.35)
        fl = ajusta(d, linea, F_BLACK, 96, W - 120)
        centrar(d, 470, linea, fuente(F_BLACK, max(8, int(fl.size * max(s, .05)))), BLANCO)
        if t > 0.5:
            s3 = "inesolmedo.com"; f3 = fuente(F_BOLD, 66); w = d.textlength(s3, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 44, 660, (W + w) / 2 + 44, 776), radius=58, fill=BLANCO)
            d.text(((W - w) / 2, 676), s3, font=f3, fill=NEGRO)
            centrar(d, 830, "Envío gratis · 30 días para devolverlo", fuente(F_BOLD, 44), (235, 235, 235))
        if t > 1.1:
            palabras(d, 1150, envio, fuente(F_BLACK, 66), AMARILLO, t, 1.1, 0.08)
        return base.convert("RGB")
    return render, dur

# 28 · Las fotos de Nochevieja
V28 = [
    dolor("dafne-oro", "¡OJO!", "Las fotos de Nochevieja se quedan para siempre…",
          "¿y vas a salir con el mismo vestido del año pasado?", 3.4, (0.5, 0.4)),
    prenda("ivana/i3", "Ivana", "Pedrería que brilla toda la noche · un solo hombro", 74.90),
    prenda("dafne-oro", "Dafne", "Pedrería de pies a cabeza · espalda baja", 84.90),
    prenda("isabela", "Isabela", "Corsé con varillas que moldea busto y cintura", 89.90),
    prenda("andrea-corto", "Andrea", "Lentejuelas que brillan en cada movimiento", 64.90),
    garantia(1.6),
    cierre("ivana/i1", (0.5, 0.4), "Este año, la foto es tuya.", "Envíaselo a tu amiga que repite vestido cada Nochevieja"),
]
# 29 · Te miras la barriga en todos los vestidos
V29 = [
    dolor("nai-negro", "¡QUIETO!", "Te pruebas cinco vestidos… y en todos te miras la barriga.",
          "¿Y si el vestido hiciera el trabajo por ti?", 3.4, (0.47, 0.42)),
    prenda("nai-negro", "Nai", "Faja compresiva cosida dentro: no necesitas otra", 99.90, (0.47, 0.42)),
    prenda("noelia/m8", "Noelia", "Corsé interior rígido que estructura", 69.90, (0.5, 0.45)),
    prenda("ivana/i3", "Ivana", "Drapeado en la cadera que estiliza la silueta", 74.90),
    garantia(1.6),
    cierre("nai-rojo", (0.47, 0.42), "Que el vestido trabaje por ti.", "Envíaselo a tu amiga que siempre se esconde en las fotos"),
]
# 30 · Miedo a comprar online por la talla
V30 = [
    dolor("pilar-rojo", "¡MIRA ESTO!", "¿No compras vestidos online por miedo a que no te queden bien?",
          "Así lo pides sin ningún riesgo.", 3.4, (0.5, 0.4)),
    pasos("Sin miedo a la talla", [("Guía de tallas", "en cada ficha"), ("¿Dudas entre dos?", "pide la más grande"),
                                   ("Envío gratis", "a toda España"), ("30 días", "para cambiarlo o devolverlo")], 3.8),
    prenda("pilar-rojo", "Pilar", "Vestido largo bardot con abertura", 89.90),
    prenda("marta-largo", "Marta", "Vestido largo con sobrefalda", 74.90),
    prenda("nai-negro", "Nai", "De la XS a la 4XL, con faja integrada", 99.90, (0.47, 0.42)),
    cierre("pilar-rojo", (0.5, 0.4), "Pídelo. Pruébatelo en casa.", "Envíaselo a tu amiga que nunca compra ropa online"),
]

def post(titulo, sub, items, pie):
    PW, PH = 1080, 1350
    base = Image.new("RGB", (PW, PH), NEGRO)
    d = ImageDraw.Draw(base)
    def c(y, s, f, col): d.text(((PW - d.textlength(s, font=f)) / 2, y), s, font=f, fill=col)
    ft = fuente(F_BLACK, 64)
    while d.textlength(titulo, font=ft) > PW - 60: ft = fuente(F_BLACK, ft.size - 2)
    c(40, titulo, ft, BLANCO)
    c(125, sub, fuente(F_BOLD, 40), AMARILLO)
    n = len(items); cw = (PW - 20 - 12 * (n - 1)) // n; ch = 820
    for i, (foto, nom, ben, pv, foco) in enumerate(items):
        x = 10 + i * (cw + 12)
        base.paste(recorte(foto, cw, ch, 1.0, foco), (x, 200))
        d.rectangle((x, 1020, x + cw, 1170), fill=(22, 22, 22))
        fn = fuente(F_BLACK, 36 if n > 3 else 42)
        d.text((x + (cw - d.textlength(nom.upper(), font=fn)) / 2, 1032), nom.upper(), font=fn, fill=BLANCO)
        fp = fuente(F_BLACK, 34 if n > 3 else 40)
        d.text((x + (cw - d.textlength(precio(pv), font=fp)) / 2, 1080), precio(pv), font=fp, fill=AMARILLO)
        fb = fuente(F_MED, 20 if n > 3 else 24)
        bb = ben if d.textlength(ben, font=fb) < cw - 10 else ben[:int(len(ben) * (cw - 20) / d.textlength(ben, font=fb))].rstrip() + "…"
        d.text((x + (cw - d.textlength(bb, font=fb)) / 2, 1130), bb, font=fb, fill=(210, 210, 210))
    d.rounded_rectangle((60, 1195, PW - 60, 1270), radius=22, fill=ROJO)
    c(1210, pie, fuente(F_BOLD, 34), BLANCO)
    c(1292, "inesolmedo.com · Envío gratis · 30 días para devolverlo", fuente(F_MED, 32), (220, 220, 220))
    return base

if __name__ == "__main__":
    q = sys.argv[1:] or ["28", "29", "30", "posts"]
    if "28" in q: montar("28-fotos-nochevieja", unir(V28, whip))
    if "29" in q: montar("29-te-miras-la-barriga", unir(V29, whip))
    if "30" in q: montar("30-miedo-a-la-talla", unir(V30, whip))
    if "posts" in q:
        post("Las fotos de Nochevieja son para siempre", "Este año, que brille el vestido",
             [("ivana/i3", "Ivana", "Pedrería, un hombro", 74.90, (0.5, 0.35)), ("dafne-oro", "Dafne", "Pedrería, espalda baja", 84.90, (0.5, 0.35)),
              ("isabela", "Isabela", "Corsé con varillas", 89.90, (0.5, 0.35)), ("andrea-corto", "Andrea", "Lentejuelas", 64.90, (0.5, 0.35))],
             "¿Repetir vestido? Este año no.").save(SALIDA / "posts" / "post-fotos-nochevieja-4x5.jpg", quality=93)
        post("¿Te miras la barriga en todos los vestidos?", "Que el vestido trabaje por ti",
             [("nai-negro", "Nai", "Faja cosida dentro", 99.90, (0.47, 0.38)), ("noelia/m8", "Noelia", "Corsé que estructura", 69.90, (0.5, 0.4)),
              ("ivana/i3", "Ivana", "Drapeado que estiliza", 74.90, (0.5, 0.35))],
             "Estiliza sin apretar").save(SALIDA / "posts" / "post-te-miras-la-barriga-4x5.jpg", quality=93)
        post("¿Miedo a que no te quede bien?", "Guía de tallas en cada ficha · si dudas, la más grande",
             [("pilar-rojo", "Pilar", "Bardot con abertura", 89.90, (0.5, 0.35)), ("marta-largo", "Marta", "Con sobrefalda", 74.90, (0.5, 0.35)),
              ("nai-negro", "Nai", "De la XS a la 4XL", 99.90, (0.47, 0.38))],
             "Pruébatelo en casa: 30 días para devolverlo").save(SALIDA / "posts" / "post-miedo-a-la-talla-4x5.jpg", quality=93)
        print("posts ok")
