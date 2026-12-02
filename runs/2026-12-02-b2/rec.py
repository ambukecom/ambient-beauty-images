import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
sup=json.load(open('../2026-12-02-b1/sup.json'))
plan={x['bc']:x for x in json.load(open('../2026-12-02-b1/plan40.json')) if x['batch']==2}
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=650+i; it=plan[p['bc']]; s=sup[p['bc']]
    assert str(p['qty'])==it['qty'] and p['price']==it['price'] and p['cmp']==it['cmp'] and p['gender']==it['gender']
    link="https://drive.google.com/drive/folders/"+it['fid']
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","12/02/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 02/12/2026 run 2",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
