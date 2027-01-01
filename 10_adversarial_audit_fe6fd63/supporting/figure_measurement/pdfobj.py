import sys,re,zlib
d=open(sys.argv[1],'rb').read()
print(len(d))
# find image xobjects
for m in re.finditer(rb'(\d+) (\d+) obj(.{0,1500}?)stream\r?\n', d, re.S):
    hdr=m.group(3)
    if b'/Image' in hdr:
        print(m.group(1).decode(), m.start(), hdr[:600].replace(b'\n',b' ').replace(b'\r',b' '))
print('objstm', len(re.findall(rb'/ObjStm',d)), 'xref streams', len(re.findall(rb'/XRef',d)))
