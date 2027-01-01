# Print pixel colours along a row segment, and colour histogram of plot-area pixels in the loss band.
import sys
from collections import Counter
pre=sys.argv[1]; y=int(sys.argv[2]); x0=int(sys.argv[3]); n=int(sys.argv[4])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
print(' '.join('%d:%02x%02x%02x'%((x,)+px(x,y)) for x in range(x0,x0+n)))
c=Counter()
for yy in range(y-3,y+4):
    for x in range(145,W-10): c[px(x,yy)]+=1
print(c.most_common(25))
