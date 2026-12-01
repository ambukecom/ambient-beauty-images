import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); items={r[0]:r for r in json.load(open('items.json'))}
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=620+i; it=items[p['bc']]
    link="https://drive.google.com/drive/folders/"+it[10]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","12/01/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    WS.append([it[9],p['qty']])
    DS.append(["'"+p['bc'],it[9],p['title'],"Fragrance",n(pid),n(vid),n(iid),it[7],p['qty'],it[8],p['price'],p['cmp'],"DRAFT","No","","Created 01/12/2026 run 2",row])
    DP.append(["drafted",n(pid),row])
    assert str(p['qty'])==it[6] and p['price']==it[4] and p['cmp']==it[5]
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
