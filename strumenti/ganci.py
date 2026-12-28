"""ganci.py ita|eng <0x indirizzo minimo> <0x massimo> [modo] : stringa EXTRA per provare i comandi moderni da uno stato vecchio"""
import sys,json,os
q=os.path.dirname(os.path.abspath(__file__))+'/../lavoro/';l,a,b=sys.argv[1],int(sys.argv[2],16),int(sys.argv[3],16)
g=['%x=%x'%(x,y) for x,y in json.load(open(q+f'ganci-{l}.json')) if a<=x<b]
if len(sys.argv)>4:g.append('%x=%x'%(json.load(open(q+f'moderni-{l}.json'))['mvar'],int(sys.argv[4])))
print(','.join(g))
