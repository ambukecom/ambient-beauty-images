import json
s=json.load(open('../2026-12-10-b4/state.json'))
pc=json.load(open('../../workflow/photo_checks.json'))
g=lambda i:f"gid://shopify/Product/{i}"
# workflow products (created >= 2026-10-25) updated since b4, from Shopify query
D="""15956521517396 ACTIVE 74940547694932
15987190497620 UNLISTED 75253472198996
15995844919636 UNLISTED 75377195647316
16003381297492 UNLISTED 75396060807508,75396060840276
16016818307412 ACTIVE 75516806332756
16018698731860 ACTIVE 75634416255316,75634416288084
16018698797396 UNLISTED 75760000598356,75760000631124
16018699190612 ACTIVE 75533758529876,75533758562644
16024140448084 UNLISTED 75634913575252,75634913608020
16027822588244 UNLISTED 75594696098132,75594696130900
16033854226772 ACTIVE 75625260482900,75625260515668
16059631272276 ACTIVE 75864396923220,75864396955988
16085608923476 DRAFT 75977458581844"""
new=[l.split()[0] for l in open("ids.txt")]
changed=[]
for l in D.splitlines():
    i,st,m=l.split(); m=m.split(",")
    k=g(i); old=s.get(k)
    if st in ("DRAFT","UNLISTED"):
        s[k]=[st,len(m),m]
        if not old or old[2]!=m or old[0]!=st: changed.append((i,st,old))
    elif k in s:
        del s[k]; changed.append((i,"removed",old))
for i in new: s[g(i)]=["DRAFT",0,[]]
json.dump(s,open("state.json","w"))
print(len(s)); [print(c) for c in changed]
# unchecked media
mp={}
for k,(st,n,m) in s.items():
    if n: mp[k]=m
bc_media={tuple(sorted(v["media"])) for v in pc.values()}
unc=[k for k,m in mp.items() if tuple(sorted(m)) not in bc_media]
print("unchecked:",unc)
