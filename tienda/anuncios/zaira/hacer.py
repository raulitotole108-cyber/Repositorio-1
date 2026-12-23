"""Creativos Zaira (23/12): vídeo 9:16 de 11 s e imagen 4:5, con las fotos del producto. python3 hacer.py"""
import subprocess, glob, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CF='/mnt/skills/examples/canvas-design/canvas-fonts/'
def fuente(*c):
    for x in c:
        if os.path.exists(x): return x
SERIF=fuente(CF+'InstrumentSerif-Regular.ttf','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf')
SERIF_I=fuente(CF+'InstrumentSerif-Italic.ttf','/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf')
SANS=fuente('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',CF+'WorkSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf')
NEGRO=(28,26,23); ORO=(226,196,142); CREMA=(246,241,234)
F={n:Image.open(f'fotos/{n}.jpg').convert('RGB') for n in range(1,6)}
f=lambda p,s:ImageFont.truetype(p,s)
def centro(d,y,t,fo,c,W,esp=0):
    w=sum(d.textlength(x,font=fo) for x in t)+esp*(len(t)-1) if esp else d.textlength(t,font=fo); x=(W-w)/2
    if not esp: d.text((x,y),t,font=fo,fill=c); return
    for ch in t: d.text((x,y),ch,font=fo,fill=c); x+=d.textlength(ch,font=fo)+esp
def sombra(W,H,y0,y1,a):
    m=Image.new('L',(1,H),0)
    for y in range(H): m.putpixel((0,y),int(a*min(1,max(0,(y-y0)/(y1-y0)))))
    return m.resize((W,H))
def plano(im,cx,cy,alto,W,H):
    an=alto*W/H; iw,ih=im.size; an=min(an,iw); alto=an*H/W
    if alto>ih: alto=ih; an=alto*W/H
    x=min(max(cx*iw-an/2,0),iw-an); y=min(max(cy*ih-alto/2,0),ih-alto)
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+an,y+alto))
W,H,FPS=1080,1920,30
# foto, (cx,cy,alto) al empezar y al acabar (en partes de la foto), segundos, líneas (texto, cursiva, tamaño)
P=[(1,(.52,.40,.72),(.52,.44,.98),2.0,[('¿Jersey calentito',0,112),('= jersey aburrido?',1,124)]),
   (2,(.24,.42,.42),(.30,.44,.52),1.7,[('Este te deja',0,104),('los hombros al aire',1,124)]),
   (3,(.36,.50,.40),(.36,.42,.50),1.7,[('Y brilla',0,104),('lo justo',1,140)]),
   (4,(.42,.45,.80),(.52,.50,1.0),1.9,[('Ancho, suave',0,104),('y no marca',1,130)]),
   (5,(.50,.42,1.0),(.50,.40,.80),1.4,[('Bonito hasta',0,104),('por detrás',1,130)]),
   (1,(.52,.50,1.0),(.52,.42,.74),2.6,'fin')]
def capa(L):
    c=Image.new('RGBA',(W,H),(0,0,0,0)); s=Image.new('RGBA',(W,H),NEGRO+(255,)); s.putalpha(sombra(W,H,980 if L!='fin' else 700,1560 if L!='fin' else 1240,225)); c.alpha_composite(s); d=ImageDraw.Draw(c)
    if L=='fin':
        centro(d,1040,'INES OLMEDO',f(SANS,30),ORO,W,10); centro(d,1090,'Zaira',f(SERIF_I,190),CREMA,W)
        centro(d,1310,'49,99 €  ·  Envío gratis  ·  30 días de cambio',f(SANS,36),CREMA,W)
        t='−10 % con NAVIDAD10 hasta el 31/12'; fo=f(SANS,36); w=d.textlength(t,font=fo)
        d.rounded_rectangle([(W-w)/2-44,1384,(W+w)/2+44,1472],44,fill=ORO+(255,)); d.text(((W-w)/2,1406),t,font=fo,fill=NEGRO)
    else:
        y=1230
        for t,i,z in L: centro(d,y,t,f(SERIF_I if i else SERIF,z),ORO if i else CREMA,W); y+=int(z*1.05)
    return c
def video():
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart','zaira-9x16.mp4'],stdin=subprocess.PIPE)
    for k,(n,a,b,s,L) in enumerate(P):
        N=int(s*FPS); c=capa(L); al=c.getchannel('A')
        for i in range(N):
            t=i/(N-1); e=1-(1-t)**2.2
            im=plano(F[n],*(a[j]+(b[j]-a[j])*e if j<2 else (a[2]+(b[2]-a[2])*e)*F[n].size[1] for j in range(3)),W,H)
            q=1 if k==0 else min(1,(i+1)/6)
            im.paste(c.convert('RGB'),(0,0),al.point(lambda v,q=q:int(v*q)) if q<1 else al); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
def imagen():
    W2,H2=1080,1350; im=plano(F[1],.52,.46,1890,W2,H2); s=Image.new('RGB',(W2,H2),NEGRO); im.paste(s,(0,0),sombra(W2,H2,690,1180,228)); d=ImageDraw.Draw(im)
    centro(d,850,'Calentita',f(SERIF,112),CREMA,W2); centro(d,952,'y con los hombros al aire',f(SERIF_I,104),ORO,W2)
    centro(d,1102,'Jersey Zaira · 49,99 € · Envío gratis',f(SANS,36),CREMA,W2)
    t='−10 % con NAVIDAD10 hasta el 31/12'; fo=f(SANS,34); w=d.textlength(t,font=fo)
    d.rounded_rectangle([(W2-w)/2-40,1172,(W2+w)/2+40,1254],41,fill=ORO); d.text(((W2-w)/2,1192),t,font=fo,fill=NEGRO)
    centro(d,1282,'INES OLMEDO',f(SANS,24),ORO,W2,8); im.save('zaira-4x5.jpg',quality=94)
imagen(); video()
