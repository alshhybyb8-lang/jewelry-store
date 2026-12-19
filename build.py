# Builds data.js for the site from the app's show/prices documents
import json,sys
show=json.load(open('show.json'));pr=json.load(open('prices.json'))
P=pr['p'];items=[]
for x in sorted([i for i in show['items'] if not i.get('del') and not i.get('sold')],key=lambda i:-i['t']):
    p=P.get(x['item'],0)
    if not p or not x.get('w'):continue
    fee=x.get('fee') or 0
    total=round(x['w']*p+fee if x.get('ft')=='pc' else x['w']*(p+fee),2)
    items.append({'id':x['id'],'img':'img/%s.jpg'%x['img'],'cat':x['item'],'name':'' if x.get('name')=='قطعة' else x.get('name',''),'w':x['w'],'price':round(total)})
fx=json.load(open('fx.json')) if __import__('os').path.exists('fx.json') else {}
out={'fx':{k:fx[k] for k in ('usd','eur') if fx.get(k)},'updated':pr['u'],'gram':{k:P[k] for k in ['sa21','it18','lb18','us21','us18'] if k in P},'scrap':{k:P[k] for k in ['ks21','ks18'] if k in P},'chg':{k:v for k,v in pr.get('chg',{}).items() if k in ('ks21','ks18') and v},'items':items}
open(sys.argv[1],'w').write('window.STORE_DATA='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(items),'pieces')
