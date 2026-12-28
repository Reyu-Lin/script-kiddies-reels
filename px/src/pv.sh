#!/bin/bash
# preview: name times rows
cd /home/claude/px; rm -f out/$1_prev.png /tmp/$1.png; python3 $1.py $2 2>&1 | grep -E "frames|Error|line [0-9]" | grep -v CUEW
python3 - $1 ${3:-2} <<'P'
import cv2,sys,numpy as np
i=cv2.imread(f'out/{sys.argv[1]}_prev.png'); r=int(sys.argv[2]); n=i.shape[1]//540; c=-(-n//r); i=np.pad(i,((0,0),(0,(c*r-n)*540),(0,0))); cv2.imwrite(f'/tmp/{sys.argv[1]}.png',np.vstack([i[:,540*c*j:540*c*(j+1)] for j in range(r)]))
P
