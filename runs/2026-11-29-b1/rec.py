import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); fid=json.load(open('fid.json'))
sup={"3614226905062":["50","15.59","Burberry Brit Woman Eau de Parfum 50ml Spray"],
"3616307081108":["20","35.03","Burberry Hero Gift Set 10ml EDT + 10ml EDP + 10ml Parfum + 10ml Parfum Intense"],
"3616301838227":["50","21.99","Burberry Mr. Burberry Eau de Parfum 50ml Spray"],
"3614229829037":["50","29.65","Burberry My Burberry Blush Eau de Parfum 50ml Spray"],
"3614227748606":["50","16.63","Burberry Touch Eau de Parfum 50ml Spray"],
"0088300104406":["50","12.17","Calvin Klein CK Be Eau De Toilette 100ml Spray"],
"3607342401341":["24","10.60","Calvin Klein CK One Shock Eau de Toilette 100ml Spray"],
"3614225671371":["50","11.64","Calvin Klein Eternity Flame Eau de Parfum 50ml Spray"],
"0088300606504":["50","9.81","Calvin Klein Obsession Eau de Toilette 75ml Spray"],
"3607342306134":["50","18.38","Calvin Klein Sheer Beauty Eau de Toilette 100ml Spray"]}
json.dump(sup,open('sup.json','w'),indent=0)
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=520+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/29/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 29/11/2026 run 1",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
