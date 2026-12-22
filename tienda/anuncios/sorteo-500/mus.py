import numpy as np,json,subprocess,wave
SR=48000;d=json.load(open('t.json'));N=int(d['dur']*SR);t=np.arange(N)/SR;rng=np.random.default_rng(3)
m=np.zeros(N+SR*3);beat=d['dur']/52   # el bucle musical cuadra con el del vídeo
f=lambda n:440*2**((n-69)/12)
def nota(n,dur,v,p=6):
    x=np.arange(int(dur*SR))/SR;return v*(np.sin(2*np.pi*f(n)*x)+.35*np.sin(4*np.pi*f(n)*x)*np.exp(-3*x)+.12*np.sin(6*np.pi*f(n)*x)*np.exp(-6*x))*np.exp(-p*x/dur)*np.minimum(1,x*200)
def put(s,a):
    k=int(a*SR);e=min(len(m),k+len(s));m[k:e]+=s[:e-k]
A=[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]]
for b in range(52):
    a=A[(b//4)%4];q=b*beat
    if b%4==0:
        for n in a:put(nota(n,beat*4,.10,3),q)
        put(nota(a[0]-12,beat*3,.26,3),q)
    for h in(0,.5):put(nota(a[(b*2+int(h*2))%4]+12,beat*1.2,.11),q+h*beat)
    x=np.arange(int(.22*SR))/SR;put(.42*np.sin(2*np.pi*(48*x+9*(1-np.exp(-28*x))))*np.exp(-16*x),q)
    if b%2:
        x=np.arange(int(.13*SR))/SR;put(.07*rng.standard_normal(len(x))*np.exp(-34*x),q)
    x=np.arange(int(.04*SR))/SR;put(.025*np.diff(rng.standard_normal(len(x)+1))*np.exp(-90*x),q+beat/2)
m[:len(m)-N]+=m[N:];m=m[:N]/abs(m).max()
v=np.load('voz.npy')[:N];v=np.pad(v,(0,N-len(v)))
fx=np.zeros(N)
L=d['l'];g=lambda l,w:[k[0] for k in L[l]['w'] if k[2]==w][0]
for a in [l['t0']-.05 for l in L[1:]]+[g(1,'vestidos'),g(1,'botas'),g(1,'pijamas')]:
    x=np.arange(int(.22*SR))/SR;w=np.convolve(rng.standard_normal(len(x)),np.ones(14)/14,'same')*np.sin(np.pi*x/.22)**2*.16;k=max(0,int((a-.12)*SR));fx[k:k+len(w)]+=w[:N-k]
for i,a in enumerate([g(3,'dale'),g(3,'comenta'),g(3,'sube'),g(4,'treinta')]):
    x=np.arange(int(.35*SR))/SR;w=.13*np.sin(2*np.pi*f(81+2*i)*x)*np.exp(-13*x);k=int(a*SR);fx[k:k+len(w)]+=w
env=np.convolve(abs(v),np.ones(4800)/4800,'same');du=1-.6*np.clip(env*9,0,1)
for n,s in(('con',v+.24*m*du+fx),('sin',v+fx)):
    s=np.clip(s/max(1,abs(s).max()/.97),-1,1)
    w=wave.open(n+'.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((s*32767).astype('<i2').tobytes());w.close()
