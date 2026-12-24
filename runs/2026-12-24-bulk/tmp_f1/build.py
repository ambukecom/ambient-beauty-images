import json
d=json.load(open('fslice1.json'))
ids=dict(l.split() for l in open('tmp_f1/ids.txt') if l.strip())
out=[]
for x in d:
  if x['bc'] in ids:
    fid=ids[x['bc']]
    out.append(dict(bc=x['bc'],name=x['name'],folder_id=fid,link='https://drive.google.com/drive/folders/'+fid,reused=False,dup="",dp_row=x['dp_row']))
json.dump(out,open('folders1.json','w'),indent=1,ensure_ascii=False)
print(len(out))
