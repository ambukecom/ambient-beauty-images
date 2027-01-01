import json,sys,collections
sys.path.insert(0,'../../workflow'); import merge_listings as ml
M=json.load(open('merges.json'))
L={p['id'].split('/')[-1]:p for p in json.load(open('live.json'))['data']['nodes']}
skip=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set()
by=collections.OrderedDict()
for m in M:
    if m.get('reject') or m.get('decision') or m['bc'] in skip: continue
    by.setdefault(m['pid'],[]).append(m)
res={}
for pid,ms in by.items():
    p=L[pid]
    if p['options'][0]['name']=='Title': existing=[ms[0]['cur']]
    else: existing=[v['name'] for v in p['options'][0]['optionValues']]
    opts=existing+[m['val'] for m in ms]
    c=ml.merged_copy(p,opts,ms[0]['kind'],ms[0]['frag'])
    res[pid]=c
json.dump(res,open('copy.json','w'),ensure_ascii=False,indent=1)
