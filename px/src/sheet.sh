#!/bin/bash
# several previews in one image: sheet.sh scale name name ...
s=$1; shift; python3 - $s "$@" <<'P'
import cv2,numpy as np,sys
k=float(sys.argv[1]); a=[cv2.resize(cv2.imread(f'/tmp/{n}.png'),None,fx=k,fy=k,interpolation=cv2.INTER_AREA) for n in sys.argv[2:]]; w=max(i.shape[1] for i in a); cv2.imwrite('/tmp/x.png',np.vstack([np.pad(i,((0,0),(0,w-i.shape[1]),(0,0))) for i in a]))
P
