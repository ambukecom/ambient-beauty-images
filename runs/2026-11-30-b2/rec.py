import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
sup={"6294015181517":["50","18.50","Jenny Glow Femiluxe Eau De Parfum 100ml Spray"],
"6294015181524":["50","18.50","Jenny Glow Floraison Eau De Parfum 100ml Spray"],
"6294015117936":["50","9.01","Jenny Glow French Lime Leaves Eau de Parfum 80ml Spray"],
"6294015183061":["50","15.25","Jenny Glow Love Eau De Parfum 100ml Spray"],
"6294015181531":["50","18.50","Jenny Glow Lush Eau De Parfum 100ml Spray"],
"6294015193626":["50","5.76","Jenny Glow Luxe Crystal Ball Eau de Parfum 100ml Spray"],
"6294015181548":["50","18.50","Jenny Glow Merakl Eau De Parfum 100ml Spray"],
"6294015153507":["50","9.01","Jenny Glow Neroli Eau de Parfum 80ml Spray"],
"6294015110296":["50","9.01","Jenny Glow Peony Eau de Parfum 80ml Spray"],
"6294015182668":["43","15.25","Jenny Glow Perle Eau De Parfum 80ml Spray"]}
fid={"6294015181517":"15p74SPACNQllCqhRkVADHHuhH6jfc8mn","6294015181524":"1kAnVI-DnV-hIrV_kOZdMTu85hsn9sqSW",
"6294015117936":"13ICvQQiyBAMiXsY_m4u2_trC14WZqt86","6294015183061":"19AtRdcMuZmSM6_lcnl-0IjEoqohdZJAu",
"6294015181531":"1pVzc5o_05hGGu3H9WANLtDy6IHgpFojP","6294015193626":"1HyYEv_3GGquhR0rdvnN1MaYU8WjGNEYf",
"6294015181548":"1DbxJeDeR0pb3cEhHcZD7ERYhPG68XFKS","6294015153507":"1trf1GqetyMCTe-ycfZKaVVcreO-erlrX",
"6294015110296":"18nzDtm4VL8T1YtUZ9T8uYtdlnm_7ywBM","6294015182668":"1FLeTMMGbhToRSi93Sj5XZPiXVtZzNlpR"}
json.dump(sup,open('sup.json','w'),indent=0); json.dump(fid,open('fid.json','w'),indent=0)
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=570+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/30/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 30/11/2026 run 2",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
