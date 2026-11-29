"""Tanda 4 de vídeos TikTok/Reels de Ines Olmedo, pensados para vender.
11 producto estrella (Nai)  ·  12 la cesta (descuento por cantidad)  ·  13 3 looks de Navidad (polaroids)  ·  14 burdeos
Uso: python3 hacer_videos_3.py [nombre ...]"""
import sys, math
from PIL import Image, ImageDraw, ImageFilter
from hacer_videos import (W, H, FPS, ease, encuadre, fuente, logo, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, velo)
from hacer_videos_2 import (img, recorte, easeinout, back, precio, tachado, centrado_espaciado, texto_espaciado,
                            unir, whip, flash, F_ITALIANA, F_CORM, F_CORM_IT, F_BLACK, F_LIGHT, CREMA, TINTA, ORO)

GRIS_TXT = (150, 150, 150)

def centrar(d, y, s, f, color):
    d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=color)

def ajusta(d, s, ruta, tam, maxw):
    while d.textlength(s, font=fuente(ruta, tam)) > maxw and tam > 10:
        tam -= 2
    return fuente(ruta, tam)

def mezcla(c1, c2, p):
    return tuple(int(c1[k] + (c2[k] - c1[k]) * p) for k in range(3))

# ======================= 11 · PRODUCTO ESTRELLA (Nai) =======================

def ps_gancho(dur=2.0):
    def render(t):
        base = encuadre(img("nai-negro"), (0.47, 0.42), 1.18 - 0.1 * (t / dur)).convert("RGBA")
        base = velo(base, 150)
        d = ImageDraw.Draw(base)
        for i, s in enumerate(["EL VESTIDO", "QUE TE HACE", "CINTURA"]):
            p = back((t - 0.12 * i) / 0.35)
            if p <= 0.03:
                continue
            f = fuente(F_BLACK, int(118 * p))
            col = ORO if i == 2 else BLANCO
            centrar(d, 470 + i * 140 + (118 - 118 * p) / 2, s, f, col)
        if t > 0.7:
            g = ease((t - 0.7) / 0.4)
            d.line([(W / 2 - 260 * g, 900), (W / 2 + 260 * g, 900)], fill=ORO, width=5)
        if t > 0.9:
            centrar(d, 940, "(y no, no es magia)", fuente(F_MED, 50), BLANCO)
        return base.convert("RGB")
    return render, dur

def ps_detalle(foco, zoom, titulo, sub, lado, dur=2.3):
    """Zoom al detalle + punto que late + línea que se dibuja hasta la etiqueta."""
    def render(t):
        z = zoom + 0.08 * ease(t / dur)
        base = encuadre(img("nai-negro"), foco, z).convert("RGBA")
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 60))
        base = Image.alpha_composite(base, sombra)
        d = ImageDraw.Draw(base)
        px, py = W // 2, 880
        # punto que late
        pul = 0.5 + 0.5 * math.sin(t * 7)
        r = 22 + 14 * pul
        d.ellipse((px - r, py - r, px + r, py + r), outline=(255, 255, 255, 160), width=4)
        d.ellipse((px - 14, py - 14, px + 14, py + 14), fill=ORO)
        # línea en codo hacia la etiqueta
        g = ease((t - 0.2) / 0.45)
        ex = 120 if lado == "izq" else W - 120
        ey = 1260
        mx = px + (ex - px) * min(1, g * 2)
        d.line([(px, py), (mx, py)], fill=BLANCO, width=4)
        if g > 0.5:
            my = py + (ey - py) * min(1, (g - 0.5) * 2)
            d.line([(ex, py), (ex, my)], fill=BLANCO, width=4)
        # etiqueta
        if t > 0.6:
            e = ease((t - 0.6) / 0.35)
            ft = ajusta(d, titulo.upper(), F_BLACK, 66, W - 160)
            fs = fuente(F_MED, 42)
            wt = max(d.textlength(titulo.upper(), font=ft), d.textlength(sub, font=fs))
            x0 = 80 if lado == "izq" else W - 80 - wt - 60
            y0 = ey + 10 + int((1 - e) * 40)
            d.rounded_rectangle((x0, y0, x0 + wt + 60, y0 + 190), radius=24, fill=(255, 255, 255, int(240 * e)))
            d.text((x0 + 30, y0 + 28), titulo.upper(), font=ft, fill=NEGRO)
            d.text((x0 + 30, y0 + 116), sub, font=fs, fill=(90, 90, 90))
        return base.convert("RGB")
    return render, dur

def ps_colores(dur=2.4):
    cols = [("nai-negro", "Negro"), ("nai-rojo", "Rojo"), ("nai-oliva", "Verde oliva")]
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        centrar(d, 260, "EN 3 COLORES", fuente(F_BLACK, 96), BLANCO)
        tw, th = 320, 900
        for i, (f, n) in enumerate(cols):
            p = back((t - 0.15 * i) / 0.45)
            if p <= 0:
                continue
            x = 40 + i * (tw + 20)
            y = 470 + int((1 - p) * 500)
            base.paste(recorte(f, tw, th, 1.05, (0.47, 0.45)), (x, y))
            d.text((x + 10, y + th + 24), n.upper(), font=fuente(F_BOLD, 40), fill=BLANCO)
        return base
    return render, dur

def ps_cierre(dur=2.6):
    def render(t):
        base = encuadre(img("nai-rojo"), (0.47, 0.4), 1.05).convert("RGBA")
        base = velo(base, 170)
        d = ImageDraw.Draw(base)
        a = ease(t / 0.4)
        centrar(d, 420 + (1 - a) * 30, "NAI", fuente(F_ITALIANA, 220), BLANCO)
        if t > 0.3:
            centrar(d, 700, "Vestido largo con corsé y faja", fuente(F_MED, 50), BLANCO)
        if t > 0.5:
            centrar(d, 790, "De la XS a la 4XL", fuente(F_BOLD, 56), ORO)
        if t > 0.8:
            b = back((t - 0.8) / 0.35)
            f = fuente(F_BLACK, int(140 * max(b, .05)))
            centrar(d, 920, "99,90 €", f, BLANCO)
        if t > 1.1:
            f2 = fuente(F_MED, 48)
            s = "antes 167,90 €"
            tachado(d, (W - d.textlength(s, font=f2)) / 2, 1090, s, f2, (210, 210, 210), 4)
        if t > 1.3:
            s = "inesolmedo.com"
            f3 = fuente(F_BOLD, 60)
            w = d.textlength(s, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 40, 1200, (W + w) / 2 + 40, 1305), radius=52, fill=BLANCO)
            d.text(((W - w) / 2, 1215), s, font=f3, fill=NEGRO)
        return base.convert("RGB")
    return render, dur

def video_estrella():
    esc = [ps_gancho(),
           ps_detalle((0.47, 0.33), 2.0, "Faja compresiva", "integrada: no necesitas otra", "izq"),
           ps_detalle((0.47, 0.27), 2.4, "Corsé de lentejuelas", "y micro cuentas", "der"),
           ps_detalle((0.5, 0.55), 2.0, "Drapeado cruzado", "que disimula el abdomen", "izq"),
           ps_detalle((0.52, 0.72), 1.8, "Abertura lateral", "para caminar y lucir pierna", "der"),
           ps_colores(), ps_cierre()]
    return unir(esc, whip)

# ======================= 12 · LA CESTA =======================

CESTA = [("azucena", "Azucena", "Corsé de satén duquesa", 45.90),
         ("aurora-ciruela", "Aurora", "Top de satén espalda abierta", 40.90),
         ("regina", "Regina", "Abrigo largo clásico", 54.90)]

def cesta_video(dur=8.6):
    llegadas = [0.9, 2.6, 4.5]   # cuándo entra cada prenda
    def render(t):
        base = Image.new("RGB", (W, H), (246, 246, 246))
        d = ImageDraw.Draw(base)
        # gancho arriba
        f = fuente(F_BLACK, 76)
        centrar(d, 200, "3 PRENDAS,", f, NEGRO)
        centrar(d, 290, "¿CUÁNTO PAGO?", f, ROJO)
        # tarjeta de la cesta
        d.rounded_rectangle((60, 430, W - 60, 1780), radius=40, fill=BLANCO)
        d.text((110, 470), "Tu cesta", font=fuente(F_BLACK, 60), fill=NEGRO)
        n = sum(1 for x in llegadas if t >= x)
        # icono de bolsa con contador que rebota
        bx, by = W - 190, 470
        d.rounded_rectangle((bx, by + 14, bx + 70, by + 84), radius=10, outline=NEGRO, width=5)
        d.arc((bx + 16, by - 6, bx + 54, by + 34), 180, 360, fill=NEGRO, width=5)
        if n:
            b = back((t - llegadas[n - 1]) / 0.3)
            r = int(26 * max(b, 0.3))
            d.ellipse((bx + 52 - r, by + 4 - r, bx + 52 + r, by + 4 + r), fill=ROJO)
            fb = fuente(F_BOLD, 34)
            d.text((bx + 52 - d.textlength(str(n), font=fb) / 2, by - 16), str(n), font=fb, fill=BLANCO)
        # filas
        sub = 0.0
        for i, (foto, nom, tipo, pv) in enumerate(CESTA):
            if t < llegadas[i]:
                continue
            e = ease((t - llegadas[i]) / 0.4)
            y = 590 + i * 260
            x = 100 + int((1 - e) * 700)
            base.paste(recorte(foto, 170, 230, 1.1, (0.5, 0.35)), (x, y))
            d.text((x + 200, y + 30), nom.upper(), font=fuente(F_BOLD, 46), fill=NEGRO)
            d.text((x + 200, y + 92), tipo, font=fuente(F_MED, 34), fill=(110, 110, 110))
            d.text((x + 200, y + 150), precio(pv), font=fuente(F_BOLD, 44), fill=NEGRO)
            sub += pv
        # descuento por cantidad
        pct = 0.20 if n >= 3 else 0.15 if n == 2 else 0
        if pct and t < (llegadas[1] if n == 2 else llegadas[2]) + 0.3:
            pct = 0   # el nuevo descuento entra a la vez que su línea
        y0 = 1400
        d.line([(110, y0 - 20), (W - 110, y0 - 20)], fill=(225, 225, 225), width=3)
        d.text((110, y0), "Subtotal", font=fuente(F_MED, 44), fill=(90, 90, 90))
        fs = fuente(F_MED, 44)
        d.text((W - 110 - d.textlength(precio(sub), font=fs), y0), precio(sub), font=fs, fill=(90, 90, 90))
        if pct:
            npr = 2 if pct == 0.15 else 3
            a = ease((t - llegadas[npr - 1] - 0.3) / 0.3) if npr == n else 1.0
            if a > 0:
                lab = f"{npr} prendas  -{int(pct * 100)} %"
                d.text((110, y0 + 70), lab, font=fuente(F_BOLD, 44), fill=ROJO)
                ah = "-" + precio(sub * pct)
                d.text((W - 110 - d.textlength(ah, font=fs), y0 + 70), ah, font=fuente(F_BOLD, 44), fill=ROJO)
        total = sub * (1 - pct)
        d.text((110, y0 + 160), "Total", font=fuente(F_BLACK, 64), fill=NEGRO)
        ft = fuente(F_BLACK, 72)
        d.text((W - 110 - d.textlength(precio(total), font=ft), y0 + 150), precio(total), font=ft, fill=NEGRO)
        d.text((110, y0 + 255), "Envío gratis a toda España", font=fuente(F_MED, 38), fill=(40, 140, 80))
        # sello final de ahorro
        if t > 6.0:
            s = back((t - 6.0) / 0.4)
            ah = sub * pct
            txt = f"AHORRAS {precio(ah)}"
            fz = fuente(F_BLACK, max(8, int(64 * s)))
            w = d.textlength(txt, font=fz)
            d.rounded_rectangle(((W - w) / 2 - 40, 1820, (W + w) / 2 + 40, 1820 + 64 * s + 40), radius=20, fill=ROJO)
            d.text(((W - w) / 2, 1834), txt, font=fz, fill=BLANCO)
        return base
    return render, dur

def cesta_cierre(dur=2.2):
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        a = back(t / 0.35)
        centrar(d, 560, "Cuantas más,", fuente(F_BLACK, int(100 * max(a, .05))), BLANCO)
        if t > 0.2:
            b = back((t - 0.2) / 0.35)
            centrar(d, 690, "más barato", fuente(F_BLACK, int(100 * max(b, .05))), ROJO)
        filas = ["2 prendas  -15 %", "3 prendas  -20 %", "4 prendas  -30 %"]
        for i, s in enumerate(filas):
            if t > 0.5 + 0.15 * i:
                centrar(d, 900 + i * 90, s, fuente(F_BOLD, 60), BLANCO)
        if t > 1.1:
            centrar(d, 1210, "Hasta el 6 de diciembre · inesolmedo.com", fuente(F_MED, 40), (200, 200, 200))
        return base
    return render, dur

def video_cesta():
    return unir([cesta_video(), cesta_cierre()], flash)

# ======================= 13 · 3 LOOKS DE NAVIDAD (polaroids) =======================

VERDE = (24, 48, 38)
LOOKS = [("macarena", "24 · Nochebuena", "Macarena", "Vestido largo efecto ante", "89,90 €", -6, (0.5, 0.4)),
         ("paula-conjunto", "25 · Comida de Navidad", "Paula", "Conjunto de punto", "74,90 €", 5, (0.5, 0.4)),
         ("dafne-oro", "31 · Nochevieja", "Dafne", "Vestido largo de pedrería", "84,90 €", -3, (0.5, 0.4))]

def polaroid(foto, nombre, rot, foco):
    pw, ph = 700, 860
    card = Image.new("RGBA", (pw, ph), (250, 248, 243, 255))
    card.paste(recorte(foto, 640, 700, 1.05, foco), (30, 30))
    cd = ImageDraw.Draw(card)
    f = fuente(F_CORM_IT, 70)
    cd.text(((pw - cd.textlength(nombre, font=f)) / 2, 750), nombre, font=f, fill=TINTA)
    # sombra
    sh = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((40, 50, pw + 40, ph + 50), fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sh.paste(card, (40, 40), card)
    return sh.rotate(rot, resample=Image.BICUBIC, expand=True)

_pol = {}
def pol(i):
    if i not in _pol:
        f, _, n, _, _, r, fo = LOOKS[i]
        _pol[i] = polaroid(f, n, r, fo)
    return _pol[i]

def fondo_mesa():
    base = Image.new("RGB", (W, H), VERDE)
    d = ImageDraw.Draw(base)
    for i in range(40):   # pequeños destellos dorados fijos
        x = (i * 397) % W; y = (i * 811) % H
        d.ellipse((x, y, x + 5, y + 5), fill=(120, 110, 70))
    return base

def pl_escena(k, dur=2.4, gancho=False, caer=True):
    def render(t):
        base = fondo_mesa()
        # polaroids anteriores ya en la mesa
        for j in range(k):
            p = pol(j)
            base.paste(p, ((W - p.width) // 2 + (j - 1) * 40, 640 - j * 10), p)
        # la nueva cae desde arriba con giro
        p = pol(k)
        a = back(t / 0.55, 1.2) if caer else 1.0
        y = int(-1400 + (640 - k * 10 + 1400) * a)
        rot = (1 - min(1, a)) * 25
        pp = p.rotate(rot, resample=Image.BICUBIC, expand=False) if rot > 0.5 else p
        base.paste(pp, ((W - p.width) // 2 + (k - 1) * 40, y), pp)
        d = ImageDraw.Draw(base)
        if gancho:
            centrar(d, 200, "3 LOOKS", fuente(F_BLACK, 130), BLANCO)
            centrar(d, 350, "para estas Navidades", fuente(F_CORM_IT, 76), ORO)
        else:
            _, cuando, n, tipo, pv, _, _ = LOOKS[k]
            e = ease((t - 0.4) / 0.4)
            if e > 0:
                centrar(d, 230 + (1 - e) * 20, cuando.upper(), fuente(F_BLACK, 74), BLANCO)
                centrar(d, 340, tipo, fuente(F_CORM_IT, 64), ORO)
            if t > 0.8:
                fp = fuente(F_BLACK, 80)
                w = d.textlength(pv, font=fp)
                d.rounded_rectangle(((W - w) / 2 - 40, 1620, (W + w) / 2 + 40, 1730), radius=55, fill=BLANCO)
                d.text(((W - w) / 2, 1628), pv, font=fp, fill=VERDE)
        return base
    return render, dur

def pl_cierre(dur=2.6):
    def render(t):
        base = fondo_mesa()
        e = easeinout(t / 0.6)
        for j in range(3):
            p = pol(j).resize((int(pol(j).width * 0.62), int(pol(j).height * 0.62)))
            x0 = (W - p.width) // 2 + (j - 1) * 40
            x1 = (W - p.width) // 2 + (j - 1) * 330
            y = 520 + abs(j - 1) * 40
            base.paste(p, (int(x0 + (x1 - x0) * e), y), p)
        d = ImageDraw.Draw(base)
        if t > 0.5:
            centrar(d, 220, "¿Cuál es tu plan?", fuente(F_CORM_IT, 100), BLANCO)
        if t > 0.8:
            centrar(d, 1340, "Envíaselo a tu prima", fuente(F_BOLD, 58), BLANCO)
            centrar(d, 1420, "la de las cenas familiares", fuente(F_BOLD, 58), BLANCO)
        if t > 1.1:
            centrar(d, 1560, "inesolmedo.com", fuente(F_MED, 50), ORO)
        return base
    return render, dur

def video_navidad():
    return [pl_escena(0, 2.2, gancho=True), pl_escena(0, 2.3, caer=False), pl_escena(1, 2.5), pl_escena(2, 2.5), pl_cierre()]

# ======================= 14 · BURDEOS =======================

BURDEOS, BURDEOS_OSC = (110, 22, 42), (70, 12, 26)
VINOS = [("alejandra", "Alejandra", "Vestido largo de satén", "89,90 €"),
         ("pilar-burdeos", "Pilar", "Vestido bardot con brillo", "89,90 €"),
         ("ninive-encaje", "Nínive", "Corsé de encaje", "45,90 €"),
         ("rosa", "Rosa", "Corsé de polipiel", "45,90 €"),
         ("rebeca", "Rebeca", "Corsé de satén", "45,90 €")]

def circulo(r1, d1, r2, dur=0.4):
    """La escena siguiente aparece en un círculo que crece desde el centro."""
    a = r1(d1 - 1 / FPS); b = r2(0)
    rmax = math.hypot(W, H) / 2
    def render(t):
        p = easeinout(t / dur)
        m = Image.new("L", (W, H), 0)
        r = rmax * p
        ImageDraw.Draw(m).ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=255)
        return Image.composite(b, a, m)
    return render, dur

def bu_gancho(dur=2.2):
    def render(t):
        base = Image.new("RGB", (W, H), BURDEOS_OSC)
        d = ImageDraw.Draw(base)
        centrar(d, 640, "El color de este invierno:", fuente(F_CORM_IT, 74), (240, 210, 215))
        if t > 0.3:
            p = ease((t - 0.3) / 0.7)
            track = int(60 - 50 * p)
            f = fuente(F_BLACK, 150)
            s = "BURDEOS"
            col = mezcla(BURDEOS_OSC, BLANCO, min(1, p * 1.4))
            centrado_espaciado(d, 780, s, f, col, track)
        if t > 1.2:
            centrar(d, 1040, "y 5 formas de llevarlo", fuente(F_MED, 54), (240, 210, 215))
        return base
    return render, dur

def bu_prenda(foto, n, tipo, pv, i, dur=1.8):
    def render(t):
        base = Image.new("RGB", (W, H), BURDEOS)
        # foto en arco
        fw, fh = 820, 1220
        ph = recorte(foto, fw, fh, 1.08 - 0.06 * (t / dur), (0.5, 0.4))
        m = Image.new("L", (fw, fh), 0)
        md = ImageDraw.Draw(m)
        md.rectangle((0, fw // 2, fw, fh), fill=255)
        md.ellipse((0, 0, fw, fw), fill=255)
        base.paste(ph, ((W - fw) // 2, 200), m)
        d = ImageDraw.Draw(base)
        d.text((80, 150), f"0{i}", font=fuente(F_ITALIANA, 120), fill=(240, 200, 210))
        e = ease((t - 0.2) / 0.4)
        if e > 0:
            centrar(d, 1460 + (1 - e) * 30, n.upper(), fuente(F_BLACK, 96), BLANCO)
            centrar(d, 1580, tipo, fuente(F_CORM_IT, 62), (240, 210, 215))
        if t > 0.5:
            fp = fuente(F_BOLD, 60)
            w = d.textlength(pv, font=fp)
            d.rounded_rectangle(((W - w) / 2 - 36, 1680, (W + w) / 2 + 36, 1780), radius=50, fill=BLANCO)
            d.text(((W - w) / 2, 1692), pv, font=fp, fill=BURDEOS)
        return base
    return render, dur

def bu_cierre(dur=2.4):
    def render(t):
        base = Image.new("RGB", (W, H), BURDEOS_OSC)
        d = ImageDraw.Draw(base)
        for k in range(5):
            p = back((t - 0.08 * k) / 0.4)
            if p <= 0.05:
                continue
            tw, th = 190, 300
            x = 45 + k * (tw + 12)
            y = 520 + int((1 - p) * 200)
            base.paste(recorte(VINOS[k][0], tw, th, 1.08, (0.5, 0.35)), (x, y))
        if t > 0.5:
            centrar(d, 300, "¿Cuál te pones?", fuente(F_BLACK, 90), BLANCO)
        if t > 0.8:
            centrar(d, 920, "Del 01 al 05, en comentarios", fuente(F_MED, 52), (240, 210, 215))
            centrar(d, 1010, "inesolmedo.com", fuente(F_BOLD, 60), BLANCO)
        return base
    return render, dur

def video_burdeos():
    esc = [bu_gancho()] + [bu_prenda(f, n, tp, pv, i + 1) for i, (f, n, tp, pv) in enumerate(VINOS)] + [bu_cierre()]
    return unir(esc, circulo)

VIDEOS3 = {"11-vestido-estrella-nai": video_estrella, "12-la-cesta": video_cesta,
           "13-looks-navidad": video_navidad, "14-burdeos": video_burdeos}

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(VIDEOS3)):
        montar(n, VIDEOS3[n]())
