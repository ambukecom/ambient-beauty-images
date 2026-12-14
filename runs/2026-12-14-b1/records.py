import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); sup=json.load(open('sup.json')); plan=json.load(open('plan40.json'))
fold={p['bc']:p['folder'] for p in plan}
dcat={"Fragrances":"Fragrance","Skincare":"Skincare","Haircare":"Haircare","Makeup":"Makeup","Bath & Body":"Bath and Body"}
r0=1095; A=[];C=[];WS=[];DS=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=r0+i; fl=fold[p["bc"]]
    A.append([p["status"]])
    C.append([p["cat_name"],p["vendor"],p["title"],"",p["form"],p["size"],p["unit"],p["gender"],p["bc"],"","","£"+p["price"],"","",str(p["qty"]),"","",fl,"","","12/14/2026","https://admin.shopify.com/store/f1d55c-f7/products/"+pid,p["note"]])
    n,sl,sp=sup[p["bc"]]
    WS.append([n,str(p["qty"])])
    DS.append([p["bc"],n,p["title"],dcat[p["cat_name"]],pid,vid,iid,sl,str(p["qty"]),sp,p["price"],"","DRAFT","No","","Created 14/12/2026 run 1",str(row)])
    DP.append(["drafted",pid,str(row)])
WS.append([sup["DUP_0738678002728"][0],"0"])
json.dump(dict(A=A,C=C,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in ['A','WS','DS','DP']: print(k, json.dumps(locals()[k],ensure_ascii=False))
