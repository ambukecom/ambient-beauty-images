import json,collections
D='01/01/2027'; NOW='01/01/2027 07:40'
F={p['id'].split('/')[-1]:p for p in json.load(open('final.json'))['data']['nodes']}
CR=json.load(open('created.json'))
ALL=json.load(open('merges.json'))
M=[m for m in ALL if m['pid'] in F and not m.get('reject') and not m.get('decision')]
tr=json.load(open('tracker.json'))['values']
dr=json.load(open('drafts.json'))['values']
pcl=json.load(open('pcl.json'))['values']
sf=json.load(open('stockfile.json'))['values']
plan=json.load(open('plan.json'))['values']
pad=lambda r,n: r+['']*(n-len(r))
bc2sf={}
for r in sf[1:]:
    r=pad(r,10)
    for b in r[8].replace(';',',').split(','):
        b=b.strip().lstrip("'").lstrip('0')
        if b: bc2sf.setdefault(b,r)
pids=list(collections.OrderedDict((m['pid'],1) for m in M))
row=len(pcl)+1
out=[];moved=[]
for i,r in enumerate(dr,1):
    r=pad(r,17)
    if r[4] in pids:
        f=F[r[4]]; v=[x for x in f['variants']['nodes'] if x['id'].endswith(r[5])]
        assert v,(i,r[:6]); v=v[0]
        s=bc2sf.get(r[0].lstrip("'").lstrip('0'))
        out.append(['Yes',r[0],s[0] if s else '',r[1],f"{f['title']} – {v['title']}",r[4],r[5],r[6],'','Exact',r[7],str(v['inventoryQuantity']),r[9],v['price'],'','',f['status'],'Yes','',f'{D}: moved from Drafts Stock and Price Changes (size merged into one listing)'])
        moved.append({'drow':i,'prow':row,'pid':r[4],'vid':r[5]}); row+=1
newrows={}
for m in M:
    f=F[m['pid']]; t=pad(tr[m['trow']-1],19); vid,inv,_=CR[m['bc']]
    s=bc2sf.get(m['bc'].lstrip('0'))
    name=s[9] if s else t[7]
    out.append(['Yes',m['bc'],t[0],name,f"{f['title']} – {m['val']}",m['pid'],vid,inv,'','Exact',t[8] or (s[6] if s else ''),m['qty'],t[9] or (s[7] if s else ''),f"{float(m['price']):.2f}",'','',f['status'],'Yes','',f'{D}: size merged into one listing'])
    newrows[m['bc']]=row; m['sname2']=name; row+=1
# Products + Website Stock
prod=[];ws=[]
prow=len(json.load(open('prod.json'))['values'])+1
cvmap={x['bc']:x['cv'] for x in json.load(open('ready.json'))}
for m in M:
    cv=cvmap[m['bc']]; f=F[m['pid']]; link=f"https://drive.google.com/drive/folders/{m['folder']}"
    cat='Bath & Body' if cv[0]=='Bath & Body' else cv[0]
    note=f"Merged into existing listing {m['pid']}. Photos attached 01/01 (main{' + box' if m['box'] else ''})."+(f" Box photo not attached: {m['boxnote']}." if not m['box'] and m['boxnote'] else '')
    prod.append(['done','',cat,cv[1],f"{f['title']} – {m['val']}",'',cv[3],cv[4],cv[5],cv[6],m['bc'],'','',f"£{float(m['price']):.2f}",'','',m['qty'],m['val'] if m['kind']!='size' else '','',link,'','','01/01/2027',f"https://admin.shopify.com/store/f1d55c-f7/products/{m['pid']}",note])
    ws.append([m['sname2'],m['qty']])
    m['prow']=prow; prow+=1
json.dump(ALL,open('merges.json','w'),indent=1,ensure_ascii=False)
json.dump({'pcl':out,'pcl_start':len(pcl)+1,'moved':moved,'newrows':newrows,'prod':prod,'prod_start':prow-len(prod),'ws':ws},open('rows.json','w'),ensure_ascii=False)
print('PCL',len(out),'from',len(pcl)+1,'moved',len(moved),'prod',len(prod),'from',prow-len(prod),'ws',len(ws))
print(out[0]); print(out[-1]); print(prod[0])
