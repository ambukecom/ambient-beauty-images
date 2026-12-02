import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Passion Scent
t = "Louis Cardin Passion Scent Eau de Parfum 100ml"
F("6299800201487", LC, t, "Women", "100", "25.49", "34.99", 3,
  [("Top", "Bergamot, Rhubarb"), ("Heart", "Jasmine, Coriander, Honeysuckle"), ("Base", "Cashmere Wood, Amber, Vanilla")],
  "Oriental · Floral · Woody", "Zesty bergamot and rhubarb over jasmine, warm amber and vanilla.",
  f"{t} is a warm oriental Eau de Parfum for women. Bergamot and rhubarb open it, a heart of jasmine, coriander and honeysuckle follows, and it settles on cashmere wood, amber and vanilla.",
  ["A zesty bergamot and rhubarb opening", "A jasmine and honeysuckle heart with a touch of coriander", "A warm cashmere wood, amber and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800201487 matched on Superdrug marketplace (100ml EDP, women). Pyramid agreed by louiscardin.com + Superdrug. Fragrantica / ScentVerdict / Perfume-Click list a different spicy set (rose, saffron, oud) and Rackhams a third – both ignored. Oriental (Superdrug, Rackhams, Fragrantica). Women (Fragrantica also files it unisex)." + LCN + AW,
  "bergamot and rhubarb over jasmine, amber and vanilla.", ["Oriental", "Floral", "Woody"], ["Oriental", "Jasmine", "Vanilla"],
  name="Louis Cardin Passion Scent", **PC)

# 2 Pearl Precious
t = "Louis Cardin Pearl Precious Eau de Parfum 100ml"
F("6299800202286", LC, t, "Women", "100", "31.99", "42.99", 3,
  [("Top", "Grapefruit, Mandarin"), ("Heart", "Magnolia, Rose"), ("Base", "Patchouli, Musk")],
  "Floral · Oriental · Citrus", "Sparkling grapefruit and mandarin over magnolia, rose and soft musk.",
  f"{t} is an elegant floral Eau de Parfum for women. Grapefruit and mandarin open it, a heart of magnolia and rose follows, and it settles on patchouli and musk.",
  ["A sparkling grapefruit and mandarin opening", "A graceful magnolia and rose heart", "A soft patchouli and musk base", "Generous 100ml bottle"],
  "EAN 6299800202286 matched on Superdrug and Welzo (SKU on louiscardin.ae). Pyramid agreed by louiscardin.com/.ae + Superdrug (Oasis heart matches). Brand copy also mentions tuberose/cacao/tonka and Welzo gives a generic pyramid – ignored. Floral oriental (Superdrug, Oasis). Women. Not Scenty Pearl." + LCN + AW,
  "grapefruit and mandarin over magnolia, rose and musk.", ["Floral", "Oriental", "Citrus"], ["Floral", "Rose", "Citrus"],
  name="Louis Cardin Pearl Precious", **PC)

# 3 Phantom
t = "Louis Cardin Phantom Eau de Parfum 100ml"
F("6299800204174", LC, t, "Men", "100", "26.99", "34.99", 3,
  [("Top", "Bergamot, Chili Pepper, Pepper"), ("Heart", "Amber, Incense, Labdanum"), ("Base", "Leather, Patchouli, Sandalwood")],
  "Oriental · Spicy · Leather", "Peppery bergamot over smoky incense, amber and leather.",
  f"{t} is a bold spicy oriental for men. Bergamot, chili pepper and pepper open it, a heart of amber, incense and labdanum follows, and it settles on leather, patchouli and sandalwood.",
  ["A peppery bergamot and chili opening", "A smoky incense, amber and labdanum heart", "A rich leather, patchouli and sandalwood base", "Generous 100ml bottle"],
  "EAN 6299800204174 matched on Superdrug (100ml EDP, men; Oasis SKU M6299800204174). Pyramid agreed by Superdrug + TJ Hughes + Rackhams + Oasis (near-identical copy, likely one source). Spicy oriental. Men. Not on louiscardin.com any more. Not Rabanne Phantom." + LCN + AW,
  "pepper and bergamot over incense, amber and leather.", ["Oriental", "Spicy", "Leather"], ["Spicy", "Oriental", "Sandalwood"],
  name="Louis Cardin Phantom", **PC)

# 4 Pink Sapphire
t = "Louis Cardin Pink Sapphire Eau de Parfum 100ml"
F("6309800205238", LC, t, "Women", "100", "29.49", "36.99", 2,
  [("Top", "Peach, Coconut, Sugar"), ("Heart", "Jasmine, Tiare, Heliotrope"), ("Base", "Sandalwood, Vanilla, Musk")],
  "Gourmand · Floral · Fruity", "Sweet peach and coconut over white flowers and creamy vanilla.",
  f"{t} is a sweet floral gourmand for women. Peach, coconut and a sugary accord open it, a heart of jasmine, tiare and heliotrope follows, and it settles on sandalwood, vanilla and musk.",
  ["A sweet peach, coconut and sugar opening", "A jasmine, tiare and heliotrope heart", "A creamy sandalwood, vanilla and musk base", "Generous 100ml bottle"],
  "EAN 6309800205238 matched on Superdrug (100ml EDP, women; 630 prefix confirmed). Pyramid agreed by louiscardin.com/.ae + ScentVerdict + Lalabix; TJ Hughes gives a generic pyramid – ignored. Gourmand (ScentVerdict), floral fruity (TJ Hughes). Women. Not Bvlgari Omnia Pink Sapphire or the LC body mist." + LCN + AW,
  "peach and coconut over jasmine, vanilla and musk.", ["Gourmand", "Floral", "Fruity"], ["Fruity", "Jasmine", "Vanilla"],
  name="Louis Cardin Pink Sapphire", **PC)

# 5 Queen
t = "Louis Cardin Queen Eau de Parfum 100ml"
F("6299800205393", LC, t, "Women", "100", "29.49", "39.99", 2,
  [("Top", "Whipped Cream, Apple"), ("Heart", "Caramel, Jasmine"), ("Base", "Vanilla, Musk")],
  "Gourmand · Fruity · Floral", "Whipped cream and apple over caramel, jasmine and vanilla.",
  f"{t} is a playful gourmand Eau de Parfum for women. Whipped cream and apple open it, a heart of caramel and jasmine follows, and it settles on vanilla and musk.",
  ["A creamy whipped cream and apple opening", "A caramel and jasmine heart", "A cosy vanilla and musk base", "Generous 100ml bottle"],
  "EAN 6299800205393 matched on Superdrug (100ml EDP, women, 2025). Pyramid agreed by louiscardin.com + TJ Hughes + ScentVerdict. Gourmand (ScentVerdict, TJ Hughes). Women." + LCN + AW,
  "whipped cream and apple over caramel, jasmine and vanilla.", ["Gourmand", "Fruity", "Floral"], ["Vanilla", "Fruity", "Jasmine"],
  name="Louis Cardin Queen", **PC)

# 6 Ray
t = "Louis Cardin Ray Eau de Parfum 100ml"
F("6299800200350", LC, t, "Men", "100", "25.49", "34.99", 3,
  [("Top", "Saffron, Honey, Apple, Tangerine"), ("Heart", "Rose, Geranium, Cedarwood, Guaiac Wood, Patchouli"), ("Base", "Vanilla, Sandalwood, Cashmere Wood, Agarwood, Amyris Wood")],
  "Oriental · Woody · Spicy", "Saffron and honey over rose and rich woods, with oud and vanilla.",
  f"{t} is a rich oriental-woody Eau de Parfum for men. Saffron, honey, apple and tangerine open it, a heart of rose, geranium and woods follows, and it settles on vanilla, sandalwood, cashmere wood and agarwood.",
  ["A warm saffron and honey opening", "A rose and geranium heart with cedar and guaiac wood", "A deep sandalwood, oud and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800200350 matched on Superdrug and Welzo (Oasis SKU M6299800200350). Pyramid agreed by Superdrug + Oasis + Rackhams (Glow Empire subset); toffee only on Oasis/Rackhams – left out. Oriental (Superdrug, Oasis, Rackhams), oriental-woody elsewhere. Men." + LCN + AW,
  "saffron and honey over rose, woods and vanilla.", ["Oriental", "Woody", "Spicy"], ["Oriental", "Woody", "Sandalwood"],
  name="Louis Cardin Ray", **PC)

# 7 Red Ruby
t = "Louis Cardin Red Ruby Eau de Parfum 100ml"
F("6309800205221", LC, t, "Women", "100", "29.49", "39.99", 2,
  [("Top", "Orange, Saffron"), ("Heart", "Jasmine, Ambergris"), ("Base", "Ambroxan, Dry Wood")],
  "Floral · Woody · Amber", "Orange and saffron over jasmine and glowing ambery woods.",
  f"{t} is a radiant woody floral Eau de Parfum for women. Orange and saffron open it, a heart of jasmine and ambergris follows, and it settles on ambroxan and dry woods.",
  ["A bright orange and saffron opening", "A jasmine and ambergris heart", "A glowing ambroxan and dry wood base", "Generous 100ml bottle"],
  "EAN 6309800205221 matched on Superdrug (Oasis SKU M6309800205221; 630 prefix consistent). Pyramid agreed by Oasis + Rackhams + ScentVerdict, Superdrug a shorter matching version. Woody floral (Oasis, Rackhams), amber-led (ScentVerdict). Women. Not Armaf Red Ruby." + LCN + AW,
  "orange and saffron over jasmine, ambroxan and dry woods.", ["Floral", "Woody", "Oriental"], ["Floral", "Jasmine", "Woody"],
  name="Louis Cardin Red Ruby", **PC)

# 8 Reem (needs-review)
t = "Louis Cardin Reem Eau de Parfum 100ml"
F("6299800202675", LC, t, "Women", "100", "25.49", "33.99", 3,
  [("Top", "Almond, Leather, Nutmeg"), ("Heart", "Orris, Fruity Notes, Aromatic Notes"), ("Base", "Agarwood, Vanilla, Musk")],
  "Oriental · Woody", "Almond and leather over orris, oud and soft vanilla.",
  f"{t} is a rich oriental-woody Eau de Parfum. Almond, leather and nutmeg open it, a heart of orris with fruity and aromatic notes follows, and it settles on agarwood, vanilla and musk.",
  ["A nutty almond, leather and nutmeg opening", "An orris heart with fruity and aromatic notes", "A deep agarwood, vanilla and musk base", "Generous 100ml bottle"],
  "NEEDS REVIEW (pyramid + gender): EAN 6299800202675 matched on Superdrug (Oasis SKU M6299800202675). Pyramid from TJ Hughes + Oasis + Rackhams (likely shared copy); Superdrug (EAN page) gives a different pyramid (sandalwood / musk / amber, cedar, oud) – please check. Oriental woody (all). Gender: supplier Women kept – Superdrug, TJ Hughes, Oasis, Rackhams, McGrocer sell it as unisex. Not Lattafa/Asdaaf Reem." + LCN + AW,
  "almond and leather over orris, oud and vanilla.", ["Oriental", "Woody"], ["Oriental", "Woody", "Vanilla"],
  name="Louis Cardin Reem", status="needs-review", **PC)

# 9 Rose Musk
t = "Louis Cardin Rose Musk Eau de Parfum 100ml"
F("6299800204785", LC, t, "Women", "100", "32.49", "43.99", 2,
  [("Top", "Orange, Black Currant, Lychee, Jackfruit"), ("Heart", "Rose, Iris, Orchid"), ("Base", "Musk, Tonka Bean")],
  "Floral · Fruity · Musky", "Juicy lychee and blackcurrant over rose, iris and soft musk.",
  f"{t} is a soft fruity floral Eau de Parfum for women. Orange, blackcurrant, lychee and jackfruit open it, a heart of rose, iris and orchid follows, and it settles on musk and tonka bean.",
  ["A juicy orange, blackcurrant and lychee opening", "A romantic rose, iris and orchid heart", "A soft musk and tonka bean base", "Generous 100ml bottle"],
  "EAN 6299800204785 matched on Superdrug (100ml EDP, women; no notes there). Pyramid agreed by TJ Hughes + ScentVerdict (aggregator – weaker source). Floral (TJ Hughes), fruity floral (ScentVerdict). Women. Not Montale Roses Musk." + LCN + AW,
  "lychee and blackcurrant over rose, iris and musk.", ["Floral", "Fruity", "Musky"], ["Rose", "Floral", "Fruity"],
  name="Louis Cardin Rose Musk", **PC)

# 10 Saba
t = "Louis Cardin Saba Eau de Parfum 100ml"
F("6299800205362", LC, t, "Women", "100", "31.99", "43.99", 2,
  [("Top", "Tangerine, Bergamot"), ("Heart", "Orange Blossom, Jasmine"), ("Base", "Vanilla, Musk")],
  "Floral · Fruity · Citrus", "Bright tangerine and bergamot over orange blossom and jasmine.",
  f"{t} is a bright floral Eau de Parfum for women. Tangerine and bergamot open it, a heart of orange blossom and jasmine follows, and it settles on vanilla and musk.",
  ["A bright tangerine and bergamot opening", "An orange blossom and jasmine heart", "A warm vanilla and musk base", "Generous 100ml bottle"],
  "Sold as 'Saba For Her' on Superdrug; EAN 6299800205362 matched there (100ml EDP). Pyramid agreed by TJ Hughes + ScentVerdict (aggregator – weaker source); Superdrug's description fits. Floral fruity (TJ Hughes). Women. 2025 release. Not Louis Cardin Safa." + LCN + AW,
  "tangerine and bergamot over orange blossom, jasmine and vanilla.", ["Floral", "Fruity", "Citrus"], ["Floral", "Citrus", "Jasmine"],
  name="Louis Cardin Saba", **PC)

write_outputs()
