"""33 y 34 · Navidad con URGENCIA REAL y productos que no habían salido en anuncios (07/12).
Urgencia verdadera (Shopify): los descuentos por cantidad (2 -15 %, 3 -20 %, 4 -30 %) y NAVIDAD10 terminan el 31/12
a las 23:59; después ya no se aplican. No se dice que suban los precios ni que se agote nada.
33 VESTIDOS LARGOS: Pilar burdeos con brillo 89,90 · Cornelia azul bebé 94,90 · Macarena efecto ante 89,90 ·
   Alejandra satén 89,90 · Adela cruzado 84,90
34 CORSÉS Y CORTOS: Nínive corsé de encaje 45,90 · Elvira corsé de polipiel 45,90 · Rebeca corsé de satén 45,90 ·
   Carlota vestido corto de satén 59,90 · Candela vestido corto con corsé 74,90
Uso: python3 hacer_videos_12.py [33 34 posts]"""
import sys
from PIL import Image, ImageDraw
from hacer_videos import W, H, ease, fuente, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, SALIDA
from hacer_videos_2 import back, unir, whip, F_BLACK
from hacer_videos_3 import centrar, ajusta
from hacer_videos_5 import dolor, garantia, AMARILLO
from hacer_videos_10 import prenda, post
from hacer_videos_11 import cantidad_nav, cierre

def reloj(dur=2.8):
    """La urgencia real: cuándo acaba y qué se pierde."""
    def render(t):
        base = Image.new("RGB", (W, H), ROJO)
        d = ImageDraw.Draw(base)
        s = back(t / 0.3)
        centrar(d, 420, "SE ACABA EL", fuente(F_BLACK, int(110 * max(s, .05))), BLANCO)
        centrar(d, 560, "31 DE DICIEMBRE", fuente(F_BLACK, int(130 * max(s, .05))), BLANCO)
        if t > 0.5:
            centrar(d, 760, "a las 23:59", fuente(F_BOLD, 70), BLANCO)
        if t > 1.0:
            a = ease((t - 1.0) / 0.4)
            pan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(pan).rounded_rectangle((90, 940, W - 90, 1240), radius=30, fill=(0, 0, 0, int(150 * a)))
            base = Image.alpha_composite(base.convert("RGBA"), pan).convert("RGB")
            d = ImageDraw.Draw(base)
            centrar(d, 980, "Después, adiós al", fuente(F_BOLD, 56), BLANCO)
            centrar(d, 1060, "-30 % del carrito", fuente(F_BLACK, 72), AMARILLO)
            centrar(d, 1160, "y al código NAVIDAD10", fuente(F_BOLD, 52), BLANCO)
        return base
    return render, dur

V33 = [
    dolor("pilar-burdeos", "¡OJO!", "La oferta de Navidad se acaba el 31… y tu vestido de Nochevieja sigue sin elegir.",
          "Estos son los que más brillan.", 3.4, (0.5, 0.4)),
    prenda("pilar-burdeos", "Pilar", "Bardot burdeos con brillo y abertura", 89.90, (0.5, 0.4)),
    prenda("cornelia-azul", "Cornelia", "Vestido largo con corsé, azul bebé", 94.90, (0.5, 0.4)),
    prenda("macarena", "Macarena", "Largo efecto ante, con cinturón", 89.90, (0.5, 0.45)),
    prenda("alejandra", "Alejandra", "Vestido largo de satén burdeos", 89.90, (0.5, 0.4)),
    prenda("adela", "Adela", "Vestido largo cruzado", 84.90, (0.5, 0.4)),
    cantidad_nav(2.8),
    reloj(2.8),
    garantia(1.4),
    cierre("pilar-burdeos", (0.5, 0.4), "No lo dejes para el día 31.", "Envíaselo a tu amiga que siempre lo deja para el último día"),
]
V34 = [
    dolor("ninive-encaje", "¡ESPERA!", "Cena, comida, Nochevieja… y otra vez el mismo top de siempre.",
          "Cinco piezas para todas las fiestas.", 3.4, (0.5, 0.35)),
    prenda("ninive-encaje", "Nínive", "Corsé de encaje burdeos", 45.90, (0.5, 0.35)),
    prenda("elvira", "Elvira", "Corsé drapeado de polipiel negro", 45.90, (0.5, 0.35)),
    prenda("rebeca", "Rebeca", "Corsé de satén", 45.90, (0.5, 0.35)),
    prenda("carlota", "Carlota", "Vestido corto de satén", 59.90, (0.5, 0.4)),
    prenda("candela", "Candela", "Vestido corto con corsé", 74.90, (0.5, 0.4)),
    cantidad_nav(2.8),
    reloj(2.8),
    garantia(1.4),
    cierre("ninive-encaje", (0.5, 0.35), "Llévate 4 y ahórrate el 30 %.", "Envíaselo a tu amiga con la que te repartes las fiestas"),
]

if __name__ == "__main__":
    q = sys.argv[1:] or ["33", "34", "posts"]
    if "33" in q: montar("33-urgencia-vestidos-largos", unir(V33, whip))
    if "34" in q: montar("34-urgencia-corses-y-cortos", unir(V34, whip))
    if "posts" in q:
        post("La oferta de Navidad acaba el 31", "Tu vestido de Nochevieja, antes de que se acabe",
             [("pilar-burdeos", "Pilar", "Bardot con brillo", 89.90, (0.5, 0.35)), ("cornelia-azul", "Cornelia", "Con corsé", 94.90, (0.5, 0.35)),
              ("macarena", "Macarena", "Efecto ante", 89.90, (0.5, 0.4)), ("alejandra", "Alejandra", "Satén burdeos", 89.90, (0.5, 0.35))],
             "Solo hasta el 31/12: 2 prendas -15 % · 4 prendas -30 %").save(SALIDA / "posts" / "post-urgencia-vestidos-largos-4x5.jpg", quality=93)
        post("Cinco piezas para todas las fiestas", "El -30 % por 4 prendas acaba el 31 de diciembre",
             [("ninive-encaje", "Nínive", "Corsé de encaje", 45.90, (0.5, 0.3)), ("elvira", "Elvira", "Corsé polipiel", 45.90, (0.5, 0.3)),
              ("rebeca", "Rebeca", "Corsé de satén", 45.90, (0.5, 0.3)), ("candela", "Candela", "Corto con corsé", 74.90, (0.5, 0.35))],
             "Solo hasta el 31/12 · después, sin -30 %").save(SALIDA / "posts" / "post-urgencia-corses-4x5.jpg", quality=93)
        print("posts ok")
