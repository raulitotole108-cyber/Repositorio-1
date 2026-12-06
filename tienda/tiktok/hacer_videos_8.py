"""25 · ÚLTIMO DÍA de Black Friday (06/12/2026) para TikTok, Reels e Historias (9:16) + post 4:5 para el feed.
Urgencia REAL comprobada en Shopify: BLACK10 y los descuentos por cantidad (2 prendas -15 %, 3 -20 %, 4 -30 %)
terminan hoy 06/12 a las 23:59 (hora de España). Precios reales de la ficha: Ivana 74,90 (125,90), Pilar rojo 89,90
(150,90), Nai negro 99,90 (167,90). No se dice que los precios suban mañana (no está confirmado).
Gancho de DOLOR: dejarlo para mañana. Final que enlaza con el principio (bucle).
Uso: python3 hacer_videos_8.py"""
from PIL import Image, ImageDraw
from hacer_videos import W, H, ease, fuente, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED
from hacer_videos_2 import img, recorte, back, precio, tachado, unir, whip, F_BLACK
from hacer_videos_3 import centrar
from hacer_videos_4 import top_item
from hacer_videos_5 import dolor, garantia, palabras, AMARILLO

def cantidad(dur=3.0):
    """Los descuentos por cantidad que acaban hoy, fila a fila."""
    filas = [("2 prendas", "-15 %"), ("3 prendas", "-20 %"), ("4 prendas", "-30 %")]
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        centrar(d, 330, "Y en el carrito,", fuente(F_BOLD, 64), BLANCO)
        centrar(d, 420, "cuantas más, más barato:", fuente(F_BOLD, 64), BLANCO)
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
            centrar(d, 1360, "¿Solo una prenda? Código BLACK10: -10 %", fuente(F_BOLD, 50), AMARILLO)
        return base
    return render, dur

def final(dur=3.6):
    def render(t):
        base = recorte("ivana/i3", W, H, 1.05, (0.5, 0.4)).convert("RGBA")
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 175))
        base = Image.alpha_composite(base, capa)
        d = ImageDraw.Draw(base)
        s = back(t / 0.35)
        centrar(d, 420, "ACABA HOY", fuente(F_BLACK, int(170 * max(s, .05))), BLANCO)
        if t > 0.35:
            s2 = "A LAS 23:59"
            f2 = fuente(F_BLACK, 110)
            w = d.textlength(s2, font=f2)
            d.rounded_rectangle(((W - w) / 2 - 40, 640, (W + w) / 2 + 40, 790), radius=24, fill=ROJO)
            d.text(((W - w) / 2, 655), s2, font=f2, fill=BLANCO)
        if t > 0.8:
            s3 = "inesolmedo.com"
            f3 = fuente(F_BOLD, 66)
            w = d.textlength(s3, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 44, 900, (W + w) / 2 + 44, 1016), radius=58, fill=BLANCO)
            d.text(((W - w) / 2, 916), s3, font=f3, fill=NEGRO)
        if t > 1.3:
            palabras(d, 1200, "Envíaselo a tu amiga que siempre lo deja para mañana", fuente(F_BLACK, 66), AMARILLO, t, 1.3, 0.08)
        return base.convert("RGB")
    return render, dur

ESCENAS = [
    dolor("ivana/i3", "¡NO DESLICES!", "¿Ibas a dejar tu vestido de Navidad para mañana?",
          "Mañana ya no hay -30 %.", 3.2),
    top_item("ivana/i3", "Ivana", "Vestido largo de pedrería dorado", 74.90, 125.90, 1, 1.8),
    top_item("pilar-rojo", "Pilar", "Vestido largo bardot rojo", 89.90, 150.90, 2, 1.8),
    top_item("nai-negro", "Nai", "Vestido con faja integrada", 99.90, 167.90, 3, 1.8),
    cantidad(3.0),
    garantia(1.6),
    final(3.6),
]

# ---------- post 4:5 para el feed (1080x1350) ----------
def post_feed():
    PW, PH = 1080, 1350
    base = Image.new("RGB", (PW, PH), NEGRO)
    for k, (f, foco) in enumerate([("ivana/i3", (0.5, 0.35)), ("pilar-rojo", (0.5, 0.35)), ("nai-negro", (0.47, 0.35))]):
        base.paste(recorte(f, 352, 620, 1.0, foco), (6 + k * 358, 250))
    d = ImageDraw.Draw(base)
    def c(y, s, f, col):
        d.text(((PW - d.textlength(s, font=f)) / 2, y), s, font=f, fill=col)
    c(50, "ÚLTIMO DÍA", fuente(F_BLACK, 120), BLANCO)
    c(185, "Black Friday · acaba hoy a las 23:59", fuente(F_BOLD, 40), AMARILLO)
    for k, (n, vn, va) in enumerate([("IVANA", 74.90, 125.90), ("PILAR", 89.90, 150.90), ("NAI", 99.90, 167.90)]):
        x = 6 + k * 358
        d.rectangle((x, 800, x + 352, 870), fill=(20, 20, 20))
        f = fuente(F_BOLD, 30)
        s = f"{n}  {precio(vn)}"
        d.text((x + (352 - d.textlength(s, font=f)) / 2, 818), s, font=f, fill=BLANCO)
    filas = [("2 prendas", "-15 %"), ("3 prendas", "-20 %"), ("4 prendas", "-30 %")]
    for i, (a, b) in enumerate(filas):
        y = 905 + i * 100
        d.rounded_rectangle((120, y, PW - 120, y + 82), radius=20, fill=ROJO if i == 2 else (45, 45, 45))
        d.text((160, y + 16), a, font=fuente(F_BLACK, 46), fill=BLANCO)
        fb = fuente(F_BLACK, 50)
        d.text((PW - 160 - d.textlength(b, font=fb), y + 13), b, font=fb, fill=BLANCO)
    c(1215, "¿Una sola prenda? Código BLACK10: -10 %", fuente(F_BOLD, 36), AMARILLO)
    c(1270, "inesolmedo.com · Envío gratis · 30 días para devolverlo", fuente(F_MED, 32), (220, 220, 220))
    return base

if __name__ == "__main__":
    montar("25-ultimo-dia-bf", unir(ESCENAS, whip))
    from hacer_videos import SALIDA
    post_feed().save(SALIDA / "posts" / "post-ultimo-dia-bf-4x5.jpg", quality=93)
    print("post ok")
