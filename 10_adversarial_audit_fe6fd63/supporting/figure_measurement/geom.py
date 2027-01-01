# Fit bar pitch/offset: compare predicted 'all bars present' coverage with observed coverage
# (row just below zero line + row just above it; every non-zero bar is in exactly one of them).
import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1])
yb=f.zero+4; ya=f.zero-4
S=[None]*f.W
for x in range(f.L+2,f.R-1):
    a=f.a8(x,yb); b=f.a8(x,ya)
    S[x]=round((a or 0)+(b or 0))
xs=range(f.L+2,f.R-1)
print('sum coverage/8 =',sum(S[x] for x in xs)/8.0,'px;  /0.8/pitch =',sum(S[x] for x in xs)/8.0/(0.8*f.pitch),'bars (non-zero |PnL|>~0.07R)')
from collections import Counter
print('S histogram',sorted(Counter(S[x] for x in xs).items()))
def pred(delta,pitch,wfrac,n=1800):
    P=[0]*(f.W+2)
    for i in range(0,n+1):
        c=f.xt0+0.5+delta+i*pitch; a=c-wfrac*pitch/2; b=c+wfrac*pitch/2
        for k in range(int(a)-1,int(b)+2):
            if k<0 or k>=f.W: continue
            for j in range(8):
                sx=k+(j+0.5)/8
                if a<=sx<b: P[k]+=1
    return P
best=None
res=[]
for wfrac in (0.8,):
  for dp in [i*0.00005 for i in range(-14,15)]:
    for dd in [i*0.0625 for i in range(-12,13)]:
        P=pred(dd,f.pitch+dp,wfrac)
        # mismatch counted only where observed exceeds prediction (missing bars are allowed: zero-PnL or tiny bars)
        over=sum(max(0,S[x]-P[x]) for x in xs); under=sum(max(0,P[x]-S[x]) for x in xs)
        res.append((over,under,dd,dp))
res.sort()
for r in res[:12]: print('over=%d under=%d delta=%.4f dpitch=%.5f pitch=%.5f'%(r[0],r[1],r[2],r[3],f.pitch+r[3]))
res.sort(key=lambda r:r[0]+r[1])
print('by total abs:')
for r in res[:8]: print('over=%d under=%d delta=%.4f dpitch=%.5f pitch=%.5f'%(r[0],r[1],r[2],r[3],f.pitch+r[3]))
