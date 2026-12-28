"""Per i nomi senza voce propria: Wikidata (etichetta inglese) e ricerca nel testo di ja.wikipedia. In parallelo leggero."""
import json,urllib.request,urllib.parse,re,time
from concurrent.futures import ThreadPoolExecutor
N='今西智明 新藤貴行 馬場博年 高橋正人 加津間聡 鎌田政宏 坂元宏知 大津哲也 和田雅弘 樋口和久 降旗剛 菊地秀行 土肥正和 渡部貴司 讃岐平 一色直朗 久保貴美 内堀利広 玉井裕和 佐原美奈子 山田浩子 秋山晃一 村井佳子 阿部裕軌 五月女晃久 高橋康之 うすいしんじ 渡辺よしみつ 日高充 相原高幸 山田耕治 有馬孝哲 菊地忠昭 徳原八州 水野さつき 林隆司 海野大輔 稲垣浩文 内山大輔 富岡英明 渡辺浩孝 久保勝範 干川耕司 西澤冬樹'.split()
def g(u,**k):
    for t in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u+'?'+urllib.parse.urlencode(k),headers={'User-Agent':'credits-reading-check/1.0'}),timeout=20))
        except Exception as e: time.sleep(2+2*t);er=e
    return {'errore':str(er)}
def f(n):
    w=g('https://www.wikidata.org/w/api.php',action='wbsearchentities',search=n,language='ja',uselang='en',format='json',limit=4)
    s=g('https://ja.wikipedia.org/w/api.php',action='query',list='search',srsearch=f'"{n}"',srlimit=4,format='json')
    return n,w.get('errore') or [(x.get('label'),x.get('description')) for x in w.get('search',[])],s.get('errore') or [(x['title'],re.sub('<.*?>','',x['snippet'])[:90]) for x in s.get('query',{}).get('search',[])]
with ThreadPoolExecutor(2) as p:
    for n,w,s in p.map(f,N): print(n,'| WD',w,'| WP',s)
