import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette Intense", abbr="EDT")
ZV, ZM, AV = "Zadig & Voltaire", "Zimaya", "Avène"
FLOZ["40"] = "1.35 fl oz"; FLOZ["300"] = "10.1 fl oz"

# ---------------------------------------------------------------- 1 This Is Really Her! EDP Intense 50ml
frag(bc="3423222106140", vendor=ZV, title="Zadig & Voltaire This Is Really Her! Eau de Parfum Intense 50ml", gender="Women", size="50", price="41.49", qty=5,
     pyr=[("Top", "Pink Berries, Basil"), ("Heart", "Metallic Rose Accord, Chestnut Accord"), ("Base", "Patchouli, Honey, Vanilla")],
     family="Floral · Amber", best_for="Day-to-night wear, evenings out and parties – autumn and winter especially",
     hook="A daring floral amber with a rock-and-roll edge – bright pink berries, a metallic rose and a warm honey-patchouli trail.",
     opening="Zadig & Voltaire This Is Really Her! Eau de Parfum Intense 50ml is a bold women's fragrance launched in 2024 as a new chapter of the This Is Her! line, created by perfumer Sidonie Lancesseur. "
             "It opens with sparkling pink berries and a fresh, green touch of basil. "
             "The heart brings an unusual metallic rose accord alongside a smooth chestnut accord, giving the floral side a modern, slightly edgy shine. "
             "It dries down on patchouli, honey and vanilla for a warm, ambery finish. "
             "The 'Intense' shows in that richer, deeper base, made to carry the scent from day into night.",
     love=[("A rose that breaks the rules", "the metallic rose and chestnut heart feel nothing like a classic powdery floral."),
           ("Day into night", "an intense eau de parfum with the depth to stay with you from the afternoon to late evening."),
           ("Gold metallic bottle", "a gold-toned, metallic-look flacon made with 15% recycled glass and lighter than the classic This Is Her! bottle."),
           ("Gift for the bold", "a great present for someone who loves sweet, warm scents with a twist.")],
     faqs=[("How is This Is Really Her! different from This Is Her!?", "This Is Really Her! is a separate, more intense fragrance in the same family. Instead of the original's creamy style, it centres on pink berries, a metallic rose and chestnut heart and a warm honey-patchouli base."),
           ("Is it sweet?", "It has a soft sweetness from the berries, honey and vanilla, balanced by green basil and earthy patchouli, so it reads warm and ambery rather than sugary."),
           ("Where should I spray it for the best effect?", "Spray it on pulse points such as the wrists and neck, where the warmth of the skin helps the scent develop and project.")],
     note="EDP Intense 50ml, This Is Really Her!, 2024, perfumer Sidonie Lancesseur = The Perfume Shop + Woolworths ZA (+ Sephora UK for 50ml EDP Intense). Supplier calls it EDP; retailers name it 'Eau de Parfum Intense' – title uses the retail name. "
          "EAN 3423222106140 not found online (TPS shows 3423222106133 for the 30ml; 106140 for 50ml plausible). "
          "Notes: top pink berries + basil, heart metallic rose + chestnut = TPS + Sephora UK + Woolworths. BASE CONFLICT: TPS + Sephora note lists say labdanum, patchouli, sandalwood; TPS + Sephora description text and Woolworths list say honey, patchouli, vanilla – honey/vanilla used (3 mentions), please check. "
          "Floral amber = TPS + Sephora + Woolworths. Gold metallic bottle, 15% recycled glass = TPS + Sephora + Woolworths. Women = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Really Her! EDP Intense 50ml – Women's Floral",
     seo_d="Shop Zadig & Voltaire This Is Really Her! 50ml Eau de Parfum Intense for women. A floral amber with pink berries, a metallic rose and honey.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Rose", "Fruity", "Vanilla"], pname="This Is Really Her! Eau de Parfum Intense",
     concl="Eau de Parfum Intense", status="needs-review")

# ---------------------------------------------------------------- 2 This Is Really Him! EDT Intense 100ml
frag(bc="3423222106706", vendor=ZV, title="Zadig & Voltaire This Is Really Him! Eau de Toilette Intense 100ml", gender="Men", size="100", price="55.49", qty=5,
     pyr=[("Top", "Grapefruit, Lemon"), ("Heart", "Metallic Orange Blossom Accord"), ("Base", "Palo Santo, Ambery Woods")],
     family="Woody · Amber · Citrus", best_for="Day-to-night wear, nights out and weekends – all year round",
     hook="A bright, daring woody amber – zesty grapefruit and lemon, a metallic orange blossom and smooth palo santo.",
     opening="Zadig & Voltaire This Is Really Him! Eau de Toilette Intense 100ml is a bold men's fragrance launched in 2024 and created by perfumer Natalie Lorson. "
             "It opens with a luminous burst of grapefruit and bright lemon. "
             "The heart turns unexpected with a metallic orange blossom accord, adding a clean, slightly cool floral shine. "
             "It settles on palo santo and ambery woods, giving a warm, resinous trail. "
             "As an eau de toilette intense, it pairs the freshness of an EDT with a deeper, woodier base that keeps going from day into night.",
     love=[("Fresh with depth", "the citrus opening feels energising, while palo santo and amber woods give it real substance."),
           ("Something different", "the metallic orange blossom heart sets it apart from typical fresh men's scents."),
           ("Silver statement bottle", "a sleek silver-toned bottle with a metal-finish Zadig & Voltaire label, made with 15% recycled glass."),
           ("Generous 100ml", "a large bottle for anyone who wants it as their everyday signature.")],
     faqs=[("How is This Is Really Him! different from This Is Him!?", "It is a separate, more intense take on the line: a citrus opening, a metallic orange blossom heart and a palo santo and amber wood base, rather than the original's creamy woody style."),
           ("Is it suitable for the office?", "Yes. The citrus top and clean orange blossom make it easy to wear in the daytime, and a couple of sprays are enough for a close, polished trail."),
           ("What is palo santo?", "Palo santo is a South American wood known for its warm, softly smoky and resinous scent. Here it gives the drydown its calm, woody warmth.")],
     note="EDT Intense, This Is Really Him!, 2024, perfumer Natalie Lorson = The Perfume Shop + Woolworths ZA; Sephora UK lists 50ml and 100ml EDT Intense. Supplier calls it EDT; retailers name it 'Eau de Toilette Intense' – title uses the retail name. "
          "EAN 3423222106706 not found online (TPS shows 3423222106188 for the 50ml). "
          "Notes = TPS + Sephora UK (identical: grapefruit, lemon / metallic orange blossom accord / palo santo, ambery woods); Woolworths note list is copied from the women's version, its prose matches TPS/Sephora. "
          "Woody amber = TPS + Sephora + Woolworths. Silver bottle, metal-finish label, 15% recycled glass = TPS + Sephora. Palo santo explanation is general knowledge. Men = supplier + sources.",
     seo_t="Zadig & Voltaire This Is Really Him! EDT Intense 100ml – Men's Woody",
     seo_d="Shop Zadig & Voltaire This Is Really Him! 100ml Eau de Toilette Intense for men. A woody amber with grapefruit, orange blossom and palo santo.",
     of=["Woody", "Oriental", "Citrus"], fr=["Citrus", "Woody", "Floral"], pname="This Is Really Him! Eau de Toilette Intense", **EDT)

# ---------------------------------------------------------------- 3 Zimaya Abadi Opulent EDP 100ml
frag(bc="6290171075097", vendor=ZM, title="Zimaya Abadi Opulent Eau de Parfum 100ml", gender="Men", size="100", price="28.49", qty=1,
     pyr=[("Top", "Lavender, Bergamot"), ("Heart", "Geranium, Juniper Berries"), ("Base", "Frankincense, Oud")],
     family="Aromatic · Fougère · Woody", best_for="Evenings and formal occasions – autumn and winter especially",
     hook="A refined aromatic fougère with an Eastern soul – fresh lavender and bergamot over smoky frankincense and oud.",
     opening="Zimaya Abadi Opulent Eau de Parfum 100ml is a men's fragrance that blends classic fresh aromatics with the warmth of Middle Eastern perfumery. "
             "It opens clean and bright with lavender and bergamot. "
             "The heart turns green and gently spicy with geranium and juniper berries. "
             "It dries down on frankincense and oud, adding a smoky, resinous depth – this is where the 'Opulent' comes through, turning a fresh fougère into something richer and more luxurious. "
             "As an eau de parfum, it has a confident, lasting presence.",
     love=[("Fresh meets oud", "a familiar barbershop-style lavender opening that settles into a warm, resinous oud finish."),
           ("Smart and grown-up", "the incense-and-wood drydown suits dinners, events and dressing up."),
           ("Cool-weather favourite", "its warmth makes it a natural choice for autumn and winter evenings."),
           ("Great value", "a full 100ml eau de parfum at an easy-to-gift price.")],
     faqs=[("Is Abadi Opulent a heavy oud fragrance?", "No. The oud sits in the base with frankincense, under a fresh lavender and bergamot opening, so it feels aromatic and polished rather than dense or medicinal."),
           ("How is it different from Abadi Saga?", "They are separate fragrances in Zimaya's Abadi range. Abadi Opulent is the aromatic fougère of the two, built on lavender, geranium, frankincense and oud."),
           ("Who makes Zimaya?", "Zimaya is a fragrance house from the Afnan family of brands, known for Middle Eastern-inspired perfumes at accessible prices.")],
     note="Notes = Lyko + Parfumo + FilledWithBarakah (identical: lavender, bergamot / geranium, juniper berries / frankincense, oud). Aromatic fougère = Lyko; fresh/oriental accords = Parfumo. "
          "EDP 100ml men = Lyko + FilledWithBarakah + Parfumo (men, 2025). Zimaya by Afnan = FilledWithBarakah title (Abadi Saga is a different product already in store). EAN 6290171075097 not found online. Men = supplier + sources.",
     seo_t="Zimaya Abadi Opulent Eau de Parfum 100ml – Men's Aromatic Fougère",
     seo_d="Shop Zimaya Abadi Opulent 100ml Eau de Parfum for men. An aromatic fougère with lavender, geranium, frankincense and oud. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Woody"], fr=["Lavender", "Citrus", "Woody"], pname="Abadi Opulent Eau de Parfum")

# ---------------------------------------------------------------- 4 Cicalfate+ Scar Gel 40ml
item("Skincare", "3282771000985", "Avène Cicalfate+ Remodeling Scar Gel 40ml", AV, "Unisex", "25.99", 4,
     "Face Gel", "40", "ml", "body-lotion", GPC["skin-care"], {"product-form": ["Gel"]},
     [AV, "Unisex", "Skincare", "Scar Gel", "Cicalfate", "Sensitive Skin", "Silicone", "Fragrance-Free"],
     ("Avène Cicalfate+ Remodeling Scar Gel 40ml – Silicone Scar Care",
      "Shop Avène Cicalfate+ Remodeling Scar Gel 40ml, a silicone-rich massage gel with Thermal Spring Water that helps improve the look of healed scars."),
     "A silicone-rich, soothing massage gel that helps healed scars look smoother, flatter and less red.",
     "Avène Cicalfate+ Remodeling Scar Gel 40ml is a unisex scar care gel for the face and body, designed for sensitive skin once a wound has fully healed. "
     "It is made for recent or established scars, including those after surgery, dermatological procedures or everyday injuries. "
     "A high silicone content forms a protective film that helps limit water loss, while Avène Thermal Spring Water soothes and hyaluronic acid hydrates. "
     "Its pro-massage gel texture makes the twice-daily scar massage easy, and Avène says visible improvement may appear after around three weeks of regular use.",
     [keys(("Silicones (dimethicone, dimethiconol)", "form a protective, breathable film that limits water loss and helps soften the look of scars."),
           ("Avène Thermal Spring Water", "Avène's signature soothing ingredient for sensitive skin."),
           ("Sodium hyaluronate (hyaluronic acid)", "helps keep the scar area hydrated."),
           ("C+-Restore", "Avène's postbiotic active derived from its Thermal Spring Water, included to support skin repair.")),
      how("Use only on fully healed (re-epithelialised) skin – never on an open wound.",
          "Apply to clean, dry skin twice a day, gently massaging it into the scar.",
          "Continue regularly; scars tend to respond best when treatment starts while they are recent.",
          "In the sun, protect the scar with an SPF 50+ sunscreen, reapplied regularly.")],
     [("Brand", AV), ("Product Name", "Cicalfate+ Remodeling Scar Gel"), ("Product Type", "Silicone scar gel"),
      ("Volume", "40ml / 1.35 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; healed scars on face and body"),
      ("Key Ingredients", "Silicones, Avène Thermal Spring Water, hyaluronic acid"), ("Best For", "Post-surgical, post-procedure and everyday scars, morning and evening")],
     [("Made for scar massage", "the slippy gel texture glides over the skin, making daily massage comfortable."),
      ("Gentle on sensitive skin", "fragrance-free, alcohol-free and paraben-free, with soothing Thermal Spring Water."),
      ("Face and body", "suitable for scars anywhere, from small marks to post-surgery scars."),
      ("Clinically tested", "in Avène's study, 98% of users said their marks looked smoother after three weeks of twice-daily use.")],
     [("Can I use it on a fresh wound?", "No. Apply it only once the skin has fully closed and healed. Ask your doctor or nurse if you are unsure."),
      ("How long should I use it for?", "Use it twice a day consistently. Avène reports visible improvement after around three weeks, with further results over several months; retailers mention use for up to six months."),
      ("Can children use it?", "Retailers describe it as suitable for children from one year old as well as adults. For complex scarring, check with a doctor or dermatologist first.")],
     "done",
     "EAN 3282771000985 = Superdrug (Cicalfate+ Remodeling Scar Gel 40ml) + Care to Beauty. Silicone-rich/pro-massage gel, Thermal Spring Water, sodium hyaluronate, twice daily on healed skin, SPF 50+ = Superdrug + Medino + Care to Beauty. "
     "25% Dermo-Silicone complex = Medino only (left out). C+-Restore = Care to Beauty only (brand ingredient, kept as named). 98% smoother after 3 weeks (53 subjects) = Superdrug; ~3 weeks = Care to Beauty + Medino. "
     "From 1 year old = Care to Beauty + Medino; fragrance/alcohol/paraben-free = Care to Beauty (+ Medino fragrance-free). Taxonomy Lotions & Moisturizers (no scar category); no age-group set (suits children). Unisex = supplier.")

# ---------------------------------------------------------------- 5 Cleanance Aqua-Gel 50ml
item("Skincare", "3282770146394", "Avène Cleanance Aqua-Gel 50ml", AV, "Unisex", "26.99", 4,
     "Face Gel", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [AV, "Unisex", "Skincare", "Moisturiser", "Cleanance", "Oily Skin", "Mattifying", "Niacinamide"],
     ("Avène Cleanance Aqua-Gel 50ml – Mattifying Moisturiser for Oily Skin",
      "Shop Avène Cleanance Aqua-Gel 50ml, a light mattifying gel moisturiser with niacinamide for oily, blemish-prone skin. Free UK delivery over £40."),
     "A fresh, weightless gel moisturiser that hydrates oily skin while keeping shine and the look of pores under control.",
     "Avène Cleanance Aqua-Gel 50ml is a unisex mattifying moisturiser for combination to oily skin that is prone to blemishes. "
     "Its water-light gel texture sinks in quickly, giving up to 24 hours of hydration without a greasy feel. "
     "Niacinamide helps balance the look of shine and pores, while Avène Thermal Spring Water soothes skin that can be easily irritated. "
     "Used morning and evening, it leaves the complexion fresh, matte and comfortable – and it makes a smooth base for make-up.",
     [keys(("Niacinamide", "helps reduce the look of shine and visibly refines pores."),
           ("Avène Thermal Spring Water", "soothes and calms sensitive, blemish-prone skin."),
           ("Vitamin E", "an antioxidant that helps protect the skin.")),
      how("Use morning and evening on clean skin.",
          "Apply to the face and neck with the spatula provided, after any serum.",
          "Let it absorb before applying make-up.")],
     [("Brand", AV), ("Product Name", "Cleanance Aqua-Gel"), ("Product Type", "Mattifying gel moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Combination to oily, blemish-prone skin"),
      ("Key Ingredients", "Niacinamide, Avène Thermal Spring Water, vitamin E"), ("Best For", "Daily morning and evening hydration and a matte finish")],
     [("Hydration without heaviness", "a fresh gel that moisturises for up to 24 hours but never feels oily."),
      ("Shine under control", "in Avène's 44-person study, skin looked visibly more matte with twice-daily use over 28 days."),
      ("Make-up ready", "the matte, smooth finish works well under foundation."),
      ("Kind to sensitive skin", "Avène Thermal Spring Water helps keep breakout-prone skin calm.")],
     [("Will it make oily skin feel greasy?", "No. It is a light aqua-gel designed for oily and combination skin, so it hydrates while helping to keep shine down."),
      ("Can I use it with blemish treatments?", "Yes. It is part of the Cleanance range for blemish-prone skin and can be used after a serum or treatment, morning and evening."),
      ("Is it suitable for combination skin?", "Yes. Retailers recommend it for combination and oily skin, including skin with imperfections.")],
     "done",
     "Boots IE (Cleanance Aqua Gel moisturiser 50ml) + Escentual (Cleanance Mattifying Aqua-Gel 50ml): oily/combination skin with imperfections, 24h hydration, niacinamide, Thermal Spring Water, 44-subject 28-day matte study, AM+PM on face and neck. "
     "Spatula = Boots; vitamin E = Escentual only (kept as minor ingredient), monolaurin/'immediately tightens pores'/'50% less shine' = Escentual only (left out). Escentual's 'fragrance-free' contradicts its own INCI (parfum) – no fragrance claim made. EAN 3282770146394 not confirmed online. Unisex = supplier.")

# ---------------------------------------------------------------- 6 Cleanance Cleansing Gel 200ml
item("Skincare", "3282770139204", "Avène Cleanance Cleansing Gel 200ml", AV, "Unisex", "22.49", 5,
     "Cleansing Gel", "200", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Gel"]},
     [AV, "Unisex", "Skincare", "Cleanser", "Cleanance", "Oily Skin", "Blemish-Prone", "Soap-Free"],
     ("Avène Cleanance Cleansing Gel 200ml – Soap-Free Cleanser for Oily Skin",
      "Shop Avène Cleanance Cleansing Gel 200ml, a soap-free foaming gel that removes excess oil and impurities from oily, blemish-prone skin without drying."),
     "A soap-free foaming gel that clears away excess oil and impurities while keeping blemish-prone skin calm and comfortable.",
     "Avène Cleanance Cleansing Gel 200ml is a unisex daily cleanser for oily, blemish-prone skin, suitable for teenagers and adults. "
     "It lathers into a gentle foam that lifts away dirt, impurities and excess sebum without stripping or drying the skin. "
     "Zinc gluconate and milk thistle extract help keep the skin looking clearer and more matte, while Avène Thermal Spring Water soothes. "
     "It can be used on both the face and body, making it a handy choice for breakouts on the back and chest too.",
     [keys(("Milk thistle fruit extract", "a plant extract included to help target blemishes and blackheads."),
           ("Zinc gluconate", "helps regulate the look of excess oil for a mattified finish."),
           ("Avène Thermal Spring Water", "soothes and helps reduce the look of redness.")),
      how("Use morning and/or evening.",
          "Apply to damp skin on the face or body and work into a lather.",
          "Rinse thoroughly and pat dry.",
          "Follow with your Cleanance moisturiser or treatment.")],
     [("Brand", AV), ("Product Name", "Cleanance Cleansing Gel"), ("Product Type", "Soap-free foaming gel cleanser"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, blemish-prone skin – teenagers and adults"),
      ("Key Ingredients", "Milk thistle extract, zinc gluconate, Avène Thermal Spring Water"), ("Best For", "Daily morning and evening cleansing of face and body")],
     [("Clean without the tight feeling", "a soap-free formula that removes oil without leaving skin dry."),
      ("Fresh, matte finish", "helps keep shine at bay after cleansing."),
      ("Face and body", "works just as well on breakouts on the back and chest."),
      ("Large 200ml tube", "plenty for twice-daily use.")],
     [("Can teenagers use it?", "Yes. It is designed for oily, blemish-prone skin in both teenagers and adults."),
      ("Does it remove make-up?", "It is a cleansing gel that lifts away impurities and excess oil; retailers note it also removes make-up, though heavy or waterproof make-up may need a dedicated remover first."),
      ("Will it dry out my skin?", "It is soap-free and made to cleanse without stripping. Follow with a moisturiser suited to oily skin, such as Cleanance Aqua-Gel.")],
     "done",
     "Superdrug (Cleanance Gel Cleanser 200ml, EAN 3282770207736 – newer code/formula) + Chemist Warehouse AU (Cleanance Cleansing Gel 200ml): soap-free, oily/blemish-prone skin, removes excess sebum without drying, Thermal Spring Water, zinc gluconate, milk thistle extract, morning/evening on damp skin, lather, rinse. "
     "Face and body = Superdrug + Chemist Warehouse (backne). Teens+adults and make-up removal = Chemist Warehouse only (kept softly worded). Comedoclastin name = Superdrug only (left out). "
     "Our EAN 3282770139204 not confirmed online – may be an older pack of the same product. Contains fragrance per both INCI lists. Unisex = supplier.")

# ---------------------------------------------------------------- 7 Hyaluron Activ B3 Night Cream 40ml
item("Skincare", "3282770153200", "Avène Hyaluron Activ B3 Multi-Intensive Night Cream 40ml", AV, "Unisex", "38.49", 5,
     "Face Cream", "40", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [AV, "Unisex", "Skincare", "Night Cream", "Hyaluron Activ B3", "Anti-Ageing", "Retinal", "Niacinamide"],
     ("Avène Hyaluron Activ B3 Multi-Intensive Night Cream 40ml – Anti-Ageing",
      "Shop Avène Hyaluron Activ B3 Multi-Intensive Night Cream 40ml with retinal, niacinamide and hyaluronic acid for smoother, firmer-looking skin."),
     "A smoothing anti-ageing night cream with retinal, niacinamide and hyaluronic acid for skin that looks rested and firmer by morning.",
     "Avène Hyaluron Activ B3 Multi-Intensive Night Cream 40ml is a unisex anti-ageing night cream for adults who want to target fine lines, loss of firmness and dullness. "
     "It combines 0.1% retinal and 2% niacinamide with hyaluronic acid in a soft, non-sticky cream that works overnight. "
     "Skin feels smoother on waking, and with regular use it looks firmer and more revitalised, with fine lines visibly reduced. "
     "The formula is 97% natural-origin with no animal-origin ingredients, presented in a recyclable glass jar.",
     [keys(("Retinal (0.1%)", "a vitamin A derivative that helps visibly reduce fine lines and wrinkles."),
           ("Niacinamide (2%)", "vitamin B3, which helps improve skin texture and radiance."),
           ("Hyaluronic acid", "hydrates and helps skin look plumper and smoother.")),
      how("Use in the evening on clean skin.",
          "Apply to the face, neck and décolleté, alone or after a serum.",
          "If you feel tingling, space out applications at first.",
          "Use a daily SPF in the morning when using retinoid products.")],
     [("Brand", AV), ("Product Name", "Hyaluron Activ B3 Multi-Intensive Night Cream"), ("Product Type", "Anti-ageing night cream"),
      ("Volume", "40ml / 1.35 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Adult, ageing skin"),
      ("Key Ingredients", "0.1% retinal, 2% niacinamide, hyaluronic acid"), ("Best For", "Evening anti-ageing routine, all year round")],
     [("Works while you sleep", "wake up to skin that feels smoother and looks more rested."),
      ("Triple-action formula", "retinal, niacinamide and hyaluronic acid together target lines, firmness and hydration."),
      ("Soft, non-sticky texture", "comfortable under your pillow, with no oily finish."),
      ("Eco-designed", "97% natural-origin ingredients in a recyclable glass jar.")],
     [("Can I use it during pregnancy?", "No. Retailers state it is not suitable for use when pregnant or breastfeeding because it contains retinal."),
      ("Is it suitable for retinoid beginners?", "It contains a measured 0.1% retinal. If you feel tingling at first, Avène advises spacing out applications until your skin adjusts."),
      ("How soon will I see results?", "Skin feels smoother the next morning; in Avène's consumer test, most users said their skin felt firmer after 15 days and revitalised after 28 days.")],
     "done",
     "Chemist Warehouse AU + Amcal AU (identical brand copy): 0.1% retinal, 2% niacinamide, hyaluronic acid, smoother on waking, firmer/fewer lines after 2 weeks, 70-consumer 28-day test (90%/84%/79%), 97% natural origin, no animal-origin ingredients, recyclable glass jar, not for pregnancy/breastfeeding. "
     "How to use (evening, face/neck/décolleté, space out if tingling) = Chemist Warehouse only; CW mentions 'two pumps' while both say jar – pump wording left out. Morning SPF tip is general retinoid advice. "
     "Lookfantastic/Cult Beauty list it as 'for Ageing Skin 40ml' (pages not readable). EAN 3282770153200 not confirmed online. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Hydrance Aqua-Gel 50ml
item("Skincare", "3282770203493", "Avène Hydrance Aqua-Gel Moisturiser 50ml", AV, "Women", "30.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [AV, "Women", "Skincare", "Moisturiser", "Hydrance", "Dehydrated Skin", "Hyaluronic Acid", "Gel Cream"],
     ("Avène Hydrance Aqua-Gel Moisturiser 50ml – Dehydrated Skin",
      "Shop Avène Hydrance Aqua-Gel Moisturiser 50ml, a fresh gel cream with hyaluronic acid for dehydrated, sensitive skin. Free UK delivery over £40."),
     "A fresh, bouncy gel cream that quenches dehydrated skin and doubles as an overnight hydrating mask.",
     "Avène Hydrance Aqua-Gel Moisturiser 50ml is a lightweight gel-cream for women with dehydrated, sensitive skin, giving up to 24 hours of hydration. "
     "Avène Thermal Spring Water, the first ingredient, soothes, while hyaluronic acid and glycerin help draw in and hold moisture. "
     "It can be used as a day cream on the face, neck and eye contour, or applied in a thicker layer as a night mask. "
     "Skin is left fresh, supple and comfortable, with a soft, healthy look.",
     [keys(("Avène Thermal Spring Water", "soothes and softens sensitive skin."),
           ("Hyaluronic acid (sodium hyaluronate)", "helps hydrate and plump the skin."),
           ("Glycerin", "a humectant that helps keep moisture in the skin.")),
      how("Morning: apply to the face, neck and eye contour.",
          "As a night mask: apply a thick layer in the evening and leave on overnight.",
          "Avoid direct contact with the eyes.")],
     [("Brand", AV), ("Product Name", "Hydrance Aqua-Gel"), ("Product Type", "Hydrating gel-cream moisturiser and night mask"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "Dehydrated, sensitive skin"),
      ("Key Ingredients", "Avène Thermal Spring Water, hyaluronic acid, glycerin"), ("Best For", "Daily hydration and an overnight moisture boost")],
     [("Two uses in one jar", "a light day moisturiser and a rich overnight mask."),
      ("Instant freshness", "the aqua-gel texture feels cool and refreshing on application."),
      ("Eye contour friendly", "can be smoothed gently around the eye area too."),
      ("Comfort for sensitive skin", "built around Avène's soothing Thermal Spring Water.")],
     [("How do I use it as a mask?", "In the evening, apply a thick layer to the face and leave it on overnight. Wake up to softer, more hydrated-looking skin."),
      ("Is it heavy enough for dry skin?", "It is designed for dehydrated skin that lacks water. Very dry skin that lacks oil may also want a richer cream from the Hydrance range."),
      ("Can I use it under make-up?", "Yes. As a light gel-cream it absorbs quickly and can be followed by sunscreen and make-up in the morning.")],
     "done",
     "EAN 3282770203493 = Superdrug (Hydrance Aqua-Gel Cream 50ml); stockfile also lists 3282770397925 (likely newer 'Hydrating Aqua-Gel Cream' pack, LF 17626156). Escentual (Hydrance Aqua Gel 50ml) second source. "
     "Thermal Spring Water, sodium hyaluronate, glycerin, day cream face/neck/eye contour, thick layer as night mask = Superdrug + Escentual. Dehydrated/sensitive skin, 24h hydration = Escentual (+ LF title 'for dehydrated skin'). "
     "Escentual says fragrance-free but Superdrug INCI lists fragrance – no fragrance claim made. 'Under make-up' FAQ is general. Women = supplier (brand markets it for all).")

# ---------------------------------------------------------------- 9 Thermal Spring Water 300ml
item("Skincare", "3282779003131", "Avène Thermal Spring Water Spray 300ml", AV, "Women", "20.99", 5,
     "Face Mist", "300", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Spray"]},
     [AV, "Women", "Skincare", "Face Mist", "Thermal Spring Water", "Sensitive Skin", "Soothing", "Setting Spray"],
     ("Avène Thermal Spring Water Spray 300ml – Soothing Face Mist",
      "Shop Avène Thermal Spring Water Spray 300ml, a soothing, softening mist for sensitive skin, after cleansing or to set make-up. Free UK delivery over £40."),
     "Avène's iconic soothing mist – pure Thermal Spring Water that calms, refreshes and softens sensitive skin in seconds.",
     "Avène Thermal Spring Water Spray 300ml is a multi-use facial mist for women with sensitive skin, and gentle enough for the whole family. "
     "It contains only Avène Thermal Spring Water, naturally low in minerals with a neutral pH, propelled by nitrogen into a fine, cooling mist. "
     "Spritz it after cleansing, before or after your skincare, or over make-up to set it. "
     "It also helps comfort skin that feels tight, dry or itchy, and can be used to cool skin after too much sun.",
     [("What's Inside", ul(["Avène Thermal Spring Water (Avene Aqua)", "Nitrogen (propellant)"])),
      how("Hold the can upright and do not shake.",
          "Spray a fine mist onto the face or body.",
          "Leave for 2–3 minutes, then gently pat dry with a tissue.",
          "Use as often as needed – for example: cleanse, spray, then moisturise.")],
     [("Brand", AV), ("Product Name", "Thermal Spring Water Spray"), ("Product Type", "Soothing face and body mist"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Women"), ("Skin Type", "All sensitive skin types; suitable for the family, babies from 6 months"),
      ("Key Ingredients", "Avène Thermal Spring Water"), ("Best For", "After cleansing, setting make-up and summer refreshment")],
     [("One ingredient", "nothing but Avène Thermal Spring Water, bottled in sterile conditions with nitrogen."),
      ("A dozen uses", "refresh, set make-up, soothe tight or dry skin or cool down after sun."),
      ("For the whole family", "gentle enough to share, including with babies from six months."),
      ("Big 300ml can", "the generous size for daily use at home.")],
     [("Why should I pat it dry?", "Avène recommends leaving the mist on for 2–3 minutes and then gently patting off the excess with a tissue, so the skin feels soothed without the water evaporating and leaving it tight."),
      ("Can I spray it over make-up?", "Yes. A fine mist over your finished make-up helps set it and refreshes the skin through the day."),
      ("Is it safe for babies?", "Yes. Avène says it is suitable for the whole family, including babies from six months old, for example on the nappy area.")],
     "done",
     "EAN 3282779003131 = Superdrug (Thermal Spring Water Spray 300ml). Boots IE second source. Ingredients (Avene Aqua + nitrogen), low mineral/neutral pH, uses (sunburn, nappy area, tight/dry/itchy skin, after cleansing, set make-up), "
     "family incl. babies from 6 months, hold upright/don't shake, leave 2-3 min and pat dry = Superdrug + Boots IE. Sterile bottling = Boots only. Taxonomy Toners (face mist); no age-group (babies too). Women = supplier (brand markets it for everyone).")

# ---------------------------------------------------------------- 10 Tolérance Control 40ml
item("Skincare", "3282770138801", "Avène Tolérance Control Soothing Skin Recovery Cream 40ml", AV, "Unisex", "29.49", 5,
     "Face Cream", "40", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [AV, "Unisex", "Skincare", "Moisturiser", "Tolérance Control", "Hypersensitive Skin", "Fragrance-Free", "Preservative-Free"],
     ("Avène Tolérance Control Soothing Skin Recovery Cream 40ml – Sensitive",
      "Shop Avène Tolérance Control Soothing Skin Recovery Cream 40ml, a minimal, fragrance-free cream that calms reactive skin and restores its barrier."),
     "A minimalist, fragrance-free recovery cream that calms hypersensitive skin within seconds and helps rebuild its barrier.",
     "Avène Tolérance Control Soothing Skin Recovery Cream 40ml is a unisex moisturiser for dry, hypersensitive, reactive or intolerant skin, suitable for adults and children. "
     "Its short ingredient list is built around Avène Thermal Spring Water and D-Sensinose, a postbiotic active that helps calm skin and reduce reactivity. "
     "Squalane and glycerin nourish and hydrate, helping to restore the skin barrier. "
     "The formula is fragrance-free and preservative-free, with 98% natural-origin ingredients, in a sterile tube designed to keep it pure.",
     [keys(("D-Sensinose (Aquaphilus dolomiae extract filtrate)", "Avène's postbiotic active that helps soothe skin and reduce its reactivity."),
           ("Avène Thermal Spring Water", "the first ingredient, known for its soothing properties."),
           ("Squalane and glycerin", "nourish and hydrate to help restore the skin barrier.")),
      how("Apply morning and evening to clean skin.",
          "Smooth over the face, neck and eye contour.",
          "Squeeze the tube gently and wipe the opening before closing.")],
     [("Brand", AV), ("Product Name", "Tolérance Control Soothing Skin Recovery Cream"), ("Product Type", "Soothing barrier-repair moisturiser"),
      ("Volume", "40ml / 1.35 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, hypersensitive, reactive or intolerant skin"),
      ("Key Ingredients", "D-Sensinose, Avène Thermal Spring Water, squalane, glycerin"), ("Best For", "Daily morning and evening care for reactive skin")],
     [("Calm in seconds", "in Avène's user study, skin felt calmer within 30 seconds of application."),
      ("Barrier support", "helps restore the skin barrier and comfort dryness-related irritation."),
      ("Nothing unnecessary", "fragrance-free, preservative-free and non-comedogenic, with a minimal ingredient list."),
      ("Eye-area friendly", "gentle enough to use on the eye contour too.")],
     [("Is it suitable for allergy-prone skin?", "Yes. It is made for hypersensitive, reactive, intolerant and allergy-prone skin, with a minimal, fragrance-free and preservative-free formula."),
      ("Why is it in a sterile tube?", "The sterile packaging keeps the cream free of contamination without preservatives, which can irritate very sensitive skin."),
      ("Can children use it?", "Retailers list it as suitable for adults and children. Apply it to the face, neck and eye area morning and evening.")],
     "done",
     "EAN 3282770138801 = Superdrug (Tolérance Soothing Skin Recovery Cream 40ml). Chemist Warehouse AU (Tolerance Control 40ml) second source. D-Sensinose postbiotic, Thermal Spring Water, squalane, glycerin, fragrance/preservative-free, 98% natural origin, "
     "calms in 30 seconds, AM+PM face/neck/eye contour = Superdrug + CW. Sterile tube + allergy-prone = Superdrug; adults and children, non-comedogenic, wipe opening = CW. "
     "Barrier restored in 48h (Superdrug) left out. Superdrug reviewers mention a recent reformulation. Unisex = supplier.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e34")
