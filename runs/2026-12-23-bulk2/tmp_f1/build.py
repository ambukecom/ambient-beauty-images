import json
B='/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/'
d=json.load(open(B+'fslice1.json'))
ids=dict(l.split() for l in open(B+'tmp_f1/ids.txt') if l.strip())
out=[]
for x in d:
    i=ids.get(x['bc'])
    if not i: continue
    out.append({"bc":x['bc'],"name":x['name'],"folder_id":i,"link":"https://drive.google.com/drive/folders/"+i,"reused":False,"dup":None})
json.dump(out,open(B+'folders1.json','w'),indent=1,ensure_ascii=False)
print(len(out))
