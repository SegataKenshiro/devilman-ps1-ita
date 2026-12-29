"""grafica(ling) -> {percorso: dati} con tutte le immagini tradotte (testo/messaggi-*.txt, lunghi-*.txt, comandi-*.txt)"""
from scritte import *
import gruppi as G
L=QUI+'/../'; SB='Cabin-SemiBold'; BIA=(222,222,222)
def F(p): return bytearray(open(L+'lavoro/file/'+p,'rb').read())
def lunghi(ling):
    d={};k=None
    for r in open(L+f'testo/lunghi-{ling}.txt',encoding='utf8').read().split('\n'):
        if r[:1]=='[': k=r.strip('[]'); d[k]=[]
        elif r: d[k].append(r)
    return d
def larga(r,f): return f.getlength(r)
def adatta(r,mx,c=14,mn=10):
    while font(SB,c).getlength(r)>mx:
        c-=1; assert c>=mn,(r,mx)
    return font(SB,c)
def messaggi(ling,q):
    d=F('TDATA/EVEMES.BIN'); T=dict(r.rstrip('\n').split('|',1) for r in open(L+f'testo/messaggi-{ling}.txt',encoding='utf8') if r[0]!='#' and '|' in r)
    im0=lambda o:tim.immagine(tim.leggi(lz.apri(d,o)[0]),0).convert('RGB')
    si=np.array(im0(0x2800))[:16,:36]; fre=np.array(im0(0))[:16,70:90]; ab=np.array(im0(0x7800))[:16]
    for k,t in T.items():
        a=int(k,16); o,_=lz.apri(d,a); tt=tim.leggi(o); im=tim.immagine(tt,0).convert('RGB'); v=np.array(im); n=Image.new('RGB',im.size); y=0
        S=(v[:16,:36]==si).all(); R=v.shape[0]>16 and (v[:16,70:90]==fre).all(); A=k=='007800'
        if S or R or A:
            y=16; n.paste(im.crop((0,0,im.width,16)),(0,0))
            if S and q['si'][0]!='YES': n.paste((0,0,0),(0,0,42,16)); scrivi(n,[q['si'][0]],font(SB,14),16,-1,cx=18,col=BIA)
        rg=t.split('/'); assert y+16*len(rg)<=im.height,(k,im.size,rg)
        for r in rg: scrivi(n,[r],adatta(r,im.width-2),16,y-1,cx=im.width/2,col=BIA); y+=16
        blocco(d,a,rimetti(o,tt,n))
    # rapporto e diario
    def pagina(a,bande,extra=None):
        o,_=lz.apri(d,a); tt=tim.leggi(o); im=tim.immagine(tt,0).convert('RGB'); g=q['giorno'][0]; H=202 if a==0x3f800 else im.height; im.paste(im.getpixel((2,40)),(0,16,im.width,H))
        for (y0,y1,x),(rg,p) in bande:
            s=im.getpixel((2,y0+1)); im.paste(s,(0,y0,im.width,y1)); y=y0
            for r in rg:
                f=adatta(r,im.width-x-2,13); assert y+15<=y1+1,(hex(a),r,y,y1); scrivi(im,[r],f,p,y-1,x=x if x>=0 else None,cx=im.width/2,col=BIA); y+=p
        if q['rapporto'][0]!='EXIT=EXIT': im.paste(im.getpixel((200,2)),(0,0,40,16)); scrivi(im,[q['rapporto'][0].split('=')[1]],font(SB,13),16,0,x=3,col=BIA)
        for x,n in extra or []:
            im.paste(im.getpixel((200,2)),(x,0,x+40,16)); scrivi(im,[f'{g} {n}'],adatta(f'{g} {n}',33,12,8),16,1,x=x+1,col=BIA)
        blocco(d,a,rimetti(o,tt,im)); return im
    r=q['rapporto'][1:]; out=[pagina(0x38800,[((17,33,-1),(r[:1],16)),((34,238,14),(r[1:],15))])]
    out+=[pagina(0x3c800,[((17,111,9),(q['diario1'],13)),((126,182,9),(q['diario2'],14)),((184,240,9),(q['diario3'],13))],[(58,1),(98,2)]),
          pagina(0x3f800,[((17,101,8),(q['diario4'],14))],[(58,3)])]
    # inventario
    o,_=lz.apri(d,0x36000); tt=tim.leggi(o); im=tim.immagine(tt,0).convert('RGB'); f=font(SB,12); P={}
    posti=[(0,y,80 if y<48 or y==128 else 72 if y<96 else 64 if y<128 else 71) for y in range(0,208,16)]
    for x0,y0,w in posti: im.paste((0,0,0),(0,y0,w,y0+16))
    pz=sorted({p for r in q['inventario'] for p in r.split('|')[1:]},key=lambda p:-f.getlength(p)); lib=[[y,0,w] for _,y,w in posti]
    for p in pz:
        w=int(f.getlength(p))+2; w=16 if w<16 else w; b=min((c for c in lib if c[2]-c[1]>=w),key=lambda c:c[2]-c[1]-w); scrivi(im,[p],f,16,b[0],x=b[1]+1,col=BIA); P[p]=(b[1],b[0],w); b[1]+=(w+1)//2*2
    blocco(d,0x36000,rimetti(o,tt,im)); out.append(im)
    prg=F('PROG/AKRPRG.BIN')
    for r in q['inventario']:
        k,*p=r.split('|'); a=int(k,16)-0xb0000; g,fine=G.leggi(prg,a,{28}); y=g[0][3]; tot=sum(P[x][2] for x in p)+2*(len(p)-1); x=-(tot//2); b=struct.pack('<HH',len(p),0)
        for z in p:
            c=P[z][2]==16; b+=struct.pack('<4B2H',P[z][0],P[z][1],x+128,y+128,0x7c30,g[-1][5]&~0x2000|(0x2000 if c else 0))+(b'' if c else struct.pack('<2H',P[z][2],16)); x+=P[z][2]+2
        assert len(b)<=fine-a,(k,len(b),fine-a); prg[a:a+len(b)]=b
    return bytes(d),bytes(prg),out
import re
def _spezza(r): return [(m[1:-1],True) if m[0]=='{' else (m,False) for m in re.findall(r'\{[^}]*\}|[^{}]+',r)]
def _lar(t,f):
    return sum(12 if p in('_q','_x','_t','_o') else f.getlength(p) for p in re.split(r'(_[qxto])',t) if p)
def _dis(im,x,y,t,f,col,h=16):
    d=ImageDraw.Draw(im)
    for p in re.split(r'(_[qxto])',t):
        if not p: continue
        if p in('_q','_x','_t','_o'):
            a,b,c,e=x+1,y+4,x+9,y+12
            if p=='_q': d.rectangle((a,b,c,e),outline=col)
            elif p=='_o': d.ellipse((a,b,c,e),outline=col)
            elif p=='_t': d.polygon([(a+4,b-1),(a-0,e-1),(c,e-1)],outline=col)
            else: d.line((a,b,c,e),fill=col); d.line((a,e,c,b),fill=col)
            x+=12
        else: d.text((x,y+12),p,font=f,fill=col,anchor='ls'); x+=f.getlength(p)
def comandi(ling,d):
    """d = HOPNTEX (modificato sul posto); ritorna OPNPRG"""
    prg=F('PROG/OPNPRG.BIN'); f=font(SB,12); fe=font(SB,11)
    T=[r.rstrip('\n').split('|') for r in open(L+f'testo/comandi-{ling}.txt',encoding='utf8') if r[0]!='#' and '|' in r]
    u1,_=lz.apri(d,0x16000); u2,_=lz.apri(d,0x20800); src={8:(1,0x200),9:(1,0x82e0),10:(1,0x10340),11:(1,0x183a0),12:(2,0x200)}
    im={p:tim.immagine(tim.leggi((u1 if z==1 else u2)[o:]),0).convert('RGB') for p,(z,o) in src.items()}
    lib=[[8,y,0,256] for y in(0,16,32,48)]+[[p,y,0,256] for p in(9,10,11,12) for y in range(0,256,16)]
    for p,y,a,b in lib: im[p].paste((0,0,0),(a,y,b,y+16))
    P={}; lav=[]
    for k,*rg in T:
        a=int(k,16)-0xb0000; g,fine=G.leggi(prg,a,{8,9,10,11,12,24,25,26,27,28}); eti=g[0][4]==0x7c12; ff=fe if eti else f
        lav.append((k,a,g,fine-a,eti,[_spezza(r) for r in rg]))
        for r in lav[-1][5]:
            for t,o in r: P.setdefault((t,eti),int(_lar(t,ff)+1.9))
    for (t,eti),w in sorted(P.items(),key=lambda z:(-z[0][1],-z[1])):
        assert w<=256,(t,w); b=next(c for c in lib if c[3]-c[2]>=w and (c[0]==8 or not eti)); _dis(im[b[0]],b[2],b[1],t,fe if eti else f,(232,232,232)); P[t,eti]=(b[0],b[1],b[2],w); b[2]+=w+1&~1
    for k,a,g,posto,eti,rg in lav:
        ys=[-8] if len(rg)==1 else [-16,0] if len(rg)==2 else [-24,-8,8]
        if eti: ys=[g[0][3]]
        W=max(sum(P[t,eti][3] for t,_ in r) for r in rg); assert W<=256,(k,W); b=bytearray(); n=0
        for r,y in zip(rg,ys):
            x=-(W//2)
            if eti: x=-(W//2)
            for t,o in r:
                p,v,u,w=P[t,eti]; c=0x7c12 if eti else 0x7dd2 if o else 0x7d92
                b+=struct.pack('<4B2H2H',u,v,x+128,y+128,c,p|0x20|(g[0][5]&0x180),w,16); x+=w; n+=1
        b=struct.pack('<HH',n,0)+b; assert len(b)<=posto,(k,n,len(b),posto); prg[a:a+len(b)]=b
    for p,(z,o) in src.items():
        u=u1 if z==1 else u2; n=rimetti(u[o:],tim.leggi(u[o:]),im[p]); u=u[:o]+n
        if z==1:u1=u
        else:u2=u
    print('comandi',blocco(d,0x16000,u1),blocco(d,0x20800,u2),'righe usate',sum(c[2]>0 for c in lib),'su',len(lib)); return bytes(prg),im
def crediti(ling,d):
    """d = HENDTEX sul posto; ritorna ENDPRG"""
    prg=F('PROG/ENDPRG.BIN'); src={10:(0,0x200),11:(0,0x8240),13:(0x6000,0x200),14:(0x6000,0x8240)}; U={b:lz.apri(d,b)[0] for b in(0,0x6000)}
    im={p:tim.immagine(tim.leggi(U[b][o:]),0).convert('RGB') for p,(b,o) in src.items()}; pul=set()
    lib=[[10,232,0,256],[11,216,0,256],[11,232,0,256],[13,232,168,256]]+[[14,y,0,256] for y in range(152,248,16)]
    R=[r.rstrip('\n').split('|') for r in open(L+f'testo/crediti-{ling}.txt',encoding='utf8') if r[0]!='#' and '|' in r]
    tutti=[z for z in G.trova(prg,0x3b14,0x43f4,set(src))]; tr={int(k,16) for k,_ in R}
    tenuti=[(q[5]&15,q[0],q[1],q[0]+q[6],q[1]+q[7]) for a,g,_ in tutti if a not in tr for q in g]
    for k,t in R:     # libera i riquadri delle scritte sostituite, se nessuna scritta tenuta li usa
        g,_=G.leggi(prg,int(k,16),set(src))
        if k=='3cd0': continue
        for q in g:
            p,u,v,w,h=q[5]&15,q[0],q[1],q[6],q[7]
            if any(z[0]==p and z[1]<u+w and z[3]>u and z[2]<v+h and z[4]>v for z in tenuti) or any(z[0]==p and z[1]==v and z[2]<u+w and z[3]>u for z in lib): continue
            im[p].paste((0,0,0),(u,v,u+w,v+h)); lib.append([p,v,u,u+w])
    lib.sort(); j=[]
    for z in lib:     # unisce i riquadri contigui
        if j and j[-1][:2]==z[:2] and j[-1][3]==z[2]: j[-1][3]=z[3]
        else: j.append(list(z))
    lib=j; f=font(SB,13)
    for k,t in sorted(R,key=lambda r:-f.getlength(r[1])):
        a=int(k,16); g,fine=G.leggi(prg,a,set(src)); u,v,x,y,c,tp,w,h=g[0]; p=tp&15; cx=x+w/2
        if len(g)>1: w=g[-1][2]+g[-1][6]-x; cx=x+w/2
        if k=='3cd0':
            im[p].paste((0,0,0),(u,v,u+w,v+h)); a1,b1,c1=t.partition('/©'); scrivi(im[p],[a1,'©'+c1],font(SB,14),16,v-1,x=u+4,col=BIA); continue
        W=int(f.getlength(t))+2; W=W+1&~1; W+=2*(W==16)
        altro={10:26,26:10}.get(p,p); z=min((z for z in lib if z[3]-z[2]>=W),key=lambda z:(z[0]!=p,z[3]-z[2]-W)); scrivi(im[z[0]],[t],f,16,z[1]-1,x=z[2]+1,col=BIA)
        cl={10:0x3c28,11:0x3c68,13:0x3ca8,14:0x3ce8}[z[0]] if z[0]!=p else c
        b=struct.pack('<2H4B2H2H',1,0,z[2],z[1],min(x,127-W)+128,y+128,cl,(tp&~0x200f)|z[0],W,16); z[2]+=W; assert len(b)<=fine-a,k; prg[a:a+len(b)]=b
    for p,(b,o) in src.items(): U[b]=U[b][:o]+rimetti(U[b][o:],tim.leggi(U[b][o:]),im[p])
    for b in U: blocco(d,b,U[b])
    colonne(prg); return bytes(prg),im
def colonne(prg):
    """Posizioni in ENDPRG (operazione, scritta, x, y): fa posto alle pronunce accanto ai nomi."""
    def metti(a,op,n,x,y):
        assert struct.unpack_from('<2i',prg,a)==(op,n),hex(a); struct.pack_into('<2i',prg,a+8,x,y)
    q=0x5de4
    while q<0x7000:   # capitolo 2, titoli a scorrimento: tutto 32 punti a sinistra
        o,n,x,y,z,v=struct.unpack_from('<6i',prg,q)
        if o==3 and 0<=n<137 and y==130 and (z,v)==(0,-2): struct.pack_into('<i',prg,q+8,x-(44 if 0x68cc<=q<=0x69e4 else 32)); q+=24   # Filmati CG: il nome piu' lungo non ci stava
        else: q+=4
    for k,(a,n,x) in enumerate(((0x79f0,65,-68),(0x7a0c,66,-68),(0x7a28,67,-68),(0x7a44,68,-64),(0x7a60,29,-68),(0x7a7c,30,-60),(0x7a98,31,-56))): metti(a,2,n,x,-42+18*k)
    metti(0x7db4,2,109,-88,-92); metti(0x7dd0,2,110,-16,-92)
    for k,(a,n,x) in enumerate(((0x7dec,111,-70),(0x7e08,114,-78),(0x7e24,115,-70),(0x7e40,118,-70),(0x7e5c,119,-70),(0x7e78,125,-70),(0x7e94,107,-70),(0x7eb0,108,-70),(0x7ecc,135,-70),(0x7ee8,136,-70))): metti(a,2,n,x,-74+17*k)
    righe_tv(prg)
def righe_tv(prg,stampa=False):
    """Versione TV: la pronuncia sta sotto i kanji, quindi le righe dei nomi vanno distanziate (28 punti)."""
    nomi={int(r.split('|')[0]) for r in open(L+'testo/nomi-titoli.txt',encoding='utf8') if r[0]!='#'}
    q=0x4d70; rec=[]
    while q<0x5cac:
        o,n,x,y,u,v,z=struct.unpack_from('<7i',prg,q)
        if o==2 and 0<=n<137 and u==10 and v in(100,110,210) and z==20: rec.append((q,n,y)); q+=28
        else: q+=4
    pag=[]
    for r in rec:
        if not pag or r[0]-pag[-1][-1][0]!=28: pag.append([])
        pag[-1].append(r)
    for p in pag:
        ys=sorted({r[2] for r in p}); tipo={y:'n' if any(r[1] in nomi for r in p if r[2]==y) else 's' if any(r[1]==126 for r in p if r[2]==y) else 'e' for y in ys}; nu={ys[0]:ys[0]}
        for a,b in zip(ys,ys[1:]):
            d=b-a
            if tipo[a]=='n': d=max(d,28 if tipo[b]=='n' else 26)
            elif tipo[a]=='s': d=20
            elif tipo[b]=='n': d=min(d,20)
            nu[b]=nu[a]+d
        fondo=nu[ys[-1]]+(18 if tipo[ys[-1]]=='n' else 8); su=max(0,fondo-98); su=min(su,nu[ys[0]]+96)
        if stampa: print([(r[1],r[2],nu[r[2]]-su) for r in p],'fondo',fondo-su)
        for a,n,y in p: struct.pack_into('<i',prg,a+12,nu[y]-su)
    for a,n,x in((0x5a24,96,88),(0x5a5c,98,86),(0x5a94,100,96),(0x5b04,103,92)):   # pagina della sigla: dentro il bordo destro
        assert struct.unpack_from('<2i',prg,a)==(2,n); struct.pack_into('<i',prg,a+8,x)
def _due(d,a1,a2,fun,off=None):
    """due TIM affiancate (256+64): blocchi separati, o stesso archivio con off=(o1,o2)"""
    if off: u,_=lz.apri(d,a1); o1,o2=u[off[0]:],u[off[1]:]
    else: o1=lz.apri(d,a1)[0]; o2=lz.apri(d,a2)[0] if a2 else None
    t1=tim.leggi(o1); i1=tim.immagine(t1,0).convert('RGB'); w=i1.width
    if o2 is not None: t2=tim.leggi(o2); i2=tim.immagine(t2,0).convert('RGB'); im=Image.new('RGB',(w+i2.width,i1.height)); im.paste(i1,(0,0)); im.paste(i2,(w,0))
    else: im=i1
    im=fun(im); n1=rimetti(o1,t1,im.crop((0,0,w,i1.height))); n2=rimetti(o2,t2,im.crop((w,0,im.width,i1.height))) if o2 is not None else None
    if off:
        u=bytearray(u); L1=t1['pos']+len(t1['px']); u[off[0]:off[0]+L1]=n1[:L1]; L2=t2['pos']+len(t2['px']); u[off[1]:off[1]+L2]=n2[:L2]; blocco(d,a1,bytes(u))
    else:
        blocco(d,a1,n1)
        if n2: blocco(d,a2,n2)
    return im
def togli(im,area,sog,mx=False,n=3):
    a=np.array(im); m=np.zeros(a.shape[:2],bool); x0,y0,x1,y1=area; z=a[y0:y1,x0:x1]; m[y0:y1,x0:x1]=(z.max(2) if mx else z.min(2))>sog; return Image.fromarray(pulisci(a,dilata(m,n)))
def evegra(ling,q):
    d=F('TDATA/EVEGRA.BIN'); out=[]; C=[t.split('|') for t in q['titoli']]; GR=(150,150,150); f=font(SB,24)
    def tit(n,y,area=None,fine=False):
        def fun(im):
            if area: im=togli(im,area,75)
            else: im.paste((0,0,0),(20,y-8,225 if n==2 else 190,y+62))
            if n==2 and area: im.paste((0,0,0),(28,108,194,182))
            scrivi(im,C[n],f,32,y,x=36,col=GR)
            if fine: im.paste((0,0,0),(225,170,im.width,215)); t=C[3][0]; ff=font(SB,28); scrivi(im,[t],ff,32,175,x=290-ff.getlength(t),col=GR)
            return im
        return fun
    out+=[_due(d,0xdc000,0xe6800,tit(0,30,(25,25,180,95))),_due(d,0xe9800,None,tit(1,30,(20,25,185,95))),_due(d,0xf2800,None,tit(2,113,(28,108,204,180))),
      _due(d,0x117000,0x119800,tit(0,30)),_due(d,0x11a000,None,tit(1,30)),_due(d,0x11d800,0x11e800,tit(0,30,fine=True)),_due(d,0x11f000,0x120000,tit(1,30,fine=True)),_due(d,0x120800,0x122000,tit(2,30,fine=True))]
    def pen(im):
        im=Image.new('RGB',im.size); y=0
        for r in q['pensieri']: scrivi(im,[r],adatta(r,im.width-2,13),16,y,x=1,col=BIA); y+=16
        return im
    def gio(im):
        S=4; ang=-59; g=q['giornale']; D=im.resize((im.width*S,im.height*S),Image.BICUBIC); D0=np.array(D).astype(int); dr=ImageDraw.Draw(D); P=lambda *z:[(x*S,y*S) for x,y in z]
        def riga(t,x0,y0,x1,y1,mxh,col):   # testo lungo il segmento, centrato
            L0=((x1-x0)**2+(y1-y0)**2)**.5; c=mxh
            while font(SB,c*S).getlength(t)>L0*S: c-=.5
            f=font(SB,c*S); w=int(f.getlength(t))+8; m=Image.new('L',(w,int(c*S*1.5))); ImageDraw.Draw(m).text((4,m.height/2),t,font=f,fill=255,anchor='lm')
            a=-np.degrees(np.arctan2(y1-y0,x1-x0)); m=m.rotate(a,Image.BICUBIC,expand=True); D.paste(col,(int((x0+x1)/2*S-m.width/2),int((y0+y1)/2*S-m.height/2)),m)
        dr.polygon(P((187,30),(226,8),(309,146),(276,166)),fill=(34,34,34))
        dr.polygon(P((172,42),(183,36),(246,146),(235,155)),fill=(222,222,222))
        dr.polygon(P((2,128),(68,95),(81,118),(3,157)),fill=(34,34,34))
        dr.polygon(P((80,135),(91,130),(152,238),(139,239)),fill=(222,222,222))
        riga(g[0],209,24,290,152,24,(238,238,238)); riga(g[1],178,41,240,149,13,(20,20,20)); riga(g[2],5,141,72,107,20,(238,238,238)); riga(g[3],86,135,145,238,13,(20,20,20))
        N=D.resize(im.size,Image.LANCZOS); a=np.array(im); b=np.array(N); ch=np.array(Image.fromarray(((np.abs(np.array(D).astype(int)-D0).max(2)>0)*255).astype('u1')).resize(im.size,Image.BOX))>40
        a[ch]=b[ch]; return Image.fromarray(a)
    out+=[_due(d,0xb7000,0xc1800,gio)]
    out+=[_due(d,0xf9800,None,pen),_due(d,0xfb000,None,pen)]; return bytes(d),out
FIRMA=('2026','Segata Kenshiro English/Italian Translation')   # preceduta dal (c) dei copyright originali
def firma(d,prg):
    """Firma sotto i copyright del titolo. La riga originale e' fatta di due pezzi del foglio HOPNTEX 0 (gruppo 0x5654 di OPNPRG): copiati
    identici in zone vuote dello stesso foglio e allungati verso il basso, cosi' la firma sta negli stessi due pezzi (niente byte in piu').
    Il gioco perde una colonna dove i pezzi si toccano: la giuntura GI cade in uno spazio vuoto di tutte e due le righe. Coordinate W: pezzo = W-160, centro del titolo 175."""
    GI,H=84,30; A,B,LB=(0,222),(192,128),GI-32; u,_=lz.apri(d,0); t=tim.leggi(u[0x200:]); im=tim.immagine(t,1).convert('RGB'); prg=bytearray(prg)
    for (x,y),w in((A,256),(B,LB)):
        assert np.array(im.crop((x,y,x+w,y+H))).max()==0 and x+w<=256 and y+H<256,'zona non vuota'
    W=Image.new('RGB',(GI+256,H)); W.paste(im.crop((0,200,48,212)),(32,0)); W.paste(im.crop((0,160,232,173)),(88,0))
    assert np.array(im.crop((232,160,256,176))).max()==0
    f=font(SB,12); C=(200,200,200); a,b=FIRMA; la=round(f.getlength(a)); x0=GI-2-la
    scrivi(W,[a],f,16,14,x=x0,col=C); scrivi(W,[b],f,16,14,x=GI+2,col=C)
    c=np.array(im.crop((0,200,14,212)).convert('L')); k=np.where(c.max(0)>40)[0]; r=np.where(c[:,:k[-1]+1].max(1)>40)[0]; W.paste(im.crop((k[0],200+r[0],k[-1]+1,201+r[-1])),(x0-(k[-1]-k[0]+1)-2,21-(r[-1]-r[0]+1)//2))
    z=np.array(W).max(2); q=np.where(z[14:].max(0)>40)[0]; assert z[:,GI-1:GI+2].max()==0 and z[:,:32].max()==0; print('firma da',q[0],'a',q[-1],'centro',(q[0]+q[-1])/2)
    im.paste(W.crop((32,0,GI,H)),B); im.paste(W.crop((GI,0,GI+256,H)),A)
    u=u[:0x200]+rimetti(u[0x200:],t,im,1); print('firma',blocco(d,0,u))
    v=(2,0, 0,160,56,120,30784,56,256,16, 0,200,0,120,30784,56,48,16); fo='<2H4B4H4B4H'; assert struct.unpack_from(fo,prg,0x5654)==v
    struct.pack_into(fo,prg,0x5654,2,0, *A,GI-32,120,30784,56,256,H, *B,0,120,30784,56,LB,H); return bytes(prg)
def tutto(ling):
    q=lunghi(ling); m={}; m['TDATA/EVEMES.BIN'],m['PROG/AKRPRG.BIN'],_=messaggi(ling,q); h=F('HDATA/HOPNTEX.BIN'); m['PROG/OPNPRG.BIN'],_=comandi(ling,h)
    m['PROG/OPNPRG.BIN']=firma(h,m['PROG/OPNPRG.BIN'])
    av=_due(h,0x6000,0,lambda im:scrivi(togli(im,(40,75,319,150),170),q['avviso'],font(SB,20),25,82,cx=160),(0x17460,0x1eca0)); m['HDATA/HOPNTEX.BIN']=bytes(h)
    m['TDATA/EVEGRA.BIN'],o=evegra(ling,q); e=F('HDATA/HENDTEX.BIN'); m['PROG/ENDPRG.BIN'],c=crediti(ling,e)
    if q.get('silen'):
        def sil(im):
            im=togli(im,(14,152,316,228),135,True); f=font(SB,15); y=158; dr=ImageDraw.Draw(im)
            for r in q['silen']:
                x=22
                for i,p in enumerate(r.split('#')): dr.text((x,y),p,font=f,fill=(240,70,90) if i%2 else (235,235,235)); x+=f.getlength(p)
                y+=18
            return im
        o.append(_due(e,0x6f800,0,sil,(0x200,0xf420)))
    m['HDATA/HENDTEX.BIN']=bytes(e); return m,o+[av],c
