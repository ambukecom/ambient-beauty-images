import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."

# 1 Impression's
t = "Louis Cardin Impression's Eau de Parfum 100ml"
F("9911100199970", LC, t, "Women", "100", "24.49", "32.99", 3,
  [("Top", "Mandarin Orange, Strawberry"), ("Heart", "Jasmine, Rose"), ("Base", "Patchouli, Musk")],
  "Floral · Fruity", "Juicy mandarin and strawberry over jasmine and rose.",
  f"{t} is a bright floral fruity Eau de Parfum for women. Mandarin orange and strawberry open it, a heart of jasmine and rose follows, and it settles on patchouli and soft musk.",
  ["A juicy mandarin and strawberry opening", "A romantic jasmine and rose heart", "A soft patchouli and musk base", "Generous 100ml bottle"],
  "Supplier name 'Impression?s' = Impression's (Parfumo, Rackhams, Oasis, Cosmetify). EAN 9911100199970 matched on mcgrocer.ae and in Oasis SKU (M9911100199970, 100ml EDP). Pyramid agreed by Parfumo + Rackhams + Oasis (may share copy); ScentVerdict gives a completely different pyramid – ignored. Floral fruity (Rackhams, Oasis, Parfumo). Women." + LCN + AW,
  "mandarin and strawberry over jasmine, rose and musk.", ["Floral", "Fruity"], ["Floral", "Fruity", "Rose"],
  name="Louis Cardin Impression's", **PC)

# 2 Insight
t = "Louis Cardin Insight Eau de Parfum 100ml"
F("6299800200107", LC, t, "Men", "100", "24.99", "31.99", 3,
  [("Top", "Grapefruit, Cardamom, Rosemary"), ("Heart", "Ylang-Ylang, Tuberose"), ("Base", "Leather, Cedarwood, Vetiver")],
  "Citrus · Woody · Leather", "Sharp grapefruit and cardamom over smooth leather and cedar.",
  f"{t} is a confident citrus-woody Eau de Parfum for men. Grapefruit, cardamom and rosemary open it, a heart of ylang-ylang and tuberose follows, and it settles on leather, cedarwood and vetiver.",
  ["A zesty grapefruit and cardamom opening", "A smooth ylang-ylang and tuberose heart", "A dry leather, cedar and vetiver base", "Generous 100ml bottle"],
  "EAN 6299800200107 matched on Superdrug marketplace and in Oasis SKU (100ml EDP, men). Pyramid agreed by TJ Hughes + Oasis + ScentVerdict (Superdrug only gives broad categories, consistent). Citrus woody (TJ Hughes, Oasis). Men. Not Perfume Parlour 'Insight'." + LCN + AW,
  "grapefruit and cardamom over ylang-ylang, leather and cedar.", ["Citrus", "Woody", "Leather"], ["Citrus", "Woody", "Spicy"],
  name="Louis Cardin Insight", **PC)

# 3 La Viola Homme
t = "Louis Cardin La Viola Homme Eau de Parfum 100ml"
F("6299800200985", LC, t, "Men", "100", "24.99", "31.99", 3,
  [("Top", "Grapefruit, Mandarin, Sea Notes"), ("Heart", "Bay Leaf, Jasmine"), ("Base", "Ambergris, Guaiac Wood, Oakmoss, Patchouli")],
  "Aquatic · Aromatic · Citrus", "A breezy marine citrus with aromatic bay leaf and mossy woods.",
  f"{t} is a fresh aquatic-aromatic Eau de Parfum for men. Grapefruit, mandarin and sea notes open it, a heart of bay leaf and jasmine follows, and it settles on ambergris, guaiac wood, oakmoss and patchouli.",
  ["A breezy grapefruit, mandarin and sea-note opening", "An aromatic bay leaf and jasmine heart", "A mossy ambergris and guaiac wood base", "Generous 100ml bottle"],
  "EAN 6299800200985 matched on Superdrug marketplace and Welzo (100ml EDP, men). Pyramid agreed by Superdrug + Rackhams (laurel leaves only on Superdrug – left out); ScentVerdict and Glow Empire give different pyramids – ignored. Aquatic aromatic citrus (Rackhams, Superdrug). Men. Not La Viola Paradise (women's)." + LCN + AW,
  "grapefruit and sea notes over bay leaf, ambergris and oakmoss.", ["Aquatic", "Aromatic", "Citrus"], ["Aquatic", "Citrus", "Fresh"],
  name="Louis Cardin La Viola Homme", **PC)

# 4 Lightning
t = "Louis Cardin Lightning Eau de Parfum 100ml"
F("2200003561975", LC, t, "Women", "100", "24.99", "31.99", 3,
  [("Top", "Lemon, Blackcurrant"), ("Heart", "Cedarwood, Sandalwood"), ("Base", "Leather, Musk")],
  "Floral · Woody · Musky", "Sparkling lemon and blackcurrant on soft woods and musk.",
  f"{t} is a bright Eau de Parfum for women. Lemon and blackcurrant open it, a heart of cedarwood and sandalwood follows, and it settles on soft leather and musk.",
  ["A sparkling lemon and blackcurrant opening", "A smooth cedar and sandalwood heart", "A soft leather and musk base", "Generous 100ml bottle"],
  "EAN 2200003561975 matched on Superdrug marketplace and in Oasis SKU (100ml EDP, women) – note: a 2xx in-store code, Google Shopping may not accept it as a GTIN. Pyramid agreed by Superdrug + Rackhams + Oasis; ScentVerdict gives a completely different pyramid – ignored. Sources only say 'Floral' for the family. Women." + LCN + AW,
  "lemon and blackcurrant over cedar, sandalwood and musk.", ["Floral", "Woody", "Musky"], ["Floral", "Woody", "Citrus"],
  name="Louis Cardin Lightning", **PC)

# 5 Lumination
t = "Louis Cardin Lumination Eau de Parfum 100ml"
F("6299800201470", LC, t, "Men", "100", "31.99", "41.99", 3,
  [("Top", "Bergamot, Lemon, Aldehydes, Lavender, Rosemary"), ("Heart", "Orris, Geranium"), ("Base", "Vetiver, Patchouli, Musk, Leather")],
  "Aromatic · Fougère · Citrus", "A clean citrus-lavender fougère with a leathery finish.",
  f"{t} is a classic aromatic fougère for men. Bergamot, lemon, aldehydes, lavender and rosemary open it, a heart of orris and geranium follows, and it settles on vetiver, patchouli, musk and leather.",
  ["A bright bergamot, lemon and lavender opening", "A powdery orris and geranium heart", "A warm vetiver, patchouli and leather base", "Generous 100ml bottle"],
  "EAN 6299800201470 matched on Welzo (GTIN, 100ml EDP). Pyramid agreed by TJ Hughes + Welzo (green notes only on TJ Hughes – left out); Red Label Outlet gives a different pyramid – ignored. Aromatic fougère (TJ Hughes), citrus (Welzo). Gender: supplier Men kept (TJ Hughes, Red Label Outlet say men; Cosmetify lists it as women's)." + LCN + AW,
  "bergamot, lemon and lavender over orris, vetiver and leather.", ["Aromatic", "Fougere", "Citrus"], ["Citrus", "Lavender", "Fresh"],
  name="Louis Cardin Lumination", **PC)

# 6 Majestic
t = "Louis Cardin Majestic Eau de Parfum 100ml"
F("6299800203801", LC, t, "Women", "100", "22.49", "28.99", 2,
  [("Top", "Lemon, Cardamom"), ("Heart", "Patchouli, Bergamot, Spices"), ("Base", "Musk, Amber, Mint")],
  "Oriental · Spicy · Citrus", "Lemon and cardamom warmed by spice, amber and musk.",
  f"{t} is a warm, spicy oriental for women. Lemon and cardamom open it, a heart of patchouli, bergamot and spices follows, and it settles on musk, amber and a cool touch of mint.",
  ["A bright lemon and cardamom opening", "A spicy patchouli and bergamot heart", "A warm musk and amber base", "Generous 100ml bottle"],
  "Pyramid agreed by TJ Hughes + ScentVerdict (100ml EDP, women, 2018). No EAN match found online. Oriental spicy citrus (TJ Hughes, ScentVerdict). Women." + LCN + AW,
  "lemon and cardamom over spices, amber and musk.", ["Oriental", "Spicy", "Citrus"], ["Spicy", "Citrus", "Oriental"],
  name="Louis Cardin Majestic", **PC)

# 7 Musk Al Aseel (pyramid single-source -> left out)
t = "Louis Cardin Musk Al Aseel Eau de Parfum 100ml"
F("6299800203900", LC, t, "Unisex", "100", "30.99", "40.99", 2,
  [],
  "Oriental · Woody · Musky", "A warm, cosy musk with amber, creamy woods and a hint of spice.",
  f"{t} is a warm oriental musk for everyone. Soft musk is wrapped in amber, creamy woods and a touch of spice for a cosy, long-lasting scent.",
  ["A soft, cosy musk heart", "Warm amber and creamy woods", "A subtle touch of spice", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes + gender): EAN 6299800203900 matched on Superdrug marketplace (100ml EDP). Only TJ Hughes gives a pyramid (mint, saffron / rose, caramel / oud, sandalwood, vanilla) – not confirmed by a second source, so no pyramid shown; description uses Superdrug's musk/amber/woods/spice summary. Oriental woody musky (TJ Hughes, Cosmetify, Superdrug). Gender: supplier Unisex kept – TJ Hughes unisex; Superdrug and Cosmetify file it under women." + LCN + AW,
  "a warm musk with amber, creamy woods and spice.", ["Oriental", "Woody", "Musky"], ["Oriental", "Woody"],
  name="Louis Cardin Musk Al Aseel", status="needs-review", **PC)

# 8 Musk Al Tahara
t = "Louis Cardin Musk Al Tahara Eau de Parfum 100ml"
F("6299800204181", LC, t, "Women", "100", "29.49", "38.99", 2,
  [("Top", "Musk"), ("Heart", "Lily"), ("Base", "Vanilla")],
  "Oriental · Musky · Floral", "A clean white musk with soft lily and creamy vanilla.",
  f"{t} is a soft, clean musk. Pure musk opens it, a delicate lily heart follows, and it settles on creamy vanilla.",
  ["A clean, pure musk opening", "A delicate lily heart", "A creamy vanilla base", "Generous 100ml bottle"],
  "NEEDS REVIEW (gender): EAN 6299800204181 matched on Superdrug marketplace (100ml EDP). Pyramid agreed by Superdrug + Rackhams + McGrocer (ScentVerdict lists extra notes – left out). Oriental musky floral (Superdrug, McGrocer, Rackhams). Gender: supplier Women kept – Superdrug, Rackhams and McGrocer sell it as unisex; Cosmetify men's. Not Al Haramain Musk Al Tahara." + LCN + AW,
  "musk over lily and creamy vanilla.", ["Musky", "Floral", "Oriental"], ["Floral", "Vanilla"],
  name="Louis Cardin Musk Al Tahara", status="needs-review", **PC)

# 9 Orchidea 85ml
t = "Louis Cardin Orchidea Eau de Parfum 85ml"
F("6299800200862", LC, t, "Men", "85", "26.99", "35.99", 2,
  [("Top", "Bergamot, Plum, Coconut"), ("Heart", "Jasmine, Ylang-Ylang, Cinnamon"), ("Base", "Sandalwood, Patchouli, Vanilla, Vetiver, Chocolate")],
  "Oriental · Spicy · Woody", "Plum and coconut over cinnamon spice, sandalwood and chocolate.",
  f"{t} is a rich, spicy oriental for men. Bergamot, plum and coconut open it, a heart of jasmine, ylang-ylang and cinnamon follows, and it settles on sandalwood, patchouli, vanilla, vetiver and chocolate.",
  ["A juicy bergamot, plum and coconut opening", "A spicy cinnamon and jasmine heart", "A gourmand sandalwood, vanilla and chocolate base", "85ml bottle"],
  "Sold as 'Orchidea Homme'. EAN 6299800200862 matched on McGrocer.ae (85ml, men) and Welzo (lists it as 100ml – size conflict; supplier + McGrocer + Rackhams 85ml kept). Pyramid agreed by McGrocer + Rackhams (orchid top only on McGrocer – left out); Welzo and ScentVerdict differ – ignored. Oriental spicy (McGrocer, Rackhams), woody (ScentVerdict). Men (Welzo says unisex)." + LCN + AW,
  "plum and coconut over cinnamon, sandalwood and chocolate.", ["Oriental", "Spicy", "Woody"], ["Spicy", "Oriental", "Sandalwood"],
  name="Louis Cardin Orchidea", **PC)

# 10 Oud Cambodi
t = "Louis Cardin Oud Cambodi Eau de Parfum 100ml"
F("6299800202309", LC, t, "Men", "100", "29.49", "37.99", 3,
  [("Top", "Labdanum"), ("Heart", "Citrus, Floral Notes"), ("Base", "Cedar, Sandalwood, Musk")],
  "Oriental · Woody · Resinous", "Warm resinous labdanum over smooth cedar, sandalwood and musk.",
  f"{t} is a warm, resinous woody oriental for men. Labdanum opens it, a heart of citrus and floral notes follows, and it settles on cedar, sandalwood and musk.",
  ["A warm, resinous labdanum opening", "A bright citrus and floral heart", "A smooth cedar, sandalwood and musk base", "Generous 100ml bottle"],
  "EAN 6299800202309 matched on Superdrug marketplace (100ml EDP, men, 2019). Pyramid agreed by Superdrug + ScentVerdict (Rackhams also adds oud – left out). Oriental woody (Rackhams, ScentVerdict). Men. Not Al Haramain / Rihanah Oud Cambodi." + LCN + AW,
  "labdanum over citrus, cedar, sandalwood and musk.", ["Oriental", "Woody"], ["Woody", "Oriental", "Sandalwood"],
  name="Louis Cardin Oud Cambodi", **PC)

write_outputs()
