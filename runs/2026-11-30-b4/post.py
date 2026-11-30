import json
plan=json.load(open('photo_plan.json')); st=json.load(open('state.json'))
pc=json.load(open('../../workflow/photo_checks.json'))
med={"16041288827220":["75700674560340","75700674593108"],"16041288991060":["75700674855252","75700674888020"],"16041289089364":["75700674920788"],"16041289187668":["75700674953556","75700674986324"],"16041289285972":["75700675182932"],"16041290957140":["75700675215700"],"16041290989908":["75700675346772","75700675379540"],"16041291022676":["75700675412308","75700675445076"],"16041291153748":["75700675477844"],"16041537634644":["75700675510612","75700675543380"],"16041537667412":["75700675707220","75700675739988"],"16041537700180":["75700675772756","75700675805524"],"16041537732948":["75700675838292","75700675871060"],"16041537765716":["75700675903828","75700675936596"],"16041537962324":["75700676002132","75700676034900"],"16041537995092":["75700676165972"],"16041538060628":["75700676297044"],"16041538093396":["75700676329812","75700676362580"],"16042545840468":["75700676526420","75700676559188"],"16042546004308":["75700676591956"],"16042546069844":["75700676624724","75700676657492"],"16042546135380":["75700676690260","75700676723028"],"16042546200916":["75700676755796","75700676788564"],"16042546266452":["75700676821332","75700676854100"],"16042546299220":["75700676886868"],"16042546364756":["75700677017940","75700677050708"],"16043596185940":["75700677116244"],"16043596251476":["75700677149012","75700677181780"],"16043596284244":["75700677214548","75700677247316"],"16043599298900":["75700677280084"],"16043599331668":["75700677738836","75700677771604"],"16043599495508":["75700677804372","75700677837140"]}
G=[r[0] for r in json.load(open('plan_g.json'))]
NOTE=[];PM=[];DSN=[]
cap=lambda s:s[0].upper()+s[1:]
for o in plan:
    pid=o['pid'].split('/')[-1]; m=med.get(pid,[])
    st[o['pid']]=[st[o['pid']][0],len(m),m]
    prow=380+G.index(o['bc'])
    if o['n']==2:
        pc[o['bc']]=dict(media=m,verdict='ok',issue='',reason='Main and box photos correct and clean',date='30/11/2026',title=o['title'])
        note="Photos attached 30/11."; pm="attached"
    elif o['n']==1:
        kept='main' if o['kinds']=='main' else 'box'
        rsn=f"Only the {kept} photo is attached – "+("" if o['why'].startswith('no ') else ("main" if kept=='box' else "box")+" photo rejected: ")+o['why']
        if o['why'].startswith('no '): rsn=f"Only the {kept} photo is attached – {o['why']}"
        pc[o['bc']]=dict(media=m,verdict='one',issue='Only one photo attached',reason=rsn,date='30/11/2026',title=o['title'])
        note=f"Photos attached 30/11 ({kept} only – {cap(o['why'])})."; pm=f"attached ({kept} only) – {cap(o['why'])}"
    else:
        note=f"Photos rejected 30/11: {cap(o['why'])}."; pm=f"rejected – {cap(o['why'])}"
    NOTE.append((o['row'],note)); PM.append((prow,pm))
    if o['n']: DSN.append(o['row'])
json.dump(st,open('state.json','w')); json.dump(pc,open('../../workflow/photo_checks.json','w'),ensure_ascii=False,indent=1)
reqs=[{"findReplace":{"find":"Awaiting photos\\.","replacement":n.replace('$','$$'),"searchByRegex":True,
  "range":{"sheetId":526927699,"startRowIndex":r-1,"endRowIndex":r,"startColumnIndex":24,"endColumnIndex":25}}} for r,n in NOTE]
json.dump(reqs,open('note_reqs.json','w'),ensure_ascii=False)
json.dump(PM,open('plan_m.json','w'),ensure_ascii=False); json.dump(DSN,open('ds_n.json','w'))
for x in NOTE: print(x)
print(PM[:3], DSN)
