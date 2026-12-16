import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); plan=json.load(open('plan40.json'))
pl={p['bc']:p for p in plan}
SUP={"3386460151979":["Coach Dreams Moonlight Eau de Parfum 60ml Spray","18","25.05"],
"3386460086325":["Coach for Men Eau de Toilette 100ml Spray","50","31.55"],
"3386460146968":["Coach Love Gift Set 50ml EDP + 7.5ml EDP","50","30.58"],
"5425039222042":["Cuba Authentic Flame Man Eau de Toilette 100ml Spray","19","5.54"],
"3380810378801":["Clarins Soothing Toning Face Lotion 200ml","50","8.95"],
"3380810378863":["Clarins Soothing Toning Face Lotion 400ml","50","16.10"],
"0716170235462":["Bobbi Brown Crushed Oil-Infused Gloss 6ml - Force of Nature","21","12.46"],
"0716170228952":["Bobbi Brown Crushed Oil-Infused Gloss 6ml - Love Letter","27","12.46"],
"3274872450646":["Givenchy Gentleman Society Deodorant Stick 75ml","50","16.99"],
"3274872481640":["Givenchy Gentleman Society Shower Gel 200ml","50","18.34"]}
json.dump(SUP,open('sup.json','w'),ensure_ascii=False,indent=0)
row0=1174; A=[];C=[];D=[];W=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    r=row0+i; q=pl[p['bc']]; s=SUP[p['bc']]
    A.append([p['status']])
    C.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],p['bc'],"","","£"+p['price'],"","",p['qty'],"","",q['folder'],"","","12/16/2026","https://admin.shopify.com/store/f1d55c-f7/products/"+pid,p['note']])
    D.append([p['bc'],s[0],p['title'],q['cat'],pid,vid,iid,s[1],p['qty'],s[2],p['price'],"","DRAFT","No","","Created 16/12/2026 run 1",str(r)])
    W.append([s[0],str(p['qty'])])
    DP.append(["drafted",pid,str(r)])
json.dump(dict(A=A,C=C,D=D,W=W,DP=DP),open('records.json','w'),ensure_ascii=False)
print(json.dumps(A));print(json.dumps(W,ensure_ascii=False));print(json.dumps(DP))
