import json
B='/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/'
d=json.load(open(B+'fslice3.json'))
ids=dict(l.split() for l in open(B+'tmp_f3/ids.txt') if l.strip())
dup={'6290171075639':'Zimaya Tiramisu Coco Eau de Parfum 100ml (ACTIVE)','6290171071020':'Zimaya Rabab Gems Eau de Parfum 100ml (ACTIVE)','6290171075189':'Zimaya Rabab Pulp Eau de Parfum 100ml (ACTIVE)'}
out=[]
for x in d:
    fid=ids.get(x['bc'])
    out.append({"bc":x['bc'],"name":x['name'],"folder_id":fid,"link":f"https://drive.google.com/drive/folders/{fid}" if fid else None,"reused":False,"dup":dup.get(x['bc']),"dp_row":x['dp_row']})
json.dump(out,open(B+'folders3.json','w'),indent=1,ensure_ascii=False)
print(len(ids),sum(1 for o in out if not o['folder_id'] and not o['dup']),'missing')
