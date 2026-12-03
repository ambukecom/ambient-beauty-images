import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Medicube Red Acne Body Peeling Shot (Bath & Body, not a fragrance)
t = "Medicube Red Acne Body Peeling Shot 110g"
add(cat_name="Bath & Body", bc="8800240576233", title=t, vendor="Medicube", type="Bath & Body", gender="Unisex",
    cat=TAXON["body-scrub"], price="24.99", cmp=None, qty=5, form="Body Peeling Spray", size="110", unit="g",
    gpc=GPC["body-scrub"],
    tags=["Medicube", "Unisex", "Bath & Body", "Body Exfoliator", "Body Peel", "Red Acne", "Acne-Prone Skin", "Korean Skincare"],
    seo=("Medicube Red Acne Body Peeling Shot 110g – Exfoliating Body Spray",
         "Shop Medicube Red Acne Body Peeling Shot 110g. A rinse-off AHA, BHA, PHA and LHA body peel spray for acne-prone skin on the back, chest and shoulders."),
    mf={"age-group": ["Adults"], "product-form": ["Spray"]},
    desc=std_body(
        "A spray-on acid peel for the body that smooths rough, bumpy skin and helps keep breakout-prone areas clear.",
        "Medicube Red Acne Body Peeling Shot 110g is a unisex exfoliating body spray from the Korean skincare brand Medicube, made for acne-prone skin on the back, chest, shoulders and buttocks. Instead of grains, it uses a blend of AHA, BHA, PHA and LHA acids (32%) that you spray onto dry skin, leave for one minute and rinse away. The acids loosen dead skin and help reduce clogged pores and excess oil, while niacinamide, centella asiatica and panthenol help keep skin calm.",
        [("Key Ingredients", ul([
            "<strong>AHA + BHA + PHA + LHA (32%):</strong> lactic, glycolic, salicylic, gluconolactone and capryloyl salicylic acids to exfoliate and clear pores",
            "<strong>Niacinamide:</strong> helps even out the look of skin tone",
            "<strong>Centella asiatica and tea tree:</strong> soothing botanicals for blemish-prone skin",
            "<strong>Panthenol and allantoin:</strong> help comfort skin after exfoliation"])),
         ("How to Use", ul([
            "Patch test first on the inner arm or behind the ear.",
            "<strong>Weekly peel:</strong> before showering, spray onto dry skin from 15–20cm, leave for 1 minute, then rinse thoroughly. Use 1–2 times a week.",
            "<strong>Everyday:</strong> spray 3–4 times onto a damp shower towel with your body wash.",
            "Avoid the eyes and broken or irritated skin; stop using if irritation occurs."]))],
        [("Brand", "Medicube"), ("Product Name", "Red Acne Body Peeling Shot"), ("Product Type", "Rinse-off exfoliating body spray"),
         ("Size", "110g"), ("Skin Type", "Oily, combination and acne-prone skin"), ("Gender", "Unisex"),
         ("Best For", "Back, chest, shoulders and buttocks; weekly body care routine")],
        [("No scrubbing needed", "a fine spray covers hard-to-reach areas like the back, and the acids do the exfoliating in one minute."),
         ("Smoother-feeling skin", "regular use helps soften rough, bumpy texture on the body."),
         ("Calming support", "niacinamide, centella and panthenol balance the acid blend."),
         ("Flexible routine", "use it as a weekly peel or a few sprays on a shower towel every day.")],
        [("How is it different from a body scrub?", "It has no grains. It is a chemical exfoliant: a spray of AHA, BHA, PHA and LHA acids that loosens dead skin and is rinsed off after a minute, so it is gentle on texture while working on clogged pores."),
         ("Can I use it on sensitive skin?", "Medicube lists sensitive skin among suitable types and the formula is low-irritation tested, but it is an acid peel with alcohol and essential oils, so always patch test first, avoid broken skin and expect a little temporary redness at first."),
         ("How often should I use it?", "As a peel, 1–2 times a week on dry skin before showering. For lighter daily care, spray 3–4 times onto a damp shower towel with your usual body wash.")]),
    note="Facts confirmed by 2+ sources (Medicube US, Stylekorean, W Cosmetics, Lila Beauty); EAN 8800240576233 matched on DODOSKIN. Rinse-off acid body peel spray (not a grain scrub). 'Do not use on broken skin' from W Cosmetics only – kept as a safety line. Unisex." + AW)

# 2 Arabiyat Prestige Nashwa
t = "Arabiyat Prestige Nashwa Eau de Parfum 100ml"
FS("6290102035626", "Arabiyat Prestige", t, "Unisex", "100", "36.99", 5,
   [("Top", "Bergamot, Grapefruit, Pink Pepper"), ("Heart", "Ginger, Physalis, Patchouli"), ("Base", "Amber, Vetiver, Musk")],
   "Citrus · Woody · Spicy", "Daytime wear all year, especially spring and summer",
   "A zesty, sparkling scent of grapefruit and pink pepper warmed by ginger and vetiver.",
   "Arabiyat Prestige Nashwa Eau de Parfum 100ml is a unisex citrus-woody fragrance from My Perfumes' Arabiyat Prestige line in the UAE. Bergamot and grapefruit open bright and juicy, lifted by a prickle of pink pepper. The heart turns warmer with ginger, tangy physalis (Cape gooseberry) and earthy patchouli, before it dries down to a clean, smooth base of amber, vetiver and musk.",
   [("Bright and easy", "a sparkling citrus opening that feels fresh the moment you spray it."),
    ("Something different", "the physalis and ginger heart gives it a tangy, spicy twist you don't find in every citrus scent."),
    ("Made to share", "a unisex balance of fresh and woody that suits anyone."),
    ("Lasting finish", "an Eau de Parfum that settles into a soft amber-vetiver trail.")],
   [("What does Nashwa smell like?", "Juicy grapefruit and bergamot with a pinch of pink pepper first, then a warm, slightly tangy middle of ginger and physalis, finishing on clean amber, vetiver and musk."),
    ("Is Nashwa for men or women?", "It is made as a unisex fragrance. Its citrus-woody character is worn by both men and women."),
    ("When is the best time to wear it?", "Its fresh citrus opening makes it ideal for daytime, work and warmer weather, while the amber and vetiver base keeps it smooth enough for year-round wear.")],
   "Notes agreed by brand site myperfumes.ae (UPC 6290102035626 matches), Parfumo and Almanaar. Family: brand 'citrusy, woody', Almanaar 'citrus, spicy'. Unisex (brand, Parfumo); Perfume.com/eBay sell it for men – supplier Unisex kept. Arabiyat Prestige is a My Perfumes (UAE) line." + AW,
   "Arabiyat Prestige Nashwa Eau de Parfum 100ml – Unisex Citrus Woody",
   "Shop Arabiyat Prestige Nashwa 100ml Eau de Parfum, unisex. A citrus woody scent with grapefruit, pink pepper, ginger, vetiver. Free UK delivery over £40.",
   ["Citrus", "Woody", "Spicy"], ["Citrus", "Spicy", "Woody"], "Nashwa", **EDP)

# 3 Armaf Club de Nuit Man EDT (EAN = Club de Nuit Man, not Intense)
t = "Armaf Club de Nuit Man Eau de Toilette 105ml"
FS("6294015151596", "Armaf", t, "Men", "105", "28.49", 5,
   [("Top", "Mandarin, Mint, Grapefruit"), ("Heart", "Cinnamon, Clove, Pepper, Ginger"), ("Base", "Amber, Patchouli, Spices, Leather")],
   "Spicy · Woody · Leather", "Evenings and cooler months; autumn and winter",
   "A cool, minty citrus opening that turns into warm cinnamon, clove and leather.",
   "Armaf Club de Nuit Man Eau de Toilette 105ml is a spicy, leathery fragrance for men from the Dubai house Armaf. It opens with a fresh flash of mandarin, grapefruit and mint, then quickly warms through a heart of cinnamon, clove, pepper and ginger. The dry-down is deep and masculine, with amber, patchouli, spices and a smooth leather accord.",
   [("Hot and cold contrast", "crisp mint and citrus give way to a heart of warming spices."),
    ("Grown-up finish", "leather, amber and patchouli give the base a confident, masculine depth."),
    ("Evening ready", "its spice and leather feel right for nights out and colder weather."),
    ("Generous bottle", "105ml of a classic from one of the best-known Dubai fragrance houses.")],
   [("Is this Club de Nuit Intense Man?", "No. This barcode is the original Club de Nuit Man Eau de Toilette, with a minty citrus opening and a spicy leather base. Club de Nuit Intense Man is a different fragrance."),
    ("What does Club de Nuit Man smell like?", "Fresh mandarin, grapefruit and mint at first, then warm cinnamon, clove, pepper and ginger, settling into amber, patchouli and leather."),
    ("How long does it last?", "As an Eau de Toilette it is lighter than an Eau de Parfum; expect a moderate wear that you can refresh during the day, with the spicy leather base lingering longest on skin and clothes.")],
   "EAN 6294015151596 = Armaf Club de Nuit Man EDT 105ml (Lyko and bjutip list it as 'Club de Nuit Man Enhanced EDT 105 ml'; Ansar Gallery 'Club De Nuit Man EDT 105ml') – title uses 'Club de Nuit Man' (supplier says 'Club De Nuit'). Notes identical on Lyko + bjutip. Family not stated by sources – derived from the confirmed notes (spicy, woody, leather). Men." + AW,
   "Armaf Club de Nuit Man Eau de Toilette 105ml – Men's Spicy Leather",
   "Shop Armaf Club de Nuit Man 105ml Eau de Toilette for men. A spicy leather scent with mandarin, mint, cinnamon, clove and amber. Free UK delivery over £40.",
   ["Spicy", "Woody", "Leather"], ["Spicy", "Citrus", "Woody"], "Club de Nuit Man", **EDT)

# 4 Atralia Equest Canter (barcode not found online)
t = "Atralia Equest Canter Eau de Parfum 100ml"
FS("0850051296118", "Atralia", t, "Unisex", "100", "29.49", 1,
   [("Top", "Green Coffee"), ("Heart", "Cedarwood, Tobacco, Vetiver"), ("Base", "Amber, Oud, Smoky Notes")],
   "Woody · Smoky · Aromatic", "Autumn and winter; evenings",
   "A smoky, woody scent of green coffee, tobacco and oud.",
   "Atralia Equest Canter Eau de Parfum 100ml is a unisex woody fragrance from Atralia's Equest collection. It opens on an unusual, slightly bitter note of green coffee, then moves into a dry heart of cedarwood, tobacco and vetiver. The base is dark and resinous, with amber, oud and smoky notes that give it a warm, fireside feel.",
   [("Unusual opening", "green coffee gives it a fresh-yet-bitter start that stands out from sweeter scents."),
    ("Smoky character", "tobacco, oud and smoky notes give real depth for those who like darker fragrances."),
    ("Wear it your way", "a unisex woody scent that suits anyone who enjoys smoke and wood."),
    ("Cold-weather comfort", "warm amber and woods feel cosy on autumn and winter evenings.")],
   [("What does Equest Canter smell like?", "A dry, slightly bitter green coffee note first, then cedarwood, tobacco and vetiver, finishing smoky and warm with amber and oud."),
    ("Is it sweet?", "No. It is a dry, woody and smoky fragrance rather than a sweet or gourmand one, with amber adding warmth rather than sugar."),
    ("Who is it for?", "It is a unisex fragrance, best suited to people who enjoy smoky, woody scents, especially in cooler weather.")],
   "NEEDS REVIEW (barcode): no web page found for 0850051296118 – please check the box. Name, 100ml EDP and notes agreed by Parfumo, TJ Hughes, FragranceNet and ArabicParfums (Perfume.com lists different notes – ignored as an outlier). Woody/smoky (Parfumo, FragranceNet, TJ Hughes). Launch year (2024) from one source only – left out. Unisex." + AW,
   "Atralia Equest Canter Eau de Parfum 100ml – Unisex Smoky Woody",
   "Shop Atralia Equest Canter 100ml Eau de Parfum, unisex. A smoky woody scent with green coffee, cedar, tobacco, oud and amber. Free UK delivery over £40.",
   ["Woody", "Aromatic"], ["Woody", "Oriental"], "Equest Canter", status="needs-review", **EDP)

# 5 Britney Spears Fantasy gift set
t = "Britney Spears Fantasy Eau de Parfum 50ml Gift Set with 236ml Body Mist"
FS("7640372090518", "Britney Spears", t, "Women", "50", "30.49", 5,
   [("Top", "Red Lychee, Golden Quince, Kiwi"), ("Heart", "Cupcake Accord, Jasmine, White Chocolate Orchid"), ("Base", "Creamy Musk, Orris Root, Sensual Woods")],
   "Gourmand · Fruity · Floral", "Everyday wear, dates and gifting; all year",
   "Sweet, playful and fruity: lychee and kiwi with a cupcake accord and white chocolate orchid.",
   "Britney Spears Fantasy Eau de Parfum 50ml Gift Set with 236ml Body Mist is a women's fragrance set built around the much-loved 2005 Fantasy scent. Juicy red lychee, golden quince and kiwi open it, a sweet heart of cupcake accord, jasmine and white chocolate orchid follows, and it settles into creamy musk, orris root and soft woods. The matching body mist lets you layer the scent or freshen up lightly through the day.",
   [("Ready to give", "a perfume and matching body mist presented together, so there is no wrapping guesswork."),
    ("Layer for longer wear", "spritz the mist after a shower and finish with the Eau de Parfum."),
    ("Fun and sweet", "a dessert-like, fruity scent that feels playful rather than heavy."),
    ("Two ways to wear it", "the mist gives a light veil for every day, the Eau de Parfum more presence for going out.")],
   [("What's in the set?", "Fantasy Eau de Parfum 50ml spray and Fantasy fragrance body mist 236ml."),
    ("What does Fantasy smell like?", "Like a sweet fruity dessert: red lychee, quince and kiwi, a cupcake and white chocolate orchid heart, and a creamy musk finish."),
    ("Is it a good gift?", "Yes. It is a ready-made set with a 50ml Eau de Parfum and a large 236ml body mist, ideal for birthdays and Christmas for anyone who likes sweet, fruity scents.")],
   "EAN 7640372090518 matched on Superdrug ('Britney Fantasy EDP 50ml & Mist 236ml'); Trolley lists the same set. Notes agreed by Superdrug, Notino UK, Tesco, Escentual. Family: Superdrug floral woody gourmand, Escentual gourmand, Notino fruity floral. 2005 launch (Notino + NST review). Not the Fantasy + Midnight Fantasy 2x50ml set (different EAN). Women." + AW,
   "Britney Spears Fantasy Eau de Parfum 50ml Gift Set – Women's Gourmand",
   "Shop Britney Spears Fantasy 50ml Eau de Parfum and 236ml Body Mist gift set for women. A sweet gourmand with lychee, kiwi, cupcake and musk.",
   ["Gourmand", "Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"], "Fantasy Gift Set",
   extra_blocks=[("What's Inside", ul(["Fantasy Eau de Parfum spray 50ml", "Fantasy fragrance body mist 236ml"]))],
   volume="50ml Eau de Parfum + 236ml body mist", **EDP)

# 6 Fragrance World Arabian Incense (size doubt)
t = "Fragrance World Arabian Incense Artisan Perfumery Eau de Parfum 100ml"
FS("6290360375021", "Fragrance World", t, "Unisex", "100", "25.49", 5,
   [("Top", "Incense, Cypress"), ("Heart", "Cedarwood, Patchouli, Guaiac Wood"), ("Base", "Amber, Benzoin")],
   "Woody · Oriental · Smoky", "Autumn and winter evenings",
   "Smoky incense and cypress over a deep bed of cedar, guaiac wood and amber.",
   "Fragrance World Arabian Incense Artisan Perfumery Eau de Parfum 100ml is a unisex woody oriental fragrance from the UAE house Fragrance World. True to its name, it opens with dry, smoky incense and green cypress. The heart is all woods – cedarwood, patchouli and smoky guaiac wood – and the dry-down is warm and resinous, with amber and benzoin softening the smoke.",
   [("Real incense character", "a smoky, temple-like opening that makes the name a promise kept."),
    ("Rich woods", "cedar, guaiac and patchouli give it a dark, dry depth."),
    ("Resinous warmth", "amber and benzoin round the smoke into a cosy finish."),
    ("Unisex appeal", "made for anyone who loves smoky, woody scents.")],
   [("Does it really smell of incense?", "Yes. Incense is the opening note, with cypress, and the smoky feel carries through the guaiac wood heart into the amber and benzoin base."),
    ("Is Arabian Incense for men or women?", "It is sold as unisex. Some retailers note that its smoky, woody profile is often worn by men, but it suits anyone who enjoys incense."),
    ("When is it best worn?", "Its warm, smoky character is at its best in autumn and winter and in the evening.")],
   "NEEDS REVIEW (size): bjutip lists EAN 6290360375021 as 'EDP U 80 ml' (its URL says 100 ml); Elryan, Orientfragance and Zaoud also say 80ml; no 100ml listing with this EAN found. Supplier 100ml kept – please check the box. Notes agreed by bjutip, Elryan, Zaoud (Orientfragance omits patchouli). Woody oriental (Elryan, Orientfragance). Inspiration (Larmes du Désert) only from Zaoud – left out. Unisex." + AW,
   "Fragrance World Arabian Incense Eau de Parfum 100ml – Unisex Woody",
   "Shop Fragrance World Arabian Incense Artisan Perfumery 100ml Eau de Parfum. A unisex woody oriental with smoky incense, cypress, cedar and amber.",
   ["Woody", "Oriental"], ["Woody", "Oriental"], "Arabian Incense Artisan Perfumery", status="needs-review", **EDP)

# 7 Fragrance World Imperium Intense
t = "Fragrance World Imperium Intense Eau de Parfum 100ml"
FS("6290360378817", "Fragrance World", t, "Unisex", "100", "23.99", 4,
   [("Top", "Bergamot, Grapefruit, Lime, Lavender, Rhubarb"),
    ("Heart", "Lily of the Valley, Orange, Tuberose, Apple, Vanilla, Blackcurrant"),
    ("Base", "Vetiver, Cedar, Dry Woods, Violet, Leather, Amber, Musk")],
   "Woody · Citrus · Fruity", "Daytime and office wear; spring and summer",
   "A bright, zesty scent of grapefruit, lime and rhubarb over blackcurrant, vetiver and cedar.",
   "Fragrance World Imperium Intense Eau de Parfum 100ml is a fresh woody fragrance from the UAE house Fragrance World, sold as unisex. A sparkling burst of bergamot, grapefruit and lime, sharpened by rhubarb and a touch of lavender, opens it. The heart turns fruity and floral with apple, blackcurrant, orange and lily of the valley, and the base is clean and woody, with vetiver, cedar, leather and musk. 'Intense' shows in its fuller, longer-lasting woody trail.",
   [("Polished freshness", "zesty citrus and rhubarb give an instant clean, confident lift."),
    ("Fruity depth", "apple and blackcurrant add juiciness without turning sweet."),
    ("Smart finish", "vetiver, cedar and leather make it feel tailored and sophisticated."),
    ("Great value", "a well-known designer style of scent in a 100ml Eau de Parfum.")],
   [("Is Imperium Intense like Roja Elysium?", "Several retailers say it is inspired by Roja Dove's Elysium Pour Homme Eau Intense. It shares that fresh citrus, fruity and woody style; it is Fragrance World's own fragrance, not the original."),
    ("Can women wear it?", "Yes. It is sold as unisex. Its citrus-woody profile leans masculine, so some shops file it under men, but anyone who likes fresh scents can wear it."),
    ("Is it good for the office?", "Yes. Its clean citrus and woody character feels smart and unobtrusive, making it a good daytime and work fragrance.")],
   "Notes agreed by bjutip (EAN match), arabicparfums, perfumenz, filledwithbarakah, ilmvatn. Inspired by Roja Elysium Pour Homme Eau Intense (arabicparfums, ilmvatn). Brand: bjutip's EAN page says French Avenue (sister house); all others Fragrance World – supplier brand kept. Unisex (bjutip, arabicparfums); perfumenz files it under men – supplier Unisex kept." + AW,
   "Fragrance World Imperium Intense Eau de Parfum 100ml – Unisex Woody",
   "Shop Fragrance World Imperium Intense 100ml Eau de Parfum, unisex. A fresh woody citrus scent with grapefruit, rhubarb, blackcurrant and vetiver.",
   ["Woody", "Citrus", "Fruity"], ["Citrus", "Fruity", "Woody"], "Imperium Intense", **EDP)

# 8 Fragrance World Star Men Nebula
t = "Fragrance World Star Men Nebula Eau de Parfum 100ml"
FS("6291108326442", "Fragrance World", t, "Men", "100", "22.99", 5,
   [("Top", "Fruity Notes, Orange, Bergamot"), ("Heart", "Whiskey, Malt, Patchouli, Coffee, Cedar"), ("Base", "Vanilla, Amber, Peat, Musk")],
   "Oriental · Woody · Gourmand", "Evenings, nights out; autumn and winter",
   "A boozy, gourmand scent of whiskey, malt and coffee over smoky peat and vanilla.",
   "Fragrance World Star Men Nebula Eau de Parfum 100ml is a warm oriental-woody fragrance for men from the UAE house Fragrance World. Orange, bergamot and fruity notes open it brightly before it turns rich and boozy, with whiskey, malt and coffee blended with patchouli and cedar. The dry-down is deep and comforting: vanilla, amber, musk and a smoky touch of peat.",
   [("Boozy and bold", "whiskey and malt give it a distinctive, grown-up warmth."),
    ("Gourmand comfort", "coffee and vanilla make it smooth and moreish."),
    ("Smoky edge", "peat in the base adds a whisky-cask smokiness."),
    ("Perfect for evenings", "rich enough for nights out and cold-weather wear.")],
   [("Is Star Men Nebula inspired by A*Men Pure Malt?", "Yes, retailers describe it as inspired by Mugler A*Men Pure Malt. It is Fragrance World's own take on that whiskey, coffee and vanilla style."),
    ("Does it really smell of whiskey?", "Yes. Whiskey and malt sit at the heart with coffee, and the peat in the base adds a smoky, cask-like finish."),
    ("When should I wear it?", "It is a warm, rich scent best suited to evenings, special occasions and the colder months.")],
   "UPC 6291108326442 matched on Tripletraders. Pyramid identical on Tripletraders, dubai-aroma, perfumeoriental (Alhussein/arabicparfums differ – not used). Oriental woody (Tripletraders, dubai-aroma). Inspired by Mugler A*Men Pure Malt (perfumeoriental, Tripletraders; arabicparfums agrees). Men." + AW,
   "Fragrance World Star Men Nebula Eau de Parfum 100ml – Men's Oriental",
   "Shop Fragrance World Star Men Nebula 100ml Eau de Parfum for men. A warm oriental woody scent with whiskey, malt, coffee, vanilla and amber.",
   ["Oriental", "Woody", "Gourmand"], ["Oriental", "Woody", "Vanilla"], "Star Men Nebula", **EDP)

# 9 French Avenue Diwani Rabat
t = "French Avenue Diwani Rabat Eau de Parfum 100ml"
FS("6290360376486", "French Avenue", t, "Unisex", "100", "39.49", 5,
   [("Top", "Grapefruit, Peach, Blackcurrant"),
    ("Heart", "Magnolia, Tuberose, Iris, Jasmine, Lily of the Valley, Amber"),
    ("Base", "Cedar, Patchouli, Birch, Vetiver, Sandalwood")],
   "Floral · Woody · Fruity", "Spring and summer; daytime and special occasions",
   "A lush white-floral bouquet with juicy peach and blackcurrant over cedar and sandalwood.",
   "French Avenue Diwani Rabat Eau de Parfum 100ml is a unisex floral-woody fragrance from the UAE house French Avenue. Grapefruit, peach and blackcurrant open it juicy and bright. The heart is a rich bouquet of magnolia, tuberose, jasmine, iris and lily of the valley warmed with amber, and the base brings structure with cedar, patchouli, birch, vetiver and creamy sandalwood.",
   [("Generous florals", "tuberose, jasmine and magnolia give a full, elegant bouquet."),
    ("Juicy lift", "peach and blackcurrant keep the opening fresh and fruity."),
    ("Woody backbone", "cedar, birch and sandalwood stop it from feeling too sweet."),
    ("Wear it your way", "a unisex scent that suits both fresh daytime and dressed-up wear.")],
   [("What does Diwani Rabat smell like?", "Bright grapefruit, peach and blackcurrant first, then a creamy white-floral heart of tuberose, jasmine and magnolia, drying down to smooth cedar, vetiver and sandalwood."),
    ("Is it very floral?", "The heart is a rich floral bouquet, but the fruity opening and the woody base keep it balanced, so it reads as floral-woody rather than purely flowery."),
    ("Is it a good gift?", "Yes. Its elegant fruity-floral character is easy to like, and as a unisex scent it suits a wide range of people.")],
   "EAN matched on bjutip and vanilla.sa (SKU). Notes agreed by bjutip, vanilla.sa, arabicparfums, filledwithbarakah. Floral woody fruity (arabicparfums, filledwithbarakah, vanilla.sa). Inspiration (Tiziana Terenzi Kirke/Tuttle) worded differently by the two sources – left out. Unisex." + AW,
   "French Avenue Diwani Rabat Eau de Parfum 100ml – Unisex Floral Woody",
   "Shop French Avenue Diwani Rabat 100ml Eau de Parfum, unisex. A fruity floral woody scent with juicy peach, tuberose, jasmine and creamy sandalwood.",
   ["Floral", "Woody", "Fruity"], ["Floral", "Fruity", "Jasmine"], "Diwani Rabat", **EDP)

# 10 French Avenue Lumière Garçon
t = "French Avenue Lumière Garçon Eau de Parfum 100ml"
FS("6290360375670", "French Avenue", t, "Unisex", "100", "31.99", 5,
   [("Top", "Black Pepper, Basil, Bergamot"), ("Heart", "Dates, Sage, Geranium"), ("Base", "Amber, Incense, Sandalwood")],
   "Amber · Woody · Spicy", "Evenings, autumn and winter",
   "Black pepper and basil over sweet dates, warmed by amber, incense and sandalwood.",
   "French Avenue Lumière Garçon Eau de Parfum 100ml is an amber-woody fragrance from the UAE house French Avenue, sold as unisex. Black pepper, basil and bergamot open it with a fresh, spicy-herbal sparkle. At the heart, sweet dates meet aromatic sage and geranium, and the dry-down is smooth and glowing, with amber, incense and sandalwood.",
   [("Spicy-fresh start", "black pepper and basil make the opening crisp and lively."),
    ("Sweet dates", "a soft, fruity sweetness that feels warm rather than sugary."),
    ("Glowing base", "amber, incense and sandalwood give a smooth, long-lasting trail."),
    ("Evening favourite", "its warmth suits dinners, nights out and cooler weather.")],
   [("What does Lumière Garçon smell like?", "Peppery and herbal at first, with basil and bergamot, then sweet dates with sage and geranium, settling into warm amber, incense and sandalwood."),
    ("Can women wear it?", "Yes. We list it as unisex. French Avenue's official store markets it for men, but its warm, sweet-spicy character suits anyone who likes amber scents."),
    ("Is it suitable for daytime?", "It can be worn by day in cooler months, but its amber and incense warmth really shines in the evening and in autumn and winter.")],
   "EAN matched on Tripletraders (UPC), bjutip and Carrefour UAE (French Avenue Official store). Notes agreed by all four (incl. arabicparfums). Amber woody (Carrefour), oriental (bjutip, arabicparfums). Inspiration (D&G The One Luminous Night) only from arabicparfums – left out. Gender: supplier Unisex kept (bjutip unisex); Carrefour/arabicparfums market it for men." + AW,
   "French Avenue Lumière Garçon Eau de Parfum 100ml – Unisex Amber Woody",
   "Shop French Avenue Lumière Garçon 100ml Eau de Parfum, unisex. A warm amber woody scent with black pepper, basil, dates, incense and sandalwood.",
   ["Oriental", "Woody", "Spicy"], ["Spicy", "Oriental", "Sandalwood"], "Lumière Garçon", **EDP)

write_outputs()
