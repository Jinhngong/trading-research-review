# Per-trade reconstruction of the loss side of the bar chart from the anti-aliased raster.
# Model: bar i (i=1..N) is a rectangle centred at X_i = xt0+0.5+delta+i*pitch, width 0.8*pitch, from the zero baseline down
# to its PnL.  Each pixel has 8 sub-samples at x=k+(j+0.5)/8; observed bar coverage (eighths) of pixel (k,y) =
# sum over bars of n_i(k)*v_i(y), v_i(y) in {0,1/8..1} = vertical coverage of row y (1 inside, fraction in the end row).
# Rows are decoded top-down with a Viterbi pass along the chain of bars; a bar can only continue where it was full above.
# usage: python3 -I decode.py prefix out.tsv
import sys
sys.path.insert(0,'.')
from figlib import Fig
GEOM={'img160':(-0.28125,1.10387,0.80),'img195':(-0.28125,1.10276,0.80)}
# vertical calibration mid-points from yscale.py (row-centre coords): (row of 0R, px per R)
YCAL={'img160':(712.25,59.497),'img195':(714.00,59.664)}
pre=sys.argv[1]; f=Fig(pre); delta,pitch,wfrac=GEOM[pre]; N=1795
y0c,s=YCAL[pre]
if len(sys.argv)>3: delta+=float(sys.argv[3]); wfrac=float(sys.argv[4])
RHO={f.red[0]:90/255.0,f.red[0]+1:179/255.0,f.red[1]:90/255.0}
def cov(x,y):
    r,g,b=f.px(x,y)
    rho=RHO.get(y,0.0)
    if rho==0.0 and r>b+12: return None            # red text label
    if r<100 and b<140 and (rho==0.0 or x<f.L+24 or x>f.R-24): return None                 # dark tick / frame / baseline
    return (b-g)*8.0/(75.0*(1-rho))
# geometry: samples per (bar, column)
bars=[None]*(N+2)
colbars={}
for i in range(1,N+1):
    c=f.xt0+0.5+delta+i*pitch; a=c-wfrac*pitch/2; b=c+wfrac*pitch/2
    lst=[]
    for k in (int(a),int(a)+1):
        n=sum(1 for j in range(8) if a<=k+(j+0.5)/8<b)
        if n and f.L<k<f.R: lst.append((k,n)); colbars.setdefault(k,[]).append((i,n))
    bars[i]=lst
def decode_rows(rows, alive0=None, binary=False, chain=False):
    """returns v[y][i] list (eighths 0..8)"""
    alive=[True]*(N+2) if alive0 is None else alive0[:]
    out={}; resid={}
    for y in rows:
        obs={}
        for k in range(f.L+1,f.R):
            obs[k]=cov(k,y)
        # unary columns (only bar i) and pair columns (bars i,i+1)
        INF=1e9
        prev_states=[0]; prev_cost=[0.0]; back=[]
        states_list=[]
        for i in range(1,N+1):
            st=([8,0] if (binary or y in RHO) else [8,7,6,5,4,3,2,1,0]) if alive[i] else [0]
            un=[0.0]*len(st)
            pair=None
            for (k,n) in bars[i]:
                o=obs.get(k)
                if o is None: continue
                cb=colbars[k]
                if len(cb)==1:
                    for a_,sv in enumerate(st): un[a_]+=abs(o-n*sv/8.0)
                else:
                    (i1,n1),(i2,n2)=cb
                    if i2==i:   # shared with previous bar: pair cost
                        pair=(o,n1,n2)
            cost=[]; bk=[]
            for a_,sv in enumerate(st):
                best=INF; bi=0
                for p_,pv in enumerate(prev_states):
                    c=prev_cost[p_]
                    if pair is not None:
                        o,n1,n2=pair; c+=abs(o-(n1*pv+n2*sv)/8.0)
                    if c<best-1e-9: best=c; bi=p_
                cost.append(best+un[a_]); bk.append(bi)
            back.append(bk); states_list.append(st)
            prev_states=st; prev_cost=cost
        # backtrack (ties resolve to the first-listed state = 'full')
        j=min(range(len(prev_cost)),key=lambda q:(prev_cost[q],q))
        resid[y]=prev_cost[j]
        v=[0]*(N+2)
        for i in range(N,0,-1):
            v[i]=states_list[i-1][j]; j=back[i-1][j]
        out[y]=v
        if chain:
            for i in range(1,N+1): alive[i]=(v[i]==8)
    return out,resid
ystart=f.zero+2
rows=list(range(ystart,f.B-1))
V,res=decode_rows(rows)
# winners: presence at a row above the zero line (binary)
VW,resw=decode_rows([f.zero-2],binary=True)
win=VW[f.zero-2]
tot=sum(sum(n for k,n in bars[i]) for i in range(1,N+1))
print(pre,'rows',rows[0],rows[-1],'total residual (eighths) loss side: %.0f over %d rows; worst rows:'%(sum(res.values()),len(rows)),sorted(((round(r,1),y) for y,r in res.items()),reverse=True)[:6])
print(' residual at winners row: %.1f ; residual at first loss row %.1f (total possible ink per row ~%d eighths)'%(resw[f.zero-2],res[ystart],tot))
y0e=y0c+0.5
with open(sys.argv[2],'w') as o:
    o.write('trade\tcols\twin\tdepth_px\tbottom_edge\tR\tend_row\tend_frac8\tmasked_near_end\tincons\n')
    for i in range(1,N+1):
        depth=0.0; endrow=ystart-1; ef=8; incons=0; underred=0
        for y in rows:
            v=V[y][i]
            if y in RHO:
                # under the semi-transparent red line the decode is noisy: look ahead to the first row below the line
                ya=f.red[1]+1
                if V[ya][i]>=1 or v>=4: depth+=1.0; endrow=y; continue
                underred=1; endrow=y; ef=v; break
            if v>=7: depth+=1.0; endrow=y; continue
            depth+=v/8.0; endrow=y; ef=v
            if y+1 in V and V[y+1][i]>v: incons=1
            break
        if underred: incons=2
        bottom=ystart+depth
        # masked pixels in the end row or the row after?
        m=0
        for (k,n) in bars[i]:
            for yy in (endrow,endrow+1):
                if yy<f.B-1 and cov(k,yy) is None: m=1
        Rv=-(bottom-y0e)/s if depth>0 else 0.0
        if not bars[i]: depth=0.0; bottom=ystart; Rv=0.0; incons=9
        o.write('%d\t%s\t%d\t%.3f\t%.3f\t%.4f\t%d\t%d\t%d\t%d\n'%(i,','.join('%d:%d'%kn for kn in bars[i]),1 if win[i] else 0,depth,bottom,Rv,endrow,ef,m,incons))
