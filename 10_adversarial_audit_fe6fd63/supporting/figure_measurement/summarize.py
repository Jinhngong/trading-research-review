# Summaries of the per-trade decode.
import sys
from collections import Counter
sys.path.insert(0,'.')
from figlib import Fig
pre,tsv=sys.argv[1],sys.argv[2]; f=Fig(pre)
YCAL={'img160':(712.25,59.497,771.50,772.00),'img195':(714.00,59.664,773.50,773.83)}
y0c,s,m1lo,m1hi=YCAL[pre]
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
T=[dict(i=int(r[0]),win=int(r[2]),depth=float(r[3]),bot=float(r[4]),R=float(r[5]),endrow=int(r[6]),ef=int(r[7]),mask=int(r[8]),inc=int(r[9])) for r in rows]
N=len(T)
los=[t for t in T if t['depth']>0]; win=[t for t in T if t['win']]
both=[t for t in T if t['depth']>0 and t['win']]; none=[t for t in T if t['depth']==0 and not t['win']]
print(f.name,'bars',N,' losers(visible below zero line)',len(los),' winners',len(win),' both(conflict)',len(both),' neither(|PnL|<~0.04R, zero, or hidden)',len(none))
print(' neither trade#:',[t['i'] for t in none])
print(' win share of visible: %.1f%%  of all: %.1f%%'%(100.0*len(win)/(len(win)+len(los)-len(both)),100.0*len(win)/N))
ml=sum(t['R'] for t in los)/len(los)
print(' mean decoded loss %.3f R ; red Average Loss line core row %d -> %.3f R'%(ml,f.red[0]+1,-(f.red[0]+1-y0c)/s))
# histogram of loss in 0.05R bins
h=Counter()
for t in los: h[int(-t['R']/0.05)]+=1
print(' loss histogram (bin lower edge in -R: count):',' '.join('%.2f:%d'%(k*0.05,v) for k,v in sorted(h.items())))
# bottom edge distribution near -1R (edge coords), eighth px
print(' -1R level (edge coords) feasible %.2f..%.2f'%(m1lo+0.5,m1hi+0.5))
hb=Counter()
for t in los:
    if t['bot']>m1lo+0.5-6: hb[round(t['bot']*8)/8.0]+=1
print(' bottom-edge histogram near/below -1R (edge px: count):')
for k,v in sorted(hb.items()): print('   %.3f (%.4fR): %d'%(k,-(k-(y0c+0.5))/s,v))
for thr in (0.90,0.95,0.97,0.98,0.99,1.0):
    print(' losers with R <= -%.2f: %d'%(thr,sum(1 for t in los if t['R']<=-thr+1e-9)))
print(' flagged inconsistent among R<=-0.95:',sum(1 for t in los if t['R']<=-0.95 and t['inc']),' masked near end:',sum(1 for t in los if t['R']<=-0.95 and t['mask']))
