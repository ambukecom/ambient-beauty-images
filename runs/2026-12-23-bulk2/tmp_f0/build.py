import json
B='/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/'
d=json.load(open(B+'fslice0.json'))
ids=dict(l.split() for l in open(B+'tmp_f0/ids.txt') if l.strip())
dups={'6290360590868':'Asdaaf Ameerat Al Arab Prive Rose Eau de Parfum 100ml (ACTIVE)','6290362342540':'Ard Al Zaafaran Jazzab Gold Eau de Parfum 100ml (UNLISTED)'}
out=[]
for x in d:
    r={'bc':x['bc'],'name':x['name'],'folder_id':None,'link':None,'reused':False,'dup':None}
    if x['bc'] in dups: r['dup']=dups[x['bc']]
    elif x['bc'] in ids: r['folder_id']=ids[x['bc']]; r['link']='https://drive.google.com/drive/folders/'+ids[x['bc']]
    out.append(r)
json.dump(out,open(B+'folders0.json','w'),indent=1,ensure_ascii=False)
print(sum(1 for r in out if r['folder_id']),'created;',sum(1 for r in out if r['dup']),'dups')
