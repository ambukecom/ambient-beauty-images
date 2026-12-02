import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
PC = dict(conc="Eau De Parfum", concl="Eau de Parfum")
AW = " Awaiting photos."
LC = "Louis Cardin"
PCB = "Paris Corner"
LCN = " Louis Cardin is a fragrance house from Dubai (UAE)."
PCN = " Paris Corner is a fragrance house from the UAE."

# 1 Silk Oud (no agreed pyramid)
t = "Louis Cardin Silk Oud Eau de Parfum 100ml"
F("6299800204884", LC, t, "Men", "100", "29.49", "39.99", 2,
  [],
  "Oriental · Woody", "A bright citrus opening over a rich, smooth oud.",
  f"{t} is a woody oriental Eau de Parfum for men. A bright citrus opening leads into a rich oud backbone with warm, musky woods for a smooth, long-lasting scent.",
  ["A bright citrus opening", "A rich, smooth oud heart", "Warm musky woods", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes + gender): EAN 6299800204884 matched on Superdrug (Silk Oud for Him, 100ml EDP) and a US wholesaler. Only TJ Hughes gives a pyramid (bergamot, saffron / rose, jasmine, amber / oud, sandalwood, vanilla, musk) – not confirmed by a second source, so no pyramid shown; description uses Superdrug's citrus-opening / oud-backbone summary. Oriental woody (TJ Hughes, Cosmetify). Gender: supplier Men kept – Superdrug/Cosmetify men; TJ Hughes unisex. Not Ahmed Al Maghribi Silk Oud (60ml, already a draft)." + LCN + AW,
  "a bright citrus opening over smooth oud and musky woods.", ["Oriental", "Woody"], ["Woody", "Oriental"],
  name="Louis Cardin Silk Oud", status="needs-review", **PC)

# 2 Subsense
t = "Louis Cardin Subsense Eau de Parfum 65ml"
F("6299800200220", LC, t, "Women", "65", "25.49", "34.99", 4,
  [("Top", "Bergamot, Grapefruit, Green notes"), ("Heart", "Rose, Jasmine, Violet, Melon, Peach, Pineapple"), ("Base", "Musk, Amber, Cedarwood")],
  "Floral · Fruity", "Zesty bergamot and grapefruit over juicy fruit and soft florals.",
  f"{t} is a floral fruity Eau de Parfum for women. Bergamot, grapefruit and green notes open it, a heart of rose, jasmine and violet with melon, peach and pineapple follows, and it settles on musk, amber and cedarwood.",
  ["A zesty bergamot and grapefruit opening", "A juicy fruit and rose-jasmine heart", "A soft musk, amber and cedarwood base", "Handy 65ml bottle"],
  "NEEDS REVIEW (scent notes): EAN 6299800200220 matched via Oasis SKU M6299800200220 and Carrefour UAE (65ml EDP). Pyramid from TJ Hughes + Oasis (identical, possibly the same feed); Carrefour UAE, D.Watson and ScentVerdict each give different notes – only bergamot, jasmine, musk/amber recur everywhere. Floral fruity (TJ Hughes, Oasis). Women (UK retailers); Carrefour/D.Watson say unisex – supplier Women kept." + LCN + AW,
  "bergamot and grapefruit over fruity florals, musk and amber.", ["Floral", "Fruity"], ["Floral", "Fruity", "Citrus"],
  name="Louis Cardin Subsense", status="needs-review", **PC)

# 3 Transparent (no pyramid)
t = "Louis Cardin Transparent Eau de Parfum 100ml"
F("9911100200003", LC, t, "Women", "100", "29.49", "36.99", 2,
  [],
  "Fresh · Floral · Musky", "An airy, luminous scent of citrus, soft florals and clean musk.",
  f"{t} is a light, airy Eau de Parfum for women. Fresh citrus and soft florals rest on clean musk for a luminous, everyday signature scent.",
  ["A light, airy feel", "Fresh citrus and soft florals", "A clean musky finish", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes): EAN 9911100200003 matched on Superdrug (100ml EDP, women; unusual 991 prefix). No tiered pyramid found: Superdrug gives none ('airy, luminous, clean'); Cosmetify lists citrus, floral, fresh, musk; ScentVerdict calls it a gourmand – conflicts, ignored. Description uses the Superdrug/Cosmetify profile. Women." + LCN + AW,
  "airy citrus and soft florals over clean musk.", ["Fresh", "Floral", "Musky"], ["Fresh", "Floral", "Citrus"],
  name="Louis Cardin Transparent", status="needs-review", **PC)

# 4 Unique Men
t = "Louis Cardin Unique Men Eau de Parfum 100ml"
F("6299800203931", LC, t, "Men", "100", "21.99", "28.99", 5,
  [("Top", "Lemon, Peach, Apple, Plum, Orange, Bergamot, Pink Pepper, Green notes"),
   ("Heart", "Magnolia, Lily of the Valley, Jasmine, Rose, Freesia"), ("Base", "Cedarwood, White Musk, Ambergris")],
  "Citrus · Aromatic · Fruity", "Juicy citrus and fruit with pink pepper over cedarwood and white musk.",
  f"{t} is a fresh citrus aromatic Eau de Parfum for men. Lemon, orange, bergamot and juicy apple, peach and plum open it with a lift of pink pepper, a floral heart of magnolia, jasmine and freesia follows, and it settles on cedarwood, white musk and ambergris.",
  ["A juicy citrus and fruit opening with pink pepper", "A smooth floral heart", "A cedarwood, white musk and ambergris base", "Generous 100ml bottle"],
  "EAN 6299800203931 matched on Superdrug (100ml EDP, men). Pyramid agreed by Superdrug + Parfumo (Superdrug's 'earthy notes' left out); Cosmetify gives a different pyramid – ignored. Citrus aromatic (Superdrug). Men." + LCN + AW,
  "citrus and juicy fruit over florals, cedarwood and white musk.", ["Citrus", "Aromatic", "Fruity"], ["Citrus", "Fruity", "Woody"],
  name="Louis Cardin Unique Men", **PC)

# 5 Vibrant Blanc
t = "Louis Cardin Vibrant Blanc Eau de Parfum 95ml"
F("6299800202026", LC, t, "Women", "95", "28.49", "37.99", 3,
  [("Top", "Yuzu, Pomegranate, Aquatic notes"), ("Heart", "Lotus, Magnolia, Peony"), ("Base", "Amber, Musk, Woody notes")],
  "Floral · Citrus · Aquatic", "Sparkling yuzu and pomegranate over lotus, peony and soft musk.",
  f"{t} is a fresh floral Eau de Parfum for women. Yuzu, pomegranate and watery notes open it, a heart of lotus, magnolia and peony follows, and it settles on amber, musk and soft woods.",
  ["A sparkling yuzu and pomegranate opening", "A fresh lotus, magnolia and peony heart", "A soft amber, musk and woody base", "Generous 95ml bottle"],
  "EAN 6299800202026 matched on Superdrug (95ml EDP, women). Pyramid agreed by TJ Hughes + Rackhams + desertcart. Floral citrus (TJ Hughes, Rackhams). Women. Sister of Vibrant Noir (men)." + LCN + AW,
  "yuzu and pomegranate over lotus, peony, amber and musk.", ["Floral", "Citrus", "Aquatic"], ["Floral", "Citrus", "Aquatic"],
  name="Louis Cardin Vibrant Blanc", **PC)

# 6 Vibrant Noir
t = "Louis Cardin Vibrant Noir Eau de Parfum 95ml"
F("6299800202033", LC, t, "Men", "95", "29.49", "39.99", 3,
  [("Top", "Bergamot, Green notes"), ("Heart", "Jasmine, Orange Blossom, Peach, Pepper, Rose"),
   ("Base", "Amber, Cedarwood, Leather, Musk, Patchouli, Vanilla")],
  "Fresh · Spicy · Woody", "Fresh bergamot and pepper over leather, cedarwood and amber.",
  f"{t} is a fresh spicy Eau de Parfum for men. Bergamot and green notes open it, a heart of jasmine, orange blossom, peach, pepper and rose follows, and it settles on amber, cedarwood, leather, musk, patchouli and vanilla.",
  ["A fresh bergamot and green opening", "A spicy, peppery floral heart", "A warm leather, cedarwood and amber base", "Generous 95ml bottle"],
  "NEEDS REVIEW (size + scent notes): EAN 6299800202033 matched on Superdrug (95ml EDP) and McGrocer; Debenhams (SKU M6299800202033), TJ Hughes and Rackhams say 100ml – supplier 95ml kept, please check the box. Pyramid from Superdrug + McGrocer (both list the EAN, identical); TJ Hughes/Debenhams/Rackhams give a different spicy pyramid (nutmeg, cardamom, cinnamon, tonka). Fresh spicy (Superdrug, Debenhams). Men. Sister of Vibrant Blanc." + LCN + AW,
  "bergamot and pepper over leather, cedarwood and amber.", ["Fresh", "Spicy", "Woody"], ["Spicy", "Fresh", "Woody"],
  name="Louis Cardin Vibrant Noir", status="needs-review", **PC)

# 7 White Gold
t = "Louis Cardin White Gold Eau de Parfum 100ml"
F("6299800202590", LC, t, "Women", "100", "33.99", "43.99", 4,
  [("Top", "Jasmine"), ("Heart", "Woody notes"), ("Base", "Amber")],
  "Floral · Woody", "Luminous jasmine over soft woods and warm amber.",
  f"{t} is an elegant floral Eau de Parfum for women. Luminous jasmine opens it, soft woody notes follow, and it settles on warm amber.",
  ["A luminous jasmine opening", "Soft woody heart", "A warm amber base", "Generous 100ml bottle"],
  "EAN 6299800202590 matched on Superdrug (100ml EDP, women). Pyramid agreed by Superdrug + ScentVerdict (Rackhams also names jasmine and amber); Glow Empire gives different notes with an unclear barcode – ignored. Floral (Superdrug, Rackhams). Women. Not Louis Cardin Gold (EAN 9911100200041) or Elixir White." + LCN + AW,
  "jasmine over soft woods and warm amber.", ["Floral", "Woody"], ["Jasmine", "Floral", "Woody"],
  name="Louis Cardin White Gold", **PC)

# 8 White Topaz
t = "Louis Cardin White Topaz Eau de Parfum 100ml"
F("6309800205245", LC, t, "Women", "100", "29.49", "38.99", 2,
  [("Top", "Honey, Fruity notes, Citrus"), ("Heart", "Cherry, Tuberose, Orange Blossom, Pear"), ("Base", "Tonka Bean, Amber, Sandalwood, Patchouli")],
  "Floral · Fruity · Gourmand", "Golden honey and citrus over cherry, tuberose and warm tonka.",
  f"{t} is a floral fruity gourmand Eau de Parfum for women. Honey, citrus and fruity notes open it, a heart of cherry, tuberose, orange blossom and pear follows, and it settles on tonka bean, amber, sandalwood and patchouli.",
  ["A golden honey and citrus opening", "A juicy cherry, pear and tuberose heart", "A warm tonka, amber and sandalwood base", "Generous 100ml bottle"],
  "NEEDS REVIEW (scent notes): EAN 6309800205245 matched on Superdrug (100ml EDP, women). Pyramid agreed by TJ Hughes + ScentVerdict + fraganty; Superdrug (the EAN page) lists different notes (bergamot, pear, pink pepper, mandarin / jasmine, lily of the valley, white orchid, freesia). Floral fruity gourmand (TJ Hughes, fraganty). Women. Not White Gold." + LCN + AW,
  "honey and citrus over cherry, tuberose, tonka and amber.", ["Floral", "Fruity", "Gourmand"], ["Floral", "Fruity", "Sandalwood"],
  name="Louis Cardin White Topaz", status="needs-review", **PC)

# 9 Jardin des Papillons
t = "Paris Corner Jardin des Papillons Eau de Parfum 100ml"
F("6298543265596", PCB, t, "Women", "100", "28.99", "38.99", 5,
  [("Top", "Candied Lemon, Orange, Mandarin"), ("Heart", "Jasmine, Orange Blossom"), ("Base", "Vanilla, Sugary notes, Ambroxan")],
  "Citrus · Floral · Gourmand", "Candied lemon and orange over jasmine, orange blossom and sweet vanilla.",
  f"{t} is a sweet citrus floral Eau de Parfum for women. Candied lemon, orange and mandarin open it, a heart of jasmine and orange blossom follows, and it settles on vanilla, sugary notes and ambroxan.",
  ["A candied lemon and orange opening", "A jasmine and orange blossom heart", "A sweet vanilla and ambroxan base", "Generous 100ml bottle"],
  "NEEDS REVIEW (gender): EAN 6298543265596 matched on Bjutip (100ml EDP). Pyramid agreed by Bjutip + Lyko + Arabic Parfums + Intense Oud + FilledWithBarakah. Citrus floral / gourmand. Gender: supplier Women kept – Bjutip, Lyko and Intense Oud sell it unisex; Arabic Parfums and FilledWithBarakah feminine. Not Papillon des Vents." + PCN + AW,
  "candied citrus over jasmine, orange blossom and vanilla.", ["Citrus", "Floral", "Gourmand"], ["Citrus", "Jasmine", "Vanilla"],
  name="Paris Corner Jardin des Papillons", status="needs-review", **PC)

# 10 Killer Oud Overdose
t = "Paris Corner Killer Oud Overdose Eau de Parfum 100ml"
F("6246717622188", PCB, t, "Unisex", "100", "21.99", "28.99", 5,
  [("Top", "Cognac, Cumin, Cardamom, Nutmeg, Saffron, Grapefruit, Ginger"), ("Heart", "Myrrh, Labdanum, Cinnamon, Benzoin, Mastic"),
   ("Base", "Animalic notes, Smoke, Sandalwood, Incense, Leather, Sage")],
  "Oriental · Spicy · Woody", "Cognac and warm spices over myrrh, incense, smoke and leather.",
  f"{t} is a bold oriental spicy Eau de Parfum for everyone. Cognac, cumin, cardamom, saffron and ginger open it, a resinous heart of myrrh, labdanum, cinnamon and benzoin follows, and it settles on smoky incense, sandalwood, leather and sage.",
  ["A rich cognac and spice opening", "A resinous myrrh and labdanum heart", "A smoky incense, sandalwood and leather base", "Generous 100ml bottle"],
  "NEEDS REVIEW (gender): EAN 6246717622188 matched on Bjutip (Overdose Killer Oud, 100ml EDP). Pyramid agreed by Bjutip + Lyko + Ferwer + Parfumo + FilledWithBarakah (heart patchouli/musk/geranium only in some – left out). Oriental spicy woody. Gender: supplier Unisex kept – Bjutip, Lyko, Ferwer, Parfumo, Arabic Parfums sell it as men's; PerfumeBox unisex. Part of Paris Corner's Killer Oud range; not plain Killer Oud." + PCN + AW,
  "cognac and spice over myrrh, incense, sandalwood and leather.", ["Oriental", "Spicy", "Woody"], ["Spicy", "Oriental", "Sandalwood"],
  name="Paris Corner Killer Oud Overdose", status="needs-review", **PC)

write_outputs()
