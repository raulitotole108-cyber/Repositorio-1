"""Anuncio Noa (12/12): «Cómoda no significa sosa» sobre la foto del sofá. Salidas 9:16 y 4:5."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/mnt/skills/examples/canvas-design/canvas-fonts/'
SERIF = F + 'InstrumentSerif-Regular.ttf'; SERIF_I = F + 'InstrumentSerif-Italic.ttf'
SANS = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'; SANS_B = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
TINTA = (42, 26, 20); BURDEOS = (122, 30, 44); ORO = (176, 132, 62)
COLORES = ['#141210', '#6E1322', '#C6C6C6', '#4A4A4E', '#7A5C48', '#22304F', '#1F6F54', '#E8C4C4', '#8FA8C4', '#1F3FBF']
base = Image.open('base-sofa.jpg').convert('RGB')

def f(p, s): return ImageFont.truetype(p, s)
def centro(d, y, txt, font, fill, W, esp=0):
    if esp:
        w = sum(d.textlength(c, font=font) for c in txt) + esp * (len(txt) - 1); x = (W - w) / 2
        for c in txt: d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + esp
    else:
        w = d.textlength(txt, font=font); d.text(((W - w) / 2, y), txt, font=font, fill=fill)

def pieza(img, W, H, y0, k):
    img = img.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(img)
    y = y0
    centro(d, y, 'INES OLMEDO', f(SANS_B, int(26 * k)), ORO, W, esp=int(9 * k)); y += int(70 * k)
    centro(d, y, 'Cómoda no significa', f(SERIF, int(92 * k)), TINTA, W); y += int(100 * k)
    centro(d, y, 'sosa.', f(SERIF_I, int(150 * k)), BURDEOS, W); y += int(185 * k)
    centro(d, y, 'Conjunto Noa · 10 colores', f(SANS, int(36 * k)), TINTA, W); y += int(66 * k)
    r = int(17 * k); g = int(14 * k); tot = len(COLORES) * 2 * r + (len(COLORES) - 1) * g; x = (W - tot) / 2
    for c in COLORES:
        d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=c, outline=(255, 255, 255), width=max(2, int(3 * k))); x += 2 * r + g
    y += 2 * r + int(40 * k)
    txt = '47,49 €  ·  Envío gratis  ·  −10 % extra con NAVIDAD10'
    fo = f(SANS_B, int(30 * k)); w = d.textlength(txt, font=fo); ph, pv = int(34 * k), int(18 * k)
    d.rounded_rectangle([(W - w) / 2 - ph, y, (W + w) / 2 + ph, y + int(30 * k) + 2 * pv + int(6 * k)], radius=int(40 * k), fill=BURDEOS)
    d.text(((W - w) / 2, y + pv), txt, font=fo, fill=(255, 255, 255))
    return img

# 9:16 (1080x1920): la foto entera; texto bajo la zona de la interfaz de arriba
a = pieza(base.copy(), 1080, 1920, 250, 1.0); a.save('noa-anuncio-9x16.jpg', quality=92)
# 4:5 (1080x1350): recorte desde arriba con aire para el texto
W0, H0 = base.size; h = int(W0 * 1350 / 1080); y0 = 210
b = pieza(base.crop((0, y0, W0, y0 + h)), 1080, 1350, 40, 0.86); b.save('noa-anuncio-4x5.jpg', quality=92)
print('ok')
