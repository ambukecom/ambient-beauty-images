import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c34"
TAXON["sunscreen"] = "hb-3-2-9-15"  # Health & Beauty > Personal Care > Cosmetics > Skin Care > Sunscreen (taxonomy search)

def item(bc, title, gender, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor=SP, type="Skincare", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=GPC["skin-care"], tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SP = "Skin Proud"

# 1 ---------------------------------------------------------------- Jelly Bright Essence 150ml
item("5056183602901", "Skin Proud Jelly Bright Moisture Boosting Essence 150ml", "Women", "17.49", 5,
     "Face Gel", "150", "ml", "face-toner", {},
     [SP, "Women", "Skincare", "Essence", "Toner", "Jelly Bright", "Niacinamide", "Hydrating", "Vegan"],
     ("Skin Proud Jelly Bright Moisture Boosting Essence 150ml – Jelly Toner",
      "Shop Skin Proud Jelly Bright Moisture Boosting Essence 150ml, a vegan jelly toner with niacinamide, magnolia and peony that softens and hydrates skin."),
     "A bouncy jelly essence that preps skin with niacinamide, magnolia and peony so your serums and moisturiser can do more.",
     "Skin Proud Jelly Bright Moisture Boosting Essence 150ml is a jelly-textured hydrating essence for women that sits between cleansing and the rest of your routine. "
     "Used like a toner, it gives skin a first layer of moisture and is designed to boost the performance of the moisturiser and serums that follow. "
     "Niacinamide works alongside antioxidant-rich magnolia extract to help even out the look of the complexion, while peony extract helps leave skin soft and comfortable. "
     "The formula is vegan and cruelty-free.",
     [keys(("Niacinamide (vitamin B3)", "helps skin look more even and feel softer."),
           ("Magnolia extract", "an antioxidant-rich botanical that helps even out the look of the complexion."),
           ("Peony extract", "helps protect and soften the skin."),
           ("Glycerin and betaine", "humectants that help draw in and hold moisture.")),
      how("Shake before use.",
          "After cleansing, apply a little to a cotton pad.",
          "Smooth gently over the face and neck.",
          "Follow with your usual serum and moisturiser.")],
     [("Brand", SP), ("Product Name", "Jelly Bright Moisture Boosting Essence"), ("Product Type", "Hydrating jelly essence / toner"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Niacinamide, magnolia extract, peony extract"), ("Best For", "Prepping skin for serums and moisturiser, morning and evening")],
     [("A first layer of moisture", "the jelly texture gives skin a hydrating base before the rest of your routine."),
      ("Helps your routine work harder", "designed to boost the hydration of the serums and moisturiser you already use."),
      ("Softer, more even-looking skin", "niacinamide, magnolia and peony help leave the complexion smooth and comfortable."),
      ("Vegan and cruelty-free", "a feel-good addition to an everyday routine.")],
     [("Is this an essence or a toner?", "It is a hydrating essence with a jelly texture that is applied like a toner – on a cotton pad after cleansing – before your serum and moisturiser."),
      ("Why do I need to shake it?", "The brand recommends shaking before use so the jelly formula is evenly mixed each time you apply it."),
      ("Does it contain fragrance?", "Yes, parfum appears in the ingredient list, so if your skin is very reactive it is worth patch testing first.")],
     "done",
     "No EAN match found online. Name: Beauty Bay 'Jelly Bright Moisture Boosting Essence' 150ml; Watsons UAE 'Jelly Bright Hydrating Essence 150ml'; supplier 'Moisturising Essence' – Beauty Bay name used. "
     "Jelly toner/essence that boosts moisturiser and serums = Beauty Bay + Watsons. Niacinamide, magnolia, peony = Watsons + Beauty Bay INCI (Magnolia Biondii, Paeonia Officinalis, Niacinamide). "
     "How to use (cotton pad after cleansing, face and neck) = Beauty Bay + Watsons; shake before use = Watsons only. All skin types = Watsons. Vegan + cruelty-free = Beauty Bay only. Parfum + glycerin/betaine = Beauty Bay INCI. "
     "INCI also contains shimmer pigments (fluorphlogopite, TiO2, tin oxide) – not claimed. Both retailers out of stock. Supplier gender Women kept (product is unisex in use).")

# 2 ---------------------------------------------------------------- Proud Pods Squalane 30 x 0.3ml
item("5056183607487", "Skin Proud Proud Pods 100% Squalane Skin Capsules 30 x 0.3ml", "Women", "17.49", 5,
     "Face Serum", "0.3", "ml", "face-serum", {"product-form": ["Liquid"]},
     [SP, "Women", "Skincare", "Face Serum", "Squalane", "Capsules", "Proud Pods", "Hydrating", "Non-Comedogenic"],
     ("Skin Proud Proud Pods 100% Squalane Skin Capsules 30 x 0.3ml – Oil",
      "Shop Skin Proud Proud Pods 100% Squalane Skin Capsules: 30 single-dose 0.3ml pods of lightweight, non-greasy squalane that hydrate and soften skin."),
     "Pure squalane in 30 single-dose pods – a lightweight, non-greasy way to soften skin and top up moisture.",
     "Skin Proud Proud Pods 100% Squalane Skin Capsules 30 x 0.3ml is a pack of 30 single-use capsules for women, each holding one dose of pure squalane. "
     "Squalane is an emollient that mimics the skin's own oils, so it sinks in without a heavy, greasy finish while helping to soften rough texture and limit moisture loss. "
     "Because every pod is a single measured dose, the oil stays fresh and hygienic, there is no guesswork over how much to use, and the capsules are easy to take away with you.",
     [("What's Inside", ul(["30 single-use capsules, 0.3ml each (9ml in total)", "Ingredient: 100% squalane"])),
      how("Cleanse (and tone and apply serum, if you use them).",
          "Open one pod and release the oil onto clean fingertips.",
          "Massage over the face and neck until absorbed.",
          "Use on its own or over moisturiser – one capsule is one dose.")],
     [("Brand", SP), ("Product Name", "Proud Pods 100% Squalane Skin Capsules"), ("Product Type", "Single-dose face oil / serum capsules"),
      ("Volume", "30 x 0.3ml capsules (9ml)"), ("Gender", "Women"), ("Skin Type", "All skin types; especially dry or dehydrated skin"),
      ("Key Ingredient", "100% squalane"), ("Best For", "Evening routines, travel and an extra moisture boost")],
     [("One ingredient, nothing else", "pure squalane with no added extras – simple for minimal routines."),
      ("Light, not greasy", "absorbs quickly and is described as non-comedogenic."),
      ("Fresh every time", "each sealed capsule is a hygienic single dose."),
      ("Made for travel", "drop a few pods into a wash bag instead of carrying a bottle.")],
     [("How many capsules do I use at once?", "One capsule is one dose for the face and neck, so the pack gives you 30 applications."),
      ("Can I use it with my moisturiser?", "Yes. Use it on its own after serum, or press it over your moisturiser as a final step to seal in hydration."),
      ("Is squalane suitable for oily skin?", "Squalane is lightweight and the brand describes it as non-comedogenic, so many oily and combination skin types use it – start with evenings to see how your skin likes it.")],
     "done",
     "EAN 5056183607487 = Superdrug marketplace (Proud Pods 100% Squalane Skin Capsules 30 x 0.3ml / 9ml). Beauty Bay = '100% Squalane Serum Capsules', 30 capsules. "
     "100% squalane = Superdrug + Beauty Bay (INCI 100% squalane). Lightweight/non-greasy = Superdrug + Beauty Bay; non-comedogenic + travel = Beauty Bay; moisture loss/barrier + all skin types = Superdrug. "
     "How to use = Superdrug (one pod, fingertips, face and neck) + Beauty Bay (one capsule = one daily dose). Plant-derived source not confirmed – left out. Supplier gender Women kept.")

# 3 ---------------------------------------------------------------- Recharge Overnight Retinol 25ml
item("5056183601966", "Skin Proud Recharge Overnight 0.5% Retinol Serum 25ml", "Unisex", "17.49", 5,
     "Face Serum", "25", "ml", "face-serum", {"product-form": ["Liquid"]},
     [SP, "Unisex", "Skincare", "Face Serum", "Retinol", "Night Serum", "Recharge", "Hyaluronic Acid", "Vegan"],
     ("Skin Proud Recharge Overnight 0.5% Retinol Serum 25ml – Night Serum",
      "Shop Skin Proud Recharge Overnight 0.5% Retinol Serum 25ml, a lightweight vegan night serum with hyaluronic acid for smoother, more even-looking skin."),
     "A lightweight overnight serum that pairs 0.5% retinol with hyaluronic acid to renew the look of skin while you sleep.",
     "Skin Proud Recharge Overnight 0.5% Retinol Serum 25ml is a unisex evening serum designed to encourage skin renewal for a more even-looking tone and smoother texture. "
     "The 0.5% strength makes it a manageable step into retinol, and hyaluronic acid is added to keep skin hydrated and comfortable while it adjusts. "
     "The light texture absorbs easily under your night cream, and the formula is vegan and cruelty-free.",
     [keys(("0.5% retinol", "a vitamin A derivative that encourages renewal for smoother, more even-looking skin."),
           ("Hyaluronic acid", "helps keep skin hydrated, easing the dryness retinol can bring.")),
      how("Use in the evening on clean, dry skin.",
          "Apply 1–2 pumps (a few drops) to the face and massage in until absorbed.",
          "Follow with your moisturiser.",
          "Start with two or three nights a week and build up as your skin gets used to it; if you are new to retinol you can mix it into your moisturiser at first.",
          "Always wear SPF during the day – retinol makes skin more sensitive to sunlight.")],
     [("Brand", SP), ("Product Name", "Recharge Overnight 0.5% Retinol Serum"), ("Product Type", "Overnight retinol serum"),
      ("Volume", "25ml / 0.85 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Skin concerned with uneven tone, texture or dullness"),
      ("Key Ingredients", "0.5% retinol, hyaluronic acid"), ("Best For", "Evening use, building up gradually")],
     [("Works overnight", "a night-time serum that gets on with renewal while you sleep."),
      ("A sensible strength", "0.5% retinol suits people building a retinol habit gradually."),
      ("Hydration built in", "hyaluronic acid helps offset the dryness retinol can cause."),
      ("Vegan and cruelty-free", "a lightweight formula that layers easily under night cream.")],
     [("I've never used retinol – can I start with this?", "Yes, but go slowly: use it two or three evenings a week at first, or mix it with your moisturiser, and increase as your skin adjusts. Some redness or flaking can happen in the first weeks."),
      ("Can I use it with other retinol products?", "The brand advises against combining it with other retinol treatments, as that raises the risk of irritation."),
      ("Do I need sunscreen while using it?", "Yes. Retinol increases sensitivity to sunlight, so wear a broad-spectrum SPF every morning.")],
     "done",
     "EAN 5056183601966 = Superdrug marketplace (Recharge Overnight 0.5% Retinol Serum 25ml). 25ml = Superdrug + Beauty Bay. Overnight renewal/even tone = Beauty Bay + Superdrug. "
     "0.5% retinol + hyaluronic acid = Superdrug + Beauty Bay (INCI: retinyl palmitate as retinoid, sodium hyaluronate). Niacinamide (Superdrug only, not in Beauty Bay INCI) and rosehip oil/bakuchiol (Beauty Bay only) left out. "
     "Evening use, before moisturiser, SPF = Superdrug + Beauty Bay; 2-3 nights/week = Superdrug; dilute in moisturiser, don't combine with other retinol, redness/peeling = Beauty Bay. Vegan + cruelty-free = Beauty Bay. Supplier gender Unisex kept.")

# 4 ---------------------------------------------------------------- Refresher Face Mist 90ml
item("5056183602857", "Skin Proud Refresher Hydrating Face Mist 90ml", "Unisex", "15.99", 5,
     "Face Mist", "90", "ml", "face-toner", {},
     [SP, "Unisex", "Skincare", "Face Mist", "Rose Water", "Aloe Vera", "Refresher", "Hydrating", "Vegan"],
     ("Skin Proud Refresher Hydrating Face Mist 90ml – Rose Water & Aloe",
      "Shop Skin Proud Refresher Hydrating Face Mist 90ml with Japanese rose water, aloe vera and witch hazel to refresh skin any time. Free UK delivery over £40."),
     "A pineapple-scented pick-me-up mist with Japanese rose water and aloe vera to refresh and hydrate skin through the day.",
     "Skin Proud Refresher Hydrating Face Mist 90ml is a unisex facial spray made to give dull, dry-feeling skin a quick hit of hydration whenever it needs it. "
     "Japanese rose water and aloe vera leaf juice soothe and refresh, while witch hazel extract helps skin look refined. "
     "It has a light pineapple scent, and the fine spray works on bare skin before your routine or over make-up during the day. The formula is vegan and cruelty-free.",
     [keys(("Japanese rose water (Rosa rugosa)", "refreshing and gently hydrating."),
           ("Aloe vera leaf juice", "helps soothe and comfort the skin."),
           ("Witch hazel extract", "helps skin look refreshed and refined.")),
      how("Close your eyes and hold the bottle about 15–20cm from your face.",
          "Mist evenly over the face.",
          "Use after cleansing, before serum and moisturiser, or over make-up.",
          "Repeat through the day whenever skin needs a boost.")],
     [("Brand", SP), ("Product Name", "Refresher Hydrating Face Mist"), ("Product Type", "Hydrating facial mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, dull or dehydrated skin; suitable for most skin types"),
      ("Scent", "Light pineapple"), ("Best For", "On-the-go refreshing, at your desk or while travelling")],
     [("Instant refresh", "a quick spritz wakes up tired, dry-feeling skin in seconds."),
      ("Soothing botanicals", "rose water and aloe vera feel cooling and calming."),
      ("Works over make-up", "mist over your base for a fresher, dewier look."),
      ("Bag-friendly size", "90ml is easy to carry for top-ups through the day.")],
     [("Can I spray it over make-up?", "Yes. Close your eyes and mist lightly over make-up for a fresher, dewy finish."),
      ("Is it scented?", "Yes. It has a light pineapple fragrance, so if your skin reacts to fragrance, patch test before using it all over."),
      ("How often can I use it?", "As often as you like – it is made to be reapplied throughout the day whenever your skin feels dry or tired.")],
     "done",
     "EAN 5056183602857 = Superdrug marketplace (Refresher Hydrating Face Mist 90ml). 90ml = Superdrug + Beauty Bay + Watsons UAE. "
     "Rose water (Rosa rugosa), aloe vera, witch hazel = Beauty Bay + Watsons (identical INCI); hyaluronic acid/glycerin (Superdrug only, not in INCI) left out. ASOS title 'Hydrating Rose Facial Mist'. "
     "Pineapple scent = Beauty Bay + Watsons. Dull/dry skin, sensitive = Watsons; all skin types = Superdrug. How to use (eyes closed, repeat through day) = Beauty Bay + Watsons; 15-20cm, over make-up = Superdrug. "
     "Vegan + cruelty-free = Beauty Bay only. One Beauty Bay reviewer reported irritation (fragrance). Supplier gender Unisex kept.")

# 5 ---------------------------------------------------------------- Rise and Defend Face Wash 100ml
item("5056183607951", "Skin Proud Rise and Defend Face Wash 100ml", "Unisex", "16.99", 5,
     "Face Wash", "100", "ml", "face-cleanser", {"product-form": ["Gel"]},
     [SP, "Unisex", "Skincare", "Face Wash", "Cleanser", "Kombucha", "Niacinamide", "Rise and Defend", "Sulphate-Free"],
     ("Skin Proud Rise and Defend Face Wash 100ml – Kombucha Gel Cleanser",
      "Shop Skin Proud Rise and Defend Face Wash 100ml, a sulphate-free kombucha gel cleanser with niacinamide and hyaluronic acid for soft, fresh skin."),
     "A gel-to-water kombucha face wash with niacinamide and hyaluronic acid that cleans without leaving skin tight.",
     "Skin Proud Rise and Defend Face Wash 100ml is a unisex daily gel cleanser for morning and evening use. "
     "It turns from gel to water as you massage it in, lifting away dirt, excess oil and traces of make-up, then rinses clean. "
     "Fermented kombucha (black tea ferment) sits alongside niacinamide and hyaluronic acid, so skin is left soft, hydrated and refreshed rather than stripped. "
     "The formula is free from sulphates.",
     [keys(("Kombucha (black tea ferment)", "a fermented tea ingredient at the heart of the formula."),
           ("Niacinamide (vitamin B3)", "helps skin look brighter and more even."),
           ("Hyaluronic acid", "helps skin stay hydrated after cleansing.")),
      how("Wet your face with lukewarm water.",
          "Massage a small amount over the face and neck, avoiding the eye area.",
          "Rinse thoroughly and pat dry.",
          "Use morning and evening as the first step of your routine.")],
     [("Brand", SP), ("Product Name", "Rise and Defend Face Wash"), ("Product Type", "Gel-to-water face wash"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dull or uneven-looking skin"),
      ("Key Ingredients", "Kombucha, niacinamide, hyaluronic acid"), ("Best For", "Daily cleansing, morning and night")],
     [("Clean without tightness", "removes dirt and oil while hyaluronic acid keeps skin comfortable."),
      ("Gel-to-water texture", "a satisfying gel that melts as you massage and rinses away easily."),
      ("Sulphate-free", "a gentler way to start and end the day."),
      ("Travel-friendly", "a compact 100ml size that fits any wash bag.")],
     [("Does it remove make-up?", "It lifts away traces of make-up along with dirt and oil; for heavy or waterproof make-up, use a dedicated make-up remover first."),
      ("Is it suitable for morning and evening?", "Yes. It is designed as an everyday cleanser for both your morning and night routines."),
      ("Does it contain salicylic acid?", "Some retailers mention salicylic acid, but it is not in the published ingredient list – the formula is built around kombucha, niacinamide and hyaluronic acid.")],
     "done",
     "EAN 5056183607951 = Superdrug marketplace (Rise And Defend Face Wash 100ml). 100ml = Superdrug + Watsons UAE + Elryan. "
     "Kombucha = Watsons + Watsons SA/Elryan titles ('Kombucha Face Wash') + INCIDecoder INCI (Saccharomyces/Xylinum/Black Tea Ferment). Niacinamide + hyaluronic acid = Superdrug + Watsons + INCIDecoder INCI. "
     "Gel-to-water, removes dirt/oil/make-up = Watsons + INCIDecoder; morning and evening = Superdrug + Watsons. Sulphate-free = Watsons + INCIDecoder. "
     "Watsons UAE title mentions salicylic acid but INCI has none – not claimed (FAQ explains). Supplier gender Unisex kept.")

# 6 ---------------------------------------------------------------- Secure The Barrier Booster Serum 25ml
item("5056183611361", "Skin Proud Secure The Barrier Booster Serum 25ml", "Unisex", "16.99", 5,
     "Face Serum", "25", "ml", "face-serum", {"product-form": ["Liquid"]},
     [SP, "Unisex", "Skincare", "Face Serum", "Ceramides", "Niacinamide", "Secure The Barrier", "Barrier Repair", "Hyaluronic Acid"],
     ("Skin Proud Secure The Barrier Booster Serum 25ml – Ceramide Serum",
      "Shop Skin Proud Secure The Barrier Booster Serum 25ml, a light serum with ceramides, niacinamide and hyaluronic acid to support a stronger skin barrier."),
     "A fast-absorbing barrier serum with ceramides, niacinamide and hyaluronic acid for skin that feels dry, tight or stressed.",
     "Skin Proud Secure The Barrier Booster Serum 25ml is a unisex, lightweight serum designed to support the skin's moisture barrier and keep it hydrated. "
     "Ceramides help reduce moisture loss and make skin more resilient, hyaluronic acid adds long-lasting hydration, and niacinamide helps even the look of skin tone. "
     "The non-greasy texture sinks in quickly, so it fits under moisturiser morning and night, and the ingredient list is fragrance-free.",
     [keys(("Ceramide NP", "a skin-identical lipid that helps reinforce the moisture barrier."),
           ("Niacinamide (vitamin B3)", "helps brighten and even the look of skin tone."),
           ("Hyaluronic acid", "draws in water for lasting hydration."),
           ("Squalane", "a lightweight emollient that softens the skin.")),
      how("After cleansing (and toning), apply 2–3 drops to the face and neck.",
          "Pat or massage in until absorbed.",
          "Follow with moisturiser – the Secure The Barrier cream pairs with it.",
          "Use morning and evening; finish your morning routine with sunscreen.")],
     [("Brand", SP), ("Product Name", "Secure The Barrier Booster Serum"), ("Product Type", "Barrier-support serum"),
      ("Volume", "25ml / 0.85 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry, sensitive or compromised skin"),
      ("Key Ingredients", "Ceramides, niacinamide, hyaluronic acid"), ("Best For", "Twice-daily barrier care, especially in cold or dry weather")],
     [("Barrier first", "ceramides help skin hold on to moisture and feel more resilient."),
      ("Three hard-working actives", "ceramides, niacinamide and hyaluronic acid in one light serum."),
      ("Non-greasy finish", "absorbs fast, so it layers neatly under moisturiser and SPF."),
      ("Fragrance-free formula", "no parfum in the ingredient list.")],
     [("What does a barrier serum do?", "It helps the outer layer of skin hold on to moisture. Ceramides top up the skin's own lipids, so skin that feels tight, dry or easily irritated feels more comfortable."),
      ("Can I use it with retinol or exfoliating acids?", "Yes – barrier-support serums are often used to keep skin comfortable alongside stronger actives. Apply it after cleansing and before your moisturiser."),
      ("Is it suitable for oily skin?", "It is designed for all skin types and has a lightweight, non-greasy feel, so oily and combination skin can use it as well as dry skin.")],
     "done",
     "EAN 5056183611361 = Superdrug marketplace (Secure The Barrier Booster Serum 25ml). Ceramides, niacinamide, hyaluronic acid = Superdrug + Skincarisma INCI (Ceramide NP, Niacinamide, Sodium Hyaluronate). "
     "Squalane = INCI. Fragrance-free list = Skincarisma INCI (no parfum). Lightweight/non-greasy, all skin types esp. dry/sensitive, how to use = Superdrug. "
     "Only one retailer description found (brand site not checked) – INCI used as second source. FAQ on use with actives is general guidance. Supplier gender Unisex kept.")

# 7 ---------------------------------------------------------------- Secure The Barrier Eye Cream 15ml
item("5056183610760", "Skin Proud Secure The Barrier Boosting Eye Cream 15ml", "Women", "17.49", 5,
     "Eye Contour Cream", "15", "ml", "eye-cream", {"product-form": ["Cream"]},
     [SP, "Women", "Skincare", "Eye Cream", "Ceramides", "Hyaluronic Acid", "Secure The Barrier", "Hydrating", "Fragrance-Free"],
     ("Skin Proud Secure The Barrier Boosting Eye Cream 15ml – Women's",
      "Shop Skin Proud Secure The Barrier Boosting Eye Cream 15ml with ceramides and hyaluronic acid to hydrate dry, tired-looking under-eyes and fine lines."),
     "A lightweight ceramide eye cream that hydrates the delicate eye area and softens the look of dryness and tiredness.",
     "Skin Proud Secure The Barrier Boosting Eye Cream 15ml is a women's eye cream from the Secure The Barrier range, made to support the thin skin around the eyes. "
     "A blend of ceramides helps reinforce the skin barrier, while hyaluronic acid restores hydration for a smoother, plumper look to fine dehydration lines. "
     "Shea butter and squalane add comfort, caffeine features in the formula, and the light texture sits well under concealer. The ingredient list is fragrance-free.",
     [keys(("Ceramides (NP, AP, EOP)", "skin-identical lipids that support the protective barrier."),
           ("Hyaluronic acid", "hydrates for a plumper, smoother look."),
           ("Shea butter and squalane", "soften and comfort the delicate eye area.")),
      how("After cleansing and serum, take a small amount on your ring finger.",
          "Gently tap around the eye contour from the inner to the outer corner.",
          "Avoid direct contact with the eyes.",
          "Let it absorb before moisturiser or make-up; use morning and evening.")],
     [("Brand", SP), ("Product Name", "Secure The Barrier Boosting Eye Cream"), ("Product Type", "Barrier-support eye cream"),
      ("Volume", "15ml / 0.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including dry and sensitive"),
      ("Key Ingredients", "Ceramides, hyaluronic acid"), ("Best For", "Morning and evening eye care, under make-up")],
     [("Gentle on delicate skin", "a fragrance-free ingredient list for the thin, sensitive eye area."),
      ("Hydration that shows", "helps soften the look of dryness and fine dehydration lines."),
      ("Make-up friendly", "a light cream that absorbs before concealer."),
      ("Completes the range", "pairs with the Secure The Barrier serum and cream.")],
     [("Will it help with dark circles?", "It is designed mainly to hydrate and support the skin barrier around the eyes, which can make the area look fresher and less tired; it is not a targeted dark-circle treatment."),
      ("Can I wear it under concealer?", "Yes. Let it absorb for a minute and it creates a smooth, hydrated base for concealer."),
      ("Is it suitable for sensitive eyes?", "It is described as suitable for all skin types, including sensitive, and the ingredient list contains no fragrance. Keep it out of the eyes themselves.")],
     "done",
     "EAN 5056183610760 = Superdrug marketplace (Secure The Barrier Boosting Eye Cream 15ml, also a second listing mp-00533236); stockfile also lists 5056183610777. "
     "Ceramides + hyaluronic acid = Superdrug + Skinsort INCI (Ceramide NP/AP/EOP, Sodium Hyaluronate). Shea, squalane, caffeine = Skinsort INCI; fragrance-free = Skinsort (no parfum in INCI). "
     "Niacinamide (Superdrug only, not in INCI) left out. Dryness/tiredness/fine dehydration lines, all skin types incl. sensitive, how to use = Superdrug. Supplier gender Women kept.")

# 8 ---------------------------------------------------------------- Secure The Barrier Booster Cream 50ml
item("5056183611385", "Skin Proud Secure The Barrier Skin Barrier Booster Cream 50ml", "Unisex", "17.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", {"product-form": ["Cream"]},
     [SP, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Ceramides", "Niacinamide", "Secure The Barrier", "Barrier Repair"],
     ("Skin Proud Secure The Barrier Skin Barrier Booster Cream 50ml",
      "Shop Skin Proud Secure The Barrier Skin Barrier Booster Cream 50ml, a rich ceramide moisturiser with niacinamide and hyaluronic acid for dry skin."),
     "A rich, comforting ceramide moisturiser with niacinamide and hyaluronic acid to lock in moisture and soothe dry, stressed skin.",
     "Skin Proud Secure The Barrier Skin Barrier Booster Cream 50ml is a unisex face moisturiser that finishes the Secure The Barrier routine. "
     "It is richer than the booster serum, made to restore moisture balance and help guard against dryness and dehydration through the day. "
     "Ceramides strengthen the look of the barrier, hyaluronic acid boosts hydration, and niacinamide helps with the look of dullness and uneven tone, "
     "while shea butter, squalane and avocado oil add nourishing comfort. Skin is left softer, smoother and more resilient.",
     [keys(("Ceramide NP", "helps strengthen the barrier and hold in moisture."),
           ("Hyaluronic acid", "boosts hydration and plumpness."),
           ("Niacinamide (vitamin B3)", "helps reduce the look of dullness and uneven tone."),
           ("Shea butter, squalane and avocado oil", "nourishing emollients for a soft, cushioned feel.")),
      how("After cleansing and serum, smooth an even layer over the face and neck.",
          "Massage in until absorbed.",
          "Use morning and evening as the last skincare step.",
          "In the morning, follow with SPF.")],
     [("Brand", SP), ("Product Name", "Secure The Barrier Skin Barrier Booster Cream"), ("Product Type", "Rich barrier-support moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry and sensitive-feeling skin"),
      ("Key Ingredients", "Ceramides, hyaluronic acid, niacinamide"), ("Best For", "Daily moisturising, especially through autumn and winter")],
     [("Comfort for dry skin", "a rich cream that helps ease tightness and rough texture."),
      ("Barrier-boosting trio", "ceramides, hyaluronic acid and niacinamide in one moisturiser."),
      ("Day and night", "works as both a morning moisturiser under SPF and a nourishing night cream."),
      ("Pairs with the serum", "layer over the Secure The Barrier Booster Serum for extra support.")],
     [("Is it too rich for oily skin?", "It is a richer cream aimed especially at dry and sensitive-feeling skin. Oily skin may prefer a thin layer, or using it at night only."),
      ("Can I wear it under make-up?", "Yes. Let it absorb fully, apply SPF in the morning, and then your make-up."),
      ("What is the difference between this and the serum?", "The serum is a light, fast-absorbing first layer; this cream is the richer final step that seals in moisture. They are designed to be used together.")],
     "done",
     "EAN 5056183611385 = Superdrug marketplace (Secure The Barrier Skin Barrier Booster Cream 50ml). Skinsort/Skincarisma list it as 'Skin Barrier Support Cream'. "
     "Ceramides, hyaluronic acid, niacinamide = Superdrug + Skinsort INCI (Ceramide NP, Sodium Hyaluronate, Niacinamide). Shea, squalane, avocado oil = Skinsort INCI. "
     "Rich/hydrating, all skin types esp. dry/sensitive, how to use (AM/PM, last step, SPF) = Superdrug. Contains dimethicone (INCI). Supplier gender Unisex kept.")

# 9 ---------------------------------------------------------------- Serious Shade SPF50+ 40ml
item("5056183607845", "Skin Proud Serious Shade Lightweight Hydrating SPF50+ Skin Serum 40ml", "Unisex", "18.99", 5,
     "Face Serum", "40", "ml", "sunscreen", {"product-form": ["Liquid"]},
     [SP, "Unisex", "Skincare", "Sunscreen", "SPF 50+", "Serious Shade", "Face SPF", "No White Cast", "Vegan"],
     ("Skin Proud Serious Shade Hydrating SPF50+ Skin Serum 40ml – Face SPF",
      "Shop Skin Proud Serious Shade SPF50+ Skin Serum 40ml, a vegan, lightweight UVA/UVB face sunscreen with no white cast and a dewy, primer-like finish."),
     "A silky SPF50+ sun serum that hydrates, leaves no white cast and doubles as a dewy primer under make-up.",
     "Skin Proud Serious Shade Lightweight Hydrating SPF50+ Skin Serum 40ml is a unisex daily face sunscreen with broad-spectrum UVA and UVB protection in a serum texture. "
     "It glides on with a satiny, lightweight feel and soaks in quickly, leaving skin plump and dewy rather than chalky – there is no white cast. "
     "Glycerin, aloe leaf juice, vitamin E and ceramide NP add hydration and comfort, and it can be worn alone or as a primer that helps make-up sit smoothly. "
     "The formula is vegan and cruelty-free.",
     [keys(("SPF50+ UVA/UVB filters", "avobenzone, homosalate, octisalate and octocrylene for broad-spectrum protection."),
           ("Glycerin", "helps skin retain moisture."),
           ("Aloe leaf juice and vitamin E", "soothing and antioxidant support."),
           ("Ceramide NP", "a skin-identical lipid that supports the skin barrier.")),
      how("Apply generously and evenly as the last step of your skincare routine – about two finger lengths for the face.",
          "Apply at least 15–20 minutes before sun exposure.",
          "Reapply at least every 2 hours.",
          "Wear alone or apply before make-up as a glowy primer.")],
     [("Brand", SP), ("Product Name", "Serious Shade Lightweight Hydrating SPF50+ Skin Serum"), ("Product Type", "Face sunscreen serum"),
      ("Protection", "SPF50+, broad-spectrum UVA/UVB"), ("Volume", "40ml / 1.35 fl oz"), ("Gender", "Unisex"),
      ("Skin Type", "All skin types"), ("Finish", "Dewy, no white cast"), ("Best For", "Daily protection all year, under or without make-up")],
     [("High protection, light feel", "SPF50+ in a silky serum that never feels heavy."),
      ("No white cast", "a clear, dewy finish that suits every skin tone."),
      ("Make-up's best friend", "works as a primer so foundation sits smoothly without piling."),
      ("Vegan and cruelty-free", "an everyday SPF to feel good about.")],
     [("Is it a mineral or chemical sunscreen?", "It uses chemical (organic) UV filters – avobenzone, homosalate, octisalate and octocrylene – which is why it is clear and leaves no white cast."),
      ("Can I wear it under make-up?", "Yes. Apply it as the last step of skincare and it works as a hydrating, glowy primer before foundation."),
      ("Does it contain fragrance?", "Yes, parfum is listed in the ingredients, so patch test first if your skin is fragrance-sensitive.")],
     "done",
     "No EAN match found online. 40ml = Lyko + Elryan (+ CVS 1.35oz). SPF50+ broad-spectrum UVA/UVB, lightweight serum texture, dewy finish, no white cast, under make-up = Beauty Bay + Lyko (+ CEW award listing). "
     "Filters (avobenzone 3%, homosalate 15%, octisalate 5%, octocrylene 10%), glycerin, aloe, vitamin E, ceramide NP, parfum = Beauty Bay + INCIDecoder INCI. "
     "How to use: last step, generous, reapply every 2 h = Beauty Bay + Lyko; 15 min (BB) vs 20 min (Lyko) before sun – shown as 15–20. Two finger lengths = Beauty Bay. Vegan + cruelty-free = Beauty Bay. "
     "All skin types = Beauty Bay. Title follows Beauty Bay word order. Sunscreen category has no target-gender metafield (dropped). Supplier gender Unisex kept.")

# 10 --------------------------------------------------------------- Sleep Defence Overnight Mask 75ml
item("5056183604479", "Skin Proud Sleep Defence Calming Kombucha Overnight Mask 75ml", "Unisex", "17.49", 5,
     "Face Mask", "75", "ml", "face-mask", {},
     [SP, "Unisex", "Skincare", "Face Mask", "Overnight Mask", "Kombucha", "Niacinamide", "Sleep Defence", "Calming"],
     ("Skin Proud Sleep Defence Calming Kombucha Overnight Mask 75ml",
      "Shop Skin Proud Sleep Defence Calming Kombucha Overnight Mask 75ml with niacinamide and jojoba to soothe and hydrate stressed skin while you sleep."),
     "A calming kombucha sleeping mask with niacinamide and jojoba that soothes and hydrates stressed-out skin overnight.",
     "Skin Proud Sleep Defence Calming Kombucha Overnight Mask 75ml is a unisex leave-on night treatment for skin that looks tired, dull or stressed. "
     "Fermented kombucha helps maintain the skin's natural balance, niacinamide helps with the look of dullness, and jojoba seed oil and jojoba esters cushion the skin with moisture. "
     "Smoothed on as the last step before bed, it stays on overnight so skin wakes up calmer, softer and more hydrated.",
     [keys(("Kombucha (black tea ferment)", "helps maintain the skin's natural balance."),
           ("Niacinamide (vitamin B3)", "helps reduce the look of dullness and supports the skin barrier."),
           ("Jojoba seed oil and jojoba esters", "nourish and soften."),
           ("Glycerin and vitamin E", "hydrating and antioxidant support.")),
      how("Cleanse, then apply your usual serum.",
          "Massage a generous layer over the face and neck before bed, avoiding the eye area.",
          "Leave on overnight and rinse off in the morning.",
          "Use two or three times a week, or whenever skin needs extra comfort.")],
     [("Brand", SP), ("Product Name", "Sleep Defence Calming Kombucha Overnight Mask"), ("Product Type", "Leave-on overnight face mask"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry, dehydrated or stressed-looking skin"),
      ("Key Ingredients", "Kombucha, niacinamide, jojoba"), ("Best For", "Night-time recovery after long or stressful days")],
     [("Calm while you sleep", "a soothing overnight step for skin that feels frazzled."),
      ("Wake up hydrated", "jojoba and glycerin keep moisture in through the night."),
      ("No extra time needed", "just apply before bed – no waiting and rinsing in the evening."),
      ("A self-care treat", "a simple way to make a few evenings a week feel like a pamper night.")],
     [("Do I rinse it off before bed?", "No. It is a sleeping mask: leave it on overnight and rinse or cleanse it off in the morning."),
      ("How often should I use it?", "Two or three nights a week works well, or more often when your skin feels particularly dry or stressed."),
      ("Can I use it with my night serum?", "Yes. Apply your serum first, then the mask as the final step to seal everything in.")],
     "done",
     "EAN 5056183604479 = Superdrug marketplace (Sleep Defence Overnight Mask 75ml). 75ml = Superdrug + Beauty Bay + Elryan + The Range. "
     "Kombucha, calming/soothing/hydrating = Beauty Bay + Elryan title ('Calming Kombucha') + INCIDecoder name. Niacinamide = Superdrug + Beauty Bay INCI; jojoba, glycerin, vitamin E = Beauty Bay INCI. "
     "Hyaluronic acid/ceramides (Superdrug only, not in Beauty Bay INCI) left out. Leave on overnight = Beauty Bay + Superdrug; 2-3 times/week, rinse in morning, all skin types = Superdrug. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
