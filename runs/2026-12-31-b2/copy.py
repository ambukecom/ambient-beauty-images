import json,sys,collections
sys.path.insert(0,'../../workflow'); import merge_listings as ml
M=json.load(open('merges.json'))
L={p['id'].split('/')[-1]:p for p in json.load(open('live.json'))['data']['nodes']}
by=collections.OrderedDict()
for m in M:
    if m.get('reject'): continue
    by.setdefault(m['pid'],[]).append(m)
res={}
for pid,ms in by.items():
    p=L[pid]
    json.dump(p,open(f'merge-backup-{pid}.json','w'),ensure_ascii=False,indent=1)
    if p['options'][0]['name']=='Title': existing=[ms[0]['cur']]
    else: existing=[v['name'] for v in p['options'][0]['optionValues']]
    opts=existing+[m['val'] for m in ms]
    c=ml.merged_copy(p,opts,ms[0]['kind'],ms[0]['frag'])
    res[pid]=c
    print('=====',pid,p['title'],'->',c['title'],'|',c['options'])
    print('  SEO:',c['seo']['title'],'|',len(c['seo']['description']),c['seo']['description'])
    for k in c['check']: print('  CHECK',k)
json.dump(res,open('copy.json','w'),ensure_ascii=False,indent=1)
