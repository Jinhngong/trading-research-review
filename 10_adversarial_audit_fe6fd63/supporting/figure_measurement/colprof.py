# Top of a gain bar in a given column: first row (going up from the zero line) where bar coverage vanishes.
import sys
sys.path.insert(0,'.')
from figlib import Fig
pre=sys.argv[1]; f=Fig(pre); YC={'img160':(712.25,59.497),'img195':(714.00,59.664)}[pre]
for x in map(int,sys.argv[2:]):
    prev=None; segs=[]
    for y in range(f.zero-2,f.T+1,-1):
        r,g,b=f.px(x,y); c=round((b-g)*8.0/75.0) if abs(r-g)>2 or (r,g,b)==(255,255,255) else -1
        if c!=prev: segs.append((y,c)); prev=c
    print(pre,'col',x,'coverage segments going up (row, eighths; -1 = line/grid pixel):',segs[:14])
    tops=[y for y,c in segs if c==0]
    if tops: print('   first empty row',tops[0],'-> top edge about %.2fR'%((YC[0]+0.5-(tops[0]+1))/YC[1]))
