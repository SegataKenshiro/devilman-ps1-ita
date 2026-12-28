import re,sys
def g(*f):
    d={}
    for x in f:
        for r in open(x):
            m=re.match(r'stanza (\d+).*?: (\d)/8',r)
            if m: d[int(m[1])]=max(int(m[2]),d.get(int(m[1]),0))
    return d
a=g('gm2-0.log','gm2-1.log'); b=g('gu2-0.log','gu2-1.log')
print('vecchio',len(a),'giuste',sum(v==8 for v in a.values()),'| unico',len(b),'giuste',sum(v==8 for v in b.values()))
print('diverse (stanza, vecchio, unico):',[(k,a.get(k),b[k]) for k in sorted(b) if a.get(k)!=b[k]])
