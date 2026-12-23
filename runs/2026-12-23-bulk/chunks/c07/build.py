import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
IM, JG = "Issey Miyake", "Jenny Glow"

# ---------------------------------------------------------------- 1 L'Eau d'Issey Pour Homme Intense EDT 125ml
frag(bc="3423470486018", vendor=IM, title="Issey Miyake L'Eau d'Issey Pour Homme Intense Eau de Toilette 125ml", gender="Men", size="125", price="32.99", qty=5,
     pyr=[("Top", "Yuzu, Tangerine, Bergamot"), ("Heart", "Cardamom, Cinnamon, Nutmeg"), ("Base", "Black Incense, Sandalwood, Amber")],
     family="Fresh · Spicy · Woody", best_for="Evenings, the office and cooler days – autumn and winter especially",
     hook="A warmer, spicier side of a modern classic – sparkling yuzu and tangerine over cardamom and cinnamon, drying to black incense and sandalwood.",
     opening="Issey Miyake L'Eau d'Issey Pour Homme Intense Eau de Toilette 125ml is a men's fragrance that takes the fresh, citrus-aquatic spirit of L'Eau d'Issey Pour Homme and gives it more heat and depth. "
             "It opens with a bright, zesty burst of yuzu, tangerine and bergamot. "
             "The heart turns warm and aromatic with cardamom, cinnamon and nutmeg – this is where the 'Intense' comes through, as the spices replace the original's lighter freshness with a richer glow. "
             "It dries down on black incense, sandalwood and amber for a smoky, woody and distinctly masculine finish. "
             "As an eau de toilette it stays easy to wear, with more presence than the original.",
     love=[("Fresh meets spice", "the clean citrus character Issey Miyake is known for, layered with warm spices for extra depth."),
           ("Smoky, refined finish", "incense and sandalwood leave a trail that feels polished rather than heavy."),
           ("Large 125ml bottle", "a generous size for a fragrance you will reach for again and again."),
           ("Easy to gift", "a confident choice for men who like fresh scents but want something a little bolder.")],
     faqs=[("How is it different from the original L'Eau d'Issey Pour Homme?", "The original is a fresh, citrus-aquatic scent. The Intense keeps the bright yuzu opening but adds cardamom, cinnamon and nutmeg, with a smoky incense and sandalwood base, so it is warmer and deeper."),
           ("Is it suitable for daytime wear?", "Yes. It is an eau de toilette with a fresh opening, so it works at the office, though its spicy, smoky drydown makes it especially good for evenings and cooler months."),
           ("Is this the same as Solar Lavender Intense or Vétiver Intense?", "No. Those are separate flankers. This is L'Eau d'Issey Pour Homme Intense, the spicy, incense-led version of the original.")],
     note="EAN 3423470486018 = The Perfume Shop IE (L'Eau d'Issey Pour Homme Intense EDT 125ml) + uk.isseymiyake.com product image file name (125ml). 125ml EDT = TPS + brand site + Lookfantastic 12263787 + Mighty Ape. "
          "Notes = majority of brand site (tangerine, yuzu, water lily, spicy notes, sandalwood, vetiver, tobacco amber), TPS (yuzu, bergamot / cardamom, cinnamon, nutmeg / black incense, sandalwood) and Mighty Ape (yuzu, tangerine, bergamot, orange / nutmeg, blue lotus, camphor, cardamom, cinnamon, saffron / black incense, papyrus, amber, benzoin) – only notes in 2+ sources used; water lily/vetiver (brand only) left out. "
          "Fresh and spicy = Lookfantastic + TPS ('aquatic-spicy'). 2007 / Jacques Cavallier only on Mighty Ape – left out. Brand site and TPS show 125ml sold out/unavailable. Existing store listing is the 75ml (different size, not a duplicate). Men = supplier + sources.",
     seo_t="Issey Miyake L'Eau d'Issey Pour Homme Intense EDT 125ml – Men's Spicy",
     seo_d="Shop Issey Miyake L'Eau d'Issey Pour Homme Intense 125ml Eau de Toilette for men. Fresh yuzu, warm spices and incense. Free UK delivery over £40.",
     of=["Fresh", "Spicy", "Woody"], fr=["Citrus", "Spicy", "Woody"], pname="L'Eau d'Issey Pour Homme Intense Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 L'Eau d'Issey Pure EDT 90ml
frag(bc="3423474841554", vendor=IM, title="Issey Miyake L'Eau d'Issey Pure Eau de Toilette 90ml", gender="Women", size="90", price="34.49", qty=5,
     pyr=[("Top", "Mandarin"), ("Heart", "Neroli, Rose, Lily of the Valley"), ("Base", "Cashmeran, Ambergris")],
     family="Floral · Aquatic · Musky", best_for="Daytime, the office and warm weather – spring and summer especially",
     hook="A clear, airy floral like a sea breeze on skin – luminous mandarin, a soft heart of neroli and rose, and a salty ambergris finish.",
     opening="Issey Miyake L'Eau d'Issey Pure Eau de Toilette 90ml is a women's fragrance that reimagines the purity of the original L'Eau d'Issey as a calm, transparent floral. "
             "It opens with a fresh, clarifying touch of mandarin. "
             "The heart is a light bouquet of neroli, rose and lily of the valley, kept sheer and water-clear rather than sweet. "
             "It settles on cashmeran and ambergris, giving a soft, musky and slightly salty drydown that evokes a windswept beach – this is how the scent lives up to the name 'Pure'. "
             "As an eau de toilette, it is light, fresh and easy to wear every day.",
     love=[("Clean and serene", "a calm, uncluttered floral made for moments when you want something quietly beautiful."),
           ("A touch of the sea", "the musky, salty base gives the flowers a fresh, open-air feel."),
           ("Everyday elegance", "light enough for the office and warm days, but refined enough to feel special."),
           ("Generous 90ml", "a large bottle for anyone who wears it as a signature scent.")],
     faqs=[("Is L'Eau d'Issey Pure the same as Pure Pétale de Nectar?", "No. Pure Pétale de Nectar is a separate, sweeter flanker. This is L'Eau d'Issey Pure Eau de Toilette, the fresher, more transparent floral."),
           ("What makes the drydown special?", "Cashmeran and ambergris give it a soft, musky and slightly salty finish, which is what creates its calm, seaside feel once the flowers settle."),
           ("Is it a strong fragrance?", "No. It is an airy eau de toilette designed to sit close and feel fresh, so it is easy to wear in the daytime and to reapply.")],
     note="EAN 3423474841554 not found on any retailer page (search returned no product match) – Shiseido/Issey Miyake 3423474 prefix, plausible; please check pack. "
          "Pure EDT exists in 90ml = Tira Beauty listing title (EDT 90ml) + FragranceNet (EDT 3oz). Notes = Lookfantastic 12263759 (brand copy: mandarin, neroli, lily of the valley, rose, cashmeran, ambergris) + ScentAdvice (same, tiered mandarin / neroli, rose, lily-of-the-valley / cashmeran, ambergris); "
          "FragranceNet + Scento give an older pyramid (sea notes / jasmine, lily, damask rose, orange blossom / cashmere wood, ambergris) – brand copy used. Windswept beach, musky salty base = Lookfantastic. Floral = FragranceNet; aquatic = Escentual (Nectar flanker) + LF beach wording. "
          "2017 / Dominique Ropion only ScentAdvice (FragranceNet says 2016) – left out. Not Pure Pétale de Nectar (already in store, different product). Women = supplier + sources.",
     seo_t="Issey Miyake L'Eau d'Issey Pure Eau de Toilette 90ml – Women's Floral",
     seo_d="Shop Issey Miyake L'Eau d'Issey Pure 90ml Eau de Toilette for women. A clean, airy floral with neroli, rose and ambergris. Free UK delivery over £40.",
     of=["Floral", "Aquatic", "Musky"], fr=["Floral", "Rose", "Aquatic"], pname="L'Eau d'Issey Pure Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Jenny Glow Brise EDP 80ml
frag(bc="6294015182620", vendor=JG, title="Jenny Glow Brise Eau de Parfum 80ml", gender="Unisex", size="80", price="29.49", qty=5,
     pyr=[("Top", "Lemon, Tangerine, Bergamot, Petitgrain"), ("Heart", "Mint, Lily of the Valley, Rose"), ("Base", "Cedar, Patchouli, Musk, Amber")],
     family="Citrus · Aromatic · Floral", best_for="Daytime, weekends and hot weather – spring and summer especially",
     hook="A breezy, energising citrus – zesty lemon and petitgrain, a cool mint-and-rose heart, and a clean cedar and musk finish.",
     opening="Jenny Glow Brise Eau de Parfum 80ml is a fresh unisex fragrance that lives up to its name, which means 'breeze' in French. "
             "It opens with a bright splash of lemon, tangerine, bergamot and petitgrain. "
             "The heart turns cool and airy with mint, softened by lily of the valley and rose. "
             "It dries down on cedar, patchouli, musk and amber, giving the freshness a smooth, gently woody base. "
             "As an eau de parfum, it carries that sense of fresh air further into the day.",
     love=[("A breath of fresh air", "crisp citrus and cool mint make it instantly uplifting."),
           ("Made for warm days", "light and clean enough for summer, holidays and everyday wear."),
           ("Easy to share", "a unisex scent that suits anyone who loves fresh, aromatic fragrances."),
           ("Great value", "an 80ml eau de parfum at an accessible price.")],
     faqs=[("What does Brise smell like?", "Fresh and zesty at first, like squeezed lemon and orange leaves, then cool and minty with a soft floral touch, settling into clean woods and musk."),
           ("Is Brise good for summer?", "Yes. Its citrus and mint character is designed to feel refreshing, making it a natural choice for hot weather and daytime wear."),
           ("Can both men and women wear it?", "Yes. Brise is a unisex fragrance, and its citrus-aromatic style sits comfortably on anyone.")],
     note="EAN 6294015182620 = Superdrug marketplace mp-00155815 (Brise EDP 80ml). 80ml EDP = Superdrug + McGrocer + Notino UK. "
          "Notes = Superdrug + McGrocer (identical: lemon, tangerine, bergamot, petitgrain / mint, lily of the valley, rose / musk, Virginia cedar, patchouli, amber); Notino gives lemon, tangerine, petitgrain / aromatic notes, lily of the valley, neroli, rose / cedar, clove, patchouli (agrees on most). "
          "Citrus/aromatic/floral + fresh, hot-weather use = Notino. 'Brise' = French for breeze (general language fact). Superdrug and Notino show it unavailable. Unisex = supplier + Notino + Superdrug category.",
     seo_t="Jenny Glow Brise Eau de Parfum 80ml – Unisex Fresh Citrus",
     seo_d="Shop Jenny Glow Brise 80ml Eau de Parfum, a breezy unisex citrus aromatic scent with lemon, petitgrain, mint, rose and cedar. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Floral"], fr=["Citrus", "Fresh", "Floral"], pname="Brise Eau de Parfum")

# ---------------------------------------------------------------- 4 Jenny Glow Chic Crystal Ball EDP 100ml (needs review)
frag(bc="6294015193589", vendor=JG, title="Jenny Glow Chic Crystal Ball Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=5,
     pyr=[],
     family="To be confirmed", best_for="Everyday wear and evenings out – all year round",
     hook="An elegant women's eau de parfum from Jenny Glow's Crystal Ball collection, made for everyday polish.",
     opening="Jenny Glow Chic Crystal Ball Eau de Parfum 100ml is a women's fragrance from the Jenny Glow Crystal Ball collection, a family of eau de parfums that each have their own character. "
             "Chic is designed for the woman who likes a refined, put-together signature scent. "
             "As an eau de parfum, it offers a fuller concentration of fragrance than an eau de toilette, so a few sprays carry well through the day.",
     love=[("Part of a collection", "one of the Jenny Glow Crystal Ball fragrances, so it is easy to build a set or try a new favourite."),
           ("Eau de parfum strength", "a richer concentration for a scent that lasts well through the day."),
           ("Generous 100ml", "a large bottle at an accessible price."),
           ("A simple gift", "an affordable present for someone who enjoys trying new fragrances.")],
     faqs=[("Is it part of the Crystal Ball range?", "Yes. Chic is one of several Jenny Glow Crystal Ball eau de parfums, alongside names such as Blanc, Couture, Eclat, Luxe and Vogue."),
           ("Who is it made for?", "It is a women's fragrance, suited to anyone who likes a polished everyday scent."),
           ("How long does an eau de parfum last?", "Eau de parfum has a higher concentration of fragrance oils than eau de toilette, so it generally lasts longer on the skin; exact wear varies from person to person.")],
     note="NEEDS REVIEW: fragrance notes and family could not be confirmed from 2 sources. EAN 6294015193589 = Qogita wholesale (Chic Crystal Ball EDP 100ml; no notes). Only Cosmetify gives notes (lemon peel, cardamom / peony, jasmine / vetiver, benzoin, white amber – reads like generated copy, not used). "
          "Description kept general; please add notes from the box. Crystal Ball sister names = existing store listings. Women = supplier (no retailer states gender).",
     seo_t="Jenny Glow Chic Crystal Ball Eau de Parfum 100ml – Women's",
     seo_d="Shop Jenny Glow Chic Crystal Ball 100ml Eau de Parfum for women, an elegant everyday scent from the Crystal Ball collection. Free UK delivery over £40.",
     of=[], fr=[], pname="Chic Crystal Ball Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 5 Jenny Glow Oak & Berries EDP 30ml
frag(bc="6294015118964", vendor=JG, title="Jenny Glow Oak & Berries Eau de Parfum 30ml", gender="Unisex", size="30", price="17.49", qty=5,
     pyr=[("Top", "Berries, Redcurrant"), ("Heart", "Mandarin, Rose"), ("Base", "Musk, Oak")],
     family="Fruity · Woody", best_for="Everyday wear and relaxed evenings – autumn and winter especially",
     hook="A juicy-yet-woody pairing – tart redcurrant and berries over mandarin and rose, resting on smooth musk and roasted oak.",
     opening="Jenny Glow Oak & Berries Eau de Parfum 30ml is a unisex fragrance that balances bright fruit with warm wood, exactly as its name suggests. "
             "It opens juicy and slightly tart with mixed berries and redcurrant. "
             "The heart brings a sunny lift of mandarin and a soft touch of rose. "
             "It dries down on musk and roasted oak – the 'Oak' in the name – which gives the fruit a warm, grounded, gently smoky finish. "
             "The compact 30ml eau de parfum is easy to carry and to try.",
     love=[("Fruit with depth", "tart berries kept grown-up by a warm oak and musk base."),
           ("Fresh yet cosy", "light enough for every day, with a woody warmth that suits cooler months."),
           ("Handbag-friendly 30ml", "a compact bottle for travel, your bag or trying a new scent."),
           ("For anyone", "a unisex fragrance that is easy to share.")],
     faqs=[("What does Oak & Berries smell like?", "Juicy redcurrant and berries at first, softened by mandarin and rose, then a smooth, warm finish of musk and roasted oak."),
           ("Is it more fruity or more woody?", "It starts fruity and becomes woodier as it dries down, so you get both: bright fruit on first spray and a warm oak-and-musk base later."),
           ("Is a larger size available?", "Oak & Berries is also sold in an 80ml bottle; this listing is the 30ml size.")],
     note="EAN 6294015118964 = Superdrug marketplace mp-00057437 (Oak & Berries EDP 30ml). 30ml EDP = Superdrug + TJC + McGrocer; 80ml = Notino UK. "
          "Notes = Superdrug + TJC (identical: berries, redcurrants / mandarin, rose / musk, roasted oak) + Notino (berries, red currant / tangerine, rose / musk, oak). Fruity + woody = Notino + TJC. "
          "Parfumo lists an unrelated pyramid (2009, women's sweet floral) – looks like a different scent, ignored. TJC lists it as Male; Superdrug + Notino unisex – supplier Unisex kept.",
     seo_t="Jenny Glow Oak & Berries Eau de Parfum 30ml – Unisex Fruity Woody",
     seo_d="Shop Jenny Glow Oak & Berries 30ml Eau de Parfum, a unisex fruity woody scent with redcurrant, mandarin, rose and oak. Free UK delivery over £40.",
     of=["Fruity", "Woody", "Musky"], fr=["Fruity", "Woody", "Rose"], pname="Oak & Berries Eau de Parfum")

# ---------------------------------------------------------------- 6 Jenny Glow The Ten Enchantments EDP 100ml
frag(bc="6294015183016", vendor=JG, title="Jenny Glow The Ten Enchantments Eau de Parfum 100ml", gender="Women", size="100", price="29.49", qty=5,
     pyr=[("Top", "Orange, Citrus"), ("Heart", "Amber, Caramel"), ("Base", "Patchouli, Oak, Incense, Vanilla, Sandalwood, Tonka Bean")],
     family="Amber · Gourmand · Woody", best_for="Evenings, date nights and the festive season – autumn and winter especially",
     hook="A warm, golden enchantment – bright orange melting into amber and caramel over incense, vanilla and sandalwood.",
     opening="Jenny Glow The Ten Enchantments Eau de Parfum 100ml is a rich, sensual women's fragrance that moves from sunny citrus to a deep, glowing warmth. "
             "It opens with a fresh burst of orange and citrus. "
             "The heart turns golden and sweet with amber and caramel, giving the scent its spellbinding, gourmand character. "
             "It settles into a deep base of patchouli, oak, incense, vanilla, sandalwood and tonka bean – smoky, creamy and lingering. "
             "As an eau de parfum, it is made to leave a warm, memorable trail.",
     love=[("Sweet and sophisticated", "caramel and vanilla are balanced by incense and woods so it never feels sugary."),
           ("Evening-ready", "a warm, enveloping scent made for dinners, dates and cold nights."),
           ("Big 100ml bottle", "plenty of fragrance for a scent you will want to wear often."),
           ("A cosy gift", "a lovely choice for anyone who likes warm amber and gourmand perfumes.")],
     faqs=[("What does The Ten Enchantments smell like?", "Bright orange at first, then a sweet, glowing heart of amber and caramel, drying down to a smoky, creamy blend of incense, vanilla, sandalwood and tonka."),
           ("Is it a sweet fragrance?", "It has a gourmand sweetness from caramel, vanilla and tonka, but patchouli, oak and incense add depth, so it reads as warm and sophisticated rather than sugary."),
           ("When is the best time to wear it?", "Its rich, warm character suits evenings and the cooler months best, especially around the festive season.")],
     note="EAN 6294015183016 = McGrocer (The Ten Enchantments EDP 100ml, mp-00155825) + Notino UK image file name (EDP for women 100ml). 100ml EDP = McGrocer + Filled With Barakah + Notino. "
          "Notes = McGrocer + Filled With Barakah agree on orange, citrus / amber, caramel / sandalwood, tonka; patchouli, oak, incense, vanilla are base on FWB but listed with the heart on McGrocer (tier differs, notes agree) – shown in base. "
          "Amber/gourmand/woody family is inferred from the agreed notes (no source names a family). Women = supplier + Notino.",
     seo_t="Jenny Glow The Ten Enchantments Eau de Parfum 100ml – Women's Amber",
     seo_d="Shop Jenny Glow The Ten Enchantments 100ml Eau de Parfum for women. A warm amber gourmand with orange, caramel and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Woody"], fr=["Vanilla", "Woody", "Sandalwood", "Oriental"], pname="The Ten Enchantments Eau de Parfum")

# ---------------------------------------------------------------- 7 Jenny Glow U4A EDP 80ml
frag(bc="6294015136968", vendor=JG, title="Jenny Glow U4A Eau de Parfum 80ml", gender="Women", size="80", price="21.99", qty=5,
     pyr=[("Top", "Pomegranate, Persimmon, Green Notes"), ("Heart", "Lotus, Champaca, Black Orchid"), ("Base", "Amber, Black Violet, Creamy Notes, Mahogany")],
     family="Floral · Fruity · Amber", best_for="Evenings, special occasions and everyday glamour – all year round",
     hook="A sensual fruity floral – juicy pomegranate and persimmon, an exotic heart of lotus and black orchid, and a creamy amber and mahogany base.",
     opening="Jenny Glow U4A Eau de Parfum 80ml is a women's floral fragrance with delicate flowers wrapped in warm, sensual undertones. "
             "It opens with juicy pomegranate and persimmon, freshened by green notes. "
             "The heart blooms with lotus, champaca and black orchid, giving the scent a rich, exotic floral character. "
             "It dries down on liquid amber, black violet, creamy notes and mahogany wood for a smooth, dark and comforting finish. "
             "As an eau de parfum, it has the depth to take you from day into night.",
     love=[("Dark and feminine", "black orchid and black violet give the flowers a mysterious, seductive edge."),
           ("Fruity first impression", "pomegranate and persimmon make the opening juicy and inviting."),
           ("Day to night", "soft enough for every day, with a warm amber base for special occasions."),
           ("Thoughtful gift", "an affordable 80ml eau de parfum for anyone who loves rich florals.")],
     faqs=[("What does U4A smell like?", "Juicy and green at first with pomegranate and persimmon, then a lush floral heart of lotus, champaca and black orchid, ending on creamy amber and dark woods."),
           ("Is U4A a heavy perfume?", "It is a rich floral with a warm amber and mahogany base, but its fruity, green opening keeps it lively, so it suits daytime as well as evenings."),
           ("Is it available in a smaller size?", "U4A is also sold in a 30ml bottle; this listing is the 80ml eau de parfum.")],
     note="EAN 6294015136968 = Superdrug marketplace mp-00057485 (U4A EDP 80ml). 80ml EDP = Superdrug + McGrocer + Notino UK + O'Sullivans Pharmacy; 30ml = Superdrug mp-00057522. "
          "Notes = Superdrug + McGrocer (identical) + Notino (same notes: pomegranate, persimmon, green notes / lotus, champaca, black orchid / amber, black violet, creamy notes, mahogany). Floral + 'delicate flowers with warm, sensual undertones' = Notino. "
          "Women = supplier + Notino (Superdrug files it under unisex and 'gifts for her').",
     seo_t="Jenny Glow U4A Eau de Parfum 80ml – Women's Fruity Floral",
     seo_d="Shop Jenny Glow U4A 80ml Eau de Parfum for women. A sensual fruity floral with pomegranate, black orchid and amber. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Oriental"], fr=["Floral", "Fruity"], pname="U4A Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c07")
