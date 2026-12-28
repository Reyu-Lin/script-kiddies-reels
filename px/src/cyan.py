from play import *
# the printer refuses to print black without cyan
def s():
    basement('#7a6aa0','#5a4a42'); warm(1.05); box(0,.3,0,4.2,1.8,1.6,mat('#8a5a38',.5,bump=3),.05); grp()
    with rig(0,.2,1.6) as pr: box(0,0,0,3.3,1.7,1.5,mat('#d9cfb8',.5),.14); box(0,-.35,1.45,2.7,.8,.22,mat('#3a3f4b',.4),.06); box(0,-.9,.14,2.0,.1,.12,'#17130f',.02); grp(); f=Face(0,-.88,.88,.95)
    grp(); C=[]
    for i,(c,n) in enumerate((('#22262f',0),('#ffd23a',1),('#ff4d9a',2),('#3ad0ff',3))):
        with rig(-1.5+i*1.0,-1.5,0) as r: box(0,0,.12,.62,.5,.95,mat(c,.4,.05),.08); box(0,-.27,.2,.42,.03,.3,mat('#f7f3ea',.5),.02); feet(.17,l=.1); grp(); q=Face(0,-.3,.78,.36,cheek='#ff8f8f' if c!='#22262f' else None)
        C.append((r,q)); grp()
    return dict(pr=pr,f=f,C=C)
A=((.9,-19,4.8),(0,0,2.75),7.8)
def st(pm='flat',po=0,pl=(0,-.5),cy='flat',k=None):
    def g(v,c):
        c['pr'].set(*(shake(v,.03) if po>1 else (0,0,0))); c['f'].set(pl,pm,(.25+.55*(int(v*9)%2)) if po and v<1.3 else 0,blinks(v))
        for i,(r,q) in enumerate(c['C']):
            hot=i==3; r.show(k is None or i!=k or v<.6); r.set(0,0,hop(v+i*.2,3,.12) if cy=='party' or (hot and cy=='smug') else 0,k=1); q.set((0,.8) if not hot else (0,0),'smile' if i!=3 and cy!='sad' else cy if cy in('smug','flat','sad','fear') else 'smile',0,blinks(v,i))
    return g
pb=lambda L,y=86:(lambda d,v,p:bubble(d,135,y,L,(135,y+len(L)*14+34),u=(v-.1)/(sum(map(len,L))*.045)))
say_=lambda n,f=190:(lambda m,t:blip(m,t+.1,n,f,.45,int(t*7)))
kb=lambda L:(lambda d,v,p:bubble(d,135,432-14*len(L),L,(135,474),u=(v-.1)/(sum(map(len,L))*.045)))
B=[dict(d=2.3,cam=A,fn=st(),draw=kb(['PRINT ONE PAGE.','BLACK TEXT.']),sfx=say_(8,300)),
 dict(d=2.0,cam=A,fn=st('smug',1,(0,0)),draw=pb(['NO CYAN.']),sfx=say_(3)),
 dict(d=2.0,cam=A,fn=st('flat'),draw=kb(['IT IS BLACK TEXT.']),sfx=say_(6,300)),
 dict(d=2.2,cam=A,fn=st('smug',1,(0,0),'smug'),draw=pb(['BLACK IS JUST','SAD CYAN.']),sfx=say_(7)),
 dict(d=2.4,cam=((-.2,-17,3.4),(0,0,2.2),5.4),fn=st('smug',0,(.6,-.8),'smug'),cap=('NEW CYAN: $64.99','NEW PRINTER: $59.99'),sfx=lambda m,t:m.put(tone([880,1320],.3,6),t+.5,.3)),
 dict(d=2.2,cam=A,fn=st('fear',2,(0,0),'party'),draw=kb(['OK. NEW PRINTER.']),sfx=lambda m,t:(say_(6,300)(m,t),sting(m,t+1.2))),
 dict(d=2.4,cam=A,fn=st('sad',1,(0,0)),draw=pb(['...FOUND SOME CYAN.']),sfx=lambda m,t:(say_(7,170)(m,t),ding(m,t+1.4)))]
Play('cyan',['EVERY PRINTER','SINCE 1995'],{},s,B,('oficina3',12,.16),hl=(1,),ty=30,tdur=2.3).go()
