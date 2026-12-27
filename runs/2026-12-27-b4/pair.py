import json,sys
from PIL import Image
r={}
for j in ['fixes','photos']:
    for it in json.load(open(f'results/2026-12-27-b4-{j}.json'))['items']: r[it['barcode']]=it
out=sys.argv[1]; bcs=sys.argv[2:]
ims=[]
for b in bcs:
    for k in ('main','box'):
        i=r[b]['images'].get(k)
        if i: I=Image.open(i['path']).convert('RGB'); I.thumbnail((700,700)); ims.append(I)
W=sum(i.width for i in ims)+10*len(ims); H=max(i.height for i in ims)
S=Image.new('RGB',(W,H),'#8a8a8a'); x=0
for i in ims: S.paste(i,(x,0)); x+=i.width+10
S.save(out,quality=85)
