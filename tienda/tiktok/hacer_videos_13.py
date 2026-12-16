"""44 · Ivana dorado (vídeo del proveedor) actualizado a la campaña de Nochevieja.
Mismo montaje que el 21 (hacer_videos_7.py), cambiando solo la oferta: el precio real de ahora (62,99 €), SIN precio
tachado, el 10 % extra con el código real NAVIDAD10 (hasta el 31/12) y el plazo real de entrega (5-8 días hábiles:
pedido antes del 17/12 para Nochevieja). Se generan dos versiones: con el plazo del 17/12 y sin fecha (desde el 18/12).
Uso: python3 hacer_videos_13.py <video_origen.mp4>"""
import sys
from PIL import Image, ImageDraw
import hacer_videos_7 as h7
from hacer_videos import fuente, ease, F_BOLD, F_MED, W, H
from hacer_videos_2 import F_BLACK, precio
rotulo, ROJO, TINTA = h7.rotulo, h7.ROJO, h7.TINTA
CON_FECHA = True

def capa_textos(t, total):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(c)
    L = h7.LOGO
    x0, y0 = (W - L.width) // 2 - 34, 1030
    d0.rounded_rectangle((x0, y0, x0 + L.width + 68, y0 + L.height + 32), radius=(L.height + 32) // 2, fill=(246, 241, 234, 235))
    c.alpha_composite(L, ((W - L.width) // 2, y0 + 16))
    Y = 1180
    blanco = (255, 255, 255)
    if t < 3.0:   # 1 · dolor
        a = 1.0 if t < 2.7 else 1 - (t - 2.7) / 0.3
        y = rotulo(c, Y, "¿Nochevieja y aún", fuente(F_BLACK, 70), blanco, TINTA, a)
        rotulo(c, y, "sin vestido?", fuente(F_BLACK, 70), blanco, TINTA, a, emo="😩")
    elif t < 6.2:  # 2 · la prenda como solución (datos de la ficha)
        a = ease((t - 3.0) / 0.35) if t < 5.9 else 1 - (t - 5.9) / 0.3
        y = rotulo(c, Y, "Pedrería que brilla", fuente(F_BLACK, 66), blanco, TINTA, a)
        y = rotulo(c, y, "toda la noche", fuente(F_BLACK, 66), blanco, TINTA, a, emo="✨")
        a2 = ease((t - 3.6) / 0.35) if t < 5.9 else a
        rotulo(c, y + 6, "Un hombro · drapeado que estiliza", fuente(F_MED, 38), TINTA, blanco, a2, pad=(24, 12))
    elif t < 9.4:  # 3 · oferta y urgencia reales
        a = ease((t - 6.2) / 0.3) if t < 9.1 else 1 - (t - 9.1) / 0.3
        k = (a if t >= 9.1 else 1)
        y = rotulo(c, Y - 40, "NOCHEVIEJA · 10 % EXTRA", fuente(F_BLACK, 52), ROJO, blanco, a, pad=(28, 14))
        y = rotulo(c, y + 4, precio(62.99), fuente(F_BLACK, 104), blanco, TINTA, ease((t - 6.45) / 0.3) * k, pad=(34, 10), radio=22)
        y = rotulo(c, y + 2, "con el código NAVIDAD10", fuente(F_BOLD, 40), blanco, TINTA, ease((t - 6.8) / 0.3) * k, pad=(24, 10))
        txt = "Pídelo antes del 17/12 para Nochevieja" if CON_FECHA else "Recíbelo en 5-8 días hábiles"
        rotulo(c, y + 2, txt, fuente(F_BOLD, 36), TINTA, blanco, ease((t - 7.2) / 0.3) * k, pad=(24, 12))
    else:          # 4 · garantía y llamada a la acción
        a = ease((t - 9.4) / 0.3)
        y = rotulo(c, Y - 20, "Envío gratis · 30 días para devolverlo", fuente(F_BOLD, 40), blanco, TINTA, a, pad=(26, 14))
        y = rotulo(c, y + 2, "Tallas XS a XXL", fuente(F_BOLD, 40), blanco, TINTA, ease((t - 9.6) / 0.3), pad=(26, 14))
        b = ease((t - 9.9) / 0.35)
        rotulo(c, y + 14, "Cómpralo en inesolmedo.com", fuente(F_BLACK, 50), ROJO, blanco, b, pad=(34, 18), radio=40, emo="👉")
    return c

if __name__ == "__main__":
    h7.capa_textos = capa_textos
    CON_FECHA = True
    h7.main(sys.argv[1], "44-ivana-nochevieja-9x16")
    CON_FECHA = False
    h7.main(sys.argv[1], "44-ivana-nochevieja-9x16-sin-fecha")
