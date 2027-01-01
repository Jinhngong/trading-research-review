# Inspect page objects: which XObjects each page uses, and what drawing operators its content stream has.
import sys,re,zlib
d=open(sys.argv[1],'rb').read()
objs={}
for m in re.finditer(rb'(?<!\d)(\d+) 0 obj', d):
    n=int(m.group(1)); e=d.find(b'endobj',m.end()); objs[n]=d[m.end():e]
# object streams
for n,b in list(objs.items()):
    if b'/ObjStm' in b[:300]:
        hdr=b[:b.index(b'stream')]
        N=int(re.search(rb'/N (\d+)',hdr).group(1)); F=int(re.search(rb'/First (\d+)',hdr).group(1))
        L=int(re.search(rb'/Length (\d+)',hdr).group(1))
        p=b.index(b'stream')+6
        p+= 2 if b[p:p+2]==b'\r\n' else 1
        s=zlib.decompress(b[p:p+L])
        nums=s[:F].split()
        for i in range(N):
            on=int(nums[2*i]); off=int(nums[2*i+1]); off2=int(nums[2*i+3]) if i+1<N else len(s)-F
            objs[on]=s[F+off:F+off2]
pages=[(n,b) for n,b in objs.items() if re.search(rb'/Type\s*/Page(?!s)',b)]
print('pages',len(pages))
def stream(n):
    b=objs[n]; hdr=b[:b.index(b'stream')]
    L=re.search(rb'/Length (\d+)( 0 R)?',hdr)
    ln=int(L.group(1))
    if L.group(2): ln=int(objs[ln].strip())
    p=b.index(b'stream')+6
    p+= 2 if b[p:p+2]==b'\r\n' else 1
    s=b[p:p+ln]
    return zlib.decompress(s) if b'FlateDecode' in hdr else s
for n,b in pages:
    c=re.search(rb'/Contents (\d+) 0 R',b)
    cs=stream(int(c.group(1)))
    dos=re.findall(rb'/(\S+) Do',cs)
    if not dos: continue
    res=b
    r=re.search(rb'/Resources (\d+) 0 R',b)
    if r: res=objs[int(r.group(1))]
    xo=re.search(rb'/XObject\s*(<<.*?>>|\d+ 0 R)',res,re.S)
    xos=xo.group(1)
    if xos[:1].isdigit(): xos=objs[int(xos.split()[0])]
    # path ops
    npath=len(re.findall(rb'\s(re|l|c)\s',cs)); nfill=len(re.findall(rb'\s(f|f\*|S|B)\s',cs))
    txt=re.search(rb'Figure',cs)
    print('pageobj',n,'Do',dos,'XObject dict',xos[:200],'len(content)',len(cs),'path ops',npath,'paint ops',nfill)
    for mm in re.finditer(rb'q\s+([-\d. ]+) cm\s+/(\S+) Do',cs):
        print('   cm',mm.group(1),mm.group(2))
