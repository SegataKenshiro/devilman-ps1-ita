"""Settori CD MODE2 Form 1: EDC ed ECC."""
import struct
_e=[]
for i in range(256):
    v=i
    for _ in range(8): v=(v>>1)^(0xD8018001 if v&1 else 0)
    _e.append(v)
_f=[(i<<1)^(0x11d if i&0x80 else 0) for i in range(256)]; _b=[0]*256
for i in range(256): _b[i^_f[i]]=i
def edc(b):
    v=0
    for x in b: v=(v>>8)^_e[(v^x)&255]
    return v
def _ecc(s,mag,minc,mul,inc,off):
    n=mag*minc
    for M in range(mag):
        i=(M>>1)*mul+(M&1); a=b=0
        for _ in range(minc):
            t=s[i]; i+=inc
            if i>=n:i-=n
            a^=t; b^=t; a=_f[a]
        a=_b[_f[a]^b]; s[off+M]=a; s[off+M+mag]=a^b
def ripara(sec):
    s=bytearray(sec); assert len(s)==2352 and s[15]==2 and not s[18]&0x20
    s[2072:2076]=struct.pack('<I',edc(s[16:2072]))
    q=bytearray(s[12:]); q[0:4]=b'\0\0\0\0'      # l'intestazione conta zero in MODE2
    _ecc(q,86,24,2,86,2076-12); _ecc(q,52,43,86,88,2248-12)
    s[2076:2352]=q[2064:2340]; return bytes(s)
