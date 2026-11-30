import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
sup={"6294015183047":["50","15.25","Jenny Glow Pretty Little Notes Eau De Parfum 100ml Spray"],
"6294015182675":["50","15.25","Jenny Glow Reve Eau De Parfum 80ml Spray"],
"6294015183023":["50","15.25","Jenny Glow Scenti Closet Eau De Parfum 100ml Spray"],
"6294015182682":["50","15.25","Jenny Glow Senteur Eau De Parfum 80ml Spray"],
"6294015182699":["50","15.25","Jenny Glow Soleil Eau De Parfum 80ml Spray"],
"6294015193657":["50","5.76","Jenny Glow Vogue Crystal Ball Eau de Parfum 100ml Spray"],
"6294015153569":["50","9.01","Jenny Glow Wild Orchid Pour Femme Eau de Parfum 80ml Spray"],
"6294015183054":["50","15.25","Jenny Glow Yours Truly Eau De Parfum 80ml Spray"],
"3414200640015":["50","10.43","Joop! Jump Eau de Toilette 100ml Spray"],
"3274872483835":["50","38.17","Kenzo Flower by Kenzo La Récolte Parisienne Gift Set 75ml EDP + 10ml EDP + 75ml Body Lotion"]}
fid={"6294015183047":"1bLU1G6WoA8SHAzWXMUER6vvjW7hXkppS","6294015182675":"1ycuT7hmEBSvw6w1PV-j2J_TZJf2pmh5U",
"6294015183023":"1PZ5Twz9l1iyZzqpymzXXfJN1t24urVCz","6294015182682":"1-NG5gkpcdHK7-fNTeP4YOLjc5DfRsuSd",
"6294015182699":"1Av1GL3ytOXYTNurNfu3y5ENJo2cWYjrf","6294015193657":"1z7LWjWLMj3fr-sTs0WxptRHyAh07l_7y",
"6294015153569":"1bQgvIbXncUMTVw-I0VFvN40xrJd-4Q-x","6294015183054":"1KbJs9DrPrv2ol5xGqXCTzVUI7nsIU74F",
"3414200640015":"1pbSEQR5E5zuNrjTt1dUYljlFND4pvuST","3274872483835":"1M045she8hnPKcn54CEVvk3CvQdLyD0xl"}
json.dump(sup,open('sup.json','w'),indent=0,ensure_ascii=False); json.dump(fid,open('fid.json','w'),indent=0)
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=580+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/30/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 30/11/2026 run 3",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
