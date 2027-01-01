# Locate the axes frame, y ticks and x ticks in native pixels.
import sys
pre=sys.argv[1]
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
def px(x,y): 
    i=(y*W+x)*3; return d[i],d[i+1],d[i+2]
def dark(x,y):
    r,g,b=px(x,y); return r<110 and g<110 and b<110
# rows with many dark pixels -> horizontal frame lines
rowc=[sum(1 for x in range(W) if dark(x,y)) for y in range(H)]
colc=[sum(1 for y in range(H) if dark(x,y)) for x in range(W)]
print('rows with >60% dark:',[(y,rowc[y]) for y in range(H) if rowc[y]>0.6*W])
print('cols with >60% dark:',[(x,colc[x]) for x in range(W) if colc[x]>0.6*H])
# print exact colours along frame
