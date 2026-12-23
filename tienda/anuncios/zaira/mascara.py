import cv2,numpy as np
S='/tmp/claude-0/s/128268445371/scratchpad/za/'
for n in (1,4,5):
    im=cv2.imread(f'fotos/{n}.jpg'); h,w=im.shape[:2]; k=600/h; p=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); H,W=p.shape[:2]
    lab=cv2.cvtColor(p,cv2.COLOR_BGR2LAB).astype(float)
    # fondo liso: color por fila tomado de los bordes
    izq=lab[:,:12].mean(1);der=lab[:,-12:].mean(1)
    if n!=4: izq=np.repeat(lab[:90,:12].mean((0,1))[None],H,0);der=np.repeat(lab[:90,-12:].mean((0,1))[None],H,0)
    t=np.linspace(0,1,W)[None,:,None];bg=izq[:,None]*(1-t)+der[:,None]*t
    d=np.sqrt((((lab-bg)*np.array([.6,2.2,2.2]))**2).sum(2))
    m=np.full((H,W),cv2.GC_PR_BGD,np.uint8); m[d>16]=cv2.GC_PR_FGD; m[d>38]=cv2.GC_FGD; m[d<6]=cv2.GC_PR_BGD
    m[:int(.12*H),:int(.15*W)]=0;m[:int(.12*H),-int(.15*W):]=0
    if n!=4: m[int(.35*H):,int(.42*W):int(.6*W)]=1
    cv2.grabCut(p,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    a=((m==1)|(m==3)).astype(np.uint8)
    c,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+s[1:,4].argmax()).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5)))
    A=cv2.resize(a.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);A=cv2.GaussianBlur(A,(0,0),3).clip(0,1)
    # bordes con pelo: guiado por la propia foto
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;r=14;b=lambda x:cv2.blur(x,(r,r));mg,ma=b(g),b(A);aa=(b(g*A)-mg*ma)/(b(g*g)-mg*mg+1e-4);A=(b(aa)*g+b(ma-aa*mg)).clip(0,1)
    cv2.imwrite(f'fotos/m{n}.png',(A*255).astype(np.uint8))
    v=(im*A[...,None]+np.array([60,40,200])*(1-A[...,None])).astype(np.uint8);cv2.imwrite(S+f'v{n}.jpg',cv2.resize(v,(480,640)))
cv2.imwrite(S+'masc.jpg',np.hstack([cv2.imread(S+f'v{n}.jpg') for n in (1,4,5)]))
