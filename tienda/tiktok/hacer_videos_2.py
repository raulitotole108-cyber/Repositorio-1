"""Tanda 3 de vídeos TikTok/Reels de Ines Olmedo: 4 estilos distintos y animados.
07 revista (editorial)  ·  08 antes/ahora (contador de precio)  ·  09 un vestido, 7 colores  ·  10 ¿esto o esto?
Uso: python3 hacer_videos_2.py [nombre ...]"""
import sys, math
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from hacer_videos import (W, H, FPS, ease, encuadre, fuente, logo, montar, PRENDAS, NEGRO, BLANCO, ROJO, F_BOLD, F_MED)

AQUI = Path(__file__).resolve().parent
F_ITALIANA = str(AQUI / "fuentes/Italiana-Regular.ttf")
F_CORM = str(AQUI / "fuentes/Cormorant.ttf")
F_CORM_IT = str(AQUI / "fuentes/Cormorant-Italic.ttf")
F_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F_LIGHT = "/usr/share/fonts/opentype/inter/Inter-Light.otf"
CREMA, TINTA, ORO = (243, 238, 230), (28, 26, 23), (176, 141, 87)

_imgs = {}
def img(nombre):
    if nombre not in _imgs:
        _imgs[nombre] = Image.open(PRENDAS / f"{nombre}.jpg").convert("RGB")
    return _imgs[nombre]

def recorte(nombre, w, h, zoom=1.0, foco=(0.5, 0.42)):
    """Recorta la foto al tamaño w x h (cover) con zoom."""
    im = img(nombre)
    iw, ih = im.size
    r = w / h
    if iw / ih > r:
        ch = ih / zoom; cw = ch * r
    else:
        cw = iw / zoom; ch = cw / r
    cx = min(max(foco[0] * iw, cw / 2), iw - cw / 2)
    cy = min(max(foco[1] * ih, ch / 2), ih - ch / 2)
    return im.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((w, h), Image.LANCZOS)

def easeinout(x):
    x = max(0.0, min(1.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)

def back(x, s=1.7):
    """Rebote suave al final (overshoot)."""
    x = max(0.0, min(1.0, x)) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2

def precio(v):
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"

def ancho(d, txt, f, track=0):
    return d.textlength(txt, font=f) + track * max(0, len(txt) - 1)

def texto_espaciado(d, x, y, txt, f, color, track):
    for ch in txt:
        d.text((x, y), ch, font=f, fill=color)
        x += d.textlength(ch, font=f) + track

def centrado_espaciado(d, y, txt, f, color, track):
    texto_espaciado(d, (W - ancho(d, txt, f, track)) / 2, y, txt, f, color, track)

def tachado(d, x, y, txt, f, color, grosor=3):
    d.text((x, y), txt, font=f, fill=color)
    bb = d.textbbox((x, y), txt, font=f)
    ym = (bb[1] + bb[3]) / 2 + 2
    d.line([(bb[0] - 4, ym), (bb[2] + 4, ym)], fill=color, width=grosor)

def blur_h(arr, k):
    """Desenfoque de movimiento horizontal (caja de k px) con suma acumulada."""
    if k < 2:
        return arr
    a = arr.astype(np.float32)
    c = np.cumsum(np.pad(a, ((0, 0), (k, 0), (0, 0)), mode="edge"), axis=1)
    out = (c[:, k:] - c[:, :-k]) / k
    return out.astype(np.uint8)

# ---------- transiciones entre escenas ----------

def whip(r1, d1, r2, dur=0.28):
    """Barrido horizontal con desenfoque de movimiento."""
    a = np.asarray(r1(d1 - 1 / FPS)); b = np.asarray(r2(0))
    def render(t):
        p = easeinout(t / dur)
        off = int(p * W)
        frame = np.concatenate([a[:, off:], b[:, :off]], axis=1) if off > 0 else a
        k = int(140 * math.sin(math.pi * p)) + 1
        return Image.fromarray(blur_h(frame, k))
    return render, dur

def flash(r1, d1, r2, dur=0.10):
    b = r2(0)
    def render(t):
        p = t / dur
        return Image.blend(Image.new("RGB", (W, H), BLANCO), b, min(1, p * 1.2))
    return render, dur

def cortina(r1, d1, r2, dur=0.45, color=CREMA):
    """Máscara que sube desde abajo descubriendo la escena siguiente."""
    a = r1(d1 - 1 / FPS); b = r2(0)
    def render(t):
        p = easeinout(t / dur)
        y = int(H * (1 - p))
        fr = a.copy()
        fr.paste(b.crop((0, y, W, H)), (0, y))
        d = ImageDraw.Draw(fr)
        if 0 < y < H:
            d.line([(0, y), (W, y)], fill=ORO, width=4)
        return fr
    return render, dur

def unir(escenas, trans):
    """Intercala transiciones entre escenas consecutivas."""
    out = []
    for i, (r, d) in enumerate(escenas):
        out.append((r, d))
        if i < len(escenas) - 1:
            out.append(trans(r, d, escenas[i + 1][0]))
    return out

# ======================= 07 · REVISTA (editorial) =======================

def ed_portada(foto, dur=2.6):
    def render(t):
        base = Image.new("RGB", (W, H), CREMA)
        # foto que sube con parallax
        a = easeinout((t - 0.5) / 0.9)
        if a > 0:
            fw, fh = 780, 1080
            ph = recorte(foto, fw, fh, 1.12 - 0.08 * (t / dur))
            y = 640 + int((1 - a) * 380)
            base.paste(ph, ((W - fw) // 2, y))
            dd = ImageDraw.Draw(base)
            dd.rectangle(((W - fw) // 2 - 18, y - 18, (W + fw) // 2 + 18, y + fh + 18), outline=ORO, width=2)
        d = ImageDraw.Draw(base)
        # cabecera letra a letra
        f = fuente(F_ITALIANA, 128)
        txt = "INES OLMEDO"
        track = 10
        x = (W - ancho(d, txt, f, track)) / 2
        for i, ch in enumerate(txt):
            p = ease((t - 0.04 * i) / 0.35)
            if p > 0:
                col = tuple(int(CREMA[k] + (TINTA[k] - CREMA[k]) * p) for k in range(3))
                d.text((x, 250 + (1 - p) * 30), ch, font=f, fill=col)
            x += d.textlength(ch, font=f) + track
        g = ease((t - 0.45) / 0.5)
        d.line([(W / 2 - 300 * g, 420), (W / 2 + 300 * g, 420)], fill=ORO, width=2)
        if t > 0.6:
            centrado_espaciado(d, 448, "EDICIÓN FIESTA", fuente(F_MED, 30), TINTA, 12)
        if t > 0.8:
            f2 = fuente(F_CORM_IT, 44)
            s = "Nº 01 — Invierno 2026"
            d.text(((W - d.textlength(s, font=f2)) / 2, 510), s, font=f2, fill=ORO)
        return base
    return render, dur

def ed_prenda(foto, n, nombre, tipo, pv, pa, dur=2.3):
    def render(t):
        base = Image.new("RGB", (W, H), CREMA)
        fw, fh = 860, 1180
        ph = recorte(foto, fw, fh, 1.0 + 0.06 * (t / dur))
        base.paste(ph, ((W - fw) // 2, 200))
        d = ImageDraw.Draw(base)
        d.rectangle(((W - fw) // 2 - 16, 184, (W + fw) // 2 + 16, 200 + fh + 16), outline=ORO, width=2)
        # numeración grande que se superpone a la foto
        a = ease((t - 0.1) / 0.5)
        fN = fuente(F_ITALIANA, 190)
        d.text((80, 1250 - (1 - a) * 40), f"{n:02d}", font=fN, fill=ORO if a > 0 else CREMA)
        # nombre en cursiva, tipo espaciado, precio
        if t > 0.25:
            p = ease((t - 0.25) / 0.4)
            f1 = fuente(F_CORM_IT, 96)
            d.text((330, 1400 + (1 - p) * 30), nombre, font=f1, fill=TINTA)
        if t > 0.45:
            texto_espaciado(d, 336, 1520, tipo.upper(), fuente(F_LIGHT, 28), TINTA, 6)
        if t > 0.65:
            fp = fuente(F_CORM, 62)
            d.text((334, 1572), pv, font=fp, fill=TINTA)
            if pa:
                x = 334 + d.textlength(pv, font=fp) + 30
                tachado(d, x, 1584, pa, fuente(F_CORM, 46), (150, 140, 128), 2)
        return base
    return render, dur

def ed_cierre(dur=2.4):
    def render(t):
        base = Image.new("RGB", (W, H), CREMA)
        d = ImageDraw.Draw(base)
        a = ease(t / 0.5)
        f = fuente(F_CORM_IT, 92)
        for i, s in enumerate(["Brillar también", "es un plan."]):
            p = ease((t - 0.15 * i) / 0.5)
            d.text(((W - d.textlength(s, font=f)) / 2, 640 + i * 110 + (1 - p) * 30), s, font=f,
                   fill=tuple(int(CREMA[k] + (TINTA[k] - CREMA[k]) * p) for k in range(3)))
        g = ease((t - 0.5) / 0.5)
        d.line([(W / 2 - 220 * g, 930), (W / 2 + 220 * g, 930)], fill=ORO, width=2)
        if t > 0.7:
            centrado_espaciado(d, 980, "BLACK FRIDAY · HASTA -50 %", fuente(F_MED, 32), TINTA, 8)
        if t > 0.9:
            centrado_espaciado(d, 1050, "INESOLMEDO.COM", fuente(F_LIGHT, 34), TINTA, 10)
        if t > 1.1:
            logo(base, negro=True, y=1240, ancho=560)
        return base
    return render, dur

def video_revista():
    esc = [ed_portada("isabela"),
           ed_prenda("isabela", 1, "Isabela", "Vestido largo de pedrería", "89,90 €", "150,90 €"),
           ed_prenda("dafne-plata", 2, "Dafne", "Vestido largo de pedrería", "84,90 €", "142,90 €"),
           ed_prenda("pilar-burdeos", 3, "Pilar", "Vestido bardot con brillo", "89,90 €", "150,90 €"),
           ed_prenda("cornelia-azul", 4, "Cornelia", "Vestido largo con corsé", "94,90 €", "158,90 €"),
           ed_cierre()]
    return unir(esc, cortina)

# ======================= 08 · ANTES / AHORA =======================

def pd_gancho(dur=1.6):
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        f = fuente(F_BLACK, 190)
        a = back(t / 0.35)
        s1 = "ANTES"
        w1 = d.textlength(s1, font=f)
        d.text(((W - w1) / 2 - (1 - a) * W, 560), s1, font=f, fill=(120, 120, 120))
        if t > 0.18:
            # tachón rojo que se dibuja
            g = ease((t - 0.18) / 0.3)
            d.line([((W - w1) / 2 - 20, 680), ((W - w1) / 2 - 20 + (w1 + 40) * g, 650)], fill=ROJO, width=22)
        if t > 0.45:
            b = back((t - 0.45) / 0.35)
            s2 = "AHORA"
            fz = fuente(F_BLACK, int(190 * b)) if b > 0.05 else None
            if fz:
                w2 = d.textlength(s2, font=fz)
                d.text(((W - w2) / 2, 860 + (190 - 190 * b) / 2), s2, font=fz, fill=BLANCO)
        if t > 0.8:
            s3 = "Black Friday en Ines Olmedo"
            f3 = fuente(F_MED, 50)
            d.text(((W - d.textlength(s3, font=f3)) / 2, 1130), s3, font=f3, fill=BLANCO)
        return base
    return render, dur

def pd_prenda(foto, nombre, tipo, vn, va, dur=2.6):
    pct = round((1 - vn / va) * 100)
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        fw, fh = 960, 1180
        ph = recorte(foto, fw, fh, 1.08 - 0.06 * (t / dur))
        m = Image.new("L", (fw, fh), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, fw - 1, fh - 1), radius=36, fill=255)
        base.paste(ph, ((W - fw) // 2, 170), m)
        d = ImageDraw.Draw(base)
        d.text((90, 1390), nombre.upper(), font=fuente(F_BLACK, 66), fill=BLANCO)
        d.text((92, 1470), tipo, font=fuente(F_MED, 38), fill=(170, 170, 170))
        # contador: del precio de antes al de ahora
        p = easeinout((t - 0.35) / 0.9)
        v = va + (vn - va) * p
        fv = fuente(F_BLACK, 132)
        col = BLANCO if p < 1 else ROJO
        d.text((86, 1540), precio(v), font=fv, fill=col)
        if p >= 1:
            tachado(d, 96, 1700, "antes " + precio(va), fuente(F_MED, 44), (150, 150, 150), 4)
        # sello de descuento con rebote
        if t > 1.25:
            s = back((t - 1.25) / 0.35)
            r = int(120 * s)
            if r > 4:
                sello = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
                sd = ImageDraw.Draw(sello)
                sd.ellipse((150 - r, 150 - r, 150 + r, 150 + r), fill=ROJO)
                fs = fuente(F_BLACK, max(8, int(70 * s)))
                tx = f"-{pct}%"
                sd.text((150 - sd.textlength(tx, font=fs) / 2, 150 - 46 * s), tx, font=fs, fill=BLANCO)
                sello = sello.rotate(-12, resample=Image.BICUBIC)
                base.paste(sello, (W - 360, 110), sello)
        return base
    return render, dur

def pd_cierre(dur=2.2):
    def render(t):
        base = Image.new("RGB", (W, H), ROJO)
        d = ImageDraw.Draw(base)
        a = back(t / 0.4)
        f = fuente(F_BLACK, int(150 * max(a, 0.05)))
        for i, s in enumerate(["ACABA", "EL 6/12"]):
            d.text(((W - d.textlength(s, font=f)) / 2, 600 + i * 170), s, font=f, fill=BLANCO)
        if t > 0.6:
            f2 = fuente(F_MED, 52)
            s = "2 prendas -15 % · 3 -20 % · 4 -30 %"
            d.text(((W - d.textlength(s, font=f2)) / 2, 1010), s, font=fuente(F_MED, 44), fill=BLANCO)
        if t > 0.8:
            s = "inesolmedo.com"
            f3 = fuente(F_BOLD, 64)
            w = d.textlength(s, font=f3)
            d.rounded_rectangle(((W - w) / 2 - 40, 1120, (W + w) / 2 + 40, 1230), radius=55, fill=BLANCO)
            d.text(((W - w) / 2, 1136), s, font=f3, fill=ROJO)
        return base
    return render, dur

def video_antes_ahora():
    esc = [pd_gancho(),
           pd_prenda("violeta", "Violeta", "Abrigo de pelo sintético", 120.90, 202.90),
           pd_prenda("calipso", "Calipso", "Abrigo largo de paño", 109.90, 189.90),
           pd_prenda("brigitte", "Brigitte", "Gabardina de efecto piel", 99.90, 179.90),
           pd_prenda("soraya", "Soraya", "Conjunto de satén leopardo", 85.90, 162.80),
           pd_cierre()]
    return unir(esc, whip)

# ======================= 09 · UN VESTIDO, 7 COLORES =======================

COLORES = [("pilar-rojo", "Rojo", (200, 30, 40)), ("pilar-negro", "Negro", (20, 20, 20)),
           ("pilar-marfil", "Marfil", (240, 233, 218)), ("pilar-rosa", "Rosa empolvado", (240, 190, 200)),
           ("pilar-limon", "Limón", (245, 225, 120)), ("pilar-burdeos", "Burdeos brillo", (110, 20, 40)),
           ("pilar-negro-brillo", "Negro brillo", (60, 60, 70))]

def co_gancho(dur=1.6):
    def render(t):
        base = Image.new("RGB", (W, H), BLANCO)
        d = ImageDraw.Draw(base)
        a = back(t / 0.3)
        f = fuente(F_BLACK, int(170 * max(a, 0.05)))
        s = "1 VESTIDO"
        d.text(((W - d.textlength(s, font=f)) / 2, 640), s, font=f, fill=NEGRO)
        if t > 0.3:
            b = back((t - 0.3) / 0.3)
            f2 = fuente(F_BLACK, int(170 * max(b, 0.05)))
            s2 = "7 COLORES"
            d.text(((W - d.textlength(s2, font=f2)) / 2, 830), s2, font=f2, fill=ROJO)
        for i, (_, _, c) in enumerate(COLORES):
            p = back((t - 0.6 - 0.07 * i) / 0.25)
            r = int(44 * p)
            if r > 1:
                cx = W / 2 + (i - 3) * 118
                d.ellipse((cx - r, 1110 - r, cx + r, 1110 + r), fill=c, outline=(200, 200, 200), width=2)
        return base
    return render, dur

def co_color(foto, nombre, c, i, dur=0.8):
    def render(t):
        z = 1.0 + 0.16 * (1 - ease(t / 0.35))   # golpe de zoom al entrar
        base = encuadre(img(foto), (0.5, 0.42), z)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle((60, 300, 220, 366), radius=33, fill=(17, 17, 17))
        d.text((88, 309), f"{i}/7", font=fuente(F_BOLD, 40), fill=BLANCO)
        f = fuente(F_BLACK, 92)
        w = d.textlength(nombre.upper(), font=f)
        y = 1330
        d.rounded_rectangle((60, y - 20, 60 + 130 + w + 50, y + 120), radius=34, fill=BLANCO)
        d.ellipse((90, y + 8, 170, y + 88), fill=c, outline=(180, 180, 180), width=3)
        d.text((195, y), nombre.upper(), font=f, fill=NEGRO)
        return base
    return render, dur

def co_mosaico(dur=2.8):
    tiles = [c[0] for c in COLORES]
    def render(t):
        base = Image.new("RGB", (W, H), BLANCO)
        tw, th, gap = 320, 470, 20
        x0 = (W - 3 * tw - 2 * gap) // 2
        y0 = 230
        celdas = [(r, c) for r in range(3) for c in range(3)]
        d = ImageDraw.Draw(base)
        for k, (r, c) in enumerate(celdas):
            p = back((t - 0.06 * k) / 0.35)
            if p <= 0.02:
                continue
            x = x0 + c * (tw + gap); y = y0 + r * (th + gap)
            w2, h2 = max(2, int(tw * p)), max(2, int(th * p))
            if k < 7:
                tile = recorte(tiles[k], tw, th, 1.05).resize((w2, h2))
                base.paste(tile, (x + (tw - w2) // 2, y + (th - h2) // 2))
            elif k == 7:
                d.rectangle((x + (tw - w2) // 2, y + (th - h2) // 2, x + (tw + w2) // 2, y + (th + h2) // 2), fill=NEGRO)
                if p > 0.9:
                    d.text((x + 40, y + 150), "PILAR", font=fuente(F_BLACK, 70), fill=BLANCO)
                    d.text((x + 42, y + 240), "Vestido bardot", font=fuente(F_MED, 32), fill=(190, 190, 190))
            else:
                d.rectangle((x + (tw - w2) // 2, y + (th - h2) // 2, x + (tw + w2) // 2, y + (th + h2) // 2), fill=ROJO)
                if p > 0.9:
                    d.text((x + 34, y + 140), "89,90 €", font=fuente(F_BLACK, 66), fill=BLANCO)
                    tachado(d, x + 38, y + 230, "150,90 €", fuente(F_MED, 40), (255, 215, 215), 3)
        if t > 1.2:
            a = ease((t - 1.2) / 0.4)
            f = fuente(F_BLACK, 80)
            s = "¿Cuál es tu color?"
            d.text(((W - d.textlength(s, font=f)) / 2, 1720 - (1 - a) * 30), s, font=f, fill=NEGRO)
        return base
    return render, dur

def video_colores():
    esc = [co_gancho()] + [co_color(f, n, c, i + 1) for i, (f, n, c) in enumerate(COLORES)] + [co_mosaico()]
    return unir(esc, flash)

# ======================= 10 · ¿ESTO O ESTO? =======================

def vs_par(a, b, titulo, na, pa, nb, pb, dur=2.8, gancho=False):
    def render(t):
        base = Image.new("RGB", (W, H), (245, 245, 245))
        half = W // 2
        pa_ = easeinout(t / 0.45) if gancho else 1.0
        ia = recorte(a, half, H, 1.04 - 0.04 * (t / dur))
        ib = recorte(b, half, H, 1.04 - 0.04 * (t / dur))
        base.paste(ia, (int(-half * (1 - pa_)), 0))
        base.paste(ib, (int(half + half * (1 - pa_)), 0))
        d = ImageDraw.Draw(base)
        d.line([(half, 0), (half, H)], fill=BLANCO, width=6)
        # cabecera
        tam = 110 if gancho else 84
        while d.textlength(titulo, font=fuente(F_BLACK, tam)) > W - 160:
            tam -= 2
        f = fuente(F_BLACK, tam)
        s = titulo
        w = d.textlength(s, font=f)
        d.rounded_rectangle(((W - w) / 2 - 40, 250, (W + w) / 2 + 40, 250 + int(tam * 1.4)), radius=30, fill=NEGRO)
        d.text(((W - w) / 2, 250 + tam * 0.15), s, font=f, fill=BLANCO)
        # VS con rebote
        s_ = back((t - 0.35) / 0.35)
        r = int(78 * s_)
        if r > 3:
            d.ellipse((half - r, 960 - r, half + r, 960 + r), fill=ROJO, outline=BLANCO, width=6)
            fv = fuente(F_BLACK, max(8, int(64 * s_)))
            d.text((half - d.textlength("VS", font=fv) / 2, 960 - 40 * s_), "VS", font=fv, fill=BLANCO)
        # etiquetas A / B
        if t > 0.6:
            for k, (n, p_, x) in enumerate([(na, pa, 0), (nb, pb, half)]):
                e = ease((t - 0.6 - 0.12 * k) / 0.3)
                y = 1330 + int((1 - e) * 60)
                d.rounded_rectangle((x + 30, y, x + half - 30, y + 210), radius=26, fill=BLANCO)
                d.text((x + 60, y + 20), "AB"[k], font=fuente(F_BLACK, 70), fill=ROJO)
                d.text((x + 130, y + 30), n.upper(), font=fuente(F_BOLD, 46), fill=NEGRO)
                d.text((x + 130, y + 104), p_, font=fuente(F_BOLD, 48), fill=NEGRO)
        return base
    return render, dur

def vs_cierre(dur=2.2):
    def render(t):
        base = Image.new("RGB", (W, H), NEGRO)
        d = ImageDraw.Draw(base)
        a = back(t / 0.35)
        f = fuente(F_BLACK, int(120 * max(a, .05)))
        s = "COMENTA"
        d.text(((W - d.textlength(s, font=f)) / 2, 620), s, font=f, fill=BLANCO)
        if t > 0.3:
            b = back((t - 0.3) / 0.35)
            f2 = fuente(F_BLACK, int(220 * max(b, .05)))
            s2 = "A o B"
            d.text(((W - d.textlength(s2, font=f2)) / 2, 780), s2, font=f2, fill=ROJO)
        if t > 0.8:
            f3 = fuente(F_MED, 52)
            for i, s3 in enumerate(["y te digo cuál elige", "la mayoría", "inesolmedo.com"]):
                d.text(((W - d.textlength(s3, font=f3)) / 2, 1110 + i * 80 + (40 if i == 2 else 0)), s3, font=f3,
                       fill=BLANCO if i < 2 else (200, 200, 200))
        return base
    return render, dur

def video_esto_o_esto():
    esc = [vs_par("isabela", "dafne-plata", "¿ORO O PLATA?", "Isabela", "89,90 €", "Dafne", "84,90 €", 2.8, gancho=True),
           vs_par("azucena", "rebeca", "CORSÉ: ¿NEGRO O CEREZA?", "Azucena", "45,90 €", "Rebeca", "45,90 €"),
           vs_par("elvira", "rosa", "¿POLIPIEL NEGRA O BURDEOS?", "Elvira", "45,90 €", "Rosa", "45,90 €"),
           vs_par("pilar-rojo", "pilar-negro", "NOCHEVIEJA: ¿ROJO O NEGRO?", "Pilar", "89,90 €", "Pilar", "89,90 €"),
           vs_cierre()]
    return unir(esc, whip)

VIDEOS2 = {"07-revista-fiesta": video_revista, "08-antes-ahora": video_antes_ahora,
           "09-un-vestido-7-colores": video_colores, "10-esto-o-esto": video_esto_o_esto}

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(VIDEOS2)):
        montar(n, VIDEOS2[n]())
