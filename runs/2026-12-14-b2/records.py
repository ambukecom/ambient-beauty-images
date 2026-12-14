import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); plan=json.load(open('../2026-12-14-b1/plan40.json'))
sup={"0812256024279":["Ariana Grande Thank U, Next Eau de Parfum 100ml Spray","22","33.72"],
"0850051296101":["Atralia Equest Gallop Eau De Parfum 100ml Spray","50","15.31"],
"8809738314678":["Beauty Of Joseon Green Plum Refreshing Cleanser 100ml","50","6.96"],
"8809968130123":["Beauty Of Joseon Green Plum Refreshing Toner AHA + BHA Toner 150ml","50","9.77"],
"0738678004562":["American Crew Forming Cream Gel 150ml","50","8.32"],
"0738678002735":["American Crew Medium Hold Pomade 85g","50","7.92"],
"0716170176819":["Bobbi Brown Art Stick Liquid Lip Lipstick 5ml - Azalea","28","10.43"],
"0716170227290":["Bobbi Brown Autumn Avenue Eye Shadow Palette 10.5g","50","16.96"],
"3614273475730":["Atelier Cologne Orange Toscana Candle 180g","50","21.80"],
"3614273669702":["Atelier Cologne Osmanthus Shanghai Candle 180g","50","21.80"]}
json.dump(sup,open('sup.json','w'),ensure_ascii=False)
fold={p['bc']:p['folder'] for p in plan}; prow={p['bc']:p['plan_row'] for p in plan}
dcat={"Fragrances":"Fragrance","Skincare":"Skincare","Haircare":"Haircare","Makeup":"Makeup","Bath & Body":"Bath and Body"}
r0=1105; A=[];C=[];WS=[];DS=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=r0+i; fl=fold[p["bc"]]; assert prow[p["bc"]]==994+i
    A.append([p["status"]])
    C.append([p["cat_name"],p["vendor"],p["title"],"",p["form"],p["size"],p["unit"],p["gender"],p["bc"],"","","£"+p["price"],"","",str(p["qty"]),"","",fl,"","","12/14/2026",STORE+pid if False else "https://admin.shopify.com/store/f1d55c-f7/products/"+pid,p["note"]])
    n,sl,sp=sup[p["bc"]]
    WS.append([n,str(p["qty"])])
    DS.append([p["bc"],n,p["title"],dcat[p["cat_name"]],pid,vid,iid,sl,str(p["qty"]),sp,p["price"],"","DRAFT","No","","Created 14/12/2026 run 2",str(row)])
    DP.append(["drafted",pid,str(row)])
json.dump(dict(A=A,C=C,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
