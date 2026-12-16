import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); plan=json.load(open('../2026-12-16-b1/plan40.json'))
pl={p['bc']:p for p in plan}
SUP={"5425017735755":["Cuba Prestige Platinum Eau de Toilette 90ml Spray","23","5.54"],
"0085715962324":["DKNY 24/7 Electric Eau de Parfum 100ml Spray","26","19.64"],
"0085715950444":["DKNY 24/7 For Her Eau de Parfum 100ml Spray","50","13.14"],
"0022548173701":["DKNY Be Delicious Fresh Blossom Eau de Parfum 50ml Spray","50","10.60"],
"0020714215552":["Clinique Take The Day Off Cleansing Balm 125ml","50","14.22"],
"8809598452305":["Cosrx Advanced Snail Hydrogel Eye Patch - 60pcs","44","12.06"],
"0716170228938":["Bobbi Brown Crushed Oil-Infused Gloss 6ml - New Romantic","22","12.46"],
"0716170219738":["Bobbi Brown Day-To-Night Glow Eye, Cheek & Lip Set 4 Pieces","50","15.65"],
"3423222081416":["Narciso Rodriguez All Of Me Shower Gel 200ml","1","15.31"],
"5060412679459":["Ted Baker Cosmic Crush Uplifting Body Wash 250ml","42","6.04"]}
json.dump(SUP,open('sup.json','w'),ensure_ascii=False,indent=0)
row0=1184; A=[];C=[];D=[];W=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    r=row0+i; q=pl[p['bc']]; s=SUP[p['bc']]
    assert q['batch']==2
    A.append([p['status']])
    C.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],p['bc'],"","","£"+p['price'],"","",str(p['qty']),"","",q['folder'],"","","12/16/2026","https://admin.shopify.com/store/f1d55c-f7/products/"+pid,p['note']])
    D.append([p['bc'],s[0],p['title'],q['cat'],pid,vid,iid,s[1],str(p['qty']),s[2],p['price'],"","DRAFT","No","","Created 16/12/2026 run 2",str(r)])
    W.append([s[0],str(p['qty'])])
    DP.append(["drafted",pid,str(r)])
json.dump(dict(A=A,C=C,D=D,W=W,DP=DP),open('records.json','w'),ensure_ascii=False)
print(json.dumps(dict(A=A,C=C),ensure_ascii=False))
