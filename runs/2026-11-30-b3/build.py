import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")
AW = " Awaiting photos."
JG = "Jenny Glow"
SG = " Jenny Glow is a fragrance house from Sterling Perfumes (UAE)."
FEED = " Rackhams/McGrocer notes copy Superdrug's marketplace feed, so they are not fully independent."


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


# 1 Pretty Little Notes (needs-review: two conflicting note sets)
t = "Jenny Glow Pretty Little Notes Eau de Parfum 100ml"
F("6294015183047", JG, t, "Women", "100", "29.49", "37.99", 5,
  [("Top", "Green Tea"), ("Heart", "Incense"), ("Base", "Tonka Bean")],
  "Fresh · Woody · Sweet", "Fresh green tea, smoky incense and a soft tonka glow.",
  f"{t} opens with fresh green tea, moves into a softly smoky heart of incense, and settles on a warm, sweet base of tonka bean – a calm, modern scent for every day.",
  ["A fresh green tea opening", "A softly smoky incense heart", "A warm, sweet tonka bean base", "Generous 100ml bottle"],
  "NEEDS REVIEW: two different note sets. Shown: Superdrug (EAN page) + Rackhams + McGrocer + Perfume Click UK – green tea / incense / tonka bean (Superdrug lists tonka as a 'middle' note; Rackhams base)." + FEED + " ScentVerdict + Perfume.com give bergamot, mandarin / jasmine, rose / cedar, musk – no overlap. EAN 6294015183047 matched on Superdrug (EDP 100ml; title misspelt 'Parfuml'). Woody per Rackhams; fresh per Cosmetify/ScentVerdict/Perfume.com. Supplier gender Women kept; Superdrug and Rackhams list it unisex, Perfume Click, ScentVerdict, Perfume.com, Cosmetify women's. Please check the box notes." + SG + AW,
  "green tea over incense and tonka bean.", ["Fresh", "Woody"], ["Fresh", "Woody"],
  name="Jenny Glow Pretty Little Notes", status="needs-review", **PC)

# 2 Reve (needs-review: pyramid not confirmed)
t = "Jenny Glow Reve Eau de Parfum 80ml"
F("6294015182675", JG, t, "Unisex", "80", "29.49", "38.99", 5, [],
  "Floral · Woody · Musky", "A soft rose-led scent with a warm, musky finish.",
  f"{t} is an Eau de Parfum for anyone, built around rose with a warm, musky dry-down – an easy, elegant fragrance for day or evening.",
  ["A rose-led floral character", "A warm, musky finish", "Eau de Parfum strength", "Made to be worn by everyone"],
  "NEEDS REVIEW: no pyramid agreed by 2 sources. Superdrug (EAN page): rose / agarwood / vanilla musk. ScentVerdict: bergamot, grapefruit / rose, jasmine / musk, amber, sandalwood. Only rose and musk are common (different tiers), so no pyramid shown. EAN 6294015182675 matched on Superdrug (EDP 80ml); ScentVerdict, Cosmetify agree on 80ml. Floral/woody/musky per Cosmetify; floral per ScentVerdict. Unisex (Superdrug, ScentVerdict); Cosmetify men's. Perfume Click page blocked. Please check the box notes." + SG + AW,
  "a rose-led Eau de Parfum with a warm, musky finish.", ["Floral", "Musky"], ["Rose", "Floral"],
  name="Jenny Glow Reve", status="needs-review", **PC)

# 3 Scenti Closet
t = "Jenny Glow Scenti Closet Eau de Parfum 100ml"
F("6294015183023", JG, t, "Women", "100", "29.49", "38.99", 5,
  [("Top", "Peony, Rose"), ("Heart", "Ginger"), ("Base", "Cedar")],
  "Floral · Woody · Spicy", "Soft peony and rose warmed with ginger and cedar.",
  f"{t} opens with a soft bouquet of peony and rose, gains a warm, spicy lift from ginger at its heart, and settles on a smooth base of cedar – a gentle floral-woody scent.",
  ["A soft peony and rose opening", "A warm ginger heart", "A smooth cedar base", "Generous 100ml bottle"],
  "EAN 6294015183023 matched on Superdrug (EDP 100ml). Pyramid agreed by Superdrug + ScentVerdict (Superdrug lists cedar last as a 'middle' note; ScentVerdict base). Perfume.com gives only accord groups (consistent families). Floral, woody, spicy per Cosmetify, Perfume.com, ScentVerdict. Women (ScentVerdict, Cosmetify); Superdrug and Perfume.com list it unisex. An 80ml also exists." + SG + AW,
  "peony and rose over ginger and cedar.", ["Floral", "Woody", "Spicy"], ["Floral", "Rose", "Spicy", "Woody"],
  name="Jenny Glow Scenti Closet", **PC)

# 4 Senteur (base only agreed)
t = "Jenny Glow Senteur Eau de Parfum 80ml"
F("6294015182682", JG, t, "Unisex", "80", "29.49", "39.99", 5,
  [("Base", "Musk, Cedarwood")],
  "Floral · Woody", "A soft floral scent on a clean musk and cedarwood base.",
  f"{t} is a soft floral Eau de Parfum for anyone, resting on a clean, smooth base of musk and cedarwood.",
  ["A soft floral character", "A clean musk and cedarwood base", "Eau de Parfum strength", "Made to be worn by everyone"],
  "Only the base (musk, cedarwood) is agreed: Superdrug (EAN page), ScentVerdict, Perfume.com. Top/heart disagree – Superdrug: sweet orange / blackcurrant, lily of the valley; ScentVerdict + Perfume.com: pear, bergamot, cardamom / iris, orange blossom, lily – so only the base tier is shown. EAN 6294015182682 matched on Superdrug (EDP 80ml); Cosmetify, Perfume.com (2.7oz) agree. Floral + woody per Cosmetify and Perfume.com; floral per ScentVerdict. Unisex (Superdrug, ScentVerdict); Perfume.com mainly women, Cosmetify men's." + SG + AW,
  "a soft floral on a musk and cedarwood base.", ["Floral", "Woody"], ["Floral", "Woody"],
  name="Jenny Glow Senteur", **PC)

# 5 Soleil
t = "Jenny Glow Soleil Eau de Parfum 80ml"
F("6294015182699", JG, t, "Unisex", "80", "29.49", "37.99", 5,
  [("Top", "Plum"), ("Heart", "Jasmine, Davana, Rose, Peony"), ("Base", "Amber, Patchouli")],
  "Fruity · Floral · Amber", "Juicy plum and a sunny bouquet on a warm amber base.",
  f"{t} opens with juicy plum, blooms into a sunny heart of jasmine, davana, rose and peony, and settles on a warm base of amber and patchouli – a fruity floral with a glowing finish.",
  ["A juicy plum opening", "A jasmine, davana, rose and peony heart", "A warm amber and patchouli base", "Made to be worn by everyone"],
  "EAN 6294015182699 matched on Superdrug (EDP 80ml). Pyramid agreed by Superdrug, Rackhams, McGrocer, FilledWithBarakah." + FEED + " Fruity/floral/amber per Rackhams copy + FilledWithBarakah (Rackhams specs: woody). Supplier gender Unisex kept (Superdrug unisex); Rackhams female, Cosmetify men's." + SG + AW,
  "plum over jasmine, rose, peony, amber and patchouli.", ["Fruity", "Floral", "Oriental"], ["Fruity", "Floral", "Jasmine", "Rose"],
  name="Jenny Glow Soleil", **PC)

# 6 Vogue Crystal Ball (needs-review)
t = "Jenny Glow Vogue Crystal Ball Eau de Parfum 100ml"
F("6294015193657", JG, t, "Women", "100", "17.99", "22.99", 5, [],
  "Crystal Ball collection", "A pretty everyday scent from the Crystal Ball collection.",
  f"{t} is part of Jenny Glow's Crystal Ball collection, presented in a generous 100ml Eau de Parfum spray – an easy, affordable fragrance for everyday wear.",
  ["Part of the Jenny Glow Crystal Ball collection", "Eau de Parfum strength", "Generous 100ml bottle", "Great value"],
  "NEEDS REVIEW: EAN 6294015193657 not confirmed on any readable page (a Brands For Less 'Jenny Glow Vogue EDP 100ml' result for the barcode could not be opened; Qogita lists 'Vogye Crystall Ball EDP 100ml', page not readable). Cosmetify lists Vogue Crystal Ball EDP 100ml, women's, families only (citrus, floral, fresh, musky) – single source, so no notes or families claimed. Please check the box for name and notes." + SG + AW,
  "Jenny Glow Crystal Ball collection, 100ml spray.", [], [], name="Jenny Glow Vogue Crystal Ball", status="needs-review", **PC)

# 7 Wild Orchid Pour Femme
t = "Jenny Glow Wild Orchid Pour Femme Eau de Parfum 80ml"
F("6294015153569", JG, t, "Women", "80", "21.99", "27.99", 5,
  [("Top", "Italian Bergamot, Mandarin, Rum Absolute, Honey"), ("Heart", "Jasmine, Turkish Rose, Orchid, Black Orchid"),
   ("Base", "Labdanum, Sandalwood, Peru Balsam, Myrrh, Suede")],
  "Floral · Amber · Sweet", "Dark orchids and rose wrapped in honeyed resins.",
  f"{t} opens with bergamot, mandarin, rum and honey, unfolds into an opulent heart of jasmine, Turkish rose and orchids, and settles on a rich base of labdanum, sandalwood, Peru balsam, myrrh and suede – a sensual, evening-ready floral.",
  ["A rich bergamot, rum and honey opening", "An opulent jasmine, rose and orchid heart", "A warm resin, sandalwood and suede base", "Perfect for evenings"],
  "EAN 6294015153569 matched on Superdrug (titled 'Wild Orchid Eau De Parfum 80ml', no 'Pour Femme'; Cosmetify uses 'Pour Femme'). Pyramid agreed by Superdrug, Rackhams, FilledWithBarakah (heart orchid = Cattleya leopoldii; FilledWithBarakah also lists Comoro vanilla, Superdrug truncated – left out). Floral/amber/sweet per Cosmetify, Rackhams copy, FilledWithBarakah. Women (Rackhams, Cosmetify); Superdrug lists it unisex. Not the separate Jenny Glow Orchid Noir." + SG + AW,
  "bergamot and honey over jasmine, rose, orchid and warm resins.", ["Floral", "Oriental"], ["Floral", "Jasmine", "Rose", "Sandalwood"],
  name="Jenny Glow Wild Orchid", **PC)

# 8 Yours Truly (needs-review: two conflicting note sets)
t = "Jenny Glow Yours Truly Eau de Parfum 80ml"
F("6294015183054", JG, t, "Women", "80", "29.49", "38.99", 5,
  [("Top", "Rose"), ("Heart", "Pink Pepper"), ("Base", "Patchouli")],
  "Floral · Spicy · Woody", "Romantic rose with a spark of pink pepper.",
  f"{t} opens with romantic rose, adds a spark of pink pepper at its heart, and settles on earthy patchouli – a floral scent with a spicy, modern edge.",
  ["A romantic rose opening", "A sparkling pink pepper heart", "An earthy patchouli base", "Easy to wear, day or night"],
  "NEEDS REVIEW: two different note sets. Shown: Superdrug (EAN page) + Rackhams – rose / pink pepper / patchouli." + FEED + " ScentVerdict + Perfume.com give bergamot, cassis / jasmine, orange blossom / musk, patchouli (only patchouli common). EAN 6294015183054 matched on Superdrug (EDP 80ml); Rackhams 80ml (Perfume.com lists 3.4oz). Floral per Rackhams, ScentVerdict, Perfume.com; spicy/earthy per Rackhams copy. Women (Rackhams, ScentVerdict, Perfume.com); Superdrug lists it unisex. Please check the box notes." + SG + AW,
  "rose and pink pepper over patchouli.", ["Floral", "Spicy", "Woody"], ["Rose", "Floral", "Spicy"],
  name="Jenny Glow Yours Truly", status="needs-review", **PC)

# 9 Joop! Jump
t = "Joop! Jump Eau de Toilette 100ml"
F("3414200640015", "Joop!", t, "Men", "100", "23.49", "30.99", 5,
  [("Top", "Grapefruit, Rosemary"), ("Heart", "Heliotrope, Coriander"), ("Base", "Musk, Tonka Bean, Vetiver")],
  "Aromatic · Fougère · Fresh", "A fresh, energetic aromatic for men who keep moving.",
  f"{t} is a fresh aromatic fougère created by Sophie Labbé and launched in 2005. Zesty grapefruit and rosemary open with energy, heliotrope and coriander bring a smooth, slightly spicy heart, and it settles on white musk, tonka bean and vetiver.",
  ["A zesty grapefruit and rosemary opening", "A smooth heliotrope and coriander heart", "A warm musk, tonka and vetiver base", "Great value 100ml bottle"],
  "EAN 3414200640015 matched as Jump EDT 100ml (3.4oz) on several eBay listings and a Jomashop search snippet (no brand/UK retailer page shows the EAN). Pyramid agreed by Parfumo, Osmoz, Notino UK (caraway/cumin/thyme in top and vodka in heart disputed – left out). 2005, Sophie Labbé (Osmoz, Parfumo). Aromatic fougère per Osmoz; fresh per Parfumo + Notino. Men. A 200ml is already on the site (different size)." + AW,
  "grapefruit and rosemary over heliotrope, musk and tonka bean.", ["Aromatic", "Fougere", "Fresh"], ["Citrus", "Fresh"],
  name="Joop! Jump", **TC)

# 10 Kenzo Flower by Kenzo La Récolte Parisienne set
t = "Kenzo Flower by Kenzo La Récolte Parisienne Eau de Parfum 75ml Gift Set with 10ml Eau de Parfum and 75ml Body Lotion"
GS("3274872483835", "Kenzo", t, "Kenzo La Récolte Parisienne EDP 75ml Gift Set", "Women", "75", "56.99", "77.99", 5,
   [("Top", "Mandarin, Pink Pepper"), ("Heart", "Dahlia, Damask Rose"), ("Base", "White Musk")],
   "Floral · Fresh · Spicy", "A Parisian harvest of dahlia and rose, with a travel spray and body lotion.",
   f"{t} brings together Flower by Kenzo La Récolte Parisienne in the 75ml size, a 10ml travel spray and a 75ml body lotion. Created in 2024 by Alberto Morillas and Dora Baghriche, it opens with bright mandarin and pink pepper, blooms into a heart of dahlia and Damask rose, and settles on soft white musk.",
   ["Flower by Kenzo La Récolte Parisienne Eau de Parfum 75ml (spray)", "Flower by Kenzo La Récolte Parisienne Eau de Parfum 10ml (travel spray)", "Body Lotion 75ml"],
   ["A bright mandarin and pink pepper opening", "A dahlia and Damask rose heart", "A soft white musk base", "Travel spray and body lotion included"],
   "EAN 3274872483835 matched on Superdrug marketplace (La Récolte Parisienne Gift Set: 75ml EDP, 10ml travel EDP, 75ml scented body lotion) and Época Cosméticos (same contents). Época calls the lotion 'Flower by Kenzo body lotion', so the lotion is listed without the flanker name. Pyramid: mandarin, dahlia, rose, white musk agreed by Dillard's, ScentVerdict, parfumu.ro; pink pepper Dillard's + ScentVerdict. Base vanilla (Dillard's, ScentVerdict) vs tonka (ScentVerdict, parfumu.ro) disputed – only white musk shown. 2024, Alberto Morillas & Dora Baghriche (Printemps, NST, ScentVerdict). Floral/fresh per Dillard's, Superdrug, parfumu.ro. Women." + AW,
   "mandarin and pink pepper over dahlia, rose and white musk, with lotion.", ["Floral", "Fresh", "Spicy"], ["Floral", "Rose", "Citrus", "Spicy"],
   name="La Récolte Parisienne", **PC)

write_outputs()
