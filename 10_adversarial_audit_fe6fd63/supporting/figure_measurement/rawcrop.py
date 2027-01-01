# Crop a region from a raw .rgb dump and write PNG with integer nearest-neighbour upscaling.
# usage: python3 -I rawcrop.py prefix x0 y0 w h scale out.png
import sys,zlib,struct
pre=sys.argv[1]; x0,y0,w,h,sc=map(int,sys.argv[2:7]); out=sys.argv[7]
W,H=map(int,open(pre+'.dim').read().split()); d=open(pre+'.rgb','rb').read()
rows=[]
for y in range(y0,y0+h):
    r=d[(y*W+x0)*3:(y*W+x0+w)*3]
    if sc>1:
        r=b''.join(r[i:i+3]*sc for i in range(0,len(r),3))
    rows.extend([b'\x00'+r]*sc)
def chunk(t,b):
    c=struct.pack('>I',len(b))+t+b; return c+struct.pack('>I',zlib.crc32(t+b)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w*sc,h*sc,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows),6))+chunk(b'IEND',b'')
open(out,'wb').write(png)
