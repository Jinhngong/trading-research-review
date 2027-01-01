import sys
sys.path.insert(0,'.')
from figlib import Fig
f=Fig(sys.argv[1]); ys=list(map(int,sys.argv[2].split(','))); xs=list(map(int,sys.argv[3].split(',')))
for yc in ys:
    for y in range(yc-3,yc+4):
        print(y,' '.join('%d:%02x%02x%02x'%((x,)+f.px(x,y)) for x in xs))
    print()
