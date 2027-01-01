import json,sys
C=json.load(open('created.json')) if __import__('os').path.exists('created.json') else {}
d=json.loads(sys.stdin.read())['data']
for k,v in d.items():
  if k.startswith('vc'):
    for x in v['productVariants']:
      C[x['barcodes']['nodes'][0]['value']]=[x['id'].split('/')[-1],x['inventoryItem']['id'].split('/')[-1],x['media']['nodes'][0]['id'] if x['media']['nodes'] else None]
    assert not v['userErrors'],v
  else: assert not v['userErrors'],(k,v)
json.dump(C,open('created.json','w'),indent=1); print(len(C))
