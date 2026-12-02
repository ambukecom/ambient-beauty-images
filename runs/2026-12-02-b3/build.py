import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Safa
t = "Louis Cardin Safa Eau de Parfum 100ml"
F("6299800205355", LC, t, "Women", "100", "31.99", "41.99", 2,
  [("Top", "Apple, Bergamot"), ("Heart", "Tuberose, Jasmine"), ("Base", "Cedarwood")],
  "Floral · Fruity · Woody", "Crisp apple and bergamot over creamy tuberose and jasmine.",
  f"{t} is a bright white-floral Eau de Parfum for women. Apple and bergamot open it, a creamy heart of tuberose and jasmine follows, and it settles on smooth cedarwood.",
  ["A crisp apple and bergamot opening", "A creamy tuberose and jasmine heart", "A smooth cedarwood base", "Generous 100ml bottle"],
  "EAN 6299800205355 matched on louiscardin.ae (SKU) and Superdrug (100ml EDP, women). Pyramid agreed by louiscardin.ae + Lalabix + ScentVerdict (brand/Lalabix also list a 'sugary' base note – left out). TJ Hughes lists it as men's with Safar's notes – looks like a copy error, ignored. Some retailers call it oriental/woody. Women. Not Arabiyat Safa or Louis Cardin Saba." + LCN + AW,
  "apple and bergamot over tuberose, jasmine and cedarwood.", ["Floral", "Fruity", "Woody"], ["Floral", "Jasmine", "Fruity"],
  name="Louis Cardin Safa", **PC)

# 2 Safar Silver
t = "Louis Cardin Safar Silver Eau de Parfum 100ml"
F("6299800203757", LC, t, "Men", "100", "29.49", "39.99", 2,
  [("Top", "Lemon, Cucumber, Mandarin"), ("Heart", "Geranium, Basil, Sage"), ("Base", "Cedarwood, Suede, Musk")],
  "Woody · Aromatic · Fresh", "Cool lemon and cucumber over aromatic herbs, cedarwood and suede.",
  f"{t} is a fresh woody aromatic Eau de Parfum for men. Lemon, cucumber and mandarin open it, a heart of geranium, basil and sage follows, and it settles on cedarwood, soft suede and musk.",
  ["A cool lemon, cucumber and mandarin opening", "An aromatic geranium, basil and sage heart", "A cedarwood, suede and musk base", "Generous 100ml bottle"],
  "NEEDS REVIEW: EAN 6299800203757 only matched on an eBay UK business listing (100ml EDP, men); louiscardin.ae shows SKU 62998002048800 for Safar Silver – please check the barcode on the box. Pyramid agreed by louiscardin.ae + TJ Hughes + ScentVerdict + Fraganty. Woody aromatic (TJ Hughes, Fraganty). Men. Not the original Safar (EAN 6299800203733) or Louis Cardin Silver." + LCN + AW,
  "lemon and cucumber over sage, cedarwood and suede.", ["Woody", "Aromatic", "Fresh"], ["Fresh", "Citrus", "Woody"],
  name="Louis Cardin Safar Silver", status="needs-review", **PC)

# 3 Scenty Blue
t = "Louis Cardin Scenty Blue Eau de Parfum 100ml"
F("6299800204273", LC, t, "Women", "100", "21.49", "27.99", 2,
  [("Top", "Bergamot, Orange, Rosemary, Geranium, Lavender, Cypress"), ("Heart", "Rose, Jasmine, Iris, Violet, Cardamom, Coriander"),
   ("Base", "Cedarwood, Vetiver, Patchouli, Musk, Amber, Vanilla")],
  "Aromatic · Floral · Woody", "Fresh citrus and lavender over iris, rose and warm cedarwood.",
  f"{t} is a fresh aromatic floral Eau de Parfum for women. Bergamot, orange, rosemary and lavender open it, a heart of rose, jasmine, iris and violet with a touch of cardamom follows, and it settles on cedarwood, vetiver, patchouli, musk, amber and vanilla.",
  ["A fresh citrus, rosemary and lavender opening", "A floral heart of rose, jasmine, iris and violet", "A warm cedarwood, vetiver, amber and vanilla base", "Generous 100ml bottle"],
  "EAN 6299800204273 matched on louiscardin.ae (SKU) and Superdrug (100ml EDP, women). Pyramid agreed by louiscardin.ae + Fragranza UK. Superdrug/Cosmetify market it as aquatic/fresh; brand copy says 'designed for men' but files it under women – supplier gender Women kept." + LCN + AW,
  "citrus and lavender over iris, rose, cedarwood and amber.", ["Aromatic", "Floral", "Woody"], ["Lavender", "Floral", "Woody"],
  name="Louis Cardin Scenty Blue", **PC)

# 4 Scenty Diamond
t = "Louis Cardin Scenty Diamond Eau de Parfum 100ml"
F("6299800204297", LC, t, "Women", "100", "20.99", "28.99", 3,
  [("Top", "Grapefruit, Cardamom, Rose"), ("Heart", "Ylang Ylang, Tuberose"), ("Base", "Suede, Cedarwood, Vetiver")],
  "Leather · Floral · Woody", "Zesty grapefruit and cardamom over tuberose and soft suede.",
  f"{t} is a modern leather floral Eau de Parfum for women. Grapefruit, cardamom and rose open it, a heart of ylang ylang and tuberose follows, and it settles on soft suede, cedarwood and vetiver.",
  ["A zesty grapefruit and cardamom opening", "A rich ylang ylang and tuberose heart", "A soft suede, cedarwood and vetiver base", "Generous 100ml bottle"],
  "EAN 6299800204297 matched on louiscardin.ae (SKU) and Superdrug (100ml EDP, women). Pyramid agreed by louiscardin.ae + TJ Hughes (leather floral); Clear Chemist gives a generic pyramid – ignored. Women. Not Heart Of Diamond." + LCN + AW,
  "grapefruit and cardamom over tuberose and soft suede.", ["Leather", "Floral", "Woody"], ["Floral", "Citrus", "Woody"],
  name="Louis Cardin Scenty Diamond", **PC)

# 5 Scenty Gold
t = "Louis Cardin Scenty Gold Eau de Parfum 100ml"
F("6299800204303", LC, t, "Women", "100", "20.99", "28.99", 3,
  [("Top", "Green Notes, Mandarin, Sage"), ("Heart", "Rose, Lily of the Valley, Geranium, Marine Notes"), ("Base", "Amber, Musk, Sandalwood, Tobacco")],
  "Floral · Fresh · Aquatic", "Green mandarin and sage over airy florals, amber and sandalwood.",
  f"{t} is a fresh floral Eau de Parfum for women. Green notes, mandarin and sage open it, an airy heart of rose, lily of the valley, geranium and marine notes follows, and it settles on amber, musk, sandalwood and a hint of tobacco.",
  ["A green mandarin and sage opening", "An airy rose, lily of the valley and marine heart", "A warm amber, sandalwood and tobacco base", "Generous 100ml bottle"],
  "EAN 6299800204303 matched on louiscardin.ae (SKU), Superdrug and Morele (100ml EDP, women). Pyramid agreed by louiscardin.ae + Morele (Morele may copy the brand text). Retailer accords vary (Superdrug: amber, vanilla, woody). Women. Not Louis Cardin Gold / White Gold." + LCN + AW,
  "mandarin and sage over rose, marine notes and amber.", ["Floral", "Fresh", "Aquatic"], ["Floral", "Aquatic", "Sandalwood"],
  name="Louis Cardin Scenty Gold", **PC)

# 6 Scenty Green
t = "Louis Cardin Scenty Green Eau de Parfum 100ml"
F("6299800204280", LC, t, "Women", "100", "22.49", "29.99", 2,
  [("Top", "Bergamot, Pink Pepper, Coriander"), ("Heart", "Red Apple, Nutmeg, Cedar"), ("Base", "Patchouli, Toffee, Tonka Bean")],
  "Aromatic · Fruity · Gourmand", "Peppery bergamot and red apple over toffee and tonka bean.",
  f"{t} is an aromatic green Eau de Parfum for women. Bergamot, pink pepper and coriander open it, a heart of red apple, nutmeg and cedar follows, and it settles on patchouli, toffee and tonka bean.",
  ["A peppery bergamot and coriander opening", "A red apple and nutmeg heart", "A sweet patchouli, toffee and tonka base", "Generous 100ml bottle"],
  "NEEDS REVIEW: EAN 6299800204280 matched on louiscardin.ae (SKU). Pyramid agreed by TJ Hughes + Perfume Click + Parfumistas (likely all from Fragrantica), but louiscardin.ae gives a different one (basil, apple, bergamot / licorice, cardamom / cedarwood, vetiver, vanilla). 100ml EDP (TJ Hughes, Perfume Click). Aromatic green. Women." + LCN + AW,
  "bergamot and red apple over toffee and tonka bean.", ["Aromatic", "Fruity", "Gourmand"], ["Fruity", "Spicy"],
  name="Louis Cardin Scenty Green", status="needs-review", **PC)

# 7 Scenty Pearl
t = "Louis Cardin Scenty Pearl Eau de Parfum 100ml"
F("6299800204266", LC, t, "Women", "100", "21.49", "28.99", 3,
  [("Top", "Ginger, Chamomile, Lemon"), ("Heart", "Water Lily, Violet, Lily of the Valley"), ("Base", "Patchouli, Musk")],
  "Floral · Fresh · Citrus", "Lemon and ginger over water lily, violet and soft musk.",
  f"{t} is a fresh floral Eau de Parfum for women. Ginger, chamomile and lemon open it, a delicate heart of water lily, violet and lily of the valley follows, and it settles on patchouli and musk.",
  ["A bright ginger, chamomile and lemon opening", "A delicate water lily, violet and lily of the valley heart", "A soft patchouli and musk base", "Generous 100ml bottle"],
  "EAN 6299800204266 matched on louiscardin.ae (SKU) and Superdrug (100ml EDP, women). Pyramid agreed by louiscardin.ae + Fragranza UK; TJ Hughes gives a vaguer different list and Superdrug's text mentions bergamot and pear – ignored. Women. Not Pearl Precious." + LCN + AW,
  "ginger and lemon over water lily, violet and musk.", ["Floral", "Fresh", "Citrus"], ["Floral", "Citrus", "Fresh"],
  name="Louis Cardin Scenty Pearl", **PC)

# 8 Scenty Pink
t = "Louis Cardin Scenty Pink Eau de Parfum 100ml"
F("6299800204259", LC, t, "Women", "100", "21.49", "28.99", 3,
  [("Top", "Bergamot, Neroli, Orange, Green Notes"), ("Heart", "Rose, Lily of the Valley, Strawberry, Peach"), ("Base", "Patchouli, Musk, Amber, Sweet Notes")],
  "Floral · Fruity · Citrus", "Sparkling citrus over rose, strawberry and peach with soft musk.",
  f"{t} is a sweet fruity floral Eau de Parfum for women. Bergamot, neroli and orange open it, a heart of rose, lily of the valley, strawberry and peach follows, and it settles on patchouli, musk, amber and sweet notes.",
  ["A sparkling bergamot, neroli and orange opening", "A rose, strawberry and peach heart", "A soft patchouli, musk and amber base", "Generous 100ml bottle"],
  "EAN 6299800204259 matched on Fashion Bug (SKU; 100ml EDP). Pyramid agreed by Fragrantica + Perfume Palace (Fashion Bug agrees on top and base). No UK retailer pyramid found. Floral (Fragrantica). Women. Not Pink Sapphire / Diana Pink / Elixir Pink." + LCN + AW,
  "citrus over rose, strawberry, peach and musk.", ["Floral", "Fruity", "Citrus"], ["Floral", "Rose", "Fruity"],
  name="Louis Cardin Scenty Pink", **PC)

# 9 Shuhoor
t = "Louis Cardin Shuhoor Eau de Parfum 85ml"
F("6299800200855", LC, t, "Women", "85", "26.99", "33.99", 3,
  [("Top", "Pink Pepper, Lemon, Caramel"), ("Heart", "Leather, Orris, Ylang Ylang"), ("Base", "Amber, Cashmere Wood, Vetiver, Sandalwood, Musk, Oud")],
  "Spicy · Leather · Oriental", "Pink pepper and caramel over leather, orris and warm oud.",
  f"{t} is a rich spicy leather Eau de Parfum. Pink pepper, lemon and caramel open it, a heart of leather, orris and ylang ylang follows, and it settles on amber, cashmere wood, vetiver, sandalwood, musk and oud.",
  ["A spicy pink pepper, lemon and caramel opening", "A smooth leather, orris and ylang ylang heart", "A warm amber, sandalwood and oud base", "Elegant 85ml bottle"],
  "NEEDS REVIEW: every UK retailer (Superdrug, Welzo, Oasis, Rackhams) sells it as unisex – supplier gender Women kept; a 'Shuhoor Femme' listing exists (Qogita, not checked), so please confirm the bottle wording. EAN 6299800200855 matched on Superdrug, Welzo and Oasis (85ml EDP). Pyramid agreed by Superdrug + Oasis + Rackhams." + LCN + AW,
  "pink pepper and caramel over leather, orris and oud.", ["Spicy", "Leather", "Oriental"], ["Spicy", "Oriental", "Sandalwood"],
  name="Louis Cardin Shuhoor", status="needs-review", **PC)

# 10 Signature
t = "Louis Cardin Signature Eau de Parfum 100ml"
F("6299800202262", LC, t, "Men", "100", "31.99", "43.99", 3,
  [("Top", "Mandarin Orange, Lemon, Bergamot, Coriander, Cardamom"), ("Heart", "Geranium, Jasmine, Lavender, Cypress"), ("Base", "Sandalwood, Cedarwood, Oakmoss, Patchouli")],
  "Citrus · Spicy · Aromatic", "Zesty citrus and cardamom over lavender, sandalwood and oakmoss.",
  f"{t} is a classic spicy citrus Eau de Parfum for men. Mandarin, lemon, bergamot, coriander and cardamom open it, a heart of geranium, jasmine, lavender and cypress follows, and it settles on sandalwood, cedarwood, oakmoss and patchouli.",
  ["A zesty citrus and cardamom opening", "An aromatic geranium, lavender and cypress heart", "A sandalwood, cedarwood and oakmoss base", "Generous 100ml bottle"],
  "Supplier name 'Eau de Pafum' corrected. EAN 6299800202262 matched on Superdrug (100ml EDP, men). Pyramid agreed by Superdrug + Rackhams + TJ Hughes. Spicy citrus. Men." + LCN + AW,
  "citrus and cardamom over lavender, sandalwood and oakmoss.", ["Citrus", "Spicy", "Aromatic", "Woody"], ["Citrus", "Spicy", "Lavender"],
  name="Louis Cardin Signature", **PC)

write_outputs()
