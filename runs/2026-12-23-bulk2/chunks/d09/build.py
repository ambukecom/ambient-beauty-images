import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
D2 = "DSquared²"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 Icon Pour Femme set EDP 100 + SG 50 + BL 50
frag(bc="8011003900213", vendor=D2, title="DSquared² Icon Pour Femme Eau de Parfum 100ml Gift Set with Shower Gel and Body Lotion",
     gender="Women", size="100", price="38.49", qty=5,
     pyr=[("Top", "Citrus Notes"), ("Heart", "Jasmine, Praline"), ("Base", "Sandalwood, Vanilla")],
     family="Floral · Fruity · Amber", best_for="Gifting, everyday pampering and evenings out – autumn and winter especially",
     hook="A playful, confident floral gift trio – sparkling citrus and jasmine over a sweet praline heart, with a matching shower gel and body lotion.",
     opening="The DSquared² Icon Pour Femme Gift Set for women brings together a 100ml Icon Pour Femme Eau de Parfum with a 50ml shower gel and a 50ml body lotion. "
             "Icon Pour Femme is the feminine half of DSquared²'s Icon duo: it opens with a bright burst of citrus before jasmine and a gourmand touch of praline take over the heart. "
             "It dries down to a warm, sweet base of sandalwood and vanilla. "
             "Starting with the shower gel and lotion lets the scent build softly on the skin before the first spray, and as an eau de parfum it gives a lasting, noticeable trail.",
     extra_blocks=[("What's Inside", ul(["DSquared² Icon Pour Femme Eau de Parfum spray, 100ml",
                                         "DSquared² Icon Pour Femme shower gel, 50ml",
                                         "DSquared² Icon Pour Femme body lotion, 50ml"]))],
     love=[("A complete fragrance ritual", "wash, moisturise and spray in one scent for a softer, more even veil of fragrance."),
           ("Sweet but polished", "the praline heart is cushioned by jasmine and woods, so it feels grown-up rather than sugary."),
           ("Full-size perfume", "the set is built around the generous 100ml eau de parfum, not a mini."),
           ("Ready to wrap", "a ready-made present for birthdays, Christmas or a treat for yourself.")],
     faqs=[("What comes in the Icon Pour Femme body care set?", "A 100ml Icon Pour Femme Eau de Parfum spray, a 50ml shower gel and a 50ml body lotion, all in the same fragrance."),
           ("Should I use the lotion before or after spraying?", "Smooth the body lotion on after showering and then spray the eau de parfum – fragrance tends to sit better on moisturised skin."),
           ("Is Icon Pour Femme very sweet?", "It has a gourmand praline and vanilla warmth, but the citrus opening and jasmine heart keep it bright and floral rather than heavy.")],
     note="NEEDS REVIEW: set contents (100ml EDP + 50ml shower gel + 50ml body lotion) confirmed by Cosmetify only (variant listing); Zalando NL Icon Pour Femme set shows fragrance + shower gel ingredient lists but no sizes. "
          "EAN 8011003900213 not found online; sibling 8011003900206 = Kaufland DE Icon Pour Homme EDP 100 + shower gel 100 + aftershave balm 100 set, consistent with a matching femme coffret. Please check pack contents. "
          "Notes = The Perfume Shop + Superdrug + Escentual (citrus / jasmine, praline / sandalwood, vanilla); Galaxus adds pear, pepper, amber, musk – left out. Floral fruity amber = TPS + Superdrug + Escentual. "
          "Feminine half of the Icon duo = TPS + Superdrug. Launch year left out (TPS only). Supplier form 'Shower Gel' – listed as Eau de Parfum set. Women = supplier + sources.",
     seo_t="DSquared2 Icon Pour Femme Eau de Parfum 100ml Gift Set – Women's",
     seo_d="Shop the DSquared2 Icon Pour Femme gift set: 100ml Eau de Parfum, shower gel and body lotion. A floral with jasmine and praline. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Gourmand"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Icon Pour Femme Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 50ml Shower Gel + 50ml Body Lotion", status="needs-review")

# ---------------------------------------------------------------- 2 Wood For Her EDT 100ml
frag(bc="8011003845583", vendor=D2, title="DSquared² Wood For Her Eau de Toilette 100ml", gender="Women", size="100", price="43.49", qty=5,
     pyr=[("Top", "Mandarin, Lily of the Valley, Osmanthus, Magnolia"), ("Heart", "Jasmine, Raspberry Leaf"), ("Base", "Ambrox, Cedarwood, White Woods")],
     family="Floral · Woody", best_for="Daytime, the office and weekends – spring and summer especially",
     hook="A bright, modern floral-woody scent – juicy mandarin and airy magnolia over jasmine and a clean bed of white woods.",
     opening="DSquared² Wood For Her Eau de Toilette 100ml is a vibrant women's fragrance from the Canadian-Italian fashion house, launched in 2018 as part of its Wood duo. "
             "It opens sparkling and citrusy with mandarin, softened by lily of the valley, osmanthus and magnolia. "
             "The heart turns fresher and greener with jasmine petals and raspberry leaf. "
             "Wood is the theme of the whole line, and here it comes through in the dry-down: a smooth, contemporary base of ambrox, cedarwood and white woods that gives the flowers a warm, grounded finish. "
             "As an eau de toilette, it is light enough for easy everyday wear.",
     love=[("Flowers with backbone", "the woody base keeps the floral notes polished and confident rather than sweet."),
           ("Fresh, easy wear", "a clean, uplifting scent that suits busy days and warm weather."),
           ("Designer bottle", "clear glass topped with a wooden cap and presented in soft pink velvet packaging."),
           ("Generous 100ml", "a large bottle for anyone who wants this as an everyday signature.")],
     faqs=[("Is Wood For Her the same as Wood Pour Femme?", "Yes. DSquared² sells it as Wood For Her, while many retailers list it as Wood Pour Femme – it is the same 2018 women's eau de toilette."),
           ("Does it actually smell of wood?", "Not in a heavy way. It starts citrus-floral, and the woods – cedar, white woods and ambrox – appear in the dry-down as a soft, clean warmth."),
           ("Is it a good scent for the office?", "Yes. It is fresh, bright and not overpowering, so it works well for daytime and work wear.")],
     note="EAN 8011003845583 not found on a retail page. Wood For Her name = dsquared2.com (FR5A32, 100ml) + NST; retailers call it Wood Pour Femme (Escentual, Harvey Nichols, Lookfantastic). EDT 100ml = Escentual + Lookfantastic + skroutz title. "
          "Notes = dsquared2.com tiers (mandarin, muguet, osmanthus, magnolia / jasmine, raspberry leaves / ambrox, cedarwood, whitewood); same notes in Escentual (magnolia in heart), Harvey Nichols + NST (no tiers) – brand tiers used. 'Sicilian' left out. "
          "Floral woody = Harvey Nichols + Escentual. 2018 = NST + TPS (Wood duo). Wooden cap = brand + HN (ash); pink velvet packaging = brand + HN. Perfumers (NST only) left out. Women = supplier + sources.",
     seo_t="DSquared2 Wood For Her Eau de Toilette 100ml – Women's Floral Woody",
     seo_d="Shop DSquared2 Wood For Her 100ml Eau de Toilette for women. A fresh floral woody with mandarin, magnolia, jasmine and cedar. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody", "Jasmine"], pname="Wood For Her Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Wood For Her set 30ml EDT + 50ml body lotion
frag(bc="8011003904679", vendor=D2, title="DSquared² Wood For Her Eau de Toilette 30ml Gift Set with Body Lotion", gender="Women", size="30", price="35.99", qty=5,
     pyr=[("Top", "Mandarin, Lily of the Valley, Osmanthus, Magnolia"), ("Heart", "Jasmine, Raspberry Leaf"), ("Base", "Ambrox, Cedarwood, White Woods")],
     family="Floral · Woody", best_for="Gifting and travel, with daytime wear in spring and summer",
     hook="A compact Wood For Her duo – a 30ml spray of citrus-floral freshness paired with a body lotion in the same soft, woody scent.",
     opening="The DSquared² Wood For Her Gift Set for women combines a 30ml Wood For Her Eau de Toilette with a 50ml body lotion. "
             "The fragrance begins with a zesty lift of mandarin alongside lily of the valley, osmanthus and magnolia, then moves to a greener heart of jasmine and raspberry leaf. "
             "Its base of ambrox, cedarwood and white woods is what ties it to the Wood name – a quiet, modern woodiness rather than anything smoky. "
             "The lotion keeps skin soft and carries the same scent, so the two together help the light eau de toilette feel fuller on the skin.",
     extra_blocks=[("What's Inside", ul(["DSquared² Wood For Her Eau de Toilette spray, 30ml",
                                         "DSquared² Wood For Her body lotion, 50ml"]))],
     love=[("Try it, love it", "the 30ml size is a smart way to discover Wood For Her before investing in a bigger bottle."),
           ("Layer for longer", "using the matching lotion first gives the fragrance something to cling to."),
           ("Handbag-friendly", "the small bottle slips easily into a bag or travel kit."),
           ("An easy present", "a pretty, ready-to-give set for a friend, sister or colleague.")],
     faqs=[("What is inside the Wood For Her gift set?", "A 30ml Wood For Her Eau de Toilette spray and a 50ml Wood For Her body lotion."),
           ("Is the 30ml bottle a refillable or travel atomiser?", "No. It is a standard 30ml eau de toilette spray bottle from the Wood For Her range."),
           ("Who would this set suit?", "Anyone who likes fresh, feminine florals with a clean woody finish – it is a lovely first DSquared² fragrance.")],
     note="EAN 8011003904679 not found online. Contents (30ml EDT + 50ml body lotion) = Lookfantastic (Wood Pour Femme X20 30ml set) + Cosmetify (Wood Pour Femme EDT gift set 30ml + 50ml body lotion); exact edition/year of this barcode not confirmed. "
          "Notes = dsquared2.com tiers, also Escentual + Harvey Nichols + NST. Floral woody = Harvey Nichols + Escentual. Wood For Her = brand name; retailers say Wood Pour Femme. Women = supplier + sources.",
     seo_t="DSquared2 Wood For Her Eau de Toilette 30ml Gift Set – Women's",
     seo_d="Shop the DSquared2 Wood For Her gift set: 30ml Eau de Toilette with 50ml body lotion. A floral woody with mandarin and jasmine. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody", "Jasmine"], pname="Wood For Her Eau de Toilette Gift Set",
     volume="30ml / 1 fl oz Eau de Toilette + 50ml Body Lotion", **EDT)

# ---------------------------------------------------------------- 4 Wood For Him EDT 100ml
frag(bc="8011003845705", vendor=D2, title="DSquared² Wood For Him Eau de Toilette 100ml", gender="Men", size="100", price="43.49", qty=5,
     pyr=[("Top", "Bergamot, Lemon, Mandarin"), ("Heart", "Cardamom, Ginger, Violet Leaf"), ("Base", "Vetiver, White Woods, Ambroxan")],
     family="Woody · Citrus · Spicy", best_for="Daytime, work and casual evenings – all year round",
     hook="A crisp, masculine woody scent – zesty bergamot and lemon, a spicy lift of cardamom and ginger, and a clean vetiver-wood base.",
     opening="DSquared² Wood For Him Eau de Toilette 100ml is a fresh, woody men's fragrance launched in 2018 as the masculine half of the brand's Wood duo. "
             "It opens with a bright citrus trio of bergamot, lemon and mandarin. "
             "The heart brings warmth and texture with cardamom and ginger, cooled by green violet leaf. "
             "The Wood promise is delivered in the base, where vetiver, white woods and ambroxan create a dry, clean and modern woody trail. "
             "As an eau de toilette, it feels energetic and easy to wear from morning to evening.",
     love=[("Fresh meets woody", "a lively citrus start that settles into a smart, understated woodiness."),
           ("Versatile everyday scent", "clean enough for the office, with enough spice for an evening out."),
           ("Natural-looking bottle", "part of the Wood line, recognisable by its wooden cap."),
           ("Great gift for him", "an easy choice for someone who likes fresh, modern fragrances.")],
     faqs=[("Is Wood For Him the same as Wood Pour Homme?", "Yes. It is sold as Wood For Him by DSquared² and as Wood Pour Homme by many retailers – the same 2018 men's eau de toilette."),
           ("Is it a fresh or a warm fragrance?", "Both, in turn: it starts fresh and citrusy, picks up gentle spice from cardamom and ginger, then dries down to clean, dry woods."),
           ("Is it different from He Wood?", "Yes. He Wood is an earlier DSquared² men's line; Wood For Him is the 2018 fragrance in the Wood duo with Wood For Her.")],
     note="EAN 8011003845705 not found on a retail page (sequence matches Wood For Her 8011003845583 family). Notes = The Perfume Shop (Wood Pour Homme) + ScentVerdict + NST (bergamot, lemon, mandarin / cardamom, ginger, violet leaf / vetiver, white woods, ambroxan). "
          "EDT 100ml = Lookfantastic + ScentVerdict sizes. 2018 = TPS + ScentVerdict + NST. Woody = TPS + ScentVerdict; citrus/spicy family descriptors from the pyramid. Wooden cap = range feature (brand + HN pages). "
          "Parfumo 'Wood for Him' 2006 (Joelle Nealy) is an unrelated product – ignored. Perfumers (NST only) left out. Men = supplier + sources.",
     seo_t="DSquared2 Wood For Him Eau de Toilette 100ml – Men's Woody Citrus",
     seo_d="Shop DSquared2 Wood For Him 100ml Eau de Toilette for men. A fresh woody fragrance with bergamot, cardamom, ginger and vetiver. Free UK delivery over £40.",
     of=["Woody", "Citrus", "Spicy"], fr=["Woody", "Citrus", "Spicy"], pname="Wood For Him Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 2 Wood EDT 100ml
frag(bc="8011003864294", vendor=D2, title="DSquared² 2 Wood Eau de Toilette 100ml", gender="Unisex", size="100", price="35.49", qty=5,
     pyr=[("Top", "Citron, Lemon, Pink Pepper"), ("Heart", "Vetiver, Silver Fir, Cedarwood"), ("Base", "Amber, Musk")],
     family="Citrus · Woody", best_for="Everyday wear, warm days and relaxed weekends – spring and summer especially",
     hook="A sunny, sharable woody citrus – zesty citron and lemon with pink pepper over green vetiver, fir and cedar.",
     opening="DSquared² 2 Wood Eau de Toilette 100ml is a unisex fragrance from the Wood collection, made to be worn by anyone. "
             "It opens with a tangy burst of citron and lemon, sharpened by a spark of pink pepper. "
             "The heart is where the 2 Wood idea comes alive: vetiver, silver fir and cedarwood build a structured, outdoorsy woodiness. "
             "It settles on soft amber and musk, giving the woods a warm, skin-close finish. "
             "As an eau de toilette, it feels light, fresh and easy to reapply.",
     love=[("Made to share", "a gender-free woody citrus that suits anyone who likes fresh, clean scents."),
           ("Citrus with depth", "the woods and amber stop the lemon from fading into a simple cologne."),
           ("Bark-textured cap", "a clear bottle topped with a magnetic, wood-like cap that echoes the collection's theme."),
           ("Great everyday value", "a 100ml bottle that is easy to reach for every day.")],
     faqs=[("Is 2 Wood for men or women?", "It is designed as a unisex fragrance, so it works equally well on anyone."),
           ("How does 2 Wood compare to the original Wood scents?", "Wood For Him and Wood For Her are a gendered pair; 2 Wood is a single shared scent with a brighter, lemon-led opening and a vetiver and cedar heart."),
           ("Is it good for hot weather?", "Yes. Its zesty citrus top and light eau de toilette strength make it especially pleasant in spring and summer.")],
     note="EAN 8011003864294 not found on a retail page (Notino image paths show 8011003864287 for another size). Notes = dsquared2.com (2 Wood 50ml: citron, lemon, pink pepper / vetiver, silver fir, Alaskan cedarwood / amber, musk) + Escentual + NST; "
          "vulcanolide (Escentual + NST) left out for clarity. Notino UK lists a different pyramid (bergamot/cardamom/ambroxan – appears copied from Wood For Him) and calls it men's – not used. "
          "Unisex = brand + Escentual + NST + supplier. Citrus woody = Escentual. Bark-like magnetic cap = Escentual product + review; clear glass + wooden top = brand. Perfumers (Escentual only) and 2021 (NST only) left out.",
     seo_t="DSquared2 2 Wood Eau de Toilette 100ml – Unisex Woody Citrus",
     seo_d="Shop DSquared2 2 Wood 100ml Eau de Toilette, a unisex woody citrus fragrance with citron, lemon, pink pepper, vetiver and cedar. Free UK delivery over £40.",
     of=["Citrus", "Woody"], fr=["Citrus", "Woody", "Fresh"], pname="2 Wood Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Green Wood EDT 100ml
frag(bc="8011003852741", vendor=D2, title="DSquared² Green Wood Eau de Toilette 100ml", gender="Men", size="100", price="35.49", qty=5,
     pyr=[("Top", "Lemon, Santolina, Bourbon Pepper"), ("Heart", "Cedarwood, Vetiver, Resin"), ("Base", "Cypriol, Ambroxan, Musk")],
     family="Woody · Aromatic", best_for="Day or evening, outdoor weekends and casual wear – spring and autumn especially",
     hook="An earthy, aromatic woody scent – fresh lemon and herbal santolina, peppery spice, then cedar, vetiver and smoky cypriol.",
     opening="DSquared² Green Wood Eau de Toilette 100ml is a woody aromatic fragrance for men from the brand's Wood collection. "
             "It opens with fresh lemon and herbal santolina, warmed by a hint of bourbon pepper. "
             "The heart is solidly woody, with cedarwood and vetiver wrapped in a resinous accord. "
             "Its name is earned in this green, earthy character, which deepens in a base of cypriol, ambroxan and musk for a slightly smoky, grounded trail. "
             "As an eau de toilette, it stays fresh and wearable from day into evening.",
     love=[("Outdoorsy and earthy", "a green, forest-like woodiness for men who like natural-feeling scents."),
           ("Fresh start, rich finish", "the bright lemon opening gives way to a deeper, resinous base."),
           ("Emerald bottle", "green glass topped with a wooden cap from the Wood line."),
           ("Easy to gift", "a confident but approachable scent for partners, dads and brothers.")],
     faqs=[("What makes Green Wood different from Wood For Him?", "Green Wood is earthier and more aromatic, built on santolina, vetiver, resin and cypriol, while Wood For Him is a brighter citrus-spice woody."),
           ("Is Green Wood suitable for evenings?", "Yes. It is fresh enough for daytime, and its resinous, slightly smoky base also works well for evenings."),
           ("What is cypriol?", "Cypriol, also called nagarmotha, is an earthy, slightly smoky woody note that gives Green Wood its deep, grounded finish.")],
     note="EAN 8011003852741 appears in Notino UK image paths for Green Wood EDT (not labelled). Notes = Escentual + Notino UK (lemon, santolina, bourbon pepper / cedar, vetiver, resin / cypriol (nagarmotha), ambroxan, musk). "
          "Woody aromatic = Escentual + Notino. Green glass + wooden cap = Escentual + Notino. Day or evening = Notino. Launch 2019 (Notino only) left out. EDT 100ml = Escentual + Lookfantastic + Harvey Nichols. Men = supplier + sources.",
     seo_t="DSquared2 Green Wood Eau de Toilette 100ml – Men's Woody Aromatic",
     seo_d="Shop DSquared2 Green Wood 100ml Eau de Toilette for men. An earthy woody aromatic with lemon, santolina, cedar and vetiver. Free UK delivery over £40.",
     of=["Woody", "Aromatic"], fr=["Woody", "Fresh", "Citrus"], pname="Green Wood Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Icon Pour Femme set 100 + 10 + bag
frag(bc="8011003903436", vendor=D2, title="DSquared² Icon Pour Femme Eau de Parfum 100ml Gift Set with Travel Spray and Cosmetic Bag",
     gender="Women", size="100", price="43.99", qty=5,
     pyr=[("Top", "Citrus Notes"), ("Heart", "Jasmine, Praline"), ("Base", "Sandalwood, Vanilla")],
     family="Floral · Fruity · Amber", best_for="Gifting, travel and evenings out – autumn and winter especially",
     hook="Icon Pour Femme at home and on the go – a 100ml eau de parfum of citrus, jasmine and praline, plus a 10ml travel spray and a cosmetic bag.",
     opening="The DSquared² Icon Pour Femme Gift Set for women pairs a full 100ml Icon Pour Femme Eau de Parfum with a 10ml travel spray of the same scent and an Icon cosmetic bag. "
             "The fragrance is described by the brand's retailers as distinctive, playful and confident: a citrus burst at the top, a heart of jasmine and praline, and a warm, sweet base of sandalwood and vanilla. "
             "Keep the large bottle on your dressing table and the mini in the bag for top-ups through the day. "
             "As an eau de parfum, it is made for a lasting, noticeable presence.",
     extra_blocks=[("What's Inside", ul(["DSquared² Icon Pour Femme Eau de Parfum spray, 100ml",
                                         "DSquared² Icon Pour Femme Eau de Parfum travel spray, 10ml",
                                         "DSquared² Icon cosmetic bag"]))],
     love=[("Two sizes, one scent", "a full bottle for home and a mini spray for the gym, office or holidays."),
           ("Useful extra", "the cosmetic bag keeps the travel spray and make-up essentials together."),
           ("Warm, feminine character", "sweet praline and vanilla are lifted by fresh citrus and jasmine."),
           ("Festive-ready", "a generous coffret that makes a stand-out Christmas or birthday gift.")],
     faqs=[("What is included in this Icon Pour Femme set?", "A 100ml Icon Pour Femme Eau de Parfum spray, a 10ml travel-size eau de parfum and an Icon cosmetic bag."),
           ("Is the 10ml travel spray the same fragrance?", "Yes. It is Icon Pour Femme Eau de Parfum in a small bottle, so you get the same scent for top-ups on the go."),
           ("Can I take the travel spray on a plane?", "At 10ml it is well under the usual 100ml cabin-liquid limit, so it can normally go in hand luggage in your clear liquids bag.")],
     note="EAN 8011003903436 = Galaxus AT (DSquared2 X-mas Coffret 2025 Icon Femme EDP 100ml + travel spray 10ml + cosmetic bag 15x10cm). Contents = Galaxus + Escentual + Justmylook + Cosmetify. "
          "Notes = The Perfume Shop + Superdrug + Escentual (citrus / jasmine, praline / sandalwood, vanilla); Justmylook adds pink pepper, musk – left out. Floral fruity amber = TPS + Superdrug + Escentual. "
          "'Distinctive, playful and confident' = TPS + Superdrug. Tin packaging (Escentual only) left out. Women = supplier + sources.",
     seo_t="DSquared2 Icon Pour Femme Eau de Parfum 100ml Gift Set with 10ml",
     seo_d="Shop the DSquared2 Icon Pour Femme gift set: 100ml Eau de Parfum, 10ml travel spray and cosmetic bag. Praline and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Gourmand"], fr=["Floral", "Jasmine", "Vanilla", "Sandalwood"], pname="Icon Pour Femme Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz + 10ml Eau de Parfum + Cosmetic Bag")

# ---------------------------------------------------------------- 8 Original Wood EDP 100ml
frag(bc="8011003872855", vendor=D2, title="DSquared² Original Wood Eau de Parfum 100ml", gender="Men", size="100", price="43.99", qty=5,
     pyr=[("Top", "Violet Leaf, Watery Notes, Cardamom"), ("Heart", "Silver Fir, Cedarwood, Vetiver"), ("Base", "Patchouli, Amber, Musk")],
     family="Woody · Fresh · Spicy", best_for="Daytime into evening, work and dinners – autumn and winter especially",
     hook="A forest-inspired woody scent – cool violet leaf and cardamom over silver fir, cedar and vetiver, finished with warm patchouli and amber.",
     opening="DSquared² Original Wood Eau de Parfum 100ml is an earthy, woody fragrance for men and a richer eau de parfum chapter in the brand's Wood collection. "
             "It opens with green violet leaf, a cool watery accord and aromatic cardamom. "
             "In the heart, silver fir, cedarwood and vetiver bring the forest to life – this is where the Original Wood name shows, with a clean, resinous woodiness. "
             "The base settles into patchouli, amber and musk for depth and warmth. "
             "It works as a fresh daytime scent that carries easily into the evening, with the extra staying power of an eau de parfum.",
     love=[("Woods you can feel", "fir, cedar and vetiver create a natural, forest-like character."),
           ("Day-to-night versatility", "fresh at first, warmer and deeper as the hours pass."),
           ("Eau de parfum strength", "a richer concentration than the Wood eaux de toilette."),
           ("A sophisticated gift", "a refined choice for men who prefer understated, woody fragrances.")],
     faqs=[("How is Original Wood different from Wood For Him?", "Original Wood is an eau de parfum with a greener, forest-like heart of fir, cedar and vetiver and a warmer patchouli-amber base; Wood For Him is a lighter citrus-spice eau de toilette."),
           ("Is Original Wood a fresh or a heavy fragrance?", "It sits in between: violet leaf and watery notes keep it fresh, while patchouli and amber give a warmer, grounded finish."),
           ("Can I wear it to the office?", "Yes. Its woody character is polished and not overpowering, so a couple of sprays works well for work.")],
     note="EAN 8011003872855 appears in Notino UK image paths for Original Wood EDP (not labelled). Notes = Escentual + Notino UK + Parfumo (identical: violet leaf, watery notes, cardamom / silver fir, cedar, vetiver / patchouli, amber, musk); origin words (Guatemalan, Haitian, Indonesian) left out. "
          "EDP 100ml = Escentual + Notino + Superdrug. Family: Escentual woody floral, Notino woody spicy/citrus, Parfumo woody fresh – summarised as woody fresh spicy. Day-to-evening = Escentual. Perfumer (Notino only) and 2022 (Parfumo only) left out. Men = supplier + sources.",
     seo_t="DSquared2 Original Wood Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop DSquared2 Original Wood 100ml Eau de Parfum for men. An earthy woody scent with violet leaf, cardamom, cedar and amber. Free UK delivery over £40.",
     of=["Woody", "Fresh", "Spicy"], fr=["Woody", "Fresh", "Spicy"], pname="Original Wood Eau de Parfum")

# ---------------------------------------------------------------- 9 Original Wood set 100 + 30 EDP
frag(bc="8011003919406", vendor=D2, title="DSquared² Original Wood Eau de Parfum 100ml Gift Set with 30ml", gender="Men", size="100", price="56.99", qty=5,
     pyr=[("Top", "Violet Leaf, Watery Notes, Cardamom"), ("Heart", "Silver Fir, Cedarwood, Vetiver"), ("Base", "Patchouli, Amber, Musk")],
     family="Woody · Fresh · Spicy", best_for="Gifting, travel and everyday wear – autumn and winter especially",
     hook="Double up on Original Wood – a 100ml eau de parfum and a 30ml bottle of the same green, woody scent.",
     opening="The DSquared² Original Wood Gift Set for men contains two Original Wood Eau de Parfum sprays: a 100ml bottle and a 30ml bottle. "
             "The scent starts cool and green with violet leaf, watery notes and cardamom, then moves into a heart of silver fir, cedarwood and vetiver that captures the feel of a forest. "
             "Patchouli, amber and musk give the dry-down its warm, grounded depth. "
             "Having two sizes means one can live at home while the smaller one travels in a gym bag, desk drawer or suitcase.",
     extra_blocks=[("What's Inside", ul(["DSquared² Original Wood Eau de Parfum spray, 100ml",
                                         "DSquared² Original Wood Eau de Parfum spray, 30ml"]))],
     love=[("130ml in total", "plenty of his favourite woody scent across two bottles."),
           ("Home and away", "keep the big bottle on the shelf and take the 30ml with you."),
           ("Earthy and refined", "fir, cedar and vetiver with a warm patchouli-amber finish."),
           ("Gift-ready", "a generous presentation set for Christmas, birthdays or Father's Day.")],
     faqs=[("What do I get in the Original Wood gift set?", "Two Original Wood Eau de Parfum sprays: one 100ml and one 30ml."),
           ("Are both bottles the same concentration?", "Yes. Both are eau de parfum, so the 30ml gives exactly the same scent and strength as the 100ml."),
           ("Who is this set ideal for?", "Men who already love Original Wood or enjoy natural, woody fragrances – the second bottle makes it great value for regular wearers.")],
     note="EAN 8011003919406 not found online (French Fragrance lists 8011003877287 for an earlier 100ml + 30ml edition; Galaxus 8011003903412 is a different 2 x 100ml set). Please check pack. "
          "Contents 100ml EDP + 30ml EDP = Cosmetify + PerfumeNZ + French Fragrance. Notes = Escentual + Notino UK + Parfumo (Original Wood EDP). Family summarised from Escentual/Notino/Parfumo. Men = supplier + sources.",
     seo_t="DSquared2 Original Wood Eau de Parfum 100ml Gift Set – Men's Woody",
     seo_d="Shop the DSquared2 Original Wood gift set for men: 100ml and 30ml Eau de Parfum. A woody scent with violet leaf, fir and cedar. Free UK delivery over £40.",
     of=["Woody", "Fresh", "Spicy"], fr=["Woody", "Fresh", "Spicy"], pname="Original Wood Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz + 30ml / 1 fl oz Eau de Parfum")

# ---------------------------------------------------------------- 10 Red Wood EDT 100ml
frag(bc="8011003852697", vendor=D2, title="DSquared² Red Wood Eau de Toilette 100ml", gender="Women", size="100", price="34.49", qty=5,
     pyr=[("Top", "Pink Pepper, Cranberry"), ("Heart", "Lychee, Rose, Magnolia"), ("Base", "Musk, Cedarwood, Amber Woods")],
     family="Fruity · Floral · Woody", best_for="Everyday wear, warm days and nights out – spring and summer especially",
     hook="A bold, juicy fruity floral – tart cranberry and pink pepper, lychee and rose, and a warm musk and amber-wood finish.",
     opening="DSquared² Red Wood Eau de Toilette 100ml is a fresh, confident fragrance for women from the Wood collection. "
             "It opens with a bright, tangy mix of pink pepper and cranberry. "
             "The heart is fruity and floral, with lychee, rose and magnolia. "
             "The Red Wood name comes together in the base: musk, cedarwood and amber woods add warmth beneath the red fruits, giving the scent a soft, sensual finish rather than a purely sweet one. "
             "As an eau de toilette, it is light and fresh enough for hot weather and everyday wear.",
     love=[("Fruity with a twist", "pink pepper adds a little spice to the juicy cranberry and lychee."),
           ("Soft woody warmth", "musk and amber woods leave a cosy trail that lingers gently."),
           ("Made to be noticed", "a confident, bright scent for women who like to stand out."),
           ("Easy gift", "a cheerful, crowd-pleasing fragrance at a great price for 100ml.")],
     faqs=[("What does Red Wood smell like?", "Juicy and bright at first, with cranberry and pink pepper, then a rosy lychee heart and a warm, musky wood base."),
           ("How is Red Wood different from Wood For Her?", "Red Wood is fruitier and bolder, built on cranberry, lychee and rose; Wood For Her is a fresher citrus-floral with mandarin, magnolia and jasmine."),
           ("Is Red Wood good for summer?", "Yes. It is an eau de toilette with a fresh fruity character, so it is easy to wear in warm weather.")],
     note="EAN 8011003852697 not found on a retail page (Notino image paths show 8011003852680, likely another size). Notes = Escentual + Notino UK (pink pepper, cranberry / lychee, rose, magnolia / musk, cedar, amber woods). "
          "Fruity = Escentual + Notino; woody (Escentual), floral (Notino). Fresh enough for hot weather = Notino; 'designed to be noticed' = Escentual. Bottle colour (Escentual only) left out. EDT 100ml = Escentual + Lookfantastic + Harvey Nichols. Women = supplier + sources.",
     seo_t="DSquared2 Red Wood Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop DSquared2 Red Wood 100ml Eau de Toilette for women. A fruity floral woody with pink pepper, cranberry, lychee and rose. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Rose", "Woody"], pname="Red Wood Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d09")
