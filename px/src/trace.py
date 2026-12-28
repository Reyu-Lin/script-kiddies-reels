from play import *
# the cop follows the hacker's cable around the world. it ends in his own office.
ST=[('THAILAND','#e0a83a'),('ICELAND','#6fb0d0'),('BRAZIL','#5aa85a'),('A LAUNDROMAT','#c98ab0'),('YOUR OFFICE','#5a6a9a')]
def s():
    for i,(n,c) in enumerate(ST):
        x=20*i; box(x,2.02,-1,19,.1,16,mat(c,.9,bump=2),0); box(x,0,-1.1,19.9,12,1.1,mat(['#c9a878','#dfe8ee','#7a5a3a','#c9ced4','#5a4a42'][i],.8,bump=3),0); warm(1.1,x)
        tube([(x-10,-1.2,.09)]+[(x-10+k*2,-1.2+.25*math.sin(k*2.1+i),.09) for k in range(1,10)]+[(x+10,-1.2,.09)] if i<4 else [(x-10,-1.2,.09),(x-4,-1.1,.09),(x-1,-1.3,.09),(x+.6,-1.0,.09),(x+1.0,-.4,.09),(x+1.2,.6,1.3)],.09,mat('#e0364a',.45)); grp()
    # props
    cyl(1.6,1.0,0,.18,3.2,mat('#a8763a',.8),.12); [tube([(1.6,.9,3.2),(1.6+dx*.5,.8,3.2+h),(1.6+dx,.7,3.2+h*.55),(1.6+dx*1.25,.65,3.2-.35+h*.2)],.13,mat('#4aa04a',.7)) for dx,h in((-1.2,.5),(-.7,.85),(.1,1.0),(.8,.8),(1.2,.45))]; [sph(1.5+i*.2,.75,3.05,.13,mat('#7a4a28',.6)) for i in range(2)]; sph(-1.7,1.6,4.6,.55,mat('#ffd24a',.4,2)); grp()
    [cyl(20+x,1.4,0,r,h,mat('#f4f8fb',.8),.02) for x,r,h in((1.4,1.3,3.4),(-1.6,1.0,2.4))]; sph(21.6,.3,.5,.5,mat('#ffffff',.7)); sph(21.6,.3,1.2,.36,mat('#ffffff',.7)); sph(21.6,.3,1.7,.26,mat('#ffffff',.7)); cyl(21.6,.02,1.7,.05,.3,mat('#ff8a2a',.5),.01,rot=(90,0,0)); [sph(21.6+e*.09,.06,1.77,.035,mat(INK)) for e in(-1,1)]; grp()
    [cyl(40+x,1.3,0,.2,4.2,mat('#6a4a2a',.8),.16) for x in(-1.7,1.7)]; [sph(40+x,1.2,z,r,mat('#3a8a4a',.8),(1,.5,.8)) for x,z,r in((-1.7,4.3,1.0),(1.7,4.4,1.1),(0,5.0,.9))]; grp()
    for i in range(3): box(60-1.7+i*1.7,1.3,0,1.5,1.1,1.9,mat('#f4f6f8',.4),.08); cyl(60-1.7+i*1.7,.72,.95,.5,.08,mat('#3a4a5a',.2,.1),rot=(90,0,0)); tube([(60-1.7+i*1.7+.55*math.cos(a),.7,.95+.55*math.sin(a)) for a in[k*.35 for k in range(18)]],.06,mat('#c9ced4',.3,0,.6),cyclic=True); grp()
    deskpc(81.3,.8,0,w=1.8,k=4.0); frame(78.6,1.95,4.0,1.1,1.3,'#ffcf3a'); grp()
    return {}
A=lambda i:((20*i+.9,-19,4.6),(20*i,0,2.95),7.6)
def wk(i): return {'cop':lambda v:dict(x=20*i-2.6+2.4*v,mood='mad',look=(.7,-.7),walk=5,rz=55,L=(70,20,30),R=(70,20,30),lean=8)}
def bt(i,d=2.0): return dict(d=d,cam=A(i),cap=(f'CLUE {i+1}: '+ST[i][0],),cy=100 if i==0 else 44,pose=wk(i),sfx=lambda m,t:([m.put(thud(120,.08,26),t+j*.26,.7) for j in range(int(d/.26))],popsfx(m,t,360+50*i,.3)))
B=[bt(0,2.3),bt(1),bt(2),bt(3),
 dict(d=2.3,cam=A(4),pose={'cop':lambda v:dict(x=80-2.6+2.3*min(1,v/1.3),mood='mad' if v<1.3 else 'fear',look=(.7,-.7) if v<1.3 else (.8,0),walk=5 if v<1.3 else 0,rz=55 if v<1.3 else 25,wide=1 if v<1.3 else 1.2)},cap=('CLUE 5: ...',),cy=44,sfx=lambda m,t:sting(m,t+1.4)),
 dict(d=2.2,cam=((80.4,-17,4.4),(79.9,0,3.1),4.8),say=('cop',['THIS IS','MY COMPUTER.']),pose={'cop':dict(x=79.7,mood='fear',look=(.8,.1),wide=1.1)},y=44),
 dict(d=2.8,cam=((80.4,-17,4.4),(79.9,0,3.1),4.8),say=('cop',['I NEED','A LAWYER.']),pose={'cop':dict(x=79.7,mood='sad',look=(0,0),L=(120,-10,60),R=(120,-10,60))},y=44)]
Play('trace',['TRACING','THE HACKER'],{'cop':(COP,0,-.5,0,0,1.0)},s,B,('sotano2',12,.17),endy=356,hl=(1,),ty=26,tdur=2.25).go()
