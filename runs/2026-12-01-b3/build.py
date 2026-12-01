import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Elixir Pink
t = "Louis Cardin Elixir Pink Eau de Parfum 100ml"
F("6299800205270", LC, t, "Women", "100", "31.99", "40.99", 3,
  [("Top", "Pear, Blackcurrant"), ("Heart", "Jasmine, Orris"), ("Base", "Vanilla, Patchouli, Praline")],
  "Fruity · Floral · Sweet", "A juicy, sweet floral with a creamy praline finish.",
  f"{t} is a sweet fruity floral for women. Juicy pear and blackcurrant open it, a heart of jasmine and powdery orris follows, and it settles on vanilla, patchouli and a gourmand praline.",
  ["A juicy pear and blackcurrant opening", "A soft jasmine and orris heart", "A creamy vanilla, patchouli and praline base", "Generous 100ml bottle"],
  "EAN 6299800205270 matched on louiscardin.ae (SKU, EDP, Femme) and Superdrug marketplace (Elixir Pink 100ml EDP, women). Pyramid agreed by louiscardin.ae, ScentVerdict, fraganty.ai. Fruity floral sweet (brand, Cosmetify, ScentVerdict). 2025 (brand, ScentVerdict, fraganty). ScentVerdict/fraganty call it 'Extrait' – brand and retailers say EDP. Women." + LCN + AW,
  "pear and blackcurrant over jasmine, orris, vanilla and praline.", ["Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"],
  name="Louis Cardin Elixir Pink", **PC)

# 2 Elixir White
t = "Louis Cardin Elixir White Eau de Parfum 100ml"
F("6299800205294", LC, t, "Women", "100", "31.99", "42.99", 3,
  [("Top", "Bergamot, Orange"), ("Heart", "Rose, Jasmine"), ("Base", "Musk, Patchouli")],
  "Citrus · Floral · Musky", "Bright citrus and white florals on a clean musk.",
  f"{t} is a fresh, elegant floral for women. Bergamot and orange open it brightly, a heart of rose and jasmine follows, and it settles on soft musk and patchouli.",
  ["A bright bergamot and orange opening", "A classic rose and jasmine heart", "A clean musk and patchouli base", "Generous 100ml bottle"],
  "EAN 6299800205294 matched on louiscardin.ae (SKU, EDP, Femme) and splitscentss (Elixir White EDP 3.4oz). Pyramid agreed by louiscardin.ae, ScentVerdict, fraganty.ai. TJ Hughes gives a different pyramid (pear, gardenia, peony, vanilla) and says 2020 – ignored. Citrus floral musky (brand, Cosmetify, ScentVerdict). 2025 (brand, ScentVerdict, fraganty). Women." + LCN + AW,
  "bergamot and orange over rose, jasmine, musk and patchouli.", ["Citrus", "Floral", "Musky"], ["Citrus", "Floral", "Rose"],
  name="Louis Cardin Elixir White", **PC)

# 3 Empower Noir
t = "Louis Cardin Empower Noir Eau de Parfum 100ml"
F("6299800202651", LC, t, "Men", "100", "29.49", "39.99", 3,
  [("Top", "Bergamot, Cardamom, Clove"), ("Heart", "Juniper Berries, Green Notes"), ("Base", "Patchouli, Cedarwood")],
  "Woody · Spicy · Citrus", "A fresh, spicy, woody scent for men.",
  f"{t} is a woody-spicy Eau de Parfum for men. Bergamot, cardamom and clove open it, a green heart of juniper berries follows, and it settles on patchouli and cedarwood.",
  ["A bergamot, cardamom and clove opening", "A fresh juniper and green heart", "A dry patchouli and cedarwood base", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes): pyramid shown is louiscardin.ae's note list, matched by TJ Hughes + Debenhams (same supplier wording), but the brand page's own story text and ScentVerdict name different notes (melon, galbanum, lavender, violet, rose / sandalwood, amber) and Glow Empire another set – please check the box. EAN 6299800202651 matched on Debenhams.ie (SKU M6299800202651, 100ml EDP, men); louiscardin.ae shows SKU 9911100199957. Woody citrus (TJ Hughes), fresh citrus (Debenhams). Year not agreed (2016 vs 2020) – left out. Men." + LCN + AW,
  "bergamot, cardamom and clove over juniper, patchouli and cedar.", ["Woody", "Spicy"], ["Woody", "Spicy", "Citrus"],
  name="Louis Cardin Empower Noir", status="needs-review", **PC)

# 4 Endless 50ml
t = "Louis Cardin Endless Eau de Parfum 50ml"
F("6299800203184", LC, t, "Unisex", "50", "30.49", "39.99", 3,
  [("Top", "Green Notes, Citrus, Cardamom, Pineapple"), ("Heart", "White Flowers, Caramel, Violet, Jasmine, Lily, Rose"), ("Base", "Musk, Vanilla, Sandalwood, Amber, Cedarwood")],
  "Citrus · Floral · Warm", "Fresh citrus and pineapple over a soft floral heart and warm musk.",
  f"{t} is a fresh yet warm Eau de Parfum for everyone. Green notes, citrus, cardamom and pineapple open it, a heart of white flowers, jasmine, lily, rose, violet and a touch of caramel follows, and it settles on musk, vanilla, sandalwood, amber and cedarwood.",
  ["A green citrus and pineapple opening", "A rich floral heart with a hint of caramel", "A warm musk, vanilla and sandalwood base", "Handy 50ml size"],
  "EAN 6299800203184 matched on Superdrug marketplace (Endless 50ml EDP, unisex). Pyramid agreed by Superdrug + louiscardin.ae (word for word; Redlabel and The Beauty Store give shorter matching lists). louiscardin.ae shows barcode 6299800203352 (probably another size). Citrus aromatic (Superdrug), citrus fruity fresh (Cosmetify), fruity floral warm (Redlabel). Gender: supplier Unisex kept – Superdrug, Redlabel unisex; Cosmetify and brand .ae say men. Year not found. Not Ahmed Al Maghribi Endless." + LCN + AW,
  "green citrus and pineapple over white flowers, musk, vanilla and amber.", ["Citrus", "Floral"], ["Citrus", "Floral", "Fruity"],
  name="Louis Cardin Endless", **PC)

# 5 Exotic Gold
t = "Louis Cardin Exotic Gold Eau de Parfum 100ml"
F("6299800204310", LC, t, "Unisex", "100", "31.99", "41.99", 4,
  [("Top", "Pear, Pink Pepper"), ("Heart", "Coffee, Jasmine"), ("Base", "Patchouli, Vanilla")],
  "Gourmand · Oriental · Fruity", "A sweet coffee and vanilla gourmand with a juicy, spicy twist.",
  f"{t} is a rich gourmand Eau de Parfum. Juicy pear and pink pepper open it, a heart of coffee and jasmine follows, and it settles on patchouli and vanilla – warm, sweet and addictive.",
  ["A juicy pear and pink pepper opening", "A coffee and jasmine heart", "A warm patchouli and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800204310 matched on louiscardin.ae (SKU, EDP) and Oasis/Debenhams (SKU M6299800204310, 100ml EDP). Pyramid agreed by louiscardin.ae, louiscardin.com, Oasis, Rackhams. Gourmand oriental (brand 'Oriental' category, Rackhams, ScentVerdict). Gender: supplier Unisex kept – louiscardin.com, Rackhams, Oasis list it unisex, but their text and louiscardin.ae say women. Year only from ScentVerdict – left out." + LCN + AW,
  "pear and pink pepper over coffee, jasmine, patchouli and vanilla.", ["Gourmand", "Oriental"], ["Vanilla", "Jasmine", "Fruity"],
  name="Louis Cardin Exotic Gold", **PC)

# 6 Exotic Musk (no pyramid)
t = "Louis Cardin Exotic Musk Eau de Parfum 100ml"
F("6299800204778", LC, t, "Unisex", "100", "31.99", "41.99", 2, [],
  "Citrus · Floral · Musky", "A clean, sensual musk with a bright citrus opening.",
  f"{t} is a soft, sensual musk for everyone. A bright citrus opening leads into a floral heart, and it settles on a warm, clean musk accord that sits close to the skin.",
  ["A bright citrus opening", "A soft floral heart", "A clean, sensual musk base", "Made to be worn by everyone"],
  "NEEDS REVIEW (scent notes): pyramids conflict in every tier – TJ Hughes: citrus, pink pepper / exotic florals / musk, amber, creamy woods; Parfumo: bergamot, grapefruit, lemon, mandarin / jasmine, lily of the valley, rose, ylang / ambergris, cedar, musk, sandalwood – so no pyramid shown; description uses the citrus / floral / musk profile all sources share. EAN 6299800204778 matched on Superdrug marketplace (Exotic Musk 100ml EDP, unisex, no longer available there); TJ Hughes, Rackhams, Cosmetify list same name/size. Floral woody musk (TJ Hughes, Cosmetify). Gender: supplier Unisex kept (Superdrug, TJ Hughes, Rackhams); Parfumo women, Cosmetify men. Year only from TJ Hughes – left out." + LCN + AW,
  "a bright citrus opening, a floral heart and a clean musk base.", ["Musky", "Floral"], ["Floral", "Citrus"],
  name="Louis Cardin Exotic Musk", status="needs-review", **PC)

# 7 Farrier Sports 95ml
t = "Louis Cardin Farrier Sports Eau de Parfum 95ml"
F("6299800200725", LC, t, "Men", "95", "25.99", "32.99", 4,
  [("Top", "Green Notes, Citrus"), ("Heart", "Lily of the Valley, Rose"), ("Base", "Cedar")],
  "Fresh · Citrus · Green", "A fresh, sporty citrus-green scent for men.",
  f"{t} is a fresh, sporty Eau de Parfum for men. Green notes and citrus give it a crisp, energising opening, a light floral heart of lily of the valley and rose follows, and it settles on clean cedar.",
  ["A crisp green and citrus opening", "A light lily of the valley and rose heart", "A clean cedar base", "Easy everyday freshness"],
  "EAN 6299800200725 matched on Superdrug marketplace (Farrier Sports 95ml EDP, for him). Pyramid agreed by Superdrug, ScentVerdict, TJ Hughes (Parfumo's note list fits); TJ Hughes' extra notes (pineapple, cardamom, sandalwood, amber, musk…) not confirmed – left out. Fresh citrus (Cosmetify, ScentVerdict, Superdrug). Year only from Parfumo (2014) – left out. Men." + LCN + AW,
  "green notes and citrus over lily of the valley, rose and cedar.", ["Fresh", "Citrus"], ["Fresh", "Citrus", "Woody"],
  name="Louis Cardin Farrier Sports", **PC)

# 8 Fashion (no pyramid)
t = "Louis Cardin Fashion Eau de Parfum 100ml"
F("6299800203818", LC, t, "Unisex", "100", "22.49", "29.99", 2, [],
  "Floral · Woody · Spicy", "A warm floral-woody scent with a spicy edge.",
  f"{t} is a floral-woody Eau de Parfum. Rose and white flowers sit at its heart, wrapped in warm woods and a soft spicy edge.",
  ["A rose and white flower heart", "Warm woody notes", "A soft spicy edge", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes + gender): only TJ Hughes gives a pyramid (woodsy, floral / rose, white flowers / herbal, spicy) – no second source, so no pyramid shown; floral and woody agreed by TJ Hughes ('Oriental Floral') + Cosmetify (citrus, floral, woody, leather). Gender: supplier Unisex kept, but the EAN-matched Superdrug listing and Cosmetify say women's; TJ Hughes unisex. EAN 6299800203818 matched on Superdrug marketplace (Fashion 100ml EDP). 2018 per TJ Hughes + ScentVerdict search title (page not loaded) – not used." + LCN + AW,
  "a floral-woody scent of rose and white flowers with a spicy edge.", ["Floral", "Woody"], ["Floral", "Rose", "Woody"],
  name="Louis Cardin Fashion", status="needs-review", **PC)

# 9 Femtastica
t = "Louis Cardin Femtastica Eau de Parfum 100ml"
F("6299800202101", LC, t, "Women", "100", "24.99", "33.99", 3,
  [("Top", "Bergamot, Blackcurrant, Mandarin Orange, Melon"), ("Heart", "Freesia, Jasmine, Geranium, Rose, Ylang-Ylang"), ("Base", "Cedarwood, White Musk, Patchouli, Tonka Bean, Vetiver, Vanilla, Opoponax")],
  "Floral · Fruity · Fresh", "A fresh, fruity floral with a warm, sensual base.",
  f"{t} is a fresh fruity floral for women. Bergamot, blackcurrant, mandarin and melon open it, a bouquet of freesia, jasmine, geranium, rose and ylang-ylang forms the heart, and it settles on cedarwood, white musk, patchouli, tonka bean, vetiver, vanilla and opoponax.",
  ["A juicy bergamot, blackcurrant and melon opening", "A rich floral bouquet heart", "A warm musk, tonka and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800202101 matched on Superdrug marketplace (Femtastica 100ml EDP, women). Pyramid agreed by Superdrug + TJ Hughes (probably shared supplier copy; ScentVerdict overlaps on mandarin, rose, jasmine, ylang, vetiver, patchouli, opoponax, musk); Superdrug-only leather left out. Fresh green (Superdrug, TJ Hughes), fruity floral (Cosmetify), floral sweet (ScentVerdict). 2017 (Superdrug, TJ Hughes, ScentVerdict). Women." + LCN + AW,
  "bergamot, blackcurrant and melon over jasmine, rose, musk and vanilla.", ["Floral", "Fruity"], ["Floral", "Fruity", "Jasmine"],
  name="Louis Cardin Femtastica", **PC)

# 10 Fickle (supplier: Fickle Noir)
t = "Louis Cardin Fickle Eau de Parfum 100ml"
F("6299800200800", LC, t, "Women", "100", "25.99", "33.99", 3,
  [("Top", "Orange, Mandarin Orange, Bergamot, Grapefruit, Green Notes"), ("Heart", "Rose, Jasmine, Lily of the Valley, Orange Blossom, Peach"), ("Base", "Musk, Amber, Patchouli, Cedarwood, Sandalwood, Leather")],
  "Citrus · Floral · Woody", "Sparkling citrus over a peachy floral heart and warm amber woods.",
  f"{t} is a bright, feminine Eau de Parfum. Orange, mandarin, bergamot, grapefruit and green notes open it, a heart of rose, jasmine, lily of the valley, orange blossom and peach follows, and it settles on musk, amber, patchouli, cedarwood, sandalwood and a hint of leather.",
  ["A sparkling citrus and green opening", "A peachy floral heart", "A warm musk, amber and woody base", "Generous 100ml bottle"],
  "NEEDS REVIEW (name): supplier calls it 'Fickle Noir', but EAN 6299800200800 matches 'Fickle' EDP 100ml on Superdrug marketplace, aio.lv and Oasis (SKU M6299800200800); only Cosmetify uses 'Fickle Noir' (filed under men) – listed as 'Fickle', please check the box. Pyramid agreed by Rackhams, Oasis, Parfumo (Superdrug list fits; ScentVerdict's different notes ignored). Citrus spicy with floral heart (Superdrug, Oasis, Rackhams). 2018 (Superdrug, Rackhams, Oasis). Women (Superdrug, Rackhams, Oasis, Parfumo)." + LCN + AW,
  "citrus and green notes over rose, peach, musk, amber and woods.", ["Citrus", "Floral"], ["Citrus", "Floral", "Rose"],
  name="Louis Cardin Fickle", status="needs-review", **PC)

write_outputs()
