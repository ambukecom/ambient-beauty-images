import json
B='/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/'
d=json.load(open(B+'fslice2.json'))
ids=dict(l.split() for l in open(B+'tmp_f2/ids.txt') if l.strip())
dups={'6290360592008':'Lattafa Pride Art of Nature 1 Eau de Parfum 100ml (UNLISTED)'}
out=[]
for x in d:
  r={'bc':x['bc'],'name':x['name'],'folder_id':None,'link':None,'reused':False,'dup':dups.get(x['bc'])}
  if x['bc'] in ids: r['folder_id']=ids[x['bc']]; r['link']='https://drive.google.com/drive/folders/'+ids[x['bc']]
  out.append(r)
json.dump(out,open(B+'folders2.json','w'),indent=1,ensure_ascii=False)
print(len(ids),'created;', sum(1 for r in out if not r['dup'] and not r['folder_id']),'pending')
