"""Builds index.html from tools/template.html: fills in the box the car sits in, the opening turn's pictures, a tiny first picture
(inline, so the car is on screen before anything else has been fetched) and the ZL mark (inline, as a mask).

    python3 tools/build.py

Needs Pillow. The frames in f/ must already be there (tools/encode.py makes them)."""
import base64, io, os, shutil, math
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); SITE=os.path.join(HERE,'..')
BOX=(180,60,1800,1200); FW,FH=1920,1440; N=360; START,REST=134,70
pic=lambda pos: ((round(pos)%N)+N)%N+1
# The opening turn, sixtieth of a second by sixtieth: 64 degrees in about 0.8 s, from the side view down into the resting view. It gathers speed over 0.45 s, then slows at a steady
# rate all the way to rest. With one picture a degree, a turn that creeps to a stop (an eased curve's long tail) shows its last pictures
# one at a time, a fifth of a second apart, which reads as stutter; slowing steadily, it is never slow for long.
RAMP,COAST,DECEL=0.45,0.32,500.0              # seconds to reach full speed; then it is let go exactly as a flung car is (the page's COAST and DECEL)
def turn(v):
    out=[]; x=0.0; t=0.0; dt=1/60; sp=0.0
    while True:
        t+=dt
        if t<RAMP: u=t/RAMP; sp=v*u*u*(3-2*u)       # the speed rises on a smooth step, with no jolt at either end of the rise
        else:
            dec=max(sp/COAST,DECEL)*dt               # the fling's own slowing: in proportion to its speed while fast, 500 degrees a second each second once slow
            if sp<=dec: break
            sp-=dec
        x+=sp*dt; out.append(x)
    return out
lo,hi=10.0,2000.0
for _ in range(60):
    v=(lo+hi)/2
    if turn(v)[-1]<abs(REST-START): lo=v
    else: hi=v
tr=turn(v); D=len(tr); k=abs(REST-START)/tr[-1]
OPEN=[round(START+(1 if REST>START else -1)*x*k) for x in tr]; OPEN[-1]=REST; first=pic(START)
HEAD=TAIL=D                                   # every picture of the turn comes at the working size
seq=OPEN; spin=sorted(set(pic(x) for x in OPEN))
im=Image.open(f'{SITE}/f/s/{first}.webp').convert('RGB'); SIZES=[[k,Image.open(f'{SITE}/f/{k}/{first}.webp').width] for k in 'smlx']
b=io.BytesIO(); im.resize((96,round(96*im.height/im.width)),Image.LANCZOS).save(b,format='WEBP',quality=30,method=6); lqip='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
m=Image.open(f'{HERE}/zl-mark.png').convert('LA').resize((96,96),Image.LANCZOS); b=io.BytesIO(); m.save(b,format='PNG',optimize=True); mark='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
bx,by,bw,bh=BOX[0]/FW,BOX[1]/FH,(BOX[2]-BOX[0])/FW,(BOX[3]-BOX[1])/FH
v={'__FIRST__':first,'__REST__':pic(REST),'__MARK__':mark,'__LQIP__':lqip,'__BGX__':round(bx/(1-bw)*100,3),'__BGY__':round(by/(1-bh)*100,3),'__BGW__':round(bw*100,4),'__BGH__':round(bh*100,4),
   '__BOXX__':round(bx*100,4),'__BOXY__':round(by*100,4),'__BX__':round(bx,6),'__BY__':round(by,6),'__BW__':round(bw,6),'__BH__':round(bh,6),'__SIZES__':str(SIZES).replace("'",'"').replace(' ',''),'__OPEN__':','.join(map(str,OPEN)),'__HEAD__':HEAD,'__TAIL__':TAIL}
s=open(f'{HERE}/template.html').read()
for k,x in v.items():
    s=s.replace(k,str(x))
assert '__' not in s.replace('__proto__',''), [w for w in s.split() if '__' in w][:3]
open(f'{SITE}/index.html','w').write(s)
print('head %d tail %d | index.html %.1f KB (inline first picture %.1f KB, mark %.1f KB) | opening turn: %d steps, %d pictures, %.0f KB small | first picture f/s/%d.webp %.1f KB'%(HEAD,TAIL,len(s)/1e3,len(lqip)/1e3,len(mark)/1e3,len(seq),len(spin),sum(os.path.getsize(f"{SITE}/f/s/{n}.webp") for n in spin)/1e3,first,os.path.getsize(f"{SITE}/f/s/{first}.webp")/1e3))
