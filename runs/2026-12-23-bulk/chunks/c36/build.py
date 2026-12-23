import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c36"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
S = "SKIN1004"
SK = GPC["skin-care"]
BRAND_NOTE = " Brand written SKIN1004 as the brand styles it and as on the existing store listing (vendor SKIN1004). Supplier gender Unisex kept."

# ---------------------------------------------------------------- 1 Hyalu-Cica Sleeping Pack 100ml
item("Skincare", "8809576260724", "SKIN1004 Madagascar Centella Hyalu-Cica Sleeping Pack 100ml", S, "Unisex", "22.49", 5,
     "Face Mask", "100", "ml", "face-mask", SK, {"product-form": ["Gel"]},
     [S, "Unisex", "Skincare", "Sleeping Mask", "Overnight Mask", "Centella", "Hyaluronic Acid", "K-Beauty"],
     ("SKIN1004 Hyalu-Cica Sleeping Pack 100ml – Overnight Gel Mask",
      "Shop SKIN1004 Hyalu-Cica Sleeping Pack 100ml, a light overnight gel mask with centella, hyaluronic acid and melatonin. Free UK delivery over £40."),
     "A cooling, featherlight overnight gel mask that drenches skin in hydration with centella, hyaluronic acid and melatonin.",
     "SKIN1004 Madagascar Centella Hyalu-Cica Sleeping Pack 100ml is a unisex, leave-on sleeping mask from the Korean skincare brand's signature Madagascar Centella range. "
     "Its light, moist gel melts into the skin quickly, so it can be applied as the last step of an evening routine without a heavy or sticky feel on the pillow. "
     "Centella asiatica leaf water forms the base of the formula to calm and comfort, while several forms of hyaluronic acid draw in moisture overnight. "
     "Melatonin, niacinamide, adenosine and ceramide NP complete the blend, helping skin look plumper, smoother and more radiant by morning.",
     [keys(("Centella asiatica leaf water", "the first ingredient – soothes and comforts dry or sensitive skin."),
           ("Hyaluronic acid (multiple forms)", "attracts and holds moisture for a plumper, bouncier look."),
           ("Melatonin", "an antioxidant ingredient included to support a fresh, rested-looking complexion."),
           ("Niacinamide and adenosine", "help skin look more even, brighter and smoother."),
           ("Ceramide NP", "supports the skin's moisture barrier.")),
      how("Use in the evening as the final step of your skincare routine.",
          "Smooth an even layer over the face and neck.",
          "Leave on overnight – there is no need to rinse.",
          "Cleanse as usual the next morning.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Hyalu-Cica Sleeping Pack"), ("Product Type", "Overnight sleeping mask (gel)"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, normal and sensitive skin"),
      ("Key Ingredients", "Centella asiatica leaf water, hyaluronic acid, melatonin, niacinamide, ceramide NP"),
      ("Best For", "Overnight hydration and a calmer, plumper look by morning")],
     [("Hydration while you sleep", "a leave-on gel that keeps working through the night – no rinsing, no extra step."),
      ("Light enough to love", "a quick-absorbing gel texture that skips the greasy, tacky feel of richer night creams."),
      ("Calm, comfortable skin", "a centella water base makes it a gentle choice for dry or easily irritated skin."),
      ("Generous 100ml jar", "plenty of product for regular evening use.")],
     [("Do I need to wash the sleeping pack off?", "No. It is designed to stay on overnight. Apply it as the last step in the evening and simply cleanse as normal in the morning."),
      ("Can I use it over my usual serum or moisturiser?", "Yes. Apply your serums and moisturiser first, then smooth the sleeping pack on top as the final layer to seal in hydration."),
      ("Will it feel heavy on my skin overnight?", "It is a lightweight gel that absorbs quickly, so it feels moist and fresh rather than heavy – a good choice for anyone who finds night creams too rich.")],
     "done",
     "100ml gel sleeping pack, leave on overnight, no rinse = Adore Beauty + Justmylook (+ Skinsort/Vitacost listings). "
     "Centella + hyaluronic acid + melatonin = Adore Beauty + Justmylook + INCIDecoder INCI; niacinamide + adenosine = Justmylook + INCI; ceramide NP = Adore Beauty + INCI. "
     "Skin types dry/normal/sensitive = Adore Beauty + Justmylook. Vegan claim only on Justmylook – left out. Contains anise extract and rose water (fragrant) – not called fragrance-free. "
     "No exact EAN match found online." + BRAND_NOTE)

# ---------------------------------------------------------------- 2 Light Cleansing Oil 200ml
OIL_SRC = ("Centella + 6 plant oils (sunflower, bergamot, olive, jojoba, geranium, rose) = Sephora UK + Ulta ingredient list + M&S; water-light texture, non-comedogenic, emulsifies to milk = M&S + Sephora UK + Ulta (+ Face the Future). "
           "How to use (dry hands, dry face, emulsify, rinse) = Sephora UK + Ulta + Face the Future. Vegan = M&S + Face the Future + brand Q&A on Ulta. "
           "Contains essential-oil components (limonene, linalool) – not called fragrance-free.")
item("Skincare", "8809576261110", "SKIN1004 Madagascar Centella Light Cleansing Oil 200ml", S, "Unisex", "22.99", 4,
     "Cleansing Oil", "200", "ml", "face-cleanser", SK, {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Cleansing Oil", "Makeup Remover", "Double Cleanse", "Centella", "Vegan", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Light Cleansing Oil 200ml – Cleanser",
      "Shop SKIN1004 Light Cleansing Oil 200ml, a vegan water-light oil cleanser that melts away make-up, SPF and sebum. Free UK delivery over £40."),
     "A water-light cleansing oil that dissolves make-up, sunscreen and excess sebum with centella and six botanical oils.",
     "SKIN1004 Madagascar Centella Light Cleansing Oil 200ml is a unisex first-step cleanser that lifts away long-wear make-up, SPF and the day's oil without leaving skin tight. "
     "The texture is almost as light as water, which makes it an easy introduction for anyone who has never liked the feel of oil cleansers. "
     "Massaged over a dry face it melts make-up in seconds, then turns milky as soon as water is added so it rinses away cleanly. "
     "Madagascar centella is blended with six plant oils, and the non-comedogenic formula is designed to dissolve sebum to help prevent congested pores.",
     [keys(("Madagascar centella asiatica", "the brand's signature soothing ingredient, extracted for an oil-based formula."),
           ("Sunflower, olive and jojoba oils", "lightweight plant oils that dissolve make-up and sunscreen while leaving skin soft."),
           ("Bergamot, geranium and rose oils", "botanical oils that complete the six-oil blend and give a gentle natural aroma.")),
      how("Use on a dry face with dry hands.",
          "Pump a few times into your palm and massage over the face in small circles to break down make-up and SPF.",
          "Add a little water to emulsify – the oil turns milky.",
          "Rinse thoroughly with lukewarm water and follow with a water-based cleanser for a double cleanse.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Light Cleansing Oil"), ("Product Type", "Oil cleanser / make-up remover"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including oily and combination"),
      ("Key Ingredients", "Centella asiatica, sunflower, olive, jojoba, bergamot, geranium and rose oils"),
      ("Best For", "The first step of an evening double cleanse")],
     [("Melts everything away", "dissolves stubborn make-up, waterproof SPF and excess oil in one step."),
      ("Rinses clean", "emulsifies into a milk with water, so there is no greasy film left behind."),
      ("Ideal oil-cleanser starter", "a water-light texture for anyone who usually avoids oil cleansers."),
      ("Full-size pump bottle", "200ml with a pump for easy, mess-free daily use.")],
     [("Is it suitable for oily or acne-prone skin?", "It is non-comedogenic and designed to dissolve sebum so pores stay clear, and the brand says oily and combination skin can use it. As with any new cleanser, patch test first if you are breakout-prone."),
      ("Does it remove waterproof mascara and sunscreen?", "Yes. It is made to dissolve make-up, sunscreen and excess oil. Massage gently over closed eyes and rinse well, avoiding direct contact with the eyes."),
      ("Do I need a second cleanser afterwards?", "It rinses clean on its own, but it works best as the first step of a double cleanse, followed by a gentle water-based cleanser.")],
     "done",
     "Alternative stockfile EAN 8809913830481 = Space NK UK (Madagascar Centella Light Cleansing Oil); 200ml = M&S + Sephora UK + Lookfantastic + Ulta (6.76 fl oz). " + OIL_SRC + BRAND_NOTE)

# ---------------------------------------------------------------- 3 Light Cleansing Oil 30ml
item("Skincare", "8809576261226", "SKIN1004 Madagascar Centella Light Cleansing Oil 30ml", S, "Unisex", "16.99", 5,
     "Cleansing Oil", "30", "ml", "face-cleanser", SK, {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Cleansing Oil", "Travel Size", "Mini", "Makeup Remover", "Centella", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Light Cleansing Oil 30ml – Travel Size",
      "Shop SKIN1004 Madagascar Centella Light Cleansing Oil 30ml, a travel-size oil cleanser that lifts make-up and SPF, then rinses off milky-clean."),
     "A pocket-sized, water-light cleansing oil – centella and botanical oils that lift make-up and SPF wherever you are.",
     "SKIN1004 Madagascar Centella Light Cleansing Oil 30ml is the unisex travel-size edition of the brand's best-known oil cleanser, small enough for a wash bag, gym kit or cabin luggage. "
     "It is a handy way to try oil cleansing for the first time: the fluid is very light and slips over a dry face to soften foundation, mascara and sunscreen. "
     "When you splash on water it turns into a soft milk and rinses away, leaving skin feeling clean rather than stripped. "
     "The formula pairs Madagascar centella with a blend of six plant oils and is non-comedogenic.",
     [keys(("Madagascar centella asiatica", "calming centella, the hero ingredient of the Madagascar Centella line."),
           ("Six-oil botanical blend", "sunflower, olive, jojoba, bergamot, geranium and rose oils help dissolve make-up, SPF and excess oil.")),
      how("Apply a small amount to a dry face using dry hands.",
          "Massage gently in circles until make-up and sunscreen have broken down.",
          "Add water and keep massaging until it turns milky.",
          "Rinse with lukewarm water; follow with your usual foaming or gel cleanser if you double cleanse.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Light Cleansing Oil"), ("Product Type", "Oil cleanser – travel size"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Centella asiatica plus six plant oils"),
      ("Best For", "Travel, gym bags and trying oil cleansing for the first time")],
     [("Try before you commit", "a low-cost way to see how your skin gets on with an oil cleanser."),
      ("Travel friendly", "a compact 30ml bottle that suits hand luggage and weekend bags."),
      ("No greasy after-feel", "turns milky with water and rinses away without leaving a film.")],
     [("Is the 30ml the same formula as the full-size bottle?", "Yes. It is the same Madagascar Centella Light Cleansing Oil in a smaller travel size; the full-size version is 200ml."),
      ("Can I take it in my hand luggage?", "At 30ml it sits well within the usual 100ml limit for liquids carried in cabin bags, but always check your airline's current rules."),
      ("How do I know I have rinsed it off properly?", "Once you add water it turns milky; keep rinsing with lukewarm water until the milkiness is gone and skin feels clean and soft.")],
     "done",
     "30ml mini = Face the Future UK + Pure Seoul UK (+ Tira 30ml). Alternative stockfile EAN 8809913831150 not matched online. " + OIL_SRC + BRAND_NOTE)

# ---------------------------------------------------------------- 4 Poremizing Clarifying Mask 23ml
item("Skincare", "8809913833130", "SKIN1004 Madagascar Centella Poremizing Clarifying Mask 23ml", S, "Unisex", "12.99", 3,
     "Face Mask", "23", "ml", "face-mask", SK, {},
     [S, "Unisex", "Skincare", "Sheet Mask", "Pore Care", "Exfoliating", "Centella", "K-Beauty"],
     ("SKIN1004 Poremizing Clarifying Mask 23ml – Pore Care Sheet Mask",
      "Shop SKIN1004 Poremizing Clarifying Mask 23ml, a pore-care sheet mask with centella, pink salt and gentle exfoliating acids. Free UK delivery over £40."),
     "A clarifying sheet mask that refines the look of pores with centella, Himalayan pink salt and gentle exfoliating acids.",
     "SKIN1004 Madagascar Centella Poremizing Clarifying Mask 23ml is a unisex pore-care sheet mask from the brand's Poremizing line, soaked in 23ml of essence. "
     "It is designed to help clear impurities from pores and gently exfoliate dead skin cells, so skin looks smoother and clearer after just one use. "
     "Himalayan pink salt and succinic acid work alongside mild exfoliating acids, while centella asiatica extract, adenosine and plant-based collagen soothe, smooth and help skin feel soft and plump. "
     "Leave it on for 10–20 minutes, then pat the remaining essence into the skin.",
     [keys(("Centella asiatica extract", "calms and comforts skin while you exfoliate."),
           ("Himalayan pink salt and succinic acid", "help clear impurities and excess oil from pores."),
           ("Gentle exfoliating acids (BHA and PHA)", "lift away dead skin cells for a smoother surface."),
           ("Adenosine and plant-based collagen", "help skin look smoother and feel soft and supple.")),
      how("Cleanse and tone your skin.",
          "Unfold the sheet and place it over the face, avoiding the eye and mouth areas.",
          "Leave on for 10–20 minutes.",
          "Remove the sheet and gently pat the remaining essence into the skin – no need to rinse.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Clarifying Mask"), ("Product Type", "Pore-care sheet mask"),
      ("Volume", "23ml essence (one sheet)"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially oily or combination skin with visible pores"),
      ("Key Ingredients", "Centella asiatica, Himalayan pink salt, succinic acid, BHA, PHA, adenosine"),
      ("Best For", "A weekly pore-refining treat or pre-event skin prep")],
     [("Pore care in 20 minutes", "a quick, mess-free way to help skin look clearer and smoother."),
      ("Exfoliates gently", "mild acids refine texture without the scrubbing of a physical exfoliant."),
      ("Soothing at the same time", "centella keeps skin comfortable while the clarifying ingredients work."),
      ("Perfect for a self-care night", "pop it on, relax, then pat in the leftover essence.")],
     [("Is this a sheet mask or a wash-off mask?", "It is an essence-soaked sheet mask. After 10–20 minutes you remove the sheet and pat the leftover essence into your skin rather than rinsing it off."),
      ("Can I use it if my skin is sensitive?", "It contains soothing centella, but it also includes exfoliating acids. If your skin is sensitive, patch test first and avoid using it on the same night as other strong exfoliants."),
      ("What should I apply after the mask?", "Once the essence has absorbed, follow with your usual moisturiser to lock in hydration.")],
     "needs-review",
     "NEEDS REVIEW: (1) supplier EAN 8809913833130 not found online (Dodoskin single sheet shows SKU 8809913831310) – please check the pack is a SINGLE 23ml sheet and not the 5-pack (price £12.99 is high for one sheet; supplier price £1.54 suggests one sheet). "
     "(2) Sukoshi calls it a cream-type mask, but Dodoskin + Ulta (plant-based microfibre sheet) say sheet mask – listed as sheet mask. Title uses the brand spelling 'Poremizing' and retail name 'Clarifying Mask' (supplier: 'Poremising Clarifying Sheet Mask'). "
     "Centella + adenosine + plant collagen = Dodoskin + Sukoshi; pink salt + succinic acid = Dodoskin + Ulta; BHA = Dodoskin + Sukoshi INCI (betaine salicylate); PHA = Dodoskin + Ulta. "
     "10–20 min, pat in remaining essence = Dodoskin + Sukoshi + Ulta. All skin types = Dodoskin; oily/combination = Ulta FAQ. Vegan only on Sukoshi – left out. No product-form metaobject for sheet masks – left blank." + BRAND_NOTE)

# ---------------------------------------------------------------- 5-7 Poremizing Fresh Ampoule
AMP_SRC = ("Watery, lightweight, non-sticky texture = Ulta + Apotea + Cult Beauty. Centella + Himalayan pink salt + 9-peptide complex = Ulta + Apotea + Cult Beauty (+ brand site: pink salt Poremizing line, sizes 30/50/100ml). "
           "Hyaluronic acid + panthenol = Apotea + Cult Beauty; aloe = Ulta + Apotea. Pores/elasticity claims = Ulta + Apotea + Cult Beauty. "
           "How to use (few drops after toner, pat in, follow with moisturiser, AM/PM) = Ulta + Apotea + Cult Beauty. All skin types = Ulta; sensitive = Cult Beauty. "
           "Centella percentage differs between sources (Ulta 5,150 ppm vs Cult Beauty 50.47%) – no figure quoted.")
AMP_KEYS = lambda a, b, c: keys(("Madagascar centella asiatica extract", a), ("Himalayan pink salt", b), ("9-peptide complex", c),
                                ("Hyaluronic acid and panthenol", "hydrate and comfort without heaviness."))

item("Skincare", "8809576261462", "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 100ml", S, "Unisex", "21.49", 5,
     "Face Serum", "100", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Pore Care", "Peptides", "Centella", "K-Beauty"],
     ("SKIN1004 Poremizing Fresh Ampoule 100ml – Pore Care Serum",
      "Shop SKIN1004 Poremizing Fresh Ampoule 100ml, a watery pore serum with centella, pink salt and 9 peptides for smoother skin. Free UK delivery over £40."),
     "A fresh, water-light ampoule that targets the look of pores with Madagascar centella, Himalayan pink salt and nine peptides.",
     "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 100ml is a unisex pore-care serum and the signature product of the brand's Poremizing line, here in its largest, best-value size. "
     "The texture is watery and refreshing, sinking in within seconds and leaving a dewy, non-sticky finish that layers easily under moisturiser and SPF. "
     "Himalayan pink salt helps clear away impurities and excess oil, a complex of nine peptides supports a firmer, more elastic look, and centella keeps skin calm. "
     "Used morning and night, it helps pores look smaller and the complexion look smoother and more refined.",
     [AMP_KEYS("soothes and supports the skin barrier.", "helps clear impurities and excess oil from pores.", "helps skin look firmer and more elastic, so pores appear tighter."),
      how("Cleanse and tone, then dispense two to three drops.", "Pat or gently massage evenly over the face until absorbed.", "Follow with moisturiser – and SPF in the morning.", "Use morning and night.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Fresh Ampoule"), ("Product Type", "Pore-care ampoule / serum"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Ingredients", "Centella asiatica, Himalayan pink salt, 9 peptides, hyaluronic acid, panthenol"),
      ("Best For", "Daily pore care, morning and evening")],
     [("Best-value size", "the largest bottle in the range, so you can use it generously morning and night."),
      ("Weightless feel", "a water-thin serum that absorbs fast and never feels tacky – ideal for oily skin and warm days."),
      ("Pore care that stays gentle", "clarifying pink salt balanced with calming centella."),
      ("Layers with anything", "sits comfortably under moisturiser, SPF and make-up.")],
     [("How many drops should I use?", "Two to three drops is enough for the whole face. Pat it in gently after toner, then follow with moisturiser."),
      ("Can I use it twice a day?", "Yes. It is designed for use morning and night on cleansed skin."),
      ("Will it dry out my skin like other pore products?", "It is a hydrating serum with hyaluronic acid and panthenol, so it tackles the look of pores while keeping skin comfortable rather than tight.")],
     "done",
     "100ml = Ulta (3.38 fl oz) + Lookfantastic + Cult Beauty UK. Alternative stockfile EAN 8809913831259 not matched online. " + AMP_SRC + BRAND_NOTE)

item("Skincare", "8809576261875", "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 30ml", S, "Unisex", "17.49", 5,
     "Face Serum", "30", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Pore Minimising", "Travel Size", "Centella", "K-Beauty"],
     ("SKIN1004 Poremizing Fresh Ampoule 30ml – Pore Minimising Serum",
      "Shop SKIN1004 Poremizing Fresh Ampoule 30ml, a light serum with centella, pink salt and peptides to help pores look tighter. Free UK delivery over £40."),
     "The compact 30ml size of SKIN1004's watery pore ampoule – centella, pink salt and peptides for a smoother-looking complexion.",
     "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 30ml is a unisex pore-refining serum in a small, easy-to-carry bottle – a good way to discover the Poremizing line before moving up to a larger size. "
     "A few drops spread over freshly toned skin and absorb almost instantly, leaving a fresh, slightly dewy finish. "
     "The formula combines Madagascar centella to comfort skin, Himalayan pink salt to help clear pore impurities and a nine-peptide complex to support elasticity. "
     "With regular use, pores look less visible and skin texture looks more even.",
     [AMP_KEYS("calms redness-prone skin and keeps it comfortable.", "helps balance oil and lift impurities out of pores.", "supports bounce and elasticity for tighter-looking pores."),
      how("After toner, apply a few drops to the palm or fingertips.", "Spread evenly over the face and pat in gently to help absorption.", "Finish with your usual moisturiser.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Fresh Ampoule"), ("Product Type", "Pore-care ampoule / serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Centella asiatica, Himalayan pink salt, 9 peptides, hyaluronic acid"),
      ("Best For", "Trying the Poremizing line, travel and daily pore care")],
     [("A smart first buy", "test how your skin responds before investing in a bigger bottle."),
      ("Fits any bag", "the 30ml size is ideal for travel and weekends away."),
      ("Fresh, fast-absorbing texture", "leaves skin dewy, never greasy.")],
     [("Is the 30ml the same as the 100ml ampoule?", "Yes. It is the same Poremizing Fresh Ampoule formula; the brand sells it in 30ml, 50ml and 100ml sizes."),
      ("Where does it go in my routine?", "Use it after cleansing and toner and before moisturiser. Pat a few drops evenly over the face."),
      ("How soon will I see a difference in my pores?", "Results vary from person to person. It is designed for consistent daily use, so apply it morning and night and give your skin a few weeks.")],
     "done",
     "30ml = brand site (30/50/100ml) + Apotea (alt stockfile EAN 8809913832355 = Apotea 30ml). " + AMP_SRC + BRAND_NOTE)

item("Skincare", "8809913830115", "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 50ml", S, "Unisex", "19.99", 5,
     "Face Serum", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [S, "Unisex", "Skincare", "Serum", "Ampoule", "Pore Refining", "Hydrating", "Centella", "K-Beauty"],
     ("SKIN1004 Poremizing Fresh Ampoule 50ml – Pore Refining Ampoule",
      "Shop SKIN1004 Poremizing Fresh Ampoule 50ml, a fresh pore-refining ampoule with Madagascar centella, pink salt and peptides. Free UK delivery over £40."),
     "A refreshing, non-sticky ampoule that helps pores look refined – Madagascar centella, mineral-rich pink salt and peptides in one step.",
     "SKIN1004 Madagascar Centella Poremizing Fresh Ampoule 50ml is a unisex pore-refining ampoule in the mid-size bottle, a practical everyday size for a twice-daily routine. "
     "Its light, watery fluid gives a burst of hydration and dries down to a fresh, non-sticky feel that will not clog pores. "
     "Mineral-rich Himalayan pink salt helps keep pores clear, nine peptides help skin look firmer and more elastic, and soothing centella, aloe and panthenol keep the complexion calm and comfortable. "
     "The result is skin that looks smoother, clearer and more even in texture.",
     [AMP_KEYS("the Madagascar Centella range's signature soothing ingredient.", "a mineral-rich salt that helps keep pores looking clear.", "nine peptides that help improve the look of firmness and elasticity."),
      how("Use on freshly cleansed and toned skin, morning and evening.", "Smooth a few drops across the face, then press in lightly with your palms.", "Seal with a moisturiser once absorbed.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Fresh Ampoule"), ("Product Type", "Pore-care ampoule / serum"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Centella asiatica, Himalayan pink salt, 9 peptides, aloe, panthenol"),
      ("Best For", "Everyday morning and evening pore care")],
     [("The everyday size", "50ml strikes a balance between value and a bottle that is easy to keep on your shelf."),
      ("Hydrates as it refines", "pore care with hyaluronic acid and panthenol for comfortable, bouncy skin."),
      ("Great under make-up", "a non-sticky finish that creates a smooth base."),
      ("Calming support", "centella and aloe help keep skin comfortable.")],
     [("Is it suitable for oily skin?", "Yes. It has a light, watery texture with a non-sticky finish, and it is designed for all skin types, which makes it a good match for oily and combination skin."),
      ("Can I use it with retinol or acids?", "It is a gentle hydrating serum, so it can usually sit in a routine alongside other actives. Introduce new products one at a time and patch test if your skin is sensitive."),
      ("Do I still need a moisturiser?", "Yes. Follow the ampoule with a moisturiser to seal in hydration – in the morning, finish with SPF.")],
     "done",
     "50ml = brand site (30/50/100ml) + Apotea 50ml + Adore Beauty 50ml (alt stockfile EAN 8809913832348 = Apotea 50ml + Space NK UK). " + AMP_SRC + BRAND_NOTE)

# ---------------------------------------------------------------- 8 Poremizing Light Gel Cream 75ml
item("Skincare", "8809576261646", "SKIN1004 Madagascar Centella Poremizing Light Gel Cream 75ml", S, "Unisex", "21.99", 5,
     "Face Gel", "75", "ml", "face-moisturizer", SK, {"product-form": ["Gel"]},
     [S, "Unisex", "Skincare", "Moisturiser", "Gel Cream", "Pore Care", "Niacinamide", "Centella", "K-Beauty"],
     ("SKIN1004 Poremizing Light Gel Cream 75ml – Lightweight Moisturiser",
      "Shop SKIN1004 Poremizing Light Gel Cream 75ml, an ultra-light gel moisturiser with centella, niacinamide and adenosine for smoother, refined-looking pores."),
     "An ultra-light, cooling gel cream that hydrates and helps refine the look of pores with centella, niacinamide and adenosine.",
     "SKIN1004 Madagascar Centella Poremizing Light Gel Cream 75ml is a unisex lightweight moisturiser that finishes the brand's Poremizing routine. "
     "The gel texture melts into the skin with a cool, fresh feel and absorbs without greasy residue, leaving a smooth, dewy finish that sits well under make-up. "
     "Niacinamide helps brighten and even out tone, adenosine smooths and supports a firmer look, Himalayan pink salt helps keep pores clear, and Madagascar centella keeps skin soothed. "
     "It is a good fit for anyone who wants hydration without the weight of a traditional cream.",
     [keys(("Madagascar centella asiatica", "soothes and supports the skin barrier."),
           ("Niacinamide", "helps brighten and even the look of skin tone."),
           ("Adenosine", "helps skin look smoother and firmer."),
           ("Himalayan pink salt", "the Poremizing line's signature ingredient for clearer-looking pores.")),
      how("Use morning and night as the last step of your skincare routine.",
          "Take an appropriate amount and warm it between your palms.",
          "Press and smooth over the face, then pat lightly to help it absorb.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Light Gel Cream"), ("Product Type", "Lightweight gel moisturiser"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and normal skin that prefers light textures"),
      ("Key Ingredients", "Centella asiatica, niacinamide, adenosine, Himalayan pink salt"),
      ("Best For", "Daily hydration without heaviness – especially warmer months")],
     [("Moisture without the weight", "a melt-in gel that hydrates and leaves no greasy film."),
      ("Cooling and fresh", "a refreshing feel on application, lovely after cleansing on warm days."),
      ("Make-up friendly", "a smooth, dewy base that works well before foundation."),
      ("Completes the Poremizing routine", "pairs naturally with the Poremizing Fresh Ampoule.")],
     [("Is it moisturising enough for dry skin?", "It is designed as an ultra-light gel cream. Oily and combination skin usually find it enough on its own; drier skin may prefer to layer it over a hydrating serum or use a richer cream in colder months."),
      ("Can I wear it under make-up?", "Yes. It absorbs quickly and leaves a smooth, dewy finish, so it works well as a base before SPF and make-up."),
      ("How is it different from a regular face cream?", "It has a gel texture that feels cooling and much lighter than a classic cream, while still hydrating and helping pores look more refined.")],
     "done",
     "75ml = Lookfantastic + Sukoshi + Sephora UK. Gel-cream, melt-in, light, dewy = Lookfantastic + Sukoshi. Centella + niacinamide + adenosine = Lookfantastic + Sukoshi; pink salt = Sukoshi + brand site (Poremizing line). "
     "Witch hazel/cypress (Lookfantastic only) and aloe (Sukoshi only) left out. Use as last step, pat in = Lookfantastic + Sukoshi; AM/PM = Lookfantastic. Skin type not stated by brand – spec gives general guidance (reviews oily). Vegan only on Sukoshi – left out. "
     "Alternative stockfile EAN 8809913834069 not matched online. Supplier form 'Face Gel' kept; taxonomy face moisturiser." + BRAND_NOTE)

# ---------------------------------------------------------------- 9 Poremizing Quick Clay Stick Mask 27g
item("Skincare", "8809913830085", "SKIN1004 Madagascar Centella Poremizing Quick Clay Stick Mask 27g", S, "Unisex", "23.49", 3,
     "Face Mask", "27", "g", "face-mask", SK, {},
     [S, "Unisex", "Skincare", "Clay Mask", "Stick Mask", "Pore Care", "Kaolin", "Centella", "K-Beauty"],
     ("SKIN1004 Quick Clay Stick Mask 27g – Pore Cleansing Clay Mask",
      "Shop SKIN1004 Poremizing Quick Clay Stick Mask 27g, a mess-free clay stick with kaolin, bentonite and centella to clear pores. Free UK delivery over £40."),
     "A mess-free clay mask in a stick – kaolin, bentonite and centella swipe on to draw out impurities in minutes.",
     "SKIN1004 Madagascar Centella Poremizing Quick Clay Stick Mask 27g is a unisex wash-off clay mask in a twist-up stick, so there is no jar, spatula or messy fingers. "
     "Glide it straight over clean skin to leave a thin, even layer, and rinse away after just a few minutes. "
     "A blend of clays, led by kaolin with bentonite and montmorillonite, helps absorb excess sebum and lift impurities from congested pores, while Madagascar centella and aloe vera keep skin soothed and hydrated. "
     "Skin is left feeling clean, refreshed and smoother, without the tight, over-dried feeling of some clay masks.",
     [keys(("Kaolin, bentonite and montmorillonite clays", "absorb excess oil and help clear impurities from pores."),
           ("Madagascar centella asiatica extract", "calms and comforts skin during the mask."),
           ("Aloe vera leaf extract", "adds moisture so skin does not feel tight afterwards.")),
      how("Use after cleansing on dry skin.",
          "Twist up the stick and glide it over the face in a thin layer, avoiding the eyes and mouth.",
          "Leave on for a few minutes (around 2–5 minutes).",
          "Rinse off thoroughly with lukewarm water and follow with your usual skincare.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Poremizing Quick Clay Stick Mask"), ("Product Type", "Wash-off clay stick mask"),
      ("Size", "27g / 0.95 oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for oily and combination skin"),
      ("Key Ingredients", "Kaolin, bentonite, montmorillonite, centella asiatica, aloe vera"),
      ("Best For", "A quick weekly pore detox or targeting the T-zone")],
     [("No mess, no fuss", "a twist-up stick means no jar, no brush and clean hands."),
      ("Ready in minutes", "rinses off after a few minutes – easy to fit into a busy evening."),
      ("Target where you need it", "swipe just over the T-zone, nose or chin for spot treatment of congestion."),
      ("Comfortable finish", "centella and aloe help skin feel soft rather than stripped.")],
     [("How often should I use the clay stick?", "The brand suggests once or twice a week. Clay masks are best as a regular treatment rather than a daily step."),
      ("Can I use it on just my T-zone?", "Yes. Because it is a stick, it is easy to apply only where you get oiliness or congestion, such as the nose, forehead and chin, and multi-mask with something more hydrating elsewhere."),
      ("Will it dry out my skin?", "It is formulated with soothing centella and moisturising aloe and only stays on for a few minutes, so skin feels clean but comfortable. Rinse it off before it fully cracks if your skin is on the drier side.")],
     "done",
     "Size is 27g (Beauty Bay + Lookfantastic + Sephora UK; Ulta 0.95 oz) – supplier said 27ml, title and sheet use 27g. Alternative stockfile EAN 8809913831266 not matched online. "
     "Stick format, wash-off = Ulta + Beauty Bay. Kaolin + bentonite + montmorillonite + centella + aloe = Ulta + Beauty Bay (clay % differs: Ulta 18% vs Beauty Bay 8% – no figure quoted). "
     "Time: Ulta 3–5 min, Beauty Bay 2–3 min – written 'a few minutes (around 2–5)'. 1–2 times a week = brand Q&A on Ulta only. Oily/combination = Ulta brand Q&A; all skin types = Beauty Bay. "
     "Vegan/no artificial fragrance only on Beauty Bay – left out. No product-form metaobject for stick – left blank." + BRAND_NOTE)

# ---------------------------------------------------------------- 10 Probio-Cica Enrich Cream 50ml
item("Skincare", "8809913831297", "SKIN1004 Madagascar Centella Probio-Cica Enrich Cream 50ml", S, "Unisex", "25.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [S, "Unisex", "Skincare", "Moisturiser", "Barrier Cream", "Probiotics", "Ceramides", "Centella", "K-Beauty"],
     ("SKIN1004 Probio-Cica Enrich Cream 50ml – Barrier Moisturiser",
      "Shop SKIN1004 Probio-Cica Enrich Cream 50ml, a rich barrier cream with fermented centella, probiotics and ceramide for soft, dewy, comfortable skin."),
     "A rich yet silky barrier cream that pairs fermented centella with probiotics and ceramide for skin that feels strong and soft.",
     "SKIN1004 Madagascar Centella Probio-Cica Enrich Cream 50ml is a unisex nourishing moisturiser that focuses on strengthening the skin barrier. "
     "At its heart is a lactobacillus-fermented centella asiatica extract, combined with centella extract and ceramide NP to help skin hold on to moisture and feel more resilient. "
     "The concentrated cream has a stretchy, cushiony texture that massages in smoothly and settles to a silky, dewy finish without feeling greasy. "
     "It suits anyone whose skin feels dry, tight or easily stressed and is looking for a comforting final step.",
     [keys(("Lactobacillus / centella asiatica ferment", "fermented centella with probiotics to help support a healthy-looking skin barrier."),
           ("Madagascar centella asiatica extract", "soothes and helps calm stressed skin."),
           ("Ceramide NP", "helps reinforce the barrier and lock in moisture.")),
      how("Use as the final step of your morning or evening routine.",
          "Take a small amount and massage gently over the face and neck.",
          "Pat lightly until fully absorbed; in the morning, follow with SPF.")],
     [("Brand", S), ("Product Name", "Madagascar Centella Probio-Cica Enrich Cream"), ("Product Type", "Barrier-strengthening face cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, dehydrated or stressed skin; comfortable for combination skin in colder months"),
      ("Key Ingredients", "Fermented centella (lactobacillus ferment), centella asiatica, ceramide NP"),
      ("Best For", "Barrier support and rich hydration, especially in autumn and winter")],
     [("Barrier-first care", "probiotic-fermented centella and ceramide help skin feel stronger and more comfortable."),
      ("Rich but silky", "a cushiony cream that melts in to a soft, dewy finish rather than a heavy film."),
      ("Winter-ready", "a comforting choice when cold weather and central heating leave skin tight."),
      ("Gentle formula", "no added fragrance listed in its ingredients.")],
     [("What does 'Probio-Cica' mean?", "It refers to the cream's key ingredient: centella asiatica (cica) fermented with lactobacillus, a probiotic, combined with plain centella extract to soothe and support the skin barrier."),
      ("Is it too heavy for daytime?", "It is a rich, enriching cream, but it absorbs to a silky finish, so many people use it morning and night. If you have oily skin, you may prefer it at night only."),
      ("Can sensitive skin use it?", "No fragrance is listed in its ingredients and it is built around soothing centella and ceramide, which makes it a considerate choice for sensitive skin. Patch test first, as with any new product.")],
     "done",
     "50ml = M&S + Lookfantastic (+ Ulta, Dodoskin). Barrier-strengthening + silky finish = M&S + Lookfantastic. Fermented centella (lactobacillus ferment) + centella + ceramide NP = Lookfantastic INCI + INCIDecoder; probiotics = LF + INCIDecoder. "
     "How to use (final step, massage into face and neck) = Lookfantastic; M&S external-use safety notes. No fragrance in INCI per Lookfantastic + INCIDecoder (fragrance-free label only on INCIDecoder – worded 'no added fragrance listed'). "
     "Vegan only on M&S – left out. Shea/squalane/niacinamide only on LF – left out. Skin type not stated by brand – spec gives general guidance." + BRAND_NOTE)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
