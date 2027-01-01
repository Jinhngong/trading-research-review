# Extract a FlateDecode+PNG-predictor RGB image XObject from the PDF, losslessly.
# usage: python3 -I extract_img.py PDF objnum outprefix
import sys,re,zlib,struct
pdf,objn,out=sys.argv[1],sys.argv[2],sys.argv[3]
d=open(pdf,'rb').read()
m=re.search((r'(?<!\d)%s 0 obj'%objn).encode(), d)
s=d.index(b'stream',m.end()); hdr=d[m.end():s]
W=int(re.search(rb'/Width (\d+)',hdr).group(1)); H=int(re.search(rb'/Height (\d+)',hdr).group(1))
L=int(re.search(rb'/Length (\d+)',hdr).group(1))
p=s+6
if d[p:p+2]==b'\r\n': p+=2
elif d[p:p+1]==b'\n': p+=1
raw=zlib.decompress(d[p:p+L])
pred=re.search(rb'/Predictor (\d+)',hdr)
bpp=3; stride=W*bpp
if pred and int(pred.group(1))>=10:
    assert len(raw)==H*(stride+1),(len(raw),H*(stride+1))
    outb=bytearray(H*stride); prev=bytearray(stride)
    for y in range(H):
        ft=raw[y*(stride+1)]; row=bytearray(raw[y*(stride+1)+1:(y+1)*(stride+1)])
        if ft==0: pass
        elif ft==1:
            for i in range(bpp,stride): row[i]=(row[i]+row[i-bpp])&255
        elif ft==2:
            for i in range(stride): row[i]=(row[i]+prev[i])&255
        elif ft==3:
            for i in range(stride):
                a=row[i-bpp] if i>=bpp else 0
                row[i]=(row[i]+((a+prev[i])>>1))&255
        elif ft==4:
            for i in range(stride):
                a=row[i-bpp] if i>=bpp else 0; b=prev[i]; c=prev[i-bpp] if i>=bpp else 0
                pp=a+b-c; pa=abs(pp-a); pb=abs(pp-b); pc=abs(pp-c)
                pr=a if (pa<=pb and pa<=pc) else (b if pb<=pc else c)
                row[i]=(row[i]+pr)&255
        else: raise SystemExit('bad filter %d'%ft)
        outb[y*stride:(y+1)*stride]=row; prev=row
else:
    assert len(raw)==H*stride; outb=bytearray(raw)
open(out+'.rgb','wb').write(outb)
open(out+'.dim','w').write('%d %d\n'%(W,H))
def chunk(t,b): 
    c=struct.pack('>I',len(b))+t+b; return c+struct.pack('>I',zlib.crc32(t+b)&0xffffffff)
rows=b''.join(b'\x00'+bytes(outb[y*stride:(y+1)*stride]) for y in range(H))
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(rows,6))+chunk(b'IEND',b'')
open(out+'.png','wb').write(png)
print(objn,W,H,hdr.decode('latin1').strip())
