import json,sys,collections
sys.path.insert(0,'/home/claude/ambient-beauty-images/workflow')
import merge_listings as ml
L=lambda f: json.load(open(f))['values']
pad=lambda r,n: r+['']*(n-len(r))
sf=L('stockfile.json'); tr=L('tracker.json')
code={}
for r in sf[1:]:
    r=pad(r,10)
    code.setdefault(r[0].strip(),r)
bc2sf={}
for r in sf[1:]:
    r=pad(r,10)
    for b in r[8].replace(';',',').split(','):
        b=b.strip().lstrip("'")
        if b: bc2sf.setdefault(b.lstrip('0'),r)
fill={}; miss=[]
for i,r in enumerate(tr[1:],start=2):
    r=pad(r,19)
    if not r[1]:
        s=code.get(r[0].strip())
        if s: fill[i]=[s[8].split(',')[0].strip(), s[9], s[6], s[7]]
        else: miss.append((i,r[0],r[2]))
print('fill',len(fill),'missing code',len(miss),miss[:5])
json.dump(fill,open('tracker_fill.json','w'))
trbc={}
for i,r in enumerate(tr[1:],start=2):
    r=pad(r,19); b=(r[1] or (fill.get(i) or [''])[0]).lstrip('0')
    if b: trbc[b]=(i,r)
cv={}
for cat,f in [('Fragrance','cv_frag.json'),('Skincare','cv_skin.json'),('Haircare','cv_hair.json'),('Makeup','cv_make.json'),('Bath & Body','cv_bb.json')]:
    cv[cat]=L(f)[1:]
items=[]
for cat,rows in cv.items():
    for r in rows:
        r=pad(r,11); items.append(dict(cat=cat,brand=r[1],name=r[2],bc=r[7],price=r[8],qty=r[10],row=r))
intr=[it for it in items if it['bc'] and it['bc'].lstrip('0') in trbc]
print('CV items',len(items),'in tracker',len(intr))
print(collections.Counter(trbc[it['bc'].lstrip('0')][1][10] for it in intr))
# website
pc=L('preclaude.json'); dr=L('drafts.json')
web=[]
for r in pc[1:]:
    r=pad(r,20)
    if r[3] and r[5]: web.append({'title':r[3],'pid':r[5]})
for r in dr[1:]:
    r=pad(r,17)
    if r[4] and r[12]!='ARCHIVED' and r[1]: web.append({'title':r[1],'pid':r[4]})
eb=[pad(r,3)[0] for r in L('ebay.json')[1:] if pad(r,3)[2]=='Listed']
rest=[it for it in items if not (it['bc'] and it['bc'].lstrip('0') in trbc)]
det=ml.detect([{'barcode':it['bc'],'name':it['name']} for it in rest],web,eb)
for it,d in zip(rest,det): it['det']=d
print(collections.Counter(d['action'] for d in det))
json.dump({'items':items,'trbc':{k:v[0] for k,v in trbc.items()}},open('m1.json','w'))
for it in rest:
    if it['det']['action'] not in ('new','duplicate'): print(it['cat'],it['name'],it['bc'],it['det']['action'],it['det']['pids'],it['det']['why'])
