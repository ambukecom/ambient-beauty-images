import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); fid=json.load(open('fid.json'))
sup={"8435415011402":["50","15.07","Jean Paul Gaultier Classique Bath & Shower Gel 200ml"],
"6294015181470":["50","18.50","Jenny Glow Allure Eau de Parfum 100ml Spray"],
"6294015115192":["50","9.01","Jenny Glow Black Cedar Eau de Parfum 80ml Spray"],
"6294015193572":["50","5.76","Jenny Glow Blanc Crystal Ball Eau de Parfum 100ml Spray"],
"6294015182644":["50","15.25","Jenny Glow Coeur Eau De Parfum 80ml Spray"],
"6294015115970":["29","9.01","Jenny Glow Cologne Eau de Parfum 80ml Spray"],
"6294015193596":["50","5.76","Jenny Glow Couture Crystal Ball Eau de Parfum 100ml Spray"],
"6294015193602":["50","5.76","Jenny Glow Eclat Crystal Ball Eau de Parfum 100ml Spray"],
"6294015181500":["50","18.50","Jenny Glow Etoile Eau de Parfum 100ml Spray"],
"6294015182651":["50","15.25","Jenny Glow Etoile Eau de Parfum 80ml Spray"]}
json.dump(sup,open('sup.json','w'),indent=0)
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=560+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/30/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Bath & Body" if p['cat_name']=="Bath & Body" else "Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 30/11/2026 run 1",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
