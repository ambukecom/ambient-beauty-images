import json
R={ # barcode: (attach list, rejection reason or "")
"0719346265980":(["box"],"main photo is a close-up of the bottle neck and bow only – whole bottle not visible (cropped)"),
"0809280138720":(["box"],"main: white jar edges ragged / washed out in the cut-out"),
"0809280158483":(["box"],"main: white jar edges ragged / washed out in the cut-out"),
"3386460113748":(["box"],"main: bottle cropped – bottom of the bottle cut off"),
"3386460146968":(["box"],"main: 7.5ml travel spray washed out and ragged in the cut-out"),
"3423222081416":([],"main: cropped close-up of the cap/top only (looks like the EDP bottle, not the shower gel); box: box washed out in the cut-out"),
"6291107168210":([],"main: close-up of the cap only; box: cut-out broken – box lost, only fragments left"),
"8411061934524":([],"main: close-up of the cap only, bottle washed out in the cut-out; no box photo"),
"3666057014178":(["main"],"box: box washed out in the cut-out"),
}
res=json.load(open('../../results/2026-12-16-b2-photos.json'))
T=dict(l.rstrip('\n').split('|') for l in open('titles.txt'))
ready={a:(b,c) for a,b,c in json.load(open('ready.json'))}
out={}
for it in res['items']:
    bc=it['barcode']; im=it['images']
    att,why=R.get(bc,(list(im.keys()),""))
    att=[k for k in ['main','box'] if k in att and k in im]
    out[bc]=dict(pid=ready[bc][0],title=T[bc],attach=att,reason=why,
        media=[{"originalSource":im[k]['url'],"alt":T[bc]+(" with box" if k=='box' else ""),"mediaContentType":"IMAGE"} for k in att])
json.dump(out,open('verdicts.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter(tuple(v['attach']) for v in out.values()))
# mutation
att=[(bc,v) for bc,v in out.items() if v['media']]
print(len(att))
q="mutation("+",".join(f"$m{i}:[CreateMediaInput!]" for i in range(len(att)))+"){"+" ".join(f'a{i}: productUpdate(product:{{id:"gid://shopify/Product/{v["pid"]}"}}, media:$m{i}){{ product{{ id media(first:5){{nodes{{id}}}} }} userErrors{{ field message }} }}' for i,(bc,v) in enumerate(att))+"}"
open('mediamut.txt','w').write(q)
json.dump({f"m{i}":v['media'] for i,(bc,v) in enumerate(att)},open('mediavars.json','w'),ensure_ascii=False)
json.dump([bc for bc,v in att],open('media_order.json','w'))
print(len(q), len(open('mediavars.json').read()))
