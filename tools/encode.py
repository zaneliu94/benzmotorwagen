"""Makes the page's frames from the original renders (benz3/N.png on the master branch: 1920x1440 with transparency).
Each frame is put on white and cut to one box, the same for all 360 so they line up: the box the car ever occupies, widened to a
60-pixel grid so that every size below comes out in whole pixels and the sizes sit exactly over one another.

  size   picture     as wide as a whole frame of   used
  f/s    675x475      800                          first, for every angle, so the car can be turned at once
  f/m    972x684     1152                          the working size on phones
  f/l    1296x912    1536  (today's frames)        the working size on larger screens
  f/x    1620x1140   1920  (the renders' own)      only for the angle the car rests at, on screens that can show it

Against the original renders the f/l frames measure 40.7 dB; today's JPEGs, at the same size, 36.7 dB. They are a third of the bytes.
"""
import os, sys
from PIL import Image
from multiprocessing import Pool
SRC=sys.argv[1]; OUT=sys.argv[2]
BOX=(180,60,1800,1200)                       # of 1920x1440. The car's own box over all 360 frames is (235,120)-(1741,1161): see work/scan.py
SIZES=(('s',(675,475),78),('m',(972,684),82),('l',(1296,912),82),('x',(1620,1140),84))
def one(n):
    m=Image.open(f'{SRC}/{n}.png'); w=Image.new('RGB',m.size,(255,255,255)); w.paste(m,mask=m.getchannel('A')); c=w.crop(BOX)
    for k,size,q in SIZES: (c if size==c.size else c.resize(size,Image.LANCZOS)).save(f'{OUT}/f/{k}/{n}.webp',format='WEBP',quality=q,method=6)
    return n
if __name__=='__main__':
    for k,_,_ in SIZES: os.makedirs(f'{OUT}/f/{k}',exist_ok=True)
    with Pool(2) as p:
        for k,n in enumerate(p.imap_unordered(one,range(1,361),chunksize=4)):
            if k%120==119: print(k+1,flush=True)
    for k,_,_ in SIZES:
        s=[os.path.getsize(f'{OUT}/f/{k}/{n}.webp') for n in range(1,361)]; print(k,'total %.1f MB, mean %.1f KB, max %.1f KB'%(sum(s)/1e6,sum(s)/360/1e3,max(s)/1e3))
