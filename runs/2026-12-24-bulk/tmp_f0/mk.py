import json
B='/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/'
d=json.load(open(B+'fslice0.json'))
ids=dict(l.split() for l in open(B+'tmp_f0/ids.txt') if l.strip())
out=[]
for x in d:
    if x['bc'] in ids:
        i=ids[x['bc']]; out.append(dict(bc=x['bc'],name=x['name'],folder_id=i,link='https://drive.google.com/drive/folders/'+i,reused=False,dup="",dp_row=x['dp_row']))
json.dump(out,open(B+'folders0.json','w'),indent=1,ensure_ascii=False)
print(len(out),len(ids))
