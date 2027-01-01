# Finer geometry fit (offset, pitch, bar-width fraction); reports residuals along x.
import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1])
yb=f.zero+4; ya=f.zero-4
S=[0]*f.W
xs=range(f.L+2,f.R-1)
for x in xs:
    a=f.a8(x,yb); b=f.a8(x,ya); S[x]=round((a or 0)+(b or 0))
def pred(delta,pitch,wfrac,n=1800):
    P=[0]*(f.W+2)
    w=wfrac*pitch
    for i in range(0,n+1):
        c=f.xt0+0.5+delta+i*pitch; a=c-w/2; b=c+w/2
        k0=int(a)
        for k in (k0,k0+1):
            if k<0 or k>=f.W: continue
            for j in range(8):
                sx=k+(j+0.5)/8
                if a<=sx<b: P[k]+=1
    return P
res=[]
for wfrac in (0.78,0.79,0.80,0.81,0.82):
  for dp in [i*0.00002 for i in range(-5,16)]:
    for dd in [i/32.0 for i in range(-16,1)]:
        P=pred(dd,f.pitch+dp,wfrac)
        over=sum(max(0,S[x]-P[x]) for x in xs); under=sum(max(0,P[x]-S[x]) for x in xs)
        res.append((over+0.0*under,over,under,dd,dp,wfrac))
res.sort()
for r in res[:10]: print('over=%d under=%d delta=%.4f pitch=%.5f wfrac=%.2f'%(r[1],r[2],r[3],f.pitch+r[4],r[5]))
_,o,u,dd,dp,wf=res[0]
P=pred(dd,f.pitch+dp,wf)
# residual by x-bucket
for x0 in range(f.L,f.R,200):
    seg=range(max(x0,f.L+2),min(x0+200,f.R-1))
    print(x0,'over',sum(max(0,S[x]-P[x]) for x in seg),'under',sum(max(0,P[x]-S[x]) for x in seg))
# right-hand end: last columns
print('last 12 columns S:',[S[x] for x in range(f.R-13,f.R-1)],' P:',[P[x] for x in range(f.R-13,f.R-1)])
print('first 12 columns S:',[S[x] for x in range(f.L+2,f.L+14)],' P:',[P[x] for x in range(f.L+2,f.L+14)])
print('BEST',sys.argv[1],dd,f.pitch+dp,wf)
