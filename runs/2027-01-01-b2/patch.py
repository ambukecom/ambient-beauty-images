import json,sys
C=json.load(open('copy.json'))
P={
'16165709971796':[(' and is lighter than the previous 50ml bottle.',' and is lighter than the previous bottle.')],
'16165654430036':[('<strong>Generous 90ml:</strong> the largest size, ideal if','<strong>Two sizes:</strong> 90ml is the larger size, ideal if')],
'16165711315284':[('<strong>Large 100ml bottle:</strong> a generous size for an everyday signature.','<strong>Two sizes:</strong> the 100ml bottle is a generous size for an everyday signature.')],
'16212410728788':[('and the 240ml bottle lasts through plenty of top-ups.','and the bottle lasts through plenty of top-ups.'),('<strong>Spray-happy size:</strong> 240ml for generous, head-to-toe use.','<strong>Spray-happy sizes:</strong> 240ml for generous, head-to-toe use, or 90ml to carry with you.')],
'16162858565972':[('<h3>Which size is this?</h3><p>This is the 60ml (2 fl oz) Eau de Parfum spray – a mid-size bottle that is easy to keep on the dressing table.</p>','')],
'16162835267924':[('<strong>Generous 100ml:</strong> a large bottle','<strong>Generous sizes:</strong> the 100ml is a large bottle')],
'16165674320212':[('<strong>Easy to gift:</strong> a 75ml bottle that makes','<strong>Easy to gift:</strong> a bottle that makes')],
'16163144237396':[('<strong>Generous 100ml:</strong> a large bottle for anyone','<strong>Two sizes:</strong> the 100ml is a large bottle for anyone')],
'16165711216980':[(' The large 100ml eau de parfum is made for everyday wear.',' It is made for everyday wear.'),('<strong>Generous 100ml:</strong> a large bottle for anyone','<strong>Two sizes:</strong> the 100ml is a large bottle for anyone')],
'16163277832532':[('a generous 80ml eau de parfum that makes an easy gift','an eau de parfum that makes an easy gift')],
'16165662556500':[('a stylish 80ml eau de parfum for anyone','a stylish eau de parfum for anyone')],
'16162832253268':[('<strong>Full-size 100ml:</strong> plenty of fragrance for everyday signature wear.','<strong>Two sizes:</strong> the full-size 100ml gives plenty of fragrance for everyday signature wear.')],
'15487623561556':[('<strong>Handy size:</strong> 30ml for your bag.','<strong>Two sizes:</strong> 30ml for your bag, 75ml for everyday wear.'),('<h3>Is 30ml good for travel?</h3><p>Yes. It fits easily in a bag.</p>','')],
'16136486617428':[('5th Avenue is a 125ml Eau de Parfum for women','5th Avenue is an Eau de Parfum for women'),('<strong>Generous 125ml bottle:</strong> a large size of a signature scent','<strong>Two sizes:</strong> the 125ml bottle is a large size of a signature scent')],
'15407768895828':[('<strong>Big bottle:</strong> 125ml for regular wear.','<strong>Two sizes:</strong> 125ml for regular wear, 75ml to carry with you.')],
'16137952100692':[('a 100ml bottle that makes a lovely gift or everyday signature.','a bottle that makes a lovely gift or everyday signature.')],
'16162835333460':[('<strong>Great value:</strong> a 100ml bottle that makes a niche-style oud easy to try.','<strong>Great value:</strong> a niche-style oud that is easy to try.')],
'16162862727508':[('This is the Fidji Eau de Toilette in a 100ml spray, the lighter','This is the Fidji Eau de Toilette, the lighter')],
'11753279488340':[('<strong>Big bottle:</strong> 200ml for signature wear.','<strong>Two sizes:</strong> 200ml for signature wear, 60ml to carry with you.'),('<h3>Why choose the 200ml?</h3><p>It is the larger size, ideal if this is your everyday signature.</p>','')],
'16026999587156':[('<strong>Big bottle:</strong> a generous 125ml.','<strong>Two sizes:</strong> 75ml or a generous 125ml.'),('<h3>Why choose the 125ml?</h3><p>It is the larger bottle, good value for everyday wear.</p>','')],
'16136486715732':[('Green Tea is a 100ml Eau de Parfum for women','Green Tea is an Eau de Parfum for women'),('a much-loved classic in a generous 100ml bottle.','a much-loved classic in a generous bottle.'),("Some European retailers call this 100ml spray 'Eau Parfumée'","Some European retailers call this spray 'Eau Parfumée'")],
'16163161080148':[('at a great price for 100ml.','at a great price.')],
'15493158273364':[('<h3>Why choose the 150ml?</h3><p>It is the largest size, for regular wear.</p>','')],
'16119921115476':[('and the full 100ml bottle in the signature hourglass design','and the bottle in the signature hourglass design')],
'15401425011028':[('Kenzo Flower Eau de Parfum 100ml Refillable is','Kenzo Flower Eau de Parfum Refillable is'),('Yes. This is the refillable 100ml Eau de Parfum.','Yes. This is the refillable Eau de Parfum.')],
'16165662720340':[],
'16099545088340':[('for every day, in nine versions.','for every day, in ten versions.'),('<p>There are nine. Tap a scent','<p>There are ten. Tap a scent')],
'16162860990804':[('an affordable 80ml eau de parfum for anyone','an affordable eau de parfum for anyone'),('<h3>Is it available in a smaller size?</h3><p>U4A is also sold in a 30ml bottle; this listing is the 80ml eau de parfum.</p>','')],
'16015298625876':[('<strong>Generous size:</strong> 125ml.','<strong>Two sizes:</strong> 75ml and a generous 125ml.')],
'16162831827284':[('<strong>Great value 100ml:</strong> a full-size eau de parfum at','<strong>Great value:</strong> a full-size 100ml eau de parfum, or 30ml to carry, at')],
'16165655511380':[('<strong>Large 80ml size:</strong> the largest spray bottle in the range, for everyday wear','<strong>Two sizes:</strong> 80ml is the largest spray bottle in the range, for everyday wear')],
'16162831860052':[('<strong>Generous 100ml:</strong> a full-size eau de parfum for everyday signature wear.','<strong>Two sizes:</strong> a full-size 100ml eau de parfum for everyday signature wear, or 15ml to carry.')],
'16162836119892':[('<strong>Great value 100ml:</strong> a large bottle for a daily signature','<strong>Great value:</strong> a large 100ml bottle for a daily signature')],
'16165654495572':[('<strong>Generous 100ml:</strong> plenty to spritz freely all summer long.','<strong>Two sizes:</strong> the 100ml gives plenty to spritz freely all summer long.')],
'16165662622036':[('<strong>Generous 100ml:</strong> plenty of fragrance for a signature evening scent','<strong>Two sizes:</strong> the 100ml gives plenty of fragrance for a signature evening scent')],
'16136485732692':[('Beauty is a 100ml Eau de Parfum for women','Beauty is an Eau de Parfum for women'),('<strong>Great value 100ml:</strong> a generous bottle at an everyday price.','<strong>Great value:</strong> a generous bottle at an everyday price.')],
}
for pid,rs in P.items():
    if pid not in C: print("skip (rejected)",pid); continue
    d=C[pid]['descriptionHtml']
    for a,b in rs:
        assert d.count(a)==1,(pid,a,d.count(a)); d=d.replace(a,b)
    C[pid]['descriptionHtml']=d
C['16163006021972']['seo']['title']='Wella Professionals Ultimate Repair Conditioner'
json.dump(C,open('copy_final.json','w'),ensure_ascii=False,indent=1)
