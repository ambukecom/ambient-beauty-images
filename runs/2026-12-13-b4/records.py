import json
P=json.load(open('P.json')); ids=json.load(open('ids.json'))
folders=["1o2Gy4GOQ0lKa3G8L1qM4QKrZJC4hGGBP","1HQJhaLok6CziX5Io5zMSOZZ5vR3-ZsGs","1aJ9grAYodIOIRQ-6GHXekA3BPIpebde0","1riO1QCpdWf5pXadGLCDHQ1K10xl4Hasf","1GPD2HfQ2EJOCZCMBmR5m1OCDcRqrgDb4","1sdcwm0i57SQ_-5WRVp-Rnu6-O_Plmggu","1Gg4miD9hKjM8fIckvL7COI8kjES9C5wB","1K752iJejfdrOGiyCLY3Rgjw-mDhub04l","1GOXU7ioBWtDvjHGrnV373wszbnlum5tQ","1Xl6wZud6afMP5MwFhBfO3V31JLqA1EUA"]
sup={"0840881132014":("Andrew Hilfiger American Tobacco Eau de Toilette 100ml Spray","44","5.76"),
"0840881132021":("Andrew Hilfiger Irish Chestnut Eau de Toilette 100ml Spray","50","5.76"),
"8809954941498":("Beauty of Joseon Dynasty Cream 100g","30","16.17"),
"8809525249565":("Beauty of Joseon Dynasty Cream 50g","50","11.17"),
"0738678001004":("American Crew Daily Cleansing Shampoo 1000ml","35","13.03"),
"0738678002698":("American Crew Fiber Hair Gel  85g","50","7.92"),
"0098132573431":("bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g - Integrity","50","4.18"),
"0098132585212":("bareMinerals Original Liquid Mineral Foundation SPF20 30ml - 24 Neutral Dark","38","4.18"),
"3614273475600":("Atelier Cologne Bois Montmartre Candle 180g","50","21.80"),
"3614273475808":("Atelier Cologne Figuier Andalou Candle 180g","50","21.80")}
dcat={"Fragrances":"Fragrance","Skincare":"Skincare","Haircare":"Haircare","Makeup":"Makeup","Bath & Body":"Bath and Body"}
r0=1085; A=[];C=[];WS=[];DS=[];DP=[]
for i,(p,(pid,vid,iid)) in enumerate(zip(P,ids)):
    row=r0+i; fl="https://drive.google.com/drive/folders/"+folders[i]
    A.append([p["status"]])
    C.append([p["cat_name"],p["vendor"],p["title"],"",p["form"],p["size"],p["unit"],p["gender"],p["bc"],"","","£"+p["price"],"","",p["qty"],"","",fl,"","","12/13/2026","https://admin.shopify.com/store/f1d55c-f7/products/"+pid,p["note"]])
    n,sl,sp=sup[p["bc"]]
    WS.append([n,str(p["qty"])])
    DS.append([p["bc"],n,p["title"],dcat[p["cat_name"]],pid,vid,iid,sl,str(p["qty"]),sp,p["price"],"","DRAFT","No","","Created 13/12/2026 run 4",str(row)])
    DP.append(["drafted",pid,str(row)])
json.dump(dict(A=A,C=C,WS=WS,DS=DS,DP=DP),open('records.json','w'),ensure_ascii=False)
print(json.dumps(A)); print(json.dumps(WS,ensure_ascii=False)); print(json.dumps(DS,ensure_ascii=False)); print(json.dumps(DP))
