import json, re
items = json.load(open('review_items.json'))
sbc = json.load(open('state_bc_pre.json'))
BAD = {
 10: {'main': "Main: still shows 3 hand-cream tubes, not the bath fizzer set"},
 17: {'main': "Main: stick label reads 70g, listing is 75g"},
 18: {'box': "Box: still shows the box only, no bottle; no main photo in folder"},
 19: {'main': "Main: cartridge has no readable name – can't confirm it is the Imperfections cartridge"},
 23: {'main': "Main: cropped – only the tops of two shower-gel tubes, set not shown"},
 40: {'main': "Main: still a different product (Chanel Allure Homme Sport bottle), not Cavalier Alor"},
 53: {'box': "Box: floating advert text above the bottle – not a product photo (old box photo kept)"},
 66: {'box': "Box: cut-out washed out – bottle beside the box faded"},
 74: {'box': "Box: still a 'Happy Kenzo' set box – 'La Récolte Parisienne' not visible, can't confirm edition"},
 75: {'box': "Box: still no 'Intense' on bottle or box – can't confirm edition"},
 78: {'main': "Main and box: no shade shown – can't confirm it's Pink Pearl", 'box': "Main and box: no shade shown – can't confirm it's Pink Pearl"},
 79: {'main': "Main: Signature Collection bath bomb box without the Sweet Mandarin & Grapefruit name – can't confirm it's this product"},
 82: {'main': "Main: shows the Blissful Templetree Bath & Shower Gel, not the body lotion"},
 83: {'main': "Main: cut-out washed out – left of the label lost", 'box': "Box: reads 80ml, listing is 100ml"},
 84: {'main': "Main: bottle reads 'Wild One Gold Edition' – can't confirm it's this edition"},
 85: {'main': "Main: bottle reads 'Compassion Irresistible', not Compassion 2 – can't confirm it's this product"},
 91: {'main': "Main: cut-out broken – ragged white fragments on the lid"},
 93: {'main': "Main: cut-out broken – pump top washed out and ragged"},
}
SKIP = {}
RAW = "https://raw.githubusercontent.com/ambukecom/ambient-beauty-images/main/"
plan = []
for i, it in enumerate(items, 1):
    s = sbc[it['bc']]
    rec = dict(idx=i, bc=it['bc'], pid=s['pid'], title=s['title'], job=it['job'], remove=[], add=[], rej={}, skip=SKIP.get(i))
    if rec['skip']: plan.append(rec); continue
    cur = {}
    for mid, url in zip(s['media'], s['urls']):
        fn = (url or '').split('/files/')[-1].split('?')[0]
        if not fn.startswith(s['handle']): cur.setdefault('other', []).append(mid); continue
        cur.setdefault('box' if 'with-box' in fn else 'main', []).append(mid)
    for kind in ('main', 'box'):
        p = it.get(kind)
        if not p: continue
        if kind in BAD.get(i, {}): rec['rej'][kind] = BAD[i][kind]; continue
        rec['remove'] += cur.get(kind, [])
        rec['add'].append(dict(kind=kind, url=RAW + p, alt=s['title'] + (' with box' if kind == 'box' else '')))
    rec['keep'] = [m for k, v in cur.items() for m in v if m not in rec['remove']]
    plan.append(rec)
json.dump(plan, open('attach_plan.json', 'w'), ensure_ascii=False, indent=0)
print(sum(1 for r in plan if r['add']), 'products get photos;', sum(len(r['add']) for r in plan), 'images;', sum(len(r['remove']) for r in plan), 'detach')
for r in plan:
    if r['remove'] or r.get('keep'): print(r['idx'], r['bc'], 'remove', r['remove'], 'keep', r['keep'], [a['kind'] for a in r['add']])
