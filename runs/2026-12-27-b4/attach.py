import json,re
RAW="https://raw.githubusercontent.com/ambukecom/ambient-beauty-images/main/"
res={}
for j in ['fixes','photos']:
    for it in json.load(open(f'../../results/2026-12-27-b4-{j}.json'))['items']: res[it['barcode']]=it
t=json.load(open('ticked.json'))
fp={x['id']:x for x in json.load(open('fix_products.json'))['data']['nodes']}
acc={'8809738316986':['box'],'3614274170429':['main'],'3386460066075':['main','box'],'0783320411946':['main','box'],
'0022548386910':['main'],'6291106066890':['main'],'6299800203931':['main'],'3423222108373':['main'],
'9362014011610':['main','box'],'3760294350843':['main','box'],'3534886898019':['main','box'],'3616304197437':['main','box'],
'3614273955485':['main','box'],'0849017008971':['main'],'8436581949100':['main','box'],'5055193553739':['main','box'],
'6291108735152':['main'],'6291108735169':['main'],'6291108735183':['main'],'0810876033084':['main','box'],'0810876033077':['main','box'],
'0810876033107':['main','box'],'6299800205232':['main'],'6299800205188':['main'],'6299800201326':['main'],'6299800201333':['main'],
'6291107454399':['main'],'5060565104921':['main'],'5060565105676':['main'],'5060565104938':['main'],'5055193542184':['main','box'],
'5055193544331':['main'],'5055193544355':['main'],'5055193550196':['main'],'0737052413174':['main'],'6290362348818':['main'],
'8809732916311':['main'],'5055193542177':['main','box'],'5055193545659':['main']}
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
newacc={'6299800201449':['main','box'],'6290360598697':['main'],'6281085043678':['main'],'6299800201364':['main'],'6299800204006':['main'],
'9922200199913':['main'],'9922200199951':['main']}
MK=('card','explosion','love','studio','close-up','display','scene')
jobs=[]
for o in t:
    if o['bc'] not in acc: continue
    p=fp['gid://shopify/Product/'+o['pid']]
    old={'main':[], 'box':[]}
    for m in p['media']['nodes']:
        u=(m.get('image') or {}).get('url','')
        fn=re.search(r'/files/([^?]+)',u).group(1) if u else ''
        if re.search(r'(-card|explosion|why-you-will-love-it|studio|close-up|display|scene)(_[0-9a-f-]+)?\.jpg$',fn): continue
        old['box' if 'with-box' in fn else 'main'].append(m['id'])
    jobs.append(dict(bc=o['bc'],pid=p['id'],title=p['title'],kinds=acc[o['bc']],detach=[i for k in acc[o['bc']] for i in old[k]]))
for p,(pid,v,i) in zip(P,ids):
    if p['bc'] in newacc: jobs.append(dict(bc=p['bc'],pid='gid://shopify/Product/'+pid,title=p['title'],kinds=newacc[p['bc']],detach=[]))
for jb in jobs:
    jb['media']=[{"originalSource":RAW+res[jb['bc']]['images'][k]['path'],"alt":jb['title']+(" with box" if k=='box' else ""),"mediaContentType":"IMAGE"} for k in jb['kinds']]
json.dump(jobs,open('attach_jobs.json','w'),indent=0,ensure_ascii=False)
print(len(jobs), sum(len(j['detach']) for j in jobs), sum(len(j['media']) for j in jobs))
print(jobs[0]['media'][0]['originalSource'])
