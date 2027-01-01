import json,sys,collections
LOC="gid://shopify/Location/93812949332"
M=[m for m in json.load(open('merges.json')) if not m.get('reject') and not m.get('decision')]
L={p['id'].split('/')[-1]:p for p in json.load(open('live.json'))['data']['nodes']}
C=json.load(open('copy_final.json'))
G={'Men':'male','Women':'female','Unisex':'unisex'}
CV={m['bc']:m for m in json.load(open('ready.json'))}
by=collections.OrderedDict()
for m in M: by.setdefault(m['pid'],[]).append(m)
pids=list(by); chunks=[pids[i:i+8] for i in range(0,len(pids),8)]
reqs=[]
for ch in chunks:
  doc=[];var={};decl=[]
  for i,pid in enumerate(ch):
    p=L[pid]; ms=by[pid]; gid=p['id']; alt=C[pid]['title']
    if p['options'][0]['name']=='Title':
        o=p['options'][0]
        decl.append(f"$o{i}:OptionUpdateInput!,$ov{i}:[OptionValueUpdateInput!]")
        var[f'o{i}']={'id':o['id'],'name':ms[0]['oname']}
        var[f'ov{i}']=[{'id':o['optionValues'][0]['id'],'name':ms[0]['cur']}]
        doc.append(f'ou{i}:productOptionUpdate(productId:"{gid}",option:$o{i},optionValuesToUpdate:$ov{i},variantStrategy:LEAVE_AS_IS){{userErrors{{field message}}}}')
    oname=ms[0]['oname'] if p['options'][0]['name']=='Title' else p['options'][0]['name']
    media=[];vs=[]
    mf0={x['key']:x['value'] for x in p['variants']['nodes'][0]['metafields']['nodes']}
    for m in ms:
        mf=dict(mf0) or {'gender':G[CV[m['bc']]['cv'][6]],'age_group':'adult','condition':'new'}
        if 'size' in mf and m['kind']=='size': mf['size']=m['val']
        NG={'women':'female','men':'male','female':'female','male':'male','unisex':'unisex'}
        mf={k:v for k,v in mf.items()}
        if mf.get('gender','').lower() in NG: mf['gender']=NG[mf['gender'].lower()]
        if mf.get('condition','').lower() in ('brand new','new'): mf['condition']='new'
        if 'size_type' in mf: mf['size_type']=mf['size_type'].lower()
        mf.setdefault('age_group','adult')
        media.append({'originalSource':m['main'],'alt':f"{alt} – {m['val']}",'mediaContentType':'IMAGE'})
        if m['box']: media.append({'originalSource':m['box'],'alt':f"{alt} – {m['val']} with box",'mediaContentType':'IMAGE'})
        vs.append({'optionValues':[{'optionName':oname,'name':m['val']}],'price':m['price'],'barcodes':[{'value':m['bc']}],
                   'inventoryItem':{'tracked':True},'inventoryQuantities':[{'locationId':LOC,'availableQuantity':int(m['qty'])}],'mediaSrc':[m['main']],
                   'metafields':[{'namespace':'mm-google-shopping','key':k,'type':'single_line_text_field','value':v} for k,v in mf.items()]})
    decl.append(f"$m{i}:[CreateMediaInput!],$v{i}:[ProductVariantsBulkInput!]!")
    var[f'm{i}']=media; var[f'v{i}']=vs
    doc.append(f'vc{i}:productVariantsBulkCreate(productId:"{gid}",strategy:PRESERVE_STANDALONE_VARIANT,media:$m{i},variants:$v{i}){{productVariants{{id title barcodes(first:2){{nodes{{value}}}} inventoryItem{{id}} media(first:2){{nodes{{id}}}}}} userErrors{{field message}}}}')
  q="mutation("+",".join(decl)+"){"+"\n".join(doc)+"}"
  reqs.append({'pids':ch,'query':q,'variables':var})
json.dump(reqs,open('phaseA_reqs.json','w'),ensure_ascii=False)
print(len(reqs),[len(r['query']) for r in reqs])
# show mf variety
print(collections.Counter(tuple(sorted(x['key'] for x in L[p]['variants']['nodes'][0]['metafields']['nodes'])) for p in pids))
