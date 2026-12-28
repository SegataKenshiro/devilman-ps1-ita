"""Cerca su ja.wikipedia la lettura in kana dei nomi dei titoli di coda (prima riga della voce)."""
import json,urllib.request,urllib.parse,re,time,sys
N='''永井豪 三木眞一郎 田中亮一 古澤徹 坂井寿美江 山田美穂_(声優) 山田美穂 津村まこと 瀧本富士子 幸田夏穂 柚木涼香 袖木涼香 高瀬右光 星野充昭 山本圭子 山野井仁 中博史 田中敦子_(声優) 阿久悠 三沢郷 十田敬三 都倉俊一
鵜之澤伸 今西智明 新藤貴行 馬場博年 高橋正人 加津間聡 鎌田政宏 坂元宏知 大津哲也 和田雅弘 樋口和久 降旗剛 菊地秀行 土肥正和 渡部貴司 讃岐平 一色直朗 久保貴美 内堀利広 玉井裕和 佐原美奈子 山田浩子 秋山晃一 村井佳子 阿部裕軌 五月女晃久 高橋康之 うすいしんじ 渡辺よしみつ 日高充 相原高幸 山田耕治 有馬孝哲 菊地忠昭 徳原八州 水野さつき 高橋剛 高橋剛_(音響監督) 幸森軍也 林隆司 海野大輔 稲垣浩文 内山大輔 富岡英明 渡辺浩孝 久保勝範 干川耕司 西澤冬樹'''.split()
R={}
for i in range(0,len(N),20):
    q=urllib.parse.urlencode(dict(action='query',format='json',prop='extracts',exintro=1,explaintext=1,exchars=260,exlimit=20,redirects=1,titles='|'.join(N[i:i+20])))
    j=json.load(urllib.request.urlopen(urllib.request.Request('https://ja.wikipedia.org/w/api.php?'+q,headers={'User-Agent':'credits-reading-check/1.0'}),timeout=25))
    for r in j['query'].get('redirects',[]): print('rimando',r['from'],'->',r['to'])
    for p in j['query']['pages'].values():
        print(p['title'],'|','ASSENTE' if 'missing' in p else re.sub(r'\s+',' ',p.get('extract',''))[:170])
    time.sleep(1)
