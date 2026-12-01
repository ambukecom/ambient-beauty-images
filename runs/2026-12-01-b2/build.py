import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

t = "Louis Cardin Compassion Eau de Parfum 90ml"
F("6299800200312", LC, t, "Women", "90", "22.99", "30.99", 3,
  [("Top", "Pomegranate"), ("Heart", "Orchid, Lotus"), ("Base", "Amber")],
  "Floral · Woody · Fruity", "A soft floral with a juicy pomegranate twist.",
  f"{t} is a floral-woody Eau de Parfum for women. A juicy pomegranate opening leads into a delicate heart of orchid and lotus, and it settles on warm amber.",
  ["A juicy pomegranate opening", "A delicate orchid and lotus heart", "A warm amber base", "Generous 90ml bottle"],
  "EAN 6299800200312 matched on Superdrug marketplace (Compassion 90ml EDP) and Oasis (SKU M6299800200312). Pyramid limited to notes agreed by ScentVerdict, Superdrug and the TJ Hughes/Rackhams/Oasis feed (the feed's fuller pyramid – passion fruit, raspberry, magnolia, musk, patchouli, vanilla – is one shared copy, left out). Floral woody musk (TJ Hughes, Rackhams, Oasis), floral-woody fruity (Superdrug). 2011 (TJ Hughes, Rackhams, ScentVerdict). Women. Not 'Compassion 2 Irresistible'." + LCN + AW,
  "pomegranate over orchid, lotus and warm amber.", ["Floral", "Woody"], ["Floral", "Fruity", "Woody"],
  name="Louis Cardin Compassion", **PC)

t = "Louis Cardin Credible Eau de Parfum 100ml"
F("9911100199949", LC, t, "Men", "100", "23.49", "30.99", 5,
  [("Top", "Bergamot, Neroli, Lemon, Orange"), ("Heart", "Rose, Jasmine, Orris, Ginger"), ("Base", "Cedarwood, Sandalwood, Vetiver, Patchouli, Gurjun Balsam, Musk, Leather")],
  "Woody · Floral · Musky", "A fresh citrus opening over a rich, woody-leather base.",
  f"{t} (also sold as Credible Homme) is a woody Eau de Parfum for men. Bergamot, neroli, lemon and orange open it, a heart of rose, jasmine, orris and ginger follows, and it settles on cedarwood, sandalwood, vetiver, patchouli, gurjun balsam, musk and leather.",
  ["A bright bergamot and citrus opening", "A rose, jasmine and ginger heart", "A rich woody, musky leather base", "Generous 100ml bottle"],
  "EAN 9911100199949 matched on Superdrug marketplace (Credible Homme 100ml EDP) and Desertcart (part number). Market name 'Credible Homme' – kept supplier name 'Credible'. Pyramid agreed by Rackhams, Red Label Outlet, Carrefour UAE (ScentVerdict supports); amber and oud only in some sources – left out. Floral woody musk (Superdrug, Rackhams, McGrocer). 2011 (Superdrug, Rackhams, ScentVerdict). Men." + LCN + AW,
  "citrus and neroli over rose, ginger, woods, musk and leather.", ["Woody", "Musky"], ["Woody", "Citrus", "Floral"],
  name="Louis Cardin Credible", **PC)

t = "Louis Cardin Credible Musk Eau de Parfum 100ml"
F("6299800204334", LC, t, "Men", "100", "26.49", "35.99", 4,
  [("Top", "Orange Blossom, Citrus"), ("Heart", "Honey, Jasmine, Lily of the Valley"), ("Base", "Cedar, Musk, Sandalwood, Agarwood (Oud)")],
  "Floral · Woody · Musky", "A honeyed floral musk with a warm oud base.",
  f"{t} is a floral-woody musk. Orange blossom and citrus open it, a sweet heart of honey, jasmine and lily of the valley follows, and it settles on cedar, musk, sandalwood and agarwood (oud).",
  ["A bright orange blossom and citrus opening", "A sweet honey and jasmine heart", "A warm musk, sandalwood and oud base", "Generous 100ml bottle"],
  "EAN 6299800204334 matched on Superdrug marketplace and Welzo (Credible Musk 100ml EDP). Pyramid agreed by Superdrug, Rackhams, McGrocer; Welzo gives a shorter different list (lemon, green / orange blossom, jasmine, rose / sandalwood, white musk) – ignored. Floral woody musk (Superdrug, Rackhams, McGrocer). 2019 (Superdrug, Rackhams, McGrocer). Gender: supplier Men kept – McGrocer men, Superdrug text 'for men' but listed under unisex, Rackhams unisex." + LCN + AW,
  "orange blossom over honey, jasmine, musk, sandalwood and oud.", ["Floral", "Woody", "Musky"], ["Floral", "Woody", "Sandalwood"],
  name="Louis Cardin Credible Musk", **PC)

t = "Louis Cardin Credible Noir Eau de Parfum 100ml"
F("6299800200237", LC, t, "Men", "100", "26.99", "33.99", 5,
  [("Top", "Bergamot"), ("Heart", "Rose"), ("Base", "Musk, Leather, Vanilla, Patchouli")],
  "Amber · Leather · Fruity", "A dark, smooth amber-leather scent for men.",
  f"{t} is a warm amber Eau de Parfum for men. Bergamot opens it with a touch of melon and red berries, a rose heart follows, and it settles on musk, leather, vanilla and patchouli.",
  ["A fresh bergamot opening with juicy fruit", "A smooth rose heart", "A dark musk, leather and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800200237 matched on Superdrug marketplace and Oasis (SKU M6299800200237). Pyramid limited to notes the Oasis/Rackhams feed and ScentVerdict agree on per tier; melon and red berries agreed but in different tiers (top vs heart) – mentioned in the text only. Amber (Superdrug, Oasis, Rackhams). Year not agreed – left out (Parfumo page looks like a different perfume, ignored). Men." + LCN + AW,
  "bergamot over rose, musk, leather, vanilla and patchouli.", ["Oriental", "Leather"], ["Oriental", "Vanilla", "Rose"],
  name="Louis Cardin Credible Noir", **PC)

t = "Louis Cardin Crystal Scent Eau de Parfum 100ml"
F("6299800201494", LC, t, "Women", "100", "25.49", "32.99", 4,
  [("Top", "Pink Pepper"), ("Heart", "Orange Blossom"), ("Base", "Benzoin, Tonka Bean, Vanilla")],
  "Spicy · Sweet · Floral", "A sparkling, sweet-spicy floral for women.",
  f"{t} is a sweet and spicy Eau de Parfum for women. Pink pepper gives it a sparkling opening, orange blossom forms the heart, and it settles on warm benzoin, tonka bean and vanilla.",
  ["A sparkling pink pepper opening", "A soft orange blossom heart", "A warm benzoin, tonka and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800201494 matched on Superdrug marketplace, Oasis (SKU M6299800201494) and Carrefour UAE. Pyramid agreed by Superdrug, TJ Hughes, Oasis; Carrefour spec table, ScentVerdict and MoodNose give different notes – ignored. Spicy sweet (Superdrug, TJ Hughes, Oasis); floral (Carrefour, MoodNose). Year not agreed (2014 vs 2016) – left out. Women." + LCN + AW,
  "pink pepper over orange blossom, benzoin, tonka and vanilla.", ["Spicy", "Floral"], ["Spicy", "Vanilla", "Floral"],
  name="Louis Cardin Crystal Scent", **PC)

t = "Louis Cardin D'Noire Eau de Parfum 85ml"
F("6299800204761", LC, t, "Men", "85", "28.99", "36.99", 2,
  [("Top", "Plum, Pineapple, Bergamot, Mandarin, Pink Pepper, Apple, Grapefruit, Lime, Mint, Black Pepper, Cardamom, Green Notes"), ("Heart", "Ginger, Cumin, Orchid, Jasmine, Freesia, Lily of the Valley"), ("Base", "Cedar, Musk, Tonka Bean, Vanilla, Sandalwood")],
  "Amber · Fruity · Spicy", "A bold fruity-spicy amber scent for men.",
  f"{t} is a bold amber Eau de Parfum for men. A lively opening of plum, pineapple, citrus, mint and peppers leads into a spicy heart of ginger and cumin softened by orchid and jasmine, and it settles on cedar, musk, tonka bean, vanilla and sandalwood.",
  ["A lively fruity, peppery opening", "A spicy ginger and cumin heart", "A warm tonka, vanilla and sandalwood base", "Handy 85ml size"],
  "EAN 6299800204761 matched on Superdrug marketplace (D'Noire 85ml EDP, for him). Pyramid agreed by Superdrug + ScentVerdict (pepper/black pepper, musk/white musk). Rackhams gives a different pyramid and 2010 – ignored. Amber (Superdrug, Rackhams). 2020 (Superdrug, ScentVerdict). Men." + LCN + AW,
  "plum, pineapple and peppers over ginger, tonka and vanilla.", ["Oriental", "Fruity", "Spicy"], ["Fruity", "Spicy", "Vanilla"],
  name="Louis Cardin D'Noire", **PC)

t = "Louis Cardin D'Nuit Eau de Parfum 85ml"
F("6299800204754", LC, t, "Men", "85", "28.99", "38.99", 4, [],
  "Woody · Musky · Citrus", "A fresh bergamot opening over warm patchouli and musk.",
  f"{t} is an Eau de Parfum for men. Fresh bergamot opens it, and it dries down to a warm base of patchouli and musk.",
  ["A fresh bergamot opening", "A warm patchouli base", "A soft musky dry-down", "Handy 85ml size"],
  "NEEDS REVIEW (scent notes + size): two conflicting pyramids, each from an EAN-linked page – Superdrug + ScentVerdict: bergamot, galbanum, melon, sea notes / jasmine, lavender, rose, violet / amber, cedar, musk, patchouli, sandalwood (2020); Oasis + Rackhams: bergamot, lemon, aldehydes, lavender, rosemary / orris, geranium / vetiver, patchouli, musk, leather (copy mentions 'Lumination', probably mixed up). Only bergamot, patchouli and musk agree – no pyramid shown. Size: supplier 85ml kept; Superdrug/Oasis/Rackhams titles say 100ml but size fields, ScentVerdict, TheBeautyStore, Cosmetify say 85ml – please check the box. EAN 6299800204754 matched on Superdrug and Oasis (SKU M6299800204754). Men (Cosmetify says women's)." + LCN + AW,
  "fresh bergamot over warm patchouli and musk.", ["Woody", "Musky"], ["Citrus", "Woody"],
  name="Louis Cardin D'Nuit", status="needs-review", **PC)

t = "Louis Cardin Diana Pink Eau de Parfum 100ml"
F("6299800204723", LC, t, "Women", "100", "20.99", "28.99", 2, [],
  "Fruity · Floral · Musky", "A sweet fruity floral with a soft, creamy musk.",
  f"{t} is a sweet fruity floral for women. A juicy fruity opening leads into a floral heart, and it settles on a soft, creamy musk base.",
  ["A juicy fruity opening", "A pretty floral heart", "A soft, creamy musk base", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes): only ScentVerdict gives a pyramid (mandarin, blackcurrant / orange blossom, rose, jasmine / musk, sandalwood, patchouli) – no second source (Superdrug's profile section cut off), so no pyramid shown; fruity opening, floral heart, musk/creamy base agreed by Superdrug, Cosmetify, ScentVerdict. EAN 6299800204723 matched on Superdrug marketplace (Diana Pink 100ml EDP, women); Cosmetify same name/size. Year from one source only – left out. Women." + LCN + AW,
  "a juicy fruity opening, a floral heart and a creamy musk base.", ["Fruity", "Floral"], ["Fruity", "Floral"],
  name="Louis Cardin Diana Pink", status="needs-review", **PC)

t = "Louis Cardin Dream Eau de Parfum 100ml"
F("6299800203825", LC, t, "Women", "100", "22.49", "30.99", 2,
  [("Top", "Plum, Coconut"), ("Heart", "Jasmine, Lily of the Valley, Tuberose"), ("Base", "Vanilla, Musk, Almond, Sandalwood")],
  "Floral · Sweet · Fruity", "A creamy white floral with plum and coconut.",
  f"{t} is a sweet white floral for women. Plum and coconut open it, a heart of jasmine, lily of the valley and tuberose follows, and it settles on vanilla, musk, almond and sandalwood.",
  ["A juicy plum and coconut opening", "A white floral heart of jasmine and tuberose", "A creamy vanilla, almond and sandalwood base", "Generous 100ml bottle"],
  "EAN 6299800203825 matched on Superdrug marketplace (Dream for Her 100ml EDP). Pyramid agreed by TJ Hughes + ScentVerdict. Oriental floral (TJ Hughes), floral fruity (Superdrug), sweet floral (ScentVerdict). 2018 (TJ Hughes, ScentVerdict). Women." + LCN + AW,
  "plum and coconut over jasmine, tuberose, vanilla and almond.", ["Floral", "Fruity"], ["Floral", "Jasmine", "Vanilla"],
  name="Louis Cardin Dream", **PC)

t = "Louis Cardin Elixir Brown Eau de Parfum 100ml"
F("6299800205263", LC, t, "Men", "100", "31.99", "42.99", 2,
  [("Top", "Pink Pepper, Bergamot, Cinnamon"), ("Heart", "Cashmeran, Leather, Orris"), ("Base", "Guaiac Wood, Tonka Bean, Vanilla")],
  "Woody · Spicy · Sweet", "Warm woods, spice and leather with a sweet vanilla finish.",
  f"{t} is a warm woody-spicy Eau de Parfum for men. Pink pepper, bergamot and cinnamon open it, a heart of cashmeran, leather and orris follows, and it settles on guaiac wood, tonka bean and vanilla.",
  ["A spicy pink pepper and cinnamon opening", "A smooth cashmeran and leather heart", "A warm guaiac wood, tonka and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800205263 matched on Superdrug marketplace (Elixir Brown for Him 100ml EDP). Pyramid agreed by TJ Hughes + fraganty.ai. Oriental woody (TJ Hughes), woody leather spicy sweet (Cosmetify), warm woods and spice (Superdrug). 2025 (TJ Hughes, fraganty). Men." + LCN + AW,
  "pink pepper and cinnamon over leather, guaiac wood and vanilla.", ["Woody", "Spicy", "Leather"], ["Woody", "Spicy", "Vanilla"],
  name="Louis Cardin Elixir Brown", **PC)

write_outputs()
