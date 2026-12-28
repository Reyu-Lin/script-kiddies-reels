# shared frame for cutaway films
from toon import *
def cut(back='#4a6691',h=8.6,w=4.6,wall='#8a93a8',bg='#2a2440'):
    box(0,2.2,-9,18,.2,20,mat(bg,.95),0); box(0,1.0,-h/2,w,.3,h,mat(back,.7),.05); grp(); m=hatch(wall); [box(s*(w/2+.02),.4,-h/2,.4,1.4,h,m,.03) for s in(-1,1)]; box(0,.4,h/2-.2,w,1.4,.42,m,.03); box(0,.4,-h/2-.2,w,1.4,.42,m,.03); grp()
def L(d,t,p,rows):
    "rows: (t0,t1,x,y,line1,line2,anchor key or None)"
    for a,b,x,y,q,r,k in rows:
        if a<t<b: tag(d,x,y,q,r,p.get(k) if k else None,seg(t,a,a+.5))
