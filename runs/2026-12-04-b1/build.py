import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Swiss Arabian Rose 01
t = "Swiss Arabian Rose 01 Eau de Parfum 50ml"
FS("6295124037931", "Swiss Arabian", t, "Unisex", "50", "48.99", 1,
   [("Top", "Lychee, Bergamot, Pink Pepper"), ("Heart", "Rose, Peony, Nutmeg"), ("Base", "Vanilla, Musk, Cashmere Wood")],
   "Floral · Fruity · Musky", "Everyday elegance, dates and celebrations; spring and early autumn",
   "A luminous, juicy rose lifted by lychee and pink pepper and softened with creamy vanilla musk.",
   "Swiss Arabian Rose 01 Eau de Parfum 50ml is a unisex rose fragrance from the Dubai house's Heritage Collection. It opens with a sparkle of juicy lychee, zesty bergamot and a gentle prickle of pink pepper. As it settles, a full-bodied rose blooms alongside soft peony and a warm thread of nutmeg, so the flower feels modern rather than old-fashioned. The dry-down is smooth and cosy, with vanilla, clean musk and cashmere wood leaving a soft, skin-like trail. True to its name, rose is the star from start to finish.",
   [("A rose that feels new", "fruity lychee and spice give the classic flower a bright, contemporary twist."),
    ("Soft and wearable", "the creamy vanilla-musk base keeps it gentle enough for daytime and close-up moments."),
    ("For anyone", "a unisex scent that suits rose lovers of every style."),
    ("Compact luxury", "a 50ml Eau de Parfum that slips easily into a bag and makes a thoughtful gift.")],
   [("What does Swiss Arabian Rose 01 smell like?", "Imagine a freshly cut rose with a juicy slice of lychee beside it: fruity and bright at first, then soft, petal-rich and slightly spicy, finishing with a warm, creamy vanilla and musk that sits close to the skin."),
    ("Can men wear Rose 01?", "Yes. It is made as a unisex fragrance, and the pink pepper, nutmeg and woody base give the rose enough depth to wear well on anyone."),
    ("Is Rose 01 too sweet for daytime?", "No. The sweetness comes mostly from fruit and a soft vanilla base, while bergamot and pepper keep it fresh, so it works at the office as well as in the evening.")],
   "EAN matched on Jomashop ('Swiss Arabian Unisex Rose 01 EDP 1.69 oz'). Notes agreed by Parfumo, JustMyLook, OrientFragance and Centrepoint (lychee, bergamot, pink pepper / rose, peony, nutmeg / vanilla, musk, cashmere wood); sources say 'Bulgarian rose' – written as rose. Heritage Collection, 2021 (Parfumo only). Unisex (Jomashop, Centrepoint, Parfumo); some retailers describe it in feminine terms." + AW,
   "Swiss Arabian Rose 01 Eau de Parfum 50ml – Unisex Floral Fragrance",
   "Shop Swiss Arabian Rose 01 50ml Eau de Parfum, a unisex fruity rose fragrance with lychee, peony and vanilla musk. Free UK delivery over £40.",
   ["Floral", "Fruity", "Musky"], ["Rose", "Fruity", "Vanilla"], "Rose 01", **EDP)

# 2 Tommy Summer 2025 (men)
t = "Tommy Hilfiger Tommy Summer 2025 Eau de Toilette 100ml"
FS("7640496670320", "Tommy Hilfiger", t, "Men", "100", "34.99", 5,
   [("Top", "Lemon, Cardamom"), ("Heart", "Rosemary, Solar Amber Accord"), ("Base", "Patchouli, Musk")],
   "Citrus · Aromatic · Woody", "Holidays, weekends and warm days; spring and summer",
   "A sun-soaked men's limited edition of zesty lemon, cool cardamom and a sunny amber glow.",
   "Tommy Hilfiger Tommy Summer 2025 Eau de Toilette 100ml is the limited summer edition of Tommy for men, inspired by the Miami sunshine. It bursts open with squeezed lemon and a cool, aromatic lift of cardamom. In the heart, herbal rosemary meets a warm solar amber accord that recalls skin after a day by the pool. It dries down to a relaxed base of earthy patchouli and clean musk – fresh, easy-going and made for long, bright days.",
   [("Holiday in a bottle", "zesty citrus and a sunny amber accord bring back the feeling of a beach break."),
    ("Limited edition style", "a green summer bottle with a palm-tree design and Miami Art Deco touches."),
    ("Effortless freshness", "light enough to spray before a barbecue, a festival or a weekend away."),
    ("Easy gift", "a fun, seasonal present for anyone who already loves the original Tommy.")],
   [("How is Tommy Summer 2025 different from the original Tommy?", "It is a limited edition with its own summer composition: lemon, cardamom and rosemary over a sunny amber, patchouli and musk base, rather than the original's lavender, mint and apple."),
    ("Is it good for hot weather?", "Yes. As a light Eau de Toilette with bright citrus and herbal notes, it is designed for warm days and stays pleasant in the heat."),
    ("Will it last all day?", "As an Eau de Toilette it is lighter than a parfum, so it is best enjoyed with a top-up spray later in the day, especially in summer heat.")],
   "Named variously as Tommy Summer Edition / Endless Summer 2025 / Tommy Boy Summer. EAN 7640496670320 matched on Magasin.se ('Tommy Endless Summer 100 ml EDT'), AmoBeleza, PerfectHair.ch (supplier stockfile also lists it). Notes agreed by PerfectHair, Magasin, AmoBeleza, ScentVerdict (lemon, cardamom / rosemary, solar amber / patchouli, musk); Solippy pyramid ignored. Green palm-tree bottle, Miami inspired (PerfectHair + AmoBeleza). Men." + AW,
   "Tommy Hilfiger Tommy Summer 2025 Eau de Toilette 100ml – Men's Citrus",
   "Shop Tommy Hilfiger Tommy Summer 2025 100ml Eau de Toilette for men. A limited-edition fresh citrus scent with lemon, cardamom, rosemary and amber.",
   ["Citrus", "Aromatic", "Woody"], ["Citrus", "Fresh", "Woody"], "Tommy Summer 2025", **EDT)

# 3 Valentino Donna Born in Roma 100ml
t = "Valentino Donna Born in Roma Eau de Parfum 100ml"
FS("3614272761445", "Valentino", t, "Women", "100", "104.49", 5,
   [("Top", "Bergamot, Blackcurrant"), ("Heart", "Jasmine Sambac, Jasmine Grandiflorum, Jasmine Tea"), ("Base", "Bourbon Vanilla, Cashmeran, Guaiac Wood")],
   "Floral · Oriental · Woody", "Evenings out, special occasions and city days; autumn and winter",
   "A couture floral-amber where a triple jasmine heart melts into warm bourbon vanilla and smoky woods.",
   "Valentino Donna Born in Roma Eau de Parfum 100ml is Valentino's signature women's fragrance, launched in 2019 and created by Amandine Clerc-Marie and Honorine Blanc. It opens with bright bergamot and a tart, juicy blackcurrant. The heart is a rich celebration of jasmine in three forms – radiant jasmine sambac, creamy jasmine grandiflorum and a delicate jasmine tea. It dries down into a warm, addictive base of bourbon vanilla, soft cashmeran and smoky guaiac wood, a modern floral-amber that feels both elegant and a little rebellious.",
   [("Statement bottle", "the studded, pyramid-shaped bottle pays tribute to the Valentino Rockstud and Roman architecture."),
    ("Modern couture feel", "a polished mix of fresh fruit, lush jasmine and warm vanilla that feels effortlessly chic."),
    ("Day to night", "radiant enough for daytime, warm and enveloping after dark."),
    ("A gift to impress", "a full 100ml of a designer favourite, perfect for birthdays, anniversaries and Christmas.")],
   [("What does Donna Born in Roma smell like?", "Like stepping out on a Roman evening: a tangy burst of blackcurrant and citrus, a cloud of creamy jasmine, then warm vanilla and smooth woods that linger softly on skin and clothes."),
    ("Is it a sweet perfume?", "It has a gourmand warmth from the bourbon vanilla, but the jasmine and smoky guaiac wood keep it sophisticated rather than sugary."),
    ("Is this the original Born in Roma Donna?", "Yes. This is the original Donna Born in Roma Eau de Parfum in the pink studded bottle, not one of the later flankers such as Coral Fantasy or Green Stravaganza.")],
   "EAN matched on Superdrug ('Valentino Born In Roma Donna EDP 100ml'), UPCitemDB and Jomashop – original Donna EDP, not a refill. Notes agreed by Superdrug, Next, Parfumo, ScentAdvice (brand site gives a simplified jasmine / cashmeran / vanilla pyramid). Launched 2019, perfumers Clerc-Marie & Blanc (Parfumo + ScentAdvice). Title uses the official name 'Donna Born in Roma' (supplier: 'Born in Roma'). Women." + AW,
   "Valentino Donna Born in Roma Eau de Parfum 100ml – Women's Floral",
   "Shop Valentino Donna Born in Roma 100ml Eau de Parfum for women. A floral amber fragrance with blackcurrant, jasmine, bourbon vanilla and guaiac wood.",
   ["Floral", "Oriental", "Woody"], ["Jasmine", "Vanilla", "Woody"], "Donna Born in Roma", **EDP)

# 4 Valentino Valentina 2025 50ml
t = "Valentino Valentina 2025 Eau de Parfum 50ml"
FS("3614274217124", "Valentino", t, "Women", "50", "46.99", 5,
   [("Top", "Strawberry, Bergamot"), ("Heart", "Jasmine Sambac, Patchouli"), ("Base", "Vanilla, Cedar")],
   "Floral · Fruity", "Daytime, brunches and romantic evenings; spring and summer",
   "A radiant fruity floral of ripe strawberry, sunny jasmine and a soft vanilla-cedar finish.",
   "Valentino Valentina 2025 Eau de Parfum 50ml is the 2025 edition of Valentina, Valentino's feminine fragrance for women. It opens with a sweet, ripe strawberry brightened by fresh bergamot. At its heart, white jasmine sambac blooms over a touch of earthy patchouli, giving the sweetness a grown-up edge. The fragrance settles into a smooth, gently woody base of vanilla and cedar – joyful, feminine and easy to love.",
   [("Joyful character", "juicy strawberry and bright jasmine make it a feel-good, smile-inducing scent."),
    ("Balanced sweetness", "patchouli and cedar stop the fruit from becoming sugary, keeping it polished."),
    ("Easy everyday luxury", "a 50ml designer Eau de Parfum that works from desk to dinner."),
    ("Thoughtful present", "a pretty, feminine choice for birthdays, Valentine's Day or Mother's Day.")],
   [("What does Valentina 2025 smell like?", "Fresh-picked strawberries with a squeeze of citrus, then a bouquet of sunny white jasmine, finishing on a soft blanket of vanilla and clean cedar."),
    ("Is Valentina 2025 the same as the original Valentina?", "It carries the Valentina name, but its composition is listed separately, with strawberry, bergamot, jasmine sambac, patchouli, vanilla and cedar. If you loved the original, think of it as the 2025 chapter of Valentina."),
    ("When is it best worn?", "It shines in spring and summer and in daylight, but the vanilla-cedar base gives it enough warmth for a romantic evening too.")],
   "EAN matched on Dolce.pl, Fragrance.com EU and Gadcet UK ('Valentina 2025 EDP 50ml'). Notes agreed by Fragrantica (Valentina 2025 entry), Dolce.pl, Gadcet, PerfumeStars (strawberry, bergamot / jasmine sambac, patchouli / vanilla, cedar). No source says whether it is a reformulation or a new scent – written as 'the 2025 edition'. Older Valentina pyramids (truffle, orange blossom) ignored. Women." + AW,
   "Valentino Valentina 2025 Eau de Parfum 50ml – Women's Fruity Floral",
   "Shop Valentino Valentina 2025 50ml Eau de Parfum for women. A fruity floral with strawberry, bergamot, jasmine and vanilla. Free UK delivery over £40.",
   ["Floral", "Fruity"], ["Fruity", "Jasmine", "Vanilla"], "Valentina 2025", **EDP)

# 5 Versace Bright Crystal Absolu gift set 2 x 30ml
t = "Versace Bright Crystal Absolu Eau de Parfum 2 x 30ml Gift Set"
FS("8011003822195", "Versace", t, "Women", "30", "63.99", 3,
   [("Top", "Yuzu, Pomegranate, Icy Accord"), ("Heart", "Peony, Magnolia, Lotus, Raspberry"), ("Base", "Amber, Musk, Mahogany")],
   "Floral · Fruity", "Evenings, celebrations and everyday luxury; all year round",
   "A deeper, more sensual Bright Crystal: icy yuzu and pomegranate, lush peony and raspberry, warm amber.",
   "Versace Bright Crystal Absolu Eau de Parfum 2 x 30ml Gift Set brings you two full-size 30ml sprays of the richer, more intense version of Versace's much-loved women's fragrance. Bright Crystal Absolu opens with cool, sparkling yuzu and pomegranate over an icy accord. The heart blooms with peony, magnolia and lotus, deepened by a juicy touch of raspberry that sets it apart from the original. It settles on a warm, sensual base of amber, musk and mahogany wood for a longer, more enveloping finish.",
   [("Two bottles, twice the use", "keep one on the dressing table and one in your handbag or travel bag."),
    ("Bright Crystal, intensified", "the familiar fresh floral with added raspberry and a warmer amber base."),
    ("Iconic design", "the faceted crystal-style bottle, here topped with a pink jewel-like cap."),
    ("Ready to give", "a boxed set that makes an elegant birthday or Christmas present.")],
   [("What's in the Bright Crystal Absolu gift set?", "Two 30ml bottles of Versace Bright Crystal Absolu Eau de Parfum spray, presented together in a gift box."),
    ("How is Bright Crystal Absolu different from the original Bright Crystal?", "Absolu is the more intense Eau de Parfum version: it keeps the fresh yuzu, pomegranate and peony, but adds raspberry to the heart and has a warmer, deeper amber finish."),
    ("Is it suitable for evening wear?", "Yes. It is fresh enough for daytime, while its richer base makes it more suited to evenings and special occasions than the lighter original.")],
   "EAN matched on OnBuy ('Versace Bright Crystal Absolu Gift Set 2 X 30ml EDP'); contents 2 x 30ml EDP agreed by OnBuy and The Beauty Store (note: a different set EAN 8011003829224 has EDT + Absolu). Notes agreed by Parfumo, Osmoz, OnBuy (yuzu, pomegranate, icy accord / peony, magnolia, lotus, raspberry / amber, musk, mahogany). Pink cap per Osmoz. Launched 2013. Women." + AW,
   "Versace Bright Crystal Absolu Eau de Parfum 2 x 30ml Gift Set – Women",
   "Shop the Versace Bright Crystal Absolu gift set: two 30ml Eau de Parfum sprays for women, a floral fruity scent with yuzu, peony, raspberry and amber.",
   ["Floral", "Fruity"], ["Floral", "Fruity"], "Bright Crystal Absolu Gift Set",
   extra_blocks=[("What's Inside", ul(["Bright Crystal Absolu Eau de Parfum 30ml", "Bright Crystal Absolu Eau de Parfum 30ml"]))],
   volume="2 x 30ml / 2 x 1 fl oz", **EDP)

# 6 Versace Bright Crystal EDT 30ml
t = "Versace Bright Crystal Eau de Toilette 30ml"
FS("8011003993802", "Versace", t, "Women", "30", "41.99", 5,
   [("Top", "Yuzu, Pomegranate, Icy Accord"), ("Heart", "Peony, Magnolia, Lotus"), ("Base", "Musk, Amber, Mahogany")],
   "Floral · Fruity · Fresh", "Daytime, the office and warm weather; spring and summer",
   "A sheer, sparkling floral of chilled pomegranate, yuzu and soft pink peony.",
   "Versace Bright Crystal Eau de Toilette 30ml is the original Bright Crystal for women, launched in 2006 and created by Alberto Morillas. It opens cool and refreshing, with zesty yuzu, juicy pomegranate and a frosted, icy accord. The heart is a soft bouquet of peony, magnolia and lotus flower, light and luminous. It dries down to a delicate base of musk, amber and mahogany wood that keeps the freshness gently warm on the skin – a clean, feminine classic that is easy to wear every day.",
   [("Fresh and radiant", "a light, sparkling floral that feels like a breath of cool air on a warm day."),
    ("Handbag size", "the 30ml bottle is perfect for travel, the gym bag or trying a favourite for the first time."),
    ("Faceted crystal bottle", "the jewel-like bottle and cap look beautiful on any dressing table."),
    ("A modern classic", "a much-loved Versace scent that makes a safe, stylish gift.")],
   [("What does Bright Crystal smell like?", "Clean, cool and gently fruity: think chilled pomegranate and citrus over a vase of fresh peonies, finishing with a soft musky warmth."),
    ("Is Bright Crystal good for everyday wear?", "Yes. Its fresh, transparent character suits the office, daytime plans and warmer weather without ever feeling heavy."),
    ("What is the difference between Bright Crystal and Bright Crystal Absolu?", "This is the original, lighter Eau de Toilette. Absolu is a richer Eau de Parfum version with added raspberry and a warmer amber base.")],
   "EAN matched on Superdrug ('Versace Bright Crystal EDT Spray 30ml') and The Perfume Shop (30ml variant). Notes agreed by The Perfume Shop, Parfumo, Osmoz (yuzu, pomegranate, icy accord / peony, magnolia, lotus / musk, amber, mahogany). Launched 2006, Alberto Morillas (Osmoz). Women." + AW,
   "Versace Bright Crystal Eau de Toilette 30ml – Women's Floral Fruity",
   "Shop Versace Bright Crystal 30ml Eau de Toilette for women. A fresh floral fruity scent with yuzu, pomegranate, peony and musk. Free UK delivery over £40.",
   ["Floral", "Fruity", "Fresh"], ["Floral", "Fruity", "Fresh"], "Bright Crystal", **EDT)

# 7 Viktor & Rolf Flowerbomb Pretty Peony 50ml
t = "Viktor & Rolf Flowerbomb Pretty Peony Eau de Parfum 50ml"
FS("3614274506150", "Viktor & Rolf", t, "Women", "50", "57.99", 5,
   [("Top", "Strawberry"), ("Heart", "Peony"), ("Base", "Vanilla, Musk")],
   "Floral · Fruity · Gourmand", "Daytime, parties and date nights; spring and summer",
   "A playful, fruity-gourmand Flowerbomb with juicy strawberry, fresh pink peony and soft vanilla musk.",
   "Viktor & Rolf Flowerbomb Pretty Peony Eau de Parfum 50ml is a 2025 women's flanker of the iconic Flowerbomb, giving its floral heart a sweet, fruity twist. It opens with a burst of ripe, juicy strawberry. The heart is all about peony, fresh, rosy and full of bloom, which delivers on the 'Pretty Peony' name. It finishes on a soft, cuddly base of vanilla and musk, making it the most playful and gourmand member of the Flowerbomb family.",
   [("Fun and flirty", "strawberry and peony make it a bright, cheerful scent with a sweet, girly charm."),
    ("Pink grenade bottle", "the famous diamond-cut Flowerbomb bottle in a soft matte pink."),
    ("Simple, clear composition", "just a few notes, so each one – fruit, flower, vanilla – comes through clearly."),
    ("A gift she'll love", "ideal for Flowerbomb fans or anyone who likes fruity floral scents.")],
   [("What does Flowerbomb Pretty Peony smell like?", "Like a strawberry dessert served with a bouquet of fresh peonies: juicy and sweet at first, then rosy and petal-soft, finishing on a creamy vanilla-musk glow."),
    ("Is Pretty Peony like the original Flowerbomb?", "It shares the floral spirit and the grenade bottle, but it is fruitier and more gourmand, with strawberry and peony instead of the original's patchouli-rich bouquet."),
    ("Is it too sweet for the office?", "The strawberry and vanilla make it sweet, so a light spray works best for the office; it really comes into its own for weekends, parties and evenings out.")],
   "EAN matched on The Perfume Shop (50ml variant) and Jomashop ('Flowerbomb Pretty Peony EDP 1.7 oz'). Notes: strawberry / peony / musk agreed by brand site, The Perfume Shop, Sephora, Next, NST; vanilla by brand site, Next, EasyCosmetic (Sephora/NST give musk only). The Perfume Shop's rose/amber left out. Launched 2025 (NST). Matte pink bottle (brand site, Sephora, Next). Women." + AW,
   "Viktor & Rolf Flowerbomb Pretty Peony Eau de Parfum 50ml – Women's",
   "Shop Viktor & Rolf Flowerbomb Pretty Peony 50ml Eau de Parfum for women. A fruity floral gourmand with juicy strawberry, peony, vanilla and musk.",
   ["Floral", "Fruity", "Gourmand"], ["Fruity", "Floral", "Vanilla"], "Flowerbomb Pretty Peony", **EDP)

# 8 Viktor & Rolf Good Fortune Elixir Intense 90ml
t = "Viktor & Rolf Good Fortune Elixir Intense Eau de Parfum 90ml"
FS("3614273919982", "Viktor & Rolf", t, "Women", "90", "49.99", 5,
   [("Top", "Incense"), ("Heart", "Jasmine"), ("Base", "Palo Santo Accord, Bourbon Vanilla, Sandalwood")],
   "Floral · Oriental · Woody", "Evenings and special occasions; autumn and winter",
   "A glowing, mystical floral of smoky incense, radiant jasmine and creamy bourbon vanilla.",
   "Viktor & Rolf Good Fortune Elixir Intense Eau de Parfum 90ml is the richer, warmer 2023 version of Good Fortune for women. It opens with a soft, smoky veil of incense that sets a mysterious mood. A radiant, sun-warmed jasmine forms the heart, glowing through the smoke. The 'Elixir Intense' name is delivered in the dry-down: a deep, enveloping base of sacred palo santo, bourbon vanilla and creamy sandalwood that is fuller and more ambery than the original Good Fortune.",
   [("Richer than the original", "a deeper, more ambery take on Good Fortune for those who like their scents warm."),
    ("Evening glamour", "smoky incense and creamy vanilla make it a natural choice for nights out and festive occasions."),
    ("Jewel-like bottle", "a crystal orb filled with amber-coloured juice on a gold base, with an amethyst-style cap."),
    ("A meaningful gift", "a fragrance about luck and good fortune, perfect for new beginnings and celebrations.")],
   [("What does Good Fortune Elixir Intense smell like?", "Like a candlelit room scented with soft incense: a glowing jasmine flower warmed by smoke, then a velvety finish of vanilla and creamy woods that feels comforting and a little mysterious."),
    ("How is it different from Good Fortune Eau de Parfum?", "Elixir Intense is darker and warmer, built around incense, jasmine, palo santo and bourbon vanilla, while the original Good Fortune is lighter and brighter."),
    ("When should I wear it?", "It is at its best in autumn and winter and in the evening, when its warm, ambery richness can really unfold.")],
   "EAN matched on Superdrug ('Good Fortune Elixir EDP 90ml', discontinued online), Jomashop ('Good Fortune Elixir Intense EDP 3.0 oz') and Notino images. Notes agreed by official US site, NST, TJ Hughes, Triple Traders (incense / jasmine / palo santo accord, bourbon vanilla, sandalwood). Some retailers call it 'Eau de Parfum Intense'; brand says 'Elixir Intense Eau de Parfum'. Launched 2023. Women." + AW,
   "Viktor & Rolf Good Fortune Elixir Intense Eau de Parfum 90ml – Women's",
   "Shop Viktor & Rolf Good Fortune Elixir Intense 90ml Eau de Parfum for women. A warm floral amber with incense, jasmine, bourbon vanilla and sandalwood.",
   ["Floral", "Oriental", "Woody"], ["Jasmine", "Vanilla", "Sandalwood"], "Good Fortune Elixir Intense", **EDP)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-04-b1")
