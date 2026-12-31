import sys,importlib,subprocess; sys.path.insert(0,'/home/claude/case'); sys.path.insert(0,'/home/claude/look/v')
name=sys.argv[1]; M=importlib.import_module(name); from PIL import Image
if len(sys.argv)>2:
    for k in sys.argv[2:]: Image.fromarray(M.frame(int(float(k)*M.FPS))).save(f'{name}_{k}.png')
    sys.exit()
import snd2 as P; m=P.Mix(M.T); M.sound(m,P); m.save(f'{name}.wav'); subprocess.run(f'ffmpeg -y -v error -i {name}.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 {name}_n.wav',shell=True,check=True)
p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r {M.FPS} -i - -i {name}_n.wav -vf fps=30 -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -t {M.T} {name}.mp4',shell=True,stdin=subprocess.PIPE)
from multiprocessing import Pool
with Pool(2) as q:
    for f in q.imap(M.frame,range(M.N),4): p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
