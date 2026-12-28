"""Ripete piano (una richiesta ogni 5 s, rispettando Retry-After) le ricerche su ja.wikipedia respinte con 429. Uso: letture3.py <uscita di letture2>"""
import sys,re,time,json,urllib.request,urllib.parse,urllib.error,os
p=sys.argv[1]
for _ in range(150):
    t=open(p,encoding='utf8').read()
    if re.search('^西澤冬樹.*WP',t,re.M):break
    time.sleep(4)
N=[r.split(' |')[0] for r in t.split('\n') if '| WP HTTP' in r]
print('da ripetere',len(N),N,flush=True);print(t[t.find('菊地忠昭'):],flush=True);time.sleep(30)
for n in N:
    q=urllib.parse.urlencode(dict(action='query',list='search',srsearch=f'"{n}"',srlimit=5,format='json'))
    for k in range(4):
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request('https://ja.wikipedia.org/w/api.php?'+q,headers={'User-Agent':'credits-reading-check/1.0'}),timeout=20))
            print(n,[(x['title'],re.sub('<.*?>','',x['snippet'])[:110]) for x in j['query']['search']],flush=True);break
        except urllib.error.HTTPError as e:
            time.sleep(max(20,int(e.headers.get('Retry-After') or 0)))
        except Exception as e: print(n,e,flush=True);time.sleep(5)
    else: print(n,'NON LETTO',flush=True)
    time.sleep(5)
