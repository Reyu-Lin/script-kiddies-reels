import sys; from film import *
def fixbox(im): im[1326:1346,604:642]=im[1347:1348,606:607]; return im
k=sys.argv[1]
if k=='hacker':
    bg=sky(1080,1920,moon=(.93,.215,.036)); A,B=[base(f'h{c}.png',bg,['WHO IS THE HACKER?'],['HACKER'],[205],128,patch=f'h{c}t.png') for c in 'RB']; A=fixbox(A);B=fixbox(B); film(A,B,'o_hacker.mp4',wav='a_hacker_n.wav')
if k=='snitch':
    bg=sky(1080,1920,moon=None); A,B=[base(f's{c}.png',bg,['WHO CALLED THE POLICE?'],['POLICE'],[160],102,grad=420) for c in 'RB']; film(A,B,'o_snitch.mp4',rain=(0,660),wav='a_snitch_n.wav')
if k=='plug':
    bg=sky(1080,1920,moon=None); A,B=[base(f'p{c}.png',bg,['WHICH PLUG IS THE SERVER?'],['SERVER'],[190],92,grad=420) for c in 'RB']; film(A,B,'o_plug.mp4',wav='a_plug_n.wav')
if k=='cop':
    bg=sky(1080,1920,moon=None); A,B=[base(f'c{c}.png',bg,['ONE OF THEM IS A COP'],['COP'],[195],122,grad=420) for c in 'RB']; film(A,B,'o_cop.mp4',wav='a_cop_n.wav')
