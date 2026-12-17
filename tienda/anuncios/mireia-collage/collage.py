from PIL import Image, ImageDraw, ImageFont
F='/tmp/claude-0/-home-user-Repositorio-1/0bc9e9eb-c9df-5054-b091-9c11860b69cf/scratchpad/fonts/'
R='/home/user/Repositorio-1/tienda/veo3/mireia/'
INTER='/usr/share/fonts/opentype/inter/'
CREAM=(246,241,234); GOLD=(190,150,82); GOLDL=(226,196,140); BURG=(110,28,42); INK=(40,26,20)
def fnt(p,s,w=None):
    f=ImageFont.truetype(p,s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def cover(img,w,h,fx=0.5,fy=0.5,zoom=1.0,box=None):
    img=img.convert('RGB')
    if box: img=img.crop(box)
    r=max(w/img.width,h/img.height)*zoom
    im=img.resize((round(img.width*r),round(img.height*r)),Image.LANCZOS)
    x=int((im.width-w)*fx); y=int((im.height-h)*fy)
    return im.crop((x,y,x+w,y+h))
def etiqueta(im,txt,s):
    d=ImageDraw.Draw(im); f=fnt(INTER+'Inter-SemiBold.otf',int(21*s))
    tw=d.textlength(txt,font=f); ph=int(38*s); pw=tw+int(30*s)
    x=(im.width-pw)/2; y=im.height-ph-int(16*s)
    d.rounded_rectangle((x,y,x+pw,y+ph),radius=ph//2,fill=(255,255,255),outline=(225,215,200))
    d.text((im.width/2,y+ph/2),txt,font=f,fill=INK,anchor='mm')
def hacer(nombre,W,H):
    s=W/1080; c=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(c)
    m=int(20*s); g=int(10*s); v=H>W
    top=int(182*s) if v else int(150*s); foot=int(215*s) if v else int(190*s)
    d.text((W/2,int(46*s) if v else int(30*s)),'MIREIA  ·  BLUSA DE ENCAJE',font=fnt(INTER+'Inter-SemiBold.otf',int(20*s)),fill=GOLD,anchor='mm')
    d.text((W/2,int(94*s) if v else int(76*s)),'Elige tu color',font=fnt(F+'cormi.ttf',int(68*s),500),fill=BURG,anchor='mm')
    d.text((W/2,int(156*s) if v else int(128*s)),'Mangas de encaje que cubren los brazos y te hacen brillar',font=fnt(INTER+'Inter-Medium.otf',int(21*s)),fill=INK,anchor='mm')
    avail=H-top-foot; r1=int(avail*0.66); r2=avail-r1-g
    pw=(W-2*m-2*g)//3
    for i,(f,t) in enumerate([('1-negro-frente.jpg','Negro'),('5-azul-marino.jpg','Azul marino'),('4-burdeos.jpg','Burdeos')]):
        p=cover(Image.open(R+f),pw,r1,0.5,0.25,1.0,box=(150,60,874,1024)); etiqueta(p,t,s); c.paste(p,(m+i*(pw+g),top))
    y2=top+r1+g
    dets=[(R+'2-detalle-escote.jpg',0.5,0.25,1.0,None),(R+'3-detalle-encaje.jpg',0.5,0.5,1.0,None),('caida.jpg',0.5,0.3,1.0,(570,0,1024,1024))]
    for i,(f,fx,fy,z,b) in enumerate(dets):
        c.paste(cover(Image.open(f),pw,r2,fx,fy,z,box=b),(m+i*(pw+g),y2))
    yb=top+avail
    fp=fnt(F+'corm.ttf',int(62*s),700); f2=fnt(F+'corm.ttf',int(40*s),500); fs=fnt(INTER+'Inter-Medium.otf',int(21*s))
    t1='29,99 €'; t2='  ·  3 colores · S a 3XL'
    w1=d.textlength(t1,font=fp); w2=d.textlength(t2,font=f2); x=(W-w1-w2)/2; by=yb+int(66*s)
    d.text((x,by),t1,font=fp,fill=BURG,anchor='ls'); d.text((x+w1,by),t2,font=f2,fill=INK,anchor='ls')
    d.text((W/2,by+int(42*s)),'ENVÍO GRATIS  ·  30 DÍAS DE CAMBIO',font=fs,fill=INK,anchor='ms')
    fb=fnt(INTER+'Inter-Bold.otf',int(21*s)); tp='10 % EXTRA CON EL CÓDIGO NAVIDAD10'
    tw=d.textlength(tp,font=fb); ph=int(40*s); pwd=tw+int(40*s); py=by+int(62*s)
    if py+ph<H-int(6*s):
        d.rounded_rectangle(((W-pwd)/2,py,(W+pwd)/2,py+ph),radius=ph//2,fill=GOLDL)
        d.text((W/2,py+ph/2),tp,font=fb,fill=INK,anchor='mm')
    c.save(nombre,quality=93); print(nombre,c.size)
hacer('mireia-collage-4x5.jpg',1080,1350)
hacer('mireia-collage-1x1.jpg',1080,1080)
