from PIL import Image, ImageDraw, ImageFont, ImageFilter
src = Image.open('/root/.claude/uploads/0bc9e9eb-c9df-5054-b091-9c11860b69cf/63708d3c-image.jpg').convert('RGB')
W, H = src.size
d = ImageDraw.Draw(src)
# tapar el precio inventado (84'99 / 119'99) con el fondo crema
bg = (240, 236, 225)
d.rectangle((1180, 2200, W, 2300), fill=bg)
red = (178, 35, 46)
f_price = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf', 78)
f_small = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf', 30)
right = 1680
t = '84,99 €'
w = d.textlength(t, font=f_price)
d.text((right - w, 2203), t, font=f_price, fill=red)
t2 = 'Envío gratis a toda España'
w2 = d.textlength(t2, font=f_small)
d.text((right - w2, 2300), t2, font=f_small, fill=(40, 30, 25))
src.save('carlota-base.jpg', quality=95)

import numpy as np
a=np.asarray(src).astype(float)
borde=np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)])
FONDO=tuple(int(v) for v in np.median(borde,axis=0))
print('fondo',FONDO)
def lienzo(w, h):
    return Image.new('RGB', (w, h), FONDO)

def pegar(c, img, alto=None, ancho=None, x=None, y=None):
    if alto:
        r = alto / img.height
    else:
        r = ancho / img.width
    im = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    if x is None: x = (c.width - im.width) // 2
    if y is None: y = (c.height - im.height) // 2
    m = Image.new('L', im.size, 255)
    if y > 0 or y + im.height < c.height:
        f = 60
        dm = ImageDraw.Draw(m)
        for i in range(f):
            v = int(255 * i / f)
            dm.line((0, i, im.width, i), fill=v)
            dm.line((0, im.height - 1 - i, im.width, im.height - 1 - i), fill=v)
    c.paste(im, (x, y), m)
    return c

# 4:5 feed (1080x1350)
pegar(lienzo(1080, 1350), src, alto=1350).save('carlota-4x5-feed.jpg', quality=93)
# 1:1 (1080x1080)
pegar(lienzo(1080, 1080), src, alto=1080).save('carlota-1x1.jpg', quality=93)
# 9:16 stories y reels (1080x1920): todo lo importante entre el 14 % de arriba y el 20 % de abajo
pegar(lienzo(1080, 1920), src, alto=1250, y=275).save('carlota-9x16-stories.jpg', quality=93)
# 1,91:1 (1200x628): columna derecha / búsqueda
pegar(lienzo(1200, 628), src, alto=628).save('carlota-191x1.jpg', quality=93)
for f in ['carlota-4x5-feed.jpg','carlota-1x1.jpg','carlota-9x16-stories.jpg','carlota-191x1.jpg']:
    print(f, Image.open(f).size)
