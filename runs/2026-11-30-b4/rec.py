import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
sup={"3274872404304":["17","27.94","Kenzo Flower Eau de Toilette 100ml Spray"],
"3274872497719":["50","25.28","Kenzo Flower Gift Set 30ml EDP + 75ml Body Lotion"],
"3274872421547":["23","23.97","Kenzo Homme Eau de Toilette Intense 60ml Spray"],
"3386460149341":["50","14.22","Lacoste L'Homme Eau de Toilette 50ml Spray"],
"3386460165969":["50","26.14","Lacoste Original Parfum 100ml Spray"],
"3454960014664":["50","16.31","Lalique Lalique Eau de Parfum 100ml Spray"],
"6299800203771":["29","8.53","Louis Cardin Adore Eau de Parfum 100ml Spray"],
"6299800204389":["33","17.25","Louis Cardin Al Abak Eau de Parfum 100ml Spray"],
"6299800204396":["30","17.25","Louis Cardin Al Abir Eau de Parfum 100ml Spray"],
"6299800204372":["30","17.25","Louis Cardin Al Arij Eau de Parfum 100ml Spray"]}
fid={"3274872404304":"1Wf-8miAhJxMgLo6Y0BMUd3tgVjlyz6Nz","3274872497719":"1a3CEbcr99zuZlA0Wep0Y_SDOVTbOa2KC",
"3274872421547":"1ErJYq2h9fSWbHnLNEYEND9U3qjrN_z7C","3386460149341":"1_J0s5Upn1n_Pg707EOp6rGuRhD2ImNo9",
"3386460165969":"1kNdvuDwSZj3fQfr206fLyAgbw5rzLvXf","3454960014664":"1j_CDLy28KuOKHmXrnYDnVZWLqhnNl2_D",
"6299800203771":"1C7YaN0PsQCPgOljC2NhBdOYNIMgBeaSe","6299800204389":"1pmSrf9wvTMl-3RH5itUNUR2mjmkMsypM",
"6299800204396":"1XtlxFR56clae-CVeltQLHASTcOM8OEf2","6299800204372":"1qMVGxZHlEgm8cEvfQrz463iyR5tZeh3T"}
json.dump(sup,open('sup.json','w'),indent=0,ensure_ascii=False); json.dump(fid,open('fid.json','w'),indent=0)
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=590+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/30/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 30/11/2026 run 4",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
