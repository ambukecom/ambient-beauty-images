import json,re
D='31/12/2026'
F={p['id'].split('/')[-1]:p for p in json.load(open('final.json'))['data']['nodes']}
M=json.load(open('merges.json')); C=json.load(open('created.json'))
tr=json.load(open('tracker.json'))['values']
plan=json.load(open('../2026-12-31-b1/plan40.json'))
dp=json.load(open('dp.json'))['values'] if False else None
pad=lambda r,n: r+['']*(n-len(r))
P={x['bc']:x for x in plan}
links={r[6]:(i,r[8]) for i,r in enumerate(json.load(open('dprows.json'))['values'],2642)}
done=[m for m in M if not m['reject'] and not m.get('decision')]
ws=[];prod=[];dpu=[];tru=[]
row=2746
for m in done:
    x=P[m['bc']]; cv=x['row']; f=F[m['pid']]; t=pad(tr[m['trow']-1],19)
    ws.append([t[7],m['qty']])
    title=f"{f['title']} – {m['val']}"
    dprow,link=links[m['bc']]
    prod.append(['done','',x['cat'],x['brand'],title,'',cv[3],cv[4],cv[5],cv[6],m['bc'],'','',f"£{float(m['price']):.2f}",'','',m['qty'],m['val'] if m['kind']!='size' else '','',link,'','','12/31/2026',f"https://admin.shopify.com/store/f1d55c-f7/products/{m['pid']}",
      f"Merged into existing listing {m['pid']}. Photos attached 31/12 (main{' + box' if m['box'] else ''})."+ (f" Box photo not attached: {m['boxnote']}." if not m['box'] and m['boxnote'] else '')])
    m['prow']=row; m['dprow']=dprow; row+=1
json.dump(M,open('merges.json','w'),indent=1)
json.dump({'ws':ws,'prod':prod},open('rows2.json','w'),ensure_ascii=False)
print(len(ws),len(prod))
