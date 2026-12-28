import sys,struct,math,stato
r=stato.ram(sys.argv[1]); n=struct.unpack_from('<I',r,0xf1f4)[0]; N={0x1000:('SU',0),0x4000:('GIU',180),0x2000:('DX',90),0x8000:('SX',270),0x3000:('SU DX',45),0xc000:('GIU SX',225),0x9000:('SU SX',315),0x6000:('GIU DX',135)}
for i in range(min(n,220)):
    dx,dz,an,f,k,c=struct.unpack_from('<hhHHHh',r,0xf200+16*i); q,g=N.get(k,('?',0)); m=math.degrees(math.atan2(dx,dz))-c*360/4096; a=((an+2048)*360/4096-c*360/4096)
    print(f,q,'atteso',g,'mosso',round(m)%360,'guarda',round(a)%360,'passo',round(math.hypot(dx,dz)),'cam',c)
