import json,sys
from PIL import Image,ImageDraw,ImageFont
items=[]
for j in ['fixes','photos']:
    for it in json.load(open(f'results/2026-12-02-b3-{j}.json'))['items']:
        items.append((j,it))
S=420
try: f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",16)
except: f=ImageFont.load_default()
per=6
for n in range(0,len(items),per):
    chunk=items[n:n+per]
    sheet=Image.new('RGB',(2*S+20,len(chunk)*(S+30)),'#888')
    d=ImageDraw.Draw(sheet)
    for r,(j,it) in enumerate(chunk):
        y=r*(S+30)
        d.text((5,y+5),f"{it['barcode']} {it['slug'][:70]}",fill='white',font=f)
        for c,k in enumerate(['main','box']):
            im=(it.get('images') or {}).get(k)
            if im:
                img=Image.open(im['path']).convert('RGB').resize((S,S))
                sheet.paste(img,(c*(S+20),y+28))
            d.text((c*(S+20)+5,y+30),k.upper(),fill='red',font=f)
    sheet.save(f'runs/2026-12-02-b3/cs/sheet{n//per}.jpg',quality=80)
print(len(items))
