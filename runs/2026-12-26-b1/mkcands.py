import json
dp={r[0] for r in json.load(open('dpG.json'))['values'] if r}
pk={r[0] for r in json.load(open('prodK.json'))['values'] if r}
sk=[["Skincare","Sunkissed","Sunkissed Purifying Cleansing Foamer 150ml","Cleansing Lotion","150","ml","Unisex","5055193544331","13.99","18.99","5"],["Skincare","Sunkissed","Sunkissed Revitalising Glow Toner 250ml","Toning Lotion","250","ml","Unisex","5055193544355","13.99","18.99","5"],["Skincare","Sunkissed","Sunkissed Skin Anti Aging Collagen + Vitamin C Face Serum 30ml","Anti-Ageing Serum","30","ml","Unisex","5055193542177","13.99","17.99","5"],["Skincare","Sunkissed","Sunkissed Skin Collagen Boosting PDRN Rose & Peptide Serum 30ml","Face Serum","30","ml","Unisex","5055193553746","13.49","17.99","5"],["Skincare","Sunkissed","Sunkissed Skin Hyaluronic Acid Face Serum 30ml","Face Serum","30","ml","Unisex","5055193542184","13.99","18.99","5"],["Skincare","Sunkissed","Sunkissed Skin Hydrating Cerapeptide Toning Milk 250ml","Toning Lotion","250","ml","Unisex","5055193553753","13.99","17.99","5"],["Skincare","Sunkissed","Sunkissed Skin Night Repair Serum 30ml","Face Serum","30","ml","Unisex","5055193544263","13.99","18.99","5"],["Skincare","Sunkissed","Sunkissed Skin Twist To Swirl Cleansing Balm 40g","Cleansing Balm","40","g","Unisex","5055193553739","13.99","18.99","5"],["Skincare","Sunkissed","Sunkissed Skin Vitamin C Energising Face Mist 100ml","Face Mist","100","ml","Unisex","5055193550158","12.99","17.99","5"],["Skincare","Sunkissed","Sunkissed Skin Waterproof Eye Make-Up Remover 130ml","Makeup Remover","130","ml","Unisex","5055193550196","13.99","17.99","5"],["Skincare","Sunkissed","Sunkissed Under-Eye Serum 6ml","Eye Contour Serum","6","ml","Unisex","5055193545659","13.49","17.99","5"]]
hc=[["Haircare","Revox","Revox B77 Plex Step 4 Bond Care Shampoo 260ml","Shampoo","260","ml","Unisex","5060565104921","18.49","24.99","5"],["Haircare","Revox","Revox B77 Plex Step 4B Blonde Boost Shampoo 260ml","Shampoo","260","ml","Unisex","5060565105676","18.49","23.99","5"],["Haircare","Revox","Revox B77 Plex Step 5 Bond Care Conditioner 260ml","Conditioner","260","ml","Unisex","5060565104938","18.49","23.99","5"],["Haircare","Revox","Revox B77 Plex Step 6 Bond Smoothing Creme 260ml","Hair Cream","260","ml","Unisex","5060565104945","18.99","24.99","5"],["Haircare","Revox","Revox B77 Plex Step 7 Bond Repairing Oil 30ml","Hair Oil","30","ml","Unisex","5060565104952","17.49","23.99","5"]]
bb=json.load(open('cv_bath.json'))['values'][1:]
C=[]
for r in sk+hc+bb:
    r=r+['']*(11-len(r))
    if not r[7] or r[7] in dp or r[7] in pk or r[10] in ('','0'): continue
    cat={'Skincare':'Skincare','Haircare':'Haircare'}.get(r[0],'Bath & Body')
    C.append(dict(cat=cat,brand=r[1],name=r[2],form=r[3],size=r[4],unit=r[5],gender=r[6],bc=r[7],price=r[8],qty=r[10]))
json.dump(C,open('cands.json','w'),indent=0,ensure_ascii=False)
print(len(C))
q=" ".join(f'b{i}: productVariants(first:3, query:"barcode:{c["bc"]}"){{nodes{{product{{id title status}}}}}}' for i,c in enumerate(C))
open('q_bc.txt','w').write("query{"+q+"}")
