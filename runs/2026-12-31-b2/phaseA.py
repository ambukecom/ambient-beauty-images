import json,sys,collections
LOC="gid://shopify/Location/93812949332"
M=[m for m in json.load(open('merges.json')) if not m['reject']]
L={p['id'].split('/')[-1]:p for p in json.load(open('live.json'))['data']['nodes']}
VMF={n['id'].split('/')[-1]:{x['key']:x['value'] for x in n['variants']['nodes'][0]['metafields']['nodes']} for n in json.load(open('vmf.json'))['data']['nodes']}
GEND={'16139793367380':'unisex','16162836087124':'unisex','16179413975380':'female','16199708508500':'unisex'}
by=collections.OrderedDict()
for m in M: by.setdefault(m['pid'],[]).append(m)
pids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else list(by)
C=json.load(open('copy_final.json'))
doc=[];var={};decl=[]
for i,pid in enumerate(pids):
    p=L[pid]; ms=by[pid]; gid=p['id']
    alt=C[pid]['title']
    if p['options'][0]['name']=='Title':
        o=p['options'][0]
        decl.append(f"$o{i}:OptionUpdateInput!,$ov{i}:[OptionValueUpdateInput!]")
        var[f'o{i}']={'id':o['id'],'name':ms[0]['oname']}
        var[f'ov{i}']=[{'id':o['optionValues'][0]['id'],'name':ms[0]['cur']}]
        doc.append(f'ou{i}:productOptionUpdate(productId:"{gid}",option:$o{i},optionValuesToUpdate:$ov{i},variantStrategy:LEAVE_AS_IS){{userErrors{{field message}}}}')
    oname=ms[0]['oname'] if p['options'][0]['name']=='Title' else p['options'][0]['name']
    media=[];vs=[]
    mf=dict(VMF.get(pid) or {}) or {'gender':GEND[pid],'age_group':'adult','condition':'new','size_type':'regular','size_system':'UK'}
    for m in ms:
        media.append({'originalSource':m['main'],'alt':f"{alt} – {m['val']}",'mediaContentType':'IMAGE'})
        if m['box']: media.append({'originalSource':m['box'],'alt':f"{alt} – {m['val']} with box",'mediaContentType':'IMAGE'})
        f=dict(mf)
        if 'size' in f: f['size']=m['val']
        vs.append({'optionValues':[{'optionName':oname,'name':m['val']}],'price':m['price'],'barcodes':[{'value':m['bc']}],
                   'inventoryItem':{'tracked':True},'inventoryQuantities':[{'locationId':LOC,'availableQuantity':int(m['qty'])}],'mediaSrc':[m['main']],
                   'metafields':[{'namespace':'mm-google-shopping','key':k,'type':'single_line_text_field','value':v} for k,v in f.items()]})
    decl.append(f"$m{i}:[CreateMediaInput!],$v{i}:[ProductVariantsBulkInput!]!")
    var[f'm{i}']=media; var[f'v{i}']=vs
    doc.append(f'vc{i}:productVariantsBulkCreate(productId:"{gid}",strategy:PRESERVE_STANDALONE_VARIANT,media:$m{i},variants:$v{i}){{productVariants{{id title barcodes(first:2){{nodes{{value}}}} inventoryItem{{id}} media(first:2){{nodes{{id}}}}}} userErrors{{field message}}}}')
q="mutation("+",".join(decl)+"){"+"\n".join(doc)+"}"
json.dump({'query':q,'variables':var},open('phaseA_req.json','w'))
print(len(q)); print(q[:3000])
