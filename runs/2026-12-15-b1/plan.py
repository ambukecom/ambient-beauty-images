import json
exec(open('cand.py').read()); exec(open('order.py').read())
F={"6291107168234":"17f0oQVpUhhXD1IllX_pKrRMEB6dEWelU","6291107166568":"1Hv7ABkBIbH-Jyubtdru-M6IASjJkkN_A","8718719850060":"1Ggw0G0oVoqHHjZthYenuER2GoKr2PShM","6291107162737":"1VEu8IKrXhy4sa6fPP3cnbEdUJSAQ7P5z","8809968133179":"1nM16gteTOb1hErooVry2Z6V2oPWlBhXQ","3614274506433":"16yKfGCCUmQk4V64mRvPpnzDdBJ6iiQzJ","0716170214900":"1uKQyQwefRoKqc57Rj-KLuwCsZNA69QQK","0716170214948":"1ffHlUx1DMKc1ujROjjd81UGvnbYDDWOI","3614274170429":"10Ni-zLwdpsj4O9HPjZb1iVASUd5wOj-a","0719346260404":"1_Kt9HZepmXbX6TTRhJG2tAEJgPHbaOno",
"6291107168210":"1eG47BvXv7mZrtD47KICOcAn_2d96zrq5","6291107162720":"10FSuJJr-MnS_apqva455KsEjzN-acLXX","0783320416101":"1WqtJitH0SJHyN80EeBcX_4IhlR-1XU2X","0783320461019":"1wDJG1Z73l4fZAKL8VDEGxBKg04_fUsLg","3614273393546":"1h2lLxDAGDoGc-JJ8gsLuJWewpv8r63RC","3367729022599":"1Z_Fk9aOECV0gDakDxIX3BNXqqDxA1H7T","0716170214870":"1tCEFDF8mHrSNHtjmSYAHcInIUQXgetvj","0716170214894":"12E3MSrpFG2uT-OBplnNdQXpezVjm2xxQ","0737052456164":"1t6mB2Iuifxju02VsGDGYmJymxNOOkKyG","0737052456133":"1Jgf1VLiKrxfELzq616grEbCKF8kKnd_3",
"0783320403897":"16wyUC5N_h9rCwbIOG3gwKNbTbuaUQIQ_","8411061934524":"17eFbuQULVBk_TnqHMmcdKDj4UwAmW7-v","5050456524372":"1E5zjHq9mWGzLmV3Vzz9o4E6ZX8mkwQU4","0719346218535":"166GgTpvYS_wsOSrntexuJuMDPYgTg63Z","0809280158483":"1gAkGLGkqhMUTN3p45cvdkFbALVOcUAIM","0809280138720":"1mXK152HH-FRWozOxuRkXVacUFJ0FcsS9","0716170214887":"1RqGM847et-NEeGHWEjVKQ-KRjvKpfBlw","0716170214832":"1NSaOPzqvcfKOmmPAyOcIv93miEpNP3Dy","0719346265270":"1vJMQiQDaFYaTr0-5ipBete5NNx6Rs_GQ","0849017007554":"15USY1g7ztPlamGKFh8CkV2j8tMotbJQP",
"0719346265980":"1WYpt2IaPnL-E4Exr__SUqhuncugTfdpO","0719346256537":"1Rghbia7NbgpN5mpIynLZFekcNMBB5wge","0719346265997":"1fNmmpZJ8EkgD1x8-O1FoJPiEv9_jrjdz","3386460113748":"1Z7Reu6kfWpPRH5KLfCsVN6uqtAzyT6kt","3666057014178":"1mGW6RWGiIxXcNfPRp896u7xTII-tLJsQ","3380810378818":"1pyJqaKj5fcckliq_KbEJ5XsZj21biiyt","0716170214818":"1zCKjzYWeIB1QW9hqU-O4TuvNVlwEts0X","0716170235516":"17GCtqkPeLO454ECkFz_t7kVTZKI6C2VD","0849017007950":"1jgsTcG_zC6eqp5VBAg0doUr6yrDD44y-","3274872499355":"1QKehJw2I1EJMjLbq0Y7-CIUb3sL8k6yJ"}
d={c[7]:c for c in C}; T={1:"00:10",2:"06:10",3:"12:10",4:"18:10"}
rows=[];plan=[];r=1024
for b,v in order.items():
  for bc in v:
    c=d[bc]; nm=' '.join(c[2].split()); fn=bc+' - '+nm; link="https://drive.google.com/drive/folders/"+F[bc]
    rows.append(["15/12/2026",str(b),T[b],c[0],c[1],nm,bc,fn,link,"planned"])
    plan.append(dict(batch=b,cat=c[0],brand=c[1],name=nm,form=c[3],size=c[4],unit=c[5],gender=c[6],bc=bc,price=c[8],qty=c[9],folder_name=fn,folder=link,plan_row=r)); r+=1
json.dump(plan,open('plan40.json','w'),indent=0,ensure_ascii=False)
json.dump(rows,open('planrows.json','w'),ensure_ascii=False)
