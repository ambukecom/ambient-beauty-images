import json,re,sys
sys.path.insert(0,'../../workflow'); import merge_listings as ml
tr=json.load(open('tracker.json'))['values']
plan=json.load(open('../2026-12-31-b1/plan40.json'))
L={p['id'].split('/')[-1]:p for p in json.load(open('live.json'))['data']['nodes']}
ready=set(open('ready.txt').read().split())
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower().replace('é','e').replace('è','e')).strip('-')
out=[]
for x in plan:
    if x['bc'] not in ready: continue
    r=tr[x['trow']-1]; r=r+['']*(19-len(r))
    p=L[x['tr'][5]]; H=r[7]; t=r[4]
    if t=='Size':
        val=re.sub(r'(\d) ml',r'\1ml',x['row'][4]+x['row'][5]); kind='size'; oname='Size'
    else:
        val=H.split(' - ',1)[1].strip()
        m=re.search(r'(\d+(?:\.\d+)?(?:g|ml))\s*-',H)
        kind='shade' if x['cat']=='Makeup' else 'option'
        oname=p['options'][0]['name'] if p['options'][0]['name']!='Title' else ('Shade' if kind=='shade' else 'Option')
        if kind=='option' and m:
            # size differs from the listing's existing size -> add it
            cur=re.search(r'(\d+(?:\.\d+)?(?:g|ml))\b',p['title'])
            if cur and cur.group(1)!=m.group(1): val=f"{val} {m.group(1)}"
    cur=None
    if p['options'][0]['name']=='Title':
        if kind=='size': cur=ml.SIZE.findall(p['title'])[-1].replace(' ','')
        else: cur=re.split(r' [–—-] ',p['title'])[-1].strip()
    out.append(dict(bc=x['bc'],pid=x['tr'][5],cat=x['cat'],kind=kind,frag=x['cat']=='Fragrance',oname=oname,val=val,cur=cur,
        price=x['price'],qty=x['qty'],code=r[0],sname=H,trow=x['trow'],handle=p['handle'],slug=p['handle']+'-'+slug(val),title=p['title'],status=p['status'],batch=x['batch']))
json.dump(out,open('merges.json','w'),indent=1)
for o in out: print(o['pid'],o['kind'],o['oname'],'|',o['cur'],'+',o['val'],'|',o['slug'])
