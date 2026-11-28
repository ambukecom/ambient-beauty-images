import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
fid={"5060426150005":"10a0GVn6cRS0LLZTU_eOrXvsZXOF1sDMD","5060426157066":"1V_eBRj5j6zRoSEOLSvOgdGWTHGL8Fl9U",
"8411061916964":"1Wn1PBAD4FoI6IcNnEnC-vnZGyaGu5abz","6281085034430":"1ABkKYi5iueQDwYD5DKGWSmjoISZoMy7x",
"5060523019182":"14CGEKv6oNcatrqjKGi-IvZcgXM0MUA97","0022548420126":"1UP_MMgHOK2WWdWJDYCKMDTOhlnEQzntW",
"0022548427514":"1OkGsBp3dnbeFyuGOx4ZnLAmfJIe4JJxH","7640496671976":"1CAMczEbySsh4QYOQ2_aaGcLjW0H_fFJy",
"7640496672485":"1eFjdJ2mPgwSYFOmYtAgOBg6ZO1jvHEu4","7640496670139":"1Y4E8VRJ3sOWYTDBoswoAjyfZN2kvaskg"}
sup={"5060426150005":["50","13.14","Sarah Jessica Parker Lovely Eau de Parfum 100ml Spray"],
"5060426157066":["50","11.52","Sarah Jessica Parker Lovely You Eau de Parfum 100ml Spray"],
"8411061916964":["50","4.68","Shakira Dream Eau de Toilette 50ml Spray"],
"6281085034430":["45","10.95","Surrati Oud For Greatness Extrait De Parfum 100ml Spray"],
"5060523019182":["50","11.74","Ted Baker Original Skinwear Eau de Toilette 200ml Spray"],
"0022548420126":["50","26.99","Tommy Hilfiger Impact Eau de Toilette 100ml Spray"],
"0022548427514":["50","25.05","Tommy Hilfiger Impact Intense Eau de Parfum 100ml Spray"],
"7640496671976":["50","21.80","Tommy Hilfiger Tommy Forever Eau de Toilette 100ml Spray"],
"7640496672485":["50","20.72","Tommy Hilfiger Tommy Forever Gift Set 100ml EDT + 100ml Body Wash"],
"7640496670139":["50","14.62","Tommy Hilfiger Tommy Girl Eau de Toilette 100ml Spray"]}
json.dump(sup,open('sup.json','w'),indent=0); json.dump(fid,open('fid.json','w'))
A=[];CY=[];WS=[];DS=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=510+i; n=lambda g:g.split('/')[-1]
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/28/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 28/11/2026 run 4",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
