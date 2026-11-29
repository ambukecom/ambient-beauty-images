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

BU, CK = "Burberry", "Calvin Klein"

# 1 Brit for Her EDP 50ml
t = "Burberry Brit for Her Eau de Parfum 50ml"
F("3614226905062", BU, t, "Women", "50", "29.99", "37.99", 5,
  [("Top", "Lime, Frosted Pear, Almond"), ("Heart", "White Peony, Sugared Almond"), ("Base", "Vanilla, Amber, Mahogany, Tonka Bean")],
  "Sweet Floral · Gourmand", "Sweet, modern and unmistakably British.",
  f"{t} is the original Brit fragrance for women. Zesty lime, icy frosted pear and almond open fresh and bright, a heart of white peony and sugared almond adds soft, sweet femininity, and it settles onto a warm base of vanilla, amber, mahogany and tonka bean.",
  ["A fresh lime and frosted pear opening", "A soft white peony and sugared almond heart", "A warm vanilla, amber and tonka base", "A Burberry classic, first launched in 2003"],
  "Supplier name 'Brit Woman' = Brit for Her EDP. EAN 3614226905062 matched on Jomashop, Bezali and fresh-store.eu (Brit EDP 50ml, women); 50ml EDP also on LookFantastic. Pyramid agreed by LookFantastic, MightyApe, ScentAdvice, NST (lime/green lemon shown as Lime). No agreed formal family – described as sweet floral. 2003 per Parfumo, ScentAdvice, NST. Women." + AW,
  "lime and frosted pear over peony, almond and vanilla.", ["Floral", "Gourmand"], ["Floral", "Vanilla", "Fruity"],
  name="Burberry Brit for Her", **PC)

# 2 Hero mini set (needs-review)
t = "Burberry Hero Mini Gift Set 4 x 10ml EDT, EDP, Parfum & Parfum Intense"
GS("3616307081108", BU, t, "Burberry Hero Mini Gift Set 4 x 10ml", "Men", "10", "52.99", "66.99", 2, [],
   "Woody Aromatic", "Four ways to wear Hero.",
   f"{t} brings together four travel-size versions of Burberry Hero for men, so he can discover the whole woody aromatic Hero family – from the fresh Eau de Toilette to the deeper Eau de Parfum, Parfum and Parfum Intense.",
   ["Burberry Hero Eau de Toilette 10ml", "Burberry Hero Eau de Parfum 10ml", "Burberry Hero Parfum 10ml", "Burberry Hero Parfum Intense 10ml"],
   ["Four Hero fragrances in one set", "Woody aromatic character across the line", "Handy 10ml minis for travel or the gym bag", "A ready-made gift for him"],
   "needs-review: EAN 3616307081108 matched on Jomashop ('Hero Gift Set' men's mini set) + VisionScents ('Hero Mini Set'), but neither lists contents; 4 x 10ml EDT/EDP/Parfum/Parfum Intense confirmed by FragranceNet (no EAN) + supplier name only – please check the box. Woody aromatic per FragranceNet + VisionScents. No pyramid (4 scents). Men." + AW,
   "four 10ml Hero minis: EDT, EDP, Parfum and Parfum Intense.", ["Woody", "Aromatic"], ["Woody", "Spicy"],
   name="Burberry Hero", status="needs-review")

# 3 Mr. Burberry EDP 50ml
t = "Burberry Mr. Burberry Eau de Parfum 50ml"
F("3616301838227", BU, t, "Men", "50", "37.49", "49.99", 5,
  [("Top", "Tarragon, Cinnamon"), ("Heart", "Patchouli"), ("Base", "Amber, Vetiver")],
  "Woody · Spicy", "Classic tailoring, warmed with spice.",
  f"{t} is the deeper, warmer take on Burberry's modern men's signature, created by Francis Kurkdjian. Aromatic tarragon and warm cinnamon open with character, earthy patchouli forms the heart, and it settles onto a smooth base of amber and vetiver.",
  ["An aromatic tarragon and cinnamon opening", "An earthy patchouli heart", "A smooth amber and vetiver base", "Created by Francis Kurkdjian"],
  "EAN 3616301838227 matched on Blowglam (Mr Burberry EDP 50ml) + eBay (Mr. Burberry EDP 1.7oz, men); upcitemdb snippet agrees. Pyramid identical on Parfumo + Escentual. Perfumer Kurkdjian per both; 2017 per Parfumo + ScentVerdict. Family: Escentual woody, Parfumo spicy-fresh/woody. Men." + AW,
  "tarragon and cinnamon over patchouli, amber and vetiver.", ["Woody", "Spicy"], ["Woody", "Spicy"],
  name="Mr. Burberry Eau de Parfum", **PC)

# 4 My Burberry Blush EDP 50ml
t = "Burberry My Burberry Blush Eau de Parfum 50ml"
F("3614229829037", BU, t, "Women", "50", "46.99", "63.99", 5,
  [("Top", "Pomegranate, Lemon"), ("Heart", "Rose Petals, Apple"), ("Base", "Jasmine, Wisteria")],
  "Fruity Floral", "A rosy, playful bloom in a trench-coat bottle.",
  f"{t} is a bright fruity floral fragrance for women by Francis Kurkdjian. Juicy pomegranate and zesty lemon open sparkling and fresh, a heart of rose petals and crisp apple adds a playful blush, and it settles onto a soft, airy base of jasmine and wisteria.",
  ["A sparkling pomegranate and lemon opening", "A fresh rose and crisp apple heart", "A soft jasmine and wisteria base", "Created by Francis Kurkdjian"],
  "EAN 3614229829037 matched on Walmart (title/specs only – its feature text is inconsistent) + Modesens (My Burberry Blush EDP 1.7oz). 50ml EDP on Sephora UK. Pyramid agreed by Sephora UK, MightyApe, NST (geranium on fewer sources – left out). Fruity floral per Sephora UK + MightyApe; Kurkdjian per MightyApe + NST. Women." + AW,
  "pomegranate and lemon over rose, apple and jasmine.", ["Fruity", "Floral"], ["Fruity", "Rose", "Jasmine"],
  name="My Burberry Blush", **PC)

# 5 Touch for Women EDP 50ml
t = "Burberry Touch for Women Eau de Parfum 50ml"
F("3614227748606", BU, t, "Women", "50", "30.99", "39.99", 5,
  [("Top", "Orange, Blackcurrant, Dewberry"), ("Heart", "Jasmine, Madonna Lily, Peach, Raspberry, Tuberose"), ("Base", "Cedarwood, Oakmoss, Vanilla")],
  "Fruity Floral", "Soft, warm and quietly elegant.",
  f"{t} is a gentle fruity floral fragrance for women. California orange, blackcurrant and dewberry open fresh and juicy, a heart of jasmine, Madonna lily, peach, raspberry and tuberose blooms soft and sweet, and it settles onto a warm base of cedarwood, oakmoss and vanilla.",
  ["A juicy orange, blackcurrant and dewberry opening", "A soft jasmine, lily and peach heart", "A warm cedarwood, oakmoss and vanilla base", "A Burberry favourite since 2000"],
  "EAN 3614227748606 matched on Perfume Hub UK (Touch For Women EDP 50ml) + Best Brands Perfume + BeautyAllnMore. Pyramid agreed by Boots, The Perfume Shop, LookFantastic, Parfumo, ScentAdvice (pink pepper vs rose on top disputed – left out). Fruity floral per Parfumo, TPS, LookFantastic. 2000 per Parfumo + ScentAdvice. Women." + AW,
  "orange and blackcurrant over jasmine, peach and vanilla.", ["Fruity", "Floral"], ["Fruity", "Floral", "Jasmine"],
  name="Burberry Touch for Women", **PC)

# 6 CK Be EDT 100ml
t = "Calvin Klein CK Be Eau de Toilette 100ml"
F("0088300104406", CK, t, "Unisex", "100", "25.99", "34.99", 5,
  [("Top", "Bergamot, Mandarin, Mint, Juniper Berry"), ("Heart", "Peach, Magnolia, Spices"), ("Base", "Sandalwood, Opoponax, Tonka Bean")],
  "Fresh · Woody", "Just be – fresh, easy and for everyone.",
  f"{t} is the 1996 unisex classic by René Morgenthaler. Bergamot, mandarin, mint and juniper berry open cool and fresh, a heart of peach, magnolia and soft spices adds a gentle warmth, and it dries down to creamy sandalwood, opoponax and tonka bean.",
  ["A cool bergamot, mint and juniper opening", "A soft peach, magnolia and spice heart", "A creamy sandalwood and tonka base", "A unisex icon since 1996"],
  "EAN 088300104406 matched on eBay + wholesale55 (CK Be EDT 100ml, unisex); alt EAN 088300604401 on upcitemdb. Pyramid agreed by Parfumo, ScentAdvice, wholesale55, The Fragrance Shop (magnolia on 2 sources; lavender/musk left out). Family: only 'woody' agreed (Parfumo fresh-woody). 1996 + Morgenthaler per Parfumo + ScentAdvice. Unisex." + AW,
  "bergamot and mint over peach, sandalwood and tonka.", ["Fresh", "Woody"], ["Fresh", "Citrus", "Sandalwood"],
  name="CK Be", **TC)

# 7 CK One Shock for Him EDT 100ml
t = "Calvin Klein CK One Shock for Him Eau de Toilette 100ml"
F("3607342401341", CK, t, "Men", "100", "23.99", "31.99", 2,
  [("Top", "Lavender, Clementine, Cucumber"), ("Heart", "Cardamom, Black Pepper, Basil"), ("Base", "Patchouli, Tobacco, Amber, White Musk")],
  "Oriental · Spicy", "Bold, spicy and made to stand out.",
  f"{t} is an intense, energetic fragrance for men. Lavender, clementine and cool cucumber open fresh, a heart of cardamom, black pepper and basil turns up the spice, and it settles onto a warm base of patchouli, tobacco, amber and white musk.",
  ["A fresh lavender, clementine and cucumber opening", "A spicy cardamom and black pepper heart", "A warm patchouli, tobacco and amber base", "Striking, bold bottle"],
  "Supplier 'CK One Shock' = CK One Shock for Him (title says for Him; a for Her exists). EAN 3607342401341 matched on buycott + CF Direct (for Him EDT 100ml); Notino EDT. Pyramid agreed by Osmoz, Parfumo, CF Direct, Notino. Oriental per Osmoz, Notino, CF Direct. 2011 per Osmoz, Parfumo, NST. Perfumer unconfirmed. Men." + AW,
  "lavender and clementine over cardamom, tobacco and amber.", ["Oriental", "Spicy"], ["Spicy", "Lavender", "Oriental"],
  name="CK One Shock for Him", **TC)

# 8 Eternity Flame for Women EDP 50ml
t = "Calvin Klein Eternity Flame for Women Eau de Parfum 50ml"
F("3614225671371", CK, t, "Women", "50", "24.99", "31.99", 5,
  [("Top", "Mandarin"), ("Heart", "Sweet Pea"), ("Base", "Labdanum")],
  "Floral Oriental", "A warm, glowing take on a timeless love story.",
  f"{t} is a warm floral oriental twist on the Eternity story. Juicy mandarin opens bright and sparkling, delicate sweet pea brings a soft floral heart, and it settles onto the rich, glowing warmth of labdanum.",
  ["A bright mandarin opening", "A delicate sweet pea heart", "A rich, warm labdanum base", "Part of the iconic Eternity family"],
  "EAN 3614225671371 matched on CF Direct, eBay and thearocher (Eternity Flame for Women EDP 50ml); 50ml EDP on Lookfantastic. Pyramid agreed by Parfumo, Scento, Lookfantastic, Notino (tangerine = mandarin). Floral oriental per Lookfantastic, CF Direct, Notino. Launch year disputed (2018/2019) – left out. Title says for Women (men's Flame exists). Women." + AW,
  "mandarin over sweet pea and warm labdanum.", ["Floral", "Oriental"], ["Floral", "Citrus", "Oriental"],
  name="Eternity Flame for Women", **PC)

# 9 Obsession for Men EDT 75ml
t = "Calvin Klein Obsession for Men Eau de Toilette 75ml"
F("0088300606504", CK, t, "Men", "75", "22.99", "30.99", 5,
  [("Top", "Mandarin, Bergamot, Grapefruit, Lime"), ("Heart", "Jasmine, Carnation, Rosewood, Myrrh, Nutmeg"), ("Base", "Amber, Vanilla, Patchouli, Vetiver, Sandalwood")],
  "Oriental · Woody", "The original seductive classic for men.",
  f"{t} is the iconic 1986 oriental woody fragrance by Bob Slattery. Mandarin, bergamot, grapefruit and lime open bright and zesty, a heart of jasmine, carnation, rosewood, myrrh and nutmeg adds spicy depth, with aromatic lavender and coriander running through, and it settles onto warm amber, vanilla, patchouli, vetiver and sandalwood.",
  ["A zesty citrus opening", "A spicy floral heart with myrrh and nutmeg", "A warm amber, vanilla and sandalwood base", "A men's classic since 1986"],
  "EAN 0088300606504 matched on eBay (Obsession EDT 2.5oz, men) + Qudo Beauty (Obsession For Men EDT 75ml); well.co.uk 75ml EDT. Sources split notes across tiers: shown only tiers agreed by Osmoz + ScentAdvice/fragplace/Escentual; lavender & coriander agreed but tier disputed – mentioned in intro, not pyramid. Parfumo page corrupt – not used. Oriental woody per Osmoz, Escentual, well. 1986 + Slattery per 3 sources. Men." + AW,
  "citrus over jasmine, spice, amber and vanilla.", ["Oriental", "Woody"], ["Oriental", "Spicy", "Vanilla"],
  name="Calvin Klein Obsession for Men", **TC)

# 10 Sheer Beauty EDT 100ml
t = "Calvin Klein Sheer Beauty Eau de Toilette 100ml"
F("3607342306134", CK, t, "Women", "100", "33.49", "42.99", 5,
  [("Top", "Red Berries, Bergamot, Peach Bellini"), ("Heart", "Pink Lily, Peony, Jasmine"), ("Base", "Sandalwood, Musk, Vanilla Blossom")],
  "Fruity Floral", "Light, luminous and effortlessly pretty.",
  f"{t} is a fresh fruity floral fragrance for women. Red berries, bergamot and a sparkling peach bellini accord open light and juicy, a heart of pink lily, peony and jasmine blooms soft and feminine, and it settles onto sandalwood, musk and vanilla blossom.",
  ["A juicy red berry and peach bellini opening", "A soft pink lily, peony and jasmine heart", "A creamy sandalwood, musk and vanilla base", "A sheer, everyday take on CK Beauty"],
  "EAN 3607342306134 matched on Superdrug + eBay UK (Sheer Beauty EDT 100ml, women). Pyramid agreed by Parfumo, Osmoz, Superdrug, NST. Fruity floral per Superdrug, NST, Parfumo accords. 2012 per Parfumo, Osmoz, NST. Perfumer disputed – left out. Not Sheer Beauty Essence. Women." + AW,
  "red berries and peach over lily, peony and sandalwood.", ["Fruity", "Floral"], ["Fruity", "Floral", "Sandalwood"],
  name="Calvin Klein Sheer Beauty", **TC)

write_outputs()
