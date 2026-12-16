import json,sys
sys.path.insert(0,'../../workflow'); from picture_fixes import classify, ISSUES, ONE_PHOTO, NO_PHOTO
V=json.load(open('verdicts.json')); chk=json.load(open('../../workflow/photo_checks.json'))
res=json.load(open('../../results/2026-12-16-b2-photos.json')); have={it['barcode']:set(it['images']) for it in res['items']}
block="""3474636976133 6291107168234 6291107166568 8718719850060 6291107162737 8809968133179 3614274506433 0716170214900 0716170214948 3614274170429 0719346260404 6291107168210 6291107162720 0783320416101 0783320461019 3614273393546 3367729022599 0716170214894 0716170214870 0737052456164 0737052456133 3614273843195 0783320403897 8411061934524 5050456524372 0719346218535 0809280158483 0809280138720 0716170214887 0716170214832 0719346265270 0849017007554 0719346265980 0719346256537 0719346265997 3386460113748 3666057014178 3380810378818 0716170214818 0716170235516 0849017007950 3274872499355 3423222048037 3386460151979 3386460086325 3386460146968 5425039222042 3380810378801 3380810378863 0716170235462 0716170228952 3274872450646 3274872481640""".split()
rows={bc:385+i for i,bc in enumerate(block)}
folders={t:i for i,t in json.load(open('drive_folders.json')).items()}
TODO={n:t for n,_,t in ISSUES}; TODO[ONE_PHOTO[0]]=ONE_PHOTO[1]; TODO[NO_PHOTO[0]]=NO_PHOTO[1]
upd=[];dele=[];ver=[];new=[]
def info(bc):
    v=V.get(bc)
    if v is None: return None
    if bc in chk and chk[bc]['date']=='16/12/2026':
        c=chk[bc]
        if c['verdict']=='ok': return ('ok',None,None,2,'')
        issue=c['issue']; reason=c['reason']
        return ('one',issue,reason,1,f"Checked 16/12 b2: {'+'.join(v['attach'])} attached")
    reason=v['reason']; issue=classify(reason,0)[0]
    return ('none',issue,reason[:1].upper()+reason[1:],0,"Checked 16/12 b2: photos rejected, nothing attached")
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
b2={p['bc']:(p['title'],pid) for p,(pid,_,_) in zip(P,ids)}
for bc,r in rows.items():
    x=info(bc)
    if not x: continue
    kind,issue,reason,n,k=x
    if kind=='ok':
        dele.append(r); ver.append(bc)
    else:
        upd.append({"range":f"'Picture Fixes'!B{r}:D{r}","values":[[issue,reason,TODO[issue]]]})
        upd.append({"range":f"'Picture Fixes'!J{r}:K{r}","values":[[str(n),k]]})
for bc,(title,pid) in b2.items():
    if bc in rows: continue
    x=info(bc)
    if x and x[0]=='ok': continue
    if x: kind,issue,reason,n,k=x
    else: issue,reason,n,k="Photo missing","No photos have been added yet",0,""
    fid=folders.get(bc)
    flink=f"https://drive.google.com/drive/folders/{fid}" if fid else ""
    new.append(["FALSE",issue,reason,TODO[issue],"'"+bc,title,f'=HYPERLINK("{flink}","Open folder")',f'=HYPERLINK("https://admin.shopify.com/store/f1d55c-f7/products/{pid}","Open in Shopify")',"Draft",str(n),k])
json.dump(dict(upd=upd,dele=sorted(dele,reverse=True),ver=ver,new=new),open('pf_changes.json','w'),ensure_ascii=False)
print(len(upd)//2,len(dele),ver,len(new))
for n in new: print(n[:6])
