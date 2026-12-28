from ad import *
def acts(t,i,v):
    return {'red':[dict(mood='smile',L=(75,0,75),R=(75,0,75)),dict(mood='fear',look=(0,.8),L=(120,20,40),R=(120,20,40)),dict(mood='smile',look=(0,.8)),dict(mood='smile',look=(0,.8),L=(160,20,10),R=(160,20,10),z=hop(t,3,.15)),dict(mood='flat',look=(0,0)),dict(mood='mad',look=(.8,0),R=(95,-10,20)),dict(mood='smile')][i],
        'gran':dict(hide=i<4,mood='smug' if i<6 else 'smile',look=(-.7,0) if i==5 else (0,0),L=(70,-12,80),R=(70,-12,80),z=-2.6*(1-ease(v/.3)) if i==4 else 0)}
Ad('crimerev',["In my game, every crime gets reviewed.","Four critics. Out of ten. No mercy.","Nine for the plan. Ten for the idea.","And that is a masterpiece. I am a genius.","Then my grandma tried it.","She got ten, ten, ten and ten. On her first try.","Full game and free demo on itch dot io."],['CRIMES, BUT','WITH REVIEWS'],(1,),{'red':(RED,-.75,-.4,.35,0,1.1),'gran':(GRAN,1.05,-.6,.2,-8,1.0)},room('#7a4a5a','#5a4032'),
  {1:('rev',2,7,280),2:('rev',20,10,280),3:('rev',45,22,620)},acts,('titulo',8,.17),gaps=[.2,.2,.2,.35,.25,.25,0],sfx=lambda m,T:([m.put(tone([f,f*2],.5,4),T[3]+i*.08,.3) for i,f in enumerate((523,659,784,1047))],popsfx(m,T[4],300),sting(m,T[5]+1.6))).go()
