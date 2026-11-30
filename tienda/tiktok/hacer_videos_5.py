"""Creativos de compra por impulso (regla del 29/11): DOLOR o EMOCIÓN en el primer segundo -> la prenda como
solución (beneficio real de la ficha) -> garantía -> oferta y urgencia reales -> llamada a la acción.
Recurso visual: el dolor va en blanco y negro; cuando llega la solución, vuelve el color.
17 Nai (la barriga)  ·  18 top 5 (repetir vestido)  ·  19 la cesta (gastar mucho en un look de una noche)"""
import sys, math
from PIL import Image, ImageDraw, ImageOps, ImageFilter
from hacer_videos import (W, H, FPS, ease, encuadre, fuente, logo, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, velo)
from hacer_videos_2 import (img, recorte, easeinout, back, precio, tachado, unir, whip, flash, F_BLACK, F_CORM_IT, ORO)
from hacer_videos_3 import centrar, ajusta, ps_detalle, cesta_video
from hacer_videos_4 import top_item, sello, temblor
from PIL import ImageChops

AMARILLO = (255, 214, 0)

def palabras(d, y, frase, f, color, t, t0, paso=0.12, maxw=None):
    """Escribe la frase palabra a palabra (centrada, en varias líneas si hace falta)."""
    maxw = maxw or W - 140
    lineas, cur = [], []
    for p in frase.split():
        prueba = " ".join(cur + [p])
        if d.textlength(prueba, font=f) > maxw and cur:
            lineas.append(cur); cur = [p]
        else:
            cur.append(p)
    lineas.append(cur)
    k = 0
    alto = f.getbbox("ÁHg")[3] + 14
    for i, ln in enumerate(lineas):
        total = d.textlength(" ".join(ln), font=f)
        x = (W - total) / 2
        for p in ln:
            a = ease((t - t0 - paso * k) / 0.18)
            if a > 0:
                d.text((x, y + i * alto + (1 - a) * 18), p, font=f, fill=color)
            x += d.textlength(p + " ", font=f)
            k += 1
    return y + len(lineas) * alto

def dolor(foto, interrupcion, frase, giro, dur=3.2, foco=(0.5, 0.4)):
    """Escena de dolor: foto en blanco y negro desenfocada, palabra de interrupción y la frase palabra a palabra.
    Al final, la frase 'giro' abre la pregunta que resuelve la siguiente escena."""
    base0 = encuadre(img(foto), foco, 1.15)
    gris = ImageOps.grayscale(base0).convert("RGB").filter(ImageFilter.GaussianBlur(6))
    def render(t):
        base = gris.copy().convert("RGBA")
        base = velo(base, 170, abajo=False)
        d = ImageDraw.Draw(base)
        s = back(t / 0.25)
        if s > 0.05:
            f = fuente(F_BLACK, int(118 * s))
            w = d.textlength(interrupcion, font=f)
            d.rounded_rectangle(((W - w) / 2 - 36, 300, (W + w) / 2 + 36, 300 + 150 * s), radius=18, fill=AMARILLO)
            d.text(((W - w) / 2, 312), interrupcion, font=f, fill=NEGRO)
        y = palabras(d, 560, frase, fuente(F_BLACK, 84), BLANCO, t, 0.3)
        if t > dur - 1.1:
            palabras(d, y + 60, giro, fuente(F_BLACK, 70), AMARILLO, t, dur - 1.1, 0.1)
        out = base.convert("RGB")
        dx, dy = temblor(t, 0.05, 14, 0.25)
        return ImageChops.offset(out, dx, dy) if (dx or dy) else out
    return render, dur

def solucion(foto, titulo, sub, dur=2.2, foco=(0.5, 0.4)):
    """La prenda aparece y el color vuelve (de gris a color)."""
    def render(t):
        col = encuadre(img(foto), foco, 1.1 - 0.06 * (t / dur))
        g = ImageOps.grayscale(col).convert("RGB")
        p = ease(t / 0.8)
        base = Image.blend(g, col, p).convert("RGBA")
        base = velo(base, 120)
        d = ImageDraw.Draw(base)
        if t > 0.3:
            e = back((t - 0.3) / 0.35)
            f = fuente(F_BLACK, int(110 * max(e, .05)))
            centrar(d, 1300, titulo, f, BLANCO)
        if t > 0.7:
            centrar(d, 1450, sub, fuente(F_MED, 52), BLANCO)
        return base.convert("RGB")
    return render, dur

def garantia(dur=1.8):
    def render(t):
        base = Image.new("RGB", (W, H), (246, 246, 246))
        d = ImageDraw.Draw(base)
        filas = [("Envío gratis", "a toda España"), ("30 días", "para devolverlo"), ("Guía de tallas", "en cada ficha")]
        for i, (a, b) in enumerate(filas):
            e = ease((t - 0.18 * i) / 0.3)
            if e <= 0:
                continue
            y = 560 + i * 280 + int((1 - e) * 40)
            d.ellipse((140, y + 10, 220, y + 90), fill=NEGRO)
            d.line([(160, y + 52), (175, y + 67), (202, y + 33)], fill=BLANCO, width=8)
            d.text((260, y), a, font=fuente(F_BLACK, 80), fill=NEGRO)
            d.text((262, y + 100), b, font=fuente(F_MED, 50), fill=(100, 100, 100))
        return base
    return render, dur

def oferta_final(vn, va, linea_cta, envio, dias, dur=3.2, foto=None):
    """Precio, urgencia real (quedan N días), llamada a la acción y petición de envío concreta."""
    def render(t):
        if foto:
            base = encuadre(img(foto), (0.5, 0.4), 1.05).convert("RGBA")
            base = velo(base, 200, abajo=False)
        else:
            base = Image.new("RGBA", (W, H), NEGRO + (255,))
        d = ImageDraw.Draw(base)
        a = back(t / 0.35)
        f = fuente(F_BLACK, int(170 * max(a, .05)))
        centrar(d, 330, precio(vn), f, BLANCO)
        if t > 0.3:
            f2 = fuente(F_MED, 56)
            s = "antes " + precio(va)
            tachado(d, (W - d.textlength(s, font=f2)) / 2, 540, s, f2, (190, 190, 190), 4)
        if t > 0.6:
            s = f"QUEDAN {dias} DÍAS DE BLACK FRIDAY"
            f3 = ajusta(d, s, F_BLACK, 60, W - 140)
            w = d.textlength(s, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 30, 680, (W + w) / 2 + 30, 790), radius=16, fill=ROJO)
            d.text(((W - w) / 2, 696), s, font=f3, fill=BLANCO)
        if t > 1.0:
            centrar(d, 880, linea_cta, ajusta(d, linea_cta, F_BOLD, 64, W - 120), BLANCO)
            s = "inesolmedo.com"
            f4 = fuente(F_BOLD, 60)
            w = d.textlength(s, font=f4)
            d.rounded_rectangle(((W - w) / 2 - 40, 990, (W + w) / 2 + 40, 1095), radius=52, fill=BLANCO)
            d.text(((W - w) / 2, 1004), s, font=f4, fill=NEGRO)
        if t > 1.7:
            y = palabras(d, 1260, envio, fuente(F_BLACK, 66), AMARILLO, t, 1.7, 0.08)
        return base.convert("RGB")
    return render, dur

# ---------- 17 · NAI: el dolor de la barriga ----------
def video_nai():
    esc = [dolor("nai-negro", "¡ESPERA!", "Ese vestido que te encanta… pero lo marca todo.",
                 "¿Y si la faja ya viniera dentro?", 3.4, (0.47, 0.42)),
           solucion("nai-negro", "NAI", "el vestido con faja integrada", 2.0, (0.47, 0.42)),
           ps_detalle((0.47, 0.33), 2.0, "Faja compresiva", "cosida dentro: no necesitas otra", "izq"),
           ps_detalle((0.5, 0.55), 2.0, "Drapeado cruzado", "que disimula el abdomen", "der"),
           garantia(),
           oferta_final(99.90, 167.90, "De la XS a la 4XL", "Envíaselo a tu amiga que dice «yo eso no me lo pongo»",
                        7, 3.4, "nai-rojo")]
    return unir(esc, whip)

# ---------- 18 · TOP 5: repetir vestido en las fotos ----------
def video_top():
    esc = [dolor("ivana", "¡PARA!", "¿Otra vez el mismo vestido en todas las fotos?",
                 "Por lo que cuesta uno, llévate dos.", 3.2),
           solucion("ivana", "TODOS AL -50 %", "a mitad de precio de verdad", 1.8),
           top_item("ivana", "Ivana", "Vestido largo de pedrería", 74.90, 149.90, 1, 1.9),
           top_item("marta-corto", "Marta", "Vestido corto con sobrefalda", 69.90, 139.90, 2, 1.9),
           top_item("lyra", "Lyra", "Vestido largo metalizado", 74.90, 149.90, 3, 1.9),
           top_item("cyra", "Cyra", "Vestido largo de chifón", 74.90, 149.90, 4, 1.9),
           garantia(1.6),
           oferta_final(74.90, 149.90, "Dos vestidos por 149,80 €", "Envíaselo a tu amiga que repite vestido en cada boda",
                        7, 3.4, "lyra")]
    return unir(esc, whip)

# ---------- 19 · LA CESTA: gastar mucho en un look de una noche ----------
def video_cesta():
    esc = [dolor("regina", "¡OJO!", "Gastarte más de 140 € en un look que vas a usar una sola noche.",
                 "¿Y si te llevas tres prendas por menos?", 3.4, (0.5, 0.35)),
           cesta_video(8.6),
           garantia(1.6),
           oferta_final(113.36, 141.70, "Corsé + top + abrigo: -20 %", "Envíaselo a tu amiga que dice que no tiene nada que ponerse",
                        7, 3.4, "azucena")]
    return unir(esc, flash)

VIDEOS5 = {"17-nai-dolor": video_nai, "18-top5-dolor": video_top, "19-cesta-dolor": video_cesta}

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(VIDEOS5)):
        montar(n, VIDEOS5[n]())
