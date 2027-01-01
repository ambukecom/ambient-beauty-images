import json,sys
reqs=json.load(open('phaseA_reqs.json'))
R="https://raw.githubusercontent.com/ambukecom/ambient-beauty-images/main/images/"
def s(x): return json.dumps(x,ensure_ascii=False)
out=[]
for r in reqs:
  v=r['variables'];q=[];mfsets={}
  for i,pid in enumerate(r['pids']):
    gid=f"gid://shopify/Product/{pid}"
    if f'o{i}' in v:
      q.append(f'ou{i}:productOptionUpdate(productId:"{gid}",option:{{id:"{v[f"o{i}"]["id"]}",name:{s(v[f"o{i}"]["name"])}}},optionValuesToUpdate:[{{id:"{v[f"ov{i}"][0]["id"]}",name:{s(v[f"ov{i}"][0]["name"])}}}],variantStrategy:LEAVE_AS_IS){{userErrors{{message}}}}')
    media=",".join(f'{{originalSource:{s(m["originalSource"])},alt:{s(m["alt"])},mediaContentType:IMAGE}}' for m in v[f'm{i}'])
    vs=[]
    for x in v[f'v{i}']:
      key=json.dumps(sorted((m['key'],m['value']) for m in x['metafields']))
      name=mfsets.setdefault(key,f'mf{len(mfsets)}')
      vs.append(f'{{optionValues:[{{optionName:{s(x["optionValues"][0]["optionName"])},name:{s(x["optionValues"][0]["name"])}}}],price:"{x["price"]}",barcodes:[{{value:"{x["barcodes"][0]["value"]}"}}],inventoryItem:{{tracked:true}},inventoryQuantities:[{{locationId:$loc,availableQuantity:{x["inventoryQuantities"][0]["availableQuantity"]}}}],mediaSrc:[{s(x["mediaSrc"][0])}],metafields:${name}}}')
    q.append(f'vc{i}:productVariantsBulkCreate(productId:"{gid}",strategy:PRESERVE_STANDALONE_VARIANT,media:[{media}],variants:[{",".join(vs)}]){{productVariants{{id barcodes(first:1){{nodes{{value}}}} inventoryItem{{id}} media(first:1){{nodes{{id}}}}}} userErrors{{message}}}}')
  out.append({'pids':r['pids'],'q':"\n".join(q),'mf':{n:[{'namespace':'mm-google-shopping','key':k,'type':'single_line_text_field','value':val} for k,val in json.loads(key)] for key,n in mfsets.items()}})
json.dump(out,open('phaseA2.json','w'),ensure_ascii=False)
