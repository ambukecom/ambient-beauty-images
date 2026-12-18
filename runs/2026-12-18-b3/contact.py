import json
from PIL import Image,ImageDraw,ImageFont
r=json.load(open('results/2026-12-18-b3-photos.json'))
T={i['barcode']:i['title'] for i in json.load(open('runs/2026-12-18-b3/photo_items.json'))}
items=r['items']; S=340
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
except: font=ImageFont.load_default()
for s in range(0,len(items),8):
    ch=items[s:s+8]
    sheet=Image.new('RGB',(4*S+40, 4*(S+40)),'#999')
    d=ImageDraw.Draw(sheet)
    for i,it in enumerate(ch):
        x0=(i%2)*(2*S+40); y0=(i//2)*(S+40)
        d.text((x0+4,y0+4),f"{it['barcode']} {T[it['barcode']][:60]}",fill='black',font=font)
        for j,k in enumerate(['main','box']):
            im=it.get('images',{}).get(k)
            if not im: d.text((x0+j*S+120,y0+170),f'NO {k.upper()}',fill='red',font=font); continue
            I=Image.open(im['path']).convert('RGB'); I.thumbnail((S-6,S-6))
            sheet.paste(I,(x0+j*S+3,y0+28)); d.text((x0+j*S+6,y0+30),k.upper(),fill='blue',font=font)
    sheet.save(f'runs/2026-12-18-b3/contact_{s//8+1}.jpg',quality=85); print(s//8+1)
for it in items: print(it['barcode'], sorted(it.get('images',{})), it.get('problems'))
