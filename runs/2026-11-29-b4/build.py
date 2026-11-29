import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
TC = dict(conc="Eau De Toilette", concl="Eau de Toilette")
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
FW, FA, GO, HB = "Fragrance World", "French Avenue", "Gulf Orchid", "Hugo Boss"

# 1 Olfactory Music Fest
t = "Fragrance World Olfactory Music Fest Eau de Parfum 100ml"
F("6290360376042", FW, t, "Men", "100", "19.99", "26.99", 5,
  [("Top", "Pink Pepper, Lemon, Neroli"), ("Heart", "Rum, Vetiver, Sage"), ("Base", "Tobacco, Vanilla, Styrax, Musk")],
  "Spicy · Boozy · Woody", "A smoky late-night jazz bar in a bottle.",
  f"{t} is a warm, spicy scent from Fragrance World. Pink pepper and lemon open bright, a heart of rum, vetiver and sage gives it a boozy, smoky depth, and tobacco, vanilla and styrax settle into a rich, sweet trail.",
  ["A sparkling pink pepper and lemon opening", "A boozy rum and vetiver heart", "A warm tobacco and vanilla finish", "Generous 100ml bottle"],
  "EAN 6290360376042 matched on TripleTraders (EDP 100ml); FilledWithBarakah, ScentVerdict, That Something agree on EDP 100ml and pyramid (Almanaar UK lists different notes – ignored). 2022 per ScentVerdict + That Something. Men (TripleTraders also files under unisex)." + AW,
  "pink pepper and rum over tobacco and vanilla.", ["Spicy", "Woody"], ["Spicy", "Vanilla", "Woody", "Citrus"],
  name="Olfactory Music Fest", **PC)

# 2 Whiskey Intense
t = "Fragrance World Whiskey Intense Eau de Parfum 100ml"
F("6290360378435", FW, t, "Unisex", "100", "22.49", "29.99", 5,
  [("Top", "Bourbon Whiskey, Orange Blossom"), ("Heart", "Aldehydes, Incense, Pepper"), ("Base", "Brown Sugar, Leather, Woods")],
  "Spicy · Boozy · Leathery", "Smooth, smoky and a little bit daring.",
  f"{t} pours a measure of bourbon whiskey over orange blossom, then turns smoky with incense and pepper. Brown sugar, leather and woods give it a warm, sweet and long-lasting finish that works for anyone.",
  ["A bold bourbon whiskey opening", "Smoky incense and pepper at its heart", "Brown sugar, leather and woods to finish", "Generous 100ml bottle"],
  "NEEDS REVIEW: supplier EAN 6290360378435 not found on any page (no conflicting EAN either). EDP 100ml + pyramid agreed by FilledWithBarakah, Al Hussein Perfumes, Ferwer, ArabicParfums. Unisex (Ferwer, Al Hussein, ArabicParfums). Please check the box barcode." + AW,
  "bourbon whiskey and incense over brown sugar and leather.", ["Spicy", "Oriental"], ["Spicy", "Woody", "Oriental"],
  name="Whiskey Intense", status="needs-review", **PC)

# 3 Pierce
t = "French Avenue An Equestrian Series Pierce Eau de Parfum 100ml"
F("6290360378145", FA, t, "Men", "100", "33.99", "44.99", 5,
  [("Top", "Neroli, Bergamot, Grapefruit"), ("Heart", "Geranium, Elemi, Clary Sage"), ("Base", "Vetiver, Ambergris, Cashmere Wood")],
  "Aromatic · Citrus · Woody", "Crisp, polished and confident.",
  f"{t} is part of French Avenue's Equestrian Series. Neroli, bergamot and grapefruit give a fresh, sparkling start, geranium, elemi and clary sage bring an aromatic heart, and vetiver, ambergris and cashmere wood leave a clean, woody trail.",
  ["A fresh neroli and grapefruit opening", "An aromatic geranium and clary sage heart", "A clean vetiver and cashmere wood finish", "Generous 100ml bottle"],
  "EAN 6290360378145 matched on TripleTraders (EDP 100ml, French Avenue/Fragrance World); Parfumo, Nahdi (EDP 100ml), TRB Cosmetics agree on pyramid (Parfumo omits clary sage). Men." + AW,
  "neroli and grapefruit over vetiver and cashmere wood.", ["Aromatic", "Woody"], ["Citrus", "Woody", "Fresh"],
  name="Pierce", **PC)
P[-1]["seo"] = ("French Avenue Equestrian Series Pierce Eau de Parfum 100ml", P[-1]["seo"][1])

# 4 Elysia Lychee Fizz
t = "French Avenue Elysia Lychee Fizz Eau de Parfum 100ml"
F("6290360379142", FA, t, "Women", "100", "22.99", "30.99", 5,
  [("Top", "Lychee, Lemon, Blackcurrant, Red Apple"), ("Heart", "Violet, Damask Rose, Jasmine Sambac"), ("Base", "Amber, Cedar, Sandalwood, Musk, Vanilla")],
  "Fruity · Floral", "Sparkling, juicy and full of fun.",
  f"{t} fizzes open with lychee, lemon, blackcurrant and red apple. Candied violet, damask rose and jasmine sambac bloom at its heart, and amber, cedar, sandalwood, musk and vanilla give it a soft, sweet finish.",
  ["A fizzy lychee and blackcurrant opening", "A pretty violet and rose heart", "A soft vanilla and sandalwood finish", "Generous 100ml bottle"],
  "NEEDS REVIEW: supplier EAN 6290360379142 not found on any page; every source sells it as Fragrance World (or just 'Elysia'), none as French Avenue – listed under supplier brand French Avenue, please check the box; a 50ml version also exists, so check the size. EDP 100ml + pyramid agreed by Just My Look, Fragrance Hub, Cosmetify, Fraganty. 2024 per ScentAdvice + Fraganty. Women." + AW,
  "lychee and blackcurrant over rose and vanilla.", ["Fruity", "Floral"], ["Fruity", "Floral", "Rose", "Vanilla"],
  name="Elysia Lychee Fizz", status="needs-review", **PC)

# 5 Obsidian
t = "French Avenue Obsidian Eau de Parfum 100ml"
F("6298042001879", FA, t, "Unisex", "100", "35.49", "45.99", 5,
  [("Top", "Grapefruit, Bergamot, Aldehydes"), ("Base", "Tonka Bean")],
  "Citrus · Warm", "Dark, glossy and intriguing.",
  f"{t} opens with a bright, airy burst of grapefruit, bergamot and aldehydes before settling into a warm, smooth tonka bean base – a polished scent for anyone.",
  ["A bright grapefruit and bergamot opening", "Airy aldehydes for lift", "A warm tonka bean finish", "Generous 100ml bottle"],
  "NEEDS REVIEW: EAN 6298042001879 page (Carrefour UAE) and Nahdi say Extrait de Parfum 100ml, Cosmetify + Fragrance Hub say EDP 100ml – listed as supplier's EDP, please check the box. Heart notes conflict (Parfumo/FilledWithBarakah/Cosmetify/Fragrance Hub: cognac, cinnamon, caramel; Carrefour/Nahdi: myrrh, jasmine, labdanum) so only the agreed top and base are shown. Unisex (Carrefour, Nahdi, Parfumo)." + AW,
  "grapefruit and bergamot over tonka bean.", ["Citrus", "Fresh"], ["Citrus", "Fresh"],
  name="Obsidian", status="needs-review", **PC)

# 6 Spectre
t = "French Avenue Spectre Eau de Parfum 80ml"
F("6290360372730", FA, t, "Men", "80", "31.99", "43.99", 5,
  [("Top", "Incense, Guaiac Wood, Saffron"), ("Heart", "Leather, Amberwood, Violet, Sugar Cane"), ("Base", "Smoke, Patchouli, Sandalwood, Woody Notes, Black Musk")],
  "Woody · Smoky · Leathery", "Smoky, dark and magnetic.",
  f"{t} is the original Spectre from French Avenue. Incense, guaiac wood and saffron open smoky and warm, leather, amberwood and violet with a touch of sugar cane form the heart, and smoke, patchouli, sandalwood and black musk leave a deep, lingering trail.",
  ["A smoky incense and saffron opening", "A leather and amberwood heart", "A deep sandalwood and black musk finish", "80ml bottle"],
  "NEEDS REVIEW: EAN 6290360372730 matched on Bjutip + tradefor7 as plain Spectre EDP 80ml (not Ghost 6290360372723 / Wraith 6290360375823). Pyramid only from Bjutip + Orioudh; ArabicParfums lists different notes (saffron, labdanum, birch tar, oud, benzoin) – please check. Men (Bjutip, Lyko; Orioudh says unisex)." + AW,
  "incense and leather over sandalwood and black musk.", ["Woody", "Leather"], ["Woody", "Spicy", "Sandalwood"],
  name="Spectre", status="needs-review", **PC)

# 7 Cherry Kokomo
t = "Gulf Orchid Cherry Kokomo Eau de Parfum 100ml"
F("6290362163275", GO, t, "Unisex", "100", "32.49", "42.99", 5,
  [("Top", "Cherry, Raspberry, Mandarin"), ("Heart", "Cherry, Rose, White Flowers, Marshmallow"), ("Base", "Musk, Vanilla, Amber")],
  "Fruity · Gourmand", "A cherry cocktail on a tropical beach.",
  f"{t} is part of Gulf Orchid's 2025 cocktail collection. Juicy cherry, raspberry and mandarin open the scent, a heart of cherry, rose, white flowers and marshmallow keeps it sweet and playful, and musk, vanilla and amber give it a soft, cosy finish.",
  ["A juicy cherry and raspberry opening", "A sweet rose and marshmallow heart", "A cosy vanilla and amber finish", "Generous 100ml bottle"],
  "EAN 6290362163275 matched on Drogerie Natura (EDP 100ml) + perfumy.pl (code 16290362163275); Just My Look UK agrees on EDP 100ml and pyramid (ScentVerdict has jasmine for white flowers). 2025 per Ferwer, ScentAdvice, ScentVerdict. Unisex (Just My Look, Ferwer, perfumy.pl; Drogerie Natura says women's)." + AW,
  "cherry and raspberry over vanilla and amber.", ["Fruity", "Gourmand"], ["Fruity", "Floral", "Rose", "Vanilla"],
  name="Cherry Kokomo", **PC)

# 8 Marshmallow
t = "Gulf Orchid Marshmallow Eau de Parfum 100ml"
F("6290362163350", GO, t, "Unisex", "100", "31.49", "42.99", 5,
  [("Top", "Strawberry, Raspberry, Lemon"), ("Heart", "Orange Blossom, Ambroxan, Whipped Cream"), ("Base", "Musk, Marshmallow, Vanilla")],
  "Gourmand · Fruity", "Soft, sweet and impossible to resist.",
  f"{t} opens with strawberry, raspberry and a squeeze of lemon. Orange blossom, ambroxan and whipped cream make a fluffy, glowing heart, and musk, marshmallow and vanilla wrap it in a cosy, sugary finish.",
  ["A juicy strawberry and raspberry opening", "A creamy orange blossom heart", "A sweet marshmallow and vanilla finish", "Generous 100ml bottle"],
  "Supplier name says 'Eau de Perfume' – listed as Eau de Parfum. EAN 6290362163350 matched on Bjutip (EDP 100ml, unisex, 2025) + Jomashop (EDP 3.4oz); pyramid agreed by Bjutip, Ferwer, Orient Fragance. Not the separate Pink Marshmallow. Unisex (Bjutip, Ferwer); Jomashop/eBay market it to women." + AW,
  "strawberry and whipped cream over marshmallow and vanilla.", ["Gourmand", "Fruity"], ["Vanilla", "Fruity", "Floral"],
  name="Marshmallow", **PC)

# 9 Hugo Intense
t = "Hugo Boss Hugo Intense Eau de Parfum 75ml"
F("3616304697371", HB, t, "Men", "75", "42.49", "54.99", 5,
  [("Top", "Red Grapefruit, Lime"), ("Heart", "Red Apple, Cinnamon, Red Thyme, Geranium"), ("Base", "Red Leather, Patchouli, Cedarwood")],
  "Fougère · Leathery · Fruity", "Bold, red-hot and unapologetic.",
  f"{t} is the 2023 leather-fougère take on HUGO, in its red flask with a red strap. Red grapefruit and lime open sharp and zesty, red apple, cinnamon, thyme and geranium give a spicy, fruity heart, and red leather, patchouli and cedarwood leave a confident, intense trail.",
  ["A zesty red grapefruit and lime opening", "A spicy red apple and cinnamon heart", "A bold leather and cedarwood finish", "Handy 75ml size"],
  "EAN 3616304697371 matched on Superdrug + The Perfume Shop (EDP 75ml); pyramid agreed by Superdrug + NST Perfume (The Perfume Shop's short pyramid places apple in the top). 2023 version (NST, Nov 2023). Men." + AW,
  "red grapefruit and red apple over leather and cedarwood.", ["Fougere", "Leather"], ["Fruity", "Spicy", "Citrus", "Woody"],
  name="Hugo Intense", **PC)

# 10 Hugo Jeans
t = "Hugo Boss Hugo Jeans Eau de Toilette 125ml"
F("3616304062490", HB, t, "Men", "125", "43.99", "57.99", 5,
  [("Top", "Grapefruit, Lime"), ("Heart", "Peppermint, Juniper Berries"), ("Base", "Sandalwood, Vetiver, Cedarwood")],
  "Aromatic · Fresh · Woody", "Fresh, easy and made for every day.",
  f"{t} is the 2023 revival of the HUGO Jeans scent. Grapefruit and lime give a zesty start, peppermint and juniper berries bring a cool aromatic lift, and sandalwood, vetiver and cedarwood finish it with a smooth woody base.",
  ["A zesty grapefruit and lime opening", "A cool peppermint and juniper heart", "A smooth sandalwood and cedarwood finish", "Large 125ml bottle"],
  "EAN 3616304062490 matched on Venera Fragrances (EDT 125ml) + Jomashop (4.2oz); pyramid agreed by GTR Magazine, Sephora UK, The Perfume Shop (125ml). Launched Jan 2023 (GTR, NST; Venera says 2022). Men." + AW,
  "grapefruit and peppermint over sandalwood and vetiver.", ["Fougere", "Aromatic"], ["Citrus", "Fresh", "Woody", "Sandalwood"],
  name="Hugo Jeans", **TC)

write_outputs()
