"""Finds the box the car ever occupies across the 360 original renders:  python3 tools/scan.py <folder of N.png>"""
import numpy as np, json, sys
from PIL import Image
from multiprocessing import Pool
SRC=sys.argv[1]
def bb(n):
    a=np.asarray(Image.open(f'{SRC}/{n}.png').getchannel('A')); ys,xs=np.where(a>4); return (int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
if __name__=='__main__':
    with Pool(2) as p: B=p.map(bb,range(1,361),chunksize=8)
    box=(min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B)); print('union over all 360:',box)
