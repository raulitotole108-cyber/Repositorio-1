"""Tanda Black Friday (datos comprobados en la tienda el 29/11/2026; las ofertas acaban el 6/12 a las 23:59).
15 top 5 al -50 %  ·  16 código BLACK10 (rasca y gana)  ·  bf-cuenta-atras-DD-MM (un vídeo por día)
Uso: python3 hacer_videos_4.py [nombre ...]"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from hacer_videos import (W, H, FPS, ease, encuadre, fuente, logo, montar, NEGRO, BLANCO, ROJO, F_BOLD, F_MED, velo)
from hacer_videos_2 import (img, recorte, easeinout, back, precio, tachado, unir, whip, flash, F_BLACK, F_LIGHT, ORO)
from hacer_videos_3 import centrar, ajusta

GRIS_OSC = (34, 34, 36)

def temblor(t, t0, fuerza=18, dur=0.3):
    """Desplazamiento de 'golpe' que se amortigua."""
    x = t - t0
    if x < 0 or x > dur:
        return 0, 0
    k = (1 - x / dur) * fuerza
    return int(math.sin(x * 90) * k), int(math.cos(x * 70) * k * 0.6)

def rgb_split(im, px):
    """Efecto glitch: separa los canales rojo y azul."""
    if px < 1:
        return im
    r, g, b = im.split()
    r = ImageChops.offset(r, px, 0); b = ImageChops.offset(b, -px, 0)
    return Image.merge("RGB", (r, g, b))

def sello(base, x, y, texto, s, rot=-12, r0=130, color=ROJO):
    r = int(r0 * s)
    if r < 5:
        return
    lado = r0 * 2 + 40
    st = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    c = lado // 2
    sd.ellipse((c - r, c - r, c + r, c + r), fill=color)
    sd.ellipse((c - r + 10, c - r + 10, c + r - 10, c + r - 10), outline=BLANCO, width=3)
    fs = fuente(F_BLACK, max(8, int(r0 * 0.56 * s)))
    sd.text((c - sd.textlength(texto, font=fs) / 2, c - r0 * 0.36 * s), texto, font=fs, fill=BLANCO)
    st = st.rotate(rot, resample=Image.BICUBIC)
    base.paste(st, (int(x - lado / 2), int(y - lado / 2)), st)

# ======================= 15 · TOP 5 AL -50 % =======================

TOP = [("cyra", "Cyra", "Vestido largo de chifón", 74.90, 149.90),
       ("lyra", "Lyra", "Vestido largo metalizado", 74.90, 149.90),
       ("marta-largo", "Marta", "Vestido largo con sobrefalda", 74.90, 149.90),
       ("marta-corto", "Marta", "Vestido corto con sobrefalda", 69.90, 139.90),
       ("ivana", "Ivana", "Vestido largo de pedrería", 74.90, 149.90)]

def top_gancho(dur=1.8):
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        s = back(t / 0.3)
        f = fuente(F_BLACK, int(300 * max(s, .05)))
        centrar(d, 520, "TOP 5", f, BLANCO)
        if t > 0.35:
            b = back((t - 0.35) / 0.3)
            f2 = fuente(F_BLACK, int(120 * max(b, .05)))
            txt = "AL -50 %"
            w = d.textlength(txt, font=f2)
            d.rounded_rectangle(((W - w) / 2 - 40, 880, (W + w) / 2 + 40, 880 + 150 * b), radius=20, fill=ROJO)
            d.text(((W - w) / 2, 892), txt, font=f2, fill=BLANCO)
        if t > 0.8:
            centrar(d, 1110, "los chollos de nuestro Black Friday", fuente(F_MED, 50), (210, 210, 210))
        glitch = 14 * max(0, 1 - t / 0.35) + (10 if 1.2 < t < 1.28 else 0)
        dx, dy = temblor(t, 0.35, 16)
        if dx or dy:
            base = ImageChops.offset(base, dx, dy)
        return rgb_split(base, int(glitch))
    return render, dur

def top_item(foto, nombre, tipo, vn, va, rank, dur=2.3):
    pct = round((1 - vn / va) * 100)
    def render(t):
        base = encuadre(img(foto), (0.5, 0.4), 1.12 - 0.08 * (t / dur)).convert("RGBA")
        base = velo(base, 130)
        d = ImageDraw.Draw(base)
        # número del ranking que cae con golpe
        s = ease(t / 0.22)
        tam = int(420 - 220 * s)
        f = fuente(F_BLACK, tam)
        txt = f"#{rank}"
        d.text((70, 170 + (1 - s) * -60), txt, font=f, fill=BLANCO)
        sello(base, W - 200, 330, f"-{pct}%", back((t - 0.3) / 0.35), rot=-14)
        if t > 0.45:
            e = ease((t - 0.45) / 0.35)
            y = 1360 + int((1 - e) * 60)
            pan = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(pan).rounded_rectangle((40, y - 30, W - 40, y + 330), radius=34, fill=(10, 10, 10, int(200 * e)))
            base = Image.alpha_composite(base, pan)
            d = ImageDraw.Draw(base)
            d.text((80, y), nombre.upper(), font=fuente(F_BLACK, 110), fill=BLANCO)
            d.text((84, y + 130), tipo, font=fuente(F_MED, 46), fill=(225, 225, 225))
            fp = fuente(F_BLACK, 92)
            d.text((80, y + 200), precio(vn), font=fp, fill=(255, 80, 90))
            x = 80 + d.textlength(precio(vn), font=fp) + 30
            tachado(d, x, y + 228, precio(va), fuente(F_MED, 52), (200, 200, 200), 4)
        out = base.convert("RGB")
        dx, dy = temblor(t, 0.18, 22, 0.28)
        return ImageChops.offset(out, dx, dy) if (dx or dy) else out
    return render, dur

def top_cierre(dur=2.2):
    def render(t):
        base = Image.new("RGB", (W, H), ROJO)
        d = ImageDraw.Draw(base)
        s = back(t / 0.3)
        centrar(d, 560, "TODOS", fuente(F_BLACK, int(170 * max(s, .05))), BLANCO)
        centrar(d, 740, "AL -50 %", fuente(F_BLACK, int(170 * max(s, .05))), BLANCO)
        if t > 0.5:
            centrar(d, 980, "Solo hasta el 6 de diciembre", fuente(F_BOLD, 58), BLANCO)
        if t > 0.8:
            s2 = "inesolmedo.com"
            f3 = fuente(F_BOLD, 64)
            w = d.textlength(s2, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 40, 1100, (W + w) / 2 + 40, 1210), radius=55, fill=BLANCO)
            d.text(((W - w) / 2, 1116), s2, font=f3, fill=ROJO)
        return base
    return render, dur

def video_top5():
    esc = [top_gancho()] + [top_item(f, n, tp, vn, va, 5 - i) for i, (f, n, tp, vn, va) in enumerate(TOP)] + [top_cierre()]
    return unir(esc, whip)

# ======================= 16 · CÓDIGO BLACK10 (rasca y gana) =======================

def capa_plata(w, h):
    rng = np.random.default_rng(7)
    y = np.linspace(0, 1, h)[:, None]
    x = np.linspace(0, 1, w)[None, :]
    g = 170 + 50 * np.sin((x * 3 + y * 2) * math.pi) + rng.normal(0, 10, (h, w))
    g = np.clip(g, 0, 255).astype(np.uint8)
    im = Image.fromarray(np.stack([g, g, np.clip(g + 6, 0, 255).astype(np.uint8)], -1))
    d = ImageDraw.Draw(im)
    f = fuente(F_BLACK, 70)
    s = "RASCA AQUÍ"
    d.text(((w - d.textlength(s, font=f)) / 2, h / 2 - 45), s, font=f, fill=(120, 120, 125))
    return im

CW, CH = 860, 400
PLATA = capa_plata(CW, CH)
# recorrido del "dedo" en zigzag por la tarjeta
RECORRIDO = []
for i in range(9):
    y = 50 + i * 40
    xs = (40, CW - 40) if i % 2 == 0 else (CW - 40, 40)
    for k in range(20):
        RECORRIDO.append((xs[0] + (xs[1] - xs[0]) * k / 19, y))

def tarjeta(t, t0=0.6, t1=2.4):
    card = Image.new("RGB", (CW, CH), BLANCO)
    d = ImageDraw.Draw(card)
    d.rectangle((8, 8, CW - 9, CH - 9), outline=ROJO, width=6)
    f = fuente(F_BLACK, 170)
    d.text(((CW - d.textlength("BLACK10", font=f)) / 2, 90), "BLACK10", font=f, fill=NEGRO)
    p = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
    n = int(len(RECORRIDO) * p)
    mask = Image.new("L", (CW, CH), 255)
    md = ImageDraw.Draw(mask)
    for (x, y) in RECORRIDO[:n]:
        md.ellipse((x - 62, y - 62, x + 62, y + 62), fill=0)
    if p >= 1:
        mask = Image.new("L", (CW, CH), 0)
    card.paste(PLATA, (0, 0), mask)
    return card, (RECORRIDO[n - 1] if 0 < n < len(RECORRIDO) else None)

def codigo_video(dur=8.5):
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        s = back(t / 0.3)
        centrar(d, 260, "TU CÓDIGO", fuente(F_BLACK, int(120 * max(s, .05))), BLANCO)
        centrar(d, 400, "DE BLACK FRIDAY", fuente(F_BLACK, int(84 * max(s, .05))), ROJO)
        card, dedo = tarjeta(t)
        pul = 1.0
        if t > 2.4:
            pul = 1 + 0.04 * math.sin((t - 2.4) * 8) * max(0, 1 - (t - 2.4) / 1.2)
        cw, ch = int(CW * pul), int(CH * pul)
        c2 = card.resize((cw, ch))
        base.paste(c2, ((W - cw) // 2, 600 + (CH - ch) // 2))
        if dedo:
            x, y = (W - CW) // 2 + dedo[0], 600 + dedo[1]
            d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(255, 255, 255), outline=(200, 200, 200), width=4)
        if t > 2.6:
            e = ease((t - 2.6) / 0.4)
            centrar(d, 1080 + (1 - e) * 30, "-10 % EXTRA", fuente(F_BLACK, 120), BLANCO)
            centrar(d, 1230, "sobre precios ya rebajados", fuente(F_MED, 50), (210, 210, 210))
        if t > 3.8:
            d.rounded_rectangle((90, 1340, W - 90, 1560), radius=30, fill=GRIS_OSC)
            d.text((140, 1370), "Ej.: vestido Ainara", font=fuente(F_MED, 44), fill=(200, 200, 200))
            fp = fuente(F_BLACK, 80)
            p = easeinout((t - 4.0) / 0.8)
            v = 74.90 + (74.90 * 0.9 - 74.90) * p
            d.text((140, 1440), precio(v), font=fp, fill=(255, 80, 90) if p >= 1 else BLANCO)
            tachado(d, 160 + d.textlength(precio(v), font=fp) + 20, 1462, "149,90 €", fuente(F_MED, 46), (150, 150, 150), 4)
        if t > 5.4:
            fr = fuente(F_BOLD, 44)
            d.text((110, 1610), "1 prenda: usa BLACK10", font=fr, fill=BLANCO)
            d.text((110, 1675), "2 o más: hasta -30 % automático", font=fr, fill=BLANCO)
            d.text((110, 1740), "(no se acumulan) · hasta el 6/12", font=fuente(F_MED, 38), fill=(170, 170, 170))
        return base
    return render, dur

def codigo_cierre(dur=1.8):
    def render(t):
        base = Image.new("RGB", (W, H), ROJO)
        d = ImageDraw.Draw(base)
        s = back(t / 0.3)
        centrar(d, 640, "BLACK10", fuente(F_BLACK, int(200 * max(s, .05))), BLANCO)
        if t > 0.4:
            centrar(d, 900, "Guárdalo y úsalo en", fuente(F_BOLD, 60), BLANCO)
            centrar(d, 990, "inesolmedo.com", fuente(F_BLACK, 80), BLANCO)
        return base
    return render, dur

def video_codigo():
    return unir([codigo_video(), codigo_cierre()], flash)

# ======================= CUENTA ATRÁS DIARIA =======================

DIAS = [("29-11", 8, "nai-negro", "Nai", "Vestido con corsé y faja", 99.90, 167.90),
        ("30-11", 7, "ainara", "Ainara", "Vestido largo de crepé y chifón", 74.90, 149.90),
        ("01-12", 6, "isabela", "Isabela", "Vestido largo de pedrería", 89.90, 150.90),
        ("02-12", 5, "violeta", "Violeta", "Abrigo de pelo sintético", 120.90, 202.90),
        ("03-12", 4, "pilar-rojo", "Pilar", "Vestido largo bardot", 89.90, 150.90),
        ("04-12", 3, "dafne-oro", "Dafne", "Vestido largo de pedrería", 84.90, 142.90),
        ("05-12", 2, "ivana-esmeralda", "Ivana", "Vestido largo de pedrería", 74.90, 125.90),
        ("06-12", 0, "soraya", "Soraya", "Conjunto de satén leopardo", 85.90, 162.80)]

def panel(d, x, y, w, h, txt, f):
    d.rounded_rectangle((x, y, x + w, y + h), radius=26, fill=GRIS_OSC)
    tw = d.textlength(txt, font=f)
    bb = f.getbbox(txt)
    d.text((x + (w - tw) / 2, y + (h - (bb[3] - bb[1])) / 2 - bb[1]), txt, font=f, fill=BLANCO)

def flip_digito(base, x, y, w, h, viejo, nuevo, p):
    """Reloj de paletas: la mitad de arriba del número viejo cae y descubre el nuevo."""
    f = fuente(F_BLACK, int(h * 0.78))
    a = Image.new("RGB", (w, h), NEGRO); panel(ImageDraw.Draw(a), 0, 0, w, h, viejo, f)
    b = Image.new("RGB", (w, h), NEGRO); panel(ImageDraw.Draw(b), 0, 0, w, h, nuevo, f)
    hh = h // 2
    frame = Image.new("RGB", (w, h), NEGRO)
    frame.paste(b.crop((0, 0, w, hh)), (0, 0))          # arriba: nuevo (detrás)
    frame.paste(a.crop((0, hh, w, h)), (0, hh))         # abajo: viejo hasta que cae la paleta
    if p < 0.5:
        k = 1 - p * 2
        top = a.crop((0, 0, w, hh)).resize((w, max(1, int(hh * k))))
        frame.paste(top, (0, hh - top.height))
    else:
        k = (p - 0.5) * 2
        bot = b.crop((0, hh, w, h)).resize((w, max(1, int(hh * k))))
        frame.paste(bot, (0, hh))
    d = ImageDraw.Draw(frame)
    d.line([(0, hh), (w, hh)], fill=NEGRO, width=6)
    base.paste(frame, (x, y))

def dia_video(fecha, n, foto, nombre, tipo, vn, va, dur=7.0):
    pct = round((1 - vn / va) * 100)
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        centrar(d, 130, "BLACK FRIDAY", fuente(F_BLACK, 70), ROJO)
        if n > 0:
            p = easeinout((t - 0.3) / 0.6)
            flip_digito(base, (W - 360) // 2, 240, 360, 420, str(n + 1), str(n), p)
            lab = "DÍAS" if n > 1 else "DÍA"
            centrar(d, 690, f"QUEDAN {n} {lab}", fuente(F_BLACK, 84), BLANCO)
        else:
            s = back(t / 0.35)
            f = fuente(F_BLACK, int(150 * max(s, .05)))
            centrar(d, 280, "ÚLTIMO", f, BLANCO)
            centrar(d, 450, "DÍA", f, BLANCO)
            centrar(d, 660, "Acaba hoy a las 23:59", fuente(F_BOLD, 60), ROJO)
        # tarjeta de la prenda que sube
        e = ease((t - 0.9) / 0.5)
        if e > 0:
            fw, fh = 640, 860
            y = 820 + int((1 - e) * 900)
            m = Image.new("L", (fw, fh), 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, fw - 1, fh - 1), radius=30, fill=255)
            base.paste(recorte(foto, fw, fh, 1.06 - 0.05 * (t / dur), (0.5, 0.4)), (60, y), m)
            sello(base, 150, y + 90, f"-{pct}%", back((t - 1.5) / 0.35), rot=-14, r0=105)
            if t > 1.6:
                x0 = 740
                d.text((x0, y + 60), nombre.upper(), font=ajusta(d, nombre.upper(), F_BLACK, 72, W - x0 - 40), fill=BLANCO)
                yy = y + 160
                lineas, cur = [], ""
                for pal in tipo.split():
                    if d.textlength((cur + " " + pal).strip(), font=fuente(F_MED, 32)) > W - x0 - 40:
                        lineas.append(cur); cur = pal
                    else:
                        cur = (cur + " " + pal).strip()
                lineas.append(cur)
                for linea in lineas[:3]:
                    d.text((x0, yy), linea, font=fuente(F_MED, 32), fill=(200, 200, 200)); yy += 44
                d.text((x0, y + 300), precio(vn), font=ajusta(d, precio(vn), F_BLACK, 66, W - x0 - 30), fill=(255, 80, 90))
                tachado(d, x0, y + 390, precio(va), fuente(F_MED, 40), (160, 160, 160), 3)
        if t > 2.6:
            filas = ["2 prendas -15 %", "3 prendas -20 %", "4 prendas -30 %"]
            for i, s in enumerate(filas):
                if t > 2.6 + 0.2 * i:
                    d.text((740, 1330 + i * 70), s, font=fuente(F_BOLD, 38), fill=BLANCO)
        if t > 3.6:
            s = "inesolmedo.com"
            f3 = fuente(F_BOLD, 56)
            w = d.textlength(s, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 40, 1730, (W + w) / 2 + 40, 1830), radius=50, fill=BLANCO)
            d.text(((W - w) / 2, 1744), s, font=f3, fill=NEGRO)
        return base
    return render, dur

VIDEOS4 = {"15-top5-al-50": video_top5, "16-codigo-black10": video_codigo}
for (fe, n, fo, no, tp, vn, va) in DIAS:
    VIDEOS4[f"bf-cuenta-atras-{fe}"] = (lambda a=(fe, n, fo, no, tp, vn, va): [dia_video(*a)])

if __name__ == "__main__":
    for nombre in (sys.argv[1:] or list(VIDEOS4)):
        montar(nombre, VIDEOS4[nombre]())
