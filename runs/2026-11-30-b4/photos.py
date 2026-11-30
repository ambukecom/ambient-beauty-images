import json
rev=json.load(open('review.json')); zi={i['barcode']:i for i in json.load(open('zero_items.json'))}
prod=json.load(open('prod.json'))['values']
R={ # barcode: (main_ok, box_ok, reason for rejected parts)
"6294015182644":(0,1,"main photo cropped – bottom of the bottle cut off"),
"6294015115970":(0,1,"main photo cropped – bottom of the bottle cut off"),
"6294015182651":(0,1,"main photo cropped – bottom of the bottle cut off"),
"6294015110296":(0,1,"main photo is the cap only"),
"6294015183023":(0,1,"main photo cropped – bottom of the bottle cut off"),
"6294015183054":(0,1,"main photo cropped – bottom of the bottle cut off"),
"3274872497719":(0,1,"main photo cut-out broken – bottle washed out, only the poppy left"),
"3454960014664":(0,1,"main photo is the cap only"),
"6294015115192":(0,1,"no main photo in folder"),
"6294015181548":(1,0,"box photo shows the box only, no bottle"),
"3274872483835":(0,0,"main photo cut-out broken – bottle washed out; box photo shows the original Flower EDP bottle, can't confirm La Récolte Parisienne (lotion tube also washed out)"),
"3274872404304":(0,0,"main and box photo cut-outs broken – bottle and box washed out, only the poppy left"),
"3386460165969":(0,0,"main and box photos show Lacoste Original Eau de Parfum (bottle and box read 'Eau de Parfum'), not the Parfum"),
}
out=[];media={}
for it in rev:
    bc=it['barcode']; z=zi[bc]; row=z['row']; r=prod[row-3]
    pid="gid://shopify/Product/"+r[23].rstrip('/').split('/')[-1]
    m,b,why=R.get(bc,(1,1,""))
    L=[]
    if m and 'main' in it['images']: L.append({"originalSource":it['images']['main']['url'],"alt":r[4],"mediaContentType":"IMAGE"})
    if b and 'box' in it['images']: L.append({"originalSource":it['images']['box']['url'],"alt":r[4]+" with box","mediaContentType":"IMAGE"})
    kinds=("main + box" if len(L)==2 else ("main" if m else "box") if L else "")
    out.append(dict(bc=bc,row=row,pid=pid,title=r[4],n=len(L),kinds=kinds,why=why))
    if L: media[pid]=L
json.dump(out,open('photo_plan.json','w'),ensure_ascii=False,indent=0)
json.dump(media,open('media.json','w'),ensure_ascii=False)
for o in out: print(o['row'],o['n'],o['kinds'],o['why'][:50])
print(sum(1 for o in out if o['n']), 'products get photos')
