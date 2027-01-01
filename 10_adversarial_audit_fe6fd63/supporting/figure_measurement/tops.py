# Gain side: top edge of the tallest bars (is the 10R cap respected?), plus runs/column illustration near -1R.
import sys
sys.path.insert(0,'.')
from figlib import Fig
from collections import Counter
pre=sys.argv[1]; f=Fig(pre)
YCAL={'img160':(712.25,59.497,117.00,117.50),'img195':(714.00,59.664,117.17,117.50)}; y0c,s,t10lo,t10hi=YCAL[pre]
def blue(x,y):
    r,g,b=f.px(x,y)
    return (b-g)*8.0/75.0 if not (r>b+12) and not (r<100 and b<140) and not (abs(r-g)<3 and b>r+60 and r>60) else 0.0
tops=Counter(); ex=[]
for x in range(f.L+2,f.R-1):
    # walk up from the zero line while the column has bar colour (skip the AveragePnL / Average Gain line rows)
    y=f.zero-2; top=None
    while y>f.T+1:
        r,g,b=f.px(x,y)
        isbar=(b-g)>=8 and (r<g) and not (r==g)
        line=(abs(r-g)<=2)   # gray/black/blue horizontal lines and white
        if isbar: top=y
        elif not line: pass
        elif (r,g,b)==(255,255,255) or (abs(r-g)<=2 and abs(g-b)<=2 and r>200):
            # white or light grid: stop unless a line row sits just above
            if f.px(x,y-1)==(255,255,255) or y-1<=f.T+1: break
        y-=1
    if top is not None and top<200: tops[top]+=1; ex.append((x,top))
print(f.name,'columns whose bar reaches above row 200 (>%.1fR): top-row histogram'%(-(200-y0c)/s),sorted(tops.items()))
print('  10R tick row 117 (true level row-centre %.2f..%.2f); frame top row %d'%(t10lo,t10hi,f.T))
for x,top in ex:
    if top<=int(sys.argv[2]) and top>=int(sys.argv[3]):
        col=[f.px(x,y) for y in range(top-2,top+2)]
        print('   col %d (trade ~%.1f) top row %d:'%(x,(x+0.5-(f.xt0+0.5-0.28125))/f.pitch,top),' '.join('%02x%02x%02x'%c for c in col))
