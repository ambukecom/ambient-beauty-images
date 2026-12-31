import json,re
F={'8028713150029':'1abbN-4fFG6yCsgs3Sow4KUH9MNvSB9L0','8411061701041':'1YctHhi1hLLgWFpbQTxtb1Re4WykTKZuw','0641628002719':'1KzEoUCHUB_BF0HGlT8W2JHMFaWNSmN7o','0887167485471':'1bHGSoIOQqtskFrqujYqabgCjDozlPD-V','0018084037348':'1Uuw-t9SWNn5W7CwZu5P6cacPkLa4jY77','0018084998106':'1kKbEaRFZH35_JLZ1bC0DXlO_wG5W4Fjs','0716170086545':'1RRykVc06672AWmQDE3dd_QfXdqtCiVQK','0716170086538':'1hsYlGEbPI0_d2XxwyC5WarFru90nqhY8','7640171196237':'1poI_BN9mSj5fy6SokrJ3Kk6bTLc4FJ0w','7640171199016':'1clw3M5hrk2YRIspoLGS_wSVRIX8yiRcF','0022548386231':'1y7LX9JhOLNh4WEmk1PcJ35sEW6xG8ENk','6294015171303':'1UEwsLeV5_2GuYPxrZG_2g23mUUTKN7eM','3614274142334':'10QTQ--e1N3wTHf8lQ7txg-MK7V2KZUJA','0018084037430':'1cNJ7YO4SA3rD-vjQLeJq1VQd6IcAVJkN','5060150182105':'1MFdivx8z6bXIV4y1SgJtc4RRgMDiMBRA','0716170141367':'1lm1TJBzRleDfOJE0uHJGjYd-lPnUTuZg','0716170311173':'18e6m1-I88aqxzdA4YHsvO0hogU0w4IHv','7640171198736':'1JFC3IJD7YIhP46-x8V3ksaE03oT26A6M','7640171196626':'1SxRIhQuzp8-l6XRgqvqPlp7yCIC-bd9i','3386460066082':'1m6jXQe-3ORrcwydbnJHAiPH3W9dMjKM3','3386460114356':'1HgC-tfwhERtKnxxmwoaimY3WHwGWl2CY','3614226905789':'13A5kmDqrCsFh_Ibpdr74z5jLz2O9g2U1','5060150182273':'1CxakWx3IDk4xksFUQ0DKztI-O6mgs7-C','5060150185373':'1qSZ2_ileQTVwkwaWUNp__eUwTl-YpKS2','0716170226217':'1GkzdWlU6mAxURO-kEytPsb_HhAE1wQJm','3380810482416':'1W-SRzzSxdSRPs5eW0sQnNUqZLIJDjp9y','7640171197975':'1STQX_vjoNzhxjel3c7FyPqqW2Y2O_rfE','7640171196619':'121KxqzbsF_-eyw__XDN_Nnj30ktDkkX9','3616302020652':'1GldJZjRCTCdwLHo-E5mVqA4TDgBl0_c8','3616300892428':'1Uxgqp9iSr_m_c_vYG7FGLvQezkzfhHUa','0783320419485':'1v1fxd4HI4KJdSLiN257kvfwvD-XT-BI-','0783320416118':'1a2fMqtqKkRo2FqdIYUrlqU3hagLwq2ua','0850056933551':'1w-x6lQWI3S8XV3PfykdV070YcxwbjNRy','0850018802451':'1lMfc8-k87RwlZSd_huXoZ7UHmnhEqjV3','3380810482546':'1clW7b_anQaqyqJbHN5MAmR1h2ByTmO3s','6290360597225':'1lwf8VI9TlEn1k2V3_6F0jP5LoruM6oP7','0810912035935':'12uDN1_zUh4m548DbAGEGRjrVtfSNyN8V','3360373048861':'16X0B1zuqHfE1Ozh-joCuE4GpMeX-Ol2w','3614274026498':'1HpiraYET8rE7Winu4PzoLBqPJUPMbKht','3614274026504':'1zCmuaArHAIhaxdGpfXOPvryQbfApE4_6'}
T={n['id'].split('/')[-1]:n for n in json.load(open('targets.json'))['data']['nodes'] if n}
T['16010673422676']={'title':'Cacharel Ella Ella Eau de Parfum 100ml'}
p=json.load(open('plan40.json'))
times={1:'0:10',2:'6:10',3:'12:10',4:'18:10'}
rows=[];trw=[]
for it in p:
    name=it['name']; typ=it['tr'][4]
    if ' - ' in name:
        sh=name.split(' - ',1)[1]
        m=re.search(r'(\d+(?:\.\d+)?)\s?(ml|g)\b',name.split(' - ')[0])
        opt=sh if typ=='Shade' else sh+(' '+m.group(1)+m.group(2) if typ=='Option' and m.group(1) not in T[it['tr'][5]]['title'] else '')
    else:
        m=re.search(r'(\d+(?:\.\d+)?)\s?(ml|g)\b',name); opt=m.group(1)+m.group(2)
    it['opt']=opt
    link='https://drive.google.com/drive/folders/'+F[it['bc']]
    rows.append(['31/12/2026',str(it['batch']),times[it['batch']],it['cat'],it['brand'],name,it['bc'],it['bc']+' - '+name,link,'merge – waiting for photos' if it['batch']==1 else 'planned',it['tr'][5],'','','MERGE: add %s to %s'%(opt,T[it['tr'][5]]['title'])])
    trw.append((it['trow'],link))
json.dump(rows,open('dp_rows.json','w'),ensure_ascii=False); json.dump(trw,open('tr_rows.json','w'))
for r in rows: print(r[1],r[13])
