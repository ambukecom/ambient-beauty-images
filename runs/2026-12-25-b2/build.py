import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SH, HP, BP = "Shiseido", "Hair Proud", "Body Proud"
BODY = ("body-lotion", GPC["skin-care"])

# ---------------------------------------------------------------- 1 Essential Energy Hydrating Cream 50ml
item("Skincare", "0729238182851", "Shiseido Essential Energy Hydrating Cream 50ml", SH, "Unisex", "39.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SH, "Unisex", "Skincare", "Moisturiser", "Essential Energy", "Hydrating", "Hyaluronic Acid", "Face Cream"],
     ("Shiseido Essential Energy Hydrating Cream 50ml – Face Moisturiser",
      "Shop Shiseido Essential Energy Hydrating Cream 50ml, a lightweight jar moisturiser with Hyaluronic Acid RED and Ginseng RED for 24-hour hydration."),
     "A lightweight, fast-absorbing face cream that keeps skin hydrated for up to 24 hours and helps fine lines look smoother.",
     "Shiseido Essential Energy Hydrating Cream 50ml is a unisex daily moisturiser for all skin types, including normal, dry and combination skin. "
     "Its airy texture melts in quickly without stickiness, leaving skin soft and supple from the first use and a comfortable base for make-up. "
     "Hyaluronic Acid RED delivers long-lasting moisture, while Ginseng RED, a vitamin C derivative and citrus unshiu peel extract help skin look smoother, plumper and more vibrant over the following weeks. "
     "It is non-comedogenic and dermatologist tested, and the 50ml jar can be refilled.",
     [keys(("Hyaluronic Acid RED", "sodium hyaluronate and sodium acetylated hyaluronate for deep, lasting hydration."),
           ("Ginseng RED (Panax ginseng root extract)", "helps fine lines caused by dryness look less visible."),
           ("2-O-ethyl ascorbic acid", "a stable vitamin C derivative."),
           ("Citrus unshiu peel extract", "a botanical extract in the hydrating formula.")),
      how("Use morning and evening after cleanser and serum, as the last step of your routine.",
          "Dot a small amount onto the cheeks, forehead, nose and chin.",
          "Smooth outwards from the centre of the face, then sweep a little up the neck from throat to jawline.")],
     [("Brand", SH), ("Product Name", "Essential Energy Hydrating Cream"), ("Product Type", "Lightweight hydrating face cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including normal, dry and combination"),
      ("Texture", "Airy, fast-absorbing cream"), ("Best For", "Daily hydration, morning and evening, all year round")],
     [("All-day comfort", "Hyaluronic Acid RED keeps skin feeling moisturised for up to 24 hours."),
      ("No sticky finish", "the airy cream sinks in fast, so it layers neatly under make-up or SPF."),
      ("Smoother-looking skin", "Ginseng RED helps soften the look of dryness lines."),
      ("Refillable jar", "the 50ml jar can be topped up with a refill pod, cutting down on packaging.")],
     [("Will it clog my pores?", "It is non-comedogenic and dermatologist tested, so it is designed not to block pores, even on combination skin."),
      ("Is it rich enough for dry skin in winter?", "It is a lightweight cream, but its hyaluronic acid formula is made for normal and dry skin as well as combination, giving lasting hydration without heaviness."),
      ("What is the difference between this and the 30ml size?", "It is the same Essential Energy Hydrating Cream in a larger 50ml jar, which can also be refilled.")],
     "done",
     "EAN 729238182851 = Shiseido UK + Shiseido US item no. (50ml, refill available). Ingredients HA RED, Ginseng RED, 2-O-ethyl ascorbic acid, citrus unshiu = Shiseido UK; HA + ginseng = Shiseido US + Boots IE. "
     "24h hydration = US + Boots IE. Non-comedogenic/dermatologist tested = UK + US. Test percentages left out. Contains fragrance (parfum, linalool, limonene).")

# ---------------------------------------------------------------- 2 Ultimune Eye 15ml (needs-review)
item("Skincare", "0729238172890", "Shiseido Ultimune Eye Power Infusing Eye Concentrate 15ml", SH, "Unisex", "43.99", 5,
     "Eye Contour Serum", "15", "ml", "eye-cream", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SH, "Unisex", "Skincare", "Eye Serum", "Ultimune", "Dark Circles", "Anti-Ageing", "Eye Care"],
     ("Shiseido Ultimune Eye Power Infusing Eye Concentrate 15ml – Eye Serum",
      "Shop Shiseido Ultimune Eye Power Infusing Eye Concentrate 15ml, a fresh eye serum that hydrates, brightens and smooths the delicate eye area."),
     "A refreshing, non-sticky eye serum that hydrates the delicate eye area and helps it look brighter, smoother and more resilient.",
     "Shiseido Ultimune Eye Power Infusing Eye Concentrate 15ml is a unisex eye serum for all skin types, created as the eye-area partner to Shiseido's Ultimune Power Infusing Serum. "
     "A single pump smooths on easily and absorbs without stickiness, leaving the skin around the eyes feeling refreshed and hydrated. "
     "Built on Shiseido's ImuGeneration technology, it is designed to defend the eye area from everyday damage and target the look of dark circles, fine lines, dryness and roughness. "
     "It is dermatologist tested and suitable for morning and evening use.",
     [how("Use morning and evening after cleanser, softener and your Ultimune Power Infusing Serum.",
          "Press the pump once to dispense onto your fingertips.",
          "Gently smooth around the eye area, then follow with your eye cream and moisturiser.")],
     [("Brand", SH), ("Product Name", "Ultimune Eye Power Infusing Eye Concentrate"), ("Product Type", "Eye serum"),
      ("Volume", "15ml / 0.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Texture", "Light, non-sticky serum with pump"), ("Best For", "Tired-looking eyes, dark circles and fine lines, morning and evening")],
     [("Brighter-looking eyes", "helps the look of dark circles and dullness around the eyes."),
      ("Fresh, light feel", "a non-sticky formula that absorbs quickly and sits well under make-up."),
      ("Everyday defence", "designed to help the delicate eye area stay smooth and resilient."),
      ("Easy to dose", "one pump is enough for both eyes, so the 15ml lasts.")],
     [("Can I use it with the Ultimune face serum?", "Yes. It is designed to be applied after the Ultimune Power Infusing Serum, as the eye-area step of the same routine."),
      ("Is it suitable for sensitive eyes?", "It is dermatologist tested and suitable for all skin types, but it contains fragrance, so patch test first if your eye area is sensitive."),
      ("Can I wear it under concealer?", "Yes. The light, non-sticky texture absorbs quickly, so you can follow with eye cream and concealer in the morning.")],
     "needs-review",
     "EAN 0729238172890 NOT confirmed: Shiseido US page for 'Ultimune Eye Power Infusing Eye Concentrate' uses 0730852172890; John Lewis (discontinued) + Boots (older 'Ultimune Power Infusing Eye Concentrate', ImuGeneration) show no EAN. "
     "Newer version claims ImuGenerationRED 10x extracts – left out because version is unclear; check the box (ImuGeneration vs ImuGenerationRED). "
     "Use steps = Shiseido US + Boots. All skin types = JL + Boots. Dermatologist tested = US + Boots. Contains fragrance (Boots INCI). Test percentages left out.")

# ---------------------------------------------------------------- 3 Vital Perfection Bright Revitalizing Lotion Enriched 150ml
item("Skincare", "0729238210448", "Shiseido Vital Perfection Bright Revitalizing Lotion Enriched 150ml", SH, "Unisex", "43.99", 5,
     "Face Toner", "150", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SH, "Unisex", "Skincare", "Face Lotion", "Vital Perfection", "Brightening", "Anti-Ageing", "Toner"],
     ("Shiseido Vital Perfection Bright Revitalizing Lotion Enriched 150ml",
      "Shop Shiseido Vital Perfection Bright Revitalizing Lotion Enriched 150ml, a softening face lotion with safflower extract and VP8 for brighter skin."),
     "A revitalising face lotion that hydrates and helps skin look firmer and more luminous, with less visible dark spots and dullness.",
     "Shiseido Vital Perfection Bright Revitalizing Lotion Enriched 150ml is a unisex anti-ageing face lotion, used straight after cleansing to prepare skin for the rest of your routine. "
     "It floods skin with hydration for a softer, more supple feel and a fresher, more radiant look, while working on several visible signs of ageing at once. "
     "Its formula combines safflower extract with Shiseido VP8, which contains chai hu extract, tea extract and the brightening ingredient 4MSK, to target the appearance of dark spots and dullness and help skin feel firmer. "
     "It is designed to pair with the Vital Perfection Bright Revitalizing Emulsion Enriched.",
     [keys(("Safflower extract", "part of the revitalising formula."),
           ("Shiseido VP8", "a complex containing chai hu extract and tea extract."),
           ("4MSK", "a brightening ingredient that targets the look of dark spots.")),
      how("Use morning and night, after cleanser.",
          "Pour an appropriate amount onto the palm of your hand or a cotton pad.",
          "Smooth over the face, then follow with the Bright Revitalizing Emulsion Enriched or your moisturiser.")],
     [("Brand", SH), ("Product Name", "Vital Perfection Bright Revitalizing Lotion Enriched"), ("Product Type", "Revitalising face lotion (softener)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Texture", "Lotion"),
      ("Best For", "Dullness, dark spots and loss of firmness, morning and night")],
     [("Brighter-looking skin", "4MSK and VP8 target the appearance of dark spots and dullness."),
      ("Hydration first", "leaves skin soft, supple and ready for serum and moisturiser."),
      ("Cotton pad or hands", "apply it whichever way suits your routine."),
      ("Works as a pair", "designed to be followed by the Bright Revitalizing Emulsion Enriched.")],
     [("Is this a toner or a moisturiser?", "It is a face lotion, used like a toner or softener after cleansing and before your emulsion or moisturiser."),
      ("Should I use a cotton pad?", "Either works: Shiseido says to apply it with the palm of your hand or a cotton pad and smooth it over the face."),
      ("Can I use it every day?", "Yes. It is made for use every morning and night, after cleanser.")],
     "done",
     "Name/150ml = Shiseido HK (item 10121044101) + Nykaa/Tira. Claims, safflower + VP8 (chai hu, tea, 4MSK) and how to use = Shiseido HK + Laneway (Melbourne Airport). "
     "Supplier form says 'Anti-Ageing Cream' but every source sells it as a lotion – listed as a face lotion/toner. EAN 0729238210448 not found online. Skin type for 'Enriched' not stated anywhere – left out. Fragrance not stated. Test percentages left out.")

# ---------------------------------------------------------------- 4 Hair Proud Revive & Repair Shampoo 360ml
item("Haircare", "5056183608446", "Hair Proud Revive & Repair Shampoo 360ml", HP, "Unisex", "15.49", 5,
     "Shampoo", "360", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged"]},
     [HP, "Unisex", "Haircare", "Shampoo", "Revive & Repair", "Damaged Hair", "Vegan", "Niacinamide"],
     ("Hair Proud Revive & Repair Shampoo 360ml – Damaged Hair Shampoo",
      "Shop Hair Proud Revive & Repair Shampoo 360ml, a vegan shampoo with niacinamide, wheat protein and panthenol for damaged hair. Free UK delivery over £40."),
     "A creamy, non-stripping shampoo that cleanses damaged hair while niacinamide and wheat protein help strengthen and smooth.",
     "Hair Proud Revive & Repair Shampoo 360ml is a unisex repairing shampoo for damaged and chemically treated hair. "
     "It lathers into a creamy foam that cleanses hair and scalp without stripping, then rinses away to leave lengths feeling smoother and stronger. "
     "A vitamin and protein repair complex of niacinamide, hydrolysed wheat protein and panthenol, with aloe leaf juice, is designed to reduce breakage and smooth the hair cuticle. "
     "The formula is vegan, cruelty-free and free from SLS, SLES, phthalates and parabens.",
     [keys(("Niacinamide", "vitamin B3, part of the repair complex."),
           ("Hydrolysed wheat protein", "helps strengthen weak, damaged lengths."),
           ("Panthenol", "provitamin B5 for softer, smoother-feeling hair."),
           ("Aloe barbadensis leaf juice", "a soothing plant ingredient.")),
      how("Massage into damp hair and scalp and work into a lather.",
          "Rinse thoroughly and repeat if needed.",
          "For best results, follow with the Revive & Repair Conditioner.")],
     [("Brand", HP), ("Product Name", "Revive & Repair Shampoo"), ("Product Type", "Repairing shampoo"),
      ("Volume", "360ml / 12.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Damaged and chemically treated hair"),
      ("Free From", "SLS, SLES, phthalates and parabens; vegan and cruelty-free"), ("Best For", "Everyday cleansing for damaged hair")],
     [("Gentle on damaged hair", "cleanses without stripping, so lengths do not feel rough after washing."),
      ("Repair complex", "niacinamide, wheat protein and panthenol work on breakage and smoothness."),
      ("Clean, vegan formula", "free from SLS, SLES, phthalates and parabens."),
      ("Big 360ml bottle", "plenty for regular washing.")],
     [("Is it sulphate-free?", "It is free from SLS and SLES, and also free from phthalates and parabens."),
      ("Is it good for bleached or coloured hair?", "It is made for damaged and chemically treated hair, cleansing gently while the repair complex helps reduce breakage."),
      ("Which conditioner should I use with it?", "Hair Proud recommends following it with the Revive & Repair Conditioner from the same range.")],
     "done",
     "360ml = Cosmetify. Claims + niacinamide, wheat protein, panthenol = Beauty Bay + Cosmetify; aloe + INCI + vegan/SLS/SLES/phthalate/paraben-free + how to use = Beauty Bay. "
     "'Stimulate hair growth' claim (Beauty Bay only) left out. EAN not found online. Contains parfum. Beauty Bay out of stock.")

# ---------------------------------------------------------------- 5 Hair Proud Smooth & Shine Hair Mask 200ml (needs-review)
item("Haircare", "5056183611088", "Hair Proud Smooth & Shine Hair Mask 200ml", HP, "Unisex", "14.99", 5,
     "Hair Mask", "200", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [HP, "Unisex", "Haircare", "Hair Mask", "Smooth & Shine", "Shine", "Smoothing", "10 Minute Mask"],
     ("Hair Proud Smooth & Shine Hair Mask 200ml – Shine Hair Mask",
      "Shop Hair Proud Smooth & Shine Hair Mask 200ml, a 10-minute deep-conditioning mask with rice protein and macadamia oil for soft, glossy hair."),
     "A quick deep-conditioning mask that leaves hair softer, detangled and visibly glossier in ten minutes.",
     "Hair Proud Smooth & Shine Hair Mask 200ml is a unisex rinse-out treatment for hair that looks dull or feels rough. "
     "Applied to clean, damp hair and left for ten minutes, it conditions the lengths to help them feel softer and easier to detangle, then rinses out to a lightweight, glossy finish. "
     "Rice-derived protein and macadamia oil help smooth the hair and boost shine without heaviness.",
     [keys(("Rice-derived protein", "helps smooth and condition the hair."),
           ("Macadamia oil", "a nourishing oil that helps detangle and soften.")),
      how("After shampooing, apply to clean, damp hair and coat the lengths thoroughly.",
          "Leave on for 10 minutes.",
          "Rinse well and style as usual.")],
     [("Brand", HP), ("Product Name", "Smooth & Shine Hair Mask"), ("Product Type", "Rinse-out hair mask"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dull, rough or hard-to-detangle hair"),
      ("Treatment Time", "10 minutes"), ("Best For", "A weekly shine boost or before a special occasion")],
     [("Glossy finish", "boosts visible shine with a lightweight, not greasy, feel."),
      ("Ten-minute treatment", "fits into a normal wash day."),
      ("Easier detangling", "macadamia oil helps combs glide through."),
      ("Soft, smooth lengths", "rice protein helps rough hair feel smoother.")],
     [("How long should I leave it on?", "Leave it on clean, damp hair for 10 minutes, then rinse."),
      ("Will it weigh fine hair down?", "It is designed to give a lightweight gloss finish, so rinse thoroughly and concentrate it on the lengths if your hair is fine."),
      ("Can I use it instead of conditioner?", "It works as a deep-conditioning step after shampoo; use it in place of conditioner on the days you use the mask.")],
     "needs-review",
     "Only one source found: Cosmetify (200ml, claims, 'hydrating ceramide', rice protein, macadamia oil, 10-minute use). Beauty Bay page missing. "
     "SkinSort 'Hair Proud Shine Sauce 10 Minute Shine Hair Mask' INCI has rice protein + macadamia oil (no ceramide) – possibly the same mask under another name, not confirmed. "
     "Ceramide left out. EAN not found online. Description kept general.")

# ---------------------------------------------------------------- 6 Hair Proud Super Hydrating Conditioner 360ml
item("Haircare", "5056183608415", "Hair Proud Super Hydrating Conditioner 360ml", HP, "Unisex", "15.49", 5,
     "Conditioner", "360", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling"]},
     [HP, "Unisex", "Haircare", "Conditioner", "Super Hydrating", "Dry Hair", "Vegan", "Anti-Frizz"],
     ("Hair Proud Super Hydrating Conditioner 360ml – Dry Hair",
      "Shop Hair Proud Super Hydrating Conditioner 360ml, a vegan conditioner with argan, borage and jojoba oils to defrizz dry hair. Free UK delivery over £40."),
     "A creamy hydrating conditioner with argan, borage and jojoba oils that locks moisture into dry hair and helps tame frizz.",
     "Hair Proud Super Hydrating Conditioner 360ml is a unisex moisture conditioner for dry, thirsty hair. "
     "Worked through freshly washed hair from roots to ends, its creamy texture helps detangle and soften, and a short leave-on time lets it lock moisture in before you rinse. "
     "A blend of argan, borage and jojoba oils is paired with a hyaluronic acid complex, niacinamide and hydrolysed wheat protein to defrizz and leave hair smoother and more manageable. "
     "It is vegan, cruelty-free and free from SLS, SLES, phthalates and parabens.",
     [keys(("Argan, borage and jojoba oils", "a nourishing oil blend for softness."),
           ("Hyaluronic acid complex", "helps lock moisture into the hair."),
           ("Niacinamide", "vitamin B3 in the conditioning formula."),
           ("Hydrolysed wheat protein", "helps strengthen and smooth the lengths.")),
      how("After shampooing, ideally with the Super Hydrating Shampoo, apply generously to wet hair.",
          "Work through from scalp to ends and leave on for a few minutes – longer for very damaged hair.",
          "Rinse thoroughly.")],
     [("Brand", HP), ("Product Name", "Super Hydrating Conditioner"), ("Product Type", "Hydrating conditioner"),
      ("Volume", "360ml / 12.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, frizz-prone hair"),
      ("Free From", "SLS, SLES, phthalates and parabens; vegan and cruelty-free"), ("Best For", "Every wash, especially in dry winter weather")],
     [("Moisture that stays", "the hyaluronic acid complex helps lock hydration into dry hair."),
      ("Less frizz", "argan, borage and jojoba oils smooth and soften."),
      ("Flexible treatment", "rinse after a few minutes or leave it longer on damaged hair."),
      ("Vegan and clean", "free from SLS, SLES, phthalates and parabens.")],
     [("Can I leave it on longer for very dry hair?", "Yes. Hair Proud suggests leaving it on for longer on heavily damaged hair before rinsing."),
      ("Does it pair with a shampoo?", "It is designed to follow the Super Hydrating Shampoo from the same range."),
      ("Is it vegan?", "Yes. It is vegan, cruelty-free and free from SLS, SLES, phthalates and parabens.")],
     "done",
     "360ml = Lyko. Argan/borage/jojoba + how to use = Beauty Bay + Lyko; HA complex, niacinamide, wheat protein, INCI, vegan/free-from = Beauty Bay. "
     "Lyko marks it 'withdrawn' (discontinued line). EAN not found online. Contains parfum.")

# ---------------------------------------------------------------- 7 Body Proud Hot Yoga Body Cream 120ml (needs-review)
item("Bath & Body", "5056183612092", "Body Proud The Hot Yoga Firming Body Cream 120ml", BP, "Unisex", "13.99", 5,
     "Body Cream", "120", "ml", *BODY, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [BP, "Unisex", "Bath & Body", "Body Cream", "Hot Yoga", "Firming", "Warming", "Vegan"],
     ("Body Proud The Hot Yoga Firming Body Cream 120ml – Warming Cream",
      "Shop Body Proud The Hot Yoga Firming Body Cream 120ml, a vegan warming body moisturiser with sweet almond oil to massage into tummy and arms."),
     "A warming, massage-activated body cream that hydrates and helps skin on the tummy and arms look firmer and more toned.",
     "Body Proud The Hot Yoga Firming Body Cream 120ml is a unisex daily body moisturiser designed for targeted areas such as the tummy and arms. "
     "Massaged in, it gives a gentle warming sensation as it absorbs, leaving skin hydrated and feeling smoother. "
     "Sweet almond oil and glycerin moisturise, with pomegranate extract in the formula, and it is vegan friendly with no animal-derived ingredients.",
     [keys(("Sweet almond oil", "a softening, nourishing plant oil."),
           ("Glycerin", "draws moisture into the skin."),
           ("Pomegranate extract", "a fruit extract in the formula.")),
      how("Apply to clean, dry skin on the tummy, arms or other areas you want to target.",
          "Massage in firmly until absorbed to activate the warming feel.",
          "Wash your hands after use and keep away from the eyes.")],
     [("Brand", BP), ("Product Name", "The Hot Yoga Firming Body Cream"), ("Product Type", "Warming firming body cream"),
      ("Volume", "120ml / 4 fl oz"), ("Gender", "Unisex"), ("Feel", "Warming on massage"),
      ("Best For", "Daily care for tummy and arms")],
     [("A warming massage", "the cream warms as you work it in, turning moisturising into a ritual."),
      ("Targeted care", "made for areas such as the tummy and arms."),
      ("Hydrating base", "sweet almond oil and glycerin leave skin soft."),
      ("Vegan friendly", "no animal-derived ingredients.")],
     [("Does it actually feel warm?", "Yes. It is a massage-activated cream, so you feel a gentle warmth as you rub it in."),
      ("Where should I use it?", "It is designed for targeted areas such as the tummy and arms; avoid the face, eyes and broken skin."),
      ("Is it suitable for sensitive skin?", "Warming creams can tingle, and this one contains fragrance, so patch test on a small area first if your skin is sensitive.")],
     "needs-review",
     "Only one full source: Cosmetify (120ml, warming massage-activated, firming/toning tummy + arms, almond oil, glycerin, pomegranate, vegan). SkinSort confirms name 'The Hot Yoga Firming Body Cream' only (dupes page). "
     "Beauty Bay page missing; Letu.ru empty. 'Warmth lasts up to an hour' (Cosmetify only) left out. Usage steps kept general (Cosmetify: 'apply with massage'). Title uses the product's full name; supplier: Hot Yoga Body Cream. EAN not found online. Contains fragrance.")

# ---------------------------------------------------------------- 8 Body Proud Sleep Hero Overnight Recovery Body Mask 200g
item("Bath & Body", "5056183609030", "Body Proud Sleep Hero Overnight Recovery Body Mask 200g", BP, "Unisex", "15.49", 5,
     "Body Cream", "200", "g", *BODY, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [BP, "Unisex", "Bath & Body", "Body Mask", "Sleep Hero", "Overnight", "Hyaluronic Acid", "Niacinamide"],
     ("Body Proud Sleep Hero Overnight Recovery Body Mask 200g",
      "Shop Body Proud Sleep Hero Overnight Recovery Body Mask 200g, a vegan overnight body treatment with hyaluronic acid and niacinamide for smoother skin."),
     "An overnight body mask with hyaluronic acid and niacinamide that deeply hydrates and smooths skin while you sleep, wrapped in a soft midnight garden and musk scent.",
     "Body Proud Sleep Hero Overnight Recovery Body Mask 200g is a unisex leave-on body treatment that works while you sleep. "
     "Smoothed over damp or dry skin before bed, it sinks in to deeply hydrate, so skin looks smoother and feels softer by morning. "
     "Hyaluronic acid and niacinamide lead the formula, alongside soya oil and a touch of retinol, and the calming midnight garden and musk fragrance makes it part of a relaxing bedtime routine. "
     "It is vegan and cruelty-free.",
     [keys(("Hyaluronic acid (sodium hyaluronate)", "draws moisture into the skin."),
           ("Niacinamide", "helps skin look smoother and more even."),
           ("Retinol", "a vitamin A ingredient included in the formula."),
           ("Soya oil", "a softening plant oil.")),
      how("Apply to damp or dry skin before bed.",
          "Massage over arms, legs and body until absorbed and leave on overnight.",
          "Follow with SPF on exposed areas during the day, as the formula contains retinol.")],
     [("Brand", BP), ("Product Name", "Sleep Hero Overnight Recovery Body Mask"), ("Product Type", "Overnight leave-on body mask"),
      ("Size", "200g"), ("Gender", "Unisex"), ("Scent", "Midnight garden and musk"),
      ("Best For", "Dry, rough-feeling skin; bedtime routine, especially in winter")],
     [("Works while you sleep", "apply before bed and wake up to softer, smoother skin."),
      ("Deep hydration", "hyaluronic acid and niacinamide target dryness."),
      ("Bedtime ritual", "the soft midnight garden and musk scent helps you wind down."),
      ("Vegan and cruelty-free", "a body mask without animal-derived ingredients.")],
     [("Do I need to wash it off?", "No. It is an overnight mask: apply it before bed and leave it on while you sleep."),
      ("Can I use it during pregnancy?", "The formula contains retinol, so check with your doctor or midwife before using it if you are pregnant or breastfeeding."),
      ("What does it smell like?", "It has a soft midnight garden and musk scent designed for the evening.")],
     "done",
     "Name 'Sleep Hero Overnight Recovery Body Mask' = Beauty Bay + Lyko (supplier name word order differs). 200g = Cosmetify + supplier (Lyko says 200 ml – check pack). "
     "Hydrate/smooth overnight, HA + niacinamide, apply damp or dry before bed, midnight garden & musk = Beauty Bay + Lyko. Retinol, soya oil = Beauty Bay INCI. Vegan = Beauty Bay. "
     "Cosmetify's caffeine/peptides/ceramides are NOT in the INCI – left out; 2–3x weekly (Cosmetify only) left out. SPF/pregnancy lines are general retinol care advice. Lyko lists as discontinued. EAN not found.")

# ---------------------------------------------------------------- 9 Body Proud Smooth Talk Exfoliating Body Serum 120ml (needs-review)
item("Bath & Body", "5056183609016", "Body Proud Smooth Talk Exfoliating Body Serum 120ml", BP, "Unisex", "15.49", 5,
     "Body Serum", "120", "ml", *BODY, {"age-group": ["Adults"], "product-form": ["Lotion"]},
     [BP, "Unisex", "Bath & Body", "Body Serum", "Smooth Talk", "Exfoliating", "Lactic Acid", "Vegan"],
     ("Body Proud Smooth Talk Exfoliating Body Serum 120ml – Lactic Acid",
      "Shop Body Proud Smooth Talk Exfoliating Body Serum 120ml, a vegan lactic acid body serum with niacinamide that smooths rough skin without grit."),
     "A grit-free exfoliating body serum with lactic acid and niacinamide that smooths rough patches and evens out the look of skin tone.",
     "Body Proud Smooth Talk Exfoliating Body Serum 120ml is a unisex chemical exfoliant for the body, made for rough areas such as elbows, knees and thighs as well as all-over use. "
     "Instead of scrubbing grains, lactic acid gently loosens dull surface skin, so bumpy, rough patches feel smoother and skin looks brighter and more even. "
     "Niacinamide, caffeine and vitamin E support the formula, finished with a fresh botanical and green tea scent. It is vegan and cruelty-free.",
     [keys(("Lactic acid", "an AHA that gently exfoliates and smooths."),
           ("Niacinamide", "helps improve the look of uneven skin tone."),
           ("Caffeine", "an energising ingredient in the formula."),
           ("Vitamin E (tocopheryl acetate)", "helps keep skin soft.")),
      how("Apply to clean skin, on targeted rough areas or all over, avoiding the face and eye area.",
          "Follow with a body moisturiser.",
          "Use SPF on exposed skin during the day, as AHAs can make skin more sensitive to the sun.")],
     [("Brand", BP), ("Product Name", "Smooth Talk Exfoliating Body Serum"), ("Product Type", "Exfoliating body serum (AHA)"),
      ("Volume", "120ml / 4 fl oz"), ("Gender", "Unisex"), ("Scent", "Bright botanicals and green tea"),
      ("Best For", "Rough, bumpy areas such as elbows, knees and thighs")],
     [("Smooth without scrubbing", "lactic acid exfoliates gently with no gritty particles."),
      ("More even-looking skin", "niacinamide helps brighten and even out skin tone."),
      ("Targeted or all over", "use it on rough patches or across the whole body."),
      ("Vegan and cruelty-free", "a clean-feeling formula with a fresh green tea scent.")],
     [("Can it help bumpy skin on the arms and thighs?", "It is designed to smooth rough, bumpy areas such as elbows, knees and thighs by gently exfoliating with lactic acid."),
      ("Can I use it on my face?", "No. It is a body serum: avoid the face and eye area."),
      ("Is it suitable for sensitive skin?", "It contains an AHA and fragrance, so patch test first, avoid freshly shaved or broken skin and use SPF on exposed areas.")],
     "needs-review",
     "Lactic acid, niacinamide, vitamin E, caffeine (INCI) = Beauty Bay + SkinSort. 120ml = Cosmetify. Vegan/cruelty-free = Beauty Bay + SkinSort. Scent = Beauty Bay. "
     "REVIEW: how to use conflicts – Beauty Bay leave-on then moisturiser; Cosmetify leave 10 min then rinse. Beauty Bay version used – check pack. "
     "Cosmetify's glycolic acid, keratin, peach, cucumber are NOT in the INCI – left out. SPF line is general AHA advice. EAN not found.")

# ---------------------------------------------------------------- 10 Body Proud The Hot Seat Booty Cream 120ml (needs-review)
item("Bath & Body", "5056183611392", "Body Proud The Hot Seat Sculpting Booty Cream 120ml", BP, "Unisex", "14.99", 5,
     "Body Cream", "120", "ml", *BODY, {"age-group": ["Adults"], "product-form": ["Cream"]},
     [BP, "Unisex", "Bath & Body", "Body Cream", "Hot Seat", "Booty Cream", "Caffeine", "Vegan"],
     ("Body Proud The Hot Seat Sculpting Booty Cream 120ml",
      "Shop Body Proud The Hot Seat Sculpting Booty Cream 120ml, a nourishing vegan cream with caffeine and apricot kernel oil for smooth-looking skin."),
     "A nourishing booty cream with caffeine and apricot kernel oil that conditions the skin on the bum and thighs for a smooth, toned look.",
     "Body Proud The Hot Seat Sculpting Booty Cream 120ml is a unisex body cream made for the skin around the buttocks and thighs. "
     "Its rich, semi-occlusive texture spreads easily and helps hold moisture in, leaving skin conditioned and smooth-looking. "
     "Apricot kernel oil and glycerin nourish, while caffeine and a plant leaf extract sit in the formula, along with a warming agent (vanillyl butyl ether), so you may feel gentle warmth as you massage it in. "
     "It is vegan friendly.",
     [keys(("Apricot kernel oil", "a light, nourishing plant oil."),
           ("Glycerin", "helps keep skin hydrated."),
           ("Caffeine", "an energising ingredient used in body-contouring creams."),
           ("Vanillyl butyl ether", "a warming agent in the formula.")),
      how("Apply to clean, dry skin on the bum and thighs as needed.",
          "Massage in with firm, upward strokes until absorbed.",
          "Wash your hands after use and avoid the eyes and broken skin.")],
     [("Brand", BP), ("Product Name", "The Hot Seat Sculpting Booty Cream"), ("Product Type", "Booty and thigh cream"),
      ("Volume", "120ml / 4 fl oz"), ("Gender", "Unisex"), ("Texture", "Rich, semi-occlusive cream"),
      ("Best For", "Targeted care for the bum and thighs")],
     [("Made for your booty", "a cream designed for the skin around the buttocks and thighs."),
      ("Smooth, conditioned skin", "apricot kernel oil and glycerin keep skin soft."),
      ("A warming massage", "a warming agent adds gentle heat as you work it in."),
      ("Vegan friendly", "no animal-derived ingredients.")],
     [("Will it feel warm?", "It contains vanillyl butyl ether, a warming ingredient, so you may feel gentle warmth as you massage it in."),
      ("Is it suitable for sensitive skin?", "It contains fragrance and a warming agent, so patch test first and avoid broken or freshly shaved skin."),
      ("How often can I use it?", "Body Proud says to apply it as needed, so you can use it as often as suits your body care routine.")],
     "needs-review",
     "Claims (nourishing cream for skin around buttocks, semi-occlusive, 'apply as needed') + 120ml = Cosmetify only. Name 'The Hot Seat Sculpting Booty Cream' + INCI (apricot kernel oil, caffeine, vanillyl butyl ether, vegan) = Skincarisma; SkinSort = name + body lotion. "
     "No sculpting/firming claim confirmed – kept general. Warming wording is from INCI (vanillyl butyl ether), not a brand claim. Beauty Bay page missing. Title uses full product name; supplier: The Hot Seat Booty Cream. EAN not found. Contains fragrance.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs()
