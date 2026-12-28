"""crea_patch.py <originale> <modificato> <uscita.xdelta>: patch VCDIFF (RFC 3284) per file della stessa misura, finestre da 8 MB, Adler32, senza compressione secondaria."""
import sys,zlib,numpy as np
def intero(v):
    o=[v&127]; v>>=7
    while v: o.append(128|v&127); v>>=7
    return bytes(o[::-1])
A=np.fromfile(sys.argv[1],'u1'); B=np.fromfile(sys.argv[2],'u1'); assert len(A)==len(B); w=bytearray(b'\xd6\xc3\xc4\0\0'); F=8<<20
for s in range(0,len(B),F):
    a,b=A[s:s+F],B[s:s+F]; n=len(b); u=np.concatenate([[0],(a==b).astype('i1'),[0]]); d=np.diff(u); C=[(i,j) for i,j in zip(np.nonzero(d==1)[0].tolist(),np.nonzero(d==-1)[0].tolist()) if j-i>=16]
    data,inst,addr=bytearray(),bytearray(),bytearray(); p=0
    for i,j in C+[(n,n)]:
        if i>p: inst+=b'\1'+intero(i-p); data+=b[p:i].tobytes()
        if j>i: inst+=b'\x13'+intero(j-i); addr+=intero(i)
        p=j
    co=intero(n)+b'\0'+intero(len(data))+intero(len(inst))+intero(len(addr))+zlib.adler32(b.tobytes()).to_bytes(4,'big')+data+inst+addr
    w+=(b'\5'+intero(n)+intero(s) if C else b'\4')+intero(len(co))+co
open(sys.argv[3],'wb').write(w); print('patch',len(w),'byte')
