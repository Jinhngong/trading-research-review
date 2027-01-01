# Attribution-free counts: (a) ink = sum of bar coverage in a row / mean samples per bar -> number of bars reaching that row;
# (b) naive number of pixel columns with bar colour in that row.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre=sys.argv[1]; f=Fig(pre)
RHO={f.red[0]:90/255.0,f.red[0]+1:179/255.0,f.red[1]:90/255.0}
YCAL={'img160':(712.25,59.497),'img195':(714.00,59.664)}; y0c,s=YCAL[pre]
per_bar=0.8*f.pitch*8
def cov(x,y):
    r,g,b=f.px(x,y); rho=RHO.get(y,0.0)
    if rho==0.0 and r>b+12: return None
    if r<100 and b<140 and (rho==0.0 or x<f.L+24 or x>f.R-24): return None
    return (b-g)*8.0/(75.0*(1-rho))
print(f.name,'mean samples per bar %.3f'%per_bar)
print(' row  R(row centre)  ink_bars  cols>=1/8  cols>=4/8  masked_cols')
for y in list(range(f.zero+2,f.zero+5))+list(range(int(y0c+0.80*s),int(y0c+1.12*s))):
    tot=0.0; c1=0; c4=0; m=0
    for k in range(f.L+1,f.R):
        c=cov(k,y)
        if c is None: m+=1; continue
        tot+=c
        if c>=0.5: c1+=1
        if c>=3.5: c4+=1
    print(' %d  %.4f  %7.1f  %5d  %5d  %4d%s'%(y,-(y-y0c)/s,tot/per_bar,c1,c4,m,'  (red line row)' if y in RHO else ''))
