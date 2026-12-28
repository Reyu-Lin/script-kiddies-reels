from ad import *
def ex():
    with at(-1.45,.75,.35,18,3.1): sofa(1.0,'#8f4f6a')
    with at(1.6,.9,.35,0,3.2): plant(0,0,0,1)
    return {}
def acts(t,i,v):
    k=dict(R=(100,-25,95),L=(100,-25,95))
    return {'gran':[dict(mood='smile',**k),dict(mood='smile',look=(0,.8),R=(140,14,30)),dict(mood='flat',look=(0,.8),R=(60+30*math.sin(t*6),14,40)),dict(mood='smile',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='smile',L=(120,-10,60),R=(120,-10,60)),dict(mood='flat',look=(.7,.4)),dict(mood='smug',look=(0,0),**k)][i]}
Ad('granad',["My grandson says he works in computers.","He does it in my basement.","All day long, he moves these little bars up and down.","And then the newspaper gives him a ten!","I am so proud.","I do wonder why the police keep calling.","Full game and free demo on itch dot io."],['MY GRANDSON WORKS','IN COMPUTERS'],(1,),{'gran':(GRAN,0,-.4,.35,0,1.2)},room('#c98a5a','#6a4a38',ex),
  {1:('live',20,14,560),2:('pc',30,26,1130),3:('rev',20,22,280)},acts,('sotano2',6,.14),gaps=[.25,.2,.2,.35,.45,.6,0],voice='bf_isabella',speed=.98,sfx=lambda m,T:(sting(m,T[6]-.35),)).go()
