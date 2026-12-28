"""stato_mod.py <stato> <ita|eng> <uscita> [modo] : porta uno stato sul disco coi comandi moderni (codice, agganci e scelta scritti nello stato, senza trucchi)."""
import sys,os,json,gzip,struct,subprocess
Q=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Q);L=Q+'/../lavoro/'
import stato
def fai(a,l,c,modo=1):
    subprocess.run([sys.executable,Q+'/aggiorna_stato2.py',a,L+f'disco-{l}-moderni/Devilman {l.upper()}.bin',c],check=True,stdout=subprocess.DEVNULL)
    d=bytearray(gzip.decompress(open(c,'rb').read()));r=stato.ram(c);o=d.find(bytes(r[0x1f3400:0x1f4400]))-0x1f3400;assert bytes(d[o:o+0x200000])==bytes(r)
    import moderni;lab=json.load(open(L+f'moderni-{l}.json'));n=[]
    for f,p,v,w,x in moderni.ganci(lab):
        k=o+(x&0x1fffff)
        if struct.unpack_from('<I',d,k)[0] in(v,w): n.append((x,w))
    # i due agganci dello stesso programma valgono solo insieme
    z={x for x,_ in n}
    for x,w in n:
        if 0x800bc000<=x<0x800c2000 and not {0x800bcb98,0x800bcb9c,0x800c1cc0,0x800bc6bc,0x800bc6c0}<=z: continue
        struct.pack_into('<I',d,o+(x&0x1fffff),w)
    struct.pack_into('<I',d,o+(lab['mvar']&0x1fffff),modo);open(c,'wb').write(gzip.compress(bytes(d),1));return [hex(x) for x in sorted(z)]
if __name__=='__main__':print(fai(*sys.argv[1:4],int(sys.argv[4]) if len(sys.argv)>4 else 1))
