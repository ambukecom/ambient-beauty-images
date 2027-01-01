import json,sys,collections
sys.path.insert(0,'../../workflow'); import merge_listings as ml
P={p['id'].split('/')[-1]:p for p in json.load(open('after1.json'))['data']['nodes']}
done=set(json.load(open('done_pids.json')))
M=[m for m in json.load(open('merges.json')) if not m.get('reject') and not m.get('decision') and m['pid'] in done]
C=json.load(open('copy_final.json'))
by=collections.OrderedDict()
for m in M: by.setdefault(m['pid'],[]).append(m)
doc=[];notready=[]
for i,(pid,ms) in enumerate(by.items()):
    p=P[pid]; gid=p['id']
    media=[x['id'] for x in p['media']['nodes']]
    notready+=[x['id'] for x in p['media']['nodes'] if x['status']!='READY']
    blocks=collections.OrderedDict()
    for x in p['media']['nodes']:
        val=None
        for m in ms:
            if x['alt'] in (f"{C[pid]['title']} – {m['val']}",f"{C[pid]['title']} – {m['val']} with box"): val=m['val']
        blocks.setdefault(val,[]).append(x['id'])
    old=blocks.pop(None,[])
    newvals={m['val'] for m in ms}
    upd=[v['id'] for v in p['variants']['nodes'] if not v['media']['nodes'] and v['title'] not in newvals]
    if upd and old:
        doc.append(f'vu{i}:productVariantsBulkUpdate(productId:"{gid}",variants:[{",".join(f"{{id:\"{u}\",mediaId:\"{old[0]}\"}}" for u in upd)}]){{userErrors{{message}}}}')
    opt=p['options'][0]; vals=[v['name'] for v in opt['optionValues']]
    seq=None
    if ms[0]['kind']=='size':
        want=ml.order(vals)
        if want!=vals:
            doc.append(f'or{i}:productOptionsReorder(productId:"{gid}",options:[{{id:"{opt["id"]}",values:[{",".join(json.dumps({"name":v}).replace("\"name\"","name") for v in want)}]}}]){{userErrors{{message}}}}')
        oldvals=[v for v in vals if v not in newvals]
        if len(oldvals)==1:
            seq=[]
            for v in want: seq+= blocks[v] if v in blocks else old
        else: print('multi-old',pid,vals)
    if seq and seq!=media:
        assert sorted(seq)==sorted(media),(pid,len(seq),len(media))
        moves=[f'{{id:"{mid}",newPosition:"{k}"}}' for k,mid in enumerate(seq)]
        doc.append(f'rm{i}:productReorderMedia(id:"{gid}",moves:[{",".join(moves)}]){{mediaUserErrors{{message}}}}')
print('notready',notready)
h=len(doc)//2
q="mutation{"+"\n".join(doc[:h])+"}"
open("phaseB_struct2.graphql","w").write("mutation{"+"\n".join(doc[h:])+"}")
open('phaseB_struct.graphql','w').write(q); print(len(q))
# updates
ups=[{'id':f"gid://shopify/Product/{pid}",'title':C[pid]['title'],'descriptionHtml':C[pid]['descriptionHtml'],'seo':C[pid]['seo']} for pid in by]
json.dump(ups,open('phaseB_updates.json','w'),ensure_ascii=False)
print(len(ups),[len(u['descriptionHtml']) for u in ups])
