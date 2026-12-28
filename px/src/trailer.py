from ad import *
def acts(t,i,v):
    return {'kid':[dict(mood='flat',look=(0,0)),dict(mood='mad',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='sad',look=(.6,.3)),dict(mood='smug',look=(0,.8),R=(140,14,30)),dict(mood='smug',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='fear',look=(0,.8),wide=1.2,L=(150,20,20),R=(150,20,20)),dict(mood='smile',look=(0,0),R=(80,20,60),L=(80,20,60)),dict(mood='smile',look=(0,0))][i]}
def ex(): area(0,-4,7,3,900,'#ffd9a0',(0,0,2)); return {}
Ad('trailer',["In a world of dial-up internet...","One man. One basement.","One very slow modem.","He needs a plan.","He needs a crew.","And he needs to pay the rent.","This winter! Or, whenever you want. It's already out.","Full game and free demo on itch dot io."],['THE MOST DRAMATIC','TRAILER OF 1995'],(1,),{'kid':(KID,0,-.3,.35,0,1.2)},room('#3a3450','#3a2f2a',ex),
  {1:('live',0,20,430),3:('pc',30,40,1130),4:('unit',10,30,350),5:('pc',0,8,640)},acts,('tension',0,.3),gaps=[.5,.5,.5,.35,.35,.4,.5,0],speed=.9,sfx=lambda m,T:([m.put(thud(42,1.6,3),T[i]-.12,1.5) for i in range(6)],m.put(edge(tone([220,185],.8,2)),T[6]-.3,.3))).go()
