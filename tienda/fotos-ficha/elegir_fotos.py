import json,numpy as np
from concurrent.futures import ProcessPoolExecutor as T
from PIL import Image,ImageDraw,ImageFilter
P=sum((json.load(open(f'pj{i}.json'))['products'] for i in range(1,5)),[])
G=[p for p in P if len(p['images'])>20]
R_=lambda a,b:list(range(a,b+1))
MAN={'Tania':R_(6,14)+[23,24],'Andrina':[23,29],'Indiana':[9,10,25,26,27],'Adaline':R_(0,3)+R_(18,21),'Gia':[6,8,16]+R_(46,53),'Pilar':[18]}
def feat(i):
    o=Image.open(f'im/{i}.jpg')
    A=o.convert('RGBA');W,Hh=A.size;cs=[A.getpixel(c) for c in((2,2),(W-3,2),(2,Hh-3),(W-3,Hh-3))]
    flat=any(c[3]<40 for c in cs) or all(c[1]>c[0]+30 and c[1]>c[2]+20 for c in cs) and max(abs(cs[0][k]-c[k]) for c in cs for k in range(3))<12
    L=np.asarray(A.convert('RGB').crop((int(W*.4),int(Hh*.38),int(W*.6),int(Hh*.62))).convert('LAB').resize((20,24)),float).reshape(-1,3)
    col=np.median(L,0)
    im=o.convert('RGB');r=im.width/im.height
    a=np.asarray(im.resize((60,90)),float)/255
    bg=np.concatenate([a[:25,:7].reshape(-1,3),a[:25,-7:].reshape(-1,3)])
    g=np.asarray(im.convert('L').resize((60,90)).filter(ImageFilter.GaussianBlur(2)).resize((12,18)),float)
    g=(g-g.mean())/(g.std()+1e-6)
    m=np.abs(a-bg.mean(0)).sum(2)>.25
    cob=m.mean();sat=(a.max(2)-a.min(2))
    return i,g.ravel(),np.r_[bg.mean(0),bg.std(0)],cob,bool(flat),col
if __name__=='__main__':
    ids=[i['id'] for p in G for i in p['images']]
    with T() as e:F={x[0]:x[1:] for x in e.map(feat,ids,chunksize=40)}
    def d(a,b):
        A,B=F[a],F[b]
        return np.sqrt(((A[0]-B[0])**2).mean())+1.2*np.abs(A[1]-B[1]).sum()/3+.8*abs(A[2]-B[2])
    out={};AJ=[]
    for p in G:
        L=[i['id'] for i in p['images']];vs=[]
        for v in p['variants']:
            f=v.get('featured_image')
            if f and f['id'] not in vs:vs.append(f['id'])
        pos=sorted(L.index(x) for x in vs)
        if len(pos)<2:gr=[(0,list(range(len(L))))]
        else:
            b=[0]+pos[1:]+[len(L)];gr=[(pos[k],list(range(b[k],b[k+1]))) for k in range(len(pos))]
        n=len(gr);q=8 if n==1 else 5 if n<=3 else 4 if n<=6 else 3
        res=[]
        C=lambda k:F[L[k]][4]*np.array([.6,1,1])
        def ajeno(x,m):
            return x in MAN.get(p['title'].split(' ·')[0],())
            a=np.linalg.norm(C(x)-C(m));b=min(np.linalg.norm(C(x)-C(z)) for z,_ in gr if z!=m)
            return a>28 and b<a*.55
        for m,g in gr:
            s=[m];R=[x for x in g if x!=m and not F[L[x]][3]];aj=[x for x in R if ajeno(x,m)];AJ.append((p['title'][:20],aj)) if aj else 0;R=[x for x in R if x not in aj]
            while len(s)<q and R:
                x=max(R,key=lambda r:min(d(L[r],L[y]) for y in s))
                if min(d(L[x],L[y]) for y in s)<.35:break
                s.append(x);R.remove(x)
            res.append([m]+sorted(s[1:]))
        out[p['handle']]=dict(id=p['id'],n=len(L),g=res)
    json.dump(out,open('sel.json','w'))
    print(sum(sum(map(len,o['g'])) for o in out.values()),max(sum(map(len,o['g'])) for o in out.values()),min(sum(map(len,o['g'])) for o in out.values()))
    print('planas',sum(F[i][3] for i in ids),'ajenas',AJ);print('main plana',[p['title'][:20] for p in G for g in out[p['handle']]['g'] if F[p['images'][g[0]]['id']][3]]);print('min',sorted((min(map(len,out[p['handle']]['g'])),p['title'][:18]) for p in G)[:14])
    H=list(G)
    for s in range(0,len(H),22):
        o=Image.new('RGB',(32*62,22*98),'white');D=ImageDraw.Draw(o)
        for r,p in enumerate(H[s:s+22]):
            x=0;D.text((0,r*98),f"{s+r} {p['title'][:60]} {len(p['images'])}",fill='red')
            for g in out[p['handle']]['g']:
                for k in g:
                    im=Image.open(f"im/{p['images'][k]['id']}.jpg").convert('RGB');im.thumbnail((58,86));o.paste(im,(x,r*98+11));D.text((x+1,r*98+86),str(k),fill='blue');x+=60
                x+=8
        o.save(f'sel{s//22}.png')
