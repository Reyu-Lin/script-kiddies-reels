import sys; A0=sys.argv[:]; from film import *
T={'train':('g_train',['WHO STOLE THE COMPUTER?'],['COMPUTER'],[215],96,420,'who_stole_the_computer'),'lineup':('f_lineup',['WHO HACKED THE POLICE?'],['HACKED'],[190],102,0,'who_hacked_the_police'),'cafe':('f_cafe',['WHO CUT THE INTERNET?'],['CUT'],[205],106,0,'who_cut_the_internet')}
for k,(n,l,h,y,z,g,o) in T.items():
    bg=sky(1080,1920,moon=None); A,B=[base(f'{n}{c}.png',bg,l,h,y,z,grad=g) for c in 'RB']; film(A,B,f'{o}.mp4',wav=f'a_{k}_n.wav')
