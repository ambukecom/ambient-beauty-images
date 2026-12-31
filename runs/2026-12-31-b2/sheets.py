import json,collections
D='31/12/2026'
F={p['id'].split('/')[-1]:p for p in json.load(open('final.json'))['data']['nodes']}
M=json.load(open('merges.json'))
C=json.load(open('created.json'))
tr=json.load(open('tracker.json'))['values']
dr=json.load(open('drafts.json'))['values']
sf=json.load(open('stockfile.json'))['values']
plan=json.load(open('../2026-12-31-b1/plan40.json'))
pad=lambda r,n: r+['']*(n-len(r))
bc2code={}
for r in sf[1:]:
    r=pad(r,10)
    for b in r[8].replace(';',',').split(','):
        b=b.strip().lstrip("'").lstrip('0')
        if b: bc2code.setdefault(b,r)
done=[m for m in M if not m['reject'] and not m.get('decision')]
pids=list(collections.OrderedDict((m['pid'],1) for m in done))
moves=[]  # existing variants in DR
for i,r in enumerate(dr,1):
    r=pad(r,17)
    if r[4] in pids:
        moves.append((i,r))
pcl=[];row=1994
movedrows=[]
for i,r in moves:
    pid=r[4]; f=F[pid]; v=[x for x in f['variants']['nodes'] if x['id'].endswith(r[5])][0]
    s=bc2code.get(r[0].lstrip("'").lstrip('0'))
    code=s[0] if s else ''
    opt=v['title']
    pcl.append(['Yes',r[0],code,r[1],f"{f['title']} – {opt}",pid,r[5],r[6],'','Exact',r[7],str(v['inventoryQuantity']),r[9],v['price'],'','',f['status'],'Yes','',f'{D}: moved from Drafts Stock and Price Changes (size merged into one listing)'])
    movedrows.append((i,row,pid,r[5],r[0]))
    row+=1
newrows={}
for m in done:
    f=F[m['pid']]; t=pad(tr[m['trow']-1],19); vid,inv,_=C[m['bc']]
    pcl.append(['Yes',m['bc'],t[0],t[7],f"{f['title']} – {m['val']}",m['pid'],vid,inv,'','Exact',t[8],m['qty'],t[9],f"{float(m['price']):.2f}",'','',f['status'],'Yes','',f'{D}: size merged into one listing'])
    newrows[m['bc']]=row; row+=1
json.dump({'pcl':pcl,'moved':movedrows,'newrows':newrows},open('pcl_rows.json','w'),ensure_ascii=False)
print(len(pcl),'PCL rows 1994-',row-1); print('moves',[(a,b,c) for a,b,c,_,_ in movedrows])
for r in pcl[:2]+pcl[15:17]: print(r)
