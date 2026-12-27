"""python3 apply_live.py N  -> writes live_add_N_k.txt mutations and live_plan_N.json"""
import json,sys
from live_cls import cls
N=sys.argv[1]
R=json.load(open(f'../../results/2026-12-27-b2-live{N}.json'))
P=json.load(open('live_prod.json')); L={r['bc']:r for r in json.load(open('live.json'))}
V=json.load(open('live_verdicts.json'))
plan=[]
for it in R['items']:
  bc=it['barcode']; r=L[bc]; p=P[r['pid']]
  rej=V.get(bc,{})
  add=[];remove=[]
  for kind in ('main','box'):
    im=it['images'].get(kind)
    if not im or kind in rej: continue
    old=[m for m in p['media']['nodes'] if cls(m['image']['url'],p['handle'])==kind]
    alt=(old[0]['alt'] if old and old[0].get('alt') else (r['title'] if kind=='main' else r['title']+' with box'))
    add.append({'kind':kind,'url':im['url'],'alt':alt}); remove+= [m['id'] for m in old]
  missing=[k for k in r['new'] if k not in it['images']]
  plan.append({'bc':bc,'pid':r['pid'],'title':r['title'],'add':add,'remove':remove,'rej':rej,'missing':missing,'problems':it['problems']})
json.dump(plan,open(f'live_plan_{N}.json','w'),indent=1)
muts=[];cur=[]
def flush():
  if cur: muts.append('mutation{'+' '.join(cur)+'}'); cur.clear()
for i,x in enumerate(plan):
  if not x['add']: continue
  media=','.join('{originalSource:%s,alt:%s,mediaContentType:IMAGE}'%(json.dumps(a['url']),json.dumps(a['alt'])) for a in x['add'])
  s='p%d:productUpdate(product:{id:"gid://shopify/Product/%s"},media:[%s]){product{id} userErrors{field message}}'%(i,x['pid'],media)
  if sum(len(c) for c in cur)+len(s)>14500: flush()
  cur.append(s)
flush()
for k,m in enumerate(muts): open(f'live_add_{N}_{k}.txt','w').write(m)
print(len(plan),'products;',sum(1 for x in plan if x['add']),'with adds;',sum(len(x['add']) for x in plan),'photos;',len(muts),'mutations', [len(m) for m in muts])
print('rejected:',[(x['bc'],x['rej']) for x in plan if x['rej']]); print('missing:',[(x['bc'],x['missing']) for x in plan if x['missing']])
