# composite render over a painted night sky, add title
import cv2, numpy as np, sys, cairocffi as C
def sky(w,h,top=(16,20,52),bot=(92,74,128),moon=(.86,.2,.05),stars=160,seed=3):
    k=np.linspace(0,1,h)[:,None,None]**1.1; a=np.array(top,float); b=np.array(bot,float); im=np.repeat(a*(1-k)+b*k,w,1); r=np.random.default_rng(seed)
    L=np.zeros((h,w),np.float32)
    for _ in range(stars): x,y=r.integers(0,w),int(r.random()**1.4*h*.55); cv2.circle(L,(int(x),y),int(r.choice([1,1,1,2])),float(r.uniform(.3,1)),-1,cv2.LINE_AA)
    if moon: mx,my,mr=int(moon[0]*w),int(moon[1]*h),int(moon[2]*w); g=np.zeros_like(L); cv2.circle(g,(mx,my),mr,1.,-1,cv2.LINE_AA); G=cv2.GaussianBlur(cv2.resize(g,(w//4,h//4)),(0,0),mr/3); im+=cv2.resize(G,(w,h))[...,None]*np.array([90,90,110]); im=im*(1-g[...,None])+g[...,None]*np.array([248,238,212]); 
    im+=L[...,None]*np.array([230,230,255]); return np.clip(im,0,255)
def comp(png,bg):
    q=cv2.imread(png,-1).astype(np.float32); 
    if q.dtype!=np.float32 or q.max()>300: q/=257
    a=q[...,3:]/255; f=q[...,2::-1]; return f*1+(bg*(1-a)) if False else f*a+bg*(1-a)
