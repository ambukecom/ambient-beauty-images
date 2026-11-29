import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); sup=json.load(open('sup.json'))
fid={"8057971187997":"1RrqhmGbue-zUve6Rt5trnOQhdcMlMifm","8056669924050":"1Nl2BiEgUT7YKYUzVBv5-MsG5YHGeTkAT","8057971182053":"1jJmPcuESRuAjpaLQ9xOFCE6QxqQV8I77","8057971180547":"18YwG5lNkN3SM5jmCZWIC567GbLdbUigX","3423222015787":"1j1z00p9cC45J-Uzn03OyEL6jfenITDX0","3614227293953":"1o8Hbjk5LMY3gGVHSXPavzgNa8ydHEaHQ","0887167525559":"1bnQgUDZrG2O3C4iSAeRCCW2r1MrByaet","6290360375038":"1dV2dmc5wzCXGQW5f92MZ6bkFVIvSgKLD","6298042001954":"1pKqA8t6-olrNeQDARWFiM8IxPXSidQeC","6290360376349":"1zLuFCkXcyGLUiqndutk9dITrQIMHO2Kx"}
json.dump(fid,open('fid.json','w'))
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=540+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/29/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 29/11/2026 run 3",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
