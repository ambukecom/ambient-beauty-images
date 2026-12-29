import json
items=[
(1,"Sol De Janeiro","Sol De Janeiro Crush Cheirosa 62 Perfume Mist 90ml","0810912032576"),
(1,"Sol De Janeiro","Sol De Janeiro Crush Cheirosa 68 Perfume Mist 240ml","0810912032248"),
(1,"Sol De Janeiro","Sol De Janeiro Rosa Charmosa Dewy Cream 75ml","0810912038356"),
(1,"Sunkissed","Sunkissed Skin Protecting Miracle Balm 40ml","5055193548070"),
(1,"Umbro","Umbro Motion Shower Gel 300ml","5013692271721"),
(1,"Whatever It Takes","Whatever It Takes Pink Whiff Of Freesia Body Mist 240ml","0815940026764"),
(1,"Whatever It Takes","Whatever It Takes Pink Whiff Of Lotus Body Mist 240ml","0815940026818"),
(1,"Whatever It Takes","Whatever It Takes Pink Whiff Of Orchid Body Mist 240ml","0815940026757"),
(1,"Whatever It Takes","Whatever It Takes Pink Whiff Of Rose Body Mist 240ml","0815940026795"),
(1,"Whatever It Takes","Whatever It Takes Pink Whiff Of White Musk Body Mist 240ml","0815940026832"),
(2,"Whatever It Takes","Whatever It Takes Serena Williams Breath Of Passion Flower Body Mist 240ml","0815940027143"),
(2,"Whatever It Takes","Whatever It Takes Serena Williams Flame Of The Forest Body Mist 240ml","0815940027129"),
(2,"Woods of Windsor","Woods Of Windsor Lavender Nourishing Hand Cream 75ml","5056179307766"),
(2,"Woods of Windsor","Woods of Windsor Lily of the Valley Nourishing Hand Cream 75ml","5056179307810"),
(2,"Woods of Windsor","Woods of Windsor True Rose Hand Cream 75ml","5056179307773"),
(2,"Yardley","Yardley Imperial Jasmine Soap 100g","4035773088746")]
json.dump(items,open('plan16.json','w'))
for b,br,n,bc in items: print(f"{bc} - {n}")
