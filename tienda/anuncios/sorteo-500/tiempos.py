import json,subprocess,numpy as np
SR=48000;t=.05;out=[];tr=np.zeros(SR*40,np.float32)
for i in range(6):
    w=json.load(open(f'l{i}.json'))
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'l{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=max(0,w[0][0]-.03);e=w[-1][1]+.06
    seg=a[int(s*SR):int(e*SR)].copy();n=400;seg[:n]*=np.linspace(0,1,n);seg[-n:]*=np.linspace(1,0,n)
    k=int(t*SR);tr[k:k+len(seg)]+=seg
    out.append({'t0':t,'t1':t+e-s,'w':[[x-s+t,y-s+t,z] for x,y,z in w]});t+=e-s+(.1 if i<5 else .12)
tr=tr[:int(t*SR)];tr/=abs(tr).max()/.9
np.save('voz.npy',tr);json.dump({'dur':t,'l':out},open('t.json','w'),ensure_ascii=False)
open('t.js','w').write('window.T='+json.dumps({'dur':t,'l':out},ensure_ascii=False))
print('dur',t);[print(round(l['t0'],2),round(l['t1'],2),' '.join(f"{z}@{x:.1f}" for x,y,z in l['w'])) for l in out]
