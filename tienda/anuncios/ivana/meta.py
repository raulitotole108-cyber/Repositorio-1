from PIL import Image, ImageDraw, ImageFont
F='/tmp/claude-0/-home-user-Repositorio-1/0bc9e9eb-c9df-5054-b091-9c11860b69cf/scratchpad/fonts/'
src = Image.open('ivana-original.jpg').convert('RGB')  # 1449x2576
W, H = src.size
def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f
GOLD=(226,196,140); CREAM=(250,244,232)

def hacer(nombre, out_w, out_h, y0):
    # recorte a la proporción pedida, centrado en horizontal
    ratio = out_w/out_h
    cw, ch = (W, round(W/ratio)) if W/H < ratio else (round(H*ratio), H)
    x0 = (W-cw)//2
    y0 = max(0, min(y0, H-ch))
    im = src.crop((x0, y0, x0+cw, y0+ch)).resize((out_w, out_h), Image.LANCZOS)
    # degradado oscuro abajo para el texto
    g = Image.new('L', (1, out_h), 0)
    band = int(out_h*0.38)
    for y in range(out_h):
        t = (y-(out_h-band))/band
        g.putpixel((0,y), int(215*max(0,min(1,t))**1.4))
    g = g.resize((out_w, out_h))
    im = Image.composite(Image.new('RGB', im.size, (18,12,8)), im, g)
    d = ImageDraw.Draw(im)
    s = out_w/1080
    fn = font(F+'corm.ttf', int(96*s), 600)
    fp = font(F+'corm.ttf', int(84*s), 700)
    fs = font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', int(30*s))
    base = out_h - int((150 if out_h>out_w else 120)*s) - (int(out_h*0.12) if out_h/out_w>1.7 else 0)
    t1, t2 = 'Ivana', '62,99 €'
    sep = '  ·  '
    w1, ws, w2 = d.textlength(t1,font=fn), d.textlength(sep,font=fn), d.textlength(t2,font=fp)
    x = (out_w-(w1+ws+w2))/2
    d.text((x, base), t1, font=fn, fill=CREAM, anchor='ls')
    d.text((x+w1, base), sep, font=fn, fill=GOLD, anchor='ls')
    d.text((x+w1+ws, base), t2, font=fp, fill=GOLD, anchor='ls')
    t3 = 'ENVÍO GRATIS  ·  30 DÍAS DE CAMBIO'
    d.text((out_w/2, base+int(58*s)), t3, font=fs, fill=CREAM, anchor='ms')
    # píldora del código de descuento, encima del nombre
    fb = font('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(30*s))
    tp = '10 % EXTRA CON EL CÓDIGO NAVIDAD10'
    tw = d.textlength(tp, font=fb)
    ph, pw = int(56*s), tw + int(56*s)
    py = base - int(96*s) - ph
    px = (out_w - pw)/2
    d.rounded_rectangle((px, py, px+pw, py+ph), radius=ph//2, fill=GOLD)
    d.text((out_w/2, py+ph/2), tp, font=fb, fill=(40,24,14), anchor='mm')
    im.save(nombre, quality=93)
    print(nombre, im.size)

hacer('ivana-4x5-feed.jpg', 1080, 1350, 300)
hacer('ivana-1x1.jpg', 1080, 1080, 300)
hacer('ivana-9x16-stories.jpg', 1080, 1920, 0)
