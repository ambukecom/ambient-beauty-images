import json,sys,collections
sys.path.insert(0,'../../workflow'); import merge_listings as ml
P={p['id'].split('/')[-1]:p for p in json.load(open('after1.json'))['data']['nodes']}
M=[m for m in json.load(open('merges.json')) if not m['reject'] and not m.get('decision')]
C=json.load(open('copy_final.json'))
by=collections.OrderedDict()
for m in M: by.setdefault(m['pid'],[]).append(m)
newvals={m['val'] for m in M}
doc=[];var={};decl=[];notready=[]
for i,(pid,ms) in enumerate(by.items()):
    p=P[pid]; gid=p['id']
    media=[x['id'] for x in p['media']['nodes']]
    notready+= [x['id'] for x in p['media']['nodes'] if x['status']!='READY']
    # blocks: new media by alt suffix
    blocks=collections.OrderedDict()
    for x in p['media']['nodes']:
        val=None
        for m in ms:
            if x['alt'] in (f"{C[pid]['title']} – {m['val']}",f"{C[pid]['title']} – {m['val']} with box"): val=m['val']
        blocks.setdefault(val,[]).append(x['id'])
    old=blocks.pop(None)
    # variant media for old variants lacking one
    upd=[{'id':v['id'],'mediaId':old[0]} for v in p['variants']['nodes'] if not v['media']['nodes'] and v['title'] not in {m['val'] for m in ms}]
    if upd:
        decl.append(f"$u{i}:[ProductVariantsBulkInput!]!"); var[f'u{i}']=upd
        doc.append(f'vu{i}:productVariantsBulkUpdate(productId:"{gid}",variants:$u{i}){{userErrors{{field message}}}}')
    opt=p['options'][0]; vals=[v['name'] for v in opt['optionValues']]
    if ms[0]['kind']=='size':
        want=ml.order(vals)
        if want!=vals:
            decl.append(f"$r{i}:[OptionReorderInput!]!"); var[f'r{i}']=[{'id':opt['id'],'values':[{'name':v} for v in want]}]
            doc.append(f'or{i}:productOptionsReorder(productId:"{gid}",options:$r{i}){{userErrors{{field message}}}}')
        # media: blocks in option order; old block where the old size sits
        if len(vals)-len(ms)>1: seq=None  # multi-variant: new largest already last
        else:
            seq=[]
            for v in want: seq+= blocks[v] if v in blocks else old
    else: seq=None
    if seq and seq!=media:
        assert sorted(seq)==sorted(media),(pid,len(seq),len(media))
        moves=[{'id':mid,'newPosition':str(k)} for k,mid in enumerate(seq) if media.index(mid)!=k]
        decl.append(f"$mv{i}:[MoveInput!]!"); var[f'mv{i}']=moves
        doc.append(f'rm{i}:productReorderMedia(id:"{gid}",moves:$mv{i}){{mediaUserErrors{{field message}}}}')
    c=C[pid]
    decl.append(f"$p{i}:ProductUpdateInput!"); var[f'p{i}']={'id':gid,'title':c['title'],'descriptionHtml':c['descriptionHtml'],'seo':c['seo']}
    doc.append(f'pu{i}:productUpdate(product:$p{i}){{product{{id title}} userErrors{{field message}}}}')
q="mutation("+",".join(decl)+"){"+"\n".join(doc)+"}"
json.dump({'query':q,'variables':var},open('phaseB_req.json','w'),ensure_ascii=False)
print('notready',notready); print(len(q),len(json.dumps(var)))
for k,v in var.items():
    if not k.startswith('p'): print(k,v)
