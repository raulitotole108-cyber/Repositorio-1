"""Zaira, versión animada (23/12): capas, nieve, trazos que se dibujan, destellos y etiqueta colgante. Antes: python3 mascara.py. Uso: python3 animado.py"""
import cv2, math, os, random, subprocess, sys, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; T='/tmp/claude-0/s/128268445371/scratchpad/za/'
CF='/mnt/skills/examples/canvas-design/canvas-fonts/'; SR=CF+'InstrumentSerif-Regular.ttf'; SI=CF+'InstrumentSerif-Italic.ttf'; SA='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
NEGRO=(28,26,23); ORO=(226,196,142); OROS=(154,119,65); CREMA=(246,241,234)
cv2.setNumThreads(1)
F={n:cv2.cvtColor(cv2.imread(f'fotos/{n}.jpg'),cv2.COLOR_BGR2RGB) for n in range(1,6)}
M={n:cv2.imread(f'fotos/m{n}.png',0) for n in (1,4,5)}
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
sal=lambda t:1-(1-cl(t))**3
def reb(t): t=cl(t); return 1+2.4*(t-1)**3+1.4*(t-1)**2
mix=lambda a,b,t:a+(b-a)*t
_f={}
def fu(p,s): return _f.setdefault((p,s),ImageFont.truetype(p,s))
_t={}
def rotulo(txt,fp,s,col,esp=0):
    k=(txt,fp,s,col,esp)
    if k not in _t:
        fo=fu(fp,s); w=int(sum(fo.getlength(c)+esp for c in txt) if esp else fo.getlength(txt))+60; h=int(s*1.5)
        im=Image.new('RGBA',(w,h),col+(0,)); d=ImageDraw.Draw(im); x=30
        if esp:
            for c in txt: d.text((x,s*.12),c,font=fo,fill=col+(255,)); x+=fo.getlength(c)+esp
        else: d.text((x,s*.12),txt,font=fo,fill=col+(255,))
        _t[k]=np.array(im)
    return _t[k]
def pega(c,s,cx,cy,k=1.,g=0.,a=1.):
    """pega un RGBA centrado en (cx,cy), con escala, giro y opacidad"""
    if a<=0 or k<=.01: return
    h,w=s.shape[:2]; R=cv2.getRotationMatrix2D((w/2,h/2),g,k); r=math.radians(g); nw=int(abs(w*k*math.cos(r))+abs(h*k*math.sin(r)))+4; nh=int(abs(w*k*math.sin(r))+abs(h*k*math.cos(r)))+4
    x0=int(math.floor(cx-nw/2)); y0=int(math.floor(cy-nh/2)); R[0,2]+=cx-x0-w/2; R[1,2]+=cy-y0-h/2
    X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+nw,W),min(y0+nh,H)
    if X1<=X0 or Y1<=Y0: return
    R[0,2]-=X0-x0; R[1,2]-=Y0-y0
    p=cv2.warpAffine(s,R,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderValue=tuple(int(v) for v in s[0,0,:3])+(0,))
    al=(p[...,3:4].astype(np.float32)/255)*a; z=c[Y0:Y1,X0:X1]; z[:]=(z*(1-al)+p[...,:3]*al).astype(np.uint8)
def foto(n,x,y,k): return cv2.warpAffine(F[n],np.float32([[k,0,x],[0,k,y]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def capa(c,n,x,y,k,som=0):
    A=np.float32([[k,0,x],[0,k,y]]); p=cv2.warpAffine(F[n],A,(W,H),flags=cv2.INTER_LINEAR); m=cv2.warpAffine(M[n],A,(W,H),flags=cv2.INTER_LINEAR)
    if som:
        s=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//8,H//8)),(0,0),5),(W,H)); s=cv2.warpAffine(s,np.float32([[1,0,30],[0,1,24]]),(W,H)); c[:]=(c*(1-s[...,None].astype(np.float32)/255*som)).astype(np.uint8)
    m=m[...,None].astype(np.float32)/255; c[:]=(c*(1-m)+p*m).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fondo(a,b):
    d=np.clip(np.sqrt(((xx-W*.5)/W)**2+((yy-H*.33)/H)**2)*1.5,0,1)[...,None]; return (np.array(a)*(1-d)+np.array(b)*d).astype(np.uint8)
FG=fondo((176,170,163),(112,105,98)); FO=fondo((84,76,68),(38,35,31)); FC=fondo((250,246,240),(226,214,198))
def velo(y0,y1,a): return (np.clip((yy[:,:1]-y0)/(y1-y0),0,1)*a)[...,None]
V1=velo(980,1540,.86); V2=velo(760,1260,.9)
def oscurece(c,v): c[:]=(c*(1-v)+np.array(NEGRO)*v).astype(np.uint8)
def marquesina(c,txt,y,s,v,t,col,a,fp=SI):
    r=rotulo(txt,fp,s,col); w=r.shape[1]-60; x=-((v*t)%w) if v>0 else -w+((-v*t)%w)
    while x<W: pega(c,r,x+w/2+30,y,a=a); x+=w
def copo(r):
    s=int(r*4)|1; g=np.mgrid[0:s,0:s]-s//2; a=np.exp(-(g[0]**2+g[1]**2)/(2*(r*.75)**2)); o=np.full((s,s,4),255,np.uint8); o[...,3]=a*255; return o
CO=[copo(r) for r in (3,5,8,14,22)]
def nieve(c,t,delante):
    R=random.Random(5 if delante else 9)
    for i in range(26 if delante else 60):
        x,y,v,f,i2=R.random()*W,R.random()*H,R.uniform(.7,1.2),R.random()*6.28,R.random()
        q=CO[2+int(i2*3)] if delante else CO[int(i2*3)]; vel=(330 if delante else 170)*v
        pega(c,q,x+math.sin(t*1.3+f)*38,(y+vel*t)%(H+80)-40,a=.55 if delante and q is CO[4] else .8)
def linea(c,txt,fp,s,col,y,t,cad=.09):
    """palabras que saltan una a una"""
    fo=fu(fp,s); ps=txt.split(' '); e=fo.getlength(' '); an=[fo.getlength(p) for p in ps]; x=(W-sum(an)-e*(len(ps)-1))/2
    for i,(p,w) in enumerate(zip(ps,an)):
        q=cl((t-i*cad)/.3)
        if q>0: pega(c,rotulo(p,fp,s,col),x+w/2,y+(1-sal(q))*70,mix(.7,1,reb(q)),a=cl(q*2.5))
        x+=w+e
def trazo(c,pts,q,col,g):
    n=int(len(pts)*cl(q))
    if n>1: cv2.polylines(c,[(pts[:n]*16).astype(np.int32)],False,col,g,cv2.LINE_AA,4)
def estrella(c,x,y,r,a):
    if r<2 or a<=0: return
    R=int(r); g=np.mgrid[-R:R+1,-R:R+1].astype(np.float32)/R; X,Y=np.abs(g[1]),np.abs(g[0])
    v=np.clip(np.exp(-X*34)*np.clip(1-Y,0,1)**1.5+np.exp(-Y*34)*np.clip(1-X,0,1)**1.5+np.exp(-(X**2+Y**2)*50),0,1)*a
    o=np.zeros((2*R+1,2*R+1,4),np.uint8); o[...,:3]=(255,248,226); o[...,3]=v*255; pega(c,o,x,y)
def brillos(n,zona,cu):
    g=cv2.cvtColor(F[n],cv2.COLOR_RGB2GRAY); h,w=g.shape; t=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,np.ones((13,13),np.uint8)); t[g<205]=0; m=np.zeros_like(t); x0,y0,x1,y1=[int(v*(w if i%2==0 else h)) for i,v in enumerate(zona)]; m[y0:y1,x0:x1]=1
    return cv2.goodFeaturesToTrack(t*m,cu,.12,34)[:,0]
B3=brillos(3,(.2,.27,.5,.6),34); B1=brillos(1,(.12,.22,.92,.62),26)
def destellos(c,B,x,y,k,t,r):
    for i,(a,b) in enumerate(B):
        f=(t*1.15+i*.377)%1; q=max(0,math.sin(f*math.pi*2)) if f<.5 else 0; estrella(c,x+a*k,y+b*k,r*(.55+.45*((i*7)%5)/4)*q,q)
def pastilla(txt,s):
    fo=fu(SA,s); w=int(fo.getlength(txt))+100; h=int(s*2.5); im=Image.new('RGBA',(w*2,h*2),ORO+(0,)); d=ImageDraw.Draw(im); d.rounded_rectangle([4,4,w*2-4,h*2-4],h,fill=ORO+(255,)); im=im.resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((50,h/2),txt,font=fo,fill=NEGRO,anchor='lm'); return np.array(im)
PIL=pastilla('−10 % con NAVIDAD10 hasta el 31/12',37)
def etiqueta():
    im=Image.new('RGBA',(760,1100),CREMA+(0,)); d=ImageDraw.Draw(im)
    d.line([(380,0),(380,300)],fill=OROS+(255,),width=5); d.rounded_rectangle([110,250,650,860],40,fill=CREMA+(255,),outline=OROS+(255,),width=5); d.ellipse([356,286,404,334],fill=OROS+(255,)); d.ellipse([366,296,394,324],fill=NEGRO+(255,))
    d.text((380,430),'Zaira',font=fu(SI,170),fill=NEGRO+(255,),anchor='mm'); d.line([(210,540),(550,540)],fill=OROS+(255,),width=3)
    d.text((380,625),'49,99 €',font=fu(SA,96),fill=OROS+(255,),anchor='mm'); d.text((380,735),'Envío gratis',font=fu(SA,40),fill=NEGRO+(255,),anchor='mm'); d.text((380,795),'30 días de cambio',font=fu(SA,34),fill=NEGRO+(255,),anchor='mm')
    return np.array(im)
ETI=etiqueta()
def colgada(c,cx,y,g):
    s=ETI; h,w=s.shape[:2]; r=math.radians(g); pega(c,s,cx+math.sin(r)*h/2,y+math.cos(r)*h/2,g=g)
def base1(t,k):
    c=FG.copy(); x=W/2-.52*1417*k
    marquesina(c,'invierno  ·  ',250,300,210,t,CREMA,.5); marquesina(c,'INVIERNO  ·  ',560,150,-150,t,CREMA,.26,SR)
    nieve(c,t,False); capa(c,1,x,0,k,.35); return c,x
def s1(t,tt):
    k=mix(1.36,1.14,sal(t/2.2)); c,x=base1(tt,k); destellos(c,B1,x,0,k,t,52); oscurece(c,V1)
    linea(c,'¿Jersey calentito',SR,118,CREMA,1290,t+.25); linea(c,'= jersey aburrido?',SI,132,ORO,1430,t-.35)
    q=(t-1.35)/.32
    if q>0:
        X=np.linspace(520,990,60); trazo(c,np.stack([X,1432+np.sin(X/38)*9-(X-520)*.05],1),q,CREMA,11)
    nieve(c,tt,True); return c
def s2(t,tt):
    k=mix(1.5,1.72,sal(t/1.9)); x=W*.50-.27*1417*k; y=860-.41*1890*k; c=foto(2,x,y,k); oscurece(c,V1)
    a=np.linspace(-2.4,4.35,150); r=1+np.linspace(-.05,.07,150); cx=x+.215*1417*k; cy=y+.33*1890*k
    trazo(c,np.stack([cx+np.cos(a)*265*r,cy+np.sin(a)*345*r],1),sal((t-.2)/.6),ORO,12)
    linea(c,'Hombros',SR,130,CREMA,1290,t-.25); linea(c,'al aire',SI,190,ORO,1450,t-.4); return c
def s3(t,tt):
    k=mix(1.75,1.55,sal(t/1.9)); x=W*.5-.36*1417*k; y=780-.43*1890*k; c=foto(3,x,y,k)
    b=(xx+yy*.45-mix(-500,2300,cl(t/1.1)))/170; c[:]=np.clip(c+(np.exp(-b*b)*62)[...,None]*np.array([1,.94,.8]),0,255).astype(np.uint8)
    destellos(c,B3,x,y,k,t+.15,95); oscurece(c,V1); linea(c,'Brilla',SR,130,CREMA,1290,t-.2); linea(c,'lo justo',SI,190,ORO,1450,t-.35); return c
def s4(t,tt):
    c=FC.copy(); marquesina(c,'no marca  ·  ',430,330,300,t,OROS,.3); marquesina(c,'oversize  ·  ',900,330,-300,t,OROS,.2)
    e=sal(t/.55); h=int(1230*e); y0=170
    if h>4: cv2.rectangle(c,(170,y0),(910,y0+h),(168,158,147),-1)
    k=.69; x=mix(1100,W/2-.5*1417*k+10,sal((t-.12)/.75))-t*14; q=np.zeros_like(c); q[:]=c; capa(q,4,x,y0,k,.3); c[y0:]=q[y0:]
    linea(c,'Ancho, suave',SR,120,NEGRO,1590,t-.45); linea(c,'y no marca',SI,140,OROS,1725,t-.65); return c
def tarjeta(n):
    p=cv2.resize(F[n],(840,1120),interpolation=cv2.INTER_AREA); m=Image.new('L',(840,1120),0); ImageDraw.Draw(m).rounded_rectangle([0,0,839,1119],46,fill=255); return np.dstack([p,np.array(m)])
TA={n:tarjeta(n) for n in (3,5)}
def s5(t,tt):
    c=FO.copy(); nieve(c,tt,False); q=cl((t-.3)/.55); q=q*q*(3-2*q); g=math.pi*q; n=3 if q<.5 else 5; an=max(.02,abs(math.cos(g))); s=TA[n]; h,w=s.shape[:2]; pe=.09*math.sin(g)
    cx,cy=W/2,820; a=w/2*an; z=mix(.94,1.04,t/1.7); D=np.float32([[cx-a*z,cy-h/2*z*(1+pe)],[cx+a*z,cy-h/2*z*(1-pe)],[cx+a*z,cy+h/2*z*(1-pe)],[cx-a*z,cy+h/2*z*(1+pe)]])
    p=cv2.warpPerspective(s,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),D),(W,H)); al=p[...,3:4].astype(np.float32)/255; c[:]=(c*(1-al)+p[...,:3]*al*(1-.35*math.sin(g))).astype(np.uint8)
    linea(c,'Bonito hasta',SR,120,CREMA,1500,t-.35); linea(c,'por detrás',SI,150,ORO,1640,t-.55); nieve(c,tt,True); return c
def s6(t,tt):
    k=mix(1.14,1.36,cl((t-.2)/3)**1.4); c,x=base1(tt,k); destellos(c,B1,x,0,k,t,52); oscurece(c,V2)
    y=mix(-1150,420,sal(t/.6)); y+=0; g=15*math.exp(-1.25*t)*math.cos(5.2*t); f=cl((t-2.75)/.35)
    colgada(c,W/2,y-1700*f*f,g)
    q=cl((t-.8)/.35)
    if q>0: pega(c,PIL,W/2,1400,mix(.6,1,reb(q))*(1+.028*math.sin(t*7)),a=cl(q*2)*(1-f))
    linea(c,'inesolmedo.com',SA,44,CREMA,1510,t-1.1 if f<=0 else -1); nieve(c,tt,True); return c
ESC=[(s1,2.3),(s2,1.8),(s3,1.8),(s4,2.2),(s5,1.7),(s6,3.2)]
def cortina(c,q):
    """banda dorada en diagonal que tapa el cambio de plano: q de -1 a 1"""
    d=xx+(yy-H/2)*.35; b=mix(-900,W+900,(q+1)/2); m=np.abs(d-b)<640; c[m]=ORO; m2=np.abs(d-b-700)<34; c[m2]=NEGRO
def tramo(j):
    e,(fn,s)=j,ESC[j]; t0=sum(v for _,v in ESC[:j]); N=round(s*FPS); L=4
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'{T}t{j}.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
        c=fn(i/FPS,t0+i/FPS)
        if j>0 and i<L: cortina(c,(i+.5)/L)
        if j<len(ESC)-1 and i>=N-L: cortina(c,(i-N+.5)/L)
        p.stdin.write(c.tobytes())
    p.stdin.close(); p.wait(); return j
if __name__=='__main__':
    with Pool(4) as P: list(P.imap_unordered(tramo,[5,0,3,4,1,2]))
    open(T+'l.txt','w').write(''.join(f"file '{T}t{j}.mp4'\n" for j in range(len(ESC))))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',T+'l.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-movflags','+faststart','zaira-animado-9x16.mp4'],check=True)
