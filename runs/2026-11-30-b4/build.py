import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")


def GS(bc, vendor, title, seo_t, gender, size, price, cmp, qty, pyr, profile, hook, intro, contents, love, note, seo_d,
       of, fr, name, conc="Eau De Parfum", concl="Eau de Parfum", status="done", form_suffix=" Gift Set", extra=()):
    """Fragrance set: fragrance standard (3 tags) plus a 'What's in the set' block (as 2026-11-22-b4)."""
    q2 = {"Men": ("Is it for men?", "Yes, it is a men's fragrance gift set."),
          "Women": ("Is it for women?", "Yes, it is a women's fragrance gift set."),
          "Unisex": ("Is it unisex?", "Yes, it is made for everyone.")}[gender]
    qs = ([(f"What does {name} smell like?", pyramid_answer(pyr))] if pyr else []) + [("What's in the set?", "; ".join(contents) + "."), q2]
    blocks = [("What's in the set", ul(contents))] + ([("Scent pyramid", kd(pyr))] if pyr else []) + list(extra)
    add(cat_name="Fragrances", bc=bc, title=title, vendor=vendor, type=TYPE[gender], gender=gender, cat=TAXON["perfume"],
        price=price, cmp=cmp, qty=qty, tags=[vendor, gender, conc], seo=(seo_t, f"{seo_t}: {seo_d}" + FREE), status=status,
        form=concl + form_suffix, size=size, unit="ml", note=note, gpc=GPC["fragrance"],
        mf={"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": list(of), "fragrance": list(fr)},
        desc=body(hook, intro, blocks,
                  [("Brand", vendor), ("Concentration", concl), ("Contents", " + ".join(c.split(" (")[0] for c in contents)),
                   ("Scent profile", profile), ("Wear", gender)], love, qs))



AW = " Awaiting photos."
PA = dict(conc="Parfum", concl="Parfum")
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Kenzo Flower EDT 100ml (2021 version)
t = "Kenzo Flower by Kenzo Eau de Toilette 100ml"
F("3274872404304", "Kenzo", t, "Women", "100", "44.49", "56.99", 1,
  [("Top", "Sicilian Lemon, Litchi, Ginger"), ("Heart", "Rose Water, Chamomile, Mimosa"), ("Base", "Amber, White Musk, Madagascar Vanilla, Patchouli")],
  "Floral · Fresh · Musky", "Kenzo's iconic poppy, reimagined as a bright, airy floral.",
  f"{t} is the 2021 Eau de Toilette by Alberto Morillas – a lighter, brighter take on the iconic poppy bottle. Sicilian lemon, litchi and ginger open with sparkle, a soft heart of rose water, chamomile and mimosa follows, and it settles on amber, white musk, Madagascar vanilla and patchouli.",
  ["A sparkling lemon, litchi and ginger opening", "A soft rose water, chamomile and mimosa heart", "A warm amber, white musk and vanilla base", "Kenzo's iconic poppy bottle in the 100ml size"],
  "EAN 3274872404304 matched as Flower by Kenzo EDT 100ml on Amazon UK (B09CGJS6Y7) and drogist.nl ('Eau de Toilette 21 100 ML' = 2021 version). Pyramid agreed by Notino UK + Ferwer (Thescentbase 3rd check); top orange (Notino) vs mandarin (Ferwer) left out. 2021, Alberto Morillas (Notino, Ferwer). Floral per Notino/Ferwer. Women. This is the 2021 EDT, different from the older Flower EDT. Kenzo Flower EDT 50ml already on the site (different size)." + AW,
  "lemon, litchi and ginger over rose water, mimosa, white musk and vanilla.", ["Floral", "Fresh"], ["Floral", "Rose", "Fresh"],
  name="Flower by Kenzo Eau de Toilette", **TC)

# 2 Kenzo Flower EDP 30ml gift set
t = "Kenzo Flower by Kenzo Eau de Parfum 30ml Gift Set with 75ml Body Lotion"
GS("3274872497719", "Kenzo", t, "Kenzo Flower by Kenzo EDP 30ml Gift Set", "Women", "30", "41.49", "53.99", 5,
   [("Top", "Blackcurrant, Pink Pepper"), ("Heart", "Rose, Violet"), ("Base", "White Musk, Vanilla")],
   "Floral · Powdery · Musky", "The iconic poppy scent, paired with a matching body lotion.",
   f"{t} pairs the iconic Flower by Kenzo Eau de Parfum in the 30ml size with a 75ml body lotion. Blackcurrant and pink pepper open the scent, a powdery heart of rose and violet follows, and it settles on soft white musk and vanilla – a lovely gift.",
   ["Flower by Kenzo Eau de Parfum 30ml (spray)", "Flower by Kenzo Body Lotion 75ml"],
   ["A blackcurrant and pink pepper opening", "A powdery rose and violet heart", "A soft white musk and vanilla base", "Matching body lotion included"],
   "EAN 3274872497719 matched as Flower by Kenzo EDP 30ml + Body Lotion 75ml set on Galeria.de, Ideabellezza IT, Mass Perfumarias PT, Naima.it (same contents). Mabu IT calls it the '25 coffret (edition year from one source only, not stated). Pyramid agreed by The Perfume Shop + Notino UK (older Osmoz list ignored). Floral per TPS, floral powdery per Notino. Perfumer and launch year not agreed – left out. Women." + AW,
   "blackcurrant and pink pepper over rose, violet, musk and vanilla, with lotion.", ["Floral", "Powdery"], ["Floral", "Rose", "Vanilla"],
   name="Flower by Kenzo", **PC)

# 3 Kenzo Homme EDT Intense 60ml
t = "Kenzo Homme Eau de Toilette Intense 60ml"
F("3274872421547", "Kenzo", t, "Men", "60", "39.99", "51.99", 2,
  [("Top", "Pink Pepper, Calypsone"), ("Heart", "Fig Wood, Vetiver"), ("Base", "Sandalwood, Akigalawood")],
  "Woody · Aquatic · Spicy", "A deep, woody-marine take on the Kenzo Homme classic.",
  f"{t} reworks the 1991 Kenzo Homme as a more intense woody-marine scent by Quentin Bisch. Pink pepper and a marine calypsone note open it, fig wood and vetiver form the heart, and it settles on sandalwood and akigalawood.",
  ["A pink pepper and marine opening", "A fig wood and vetiver heart", "A smooth sandalwood and akigalawood base", "Handy 60ml size"],
  "EAN 3274872421547 matched as Homme EDT Intense 60ml on Jomashop, Amazon DE/UK, Allegro PL, Profumeria Lady. Pyramid agreed by The Perfume Shop, LVMH and Escentual (TPS-only lavender and Ambroxan left out). Perfumer Quentin Bisch (LVMH, Parfumdreams); launch year not confirmed. Woody per TPS, woody-marine per Parfumdreams. Men. Kenzo Homme EDT Intense 110ml already on the site (different size)." + AW,
  "pink pepper and marine notes over fig wood, vetiver and sandalwood.", ["Woody", "Aquatic"], ["Woody", "Aquatic", "Sandalwood"],
  name="Kenzo Homme Intense", **TC)

# 4 Lacoste L'Homme EDT 50ml
t = "Lacoste L'Homme Eau de Toilette 50ml"
F("3386460149341", "Lacoste", t, "Men", "50", "28.49", "38.99", 5,
  [("Top", "Rhubarb, Quince, Sweet Orange, Mandarin"), ("Heart", "Ginger, Black Pepper, Jasmine, Almond"), ("Base", "Vanilla, Cedarwood, Amber")],
  "Woody · Spicy · Fresh", "Fresh, spicy and smooth – a modern, refined scent for men.",
  f"{t} is a refined woody-spicy scent for men. Rhubarb, quince, sweet orange and mandarin give a crisp, fruity opening, a heart of ginger, black pepper, jasmine and almond adds warmth, and it settles on vanilla, cedarwood and amber.",
  ["A crisp rhubarb, quince and citrus opening", "A warm ginger, black pepper and almond heart", "A smooth vanilla, cedar and amber base", "Compact 50ml size"],
  "EAN 3386460149341 matched as L'Homme EDT 50ml on Jomashop, Proshop NL, Morele, Loovra, Flaconi. Pyramid agreed by Lookfantastic + Notino UK (lacoste.com broadly agrees); base akigalawood (Lookfantastic) / musk (Notino) left out. Woody spicy per lacoste.com, Lookfantastic, Notino. Men. Interparfums (3386460) packaging – not confirmed it is identical to the earlier Coty version. Perfumer/year not confirmed. L'Homme EDT 100ml already on the site (UNLISTED, different size)." + AW,
  "rhubarb, quince and citrus over ginger, black pepper, vanilla and cedar.", ["Spicy", "Woody"], ["Spicy", "Woody", "Citrus"],
  name="Lacoste L'Homme", **TC)

# 5 Lacoste Original Parfum 100ml
t = "Lacoste Original Parfum 100ml"
F("3386460165969", "Lacoste", t, "Men", "100", "42.49", "56.99", 5,
  [("Top", "Bergamot, Cardamom, Ginger"), ("Heart", "Lavender, Incense, Violet"), ("Base", "Patchouli, Tonka Bean, Woody Amber")],
  "Fougère · Woody · Spicy", "The richest, most intense take on Lacoste Original.",
  f"{t} is the 2025 Parfum version of Lacoste Original – deeper and more intense than the Eau de Parfum. Bergamot, cardamom and ginger open it, lavender, incense and violet form an elegant heart, and it settles on patchouli, tonka bean and a warm woody amber.",
  ["A bright bergamot, cardamom and ginger opening", "An elegant lavender and incense heart", "A warm patchouli, tonka and amber base", "Rich Parfum concentration"],
  "EAN 3386460165969 matched as Original Parfum 100ml on Olfastory (60ml = 3386460165976), Perfumesclub UK, eBay. This is the PARFUM, not the Eau de Parfum: Lacoste Original EDP 100ml (3386460149969) is already on the site (UNLISTED) – different product. Pyramid agreed by The Perfume Shop, Lookfantastic, Interparfums (violet not on Interparfums). 'Amberxtreme' shown as woody amber. Fougère per Olfastory/Lookfantastic. 2025 (TPS, Olfastory); perfumer not confirmed. Men." + AW,
  "bergamot, cardamom and ginger over lavender, incense, patchouli and tonka.", ["Fougere", "Woody", "Spicy"], ["Lavender", "Spicy", "Woody"],
  name="Lacoste Original Parfum", **PA)

# 6 Lalique de Lalique EDP 100ml
t = "Lalique de Lalique Eau de Parfum 100ml"
F("3454960014664", "Lalique", t, "Women", "100", "30.99", "40.99", 5,
  [("Top", "Jasmine, Orris, Rose, Clove Flower"), ("Heart", "Pear, Blackberry, Blackcurrant Leaves"), ("Base", "Sandalwood, Vanilla, White Musk")],
  "Floral · Fruity · Woody", "Lalique's signature floral – elegant, fruity and softly warm.",
  f"{t} is Lalique's signature women's fragrance, launched in 1992. Jasmine, orris, rose and clove flower open in a rich floral bouquet, juicy pear, blackberry and blackcurrant leaves give a fruity heart, and it settles on sandalwood, vanilla and white musk.",
  ["A rich jasmine, orris and rose opening", "A juicy pear and blackberry heart", "A soft sandalwood, vanilla and musk base", "Lalique's signature scent in the 100ml size"],
  "Supplier name 'Lalique Lalique Eau de Parfum' = Lalique de Lalique EDP (Lalique ref B12201). EAN 3454960014664 matched on La Belle Perfumes and Jomashop feed (Beyondstyle); name/size confirmed by uk.lalique.com and Notino UK. Pyramid agreed by Lalique UK + Notino UK. 1992 (Lalique, Notino, La Belle). Floral per Lalique; oriental floral per Notino. Perfumer not agreed – left out. Women." + AW,
  "jasmine, orris and rose over pear, blackberry, sandalwood and vanilla.", ["Floral", "Fruity"], ["Floral", "Fruity", "Jasmine"],
  name="Lalique de Lalique", **PC)

# 7 Louis Cardin Adore (needs-review: gender)
t = "Louis Cardin Adore Eau de Parfum 100ml"
F("6299800203771", LC, t, "Women", "100", "21.49", "28.99", 2,
  [("Top", "Bergamot, Grapefruit, Pepper"), ("Heart", "Lavender, Geranium"), ("Base", "Ambroxan, Cedarwood")],
  "Fresh · Aromatic · Spicy", "A bright, peppery fresh scent with a clean woody finish.",
  f"{t} is a fresh, aromatic Eau de Parfum. Bergamot, grapefruit and pepper give a bright, zesty opening, lavender and geranium form an aromatic heart, and it settles on clean ambroxan and cedarwood.",
  ["A zesty bergamot, grapefruit and pepper opening", "An aromatic lavender and geranium heart", "A clean ambroxan and cedar base", "Great value 100ml bottle"],
  "NEEDS REVIEW (gender): supplier Women kept; Superdrug ('for Her'), TJ Hughes, Cosmetify and louiscardin.com's 'Fragrance For Her' list it for women, but the official product page's gender field says Men and the notes read like a men's fresh-spicy fougère – please check the box. EAN 6299800203771 matched on Superdrug marketplace (Adore for Her 100ml EDP). Pyramid: louiscardin.com vs TJ Hughes/ScentVerdict (these two copy each other); heart patchouli / pink pepper and base vetiver disputed – left out. 2018 per ScentVerdict/Fragrantica title only." + LCN + AW,
  "bergamot, grapefruit and pepper over lavender, ambroxan and cedar.", ["Aromatic", "Fresh"], ["Fresh", "Citrus", "Spicy"],
  name="Louis Cardin Adore", status="needs-review", **PC)

# 8 Louis Cardin Al Abak
t = "Louis Cardin Al Abak Eau de Parfum 100ml"
F("6299800204389", LC, t, "Unisex", "100", "31.99", "41.99", 3,
  [("Top", "Bergamot, Rhubarb, Lychee"), ("Heart", "Peony, Rose"), ("Base", "Cashmeran, Cedarwood, Musk")],
  "Floral · Fruity · Musky", "A juicy, fruity floral with a soft, musky-woody finish.",
  f"{t} is a fruity floral Eau de Parfum for everyone, launched in 2024. Bergamot, rhubarb and lychee give a juicy opening, peony and rose bloom at the heart, and it settles on soft cashmeran, cedarwood and musk.",
  ["A juicy bergamot, rhubarb and lychee opening", "A peony and rose heart", "A soft cashmeran, cedar and musk base", "Made to be worn by everyone"],
  "EAN 6299800204389 matched on Superdrug marketplace (Al Abak 100ml EDP, unisex). Pyramid agreed by louiscardin.com, Fragrantica, Parfumo, TJ Hughes (probably all from the brand's data). Floral fruity per Fragrantica + TJ Hughes; Superdrug/Cosmetify marketing copy (oriental, amber) contradicts the notes and was ignored. Unisex (Fragrantica, Parfumo, Superdrug); Cosmetify men's. 2024 per Fragrantica." + LCN + AW,
  "bergamot, rhubarb and lychee over peony, rose and musk.", ["Floral", "Fruity", "Musky"], ["Floral", "Fruity", "Rose"],
  name="Louis Cardin Al Abak", **PC)

# 9 Louis Cardin Al Abir
t = "Louis Cardin Al Abir Eau de Parfum 100ml"
F("6299800204396", LC, t, "Unisex", "100", "31.99", "43.99", 3,
  [("Top", "Lemon, Cardamom"), ("Heart", "Orris, Lavender, Clary Sage"), ("Base", "Patchouli, Tonka Bean, Vetiver")],
  "Aromatic · Spicy · Woody", "Zesty lemon and cardamom over an elegant lavender and orris heart.",
  f"{t} is an aromatic Eau de Parfum for everyone. Lemon and cardamom open it with a fresh, spicy lift, orris, lavender and clary sage form an elegant heart, and it settles on patchouli, tonka bean and vetiver.",
  ["A zesty lemon and cardamom opening", "An elegant orris, lavender and clary sage heart", "A warm patchouli, tonka and vetiver base", "Made to be worn by everyone"],
  "EAN 6299800204396 matched on Superdrug marketplace (Al Abir 100ml EDP, unisex). Pyramid agreed by louiscardin.com + Parfumo (fraganty.ai also). TJ Hughes gives a different list (citrus, cardamom / rose, jasmine / amber, patchouli, vanilla, musk) and Superdrug copy mentions oud – both ignored. Aromatic family from the agreed notes (Fragrantica accords could not be loaded). Unisex (Superdrug, TJ Hughes, Parfumo); Cosmetify men's. 2024." + LCN + AW,
  "lemon and cardamom over orris, lavender, patchouli and tonka bean.", ["Aromatic", "Spicy"], ["Lavender", "Spicy", "Citrus"],
  name="Louis Cardin Al Abir", **PC)

# 10 Louis Cardin Al Arij
t = "Louis Cardin Al Arij Eau de Parfum 100ml"
F("6299800204372", LC, t, "Unisex", "100", "31.99", "40.99", 3,
  [("Top", "Cinnamon, Orange"), ("Heart", "Jasmine, Apple, Sugar"), ("Base", "Tonka Bean, Cashmeran, Vanilla")],
  "Gourmand · Spicy · Sweet", "A sweet, spicy gourmand of cinnamon, apple and vanilla.",
  f"{t} is a sweet gourmand Eau de Parfum for everyone. Warm cinnamon and orange open it, a heart of jasmine, apple and sugar adds a delicious sweetness, and it settles on creamy tonka bean, cashmeran and vanilla.",
  ["A warm cinnamon and orange opening", "A sweet jasmine, apple and sugar heart", "A creamy tonka, cashmeran and vanilla base", "Made to be worn by everyone"],
  "EAN 6299800204372 matched on Superdrug marketplace (Al Arij 100ml EDP, unisex). Pyramid agreed by louiscardin.com + TJ Hughes (fraganty.ai also). Gourmand per TJ Hughes. Unisex (Superdrug, TJ Hughes, Fragrantica title). 2024. Fragrantica page could not be loaded." + LCN + AW,
  "cinnamon and orange over jasmine, apple, tonka bean and vanilla.", ["Gourmand", "Spicy"], ["Vanilla", "Spicy", "Fruity"],
  name="Louis Cardin Al Arij", **PC)

write_outputs()
