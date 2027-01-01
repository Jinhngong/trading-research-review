# Illustration: what naive counts give at a row just above the -1R floor, versus the per-trade decode.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre,tsv,y=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=Fig(pre)
c=[]
for x in range(f.L+1,f.R):
    r,g,b=f.px(x,y); c.append((b-g)*8.0/75.0 if not (r<100 and b<140) else 0.0)
any_=[v>=0.5 for v in c]; half=[v>=3.5 for v in c]
def runs(m): return sum(1 for i,v in enumerate(m) if v and (i==0 or not m[i-1]))
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
n=sum(1 for r in rows if float(r[4])>=y+1 and r[9]!='9')
# geometry: bars spanning two columns, columns touched by two bars
two=sum(1 for r in rows if ',' in r[1]); 
from collections import Counter
cc=Counter()
for r in rows:
    for kn in r[1].split(','):
        if kn: cc[kn.split(':')[0]]+=1
print(f.name,'row',y,': columns with any bar colour',sum(any_),'; columns >= half covered',sum(half),'; connected runs of coloured columns',runs(any_),'; ink/%.3f = %.1f bars'%(0.8*f.pitch*8,sum(c)/(0.8*f.pitch*8)),'; per-trade decode (bars passing fully through this row):',n)
print('   geometry: %d of %d bars span two pixel columns; %d of %d plot columns receive samples from two different bars'%(two,len(rows),sum(1 for k,v in cc.items() if v==2),f.R-f.L-1))
