import json,collections
L=lambda f: json.load(open(f))['values']
pad=lambda r,n: r+['']*(n-len(r))
m=json.load(open('m1.json')); tr=L('tracker.json')
planned={pad(r,14)[6].lstrip('0') for r in L('plan.json')[1:] if pad(r,14)[6]}
prod={pad(r,25)[10].lstrip('0') for r in L('prod.json')[2:] if pad(r,25)[10]}
q=collections.defaultdict(list)
for it in m['items']:
    b=it['bc'].lstrip('0')
    if not b or b not in m['trbc']: continue
    row=m['trbc'][b]; t=pad(tr[row-1],19)
    if b in ('3360370512044','3360374507206'): continue
    if t[10]!='Waiting for stock file' or b in planned or b in prod or it['qty'] in ('','0'): continue
    it['trow']=row; it['tr']=t; q[it['cat']].append(it)
cats=['Fragrance','Skincare','Haircare','Makeup','Bath & Body']
plan=[]
for batch in range(1,5):
    got=[]
    for c in cats:
        for _ in range(2):
            if q[c]: got.append(q[c].pop(0))
    while len(got)<10 and q['Fragrance']: got.append(q['Fragrance'].pop(0))
    for it in got: it['batch']=batch; plan.append(it)
for it in plan: print(it['batch'],it['cat'],it['bc'],it['name'],'| joins:',it['tr'][2],it['tr'][5],'| opt',it['tr'][3],it['tr'][4])
json.dump(plan,open('plan40.json','w'))
print(len(plan))
