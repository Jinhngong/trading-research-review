# Print a block of pixels as bar-coverage eighths (0-8) where the pixel is a pure blend of bar blue (0,114,189) over white;
# otherwise print a letter: r=reddish, k=dark/gray, ?=other.  usage: grid.py prefix x0 y0 w h
import sys
pre=sys.argv[1]; x0,y0,w,h=map(int,sys.argv[2:6])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def code(x,y):
    r,g,b=px(x,y)
    n=round((255-r)/31.875)
    er=255-n*31.875; eg=255-n*(141/8); eb=255-n*(66/8)
    if abs(r-er)<=2 and abs(g-eg)<=2 and abs(b-eb)<=2: return '.' if n==0 else str(n)
    if r>g+40 and r>b+40: return 'r'
    if abs(r-g)<6 and abs(g-b)<6: return 'k' if r<200 else 'g'
    return '?'
print('     '+''.join(str((x//10)%10) if x%10==0 else ' ' for x in range(x0,x0+w)))
for y in range(y0,y0+h):
    print('%4d '%y+''.join(code(x,y) for x in range(x0,x0+w)))
if len(sys.argv)>6:
    for y in range(y0,y0+h):
        print(y,' '.join('%02x%02x%02x'%px(x,y) for x in range(x0,x0+int(sys.argv[6]))))
