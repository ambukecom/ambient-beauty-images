import json, subprocess, re, html, sys
M = {
 "khulood": [("www.justmylook.com","le-falcone-khulood-extrait-de-parfum-85ml"),("emiratesoud.co.uk","khulood-perfume-le-falcone"),("filledwithbarakah.com","khulood-extrait-de-parfum-85ml-by-le-falcone")],
 "valentine": [("www.justmylook.com","le-falcone-mirsaal-valentine-eau-de-parfum-100ml"),("www.intenseoud.com","mirsaal-valentine-eau-de-parfum-spray-100ml-3-4-oz-by-le-falcone"),("filledwithbarakah.com","mirsaal-valentine-eau-de-parfum-100ml-by-le-falcone")],
 "alpha": [("www.justmylook.com","le-falcone-muharib-alpha-extrait-de-parfum-85ml"),("emiratesoud.co.uk","muharib-alpha-niche-collection-by-le-falcone"),("www.intenseoud.com","muharib-alpha-extrait-de-parfum-spray-85ml-2-9-oz-by-le-falcone"),("filledwithbarakah.com","muharib-alpha-eau-de-parfum-100ml-by-le-falcone")],
 "muharib": [("www.justmylook.com","le-falcone-muharib-extrait-de-parfum-85ml"),("emiratesoud.co.uk","muharib-perfume-85ml-edp-niche-collection-by-le-falcone"),("filledwithbarakah.com","muharib-extrait-de-parfum-85ml-by-le-falcone"),("tripletraders.com","muharib-eau-de-parfum-by-le-falcone-zoghbi-85ml-2-8-fl-oz")],
 "hero": [("www.justmylook.com","le-falcone-muharib-hero-extrait-de-parfum-85ml"),("emiratesoud.co.uk","muharib-hero-niche-collection-by-le-falcone"),("www.intenseoud.com","muharib-hero-extrait-de-parfum-spray-85ml-2-9-oz-by-le-falcone"),("filledwithbarakah.com","muharib-hero-extrait-de-parfum-85ml-by-le-falcone")],
 "qannas": [("www.justmylook.com","le-falcone-qannas-eau-de-parfum-90ml"),("emiratesoud.co.uk","qannas-perfume-le-falcone"),("filledwithbarakah.com","qannas-eau-de-parfum-90ml-by-le-falcone")],
 "autograph": [("www.justmylook.com","le-falcone-risala-autograph-eau-de-parfum-100ml"),("emiratesoud.co.uk","risala-autograph-le-falcone"),("www.intenseoud.com","risala-autograph-eau-de-parfum-spray-100ml-3-4-oz-by-le-falcone"),("filledwithbarakah.com","risala-autograph-eau-de-parfum-100ml-by-le-falcone")],
 "foryou": [("www.justmylook.com","le-falcone-risala-for-you-eau-de-parfum-100ml"),("emiratesoud.co.uk","risala-for-you-perfume-le-falcone"),("www.intenseoud.com","risala-for-you-eau-de-parfum-spray-100ml-3-4-oz-by-le-falcone"),("filledwithbarakah.com","risala-for-you-eau-de-parfum-100ml-by-le-falcone")],
 "shouq": [("www.justmylook.com","le-falcone-shouq-eau-de-parfum-90ml"),("emiratesoud.co.uk","shouq-perfume-le-falcone"),("filledwithbarakah.com","shouq-eau-de-parfum-100ml-by-le-falcone")],
 "harmony": [("www.justmylook.com","le-falcone-symphony-harmony-eau-de-parfum-100ml"),("emiratesoud.co.uk","symphony-harmony-le-falcone"),("www.intenseoud.com","symphony-harmony-eau-de-parfum-spray-100ml-3-4-oz-by-le-falcone"),("filledwithbarakah.com","symphony-harmony-eau-de-parfum-100ml-by-le-falcone")],
}
key = sys.argv[1]
for s,h in M[key]:
    r = subprocess.run(["curl","-s","-m","30",f"https://{s}/products/{h}.json"],capture_output=True,text=True).stdout
    try: p = json.loads(r)["product"]
    except Exception: print("==",s,"FAIL"); continue
    t = re.sub(r"<(br|/p|/li|/h\d)[^>]*>","\n",p["body_html"] or ""); t = html.unescape(re.sub(r"<[^>]+>"," ",t))
    t = re.sub(r"[ \t]+"," ",t); t = re.sub(r"\n\s*\n+","\n",t)
    print("==",s,"|",p["title"],"| bc:",[v.get("barcode") for v in p["variants"]],"| tags:",p.get("tags"))
    print(t.strip()[:3000])
