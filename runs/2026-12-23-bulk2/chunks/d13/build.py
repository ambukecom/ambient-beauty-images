import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
GBH = "Giorgio Beverly Hills"

# ---------------------------------------------------------------- 1 G EDP 90ml
frag(bc="0719346701648", vendor=GBH, title="Giorgio Beverly Hills G Eau de Parfum 90ml", gender="Women", size="90", price="22.99", qty=5,
     pyr=[("Top", "Melon, Pineapple, Grapefruit"), ("Heart", "Peony, Peach"), ("Base", "Sandalwood, Vetiver")],
     family="Floral · Fruity · Woody", best_for="Daytime, work and weekends – spring and summer especially",
     hook="A bright, juicy floral from Beverly Hills – sweet melon and pineapple over soft peony, settling on creamy sandalwood.",
     opening="Giorgio Beverly Hills G Eau de Parfum 90ml is a fruity-floral fragrance for women, introduced by the Beverly Hills house in 1999. "
             "It opens with a fresh, sunny burst of melon, pineapple and grapefruit that feels light and cheerful rather than sugary. "
             "The heart turns softer and more feminine, with peony and ripe peach giving it a rounded, petal-smooth character. "
             "It dries down on sandalwood and vetiver, which add a clean, gently woody finish and keep the fruit from feeling too sweet. "
             "As an eau de parfum, it carries a fuller presence than a light splash, so a few sprays see you through a busy day.",
     love=[("Sunshine in a bottle", "a cheerful, fruity opening that lifts the mood on grey mornings."),
           ("Polished, not sugary", "the woody sandalwood-vetiver base gives the fruit a grown-up, tidy finish."),
           ("Easy everyday signature", "soft enough for the office, bright enough for weekends and holidays."),
           ("Great-value gift", "a generous 90ml eau de parfum from a heritage American fragrance house.")],
     faqs=[("Is G the same as the original Giorgio?", "No. G is a separate, lighter fruity-floral eau de parfum. The original Giorgio (in the yellow bottle) is a much richer white-floral scent."),
           ("Is G very sweet?", "It is fruity, but the grapefruit at the top and the sandalwood and vetiver base keep it fresh and balanced rather than candy-sweet."),
           ("When is G best worn?", "It shines in daytime and warmer weather – think office days, lunches out and summer holidays – though it is easy to wear all year.")],
     note="EAN 0719346701648 = Perfume Clearance Centre AU (G EDP 90ml, barcode 719346701648). Women's EDP 90ml = PCC + Ferwer + Nahdi. 1999 = Ferwer + PCC. "
          "Notes trimmed to those Ferwer (melon, pineapple, grapefruit / peony, orchid, peach, ginger / sandalwood, vetiver) and PCC (long pyramid incl. melon, pineapple, grapefruit / rose-peony accord, white peach / sandalwood, vetiver) agree on; "
          "Nahdi, The Beauty Store and Nearstore give different pyramids (bergamot/pear/jasmine/amber etc.). Floral-fruity = Ferwer + Nahdi; woody base = Ferwer + PCC. "
          "Safety Gate check: no alert found for G (a Czech dangerous-product notice exists only for Giorgio Beverly Hills BLUE EDT, a different product). Women = supplier + sources.",
     seo_t="Giorgio Beverly Hills G Eau de Parfum 90ml – Women's Fruity Floral",
     seo_d="Shop Giorgio Beverly Hills G 90ml Eau de Parfum for women. A bright fruity floral with melon, pineapple, peony and sandalwood. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Sandalwood"], pname="G Eau de Parfum")

# ---------------------------------------------------------------- 2 Giorgio Yellow EDT 90ml
frag(bc="0716393009581", vendor=GBH, title="Giorgio Beverly Hills Giorgio Yellow Eau de Toilette 90ml", gender="Women", size="90", price="25.99", qty=5,
     pyr=[("Top", "Apricot, Orange Blossom, Peach, Bergamot"), ("Heart", "Jasmine, Ylang-Ylang"), ("Base", "Sandalwood, Vanilla")],
     family="Floral · Fruity · Oriental", best_for="Daytime and summer evenings – a confident scent for warm weather",
     hook="The house signature – a big, sunny floral of orange blossom, jasmine and ylang-ylang warmed by vanilla and sandalwood.",
     opening="Giorgio Beverly Hills Giorgio Yellow Eau de Toilette 90ml is the brand's rich floral signature scent for women, presented in its famous sunny yellow glass. "
             "It opens with a fruity, radiant blend of apricot, peach, bergamot and orange blossom. "
             "The heart is lush and unmistakably floral, built around heady jasmine and creamy ylang-ylang. "
             "It settles on sandalwood and vanilla, giving the bouquet a warm, sensual softness on the skin. "
             "As an eau de toilette it feels bright and expressive, so it is best applied with a light hand.",
     love=[("A true statement floral", "a bold, sunny bouquet for anyone who loves a scent that gets noticed."),
           ("Warm, sensual finish", "vanilla and sandalwood turn the bright opening into a soft, glowing trail."),
           ("Iconic yellow bottle", "the instantly recognisable yellow glass makes it a lovely piece on the dressing table."),
           ("A nostalgic gift", "a thoughtful present for someone who has loved Giorgio for years.")],
     faqs=[("What does Giorgio Yellow smell like?", "Rich, sunny and very floral: fruity apricot and orange blossom open into jasmine and ylang-ylang, finishing on warm vanilla and sandalwood."),
           ("Is Giorgio Yellow a strong fragrance?", "It is a full-bodied white floral with real presence, so one or two sprays is usually enough, especially in warm weather or close quarters."),
           ("Is this the original Giorgio Beverly Hills fragrance?", "Yes – Giorgio in the yellow bottle is the house's original signature women's scent; Red, G and the other Giorgio fragrances came later.")],
     note="EAN 0716393009581 = Superdrug (Giorgio Beverley Hills Yellow EDT 90ml, product 532657, no longer available online). 90ml EDT = Superdrug + Fragrance Direct + Lookincredible. "
          "Notes trimmed to those confirmed by Fragrance Direct + Lookincredible (both sets) and partly Superdrug (unsplit list: sandalwood, tuberose, vanilla, orange flower, jasmine, gardenia): "
          "apricot, orange blossom, peach, bergamot / jasmine, ylang-ylang / sandalwood, vanilla. Rich floral signature = Superdrug; yellow glass bottle = Fragrance Direct + Lookincredible; first/original Giorgio fragrance = Lookincredible + Fragrance Direct (brand entered fragrance in 1981). "
          "Launch year left out (single source). Safety Gate check: no alert found for Yellow (Czech notice only for Giorgio BLUE EDT). Women = supplier + sources.",
     seo_t="Giorgio Beverly Hills Giorgio Yellow Eau de Toilette 90ml – Floral",
     seo_d="Shop Giorgio Beverly Hills Giorgio Yellow 90ml Eau de Toilette for women. A rich sunny floral with orange blossom, jasmine, ylang-ylang and vanilla.",
     of=["Floral", "Fruity"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Giorgio Yellow Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Red for Men EDT 100ml
frag(bc="0719346536349", vendor=GBH, title="Giorgio Beverly Hills Red for Men Eau de Toilette 100ml", gender="Men", size="100", price="20.49", qty=5,
     pyr=[("Top", "Cumin, Basil, Bergamot, Green Notes"), ("Heart", "Juniper, Geranium, Rose, Jasmine, Thyme"), ("Base", "Cedar, Patchouli, Oakmoss, Amber, Leather")],
     family="Aromatic · Spicy · Leather · Woody", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A bold, old-school masculine scent – spicy cumin and basil over aromatic herbs, drying down to leather, oakmoss and cedar.",
     opening="Giorgio Beverly Hills Red for Men Eau de Toilette 100ml is a confident, aromatic fragrance for men with a spicy, herbal character and a rich leathery base. "
             "It opens with an unusual, warm-spicy accord of cumin and basil, brightened by bergamot and green notes. "
             "The heart is herbal and gently floral, with juniper, geranium and thyme softened by touches of rose and jasmine. "
             "It dries down on cedar, patchouli, oakmoss, amber and leather, giving a deep, classic chypre-style finish. "
             "As an eau de toilette it is easy to apply generously, yet the woody-leather base gives it a satisfying trail.",
     love=[("Classic masculine character", "a bold, aromatic-leather style for men who prefer something with real personality."),
           ("Rich, grown-up dry-down", "oakmoss, patchouli and leather leave a warm, sophisticated finish."),
           ("Made for cooler months", "its spicy, woody depth feels right on autumn evenings and winter nights out."),
           ("Big bottle, small price", "a generous 100ml eau de toilette that is easy to give and easy to wear often.")],
     faqs=[("What kind of man suits Red for Men?", "It suits anyone who likes traditional, characterful aftershaves – spicy, herbal and leathery – rather than modern sweet or aquatic scents."),
           ("Is Red for Men the same as Giorgio Red for women?", "No. They share the Red name, but Red for Men is an aromatic, spicy-leather fragrance, while Red for women is a rich floral oriental."),
           ("Is it a daytime or evening fragrance?", "Its warm, spicy and woody depth makes it ideal for evenings and cooler weather, though a light spray works well on autumn and winter days.")],
     note="Supplier name 'Red EDT 100ml', gender Men -> titled 'Red for Men' (the men's Red; retailers sell it as Red for Men EDT 100ml). EAN 0719346536349 = Tendance Parfums product image file for Red Homme EDT 100ml. "
          "100ml EDT = Fragrance Direct + Tendance + Carousel + allbeauty. Notes = Fragrance Direct + Tendance (identical apart from Tendance's extra artemisia, absinthe, carnation, olibanum – trimmed); "
          "Carousel gives a different pyramid; Parfumo lists an unrelated 2014 Fragrance World scent under this name. Aromatic-spicy + leather/chypre = Tendance; launch year (1991) left out, single source. "
          "Safety Gate check: no alert found for Red for Men (Czech notice only for Giorgio BLUE EDT). Men = supplier + sources.",
     seo_t="Giorgio Beverly Hills Red for Men Eau de Toilette 100ml – Leather",
     seo_d="Shop Giorgio Beverly Hills Red for Men 100ml Eau de Toilette. A bold aromatic scent with cumin, basil, oakmoss and leather. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Leather"], fr=["Spicy", "Woody"], pname="Red for Men Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Red EDT 90ml (women)
frag(bc="0716393009659", vendor=GBH, title="Giorgio Beverly Hills Red Eau de Toilette 90ml", gender="Women", size="90", price="26.49", qty=5,
     pyr=[("Top", "Cherry, Peach, Bergamot, Ylang-Ylang, Orange Blossom"), ("Heart", "Carnation, Tuberose, Rose, Jasmine, Gardenia"), ("Base", "Oakmoss, Amber, Sandalwood, Patchouli, Vanilla")],
     family="Floral · Oriental · Amber", best_for="Evenings, parties and special occasions – autumn and winter especially",
     hook="A lavish, opulent floral oriental – ripe cherry and peach, a heart of tuberose and rose, and a warm amber-oakmoss finish.",
     opening="Giorgio Beverly Hills Red Eau de Toilette 90ml is a rich floral oriental fragrance for women, created by perfumer Bob Aliano and launched in 1989. "
             "It opens with a fruity, sparkling burst of cherry, peach and bergamot, softened by ylang-ylang and orange blossom. "
             "The heart is a dense, glamorous bouquet of carnation, tuberose, rose, jasmine and gardenia, with a gently spicy edge. "
             "It dries down on oakmoss, amber, sandalwood, patchouli and vanilla, leaving a warm, resinous trail. "
             "As an eau de toilette it still has plenty of presence, thanks to its full floral heart and deep, ambery base.",
     love=[("Unapologetically glamorous", "a big, warm floral for women who like their fragrance to make an entrance."),
           ("Warm, lingering base", "amber, sandalwood and oakmoss give it depth that lasts well for an eau de toilette."),
           ("A modern classic", "a much-loved late-1980s floral oriental that still turns heads."),
           ("Lovely to give", "a 90ml bottle that makes a generous present for fans of rich, feminine scents.")],
     faqs=[("What does Giorgio Red smell like?", "Fruity and floral at first, with cherry and peach, then a lush bouquet of tuberose, rose and carnation, finishing on warm amber, sandalwood and oakmoss."),
           ("Is Giorgio Red a light fragrance?", "Not really – it is a full, rich floral oriental. Start with one or two sprays and build up if you want more."),
           ("Is this Red for women or Red for Men?", "This is the women's Red Eau de Toilette in the 90ml bottle. Red for Men is a separate aromatic-leather fragrance in a 100ml bottle.")],
     note="EAN 0716393009659 = Tendance Parfums product image file (Red EDT vapo 90ml). Women's EDT 90ml = Tendance + Chemist Warehouse AU + MightyApe + FragranceX (3oz). "
          "Notes = Chemist Warehouse + MightyApe + Tendance + FragranceX (near-identical long pyramids), trimmed to the main ones all list (vanilla: CW + MightyApe + FragranceX + Tendance notes section). "
          "1989 + perfumer Bob Aliano = Tendance + MightyApe (1989 also FragranceX). Floral oriental = Tendance + MightyApe + FragranceX; amber floral = CW. "
          "Safety Gate check: no alert found for Red (Czech notice only for Giorgio BLUE EDT). Women = supplier + sources.",
     seo_t="Giorgio Beverly Hills Red Eau de Toilette 90ml – Floral Oriental",
     seo_d="Shop Giorgio Beverly Hills Red 90ml Eau de Toilette for women. A rich floral oriental with cherry, tuberose, rose, amber and oakmoss. Free UK delivery.",
     of=["Floral", "Oriental"], fr=["Floral", "Rose", "Oriental"], pname="Red Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Guess by Marciano for Men EDT 100ml
frag(bc="0085715321305", vendor="Guess", title="Guess by Marciano for Men Eau de Toilette 100ml", gender="Men", size="100", price="22.99", qty=1,
     pyr=[("Top", "Ginger, Mandarin, Tonic Water, Black Pepper"), ("Heart", "Lavender, Sage, Violet Leaf, Neroli, Star Fruit"), ("Base", "Leather, Amber, Patchouli, Musk")],
     family="Woody · Spicy · Aromatic", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A fresh, spicy take on a classic – ginger, mandarin and an icy tonic accord over lavender, finishing on soft leather and amber.",
     opening="Guess by Marciano for Men Eau de Toilette 100ml is a woody, spicy-aromatic fragrance for men, launched in 2009 as the masculine partner to Guess by Marciano for women. "
             "It opens crisp and lively with ginger, mandarin and a cool tonic-water accord, sharpened by a dash of black pepper. "
             "The heart becomes aromatic and smooth, with lavender, sage and violet leaf lifted by neroli and a hint of juicy star fruit. "
             "It dries down on soft leather, amber, patchouli and musk, giving a warm, refined finish. "
             "As an eau de toilette it is easy to wear from morning to evening.",
     love=[("Fresh but grown-up", "the zesty, peppery opening feels modern, while the leather-amber base keeps it sophisticated."),
           ("Versatile every day", "polished enough for the office and warm enough for evenings out."),
           ("Unusual tonic twist", "the icy tonic-water and star fruit accents make it stand out from typical citrus scents."),
           ("Easy gifting", "a 100ml eau de toilette from a well-known fashion name.")],
     faqs=[("What does Guess by Marciano for Men smell like?", "Fresh and spicy at first, with ginger, mandarin and pepper, then aromatic lavender and sage, settling into a soft, warm leather-amber finish."),
           ("Is it the same as Guess by Marciano for women?", "No. This is the 2009 men's eau de toilette, created as the counterpart to Guess by Marciano for women, which is a separate fragrance."),
           ("Is it suitable for daytime?", "Yes. Its fresh, spicy opening works well in the daytime and at the office, while the leathery base carries it into the evening.")],
     note="EAN 0085715321305 = Perfume Clearance Centre AU product details (meta also gives 3607341792617, the stockfile's 2nd barcode; Notino image file also 3607341792617). "
          "Men's EDT 100ml = Chemist Warehouse AU + PCC + Notino UK. 2009 + counterpart to the women's = NST Perfume + PCC. "
          "Top notes = CW + PCC + NST (ginger, mandarin, tonic, black pepper); heart tiering only from PCC (lavender, neroli, violet leaves, rosemary, sage, starfruit) – those notes also listed by Notino + NST, but CW puts sage/star fruit in the top; base = CW + PCC (leather, amber, musk, patchouli). "
          "Woody = PCC; spicy = Notino + PCC. NEEDS REVIEW – SAFETY: InfoCons Romania (11/04/2025) reports an EU dangerous-product alert for banned BMHCA (lilial) in 'Guess by Marciano' eau de parfum (no size/barcode/batch given; it is the EDP, not clearly this men's EDT). "
          "Check the batch/ingredient list on the box for butylphenyl methylpropional before activating. Men = supplier + sources.",
     seo_t="Guess by Marciano for Men Eau de Toilette 100ml – Woody Spicy",
     seo_d="Shop Guess by Marciano for Men 100ml Eau de Toilette. A fresh, spicy woody scent with ginger, mandarin, lavender and leather. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Spicy", "Woody", "Lavender"], pname="Guess by Marciano for Men Eau de Toilette",
     status="needs-review", **EDT)

# ---------------------------------------------------------------- 6 Seductive Homme EDT 100ml
frag(bc="0085715005014", vendor="Guess", title="Guess Seductive Homme Eau de Toilette 100ml", gender="Men", size="100", price="28.49", qty=5,
     pyr=[("Top", "Pink Pepper, Mandarin, Cardamom"), ("Heart", "Orchid, Violet Leaf, Vetiver"), ("Base", "Amber, Sandalwood, Patchouli, Musk")],
     family="Oriental · Woody · Spicy", best_for="Evenings, dates and nights out – autumn and winter especially",
     hook="A warm, magnetic woody scent – pink pepper and cardamom sparkle over orchid and violet leaf, melting into amber and sandalwood.",
     opening="Guess Seductive Homme Eau de Toilette 100ml is an oriental woody fragrance for men, launched in 2011 for the charming, self-assured man. "
             "It opens with a bright, spicy sparkle of pink pepper, mandarin and cardamom. "
             "The heart brings a smooth floral-green contrast, with orchid and violet leaf balanced by earthy vetiver. "
             "It dries down on amber, creamy sandalwood, patchouli and musk – the warm, skin-close base that gives the scent its seductive character. "
             "As an eau de toilette it feels inviting rather than heavy, making it easy to wear on a night out.",
     love=[("Lives up to its name", "a warm, sensual amber-sandalwood base designed to draw people in."),
           ("Spice with polish", "pink pepper and cardamom give a lively start without feeling sharp."),
           ("Perfect for nights out", "its cosy oriental-woody character suits dates, dinners and cooler evenings."),
           ("Generous 100ml", "a big bottle for an easy-going signature scent, and a dependable gift.")],
     faqs=[("How is Seductive Homme different from Seductive Homme Blue or Noir?", "This is the original 2011 Seductive Homme eau de toilette with its warm oriental-woody character. Seductive Homme Blue, Noir and Red are separate fragrances with their own scents."),
           ("Is Seductive Homme a good everyday fragrance?", "It is versatile enough for daytime, but its warm amber-woody base really comes alive in the evening and in cooler months."),
           ("What does Seductive Homme smell like?", "Spicy and fresh at first with pink pepper, mandarin and cardamom, then softly floral and green, finishing warm and woody with amber and sandalwood.")],
     note="EAN 0085715005014 not found online (stockfile also lists 0085715320315, 3607340427541). Men's EDT 100ml = Chemist Warehouse AU + TJ Hughes + Notino UK + Tendance. "
          "Notes = TJ Hughes + Notino + CW (identical pyramid: pink pepper, mandarin, cardamom / orchid, violet leaf, vetiver / amber, sandalwood, patchouli, musk); Tendance pyramid adds Peruvian pepper. "
          "2011 = TJ Hughes + Notino. Oriental woody = TJ Hughes + Notino + Tendance; CW adds fougère. Store already has Seductive Homme EDT 150ml (other size, not a duplicate). "
          "No Safety Gate alert found for Seductive Homme (Guess alerts found only for Dare, Night Access and by Marciano EDP). Men = supplier + sources.",
     seo_t="Guess Seductive Homme Eau de Toilette 100ml – Men's Oriental Woody",
     seo_d="Shop Guess Seductive Homme 100ml Eau de Toilette for men. A warm oriental woody scent with pink pepper, cardamom, amber and sandalwood. Free UK delivery.",
     of=["Oriental", "Woody", "Spicy"], fr=["Spicy", "Woody", "Sandalwood"], pname="Seductive Homme Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Sexy Skin Solar Warmth Fragrance Mist 250ml
frag(bc="0085715326973", vendor="Guess", title="Guess Sexy Skin Solar Warmth Fragrance Mist 250ml", gender="Women", size="250", price="17.49", qty=1,
     pyr=[("Top", "Mandarin, Orange Davana, Coconut, Pink Pepper"), ("Heart", "Peach Blossom, Sambac Jasmine, Orange Hibiscus, Frangipani"), ("Base", "Sandalwood, Vanilla Orchid, Musk, Seaweed")],
     family="Floral · Fruity · Solar", best_for="Sunny days, holidays and quick refreshes – spring and summer especially",
     hook="A sun-kissed holiday mist – juicy mandarin and coconut over peach blossom and frangipani, with a warm vanilla-sandalwood glow.",
     opening="Guess Sexy Skin Solar Warmth Fragrance Mist 250ml is a light, floral-fruity body mist for women from the Guess Sexy Skin collection, made to evoke sun-drenched days. "
             "It opens with a bright mix of mandarin, orange davana and creamy coconut, with a touch of pink pepper. "
             "The heart is soft and tropical, with peach blossom, sambac jasmine, orange hibiscus and frangipani. "
             "It settles on sandalwood, vanilla orchid, musk and a salty hint of seaweed for a warm, skin-like finish – the 'solar warmth' of the name. "
             "As a fragrance mist it is lighter than an eau de toilette, so it is made to be sprayed generously and refreshed through the day.",
     love=[("Holiday mood any day", "coconut, frangipani and warm vanilla bring a sunny, beachy feel."),
           ("Light and generous", "a 250ml mist to spritz freely after showers, at the gym or before going out."),
           ("Soft, glowing finish", "sandalwood, musk and vanilla orchid leave a warm veil rather than a heavy perfume trail."),
           ("Fun little gift", "an affordable treat for anyone who loves summery, tropical scents.")],
     faqs=[("How should I apply Solar Warmth Fragrance Mist?", "Hold it about 13cm (5 inches) from your skin and spray pulse points, or spray in front of you and walk through the mist. Don't rub it in. Avoid the eyes and broken or sensitive skin."),
           ("Does it smell like suncream?", "It has a sunny, coconut-tinged warmth, but with mandarin, peach blossom and frangipani it reads as a fruity-floral holiday scent rather than suncream."),
           ("How long does a fragrance mist last?", "A mist is lighter than an eau de toilette, so it gives a softer, shorter-lived scent – reapply through the day or layer it to make it last.")],
     note="EAN 0085715326973 = Glam4u GR (SKU 085715326973, Solar Warmth Fragrance Mist 250ml). 250ml mist = Chemist Warehouse NZ + Glam4u + Ferwer + Cosmetify; 8.4 fl oz = Walmart. "
          "Notes = Chemist Warehouse NZ + Ferwer + Glam4u (identical pyramid; McGrocer confirms orange, coconut / peach blossom, orange hibiscus / sandalwood, vanilla orchid). Cosmetify (Perfume Click) lists a different pyramid – not used. "
          "Floral-fruity = CW NZ + McGrocer + Ferwer; 'sun-drenched' = McGrocer; how to use = McGrocer + CW NZ; warnings = CW NZ. Supplier form 'Body Spray', titled Fragrance Mist as on the pack; filed under Fragrances with body-mist taxonomy hb-3-2-8-1. "
          "No Safety Gate alert found. Women = supplier + sources.",
     seo_t="Guess Sexy Skin Solar Warmth Fragrance Mist 250ml – Women's Floral",
     seo_d="Shop Guess Sexy Skin Solar Warmth Fragrance Mist 250ml for women. A sunny floral-fruity mist with mandarin, coconut, frangipani and vanilla.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Vanilla", "Sandalwood"], pname="Sexy Skin Solar Warmth Fragrance Mist",
     conc="Fragrance Mist", concl="Fragrance Mist", abbr="Fragrance Mist", volume="250ml / 8.4 fl oz")
P[-1]["cat"] = TAXON["body-mist"]
P[-1]["desc"] = P[-1]["desc"].replace("Fragrance Mist (Fragrance Mist)", "Fragrance Mist")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d13")
