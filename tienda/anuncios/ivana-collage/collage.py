from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/tmp/claude-0/-home-user-Repositorio-1/0bc9e9eb-c9df-5054-b091-9c11860b69cf/scratchpad/fonts/'
C='/home/user/Repositorio-1/tienda/veo3/ivana-colores/'
CREAM=(246,241,234); GOLD=(190,150,82); GOLDL=(226,196,140); BURG=(110,28,42); INK=(40,26,20)
def fnt(p,s,w=None):
    f=ImageFont.truetype(p,s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
INTER='/usr/share/fonts/opentype/inter/'
def cover(img, w, h, fx=0.5, fy=0.5, zoom=1.0):
    img=img.convert('RGB'); r=max(w/img.width, h/img.height)*zoom
    im=img.resize((round(img.width*r), round(img.height*r)), Image.LANCZOS)
    x=int((im.width-w)*fx); y=int((im.height-h)*fy)
    return im.crop((x,y,x+w,y+h))
def etiqueta(im, txt, s):
    d=ImageDraw.Draw(im); f=fnt(INTER+'Inter-SemiBold.otf', int(19*s))
    tw=d.textlength(txt,font=f); ph=int(34*s); pw=tw+int(26*s)
    x=(im.width-pw)/2; y=im.height-ph-int(14*s)
    d.rounded_rectangle((x,y,x+pw,y+ph), radius=ph//2, fill=(255,255,255))
    d.text((im.width/2,y+ph/2), txt, font=f, fill=INK, anchor='mm')

def hacer(nombre, W, H):
    s=W/1080
    c=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(c)
    m=int(20*s); g=int(10*s)
    top=int(150*s) if H>W else int(132*s)
    foot=int(215*s) if H>W else int(190*s)
    # cabecera
    d.text((W/2, int(52*s) if H>W else int(32*s)), 'IVANA  ·  NOCHEVIEJA', font=fnt(INTER+'Inter-SemiBold.otf', int(20*s)), fill=GOLD, anchor='mm')
    d.text((W/2, int(104*s) if H>W else int(86*s)), 'Elige tu color', font=fnt(F+'cormi.ttf', int(68*s), 500), fill=BURG, anchor='mm')
    avail=H-top-foot
    r1=int(avail*0.68); r2=avail-r1-g
    pw=(W-2*m-3*g)//4
    cols=[('v-frente.jpg','Dorado',0.12,0.1,1.0),(C+'2-verde-esmeralda.jpg','Verde esmeralda',0.5,0.2,1.0),
          (C+'3-burdeos.jpg','Burdeos',0.5,0.2,1.0),(C+'4-marron-ciruela.jpg','Marrón ciruela',0.5,0.2,1.0)]
    for i,(f,t,fx,fy,z) in enumerate(cols):
        p=cover(Image.open(f), pw, r1, fx, fy, z); etiqueta(p,t,s)
        c.paste(p,(m+i*(pw+g), top))
    dw=(W-2*m-2*g)//3; y2=top+r1+g
    dets=[('v-espalda.jpg',0.5,0.15,1.0),('v-cintura.jpg',0.5,0.45,1.25),('v-hombro.jpg',0.55,0.08,1.35)]
    for i,(f,fx,fy,z) in enumerate(dets):
        c.paste(cover(Image.open(f), dw, r2, fx, fy, z),(m+i*(dw+g), y2))
    # pie
    yb=top+avail
    fp=fnt(F+'corm.ttf', int(62*s), 700); fs=fnt(INTER+'Inter-Medium.otf', int(21*s))
    t1='62,99 €'; t2='  ·  todos los colores'
    w1=d.textlength(t1,font=fp); w2=d.textlength(t2,font=fnt(F+'corm.ttf',int(40*s),500))
    x=(W-w1-w2)/2; by=yb+int(66*s)
    d.text((x,by), t1, font=fp, fill=BURG, anchor='ls')
    d.text((x+w1,by), t2, font=fnt(F+'corm.ttf',int(40*s),500), fill=INK, anchor='ls')
    d.text((W/2, by+int(42*s)), 'ENVÍO GRATIS  ·  30 DÍAS DE CAMBIO', font=fs, fill=INK, anchor='ms')
    fb=fnt(INTER+'Inter-Bold.otf', int(21*s)); tp='10 % EXTRA CON EL CÓDIGO NAVIDAD10'
    tw=d.textlength(tp,font=fb); ph=int(40*s); pwd=tw+int(40*s); py=by+int(62*s)
    if py+ph < H-int(6*s):
        d.rounded_rectangle(((W-pwd)/2,py,(W+pwd)/2,py+ph), radius=ph//2, fill=GOLDL)
        d.text((W/2,py+ph/2), tp, font=fb, fill=INK, anchor='mm')
    c.save(nombre, quality=93); print(nombre, c.size)

hacer('ivana-collage-4x5.jpg',1080,1350)
hacer('ivana-collage-1x1.jpg',1080,1080)
