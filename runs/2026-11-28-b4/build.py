import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
RC, RO, SF = "Roberto Cavalli", "Rochas", "Salvatore Ferragamo"

def seo_t(t):
    P[-1]["seo"] = (t, P[-1]["seo"][1].replace(P[-1]["title"] + ":", t + ":", 1))

def GS(bc, vendor, title, seo_title, gender, size, price, cmp, qty, pyr, profile, hook, intro, contents, love, note, seo_d,
       of, fr, name, conc="Eau De Parfum", concl="Eau de Parfum", status="done", form_suffix=" Gift Set"):
    """Fragrance set (as runs/2026-11-28-b2)."""
    q2 = {"Men": ("Is it for men?", "Yes, it is a men's fragrance gift set."),
          "Women": ("Is it for women?", "Yes, it is a women's fragrance gift set."),
          "Unisex": ("Is it unisex?", "Yes, it is made for everyone.")}[gender]
    qs = ([(f"What does {name} smell like?", pyramid_answer(pyr))] if pyr else []) + [("What's in the set?", "; ".join(contents) + "."), q2]
    blocks = [("What's in the set", ul(contents))] + ([("Scent pyramid", kd(pyr))] if pyr else [])
    add(cat_name="Fragrances", bc=bc, title=title, vendor=vendor, type=TYPE[gender], gender=gender, cat=TAXON["perfume"],
        price=price, cmp=cmp, qty=qty, tags=[vendor, gender, conc], seo=(seo_title, f"{seo_title}: {seo_d}" + FREE), status=status,
        form=concl + form_suffix, size=size, unit="ml", note=note, gpc=GPC["fragrance"],
        mf={"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)},
        desc=body(hook, intro, blocks,
                  [("Brand", vendor), ("Concentration", concl), ("Contents", " + ".join(c.split(" (")[0] for c in contents)),
                   ("Scent profile", profile), ("Wear", gender)], love, qs))


SJP, SH, SU, TB, TH = "Sarah Jessica Parker", "Shakira", "Surrati", "Ted Baker", "Tommy Hilfiger"

# 1 Lovely
t = "Sarah Jessica Parker Lovely Eau de Parfum 100ml"
F("5060426150005", SJP, t, "Women", "100", "26.99", "34.99", 5,
  [("Top", "Bergamot, Mandarin, Lavender, Rosewood, Apple"), ("Heart", "Patchouli, Orchid, Narcissus"), ("Base", "Musk, Cedarwood, White Amber, Woods")],
  "Floral · Musky Woods", "Soft, elegant and effortlessly lovely.",
  f"{t} is the signature fragrance from Sarah Jessica Parker. Bergamot, mandarin, lavender and a crisp touch of apple open bright and fresh, a heart of patchouli, orchid and narcissus brings soft floral elegance, and it settles onto a warm skin-like base of musk, cedarwood, white amber and woods.",
  ["A fresh bergamot, mandarin and lavender opening", "A soft patchouli, orchid and narcissus heart", "A warm musk, cedarwood and white amber base", "A modern classic, first launched in 2005"],
  "EAN 5060426150005 matched on Kruidvat.nl (Lovely EDP 100ml, women) + ThePerfumeSpot (UPC 05060426150005, Lovely 3.4oz EDP). Pyramid agreed by Parfumo, The Perfume Shop, ThePerfumeSpot, Moonpig (lotus on one source only – left out; 'apple martini' shown as Apple). Floral per Parfumo + The Perfume Shop. 2005 per Parfumo + NST. Women." + AW,
  "bergamot and lavender over orchid, musk and woods.", ["Floral"], ["Floral", "Lavender", "Woody"],
  name="Sarah Jessica Parker Lovely", **PC)

# 2 Lovely You
t = "Sarah Jessica Parker Lovely You Eau de Parfum 100ml"
F("5060426157066", SJP, t, "Women", "100", "24.99", "33.99", 5,
  [("Top", "Freesia, Plum Blossom, Water Lily"), ("Heart", "Jasmine, Orange Blossom, Pink Peony"), ("Base", "Musk, Benzoin, Vanilla Orchid")],
  "Floral · Musky", "A soft floral hug in a bottle.",
  f"{t} is a soft floral musk fragrance for women. Freesia, plum blossom and water lily open fresh and delicate, a heart of jasmine, orange blossom and pink peony blooms radiant and feminine, and it settles onto creamy musk, benzoin and vanilla orchid.",
  ["A delicate freesia, plum blossom and water lily opening", "A radiant jasmine, orange blossom and peony heart", "A creamy musk, benzoin and vanilla orchid base", "Generous 100ml bottle"],
  "EAN 5060426157066 matched on Kruidvat.nl (Lovely You EDP 100ml) + ThePerfumeSpot (UPC 05060426157066, Lovely You 3.4oz EDP). Pyramid agreed by Parfumo, Well Pharmacy, ThePerfumeSpot (Perfumer & Flavorist same notes untiered). Floral musk per Well + ThePerfumeSpot. 2020 per Parfumo + Perfumer & Flavorist (left out of copy). Women." + AW,
  "freesia and jasmine over musk and vanilla orchid.", ["Floral", "Musky"], ["Floral", "Jasmine", "Vanilla"],
  name="Lovely You", **PC)

# 3 Shakira Dream
t = "Shakira Dream Eau de Toilette 50ml"
F("8411061916964", SH, t, "Women", "50", "16.99", "22.99", 5,
  [("Top", "Blood Orange, Pink Pepper"), ("Heart", "Rose, Jasmine, Caramel"), ("Base", "Patchouli, Vanilla, Musk")],
  "Floral · Sweet", "Sweet, sparkling and full of dreams.",
  f"{t} is a sweet floral fragrance for women. Juicy blood orange and pink pepper open bright and sparkling, a heart of rose, jasmine and caramel adds soft, sweet femininity, and it settles onto warm patchouli, vanilla and musk.",
  ["A sparkling blood orange and pink pepper opening", "A sweet rose, jasmine and caramel heart", "A warm patchouli, vanilla and musk base", "Handy 50ml size"],
  "EAN 8411061916964 matched on Superdrug (Shakira Dream EDT 50ml Spray, women) only; 50ml EDT also on Beleza na Web; ThePerfumeSpot 80ml EAN 8411061916933 fits the range. Pyramid agreed by Parfumo + Beleza na Web (ThePerfumeSpot subset); Superdrug's description lists bergamot/berries on top – not used. Family: floral agreed (Beleza floral oriental, ThePerfumeSpot floral gourmand). Not Sweet Dream / Golden Dream. Women." + AW,
  "blood orange and rose over caramel and vanilla.", ["Floral", "Gourmand"], ["Floral", "Rose", "Vanilla"],
  name="Shakira Dream", **TC)

# 4 Surrati Oud For Greatness
t = "Surrati Oud For Greatness Extrait de Parfum 100ml"
F("6281085034430", SU, t, "Unisex", "100", "24.49", "32.99", 4,
  [("Top", "Caramel, Nutmeg"), ("Heart", "Patchouli, Cashmere Wood"), ("Base", "Moss")],
  "Woody · Sweet Spice", "Warm caramel and spice over rich woods.",
  f"{t} is a rich woody fragrance made for everyone. Sweet caramel and warm nutmeg open inviting and spicy, a heart of patchouli and cashmere wood brings smooth, deep woodiness, and it settles onto an earthy moss base. A long-lasting Extrait de Parfum strength scent.",
  ["A sweet caramel and nutmeg opening", "A smooth patchouli and cashmere wood heart", "An earthy moss base", "Long-lasting Extrait de Parfum strength"],
  "NEEDS REVIEW: name spelling. Every retailer (Faire EAN page, Cosmetify, IntenseOud) spells it 'Oud For Grateness' – supplier says 'Greatness'; kept supplier spelling, please check the box. Concentration: supplier form column says EDP, but supplier name + Faire (GTIN 6281085034430, Extrait 100ml, unisex) + Cosmetify say Extrait de Parfum – listed as Extrait. Pyramid agreed by Faire + IntenseOud (may share brand copy). Woody per IntenseOud + Cosmetify. Not the Initio scent. Unisex." + AW,
  "caramel and nutmeg over patchouli and cashmere wood.", ["Woody", "Spicy"], ["Woody", "Spicy"],
  name="Oud For Greatness", status="needs-review", conc="Extrait De Parfum", concl="Extrait de Parfum")

# 5 Ted Baker Skinwear 200ml
t = "Ted Baker Original Skinwear Eau de Toilette 200ml"
F("5060523019182", TB, t, "Men", "200", "25.49", "32.99", 5,
  [("Top", "Lemon, Bergamot, Lime"), ("Heart", "Juniper, Cypress, Rosemary"), ("Base", "Cedar, Musk, Amber, Sandalwood")],
  "Woody · Aromatic", "Fresh, clean and made to wear every day.",
  f"{t} is Ted Baker's classic fresh fragrance for men in a big 200ml bottle. Zesty lemon, bergamot and lime open crisp and clean, a heart of juniper, cypress and rosemary adds an aromatic edge, and it settles onto warm cedar, musk, amber and sandalwood.",
  ["A zesty lemon, bergamot and lime opening", "An aromatic juniper, cypress and rosemary heart", "A warm cedar, musk, amber and sandalwood base", "Big 200ml bottle"],
  "EAN 5060523019182 matched on Superdrug (Ted Baker Skinwear EDT For Him 200ml) + Desertcart/Amazon (MPN 5060523019182, Original Skinwear EDT 200ml, woody aromatic). Pyramid agreed by Superdrug, The Perfume Shop, Parfumo (vetiver/patchouli on one source only – left out). Woody aromatic per Superdrug + Desertcart. Men. Standard edition (not limited-edition print) – check photos match." + AW,
  "citrus and juniper over cedar and musk. 200ml.", ["Woody", "Aromatic"], ["Woody", "Citrus", "Sandalwood"],
  name="Ted Baker Skinwear", **TC)

# 6 Impact
t = "Tommy Hilfiger Impact Eau de Toilette 100ml"
F("0022548420126", TH, t, "Men", "100", "43.49", "59.99", 5,
  [("Top", "Red Apple, Grapefruit, Bitter Orange, Bergamot, Pink Pepper"), ("Heart", "Elemi, Cypress, Clary Sage, Labdanum"), ("Base", "Cedarwood, Amber, Musk, Sandalwood, Akigalawood")],
  "Woody · Aromatic", "Make your impact.",
  f"{t} is a confident woody aromatic fragrance for men. Red apple, grapefruit, bitter orange, bergamot and pink pepper open fresh and energising, a heart of elemi, cypress, clary sage and labdanum adds aromatic depth, and it settles onto cedarwood, amber, musk, sandalwood and akigalawood.",
  ["A fresh apple, grapefruit and bergamot opening", "An aromatic elemi, cypress and clary sage heart", "A warm cedarwood, amber and sandalwood base", "Generous 100ml bottle"],
  "Primary EAN 0022548420126 not found on any web page; alt supplier EAN 7640496670177 on eBay only (Impact EDT 3.4oz). Identity clear: EDT 100ml per Escentual, ASOS, Cloud10, FragranceNet (Escentual/ASOS say it comes with a 4ml travel spray – not mentioned in copy, please check stock). Pyramid agreed by Escentual, ASOS, Cloud10 (coca leaf on two only – left out). Woody aromatic per Cloud10 + Escentual. 2020 (left out of copy). Men." + AW,
  "apple and bergamot over cedarwood and amber.", ["Woody", "Aromatic"], ["Woody", "Citrus", "Fresh"],
  name="Tommy Hilfiger Impact", **TC)

# 7 Impact Intense
t = "Tommy Hilfiger Impact Intense Eau de Parfum 100ml"
F("0022548427514", TH, t, "Men", "100", "41.49", "54.99", 5,
  [("Top", "Red Apple, Elemi, Bergamot"), ("Heart", "Chestnut, Labdanum, Cardamom"), ("Base", "Cedarwood, Sandalwood, Akigalawood")],
  "Amber · Woody", "A deeper, warmer Impact.",
  f"{t} is the richer, more intense take on Tommy Hilfiger Impact. Red apple, elemi and bergamot open bright and resinous, a heart of ambery chestnut, labdanum and cardamom adds warmth, and it settles onto smooth cedarwood, sandalwood and akigalawood.",
  ["A bright red apple, elemi and bergamot opening", "A warm chestnut, labdanum and cardamom heart", "A smooth cedarwood, sandalwood and akigalawood base", "Intense Eau de Parfum strength"],
  "Primary EAN 0022548427514 not found on any web page; alt supplier EAN 7640496670191 on ThePerfumeSpot (Impact Intense 3.4oz EDP). EDP 100ml per Woolworths SA, Escentual, Lookfantastic, Cloud10, NST (NST: includes 4ml travel spray – not in copy). Pyramid agreed by Woolworths, Escentual, Cloud10, NST, FragranceNet (amber/tonka on some only – left out). Amber woody per Escentual + Next + Cloud10. 2021 (left out). Men." + AW,
  "apple and chestnut over cedarwood and sandalwood.", ["Oriental", "Woody"], ["Woody", "Spicy", "Sandalwood"],
  name="Tommy Hilfiger Impact Intense", **PC)

FOR = [("Top", "Lemon, Black Pepper, Ginger"), ("Heart", "Lavender, Cinnamon, Sage"), ("Base", "Patchouli, Woods, Musk")]
# 8 Tommy Forever
t = "Tommy Hilfiger Tommy Forever Eau de Toilette 100ml"
F("7640496671976", TH, t, "Men", "100", "37.49", "50.99", 5, FOR,
  "Aromatic · Fougère", "A fresh tribute to the original Tommy.",
  f"{t} is a modern tribute to the original TOMMY fragrance. Lemon, black pepper and ginger open zesty and lively, a heart of lavender, cinnamon and sage adds a classic aromatic warmth, and it settles onto patchouli, clean woods and musk.",
  ["A zesty lemon, black pepper and ginger opening", "A classic lavender, cinnamon and sage heart", "A clean patchouli, woods and musk base", "A modern tribute to the original TOMMY"],
  "EAN 7640496671976 matched on McGrocer (Tommy Forever EDT 100ml) + Gadcet (Tommy Forever 100ml EDT Spray, men) + Desertcart. Pyramid agreed by The Perfume Shop, Inish Pharmacy, Gadcet (Retail Times places lavender top / patchouli heart – minority). Aromatic fougère per Gadcet + Notino + Inish. 2024 per Retail Times + ScentAdvice (left out). Men." + AW,
  "lemon and ginger over lavender and woods.", ["Fougere", "Aromatic"], ["Lavender", "Citrus", "Woody"],
  name="Tommy Forever", **TC)

# 9 Tommy Forever gift set
t = "Tommy Hilfiger Tommy Forever Eau de Toilette 100ml Gift Set with 100ml Body Wash"
GS("7640496672485", TH, t, "Tommy Hilfiger Tommy Forever EDT 100ml + Body Wash Gift Set", "Men", "100", "35.99", "48.99", 5, FOR,
   "Aromatic · Fougère", "Fresh Tommy style, from shower to spritz.",
   f"{t} pairs Tommy Forever with a matching body wash. Lemon, black pepper and ginger open zesty and lively, a heart of lavender, cinnamon and sage adds classic aromatic warmth, and it settles onto patchouli, clean woods and musk.",
   ["Tommy Forever Eau de Toilette 100ml (spray)", "Tommy Forever Body Wash 100ml"],
   ["A zesty lemon, black pepper and ginger opening", "A classic lavender, cinnamon and sage heart", "A clean patchouli, woods and musk base", "A matching body wash to layer the scent"],
   "NEEDS REVIEW: barcode. EAN 7640496672485 only seen in Notino UK image file names (Tommy Forever gift set for men) – no retailer page lists it; please check the box. Contents 100ml EDT + 100ml Body Wash per Zalando DE, Inish Pharmacy, BPerfect, Cosmetify (Notino says shower gel). Pyramid as Tommy Forever EDT (The Perfume Shop, Inish, Gadcet). Not the original TOMMY set. Men." + AW,
   "a 100ml spray with matching 100ml body wash.", ["Fougere", "Aromatic"], ["Lavender", "Citrus", "Woody"],
   name="Tommy Forever", status="needs-review", **TC)

# 10 Tommy Girl
t = "Tommy Hilfiger Tommy Girl Eau de Toilette 100ml"
F("7640496670139", TH, t, "Women", "100", "28.49", "35.99", 5,
  [("Top", "Apple Blossom, Blackcurrant, Mandarin, Camellia"), ("Heart", "Honeysuckle, Grapefruit, Violet"), ("Base", "Cedarwood, Sandalwood, Magnolia, Jasmine, Rose")],
  "Fresh · Floral", "The classic all-American fresh floral.",
  f"{t} is the iconic fresh floral fragrance for women. Apple blossom, blackcurrant, mandarin and camellia open bright and sparkling, a heart of honeysuckle, grapefruit and violet adds a fresh, airy feel, and it settles onto cedarwood, sandalwood, magnolia, jasmine and rose.",
  ["A sparkling apple blossom and blackcurrant opening", "A fresh honeysuckle, grapefruit and violet heart", "A soft woods and white floral base", "An iconic fresh floral classic"],
  "EAN 7640496670139 matched on Superdrug (Tommy Girl EDT 100ml) + WatchMaxx (Girl EDT 3.4oz/100ml, women). Pyramid agreed by WatchMaxx + Parfumo ('citrus' accord left out; Parfumo also puts rose in the heart). Floral per Superdrug + WatchMaxx + Parfumo. Women." + AW,
  "apple blossom and honeysuckle over woods and florals.", ["Floral", "Fresh"], ["Floral", "Fresh", "Fruity"],
  name="Tommy Girl", **TC)

write_outputs()
