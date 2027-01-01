# Tick marks (inward from frame) on the left/right (y ticks) and bottom/top (x ticks); frame line thickness profile.
import sys
pre=sys.argv[1]; L,R,T,B=map(int,sys.argv[2:6])
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y):
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def lum(x,y):
    r,g,b=px(x,y); return (r+g+b)/3
print('frame row profile (lum at x=L+300) around T,B:')
for y0 in (T,B):
    print(y0,[round(lum(L+301,y)) for y in range(y0-3,y0+4)])
print('frame col profile (lum at y=T+7) around L,R:')
for x0 in (L,R):
    print(x0,[round(lum(x,T+7)) for x in range(x0-3,x0+4)])
# y ticks: scan x in L+3..L+14 on left side
def runs(vals):
    out=[];s=None
    for i,v in vals:
        if v and s is None: s=i
        if not v and s is not None: out.append((s,prev)); s=None
        prev=i
    if s is not None: out.append((s,prev))
    return out
lt=runs([(y,all(lum(x,y)<140 for x in range(L+4,L+14))) for y in range(T-2,B+3)])
rt=runs([(y,all(lum(x,y)<140 for x in range(R-13,R-3))) for y in range(T-2,B+3)])
print('left ticks rows',lt); print('right ticks rows',rt)
bt=runs([(x,all(lum(x,y)<140 for y in range(B-13,B-3))) for x in range(L-2,R+3)])
tt=runs([(x,all(lum(x,y)<140 for y in range(T+4,T+14))) for x in range(L-2,R+3)])
print('bottom ticks cols',bt); print('top ticks cols',tt)
# weighted centres of left ticks using darkness at x=L+8
def centre(a,b,f):
    ws=[(i,255-f(i)) for i in range(a-2,b+3)]
    return sum(i*w for i,w in ws)/sum(w for i,w in ws)
print('left tick centres',[round(centre(a,b,lambda y:lum(L+20,y) if False else lum(L+8,y)),2) for a,b in lt])
print('bottom tick centres',[round(centre(a,b,lambda x:lum(x,B-8)),2) for a,b in bt])
