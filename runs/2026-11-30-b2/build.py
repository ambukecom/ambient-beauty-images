import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
JG = "Jenny Glow"
SG = " Jenny Glow is a fragrance house from Sterling Perfumes (UAE)."
SD = "Superdrug (EAN page)"

# 1 Femiluxe
t = "Jenny Glow Femiluxe Eau de Parfum 100ml"
F("6294015181517", JG, t, "Women", "100", "33.49", "44.99", 5,
  [("Top", "Lavender, Apple"), ("Heart", "Rose, Rosewood"), ("Base", "Agarwood, Sandalwood, Cedarwood, Vanilla")],
  "Floral · Woody", "Soft florals wrapped in warm, precious woods.",
  f"{t} opens with lavender and crisp apple, blooms into a romantic heart of rose and rosewood, and settles on a warm base of agarwood (oud), sandalwood, cedarwood and vanilla.",
  ["A fresh lavender and apple opening", "A romantic rose and rosewood heart", "A warm oud, sandalwood and vanilla base", "Generous 100ml bottle"],
  "EAN 6294015181517 matched on Superdrug (EDP 100ml); FilledWithBarakah, Cosmetify (100ml), ScentVerdict (EDP) agree. Pyramid: top/heart agreed by FilledWithBarakah, ScentVerdict, Superdrug; base agarwood + sandalwood (3 sources), cedarwood + vanilla (Superdrug + ScentVerdict). Floral woody per ScentVerdict + Cosmetify. Same pyramid as Jenny Glow Coeur 80ml (ScentVerdict notes this). Supplier gender Women kept; Superdrug and ScentVerdict market it unisex, Cosmetify women's." + SG + AW,
  "lavender and apple over rose, oud, sandalwood and vanilla.", ["Floral", "Woody"], ["Rose", "Lavender", "Woody", "Sandalwood", "Vanilla"],
  name="Jenny Glow Femiluxe", **PC)

# 2 Floraison
t = "Jenny Glow Floraison Eau de Parfum 100ml"
F("6294015181524", JG, t, "Women", "100", "33.49", "45.99", 5,
  [("Top", "Pink Pepper, Pineapple"), ("Heart", "Iris, Jasmine"), ("Base", "Musk, Amber, Vanilla, Patchouli")],
  "Fruity · Floral · Amber", "A juicy, sparkling floral with a warm amber glow.",
  f"{t} opens with a spark of pink pepper and juicy pineapple, unfolds into an elegant heart of iris and jasmine, and dries down to a soft, warm base of musk, amber, vanilla and patchouli.",
  ["A sparkling pink pepper and pineapple opening", "An elegant iris and jasmine heart", "A warm musk, amber and vanilla base", "Generous 100ml bottle"],
  "EAN 6294015181524 matched on Superdrug (EDP 100ml); McGrocer, Rackhams, Cosmetify, ScentVerdict agree on EDP 100ml and the full pyramid (Superdrug labels the base as 'middle notes'; same notes). Floral amber per Rackhams + ScentVerdict; fruity floral per ScentVerdict. Women (Rackhams, Cosmetify); Superdrug and ScentVerdict list it unisex." + SG + AW,
  "pink pepper and pineapple over iris, jasmine, amber and vanilla.", ["Fruity", "Floral", "Oriental"], ["Fruity", "Floral", "Jasmine", "Vanilla"],
  name="Jenny Glow Floraison", **PC)

# 3 French Lime Leaves
t = "Jenny Glow French Lime Leaves Eau de Parfum 80ml"
F("6294015117936", JG, t, "Unisex", "80", "21.99", "29.99", 5,
  [("Top", "Honey, Beeswax"), ("Heart", "Linden Blossom"), ("Base", "Bergamot, Tarragon")],
  "Citrus · Aromatic · Green", "Golden honey, linden blossom and a fresh green twist.",
  f"{t} is a fresh, herbal scent for anyone. Honey and beeswax give it a soft, golden opening, linden blossom adds a delicate floral heart, and bergamot and tarragon leave a crisp, green citrus finish.",
  ["A soft honey and beeswax opening", "A delicate linden blossom heart", "A crisp bergamot and tarragon finish", "Made to be worn by everyone"],
  "EAN 6294015117936 matched on Superdrug (EDP 80ml); Rackhams, McGrocer, FilledWithBarakah agree on EDP 80ml and the pyramid (ScentVerdict gives an inverted version – not used). Citrus per Rackhams + FilledWithBarakah; herbal/green per Rackhams, FilledWithBarakah, ScentVerdict. Unisex (Superdrug, Rackhams, ScentVerdict). Not the same as Jenny Glow Lime Basil Mandarin." + SG + AW,
  "honey and beeswax over linden blossom, bergamot and tarragon.", ["Citrus", "Aromatic"], ["Citrus", "Fresh"],
  name="Jenny Glow French Lime Leaves", **PC)

# 4 Love (needs-review)
t = "Jenny Glow Love Eau de Parfum 100ml"
F("6294015183061", JG, t, "Women", "100", "29.49", "39.99", 5, [],
  "Citrus", "A bright, citrus-led Jenny Glow scent.",
  f"{t} is a generous 100ml Eau de Parfum from Jenny Glow with a bright, citrus opening – an easy, uplifting fragrance for everyday wear.",
  ["A bright citrus opening", "Eau de Parfum strength", "Generous 100ml bottle", "Great value"],
  "NEEDS REVIEW: two different scent descriptions. Superdrug (EAN page) + Rackhams: citrus aromatic, heart citrus notes + juniper berry, no base. ScentVerdict + Perfume.com: top citrus + floral notes, heart jasmine, peony, rose, base musk, sandalwood, vanilla. Only citrus is common, so no pyramid shown. EAN 6294015183061 matched on Superdrug (EDP 100ml); Rackhams, Cosmetify, Perfume.com (3.4oz) agree. Supplier gender Women kept; Superdrug/Rackhams list it unisex, ScentVerdict/Perfume.com/Cosmetify women's. Please check the box notes." + SG + AW,
  "a bright, citrus-led Eau de Parfum.", ["Citrus"], ["Citrus"],
  name="Jenny Glow Love", status="needs-review", **PC)

# 5 Lush
t = "Jenny Glow Lush Eau de Parfum 100ml"
F("6294015181531", JG, t, "Women", "100", "33.49", "43.99", 5,
  [("Top", "Jasmine, Tuberose"), ("Heart", "Rose, Lily of the Valley"), ("Base", "Eucalyptus")],
  "White Floral · Fresh · Green", "A lush bouquet of white flowers with a fresh, green finish.",
  f"{t} is a rich white floral. Jasmine and tuberose open the scent, rose and lily of the valley bloom at its heart, and a cool touch of eucalyptus gives it a fresh, green finish.",
  ["A jasmine and tuberose opening", "A rose and lily of the valley heart", "A fresh eucalyptus finish", "Generous 100ml bottle"],
  "EAN 6294015181531 matched on Superdrug (EDP 100ml); Rackhams, McGrocer, Cosmetify (100ml), ScentVerdict (EDP) agree. Top agreed by 4 sources; heart rose + lily of the valley (ScentVerdict, Rackhams, Superdrug); eucalyptus base per ScentVerdict + Rackhams (Superdrug lists it untiered). White floral per ScentVerdict + Rackhams; fresh/green per Cosmetify, ScentVerdict, Rackhams. Women (Rackhams, Cosmetify); Superdrug lists it unisex." + SG + AW,
  "jasmine and tuberose over rose, lily of the valley and eucalyptus.", ["Floral", "Fresh"], ["Floral", "Jasmine", "Rose", "Fresh"],
  name="Jenny Glow Lush", **PC)

# 6 Luxe Crystal Ball (needs-review)
t = "Jenny Glow Luxe Crystal Ball Eau de Parfum 100ml"
F("6294015193626", JG, t, "Women", "100", "17.99", "22.99", 5, [],
  "Crystal Ball collection", "A pretty everyday scent from the Crystal Ball collection.",
  f"{t} is part of Jenny Glow's Crystal Ball collection, presented in a generous 100ml Eau de Parfum spray – an easy, affordable fragrance for everyday wear.",
  ["Part of the Jenny Glow Crystal Ball collection", "Eau de Parfum strength", "Generous 100ml bottle", "Great value"],
  "NEEDS REVIEW: EAN 6294015193626 not found on any readable page; a Qogita search title 'Jenny Glow Luxe Crystall Ball EDP 100ml' (page not readable) is the only Crystal Ball match. Cosmetify lists 'Jenny Glow Luxe EDP 100ml' (women's; notes pear, ylang-ylang, rose / tuberose, lily of the valley, iris / sandalwood, vanilla, ambergris, cedarwood) but not as Crystal Ball – single, uncertain source, so no pyramid shown. Please check the box for name and notes." + SG + AW,
  "Jenny Glow Crystal Ball collection, 100ml spray.", [], [], name="Jenny Glow Luxe Crystal Ball", status="needs-review", **PC)

# 7 Meraki (supplier 'Merakl')
t = "Jenny Glow Meraki Eau de Parfum 100ml"
F("6294015181548", JG, t, "Women", "100", "33.49", "44.99", 5,
  [("Top", "Lavender, Grapefruit, Lemon"), ("Heart", "Violet, Rose"), ("Base", "Musk, Cedarwood")],
  "Floral · Citrus · Musky", "Bright citrus and soft florals on a clean, musky base.",
  f"{t} opens with lavender, grapefruit and lemon, softens into a delicate heart of violet and rose, and settles on a clean base of musk and cedarwood – fresh, floral and easy to wear.",
  ["A bright lavender, grapefruit and lemon opening", "A soft violet and rose heart", "A clean musk and cedarwood base", "Generous 100ml bottle"],
  "Supplier/Superdrug/Rackhams/McGrocer spell it 'Merakl'; ScentVerdict, FilledWithBarakah, CosmeticsOnline AU, Ferwer call it 'Meraki' – listed as Meraki. EAN 6294015181548 matched on Superdrug (EDP 100ml). Pyramid agreed by Rackhams, ScentVerdict, CosmeticsOnline, Ferwer, FilledWithBarakah. Floral-citrus (Ferwer, ScentVerdict); woody/musky (Rackhams, ScentVerdict). May be part of 'Bellis Collection' (Qogita title). Supplier gender Women kept; Superdrug, ScentVerdict, CosmeticsOnline, Ferwer market it unisex." + SG + AW,
  "lavender and grapefruit over violet, rose, musk and cedarwood.", ["Floral", "Citrus", "Musky"], ["Floral", "Citrus", "Lavender", "Rose", "Woody"],
  name="Jenny Glow Meraki", **PC)

# 8 Neroli
t = "Jenny Glow Neroli Eau de Parfum 80ml"
F("6294015153507", JG, t, "Unisex", "80", "21.99", "28.99", 5,
  [("Top", "Neroli, Bergamot, Mandarin"), ("Heart", "Lavender, Rosemary"), ("Base", "Amber, Musk, Vetiver")],
  "Citrus · Aromatic · Amber", "Sunny Mediterranean citrus with an aromatic heart.",
  f"{t} is a bright, sunny scent for anyone. Neroli, bergamot and mandarin open with sparkle, lavender and rosemary bring an aromatic, herbal heart, and amber, musk and vetiver give a smooth, warm finish.",
  ["A sparkling neroli, bergamot and mandarin opening", "An aromatic lavender and rosemary heart", "A smooth amber, musk and vetiver base", "Made to be worn by everyone"],
  "EAN 6294015153507 matched on Superdrug + McGrocer (EDP 80ml); Rackhams, FilledWithBarakah agree on EDP 80ml and the full pyramid (ScentVerdict gives a different one – not used). No family agreed by 2 sources (Rackhams: amber) – families set from the agreed notes (citrus, aromatic). Unisex (Superdrug, Rackhams, ScentVerdict)." + SG + AW,
  "neroli and bergamot over lavender, rosemary, amber and musk.", ["Citrus", "Aromatic"], ["Citrus", "Lavender", "Fresh"],
  name="Jenny Glow Neroli", **PC)

# 9 Peony
t = "Jenny Glow Peony Eau de Parfum 80ml"
F("6294015110296", JG, t, "Women", "80", "21.99", "29.99", 5,
  [("Top", "Red Apple"), ("Heart", "Jasmine, Peony, Carnation"), ("Base", "Leather, Amberwood")],
  "Floral · Fruity · Leather", "Fresh peony and jasmine over a soft leather glow.",
  f"{t} opens with juicy red apple, blossoms into a heart of jasmine, peony and carnation, and settles on a smooth base of leather and amberwood – a feminine floral with a modern, suede-soft edge.",
  ["A juicy red apple opening", "A jasmine, peony and carnation heart", "A soft leather and amberwood base", "Easy to wear, day or night"],
  "EAN 6294015110296 matched on Superdrug (EDP 80ml) and in O'Sullivans Pharmacy image names ('Peony Ladies EDP 80ml'); FragranceNet (2.7oz EDP) agrees. Pyramid agreed by Superdrug, O'Sullivans, ScentVerdict, Marrons Pharmacy, FragranceNet. Floral (O'Sullivans, FragranceNet, ScentVerdict); leather/woody facets (O'Sullivans, FragranceNet). Women (Superdrug Gifts for Her, O'Sullivans, FragranceNet). Not the separate 'Peony & Blush Suede'; a 30ml also exists." + SG + AW,
  "red apple over jasmine, peony, leather and amberwood.", ["Floral", "Fruity", "Leather"], ["Floral", "Fruity", "Jasmine", "Woody"],
  name="Jenny Glow Peony", **PC)

# 10 Perle (needs-review)
t = "Jenny Glow Perle Eau de Parfum 80ml"
F("6294015182668", JG, t, "Unisex", "80", "29.49", "37.99", 4,
  [("Top", "Blueberry, Cassis"), ("Heart", "Jasmine"), ("Base", "Oakmoss, Patchouli, Amber, Vanilla, Chocolate, Cedarwood")],
  "Fruity · Floral · Woody", "Juicy berries, jasmine and a rich, gourmand woody base.",
  f"{t} opens with juicy blueberry and cassis, reveals a heart of jasmine, and dries down to a rich base of oakmoss, patchouli, amber, vanilla, chocolate and cedarwood – a fruity, gourmand scent for anyone.",
  ["A juicy blueberry and cassis opening", "A jasmine heart", "A rich amber, vanilla and chocolate base", "Made to be worn by everyone"],
  "NEEDS REVIEW: two different pyramids. Shown: Superdrug (EAN page) + Rackhams – blueberry, cassis / jasmine / oakmoss, patchouli, amber, vanilla, chocolate, cedarwood. ScentVerdict + Perfume.com give bergamot, lemon, pear / jasmine, rose, ylang-ylang / amber, cedar, musk. EAN 6294015182668 matched on Superdrug (EDP 80ml); Rackhams, Cosmetify, Perfume.com (2.7oz) agree. Floral/woody/fruity per Rackhams, Cosmetify, ScentVerdict. Unisex (Superdrug, ScentVerdict); Perfume.com women's, Cosmetify men's. Please check the box notes." + SG + AW,
  "blueberry and cassis over jasmine, amber, vanilla and chocolate.", ["Fruity", "Floral", "Woody"], ["Fruity", "Jasmine", "Vanilla", "Woody"],
  name="Jenny Glow Perle", status="needs-review", **PC)

write_outputs()
