import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Gemz 75ml
t = "Louis Cardin Gemz Eau de Parfum 75ml"
F("6299800200367", LC, t, "Unisex", "75", "31.99", "40.99", 3,
  [("Top", "Lavender, Lemon"), ("Heart", "Orange Blossom, Coriander"), ("Base", "Benzoin, Cedarwood, Oakmoss, Tonka Bean")],
  "Fresh · Citrus · Woody", "A clean lavender and lemon opening over warm woods and tonka.",
  f"{t} is a fresh, clean Eau de Parfum for everyone. Lavender and lemon open it, a heart of orange blossom and coriander follows, and it settles on benzoin, cedarwood, oakmoss and tonka bean.",
  ["A crisp lavender and lemon opening", "An orange blossom and coriander heart", "A warm benzoin, cedar, oakmoss and tonka base", "Handy 75ml size"],
  "Pyramid agreed by ScentVerdict + Lalabix (UAE retailer); vanilla left out (not in both summaries); Direct Beauty / Clear Chemist give different generic pyramids – ignored. 75ml EDP confirmed by ScentVerdict, Lalabix, TJ Hughes, Cosmetify. No EAN match found online. Fresh citrus woody (ScentVerdict, TJ Hughes, Cosmetify). Gender: supplier Unisex kept – ScentVerdict and TJ Hughes say unisex; Cosmetify, Lalabix, Direct Beauty say men." + LCN + AW,
  "lavender and lemon over orange blossom, cedar and tonka.", ["Fresh", "Citrus", "Woody"], ["Fresh", "Citrus", "Woody"],
  name="Louis Cardin Gemz", **PC)

# 2 Gold
t = "Louis Cardin Gold Eau de Parfum 100ml"
F("9911100200041", LC, t, "Unisex", "100", "26.99", "34.99", 3,
  [("Top", "Bergamot, Lemon, Orange, Pineapple, Gardenia Leaf, White Musk"), ("Heart", "Rose, Jasmine, Lily of the Valley, Lavender, Artemisia, Iris"), ("Base", "Cedarwood, Sandalwood, Patchouli, Vetiver, Ambergris, Vanilla")],
  "Fruity · Floral · Sweet", "Bright citrus and pineapple over a rich bouquet and warm woods.",
  f"{t} is a bright fruity floral. Bergamot, lemon, orange and pineapple open it, a full floral heart of rose, jasmine, lily of the valley, lavender and iris follows, and it settles on cedarwood, sandalwood, patchouli, vetiver, ambergris and vanilla.",
  ["A sparkling citrus and pineapple opening", "A rich rose, jasmine and iris heart", "A warm woody, ambery vanilla base", "Generous 100ml bottle"],
  "Barcode 9911100200041 in Oasis SKU (M9911100200041, 100ml EDP). Pyramid agreed by Oasis + Parfumo (all tiers; castoreum and base white musk omitted for brevity). Glow Empire gives a different generic pyramid – ignored. Fruity floral sweet (Oasis, Parfumo, Cosmetify). Gender: supplier Unisex kept – Oasis, Parfumo, Rackhams ('for her') and Cosmetify copy market it to women; only Glow Empire says unisex." + LCN + AW,
  "citrus and pineapple over rose, jasmine, woods and vanilla.", ["Fruity", "Floral"], ["Fruity", "Floral", "Citrus"],
  name="Louis Cardin Gold", **PC)

# 3 Heart Of Diamond
t = "Louis Cardin Heart Of Diamond Eau de Parfum 100ml"
F("6299800202613", LC, t, "Women", "100", "31.99", "42.99", 2,
  [("Top", "Lily"), ("Heart", "Vanilla"), ("Base", "Musk")],
  "Musky · Soft Floral · Warm", "A soft lily and vanilla musk – cosy and clean.",
  f"{t} is a soft, musky Eau de Parfum for women. Delicate lily opens it, a creamy vanilla heart follows, and it settles on a warm, clean musk.",
  ["A delicate lily opening", "A creamy vanilla heart", "A soft, warm musk base", "Generous 100ml bottle"],
  "Pyramid agreed by TJ Hughes + ScentVerdict (100ml EDP, women, 2018). No EAN match found online. Musky soft warm (TJ Hughes, ScentVerdict). Women." + LCN + AW,
  "lily over a creamy vanilla and musk.", ["Musky", "Floral"], ["Floral", "Vanilla"],
  name="Louis Cardin Heart Of Diamond", **PC)

# 4 Heart Of Rose
t = "Louis Cardin Heart Of Rose Eau de Parfum 100ml"
F("6299800202606", LC, t, "Women", "100", "31.99", "40.99", 2,
  [("Top", "Ginger, Cardamom, Pepper"), ("Heart", "Orange Blossom, Gardenia, Coconut"), ("Base", "Amber, Sandalwood, Musk")],
  "Spicy · Floral · Amber", "Warm spice and white flowers on a creamy amber base.",
  f"{t} is a warm, spicy floral for women. Ginger, cardamom and pepper open it, a heart of orange blossom, gardenia and coconut follows, and it settles on amber, sandalwood and musk.",
  ["A warm ginger, cardamom and pepper opening", "A creamy orange blossom, gardenia and coconut heart", "A soft amber, sandalwood and musk base", "Generous 100ml bottle"],
  "EAN 6299800202606 matched on Superdrug marketplace ('Heart of Rose for Her' 100ml EDP). Pyramid agreed by TJ Hughes + ScentVerdict (identical; no rose note listed despite the name). Spicy floral amber (TJ Hughes, ScentVerdict). Women." + LCN + AW,
  "ginger and cardamom over orange blossom, gardenia, amber and musk.", ["Spicy", "Floral", "Oriental"], ["Spicy", "Floral"],
  name="Louis Cardin Heart Of Rose", **PC)

# 5 High Street
t = "Louis Cardin High Street Eau de Parfum 100ml"
F("6299800202071", LC, t, "Men", "100", "22.99", "29.99", 2,
  [("Top", "Bergamot, Lemon, Mint, Ginger"), ("Heart", "Pepper, Amyris"), ("Base", "Musk")],
  "Fresh · Citrus · Spicy", "Zesty citrus and mint with a peppery kick.",
  f"{t} is a fresh, energetic Eau de Parfum for men. Bergamot, lemon, mint and ginger open it, a peppery heart with amyris wood follows, and it settles on a clean musk.",
  ["A zesty bergamot, lemon and mint opening", "A peppery amyris heart", "A clean musk base", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes): pyramid agreed by ScentVerdict + Carrefour UAE highlights (product ID DJ6299800202071 = barcode), but TJ Hughes gives a different pyramid (mandarin, tarragon / anise, neroli / vanilla, tonka – possibly Armaf High Street data) and Carrefour's own spec block another generic set – please check the box. 100ml EDP men (ScentVerdict, TJ Hughes, Cosmetify, Carrefour copy). Fresh citrus spicy. Not Armaf High Street." + LCN + AW,
  "bergamot, lemon, mint and ginger over pepper and musk.", ["Fresh", "Citrus", "Spicy"], ["Fresh", "Citrus", "Spicy"],
  name="Louis Cardin High Street", status="needs-review", **PC)

# 6 Holiday
t = "Louis Cardin Holiday Eau de Parfum 100ml"
F("6299800202293", LC, t, "Men", "100", "25.49", "34.99", 3,
  [("Top", "Pink Pepper, Lemon, Mint, Bergamot"), ("Heart", "Jasmine, Nutmeg, Ginger"), ("Base", "Musk, Vetiver, Patchouli, Amber, Labdanum")],
  "Woody · Aromatic · Spicy", "Fresh citrus and mint over warm spice and woods.",
  f"{t} is a woody-aromatic Eau de Parfum for men. Pink pepper, lemon, mint and bergamot open it, a heart of jasmine, nutmeg and ginger follows, and it settles on musk, vetiver, patchouli, amber and labdanum.",
  ["A fresh pink pepper, lemon and mint opening", "A spicy jasmine, nutmeg and ginger heart", "A warm vetiver, patchouli and amber base", "Generous 100ml bottle"],
  "NEEDS REVIEW (gender): EAN 6299800202293 matched on Superdrug marketplace, which files it under women's perfume (no notes); Cosmetify also says women. TJ Hughes ('woody aromatic for men', 2017) and Electron Bazaar ('Holiday for Men') agree on the pyramid shown. Supplier gender Men kept – please check the box. ScentVerdict lists the same notes in different tiers – ignored. 100ml EDP everywhere." + LCN + AW,
  "pink pepper, lemon and mint over nutmeg, vetiver and amber.", ["Woody", "Aromatic", "Spicy"], ["Woody", "Spicy", "Citrus"],
  name="Louis Cardin Holiday", status="needs-review", **PC)

# 7 Honour
t = "Louis Cardin Honour Eau de Parfum 100ml"
F("6299800203795", LC, t, "Women", "100", "22.49", "28.99", 2,
  [("Top", "Watermelon, Guava"), ("Heart", "Pineapple, Coconut"), ("Base", "Sandalwood, Musk")],
  "Fruity · Tropical · Musky", "A juicy tropical fruit scent on soft sandalwood musk.",
  f"{t} is a sweet, tropical fruity fragrance for women. Juicy watermelon and guava open it, a heart of pineapple and coconut follows, and it settles on creamy sandalwood and musk.",
  ["A juicy watermelon and guava opening", "A sunny pineapple and coconut heart", "A creamy sandalwood and musk base", "Generous 100ml bottle"],
  "EAN 6299800203795 matched on Superdrug marketplace (100ml EDP, women). Pyramid agreed by TJ Hughes, ScentVerdict and Nottier. Fruity tropical (TJ Hughes, ScentVerdict, Nottier). 2018. Women. Not Amouage Honour." + LCN + AW,
  "watermelon and guava over pineapple, coconut, sandalwood and musk.", ["Fruity", "Aquatic"], ["Fruity", "Sandalwood"],
  name="Louis Cardin Honour", **PC)

# 8 Huda
t = "Louis Cardin Huda Eau de Parfum 100ml"
F("6299800205348", LC, t, "Women", "100", "31.99", "40.99", 3,
  [("Top", "Bergamot, Orange"), ("Heart", "Lavender, Jasmine"), ("Base", "Ambroxan, Praline")],
  "Citrus · Gourmand · Sweet", "Bright citrus melting into a sweet praline finish.",
  f"{t} is a modern citrus gourmand for women. Bergamot and orange open it brightly, a heart of lavender and jasmine follows, and it settles on radiant ambroxan and sweet praline.",
  ["A bright bergamot and orange opening", "A soft lavender and jasmine heart", "A sweet ambroxan and praline base", "Generous 100ml bottle"],
  "EAN 6299800205348 matched on Superdrug marketplace ('Huda for Her' 100ml EDP, top note bergamot). Pyramid agreed by TJ Hughes + ScentVerdict. Citrus gourmand sweet (TJ Hughes, ScentVerdict). 2025. Women. Not related to Huda Beauty." + LCN + AW,
  "bergamot and orange over lavender, jasmine and praline.", ["Citrus", "Gourmand"], ["Citrus", "Lavender", "Jasmine"],
  name="Louis Cardin Huda", **PC)

# 9 Illusion Gold
t = "Louis Cardin Illusion Gold Eau de Parfum 100ml"
F("6299800202040", LC, t, "Women", "100", "25.49", "32.99", 2,
  [("Top", "Grapefruit, Lime, Tangerine Zest, Apple"), ("Heart", "Iris, Ylang-Ylang, Vetiver"), ("Base", "White Musk, Vanilla, Patchouli, Cedarwood")],
  "Fresh · Fruity · Citrus", "Zesty citrus and crisp apple over soft musk and vanilla.",
  f"{t} is a fresh, fruity Eau de Parfum. Grapefruit, lime, tangerine zest and apple open it, a heart of iris, ylang-ylang and vetiver follows, and it settles on white musk, vanilla, patchouli and cedarwood.",
  ["A zesty grapefruit, lime and apple opening", "An iris and ylang-ylang heart", "A soft white musk and vanilla base", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes + gender): barcode in Oasis SKU (M6299800202040, 100ml EDP). Pyramid agreed by Rackhams + Oasis description (may share supplier copy); Oasis's own note list, Glow Empire and ScentVerdict each give different pyramids – please check the box. Fresh fruity citrus (Oasis, Rackhams, ScentVerdict, Cosmetify). Gender: supplier Women kept – Oasis, Rackhams, Glow Empire market it unisex; Cosmetify women." + LCN + AW,
  "grapefruit, lime and apple over iris, musk and vanilla.", ["Fresh", "Fruity", "Citrus"], ["Citrus", "Fruity", "Fresh"],
  name="Louis Cardin Illusion Gold", status="needs-review", **PC)

# 10 Illusion Oud
t = "Louis Cardin Illusion Oud Eau de Parfum 100ml"
F("6299800204167", LC, t, "Men", "100", "22.49", "30.99", 4,
  [("Top", "Labdanum"), ("Heart", "Patchouli, Rose, Saffron"), ("Base", "Sandalwood, Cedar")],
  "Oriental · Woody · Spicy", "A grown-up woody oriental of rose, saffron and sandalwood.",
  f"{t} is a rich woody-oriental for men. Resinous labdanum opens it, a heart of patchouli, rose and saffron follows, and it settles on smooth sandalwood and cedar.",
  ["A resinous labdanum opening", "A rose, saffron and patchouli heart", "A smooth sandalwood and cedar base", "Generous 100ml bottle"],
  "EAN 6299800204167 matched on Superdrug marketplace (100ml EDP, for him; its own note lists contradict each other – ignored). Pyramid agreed by TJ Hughes + ScentVerdict (TJ Hughes also lists agarwood – left out). Oriental woody spicy (TJ Hughes, ScentVerdict, Cosmetify). 2019. Men." + LCN + AW,
  "labdanum over rose, saffron, sandalwood and cedar.", ["Oriental", "Woody", "Spicy"], ["Oriental", "Woody", "Rose"],
  name="Louis Cardin Illusion Oud", **PC)

write_outputs()
