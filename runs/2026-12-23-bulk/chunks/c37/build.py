import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c37"

# runtime additions (looked up / given by coordinator)
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
S = "SKIN1004"
EAN_NOTE = "EAN {} not found on any indexed retailer page (searched) – identity confirmed by name/size match only. "

# ---------------------------------------------------------------- 1 Tea-Trica BHA Foam 125ml
item("Skincare", "8809576261714", "SKIN1004 Madagascar Centella Tea-Trica BHA Foam 125ml", S, "Unisex", "19.99", 5,
     "Face Wash", "125", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Foam"]},
     [S, "Unisex", "Skincare", "Cleanser", "Foaming Cleanser", "Tea-Trica", "BHA", "Blemish-Prone Skin", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tea-Trica BHA Foam 125ml – Face Wash",
      "Shop SKIN1004 Madagascar Centella Tea-Trica BHA Foam 125ml, a foaming K-beauty face wash with salicylic acid, tea tree and centella for blemish-prone skin."),
     "A purifying foam cleanser for oily, blemish-prone skin that pairs salicylic acid with tea tree and soothing Madagascar centella.",
     "SKIN1004 Madagascar Centella Tea-Trica BHA Foam 125ml is a unisex Korean foaming face wash from the brand's Tea-Trica range, made for oily and blemish-prone skin. "
     "It lathers into a dense foam that lifts away excess oil and everyday impurities from the pores. "
     "Salicylic acid, a BHA, gently exfoliates and helps keep pores clear, while tea tree brings a purifying touch. "
     "Centella asiatica from Madagascar keeps the cleanse calm, so skin feels clean without that tight, stripped feeling.",
     [keys(("Salicylic acid (BHA)", "gently exfoliates and helps clear excess sebum from pores."),
           ("Tea tree", "a purifying botanical often chosen for blemish-prone skin."),
           ("Madagascar centella asiatica", "SKIN1004's signature calming ingredient.")),
      how("Work a small amount into a foam with wet hands.",
          "Gently massage over the face, avoiding the eye area.",
          "Rinse thoroughly with lukewarm water.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tea-Trica BHA Foam"), ("Product Type", "Foaming facial cleanser"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily and blemish-prone skin"),
      ("Key Ingredients", "Salicylic acid, tea tree, centella asiatica"), ("Best For", "Daily cleansing of oily, breakout-prone skin")],
     [("Clears the way for clearer skin", "BHA helps lift oil and dead skin cells that can clog pores."),
      ("Purifying but kind", "tea tree and centella balance a deep clean with a calm, comfortable finish."),
      ("Dense, cushiony foam", "a little lathers generously, so the 125ml tube lasts."),
      ("Easy first step", "a simple daily cleanser to build a Tea-Trica routine around.")],
     [("Can I use a BHA cleanser every day?", "It is designed as a daily face wash. If your skin is dry or easily irritated, start with once a day and increase as your skin feels comfortable."),
      ("Will it dry out my skin?", "It is formulated to cleanse oil and impurities while centella helps keep skin calm, so it should feel clean rather than tight. Follow with a toner and moisturiser."),
      ("What should I use it with?", "It pairs naturally with the Madagascar Centella Tea-Trica Purifying Toner from the same range for an oil-control routine.")],
     "done",
     EAN_NOTE.format("8809576261714") +
     "Foaming cleanser for oily/blemish-prone skin = Adore Beauty AU + W Cosmetics AU. Salicylic acid (BHA), centella, tea tree = Adore Beauty + W Cosmetics (INCI). "
     "How to use (lather on wet hands, massage, rinse lukewarm) = Adore + W Cosmetics. Pine leaf (Adore only) / neem (W Cosmetics only) left out. 125ml = both + Vitacost + Ulta. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Tea-Trica Purifying Toner 210ml
item("Skincare", "8809913831136", "SKIN1004 Madagascar Centella Tea-Trica Purifying Toner 210ml", S, "Unisex", "23.49", 1,
     "Face Toner", "210", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Toner", "Tea-Trica", "BHA", "Oil Control", "Blemish-Prone Skin", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tea-Trica Purifying Toner 210ml – Toner",
      "Shop SKIN1004 Madagascar Centella Tea-Trica Purifying Toner 210ml, a clarifying K-beauty toner with tea tree, BHA and centella for oily skin."),
     "A clarifying, oil-balancing toner with tea tree, needle-leaf tree extracts and BHA to keep oily, breakout-prone skin fresh.",
     "SKIN1004 Madagascar Centella Tea-Trica Purifying Toner 210ml is a unisex Korean toner for oily and blemish-prone skin. "
     "Used after cleansing, it helps sweep away pore-clogging dead skin cells and keeps excess shine in check. "
     "Tea tree, pine leaf and cypress extracts give it a fresh, purifying character, while a touch of salicylic acid gently exfoliates to help smooth bumpy texture. "
     "Madagascar centella asiatica calms the skin, so the result feels balanced rather than stripped.",
     [keys(("Tea tree", "a purifying botanical for skin prone to breakouts."),
           ("Pine leaf and cypress extracts", "the needle-leaf tree complex behind the toner's clarifying, oil-balancing feel."),
           ("Salicylic acid (BHA)", "gently exfoliates to help keep pores clear and texture smooth."),
           ("Madagascar centella asiatica", "soothes and comforts the skin.")),
      how("After cleansing, pour a little onto a cotton pad or into your palms.",
          "Swipe or pat over the face, avoiding the eye area.",
          "Follow with your serum and moisturiser.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tea-Trica Purifying Toner"), ("Product Type", "Purifying toner"),
      ("Volume", "210ml / 7.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, blemish-prone and congested skin"),
      ("Key Ingredients", "Tea tree, pine leaf, cypress, salicylic acid, centella asiatica"), ("Best For", "Morning and evening oil control")],
     [("Shine under control", "helps balance excess sebum so skin looks fresher for longer."),
      ("Smoother texture", "gentle BHA exfoliation targets the dead skin cells behind bumps and clogged pores."),
      ("Fresh, forest-like feel", "tea tree and needle-leaf extracts make the step feel clean and invigorating."),
      ("Big 210ml bottle", "plenty for twice-daily use, whether you swipe it on with a pad or pat it in.")],
     [("Should I use it with a cotton pad or my hands?", "Either works. A cotton pad gives a light swiping exfoliation, while patting it in with your palms is gentler on reactive days."),
      ("Can I use it alongside other exfoliating acids?", "It already contains BHA, so if you also use strong AHA or retinoid products, introduce it slowly and watch how your skin responds."),
      ("Is it only for teenagers with spots?", "No. It suits anyone with oily or breakout-prone skin who wants a clarifying, oil-balancing toner step.")],
     "done",
     EAN_NOTE.format("8809913831136") +
     "Purifying/clarifying toner for oily, blemish-prone skin = Adore Beauty AU + W Cosmetics AU. Tea tree, centella, pine leaf + cypress extracts = Adore + W Cosmetics (INCI); "
     "BHA/salicylic acid = Adore ('includes BHA') + W Cosmetics INCI. Exfoliates dead skin cells, controls sebum = both. Cotton pad or palms after cleansing = Adore (standard toner use). "
     "Not the same as the Madagascar Centella Toning Toner (Lookfantastic). 210ml = both. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Tone Brightening Boosting Toner 210ml
item("Skincare", "8809576261165", "SKIN1004 Madagascar Centella Tone Brightening Boosting Toner 210ml", S, "Unisex", "22.49", 5,
     "Face Toner", "210", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Toner", "Tone Brightening", "Niacinamide", "Vitamin C", "Exfoliating", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tone Brightening Boosting Toner 210ml",
      "Shop SKIN1004 Madagascar Centella Tone Brightening Boosting Toner 210ml, a watery K-beauty toner with niacinamide, vitamin C and fruit acids for a glow."),
     "A water-light brightening toner that gently exfoliates with fruit acids while niacinamide and vitamin C help even out dull skin.",
     "SKIN1004 Madagascar Centella Tone Brightening Boosting Toner 210ml is a unisex Korean toner for dull, uneven-looking skin. "
     "Its watery texture absorbs quickly and leaves a soft, dewy finish, preparing skin for the serums and creams that follow. "
     "A blend of fruit-derived acids gently lifts dead skin cells for a smoother surface, while niacinamide and a stable form of vitamin C work on the look of dark spots and uneven tone. "
     "Madagascar centella asiatica and madecassoside keep the formula soothing, so brightening does not come at the cost of comfort.",
     [keys(("Niacinamide", "helps even skin tone and reduce the look of dark spots."),
           ("3-O-ethyl ascorbic acid", "a stable form of vitamin C for a brighter-looking complexion."),
           ("Fruit acid complex", "fruit-derived exfoliants that gently smooth and refine texture."),
           ("Centella asiatica and madecassoside", "calm the skin and support its barrier.")),
      how("After cleansing, apply to a cotton pad or into your palms.",
          "Sweep or pat over the face and neck.",
          "Follow with serum and moisturiser.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tone Brightening Boosting Toner"), ("Product Type", "Brightening exfoliating toner"),
      ("Volume", "210ml / 7.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, uneven-looking skin"),
      ("Key Ingredients", "Niacinamide, vitamin C (3-O-ethyl ascorbic acid), fruit acids, centella"), ("Best For", "Daily brightening and prepping skin")],
     [("Glow-boosting first step", "gentle exfoliation and brightening actives in one quick toner step."),
      ("Soft, dewy finish", "a watery formula that sinks in fast without stickiness."),
      ("Helps the rest of your routine", "smoother, prepped skin makes serums and moisturisers feel more effective."),
      ("Brightening with a calm touch", "centella balances the actives so it suits everyday use.")],
     [("Is it an exfoliating toner?", "Yes, a gentle one. It contains a fruit acid complex for mild exfoliation, alongside niacinamide and vitamin C for brightness."),
      ("Do I need sunscreen when using it?", "Any routine with exfoliating acids is best paired with a daily broad-spectrum sunscreen, as it helps protect the brighter, smoother skin you are working towards."),
      ("How does it differ from the Tone Brightening Capsule Ampoule?", "The toner is a light, exfoliating prep step; the Capsule Ampoule is a more concentrated serum. Many people layer the ampoule after the toner.")],
     "done",
     EAN_NOTE.format("8809576261165") +
     "Watery brightening toner with gentle exfoliation = Pure Seoul UK + Adore Beauty AU. Niacinamide, 3-O-ethyl ascorbic acid, centella = Pure Seoul + Adore; "
     "fruit acid complex = Pure Seoul (papaya, apple, grape, plum) + Adore (SINGREEN fruit complex); madecassoside = Adore + Little Wonderland. Dewy finish = Pure Seoul; preps for next steps = Adore. "
     "How to use = Pure Seoul + Adore. All skin types = Pure Seoul. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Capsule Ampoule shared
CA_KEYS = keys(("Encapsulated MadeWhite", "SKIN1004's patented brightening centella ingredient, held in micro-capsules."),
               ("Niacinamide", "helps even skin tone and brighten dullness."),
               ("Tranexamic acid", "targets the look of dark spots and discolouration."),
               ("Centella asiatica, madecassoside and vitamin C (3-O-ethyl ascorbic acid)", "soothe and support a clearer, brighter-looking complexion."))
CA_NOTE = ("Brightening ampoule with encapsulated MadeWhite (micro-beads), niacinamide, tranexamic acid, centella, madecassoside, 3-O-ethyl ascorbic acid = Space NK + KoreanSkincare.nl; "
           "niacinamide + tranexamic acid also Skinsort. Essence-like, fast-absorbing, non-sticky = Space NK + KoreanSkincare.nl. How to use (apply, spread, pat/massage in) = both. "
           "Percentages (4% niacinamide / 2% TXA, one source only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Capsule Ampoule 30ml
item("Skincare", "8809576261417", "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 30ml", S, "Unisex", "17.99", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Tone Brightening", "Niacinamide", "Tranexamic Acid", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 30ml",
      "Shop SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 30ml, a K-beauty serum with niacinamide and tranexamic acid for even, bright skin."),
     "A lightweight brightening ampoule in a handy 30ml size, with niacinamide, tranexamic acid and encapsulated MadeWhite for a more even-looking tone.",
     "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 30ml is a unisex Korean serum for dullness, dark spots and uneven skin tone. "
     "The 'capsule' in the name refers to MadeWhite, the brand's patented brightening centella ingredient, delivered in tiny encapsulated beads that melt into the essence-like formula. "
     "Niacinamide and tranexamic acid work alongside it to help fade the look of discolouration, while centella and madecassoside keep the skin calm. "
     "The texture is light and quick to absorb, leaving skin soft rather than sticky – and the 30ml bottle is an easy way to try it or take it travelling.",
     [CA_KEYS,
      how("After cleansing and toning, dispense a few drops onto the face.",
          "Spread evenly, then pat gently until absorbed.",
          "Follow with moisturiser, and sunscreen in the morning.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tone Brightening Capsule Ampoule"), ("Product Type", "Brightening ampoule (serum)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull skin and uneven tone"),
      ("Key Ingredients", "MadeWhite, niacinamide, tranexamic acid, centella, madecassoside"), ("Best For", "Trying the ampoule, travel and daily brightening")],
     [("Try-me size", "30ml is ideal for testing how your skin responds before committing to a larger bottle."),
      ("Targets dark spots", "niacinamide and tranexamic acid team up on the look of marks and uneven patches."),
      ("Feather-light feel", "an essence-like texture that layers easily under moisturiser and make-up."),
      ("Travel friendly", "a compact bottle that fits easily into a wash bag.")],
     [("What are the capsules in this ampoule?", "They are encapsulated MadeWhite, SKIN1004's patented brightening centella ingredient. The beads blend into the formula as you spread it on the skin."),
      ("How long does a 30ml bottle last?", "Only a few drops are needed per use, so a 30ml bottle suits a trial or several weeks of daily use, depending on how often you apply it."),
      ("Can I use it with vitamin C products?", "The ampoule already contains a stable vitamin C derivative. If you add another vitamin C serum, introduce it gradually to avoid overloading the skin.")],
     "done",
     EAN_NOTE.format("8809576261417") + "Stockfile also lists 8809913833802 (no Shopify match for either). 30ml = KoreanSkincare.nl + Ulta. " + CA_NOTE)

# ---------------------------------------------------------------- 5 Capsule Ampoule 100ml
item("Skincare", "8809913831228", "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 100ml", S, "Unisex", "23.99", 1,
     "Face Serum", "100", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Tone Brightening", "Dark Spots", "Niacinamide", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 100ml",
      "Shop SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 100ml, a brightening serum with tranexamic acid and niacinamide in a large size."),
     "The full-size bottle of SKIN1004's brightening ampoule – niacinamide, tranexamic acid and encapsulated MadeWhite for a clearer, more radiant tone.",
     "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 100ml is a unisex Korean brightening serum in the brand's largest, best-value size. "
     "It is made for anyone working on dullness, post-blemish marks or patchy tone as part of a steady daily routine. "
     "Encapsulated MadeWhite – SKIN1004's patented brightening centella ingredient – is paired with tranexamic acid and niacinamide, with madecassoside and a stable vitamin C derivative alongside. "
     "Its essence-like texture spreads easily and sinks in fast, leaving a soft, non-tacky finish that sits well under moisturiser.",
     [CA_KEYS,
      how("Use morning and/or evening after toner.",
          "Apply an appropriate amount and spread evenly over the face.",
          "Pat gently to help absorption, then follow with moisturiser (and SPF by day).")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tone Brightening Capsule Ampoule"), ("Product Type", "Brightening ampoule (serum)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dark spots and dullness"),
      ("Key Ingredients", "Tranexamic acid, niacinamide, MadeWhite, madecassoside, vitamin C derivative"), ("Best For", "Long-term daily brightening routines")],
     [("Best-value size", "100ml for anyone who already loves the ampoule and uses it twice a day."),
      ("Built for consistency", "brightening takes regular use, and a large bottle keeps your routine going."),
      ("Soft, non-sticky finish", "absorbs quickly so it layers neatly under creams and sunscreen."),
      ("Calm, gentle formula", "centella and madecassoside help keep skin comfortable while it works.")],
     [("How long before I see a brighter tone?", "Results vary from person to person. Brightening ingredients such as niacinamide and tranexamic acid work best with consistent daily use over several weeks."),
      ("Can I use it twice a day?", "Yes. It can be used morning and evening after toner; in the morning, always finish with sunscreen."),
      ("Is the 100ml the same formula as the smaller sizes?", "Yes, it is the same Tone Brightening Capsule Ampoule, simply in a larger bottle for regular users.")],
     "done",
     EAN_NOTE.format("8809913831228") + "100ml = Lookfantastic UK (title) + KoreanSkincare.nl + Pupsik SG. " + CA_NOTE)

# ---------------------------------------------------------------- 6 Capsule Ampoule 50ml
item("Skincare", "8809913833826", "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 50ml", S, "Unisex", "19.99", 5,
     "Face Serum", "50", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Tone Brightening", "Uneven Skin Tone", "Tranexamic Acid", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 50ml",
      "Shop SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 50ml, a light K-beauty ampoule with MadeWhite capsules for a radiant, even tone."),
     "A mid-size bottle of the radiance-boosting ampoule where MadeWhite capsules, tranexamic acid and niacinamide meet soothing centella.",
     "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule 50ml is a unisex Korean ampoule designed to brighten the complexion and even out skin tone. "
     "The 50ml size sits between the trial and the full-size bottle, a practical choice for everyday use. "
     "At its core is MadeWhite, SKIN1004's patented brightening centella ingredient in encapsulated form, supported by tranexamic acid and niacinamide to target dullness and dark marks. "
     "Centella asiatica and madecassoside soothe, while the essence-like texture gives lasting hydration without any stickiness.",
     [CA_KEYS,
      how("Cleanse and tone first.",
          "Drop an appropriate amount onto the skin and spread evenly.",
          "Pat in gently, then seal with moisturiser; use sunscreen during the day.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tone Brightening Capsule Ampoule"), ("Product Type", "Brightening ampoule (serum)"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for uneven tone"),
      ("Key Ingredients", "MadeWhite capsules, tranexamic acid, niacinamide, centella asiatica"), ("Best For", "Everyday brightening and hydration")],
     [("The everyday size", "enough for a proper run of daily use without the commitment of the 100ml."),
      ("Even, radiant look", "tranexamic acid and niacinamide help soften the look of patchiness and dark marks."),
      ("Hydration that lingers", "the essence texture keeps skin comfortable and supple."),
      ("Layers beautifully", "non-sticky, so it fits under any moisturiser or make-up.")],
     [("Which skin concerns is it for?", "It is designed for dullness, dark spots and uneven skin tone, while also giving the skin lasting hydration."),
      ("Can sensitive skin use it?", "It includes soothing centella and madecassoside, but it also contains active brightening ingredients, so patch test first if your skin is very reactive."),
      ("Where does it go in my routine?", "After cleansing and toning and before moisturiser – it works as the serum step in a Korean routine.")],
     "done",
     "EAN 8809913833826 = Space NK (Tone Brightening Capsule Ampoule, shown beside SKU UK200066440). 50ml = supplier + Space NK listing; KoreanSkincare.nl shows 30/100ml only. " + CA_NOTE)

# ---------------------------------------------------------------- 7 Tone Brightening Glow Mask 25ml
item("Skincare", "8809913833116", "SKIN1004 Madagascar Centella Tone Brightening Glow Mask 25ml", S, "Unisex", "12.99", 3,
     "Face Mask", "25", "ml", "face-mask", GPC["skin-care"], {},
     [S, "Unisex", "Skincare", "Sheet Mask", "Face Mask", "Tone Brightening", "Niacinamide", "Vegan", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Tone Brightening Glow Mask 25ml – Mask",
      "Shop SKIN1004 Madagascar Centella Tone Brightening Glow Mask 25ml, a vegan sheet mask with niacinamide, tranexamic acid and centella for a glow."),
     "A brightening sheet mask soaked in a glow-giving essence of centella, niacinamide and tranexamic acid for a fresh, dewy finish.",
     "SKIN1004 Madagascar Centella Tone Brightening Glow Mask 25ml is a unisex Korean sheet mask for dull, tired-looking skin and uneven tone. "
     "Each sheet holds 25ml of a light, non-sticky essence that soothes, hydrates and leaves the complexion looking brighter in one sitting. "
     "Niacinamide and tranexamic acid lead the brightening, while Madagascar centella asiatica and SKIN1004's MadeWhite brightening centella keep the skin calm and radiant. "
     "It is a vegan formula and an easy treat before an event or at the end of a long week.",
     [keys(("Madagascar centella asiatica", "soothes and supports the skin barrier."),
           ("Niacinamide", "helps brighten dullness and even out tone."),
           ("Tranexamic acid", "targets the look of dark spots for a clearer-looking complexion."),
           ("MadeWhite", "SKIN1004's patented brightening centella ingredient for a radiant look.")),
      how("After cleansing and toning, unfold the sheet and place it over the face, avoiding the eyes and mouth.",
          "Leave on for 10–20 minutes.",
          "Remove and gently pat the remaining essence into the skin, then follow with moisturiser.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Tone Brightening Glow Mask"), ("Product Type", "Brightening sheet mask"),
      ("Volume", "25ml essence (1 sheet)"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull skin and uneven tone"),
      ("Key Ingredients", "Centella asiatica, niacinamide, tranexamic acid, MadeWhite"), ("Best For", "A pre-event glow or weekly pamper")],
     [("Instant glow", "skin looks fresher and more radiant straight after use."),
      ("Brightening plus soothing", "actives for tone, centella for calm – no tingle-and-redness trade-off."),
      ("No sticky residue", "the essence sinks in, leaving skin hydrated and smooth."),
      ("Vegan and fuss-free", "a simple 10–20 minute ritual with nothing to rinse off.")],
     [("How often can I use this sheet mask?", "Use one whenever your skin looks dull – many people enjoy a sheet mask two or three times a week, or before a special occasion."),
      ("Should I rinse after removing it?", "No. Pat the leftover essence into your skin until absorbed, then apply moisturiser."),
      ("Can I keep it in the fridge?", "Yes. Chilling the mask before use gives an extra cooling, refreshing feel.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8809913833116 not found online; Qogita lists this mask (25ml) under GTIN 8809913830931 – possibly an older/newer pack code, please check the pack. "
     "Pack count not stated by supplier: listed as a single 25ml sheet (supplier cost £1.54 suggests single; single-mask retail elsewhere ~£2.50–3.50 – please check price 12.99 vs pack). "
     "Sheet mask, centella + niacinamide + tranexamic acid = Lyko + Adore Beauty + Sukoshi; MadeWhite = Lyko (+ range claim on Space NK ampoule); vitamin C (Sukoshi only) left out. "
     "10–20 min, pat in remaining essence = Adore + Sukoshi (Lyko 15–20 min); fridge tip = Lyko. Vegan = Lyko + Sukoshi. Dewy, non-sticky = Adore + Lyko. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Watergel Sheet Ampoule Mask 25ml
item("Skincare", "8809913833079", "SKIN1004 Madagascar Centella Watergel Sheet Ampoule Mask 25ml", S, "Unisex", "12.99", 3,
     "Face Mask", "25", "ml", "face-mask", GPC["skin-care"], {},
     [S, "Unisex", "Skincare", "Sheet Mask", "Face Mask", "Hydrating", "Soothing", "Sensitive Skin", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Watergel Sheet Ampoule Mask 25ml",
      "Shop SKIN1004 Madagascar Centella Watergel Sheet Ampoule Mask 25ml, a cooling sheet mask with centella, chamomile and hyaluronic acid for calm skin."),
     "A cooling, deeply hydrating sheet mask with centella, chamomile and hyaluronic acid in a watergel sheet that stays moist.",
     "SKIN1004 Madagascar Centella Watergel Sheet Ampoule Mask 25ml is a unisex Korean sheet mask made to soothe and hydrate stressed, sensitive skin. "
     "Its soft Tencel and bamboo sheet uses watergel technology, so it stays drenched in ampoule instead of drying out on the face. "
     "Madagascar centella asiatica and chamomile calm redness-prone skin, hyaluronic acid floods it with moisture, and natural corn mint oil gives a gentle cooling sensation. "
     "After 10–20 minutes skin feels plumper, softer and refreshed – ideal after sun, travel or a long day.",
     [keys(("Madagascar centella asiatica", "the brand's signature calming ingredient."),
           ("Chamomile flower extract", "helps soothe and comfort sensitive skin."),
           ("Hyaluronic acid", "draws in moisture for a plump, supple feel."),
           ("Corn mint oil", "provides a gentle cooling effect.")),
      how("After cleansing and toning, place the sheet evenly over the face, avoiding the eyes and mouth.",
          "Leave on for 10–20 minutes.",
          "Peel off and pat the remaining ampoule into the skin, then follow with moisturiser.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Watergel Sheet Ampoule Mask"), ("Product Type", "Soothing hydrating sheet mask"),
      ("Volume", "25ml ampoule (1 sheet)"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially sensitive, irritated or dehydrated skin"),
      ("Key Ingredients", "Centella asiatica, chamomile, hyaluronic acid, corn mint oil"), ("Best For", "Calming and rehydrating tired or overheated skin")],
     [("Stays wet, works longer", "the watergel sheet holds onto its ampoule instead of drying out mid-mask."),
      ("Cooling comfort", "corn mint oil and chamomile give a refreshing, calming feel."),
      ("Soft, natural sheet", "a Tencel and bamboo fabric that hugs the contours of the face."),
      ("Rescue for stressed skin", "a quick fix after sun, flights or a long day.")],
     [("Is it good for sensitive skin?", "Yes. It is made to cool and calm sensitive skin with centella and chamomile, using corn mint oil as a gentler cooling agent than menthol."),
      ("What makes a watergel sheet different?", "The watergel technology keeps the sheet saturated with ampoule for the whole treatment, so the essence keeps absorbing instead of the mask drying out."),
      ("Can I use it after sun exposure?", "It is designed to cool and rehydrate tired, overheated skin, so it makes a soothing after-sun pick-me-up. It does not replace sunscreen.")],
     "needs-review",
     "NEEDS REVIEW: " + EAN_NOTE.format("8809913833079") +
     "Pack count not stated by supplier: listed as a single 25ml sheet (supplier cost £1.54 suggests single; Sephora UK sells one for £2.50 – please check price 12.99 vs pack). "
     "Centella, chamomile, hyaluronic acid, corn mint oil (gentler cooling than menthol) = Sephora UK + Well.ca; Tencel + bamboo watergel sheet = Sephora UK + Well.ca. "
     "10–20 min, pat in remaining ampoule = Sephora UK + Well.ca. Sensitive skin = Sephora UK. 25g/25ml per sheet = Sephora UK + Watsons VN + supplier. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
