import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# 1 French Avenue Divin Asylum (supplier Men; retailers sell it unisex)
t = "French Avenue Divin Asylum Eau de Parfum 100ml"
FS("6291108326190", "French Avenue", t, "Men", "100", "31.49", 1,
   [("Top", "Grapefruit, Bergamot, Lemon, Lime, Thyme, Galbanum, Wormwood"),
    ("Heart", "Rose, Jasmine, Pink Pepper, Blackcurrant, Apple, Juniper, Cedar, Vetiver, Lily of the Valley"),
    ("Base", "Vanilla, Amber, Leather, Benzoin, Incense")],
   "Citrus · Aromatic · Woody", "Daytime, office and warm weather; spring and summer",
   "A sharp, sunlit burst of grapefruit, lime and herbs that settles onto leather, incense and vanilla.",
   "French Avenue Divin Asylum Eau de Parfum 100ml is a fresh aromatic fragrance for men from French Avenue, the Paris-styled line of the UAE house Fragrance World. It opens with a big, zesty spray of grapefruit, lemon, lime and bergamot, given a green, herbal bite by thyme, galbanum and wormwood. As it warms, a crisp middle of juniper, cedar and vetiver is softened by rose, jasmine, apple and blackcurrant, with pink pepper for sparkle. The dry-down is smoother and darker than the opening suggests: leather, incense and benzoin wrapped in amber and vanilla.",
   [("Clean, confident opening", "a citrus-and-herb rush that feels like a fresh shirt and a cold shower."),
    ("More than a citrus", "leather and incense in the base give it a grown-up depth that lasts beyond the first hour."),
    ("Easy to wear", "bright enough for the office and summer days, polished enough for evenings."),
    ("Generous size", "a full 100ml Eau de Parfum for everyday use.")],
   [("What does Divin Asylum smell like?", "Like freshly cut grapefruit and lime with crushed herbs at first, then a crisp, green, gently fruity middle, and finally a soft trail of leather, incense and vanilla on the skin."),
    ("Can women wear Divin Asylum?", "It is presented as a men's fragrance, but its fresh citrus-aromatic style is often worn as unisex and suits anyone who enjoys bright, herbal scents with a soft leather finish."),
    ("When is it best worn?", "It shines on warm days, at work and in spring and summer, when the citrus opening feels at its brightest. The leather and vanilla base keeps it smooth into the evening.")],
   "Notes: only notes found in 2+ of Emirates Oud UK, ArabicParfums, Almanaar UK, eBay (cypress/cypriol and labdanum left out – one source each). EAN matched on Walmart + eBay ('Fragrance World Unisex Divin Asylum EDP 3.38 oz'). Family citrus/aromatic woody (Emirates Oud, ArabicParfums). GENDER: supplier Men kept; Walmart, eBay, ArabicParfums sell it as unisex. 'Inspired by Elysium' only weakly sourced – left out. Title drops 'Paris' (brand line is French Avenue)." + AW,
   "French Avenue Divin Asylum Eau de Parfum 100ml – Men's Citrus Aromatic",
   "Shop French Avenue Divin Asylum 100ml Eau de Parfum for men. A citrus aromatic scent with grapefruit, leather and vanilla. Free UK delivery over £40.",
   ["Citrus", "Aromatic", "Woody"], ["Citrus", "Fresh", "Woody"], "Divin Asylum", **EDP)

# 2 French Avenue Francique 63.55
t = "French Avenue Francique 63.55 Eau de Parfum 100ml"
FS("6290360370774", "French Avenue", t, "Unisex", "100", "27.49", 2,
   [("Top", "Cardamom, Black Tea, Fig"), ("Heart", "Iris"), ("Base", "Sandalwood, Tonka Bean")],
   "Woody · Oriental · Powdery", "Evenings and cooler months; autumn and winter",
   "A smooth, creamy scent of black tea and cardamom over powdery iris and sandalwood.",
   "French Avenue Francique 63.55 Eau de Parfum 100ml is a unisex woody fragrance from French Avenue, part of the UAE house Fragrance World. It opens with an aromatic swirl of cardamom and smoky black tea, softened by the milky green sweetness of fig. Iris then brings a cool, powdery, slightly grey elegance to the heart, before the scent settles into a creamy, comforting base of sandalwood and tonka bean.",
   [("Quietly sophisticated", "tea, iris and sandalwood give it a calm, refined feel rather than a loud one."),
    ("Creamy comfort", "tonka and sandalwood make the dry-down soft and close to the skin, like a cashmere jumper."),
    ("Shareable", "a unisex scent that suits anyone who likes powdery, woody fragrances."),
    ("A thoughtful gift", "an unusual, grown-up scent for someone who has everything in their collection.")],
   [("What does Francique 63.55 smell like?", "Spiced tea with a touch of fig at first, then a soft, powdery iris, drying down to warm, creamy sandalwood and tonka. Think of a quiet, cosy room rather than a bright, fresh burst."),
    ("Is it for men or women?", "It is unisex. Its powdery iris and creamy woods are worn by both men and women."),
    ("When should I wear it?", "Its soft, warm character suits autumn and winter, evenings and relaxed weekends, and it is subtle enough for the office too.")],
   "Notes: sources disagree on the full pyramid – only notes agreed by Parfumo + Bjutip (top also MyPerfumeShop UK) listed. EAN matched on Bjutip ('French Avenue Francique 63.55 EDP U 100 ml') + eBay. Family woody-creamy (Parfumo) / oriental woody (Bjutip). Unisex. Gris Charnel inspiration only from MyPerfumeShop + Parfumo users – left out." + AW,
   "French Avenue Francique 63.55 Eau de Parfum 100ml – Unisex Woody",
   "Shop French Avenue Francique 63.55 100ml Eau de Parfum, unisex. A creamy woody scent with tea, cardamom, iris and sandalwood. Free UK delivery over £40.",
   ["Woody", "Oriental", "Powdery"], ["Woody", "Sandalwood", "Spicy"], "Francique 63.55", **EDP)

# 3 Karl Lagerfeld Ikonik Absolu Pour Femme gift set (EAN unmatched)
t = "Karl Lagerfeld Ikonik Absolu Pour Femme Eau de Parfum 60ml Gift Set"
FS("3386460168571", "Karl Lagerfeld", t, "Women", "60", "46.49", 5,
   [("Top", "Cherry"), ("Heart", "Peony, Jasmine"), ("Base", "Musk")],
   "Floral · Fruity · Gourmand", "Evenings, dates and gifting; autumn and winter",
   "A juicy, playful floral of dark cherry, peony and jasmine on a soft musk base.",
   "Karl Lagerfeld Ikonik Absolu Pour Femme Eau de Parfum 60ml Gift Set is a women's fragrance set featuring Karl Ikonik Absolu, a richer take on the Karl Ikonik scent. It opens with a ripe, glossy cherry that gives the fragrance its sweet, slightly gourmand edge. Peony and jasmine bloom in the heart, adding a bright, feminine floral side, and the scent settles into a soft, skin-like musk. As an 'Absolu', it is a deeper, more indulgent interpretation of the original Ikonik.",
   [("Ready to give", "a full-size 60ml Eau de Parfum and a 7.5ml travel size presented together."),
    ("Take it with you", "the small spray fits in a handbag for top-ups on the go."),
    ("Sweet but polished", "juicy cherry and soft florals feel fun, while the musk keeps it elegant."),
    ("Designer style", "Karl Lagerfeld's Ikonik line, with a striking bottle on the dressing table.")],
   [("What's in the set?", "Karl Ikonik Absolu Pour Femme Eau de Parfum 60ml and a 7.5ml Eau de Parfum travel spray."),
    ("What does Ikonik Absolu Pour Femme smell like?", "Like ripe cherries tucked into a bouquet of peony and jasmine, finishing soft and musky on the skin – sweet, floral and a little indulgent."),
    ("Is it a good gift?", "Yes. It comes as a ready-made set with a travel size, making it an easy present for birthdays or Christmas for anyone who enjoys fruity florals.")],
   "NEEDS REVIEW: EAN 3386460168571 not found online (Homme set 3386460168588 matched on Boozt, so this is plausibly the Femme Absolu set) – please check the box: set contents (60ml + 7.5ml) and Absolu vs the older non-Absolu Ikonik Pour Femme set. Concentration: supplier says EDP, but the brand sells standalone Ikonik Absolu as 'Parfum' – please check carton wording. Notes agreed by NST, Glam4u, Lyko, brand site (cherry / peony, jasmine / musk only; vanilla, mandarin, pink pepper single-source – left out). Floral fruity gourmand (brand site, Lyko). Women." + AW,
   "Karl Lagerfeld Ikonik Absolu Pour Femme EDP 60ml Gift Set – Women's",
   "Shop Karl Lagerfeld Ikonik Absolu Pour Femme 60ml Eau de Parfum gift set with 7.5ml travel spray. A fruity floral with cherry, peony and musk.",
   ["Floral", "Fruity", "Gourmand"], ["Fruity", "Floral", "Jasmine"], "Karl Ikonik Absolu Pour Femme Gift Set",
   status="needs-review",
   extra_blocks=[("What's Inside", ul(["Karl Ikonik Absolu Pour Femme Eau de Parfum 60ml", "Karl Ikonik Absolu Pour Femme Eau de Parfum 7.5ml travel spray"]))],
   volume="60ml + 7.5ml Eau de Parfum", **EDP)

# 4 Karl Lagerfeld Ikonik Absolu Pour Homme gift set
t = "Karl Lagerfeld Ikonik Absolu Pour Homme Eau de Parfum 60ml Gift Set"
FS("3386460168588", "Karl Lagerfeld", t, "Men", "60", "46.49", 5,
   [("Top", "Cardamom, Pink Pepper, Orange Blossom"), ("Heart", "Cedar, Pineapple, Sage"), ("Base", "Amber, Vanilla")],
   "Woody · Spicy", "Evenings and nights out; autumn and winter",
   "A warm, spicy woody scent: cardamom and pink pepper, a twist of pineapple, and smooth amber and vanilla.",
   "Karl Lagerfeld Ikonik Absolu Pour Homme Eau de Parfum 60ml Gift Set is a men's fragrance set built around Karl Ikonik Absolu Pour Homme, the deeper, more intense version of Karl Ikonik for men. Cardamom and pink pepper give it a warm, spicy start, lifted by a touch of orange blossom. The heart pairs dry cedar and aromatic sage with an unexpected juicy note of pineapple, and the base turns rich and rounded with amber and vanilla – the 'Absolu' depth that makes it ideal for evenings.",
   [("Two sizes in one box", "a 60ml Eau de Parfum for home and a 7.5ml travel spray for the gym bag or jacket pocket."),
    ("Warm and modern", "spice, woods and a hint of fruit feel current without being sweet."),
    ("Made for the evening", "the amber-vanilla base gives a smooth, lasting trail for nights out."),
    ("Easy gift", "a designer set that is ready to give for birthdays, Father's Day or Christmas.")],
   [("What's in the set?", "Karl Ikonik Absolu Pour Homme Eau de Parfum 60ml and a 7.5ml Eau de Parfum travel spray."),
    ("How is it different from the original Karl Ikonik Pour Homme?", "Absolu is the deeper, more intense version: warmer spices up front and a richer amber and vanilla base, for a scent that feels more evening-ready."),
    ("When is it best worn?", "Its spicy, woody warmth suits cooler months, evenings and special occasions, though it is smooth enough for everyday wear in autumn and winter.")],
   "EAN 3386460168588 matched on Boozt ('Ikonik Pour Homme Gift Set': Ikonik Absolu Man EDP 60 ml + 7.5 ml); Lyko lists the same set (EDP 60ml + 7.5ml). Notes agreed by NST, Glam4u, ScentAdvice (consistent with Lyko/Boozt). Woody spicy (NST, Lyko, Boozt, Glam4u). Standalone Absolu is sold as 'Parfum'; the set listings say EDP – supplier EDP kept. Men." + AW,
   "Karl Lagerfeld Ikonik Absolu Pour Homme EDP 60ml Gift Set – Men's",
   "Shop Karl Lagerfeld Ikonik Absolu Pour Homme 60ml Eau de Parfum gift set with 7.5ml travel spray. A woody spicy scent with cardamom and amber.",
   ["Woody", "Spicy"], ["Woody", "Spicy", "Vanilla"], "Karl Ikonik Absolu Pour Homme Gift Set",
   extra_blocks=[("What's Inside", ul(["Karl Ikonik Absolu Pour Homme Eau de Parfum 60ml", "Karl Ikonik Absolu Pour Homme Eau de Parfum 7.5ml travel spray"]))],
   volume="60ml + 7.5ml Eau de Parfum", **EDP)

# 5 Lattafa Bade'e Al Oud Black Exposed
t = "Lattafa Bade'e Al Oud Black Exposed Eau de Parfum 100ml"
FS("6298043160049", "Lattafa", t, "Unisex", "100", "35.99", 4,
   [("Top", "Olibanum, Toffee, Pink Pepper"), ("Heart", "Iris, Cocoa, Healingwood"), ("Base", "Vanilla, Labdanum, Edenolide")],
   "Amber · Woody · Gourmand", "Evenings and cold weather; autumn and winter",
   "A dark, smoky gourmand of frankincense, toffee and cocoa melting into vanilla and labdanum.",
   "Lattafa Bade'e Al Oud Black Exposed Eau de Parfum 100ml is a unisex amber-woody fragrance from the Dubai house Lattafa and a darker addition to its Bade'e Al Oud line. It opens with smoky olibanum (frankincense) against sticky toffee and a prickle of pink pepper. The heart turns rich and velvety with cocoa and powdery iris, supported by modern woods, and the base is a deep, resinous mix of vanilla and labdanum. Rather than a raw oud, it delivers the line's dark, opulent mood through smoke, resin and sweet, burnt-sugar warmth.",
   [("Smoke meets sweetness", "incense and toffee make an addictive contrast from the first spray."),
    ("Rich and velvety", "cocoa, iris and vanilla give it a luxurious, dessert-like depth."),
    ("Statement scent", "a bold, enveloping fragrance for evenings and special occasions."),
    ("For everyone", "a unisex scent for anyone who loves dark, warm fragrances.")],
   [("Does it smell strongly of oud?", "Not in a traditional, animalic way. Its darkness comes from smoky frankincense, labdanum resin and modern woods, sweetened with toffee, cocoa and vanilla."),
    ("What does Black Exposed smell like?", "Like incense smoke drifting over caramelised toffee and dark chocolate, settling into a warm, resinous vanilla."),
    ("When is it best worn?", "It is at its best on cold evenings in autumn and winter. A little goes a long way, so it suits nights out and special occasions.")],
   "EAN matched on Jomashop ('Lattafa Unisex Bade'e Al Oud Black Exposed EDP 3.4 oz'). Notes agreed tier for tier by Ferwer + Intense Oud (Perfume.com generic pyramid ignored). Family: oriental-amber (Ferwer), woody gourmand (Intense Oud). Unisex. Launch year single-source – left out." + AW,
   "Lattafa Bade'e Al Oud Black Exposed Eau de Parfum 100ml – Unisex Amber",
   "Shop Lattafa Bade'e Al Oud Black Exposed 100ml Eau de Parfum, unisex. A smoky amber gourmand with olibanum, toffee, cocoa, iris and warm vanilla.",
   ["Oriental", "Woody", "Gourmand"], ["Oriental", "Vanilla", "Woody"], "Bade'e Al Oud Black Exposed", **EDP)

# 6 Lattafa Habik for Men
t = "Lattafa Habik for Men Eau de Parfum 100ml"
FS("6290360598864", "Lattafa", t, "Men", "100", "28.49", 4,
   [("Top", "Cardamom, Pepper, Artemisia, Bergamot"), ("Heart", "Sage, Lavender, Cinnamon"),
    ("Base", "Sandalwood, Patchouli, Tonka Bean, Amberwood, Musk")],
   "Woody · Aromatic · Spicy", "Everyday wear, office and evenings; autumn and winter",
   "A bold, aromatic scent of cardamom, lavender and cinnamon over sandalwood and tonka.",
   "Lattafa Habik for Men Eau de Parfum 100ml is a woody aromatic fragrance for men from the Dubai house Lattafa. It opens with a spicy, herbal lift of cardamom, pepper and artemisia, brightened by bergamot. The heart is classic and barbershop-clean, with sage and lavender warmed by cinnamon. It dries down to a smooth, masculine base of sandalwood, patchouli, amberwood and musk, with tonka adding a soft sweetness.",
   [("Classic with a twist", "lavender and sage feel familiar and clean, while cardamom and cinnamon add warmth."),
    ("Versatile", "smart enough for work, warm enough for evenings out."),
    ("Smooth finish", "sandalwood and tonka leave a soft, comforting trail."),
    ("Great value", "a full 100ml Eau de Parfum from one of the best-known Middle Eastern houses.")],
   [("What does Habik for Men smell like?", "Fresh spice and herbs at first, then a clean lavender and sage heart with a hint of cinnamon, finishing warm and woody with sandalwood and tonka."),
    ("Is there a women's version?", "Yes, Lattafa also makes Habik for Women, which is a different fragrance. This listing is Habik for Men."),
    ("When is it best worn?", "It suits everyday wear all year, and its spicy, woody warmth makes it especially good in autumn and winter.")],
   "EAN matched on Superdrug ('Lattafa Habik for Men Eau de Parfum 100ml') + Gush. Notes agreed by Superdrug, Scento, Emirates Oud UK (Gush lists a different pyramid – ignored). Woody aromatic (Scento, Emirates Oud). Men." + AW,
   "Lattafa Habik for Men Eau de Parfum 100ml – Men's Woody Aromatic",
   "Shop Lattafa Habik for Men 100ml Eau de Parfum. A woody aromatic fragrance with cardamom, lavender, cinnamon and sandalwood. Free UK delivery over £40.",
   ["Woody", "Aromatic", "Spicy"], ["Woody", "Spicy", "Lavender"], "Habik for Men", **EDP)

# 7 Lattafa Velvet Rose
t = "Lattafa Velvet Rose Eau de Parfum 100ml"
FS("6291108737101", "Lattafa", t, "Unisex", "100", "23.49", 5,
   [("Top", "Patchouli, Rose"), ("Heart", "Labdanum, Musk"), ("Base", "Amber, Musk")],
   "Floral · Woody · Amber", "Evenings and special occasions; autumn and winter",
   "A deep, velvety rose wrapped in earthy patchouli, warm labdanum and amber.",
   "Lattafa Velvet Rose Eau de Parfum 100ml is a unisex floral-woody fragrance from Lattafa's Velvet Collection. Rose and patchouli open together, so the flower is dark and earthy from the start rather than light and powdery. Resinous labdanum and soft musk build a plush, velvety heart, and the scent settles into a warm, glowing base of amber and musk. The name sums it up: a rose with a soft, textured, velvet finish.",
   [("A grown-up rose", "earthy patchouli and resin take rose away from soapy and into rich, modern territory."),
    ("Soft and warm", "amber and musk give it a cosy, skin-close glow."),
    ("Not just for women", "a unisex rose that men can wear just as well."),
    ("Simple and elegant", "a short, focused pyramid that lets the rose shine.")],
   [("What does Velvet Rose smell like?", "A deep red rose rubbed with earthy patchouli, warmed by resin and amber, with a soft musk that lingers on clothes."),
    ("Can men wear Velvet Rose?", "Yes. It is a unisex fragrance, and the patchouli, labdanum and amber give the rose a darker, woody side that suits men as well as women."),
    ("When is it best worn?", "Its warm, rich character is at its best on autumn and winter evenings and at special occasions.")],
   "EAN matched on Superdrug ('Lattafa Velvet Rose Eau de Parfum 100ml', unisex). Notes agreed by Superdrug + Parfumo (Emirates Oud lists a different pyramid and women – ignored). Floral (Superdrug), floral-woody (Parfumo). Unisex." + AW,
   "Lattafa Velvet Rose Eau de Parfum 100ml – Unisex Floral Woody",
   "Shop Lattafa Velvet Rose 100ml Eau de Parfum, unisex. A rich floral woody fragrance with rose, patchouli, labdanum and amber. Free UK delivery over £40.",
   ["Floral", "Woody", "Oriental"], ["Rose", "Floral", "Woody"], "Velvet Rose", **EDP)

# 8 Lattafa Sheikh Al Shuyukh Luxe Edition
t = "Lattafa Sheikh Al Shuyukh Luxe Edition Eau de Parfum 100ml"
FS("6291106063981", "Lattafa", t, "Unisex", "100", "23.49", 5,
   [("Top", "Rose, Saffron"), ("Heart", "Caramel, Patchouli"), ("Base", "Vanilla, Amber, Woody Notes")],
   "Oriental · Spicy · Woody", "Evenings and cold weather; autumn and winter",
   "A rich, sweet oriental of saffron and rose melting into caramel, vanilla and amber.",
   "Lattafa Sheikh Al Shuyukh Luxe Edition Eau de Parfum 100ml is a unisex oriental fragrance from the Dubai house Lattafa. It opens with a warm, spicy glow of saffron wrapped around rose. The heart turns indulgent with golden caramel and earthy patchouli, and the base is deep and lingering: vanilla, amber and dry woods. As a 'Luxe Edition', it leans into opulence – rich, sweet and made to be noticed.",
   [("Opulent warmth", "saffron, caramel and amber create a rich, glowing trail."),
    ("Sweet with depth", "patchouli and woods stop the caramel and vanilla from feeling sugary."),
    ("Occasion scent", "made for evenings, celebrations and colder days."),
    ("Unisex", "worn by men and women who love warm, sweet oriental fragrances.")],
   [("Is this the same as Sheikh Al Shuyukh Final or Supreme?", "No. The Luxe Edition is its own fragrance in the Sheikh Al Shuyukh family, with a saffron-rose opening and a caramel, vanilla and amber character."),
    ("What does it smell like?", "Spiced saffron and rose first, then sweet caramel with an earthy patchouli edge, finishing warm and woody with vanilla and amber."),
    ("Is it for men or women?", "It is a unisex fragrance. Some retailers list it for men, but its sweet oriental style suits anyone.")],
   "EAN matched on Superdrug ('…Luxe Edition EDP 100ml', unisex) + Carrefour UAE (for men). Notes: two versions online – only notes in both listed (Superdrug/McGrocer vs Nahdi/Intense Oud UK); base wood called oud by one version, 'woody notes' by the other – 'Woody Notes' used. Cardamom, cinnamon, ambroxan single-version – left out. Oriental spicy (Nahdi), oriental woody (Carrefour). Unisex (Superdrug, Nahdi); Carrefour, Intense Oud say men – supplier Unisex kept." + AW,
   "Lattafa Sheikh Al Shuyukh Luxe Edition EDP 100ml – Unisex Oriental",
   "Shop Lattafa Sheikh Al Shuyukh Luxe Edition 100ml Eau de Parfum, unisex. A rich oriental fragrance with saffron, rose, caramel, patchouli and vanilla.",
   ["Oriental", "Spicy", "Woody"], ["Oriental", "Spicy", "Vanilla"], "Sheikh Al Shuyukh Luxe Edition", **EDP)

# 9 Lattafa Velvet Musk
t = "Lattafa Velvet Musk Eau de Parfum 100ml"
FS("6290360597294", "Lattafa", t, "Unisex", "100", "23.49", 2,
   [("Top", "Black Tea, White Musk"), ("Heart", "Iris, Vanilla"), ("Base", "Cedarwood, Coumarin, Amber")],
   "Musky · Powdery · Woody", "Everyday wear, office and relaxed evenings; all year",
   "A soft, clean musk with black tea and powdery iris over creamy vanilla and cedar.",
   "Lattafa Velvet Musk Eau de Parfum 100ml is a unisex musk fragrance from Lattafa's Velvet Collection. It opens with smooth white musk and a gently smoky black tea. The heart is soft and powdery, with iris and creamy vanilla, and it dries down to a cosy base of cedarwood, sweet, hay-like coumarin and amber. True to the name, the musk feels plush and velvety – a 'second skin' scent rather than a loud one.",
   [("Your skin but better", "a soft, clean musk that feels comforting and intimate."),
    ("Gently powdery", "iris and vanilla give it a cosmetic, cashmere-like softness."),
    ("Wear it anywhere", "quiet enough for the office, warm enough for evenings."),
    ("Easy to share", "a unisex scent that suits anyone who loves soft musks.")],
   [("What does Velvet Musk smell like?", "Fresh laundry-soft musk with a hint of black tea, turning powdery and creamy with iris and vanilla, then warm and woody with cedar and amber."),
    ("Is it a strong fragrance?", "It is a soft, skin-close musk rather than a loud scent. As an Eau de Parfum it wears well through the day, but it stays smooth and comfortable rather than overpowering."),
    ("Is it a good gift?", "Yes. Soft musks are easy to like, and its unisex, clean character makes it a safe choice for almost anyone.")],
   "EAN matched on Superdrug ('Lattafa Velvet Musk 100ml EDP Spray', unisex) + Lattafa USA (brand distributor). Notes agreed by Lattafa USA, Superdrug, Parfumo, Amsons UK. Family: woody aromatic (Lattafa USA, Amsons); sweet/creamy/powdery (Parfumo); 'soft, powdery, musky' (Superdrug). Unisex. Gris Charnel comparison only from Parfumo users – left out." + AW,
   "Lattafa Velvet Musk Eau de Parfum 100ml – Unisex Musky Powdery",
   "Shop Lattafa Velvet Musk 100ml Eau de Parfum, unisex. A soft musky fragrance with black tea, iris, vanilla and cedar. Free UK delivery over £40.",
   ["Musky", "Powdery", "Woody"], ["Vanilla", "Woody", "Floral"], "Velvet Musk", **EDP)

# 10 Maison Alhambra Avant Ruby
t = "Maison Alhambra Avant Ruby Eau de Parfum 100ml"
FS("6290362343134", "Maison Alhambra", t, "Women", "100", "22.99", 5,
   [("Top", "Black Cherry, Saffron, Pink Pepper"), ("Heart", "Rose, Peony, Violet, Cashmere Wood"),
    ("Base", "Musk, Ambroxan, Myrrh, Incense")],
   "Floral · Fruity · Oriental", "Evenings, dates and special occasions; autumn and winter",
   "A jewel-toned floral of black cherry and saffron, rose and violet, on a smoky musk and incense base.",
   "Maison Alhambra Avant Ruby Eau de Parfum 100ml is a fruity floral oriental fragrance for women from the Dubai house Maison Alhambra. Ruby-dark black cherry opens it, spiced with saffron and pink pepper. The heart is a soft bouquet of rose, peony and violet, cushioned by smooth cashmere wood. In the base, musk and ambroxan add a clean glow, while myrrh and incense bring a gently smoky, resinous depth – the rich, deep red mood the 'Ruby' name suggests.",
   [("Rich and romantic", "dark cherry and rose give it a lush, deep-red character."),
    ("Smoky elegance", "myrrh and incense add sophistication to the sweet fruit and florals."),
    ("Evening ready", "made for date nights, dinners and celebrations."),
    ("Affordable luxury", "a full 100ml Eau de Parfum with a high-end feel.")],
   [("What does Avant Ruby smell like?", "Juicy black cherry with a warm spice of saffron and pink pepper, then a soft rose, peony and violet bouquet, finishing musky and lightly smoky with myrrh and incense."),
    ("Is it sweet?", "It is fruity and floral rather than sugary. The cherry gives sweetness up front, but the incense, myrrh and musk keep the dry-down elegant and grown-up."),
    ("When is it best worn?", "Its deep, warm character suits evenings and the cooler months, and it makes a lovely gift for someone who likes fruity florals with depth.")],
   "EAN matched on Target + Triple Traders ('Avant Ruby EDP 100ml / 3.4oz'). Notes: two versions online – pyramid used is the full version agreed by FilledWithBarakah UK + ArabicParfums (Target/Triple Traders version adds neroli, raspberry – single version, left out). Oriental floral (ArabicParfums), fruity-floral oriental (FilledWithBarakah). Women. Creed Carmina inspiration only from Triple Traders – left out." + AW,
   "Maison Alhambra Avant Ruby Eau de Parfum 100ml – Women's Fruity Floral",
   "Shop Maison Alhambra Avant Ruby 100ml Eau de Parfum for women. A fruity floral oriental scent with black cherry, saffron, rose, violet and incense.",
   ["Floral", "Fruity", "Oriental"], ["Fruity", "Floral", "Rose"], "Avant Ruby", **EDP)

write_outputs()
