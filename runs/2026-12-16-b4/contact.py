import json,sys
from PIL import Image,ImageDraw,ImageFont
r=json.load(open('results/2026-12-16-b4-photos.json')); r['items'].append({'barcode':'6294015102253','images':{'main':{'path':'images/6294015102253/armaf-la-rosa-eau-de-parfum-100ml.jpg'},'box':{'path':'images/6294015102253/armaf-la-rosa-eau-de-parfum-100ml-with-box.jpg'}}})
L={a:c for a,b,c in json.load(open('runs/2026-12-16-b4/ready.json'))}; L['6294015102253']='armaf-la-rosa (6c check)'
T={}
try:
    for p in json.load(open('runs/2026-12-16-b4/P.json')): T[p['bc']]=p['title']
except: pass
items=r['items']; S=300
try: F=ImageDraw.ImageDraw.font
except: pass
font=ImageFont.load_default()
for s in range(0,len(items),8):
    ch=items[s:s+8]
    sheet=Image.new('RGB',(4*S+60, 2*(S+40)*2+20),'#888')
    for i,it in enumerate(ch):
        col=(i%2)*2; row=i//2
        x0=col*S+ (i%2)*40; y0=row*(S+40)
        d=ImageDraw.Draw(sheet)
        d.text((x0+4,y0+4),f"{it['barcode']} {L[it['barcode']][:52]}",fill='black',font=font)
        for j,k in enumerate(['main','box']):
            im=it.get('images',{}).get(k)
            if not im: d.text((x0+j*S+100,y0+150),f'NO {k.upper()}',fill='red',font=font); continue
            I=Image.open(im['path']).convert('RGB'); I.thumbnail((S-6,S-6))
            sheet.paste(I,(x0+j*S+3,y0+28)); d.text((x0+j*S+6,y0+28),k.upper(),fill='blue',font=font)
    sheet.save(f'runs/2026-12-16-b4/contact_{s//8+1}.jpg',quality=85)
    print(f'contact_{s//8+1}.jpg')
