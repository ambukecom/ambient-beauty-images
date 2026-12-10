import json
# (cat, brand, name, form, size, unit, gender, bc, price, cmp, qty)
FR = """Afnan|Afnan Perfumes Mystique Bouquet Eau de Parfum 80ml|80|Women|6290171073840|41.49|1
Afnan|Afnan Perfumes Ornament Purple Allure Eau de Parfum 100ml|100|Women|6290171070375|39.49|1
Afnan|Afnan Perfumes Portrait Abstract Eau de Parfum 100ml|100|Unisex|6290171073925|39.49|1
Afnan|Afnan Zimaya Night Shadow Eau de Parfum 100ml|100|Men|6290171072874|25.49|1
Rasasi|Rasasi Hawas Elixir Eau de Parfum 100ml|100|Unisex|0614514331057|30.49|5
Rue Broca|Rue Broca Hooked Pour Homme Eau de Parfum 100ml|100|Men|6290171072737|25.99|1
Rue Broca|Rue Broca League Premiere Eau de Parfum 100ml|100|Unisex|6290171075059|26.49|1
Rue Broca|Rue Broca Penthouse Versailles Eau de Parfum 100ml|100|Unisex|6290171010463|25.49|1
Rue Broca|Rue Broca Théorème Femme Eau de Parfum 90ml|90|Women|6290171070320|23.99|1
Swiss Arabian|Swiss Arabian Incense 01 Extrait de Parfum 50ml|50|Unisex|6295124047763|48.99|1
Swiss Arabian|Swiss Arabian Musk 01 Eau de Parfum 50ml|50|Unisex|6295124036798|48.99|1
Swiss Arabian|Swiss Arabian Shumoukh Al Ghutra Eau de Parfum 100ml|100|Men|6295124027727|52.99|1
Swiss Arabian|Swiss Arabian Valencia Eau de Parfum 100ml|100|Unisex|6295124027710|36.99|1
Zimaya|Zimaya AL Barari Coral Eau de Parfum 100ml|100|Unisex|6290171076025|30.99|1
Zimaya|Zimaya Bouquet Red Eau de Parfum 100ml|100|Unisex|6290171073482|25.49|1
Zimaya|Zimaya Brave Heart Eau de Parfum 100ml|100|Men|6290171071037|26.49|1
Zimaya|Zimaya Charisma Pour Homme Eau de Parfum 100ml|100|Men|6290171074908|26.49|1
Zimaya|Zimaya Cult Eau de Parfum 100ml|100|Unisex|6290171074465|24.99|1
Zimaya|Zimaya Impulse Oud Eau de Parfum 100ml|100|Men|6290171073499|23.99|1
Zimaya|Zimaya INEKAS SOLIS Eau de Parfum 100ml|100|Unisex|6290171074809|26.49|1
Zimaya|Zimaya Infrad Luxe Eau de Parfum 100ml|100|Women|6290171074861|29.49|1
Zimaya|Zimaya Infrad Noir Eau de Parfum 100ml|100|Men|6290171074878|29.49|1
Zimaya|Zimaya Mazaaj Infused Eau de Parfum 100ml|100|Men|6290171074731|29.49|1
Zimaya|Zimaya Mazaaj Rhythm Eau de Parfum 100ml|100|Unisex|6290171077282|30.99|1
Zimaya|Zimaya Modesh Aura Eau de Parfum 100ml|100|Men|6290171075646|30.49|1
Zimaya|Zimaya Noor Jazz Eau de Parfum 100ml|100|Unisex|6290171074458|29.49|1
Zimaya|Zimaya Noor Oud Eau de Parfum 100ml|100|Unisex|6290171073642|26.99|1
Zimaya|Zimaya Oud Is Great Extrait de Parfum 100ml|100|Unisex|6290171070269|26.49|1
Zimaya|Zimaya Rajwah Eau de Parfum 100ml|100|Unisex|6290171074830|24.49|1
Zimaya|Zimaya Ramsh Diva Eau de Parfum 100ml|100|Women|6290171075295|30.49|1
Zimaya|Zimaya Sharaf Divine Eau de Parfum 100ml|100|Unisex|6290171077213|34.49|1
Zimaya|Zimaya Tiramisu S?mores Eau de Parfum 100ml|100|Women|6290171077510|32.49|1
Zimaya|Zimaya Zukhruf Peach Please Eau de Parfum 100ml|100|Unisex|6290171077299|26.99|1"""
BB = """Molton Brown|Molton Brown Orange & Bergamot Hand Lotion 300ml|300|Women|5030805003482|27.49|3
Molton Brown|Molton Brown Orange & Bergamot Hand Wash 300ml|300|Women|0008080042439|25.99|1
Molton Brown|Molton Brown Pink Pepperpod Nourishing Body Lotion 300ml|300|Women|5030805003000|30.49|2
Molton Brown|Molton Brown Sunlit Clementine & Vetiver Body Lotion 300ml|300|Unisex|5030805024036|30.49|2
Mont Blanc|Mont Blanc Legend Deodorant Stick 75g|75|Men|3386460032735|23.49|4
Narciso Rodriguez|Narciso Rodriguez All Of Me Body Lotion 200ml|200|Women|3423222081409|26.99|1
Narciso Rodriguez|Narciso Rodriguez for Her Body Lotion 200ml|200|Women|3423470890037|29.49|5
Nicki Minaj|Nicki Minaj Minajesty Fine Fragrance Mist 236ml|236|Women|0812256026549|17.49|5
Nicki Minaj|Nicki Minaj Onika Body Mist 236ml|236|Women|0810101503030|17.49|5
Nicki Minaj|Nicki Minaj Pink Friday Body Mist 235ml|235|Women|0812256026563|16.99|5
Paco Rabanne|Paco Rabanne 1 Million Deodorant Stick 75ml|75|Men|3349666007990|27.49|5
Paco Rabanne|Paco Rabanne 1 Million Shower Gel 150ml|150|Men|3349668554768|27.99|5"""
def parse(s,cat): return [dict(cat=cat,brand=a,name=b,size=c,gender=d,bc=e,price=f,qty=int(g)) for a,b,c,d,e,f,g in (l.split("|") for l in s.splitlines())]
C = parse(FR,"Fragrance")+parse(BB,"Bath and Body")
json.dump(C,open("cand.json","w"),ensure_ascii=False,indent=0)
q="query{"+" ".join(f'b{i}: productVariants(first:3, query:"barcode:{c["bc"]}"){{nodes{{product{{id title status}}}}}}' for i,c in enumerate(C))+"}"
open("bcq.txt","w").write(q); print(len(C), len(q))
