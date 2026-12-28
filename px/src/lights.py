from play import *
# a wall of server lights drifts out of phase and lines up again (every lamp has its own whole number of beats per loop)
NX,NY=12,20; TT=12.0; END=15.5
SKU=['............','............','...XXXXXX...','..XXXXXXXX..','.XXXXXXXXXX.','.X...XX...X.','.X...XX...X.','.X...XX...X.','.XXXX..XXXX.','..XXX..XXX..','...XXXXXX...','...X.XX.X...','...X.XX.X...','............']
def build():
    box(0,1.0,-1,12,.2,14,mat('#171b28',.6),0); box(0,.55,0,5.0,.8,8.7,mat('#2a3042',.4),.1); grp(); [box(0,.12,.18+i*.42,4.7,.04,.38,mat('#39415a',.45),.03) for i in range(NY)]; grp(); L=[]
    pal=['#5dff8a','#6df0b0','#5dc8ff','#8a9bff','#ff7ac8','#ff6a5a','#ffb02e','#ffe05a']
    for j in range(NY):
        for i in range(NX):
            c=pal[int((j/NY)*len(pal))]
            with rig(-2.05+i*.373,.06,.37+j*.42) as a: box(0,0,-.11,.25,.06,.22,mat(c,.4,2.4),.03)
            L.append((a,i,j))
    box(0,.1,.0,4.75,.03,8.6,mat('#1d2230',.5),0) if 0 else None; area(-4,-7,8,4,700,'#aab8ff',(0,0,4)); area(4,-6,2,4,350,'#ffb890',(0,0,3))
    def upd(t):
        cam((.7,-20,4.9),(0,0,4.35),8.9)
        for a,i,j in L:
            n=8+j; x=(t/TT*n)%1; p=(x*NX); on=(i-p)%NX<4 if t<TT else (int((t-TT)*8)%2==0 if t<TT+.5 else SKU[19-j][i]=='X' if 19-j<len(SKU) else False); a.show(on)     # each row runs its own number of laps
    return upd
def lab(d,t,p):
    if t<2.6: tag(d,135,40,'240 LIGHTS.','WAIT FOR IT.')
def sound(m):
    pent=[0,3,5,7,10]
    for j in range(20):
        n=8+j; f=130.8*2**((pent[j%5]+12*(j//5))/12)
        for k in range(n): m.put(tone([f,f*2.003],.35,9),k*TT/n,.12 if j else .2,(j-10)/14)
    m.put(tone([262,330,392,523,784],2.4,1.6),TT+.5,.6); m.put(thud(48,1.0,4),TT+.5,1.4)
    for q in(0,TT/2,TT-.05): m.put(thud(65,.7,6),min(q,TT-.6) if q else 0,.7)
ENDY[0]=350
main('lights',[Shot(END,build,lab)],sound,ws=.35,world='#22284a',pal=72)
