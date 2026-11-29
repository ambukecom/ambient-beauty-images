import json
P=json.load(open('P.json')); ids=json.load(open('ids.json')); sup=json.load(open('sup.json'))
fid={"3616303455378":"1jRQQrSTkDSf_CAsFQr9husrqAse5VWvF","8411061972656":"1QW_zhchhfEywogW5-Safa37oaa1dgd9Z","8411061133019":"1YvR8SMKqqLnYbI-GCHbVygH6egukVBEQ","8411061043844":"17d2j7wKrEv0hKR8DDGwJ5KtMOUViJKFr","8411061105016":"1vLJTdHNTyaNRtXqtAyrFNH_VKI_7ZkAP","8411061055182":"1zR-m-DmPAnj93lTLiImy95Du-kN2xqbw","8411061071601":"19T510Zs_zTkxN6N7oMGZpfeiiddgIXAx","8411061954966":"1CFEwzSVVPLVv9k-5F8qpYdAGNi5HDLFb","0020714881429":"1Cm06IUB_nBwjFojra9oQL7yIAL9u6ire","8054754403527":"1oq3x3e_w4D9v8Q8e7zyGd0B1GO5nG7uv"}
json.dump(fid,open('fid.json','w'))
A=[];CY=[];WS=[];DS=[];DP=[]
n=lambda g:g.split('/')[-1]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=530+i
    link="https://drive.google.com/drive/folders/"+fid[p['bc']]
    A.append([p['status']])
    CY.append([p['cat_name'],p['vendor'],p['title'],"",p['form'],p['size'],p['unit'],p['gender'],"'"+p['bc'],"","","£"+p['price'],"£"+p['cmp'],"",p['qty'],"","",link,"","","11/29/2026",
              "https://admin.shopify.com/store/f1d55c-f7/products/"+n(pid),p['note']])
    s=sup[p['bc']]
    WS.append([s[2],p['qty']])
    DS.append(["'"+p['bc'],s[2],p['title'],"Fragrance",n(pid),n(vid),n(iid),s[0],p['qty'],s[1],p['price'],p['cmp'],"DRAFT","No","","Created 29/11/2026 run 2",row])
    DP.append(["drafted",n(pid),row])
json.dump(dict(A=A,CY=CY,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
for k in "A CY WS DS DP".split(): print(k, json.dumps(locals()[k],ensure_ascii=False))
