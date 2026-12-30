# 横などから見て, その画素に見えている束の名前: python3 dare.py 角度 "x0,y0,x1,y1(tonariの枠)" "px,py;.."(0..1)   番号は作る時の順
import sys,json,numpy as np;from nui import *
import re
a=np.radians(float(sys.argv[1]));b=list(map(float,sys.argv[2].split(',')));T=1.62
