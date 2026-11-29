import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."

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

CK, CH, CL, DG = "Calvin Klein", "Carolina Herrera", "Clinique", "Dolce & Gabbana"

# 1 CK Women mini set
t = "Calvin Klein Women Miniature Gift Set 4 x 15ml – Eternity, CK One & 2 x Obsession"
GS("3616303455378", CK, t, "Calvin Klein Women Miniature Gift Set 4 x 15ml", "Women", "15", "36.99", "49.99", 2, [],
   "Floral · Oriental", "Three Calvin Klein icons in one little box.",
   f"{t} brings together four 15ml minis of Calvin Klein classics: the romantic floral Eternity Eau de Parfum, the clean, easy-going CK One Eau de Toilette and two bottles of the warm, sensual Obsession Eau de Parfum. A lovely way to discover – or rediscover – the line.",
   ["Calvin Klein Eternity Eau de Parfum 15ml", "Calvin Klein CK One Eau de Toilette 15ml", "Calvin Klein Obsession Eau de Parfum 15ml", "Calvin Klein Obsession Eau de Parfum 15ml"],
   ["Three Calvin Klein classics in one set", "Two bottles of Obsession", "Handy 15ml minis for your handbag or travel", "A ready-made gift for her"],
   "EAN 3616303455378 matched on Superdrug (Women Miniature Gift Set 15ml Eternity EDP + 15ml CK One...) + Rainbow Cosmetics (4 piece: Eternity 15ml EDP, CK One 15ml EDT, 2 x Obsession 15ml EDP); Shure Cosmetics agrees. Other CK 4 x 15ml sets under other EANs have different line-ups – check the photos show 2 x Obsession. No pyramid (several scents); family Floral/Oriental from Eternity + Obsession. Women (CK One itself is unisex)." + AW,
   "Eternity EDP, CK One EDT and 2 x Obsession EDP minis.", ["Floral", "Oriental"], ["Floral", "Oriental"],
   name="Calvin Klein Women Miniature Gift Set", form_suffix=" Miniature Gift Set")

# 2 212 Heroes
t = "Carolina Herrera 212 Heroes Eau de Toilette 90ml"
F("8411061972656", CH, t, "Men", "90", "58.99", "75.99", 2,
  [("Top", "Pear, Ginger"), ("Heart", "Sage, Geranium"), ("Base", "Leather, Musk")],
  "Aromatic · Fruity · Woody", "For the free spirits of a new generation.",
  f"{t} is the 2021 men's fragrance from the 212 line, in its eye-catching roller-skate bottle. Juicy pear and zesty ginger open with energy, aromatic sage and geranium give it a fresh green heart, and it settles onto a modern base of leather and musk.",
  ["A juicy pear and ginger opening", "A fresh aromatic sage and geranium heart", "A modern leather and musk base", "The iconic roller-skate bottle"],
  "212 Men Heroes EDT 90ml confirmed by Carolina Herrera site (212 Heroes 90ml EDT) + EAN search hits (Shop Apotheke, Galaxus listings for 212 Men Heroes EDT 90ml). Pyramid agreed by brand + Parfumo (NST lists differently). 2021 per Parfumo + NST. Family per brand: aromatic fruity woody. Men." + AW,
  "pear and ginger over sage, leather and musk.", ["Aromatic", "Fruity"], ["Fruity", "Spicy", "Woody"],
  name="212 Heroes", **TC)

# 3 212 Sexy Men
t = "Carolina Herrera 212 Sexy Men Eau de Toilette 100ml"
F("8411061133019", CH, t, "Men", "100", "49.99", "64.99", 5,
  [("Top", "Mandarin, Bergamot"), ("Heart", "Cardamom, Pepper"), ("Base", "Vanilla, Sandalwood")],
  "Oriental · Spicy", "Warm, spicy and quietly seductive.",
  f"{t} is the sensual side of the 212 men's line, first launched in 2006. Bright mandarin and bergamot open fresh, cardamom and pepper bring warm spice to the heart, and it settles onto a smooth, sexy base of vanilla and sandalwood.",
  ["A bright mandarin and bergamot opening", "A warm cardamom and pepper heart", "A smooth vanilla and sandalwood base", "A 212 classic since 2006"],
  "212 Sexy Men EDT 100ml confirmed by Carolina Herrera site + LookFantastic + Well Pharmacy (name/size/conc); EAN search hits on Kruidvat + LookFantastic (EAN not printed on fetched page); newer packaging EAN 8411061865583 also exists. Pyramid agreed by brand, Osmoz, Well (Osmoz/Well also list guaiac, musk, amber in base – left out). 2006 per Osmoz + Well. Brand: ambery spicy. Men." + AW,
  "mandarin and cardamom over vanilla and sandalwood.", ["Oriental", "Spicy"], ["Spicy", "Vanilla", "Oriental"],
  name="212 Sexy Men", **TC)

# 4 212 VIP Black
t = "Carolina Herrera 212 VIP Black Eau de Parfum 100ml"
F("8411061043844", CH, t, "Men", "100", "61.49", "80.99", 5,
  [("Top", "Absinthe"), ("Heart", "Lavender, Leather"), ("Base", "Vanilla, Musk")],
  "Aromatic · Oriental", "The party starts here.",
  f"{t} is the darker, night-out member of the 212 VIP family. A bold hit of absinthe opens with attitude, aromatic lavender and smooth leather form the heart, and it settles onto a warm, addictive base of vanilla and musk.",
  ["A bold absinthe opening", "An aromatic lavender and leather heart", "A warm vanilla and musk base", "A bold scent for nights out"],
  "EAN 8411061043844 printed on The Perfume Shop (212 VIP Black EDP 100ml, 75790EDPJU); name/size on Carolina Herrera site; Boots lists the same pyramid. Pyramid agreed by brand, Boots, The Perfume Shop (Boots adds anise/fennel at top). Launch year only on one source – left out. Family: brand aromatic ambery woody, Boots spicy oriental. Men." + AW,
  "absinthe and lavender over vanilla and musk.", ["Aromatic", "Oriental"], ["Lavender", "Vanilla", "Oriental"],
  name="212 VIP Black", **PC)

# 5 212 VIP Black Elixir
t = "Carolina Herrera 212 VIP Black Elixir Eau de Parfum 100ml"
F("8411061105016", CH, t, "Men", "100", "71.49", "91.99", 5,
  [("Top", "Black Lavender, Grapefruit, Juniper"), ("Heart", "Black Liquorice, Orange Blossom, Saffron"), ("Base", "Black Vanilla, Oakwood, Vetiver")],
  "Gourmand · Aromatic", "212 VIP Black, turned up to elixir.",
  f"{t} is the 2025 intense take on 212 VIP Black. Black lavender, grapefruit and juniper open fresh and aromatic, a heart of black liquorice, orange blossom and saffron adds a rich gourmand twist, and it settles onto a deep base of black vanilla, oakwood and vetiver.",
  ["A fresh black lavender, grapefruit and juniper opening", "A rich black liquorice, orange blossom and saffron heart", "A deep black vanilla, oakwood and vetiver base", "The new elixir edition of 212 VIP Black"],
  "EAN 8411061105016 matched on Kruidvat (212 VIP Black Elixir 100ml, men); name/50+100ml EDP on Carolina Herrera site. Pyramid agreed by brand, Kruidvat, Parfumo, Zalora. 2025 per Parfumo + Zalora. Family per brand: ambery aromatic gourmand. Men (brand page sets no gender)." + AW,
  "black lavender and liquorice over black vanilla and oakwood.", ["Gourmand", "Aromatic"], ["Lavender", "Vanilla", "Woody"],
  name="212 VIP Black Elixir", **PC)

# 6 CH Pasion for Him
t = "Carolina Herrera CH Pasión for Him Eau de Parfum 100ml"
F("8411061055182", CH, t, "Men", "100", "46.49", "61.99", 5,
  [("Top", "Pink Pepper, Neroli"), ("Heart", "Cedarwood"), ("Base", "Vanilla, Tonka Bean")],
  "Woody · Amber · Spicy", "Passion, bottled for him.",
  f"{t} is a warm woody amber fragrance for men. Pink pepper and neroli open with a bright, spicy spark, smooth cedarwood forms the heart, and it settles onto a warm, enveloping base of vanilla and tonka bean.",
  ["A spicy pink pepper and neroli opening", "A smooth cedarwood heart", "A warm vanilla and tonka bean base", "A sensual woody amber signature"],
  "EAN 8411061055182 matched on Galaxus (CH Passion for Him EDP 100ml, men); CH Men Pasión 100ml EDP on Carolina Herrera site (coffret page; the brand's stand-alone page now redirects). Pyramid agreed by brand, Fragplace, TheScentBase (incense in different tiers – left out). 2023 per Fragplace + TheScentBase. Family per brand: woody amber incense. Men." + AW,
  "pink pepper and neroli over cedarwood, vanilla and tonka.", ["Woody", "Oriental"], ["Woody", "Spicy", "Vanilla"],
  name="CH Pasión for Him", **PC)

# 7 Chic EDP
t = "Carolina Herrera Chic Eau de Parfum 80ml"
F("8411061071601", CH, t, "Women", "80", "53.99", "68.99", 5,
  [("Top", "Red Freesia, Bulgarian Rose"), ("Heart", "Freesia, Orange Blossom"), ("Base", "Sandalwood, Vanilla, White Musk")],
  "Floral · Musky", "Effortless elegance, the Carolina Herrera way.",
  f"{t} is a graceful floral fragrance for women, first launched in 2002. Red freesia and Bulgarian rose open soft and romantic, freesia and orange blossom bloom at the heart, and it settles onto a warm, skin-like base of sandalwood, vanilla and white musk.",
  ["A romantic red freesia and Bulgarian rose opening", "A soft freesia and orange blossom heart", "A warm sandalwood, vanilla and white musk base", "A Carolina Herrera classic since 2002"],
  "EAN 8411061071601 matched on Carrefour UAE + Galaxus (Chic EDP 80ml, women). Pyramid agreed by Carrefour + Vivir (Galaxus puts orange blossom at top). 2002 per Carrefour + Vivir. No current brand page found. Women." + AW,
  "freesia and rose over sandalwood, vanilla and white musk.", ["Floral", "Musky"], ["Floral", "Rose", "Vanilla"],
  name="Carolina Herrera Chic", **PC)

# 8 Chic for Men
t = "Carolina Herrera Chic for Men Eau de Toilette 100ml"
F("8411061954966", CH, t, "Men", "100", "52.99", "66.99", 5,
  [("Top", "Bergamot, Watermelon"), ("Heart", "Cinnamon"), ("Base", "Cedarwood, Tonka Bean")],
  "Woody · Spicy · Citrus", "Modern charm with a warm, spicy edge.",
  f"{t} is a refined woody spicy fragrance for men. Fresh bergamot and juicy watermelon open bright and unexpected, warm cinnamon gives the heart its spice, and it settles onto a smooth base of cedarwood and tonka bean.",
  ["A fresh bergamot and watermelon opening", "A warm cinnamon heart", "A smooth cedarwood and tonka bean base", "Easy to wear, day or night"],
  "EAN 8411061954966 matched on ThePerfumeSpot + GiftExpress (Chic for Men EDT 100ml); Chic for Men EDT 100ml on Carolina Herrera site. Pyramid agreed by brand, GiftExpress, Fragplace (cardamom in different tiers – left out; ThePerfumeSpot lists different notes). Launch year disagrees (2003/2004) – left out. Family per brand: woody ambery citrus. Men." + AW,
  "bergamot and watermelon over cinnamon, cedar and tonka.", ["Woody", "Spicy"], ["Woody", "Spicy", "Citrus"],
  name="Chic for Men", **TC)

# 9 Clinique Happy Heart 100ml (needs-review: EAN)
t = "Clinique Happy Heart Eau de Parfum 100ml"
F("0020714881429", CL, t, "Women", "100", "30.49", "38.99", 5,
  [("Top", "Mandarin, Cucumber"), ("Heart", "Water Hyacinth")],
  "Floral · Fresh", "A warm, happy floral, straight from the heart.",
  f"{t} is Clinique's softer, more romantic take on Happy. Juicy mandarin and cool cucumber open fresh and bright, and a delicate heart of water hyacinth gives it a gentle, airy floral glow that dries down onto soft woods.",
  ["A fresh mandarin and cucumber opening", "A delicate water hyacinth heart", "A soft, airy floral feel", "Light enough to wear every day"],
  "needs-review: supplier EAN 0020714881429 not found on any retailer; Superdrug UK lists the 100ml as 0020714881443 – please check the barcode on the stock. Product (Happy Heart EDP Spray 100ml) confirmed by clinique.com, Superdrug, Argos, JustMyLook. Top + heart agreed by brand, Superdrug, JustMyLook; base differs (blond woods vs white woods/sandalwood) – base tier left out; brand's 2nd heart note (primrose) vs Superdrug (carrot blossom) left out. Women." + AW,
  "mandarin and cucumber over a water hyacinth heart.", ["Floral", "Fresh"], ["Floral", "Fresh", "Citrus"],
  name="Clinique Happy Heart", status="needs-review", **PC)

# 10 D&G Devotion set (needs-review: contents 1 source)
t = "Dolce & Gabbana Devotion Pour Homme Eau de Parfum 100ml Gift Set with 10ml Eau de Parfum"
GS("8054754403527", DG, t, "Dolce & Gabbana Devotion Pour Homme EDP 100ml Gift Set", "Men", "100", "50.99", "68.99", 5,
   [("Top", "Lemon"), ("Heart", "Coffee"), ("Base", "Patchouli")],
   "Woody · Spicy", "Devotion, with a spare for on the go.",
   f"{t} pairs a full-size Devotion for Men Eau de Parfum with a handy 10ml travel spray. Bright Italian lemon opens fresh and sunny, rich coffee warms the heart, and it settles onto a deep, woody base of patchouli.",
   ["Dolce & Gabbana Devotion Pour Homme Eau de Parfum 100ml", "Dolce & Gabbana Devotion Pour Homme Eau de Parfum 10ml"],
   ["A full-size bottle plus a 10ml travel spray", "A bright Italian lemon opening", "A rich coffee heart over patchouli", "A ready-made gift for him"],
   "needs-review: EAN 8054754403527 matched only on Gadcet (Devotion Pour Homme 100ml EDP + 10ml EDP set); no second EAN match (Navy Exchange sells a 100ml + 10ml set labelled Parfum) – please check the box contents. Notes lemon/coffee/patchouli agreed by D&G site, Sephora UK, Dillard's, Escentual; woody spicy per brand, Dillard's, Escentual. Men." + AW,
   "100ml EDP plus 10ml travel spray, lemon, coffee and patchouli.", ["Woody", "Spicy"], ["Woody", "Spicy", "Citrus"],
   name="Devotion Pour Homme", status="needs-review")

write_outputs()
