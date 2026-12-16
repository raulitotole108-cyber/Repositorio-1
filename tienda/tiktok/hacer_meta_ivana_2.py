"""45 · Ivana dorado para el feed de Meta (4:5) actualizado a la campaña de Nochevieja.
Mismo montaje que el 22 (hacer_meta_ivana.py): vídeo a la izquierda y texto en la columna crema. Solo cambia la oferta:
precio real 62,99 € SIN tachado, 10 % extra con el código real NAVIDAD10 y el plazo real (pedido antes del 17/12).
Uso: python3 hacer_meta_ivana_2.py <video_origen.mp4> <musica.wav>"""
import sys
from PIL import Image, ImageDraw
import hacer_meta_ivana as hm
from hacer_videos import fuente, ease, F_BOLD, F_MED
from hacer_videos_2 import F_BLACK, F_ITALIANA, F_CORM_IT, precio
CON_FECHA = True

def columna(t):
    W, H, PX0, PW = hm.W, hm.H, hm.PX0, hm.PW
    CREMA, TINTA, GRANATE, ROJO, GRIS = hm.CREMA, hm.TINTA, hm.GRANATE, hm.ROJO, hm.GRIS
    base = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(base)
    base.paste(hm.LOGO, (PX0 + 45, 48), hm.LOGO)
    d.line((PX0 + 60, 48 + hm.LOGO.height + 26, W - 60, 48 + hm.LOGO.height + 26), fill=(214, 204, 190), width=2)
    y = 175
    if t < 3.4:
        a = 1.0 if t < 3.1 else 1 - (t - 3.1) / 0.3
        y = hm.bloque(d, y + 20, "¿Nochevieja y aún sin vestido?", fuente(F_BLACK, 56), TINTA, a)
        hm.bloque(d, y + 24, "Este brilla toda la noche.", fuente(F_CORM_IT, 44), GRANATE, a)
    else:
        a = ease((t - 3.4) / 0.4)
        y = hm.bloque(d, y, "IVANA", fuente(F_ITALIANA, 84), TINTA, a)
        y = hm.bloque(d, y + 2, "vestido largo de pedrería dorado", fuente(F_CORM_IT, 38), GRANATE, a)
        y += 20
        for i, txt in enumerate(["Un solo hombro", "Cintura marcada", "Drapeado que estiliza"]):
            ai = ease((t - 3.8 - 0.25 * i) / 0.35)
            if ai > 0:
                col = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * ai) for k in range(3))
                f = fuente(F_MED, 34); w = d.textlength(txt, font=f); x = PX0 + (PW - w - 26) / 2
                d.ellipse((x, y + 15, x + 12, y + 27), fill=col)
                d.text((x + 26, y), txt, font=f, fill=tuple(int(CREMA[k] + (TINTA[k] - CREMA[k]) * ai) for k in range(3)))
            y += 50
    a = ease((t - 0.6) / 0.4)
    y = hm.pastilla(d, 640, "NOCHEVIEJA", fuente(F_BLACK, 34), ROJO, (255, 255, 255), a)
    y = hm.bloque(d, y + 14, precio(62.99), fuente(F_BLACK, 84), TINTA, a)
    y = hm.bloque(d, y + 6, "10 % extra con NAVIDAD10", fuente(F_BOLD, 30), GRANATE, ease((t - 0.9) / 0.4))
    hm.bloque(d, y + 8, "Pídelo antes del 17/12" if CON_FECHA else "Recíbelo en 5-8 días hábiles",
              fuente(F_BOLD, 30), TINTA, ease((t - 1.2) / 0.4))
    y = 1000
    for i, txt in enumerate(["Envío gratis", "30 días para devolverlo", "Tallas XS a XXL"]):
        hm.bloque(d, y + i * 46, txt, fuente(F_BOLD, 32), TINTA, ease((t - 6.0 - 0.2 * i) / 0.35))
    b = ease((t - 6.8) / 0.4)
    if b > 0:
        f = fuente(F_BLACK, 38); s = "COMPRAR AHORA"; w = d.textlength(s, font=f)
        fo = tuple(int(CREMA[k] + (GRANATE[k] - CREMA[k]) * b) for k in range(3))
        d.rounded_rectangle((PX0 + 30, 1166, W - 30, 1254), radius=43, fill=fo)
        d.text((PX0 + (PW - w) / 2, 1188), s, font=f, fill=tuple(int(fo[k] + (255 - fo[k]) * b) for k in range(3)))
        hm.bloque(d, 1268, "inesolmedo.com", fuente(F_MED, 28), GRIS, b)
    return base.crop((PX0, 0, W, H))

if __name__ == "__main__":
    hm.columna = columna
    CON_FECHA = True
    hm.main(sys.argv[1], sys.argv[2], "45-ivana-nochevieja-4x5")
    CON_FECHA = False
    hm.main(sys.argv[1], sys.argv[2], "45-ivana-nochevieja-4x5-sin-fecha")
