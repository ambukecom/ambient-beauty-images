import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e40"
MX = "Mixsoon"
SK = GPC["skin-care"]


def item(bc, title, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor=MX, type="Skincare", gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=SK, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)


def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))


# ---------------------------------------------------------------- 1 Hyaluronic Acid Toner Pad 80 pads
item("8809732914423", "Mixsoon Hyaluronic Acid Toner Pad 80 Pads", "24.49", 5, "Face Toner", "180", "ml", "face-toner", {},
     [MX, "Unisex", "Skincare", "Toner Pads", "Korean Skincare", "Hyaluronic Acid", "Hydrating", "Sensitive Skin"],
     ("Mixsoon Hyaluronic Acid Toner Pad 80 Pads 180ml – Hydrating Toner Pads",
      "Shop Mixsoon Hyaluronic Acid Toner Pad, 80 dual-sided pads in 180ml of hydrating essence with three forms of hyaluronic acid plus panthenol."),
     "Dual-sided toner pads soaked in a hyaluronic acid essence – a jelly side to mask, a gauze side to tone.",
     "Mixsoon Hyaluronic Acid Toner Pad is a unisex jar of 80 pre-soaked pads holding 180ml of hydrating essence, made for dry, dull and sensitive skin. "
     "Each pad has two faces: a moist, jelly-like side you can rest on thirsty areas as a quick mask, and a soft cotton gauze side for wiping and gently toning after cleansing. "
     "The essence combines hyaluronic acid, hydrolysed hyaluronic acid and sodium hyaluronate with panthenol, so skin is left feeling plumper and more comfortable rather than tight. "
     "It is a simple way to add a layer of moisture on busy mornings or to calm dry patches in the evening.",
     [keys(("Hyaluronic acid, hydrolysed hyaluronic acid and sodium hyaluronate", "three forms of hyaluronic acid that draw moisture into the skin."),
           ("Panthenol", "provitamin B5 that helps lock in moisture and support the skin's moisture barrier."),
           ("Tocopherol and sunflower seed oil", "nourishing extras that help skin feel soft.")),
      how("After cleansing, take one pad with clean fingers.",
          "Wipe the gauze side over the face, following the skin's texture, to tone.",
          "For extra moisture, turn to the jelly side and leave the pad on dry or uncomfortable areas for a few minutes.",
          "Pat in the remaining essence, then continue with serum and moisturiser.")],
     [("Brand", MX), ("Product Name", "Hyaluronic Acid Toner Pad"), ("Product Type", "Dual-sided hydrating toner pads"),
      ("Contents", "80 pads / 180ml"), ("Gender", "Unisex"), ("Skin Type", "Dry, dull and sensitive skin; suits all skin types"),
      ("Key Ingredients", "Hyaluronic acid (three forms), panthenol"), ("Best For", "Quick hydration and toning, morning and night")],
     [("Two pads in one", "a jelly side for a mini mask and a gauze side for toning, so one pad covers both jobs."),
      ("Moisture in layers", "three types of hyaluronic acid give a cushiony, hydrated feel."),
      ("Kind to sensitive skin", "a short, soothing formula with panthenol that has been skin-irritation tested."),
      ("Big 80-pad jar", "plenty for daily use, with every pad ready-soaked.")],
     [("Which side of the pad should I use first?", "Use the cotton gauze side to wipe and tone after cleansing. Flip to the jelly side when you want to leave the pad on dry areas as a short hydrating mask."),
      ("Do these pads exfoliate?", "They are mainly hydrating. The gauze side gives a gentle toning wipe, but there are no strong acids in the formula, so they are not a peel."),
      ("Can sensitive skin use them every day?", "They are listed as suitable for sensitive skin and skin-irritation tested. Avoid using them on broken or irritated skin, and stop if any irritation occurs.")],
     "done",
     "80 pads / 180ml = Mirai Skin (80ea/180ml) + Nahdi (180ml*80ea) (+ Moidaus 80ea). Dual-sided jelly side / cotton gauze side = Nahdi + Moidaus (+ Mirai 'dual-texture'). "
     "Three forms of HA + panthenol + tocopherol + sunflower seed oil = Nahdi INCI + Moidaus INCI (identical). Panthenol locks in moisture/barrier = Moidaus; HA hydration = all three. "
     "Sensitive skin = Nahdi + Moidaus (skin irritation tested = Moidaus); dry/dull = Moidaus + Mirai (dehydrated). Wipe after cleansing / use as mask on dry areas = Nahdi + Moidaus; pat in = Nahdi + Mirai. "
     "Mirai's 'exfoliates dead skin cells' claim not used (not supported by others). EAN 8809732914423 not shown on any page opened – identity by name/count/size. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Master Serum 60ml
item("8809732910890", "Mixsoon Master Serum 60ml", "30.49", 5, "Face Serum", "60", "ml", "face-serum", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Serum", "Korean Skincare", "Centella", "Bifida Ferment", "Barrier Care"],
     ("Mixsoon Master Serum 60ml – Soothing Barrier Serum with Centella",
      "Shop Mixsoon Master Serum 60ml, a soothing Korean serum with centella, bifida ferment, hyaluronic acid and panthenol to support the skin barrier."),
     "A short-ingredient-list serum that pairs centella and bifida ferment to calm, hydrate and reinforce the skin barrier.",
     "Mixsoon Master Serum 60ml is a unisex soothing serum built on the brand's pure-ingredient approach, with a formula of only a handful of ingredients. "
     "Centella asiatica extract and bifida ferment extract sit at its heart, joined by sodium hyaluronate, hydrolysed hyaluronic acid and panthenol to top up moisture. "
     "The light texture absorbs easily and leaves a protective, moisturised feel without drying skin out. "
     "It has been skin-irritation tested and is designed to suit sensitive skin, making it an easy everyday treatment step for skin that feels dry or stressed.",
     [keys(("Centella asiatica extract", "a calming plant extract and the base of the formula."),
           ("Bifida ferment extract", "a fermented ingredient that helps skin cope with everyday stress."),
           ("Sodium hyaluronate and hydrolysed hyaluronic acid", "hold moisture in the skin."),
           ("Panthenol", "provitamin B5 that moisturises and helps prevent irritation.")),
      how("After cleansing and toning, dispense 2–3 drops.",
          "Spread evenly over the face and neck.",
          "Pat gently until fully absorbed.",
          "Follow with your moisturiser; use morning and evening.")],
     [("Brand", MX), ("Product Name", "Master Serum"), ("Product Type", "Soothing, hydrating face serum"), ("Volume", "60ml / 2 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive and dehydrated skin"),
      ("Key Ingredients", "Centella asiatica, bifida ferment, hyaluronic acid, panthenol"), ("Best For", "Daily calming and barrier support")],
     [("Minimal formula", "only a few carefully chosen ingredients, so you know exactly what you are putting on your skin."),
      ("Barrier-first care", "bifida ferment, hyaluronic acid and centella work together on a stronger-feeling barrier."),
      ("Light and fast", "sinks in quickly and sits comfortably under moisturiser and SPF."),
      ("Generous 60ml", "a larger bottle for twice-daily use.")],
     [("Why is it called Master Serum?", "It is Mixsoon's all-rounder serum: one bottle that soothes, hydrates and supports the skin barrier with a short list of ingredients."),
      ("Can I use it with actives like retinol or vitamin C?", "Its formula is simple and soothing, so it layers easily into most routines. Apply it after toner and before heavier treatments or moisturiser, and introduce strong actives gradually."),
      ("Is it suitable for sensitive skin?", "It has completed skin-irritation testing and is described as suitable for sensitive skin. Do not apply it to broken skin, and stop if redness or itching appears.")],
     "done",
     "EAN/UPC 8809732910890 = iHerb (Master Serum 60ml, MIX-91089). 60ml = iHerb + Little Wonderland. Centella, bifida ferment, sodium hyaluronate, hydrolysed HA, panthenol = iHerb INCI + Little Wonderland INCI. "
     "Barrier-strengthening = iHerb + LW (protective moisture barrier); light texture absorbs easily = LW; panthenol moisturising/anti-irritation = LW (+ iHerb 'boosting moisture'). "
     "Sensitive skin + irritation tested = iHerb; all skin types = LW. 2–3 drops, pat in = LW; face and neck = iHerb. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 PDRN Collagen Cream 50ml
item("8809732915413", "Mixsoon PDRN Collagen Cream 50ml", "24.49", 5, "Face Cream", "50", "ml", "face-moisturizer",
     {"age-group": ["Adults"], "product-form": ["Gel"]},
     [MX, "Unisex", "Skincare", "Moisturiser", "Korean Skincare", "PDRN", "Collagen", "Firming"],
     ("Mixsoon PDRN Collagen Cream 50ml – Firming Hydrating Gel Cream",
      "Shop Mixsoon PDRN Collagen Cream 50ml, a light gel cream with rice PDRN, low-molecular collagen, peptides and niacinamide for firmer-feeling skin."),
     "A silky gel cream that wraps skin in rice-derived PDRN, collagen and peptides for a plumper, bouncier feel.",
     "Mixsoon PDRN Collagen Cream 50ml is a unisex hydrating gel cream for skin that is losing elasticity, showing fine lines or feeling dry. "
     "It is built on plant-based PDRN derived from rice, paired with low-molecular collagen and peptides – a trio the brand uses to help restore elasticity and strengthen the moisture barrier. "
     "Niacinamide helps brighten and even the look of skin tone, while the lightweight, non-sticky texture spreads into a soft moisture film. "
     "It is clinically tested for low irritation and suits dry and sensitive skin, morning and night.",
     [keys(("Plant-based PDRN (from rice)", "revitalises tired-looking skin and supports moisture retention."),
           ("Low-molecular collagen", "helps fill moisture gaps for a smoother, more elastic feel."),
           ("Peptides (incl. copper tripeptide-1)", "support firmness and skin renewal."),
           ("Niacinamide", "helps brighten and even skin tone.")),
      how("After cleansing, prepare the skin with toner (and serum if you use one).",
          "Take an appropriate amount and spread it evenly over the face.",
          "Use as the last step of your routine, morning and evening, or whenever skin needs extra moisture.")],
     [("Brand", MX), ("Product Name", "PDRN Collagen Cream"), ("Product Type", "Hydrating gel cream"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Dry and sensitive skin; skin losing elasticity"),
      ("Key Ingredients", "Rice PDRN, low-molecular collagen, peptides, niacinamide"), ("Best For", "Firming, hydrating final step, day and night")],
     [("Bouncy, not heavy", "a silky gel-cream texture that hydrates without sticky residue."),
      ("PDRN + collagen + peptides", "a firming-focused blend for skin that looks less springy."),
      ("Brightening touch", "niacinamide helps skin tone look more even."),
      ("Gentle on sensitive skin", "clinically tested for low irritation.")],
     [("What is PDRN?", "PDRN (shown as sodium DNA in the ingredients) is a skincare ingredient used to revitalise tired-looking skin. Mixsoon's version is plant-based, derived from rice."),
      ("Is this cream rich enough for dry skin?", "It is a lightweight gel cream rather than a thick balm, but it is designed for deep, long-lasting hydration and is recommended for dry and sensitive skin. Layer a little more on very dry areas."),
      ("Can I wear it under make-up?", "Yes. The texture is non-sticky and sets as a soft moisture film, so it works under SPF and make-up in the morning.")],
     "done",
     "EAN 8809732915413 = Superdrug mp-00333008 (PDRN Collagen Cream 50ml). 50ml = Superdrug + mixsoon.us. Rice PDRN, low-molecular collagen, peptides = Superdrug + mixsoon.us; niacinamide brightening = mixsoon.us (+ in Superdrug INCI). "
     "INCI identical on both pages. Gel cream, lightweight, non-sticky, moisture film = Superdrug + mixsoon.us. Elasticity/firmness + barrier = both. Clinically (low-irritation) tested = both. "
     "Sensitive skin = both; dry skin = mixsoon.us. How to use (after toner, last step, AM/PM) = mixsoon.us only. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 PDRN Collagen Eye Serum 20ml
item("8809732915390", "Mixsoon PDRN Collagen Eye Serum 20ml", "21.99", 5, "Eye Contour Serum", "20", "ml", "eye-cream", {"product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Eye Care", "Korean Skincare", "PDRN", "Collagen", "Fine Lines"],
     ("Mixsoon PDRN Collagen Eye Serum 20ml – Firming Hydrating Eye Treatment",
      "Shop Mixsoon PDRN Collagen Eye Serum 20ml, a creamy eye treatment with rice PDRN, collagen, peptides and hyaluronic acid for fine lines and dryness."),
     "A creamy, quick-absorbing eye serum that brings PDRN, collagen and peptides to the delicate under-eye area.",
     "Mixsoon PDRN Collagen Eye Serum 20ml is a unisex firming eye treatment aimed at fine lines, dryness and a tired-looking eye area. "
     "Plant-based PDRN from rice, low-molecular collagen and peptides are included to help improve elasticity and strengthen the skin barrier, while low-molecular hyaluronic acid adds long-lasting moisture and fermented rice filtrate helps the area look brighter. "
     "The creamy serum texture absorbs quickly without stickiness, so it sits comfortably under concealer without creasing. "
     "It is clinically tested and gentle enough for sensitive skin.",
     [keys(("Plant-based PDRN (from rice)", "helps strengthen the barrier and improve elasticity around the eyes."),
           ("Low-molecular collagen and peptides", "support a firmer, smoother-looking eye contour."),
           ("Low-molecular hyaluronic acid", "for long-lasting moisture."),
           ("Saccharomyces/rice ferment filtrate", "helps the eye area look brighter.")),
      how("Use as the final step of your routine, morning and evening.",
          "Take a small amount and dot it around the eye area.",
          "Tap gently with your ring finger until absorbed, avoiding the eyes themselves.")],
     [("Brand", MX), ("Product Name", "PDRN Collagen Eye Serum"), ("Product Type", "Firming eye serum"), ("Volume", "20ml / 0.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive skin"),
      ("Key Ingredients", "Rice PDRN, collagen, peptides, hyaluronic acid, rice ferment"), ("Best For", "Fine lines, dryness and tired eyes, day and night")],
     [("Made for the eye area", "a creamy serum designed for thin, delicate skin around the eyes."),
      ("Make-up friendly", "absorbs quickly and layers under concealer without creasing."),
      ("Firming focus", "PDRN, collagen and peptides target the look of fine lines and lost bounce."),
      ("Small but mighty", "a 20ml size that is easy to keep by the mirror or in a wash bag.")],
     [("Is it a serum or a cream?", "It is a serum with a creamy, lightweight texture – richer than a watery serum but lighter than a typical eye cream, and it absorbs quickly."),
      ("Will it crease under concealer?", "It is designed to absorb fast and layer well under make-up without creasing. Give it a minute to settle before applying concealer."),
      ("Can I use it if I have sensitive eyes?", "It is described as gentle enough for sensitive skin and is clinically tested. Apply around the orbital bone, keep it out of the eyes, and patch test first if you react easily.")],
     "done",
     "EAN 8809732915390 = Superdrug mp-00333000 (PDRN Collagen Eye Serum 20ml) + Dodoskin SKU 8809732915390. 20ml = Superdrug + Dodoskin + Lyko. Rice PDRN, collagen, peptides = Superdrug + Lyko + Dodoskin; "
     "low-molecular HA moisture + rice ferment brightening = Superdrug + Lyko. INCI Superdrug = Dodoskin. Creamy, lightweight, absorbs quickly, non-sticky = Superdrug + Lyko + Dodoskin. "
     "Fine lines/dryness/elasticity/barrier = Superdrug + Lyko + Dodoskin. No creasing under make-up + clinically tested + sensitive skin = Superdrug only. Last step, tap around eyes = Lyko + Dodoskin; AM/PM = Dodoskin. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 PDRN Collagen Gel Cleanser 100ml
item("8809732915383", "Mixsoon PDRN Collagen Gel Cleanser 100ml", "17.99", 3, "Face Wash", "100", "ml", "face-cleanser", {"product-form": ["Gel"]},
     [MX, "Unisex", "Skincare", "Cleanser", "Korean Skincare", "PDRN", "Collagen", "Gel Cleanser"],
     ("Mixsoon PDRN Collagen Gel Cleanser 100ml – Hydrating Korean Face Wash",
      "Shop Mixsoon PDRN Collagen Gel Cleanser 100ml, a bouncy gel face wash with rice PDRN, collagen, peptides and hyaluronic acid that cleans without stripping."),
     "A bouncy gel cleanser that clears away dirt and excess oil while PDRN, collagen and hyaluronic acid keep skin feeling hydrated.",
     "Mixsoon PDRN Collagen Gel Cleanser 100ml is a unisex daily face wash that turns from a lightweight gel into a soft lather with water. "
     "It removes impurities and excess sebum while helping skin keep its moisture balance, so the face feels clean and refreshed rather than tight. "
     "Rice-derived PDRN, collagen and peptides bring the PDRN Collagen line's barrier- and elasticity-supporting care into the cleansing step, fermented rice helps dull skin look brighter, and hyaluronic acid adds hydration. "
     "It is gentle enough for sensitive skin and suits all skin types.",
     [keys(("Plant-based PDRN (from rice), collagen and peptides", "help support the skin barrier and elasticity."),
           ("Hyaluronic acid (three forms)", "help skin stay hydrated after cleansing."),
           ("Rice extract and ferment", "help dull-looking skin look brighter.")),
      how("Wet your face and hands.",
          "Lather an appropriate amount with water.",
          "Massage gently over the face.",
          "Rinse thoroughly with lukewarm water. Use morning and evening.")],
     [("Brand", MX), ("Product Name", "PDRN Collagen Gel Cleanser"), ("Product Type", "Hydrating gel face wash"), ("Volume", "100ml / 3.4 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive skin"),
      ("Key Ingredients", "Rice PDRN, collagen, peptides, hyaluronic acid, rice ferment"), ("Best For", "Daily morning and evening cleansing")],
     [("Clean without the squeak", "lifts dirt and oil while keeping skin's moisture balance."),
      ("Bouncy gel texture", "a light gel that whips into a soft lather."),
      ("Skincare in a cleanser", "PDRN, collagen and peptides from the PDRN Collagen range."),
      ("Gentle daily wash", "made with sensitive skin in mind.")],
     [("Does it foam?", "Yes. It starts as a bouncy gel and lathers up when worked with water, then rinses away cleanly."),
      ("Will it remove make-up?", "It is a daily cleanser for dirt and excess oil. For long-wear or waterproof make-up, use an oil or balm cleanser first and follow with this gel."),
      ("Is it fragrance-free?", "No – fragrance is listed in the ingredients. If your skin is sensitive to fragrance, patch test before regular use.")],
     "done",
     "EAN 8809732915383 = Superdrug mp-00368072 (PDRN Collagen Gel Cleanser 100ml). 100ml = Superdrug + Lyko + Dodoskin. PDRN + collagen/peptides = Superdrug + Lyko + Dodoskin; rice ferment brightening = Lyko (+ Dodoskin 'rice ferment' hydration, rice extract in INCI); HA = Lyko + Dodoskin (INCI). "
     "Removes impurities/sebum without stripping, keeps moisture balance = Superdrug + Dodoskin (+ Lyko without irritation). Sensitive skin = Superdrug + Lyko; all skin types = Superdrug + Dodoskin. "
     "Bouncy/lightweight gel = Lyko + Superdrug. Lather, massage, rinse lukewarm = Lyko + Dodoskin. Fragrance in INCI = Dodoskin INCI only (FAQ states it). pH 5.5 (Superdrug only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 PDRN Collagen Serum 30ml
item("8809732915406", "Mixsoon PDRN Collagen Serum 30ml", "23.49", 5, "Face Serum", "30", "ml", "face-serum", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Serum", "Korean Skincare", "PDRN", "Collagen", "Elasticity"],
     ("Mixsoon PDRN Collagen Serum 30ml – Firming Hydrating Korean Serum",
      "Shop Mixsoon PDRN Collagen Serum 30ml, a light, fast-absorbing serum with rice PDRN, collagen, peptides and hyaluronic acid for plump, bouncy skin."),
     "A lightweight, fast-absorbing serum that layers rice PDRN, collagen and peptides for skin that looks plumper and more radiant.",
     "Mixsoon PDRN Collagen Serum 30ml is a unisex face serum designed to boost moisture and elasticity for a firm, dewy-looking complexion. "
     "Rice-derived PDRN works alongside collagen, peptides including copper tripeptide-1 and low-molecular-weight hyaluronic acid to deliver deep hydration, support the skin barrier and refine the look of skin texture. "
     "The texture is light and absorbs fast, so it slots in after toner without weighing down the layers that follow. "
     "It is aimed especially at dry, dull or sensitive skin that wants everyday firming and glow, and suits all skin types.",
     [keys(("Plant-based PDRN (from rice)", "the hero of the PDRN Collagen line, for elasticity and barrier support."),
           ("Collagen", "for a bouncier, more supple feel."),
           ("Peptides (incl. copper tripeptide-1)", "support firmer-looking skin."),
           ("Low-molecular-weight hyaluronic acid", "for deep hydration.")),
      how("After cleansing and toning, take an appropriate amount.",
          "Spread evenly over the face and pat gently until absorbed.",
          "Layer a second time on drier areas if needed, then follow with moisturiser.")],
     [("Brand", MX), ("Product Name", "PDRN Collagen Serum"), ("Product Type", "Firming, hydrating face serum"), ("Volume", "30ml / 1 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry, dull or sensitive skin"),
      ("Key Ingredients", "Rice PDRN, collagen, peptides, hyaluronic acid"), ("Best For", "Daily firming and radiance, morning and night")],
     [("Plump and bouncy", "targets moisture and elasticity for a dewy, glass-skin look."),
      ("Weightless layering", "light enough to sit under cream, SPF and make-up."),
      ("Texture-refining", "helps skin look smoother with regular use."),
      ("Pairs with the range", "works with the PDRN Collagen Cream and Eye Serum for a full routine.")],
     [("How is this different from the PDRN Collagen Cream?", "The serum is a lightweight, fast-absorbing treatment step used after toner; the cream is a gel-cream moisturiser used last to seal in hydration. Many people use both."),
      ("Can I use it twice a day?", "Yes. It is gentle and non-irritating, so it can be used morning and evening after toner."),
      ("Where does the PDRN come from?", "Mixsoon uses a plant-based PDRN derived from rice.")],
     "done",
     "EAN 8809732915406 = Dodoskin SKU 8809732915406 (PDRN Collagen Serum 30ml). 30ml = Lyko + Dodoskin. Rice PDRN, collagen, peptides, HA = Lyko + Dodoskin (INCI incl. sodium DNA, collagen extract, copper tripeptide-1, hydrolysed HA). "
     "Moisture/elasticity, deep hydration, barrier, texture = Lyko + Dodoskin. Lightweight, fast-absorbing = Lyko + Dodoskin. Dry/dull/sensitive = Lyko; all skin types = Dodoskin. After toner = Lyko + Dodoskin; pat, layer = Dodoskin. "
     "Rice-derived PDRN = Lyko (+ Superdrug/mixsoon.us for the range). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 PDRN Collagen Tinted Moisturiser 50ml 10 Ease
item("8809732916311", "Mixsoon PDRN Collagen Tinted Moisturiser 50ml – 10 Ease", "27.49", 5, "Tinted Moisturiser", "50", "ml", "face-moisturizer",
     {"age-group": ["Adults"]},
     [MX, "Unisex", "Skincare", "Tinted Moisturiser", "Korean Skincare", "PDRN", "Collagen", "Dewy Finish", "10 Ease"],
     ("Mixsoon PDRN Collagen Tinted Moisturiser 50ml 10 Ease – Dewy Skin Tint",
      "Shop Mixsoon PDRN Collagen Tinted Moisturiser 50ml in 10 Ease, a buildable dewy skin tint with a 74% skincare base of PDRN, collagen and peptides."),
     "A lightweight skin tint with a 74% skincare base that evens tone with sheer, buildable colour and a dewy glow.",
     "Mixsoon PDRN Collagen Tinted Moisturiser 50ml in shade 10 Ease is a unisex hybrid of moisturiser and base, made with a formula the brand describes as 74% skincare ingredients. "
     "It blends into skin like a light lotion, giving natural, buildable coverage that softens the look of pores and uneven texture and finishes with a fresh, dewy glow. "
     "Rice PDRN, collagen, peptides and hyaluronic acid bring the PDRN Collagen line's hydrating, elasticity-focused care into your make-up step, and the colour is designed to stay true through the day without turning orange. "
     "It contains no SPF, so apply it over your sunscreen in the morning.",
     [keys(("Rice PDRN (sodium DNA)", "the signature ingredient of the PDRN Collagen range."),
           ("Collagen", "for a smoother, more supple-feeling base."),
           ("Peptides", "support firm, plump-looking skin."),
           ("Hyaluronic acid", "keeps skin hydrated under the tint.")),
      how("Finish your skincare routine, including sunscreen.",
          "Dispense a small amount onto your fingertips or a brush.",
          "Blend outwards from the centre of the face.",
          "Layer where you want more coverage, and cleanse thoroughly before bed.")],
     [("Brand", MX), ("Product Name", "PDRN Collagen Tinted Moisturiser"), ("Shade", "10 Ease"), ("Product Type", "Tinted moisturiser / skin tint"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Finish & Coverage", "Dewy; sheer to light, buildable"),
      ("Key Ingredients", "Rice PDRN, collagen, peptides, hyaluronic acid"), ("Best For", "Everyday no-make-up make-up, all year round")],
     [("Skincare first", "a 74% skincare base means it feels like moisturiser, not foundation."),
      ("Buildable glow", "one layer evens tone; a second adds more coverage and luminosity."),
      ("True colour", "designed to resist oxidising, so the shade stays as applied."),
      ("Fingertip-easy", "melts in with fingers – no sponge needed.")],
     [("Does it contain SPF?", "No. Apply your sunscreen first and wear the tint over it."),
      ("How much coverage does it give?", "It gives sheer, natural coverage that can be built up to light-to-medium by layering, with a dewy rather than matte finish."),
      ("How do I choose my shade?", "This listing is shade 10 Ease, one of ten shades in the range. Shade depth and undertone are not published in detail, so compare swatch photos before buying if you are unsure.")],
     "done",
     "Shade #10 = 'Ease' per Sleekshop (shade list #10 Ease/#17 Bare/#21 Soft/#23 Aura) + Lola's Secret Beauty Blog (10 shades #10 Ease to #60 Trace). 50ml = StyleKorean + Stylevana title. "
     "74% skincare base = StyleKorean + blog + Sleekshop. Lotion-like, buildable natural coverage, dewy finish, blurs pores/texture = StyleKorean + Sleekshop. 24h colour without oxidising/turning orange = StyleKorean + Sleekshop. "
     "PDRN, collagen, peptides, HA = StyleKorean + blog. No SPF, apply after sunscreen = StyleKorean (steps) + blog. Fingertips = StyleKorean + Sleekshop. "
     "Niacinamide/adenosine (StyleKorean only) left out; Sleekshop INCI looks unreliable (generic) and was not used. Depth/undertone of shade 10 not published – not described. "
     "EAN 8809732916311 not found on any page (Sleekshop shows one unlabelled UPC 8809732916212) – identity by name/size/shade only; supplier name 'Tinted Moisturizer 50ml - 10'. UK spelling 'Moisturiser' in title. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Premium Centella Asiatica Cream 50ml
item("8809732912504", "Mixsoon Premium Centella Asiatica Cream 50ml", "39.99", 5, "Face Cream", "50", "ml", "face-moisturizer",
     {"age-group": ["Adults"], "product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Moisturiser", "Korean Skincare", "Centella", "Peptides", "Sensitive Skin"],
     ("Mixsoon Premium Centella Asiatica Cream 50ml – Cica Barrier Cream",
      "Shop Mixsoon Premium Centella Asiatica Cream 50ml, a rich cica cream with squalane, macadamia oil, shea, ceramide NP and peptides for sensitive skin."),
     "A rich, comforting cica cream that layers centella with squalane, shea butter and a triple peptide complex.",
     "Mixsoon Premium Centella Asiatica Cream 50ml is a unisex barrier cream made for sensitive, easily irritated skin. "
     "Centella asiatica extract, with its active compounds asiaticoside, madecassoside, asiatic acid and madecassic acid, calms the look of redness, while squalane, macadamia seed oil, shea butter and ceramide NP deliver deep, lasting moisture. "
     "A triple peptide complex (tetrapeptide-4, acetyl hexapeptide-8 and copper tripeptide-1) helps skin feel plump and resilient, with niacinamide and bakuchiol supporting a brighter, firmer look. "
     "The creamy texture melts in and absorbs fully without heaviness, making it a nourishing final step or a soft base before sunscreen.",
     [keys(("Centella asiatica extract and its four actives", "soothe irritated skin and help strengthen the moisture barrier."),
           ("Squalane and macadamia seed oil", "light, skin-like oils that nourish and help prevent moisture loss."),
           ("Shea butter and ceramide NP", "for rich, long-lasting hydration."),
           ("Triple peptide complex", "helps lock in moisture for plump, firm-feeling skin."),
           ("Niacinamide and bakuchiol", "help brighten tone and support firmness.")),
      how("After cleansing and toning, take an appropriate amount.",
          "Smooth it over the whole face.",
          "Massage and tap gently until fully absorbed.",
          "Use as the last step of your routine, or before sunscreen in the morning.")],
     [("Brand", MX), ("Product Name", "Premium Centella Asiatica Cream"), ("Product Type", "Soothing barrier face cream"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Sensitive and easily irritated skin; also dry, normal and combination"),
      ("Key Ingredients", "Centella asiatica, squalane, macadamia oil, shea butter, ceramide NP, peptides"), ("Best For", "Calming and nourishing, especially in cold weather")],
     [("Comfort for reactive skin", "a cica-rich cream created for skin that turns red or warm easily."),
      ("Rich but absorbent", "creamy and nourishing, yet it sinks in without a heavy film."),
      ("Barrier and bounce", "ceramide, oils and peptides together for soft, resilient skin."),
      ("Routine partner", "pairs with the Premium Centella Asiatica Serum for a full centella routine.")],
     [("What makes it 'Premium'?", "Beyond centella extract it adds the plant's four active compounds plus squalane, macadamia oil, shea butter, ceramide NP and a triple peptide complex, for richer soothing and nourishing care."),
      ("Is it too rich for combination skin?", "It is a creamy, nourishing formula, but it absorbs fully without heaviness and is listed for combination as well as dry skin. Use a thinner layer on oilier zones."),
      ("Can I use it with the Premium Centella Asiatica Serum?", "Yes. Apply the serum after toner, then seal it in with the cream as your final step.")],
     "done",
     "Premium Centella Asiatica Cream 50ml = mixsoon.us + StyleKorean (code MIXS18-CC). Centella extract soothing/barrier = both; asiaticoside/madecassoside/asiatic/madecassic acid = mixsoon.us. "
     "Squalane, macadamia seed oil, shea butter, triple peptide complex = mixsoon.us + StyleKorean; peptide names (tetrapeptide-4, acetyl hexapeptide-8, copper tripeptide-1) = mixsoon.us; ceramide NP, niacinamide, bakuchiol = StyleKorean + mixsoon.us INCI. "
     "Sensitive skin = both; dry/normal/combination = StyleKorean. Absorbs without heaviness = StyleKorean (+ mixsoon.us 'melts seamlessly'); rich & creamy = StyleKorean. After toning, whole face, massage/tap, last step or before sunscreen = StyleKorean + mixsoon.us. "
     "Vegan/fragrance-free/alcohol-free (mixsoon.us only) left out. EAN 8809732912504 not shown on pages opened – identity by name/size. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Premium Centella Asiatica Serum 50ml
item("8809732912580", "Mixsoon Premium Centella Asiatica Serum 50ml", "41.99", 5, "Face Toner", "50", "ml", "face-serum", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Serum", "Korean Skincare", "Centella", "Soothing", "Sensitive Skin"],
     ("Mixsoon Premium Centella Asiatica Serum 50ml – Soothing Cica Serum",
      "Shop Mixsoon Premium Centella Asiatica Serum 50ml, a watery cica serum with centella actives, niacinamide, panthenol and peptides to calm redness."),
     "A watery, fast-absorbing serum packed with concentrated centella and its four active compounds to calm redness.",
     "Mixsoon Premium Centella Asiatica Serum 50ml is a unisex soothing serum for sensitive, irritated and dehydrated skin. "
     "Its formula is led by a high concentration of centella asiatica extract, backed up by the plant's actives madecassoside, asiaticoside, asiatic acid and madecassic acid to help calm the look of redness and support the skin barrier. "
     "Hydrolysed hyaluronic acid and panthenol add soothing moisture, niacinamide helps even tone and peptides with adenosine bring an anti-ageing touch. "
     "The lightweight, watery texture absorbs quickly with no sticky after-feel, so it layers easily between toner and cream.",
     [keys(("Centella asiatica extract (high concentration)", "the calming base of the formula."),
           ("Madecassoside, asiaticoside, asiatic acid, madecassic acid", "centella's active compounds, to calm redness and support repair."),
           ("Hydrolysed hyaluronic acid and panthenol", "for soothing, lasting hydration."),
           ("Niacinamide", "helps brighten and even skin tone."),
           ("Tetrapeptide-4 and acetyl hexapeptide-8", "peptides for firmer, smoother-looking skin.")),
      how("Use morning and evening after cleansing, toner and essence.",
          "Dispense a few drops into your palm.",
          "Press and pat gently over the face and neck until absorbed.",
          "Follow with your moisturiser.")],
     [("Brand", MX), ("Product Name", "Premium Centella Asiatica Serum"), ("Product Type", "Soothing cica serum"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for sensitive and dehydrated skin"),
      ("Key Ingredients", "Centella asiatica and its actives, hyaluronic acid, panthenol, niacinamide, peptides"), ("Best For", "Calming redness and irritation, morning and night")],
     [("Concentrated cica", "centella extract plus its four key actives in one serum."),
      ("Watery and weightless", "absorbs fast with no sticky after-feel."),
      ("Calm and even", "soothing care with niacinamide for a more even-looking tone."),
      ("Layer-friendly", "sits neatly between toner and cream in any routine.")],
     [("Is it a serum or a toner?", "It is a serum. Its texture is watery, but it is used after toner and essence and before cream as a concentrated treatment step."),
      ("Does it help with redness?", "It is formulated to calm the look of redness and irritation with a high concentration of centella and its active compounds."),
      ("How is it different from the Soondy Centella Essence?", "The Soondy Essence is a minimal, centella-only formula. The Premium Serum adds centella's isolated actives, hyaluronic acid, panthenol, niacinamide and peptides for broader soothing and anti-ageing care.")],
     "done",
     "EAN 8809732912580 = Dodoskin SKU 8809732912580 (Premium Centella Asiatica Serum 50ml). 50ml = Dodoskin + StyleKorean (MIXS18-CS). High-concentration centella = Dodoskin (92,356ppm INCI + caption) + StyleKorean ('concentrated'). "
     "Madecassic acid/madecassoside/asiaticoside/asiatic acid, hydrolysed HA, panthenol, niacinamide, tetrapeptide-4, acetyl hexapeptide-8, adenosine = Dodoskin INCI + StyleKorean. Redness/soothing/barrier = both. "
     "Lightweight, fast-absorbing/no sticky = both. Sensitive skin = both; dehydrated = Dodoskin. AM/PM after toner, pat in, before cream = both. "
     "Supplier form 'Face Toner' kept in sheet; listed as a serum (face-serum taxonomy). Scar claim (Dodoskin only) left out. StyleKorean copy labelled AI-generated – used only where Dodoskin agrees. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Soondy Centella Asiatica Essence 100ml
item("8809732910289", "Mixsoon Soondy Centella Asiatica Essence 100ml", "27.49", 5, "Face Toner", "100", "ml", "face-serum", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Essence", "Korean Skincare", "Centella", "Soothing", "Acne-Prone Skin"],
     ("Mixsoon Soondy Centella Asiatica Essence 100ml – Calming Cica Essence",
      "Shop Mixsoon Soondy Centella Asiatica Essence 100ml, a minimal cica essence built on centella asiatica extract to soothe redness and blemish-prone skin."),
     "A pared-back essence built almost entirely on centella asiatica extract to soothe red, reactive and blemish-prone skin.",
     "Mixsoon Soondy Centella Asiatica Essence 100ml is a unisex calming essence that keeps its formula to the essentials: water, butylene glycol and centella asiatica extract, which Mixsoon describes as 100% centella extract. "
     "Centella is valued for its antioxidant and soothing character, and here it is used to help reduce the look of redness, calm skin inflamed by breakouts and comfort rashes. "
     "It is aimed at acne-prone skin, uneven-looking tone and skin whose barrier feels compromised. "
     "Pat it in after toning, or soak cotton pads and use them as a calming compress on problem areas.",
     [keys(("Centella asiatica extract", "the single active ingredient, used for its soothing, antioxidant and anti-inflammatory character."),
           ("Minimal formula", "just water, butylene glycol and centella, with nothing extra for reactive skin to cope with.")),
      how("After cleansing and toning, apply an appropriate amount to the face and neck.",
          "Pat gently to help it absorb.",
          "For extra calming, soak cotton pads and leave them on concerned areas for about 10 minutes.",
          "Use morning and evening before serums and creams. Patch test before first use.")],
     [("Brand", MX), ("Product Name", "Soondy Centella Asiatica Essence"), ("Product Type", "Calming centella essence"), ("Volume", "100ml / 3.4 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Acne-prone, uneven-toned and barrier-compromised skin"),
      ("Key Ingredients", "Centella asiatica extract"), ("Best For", "Calming redness and post-breakout skin, morning and night")],
     [("Three-ingredient simplicity", "a short, transparent formula that is easy to slot into any routine."),
      ("Redness relief", "centella helps take the heat out of flushed, irritated-looking skin."),
      ("Doubles as a compress", "soak a cotton pad and leave it on breakouts or rashes for ten minutes."),
      ("Generous 100ml", "a full-size bottle for twice-daily use or cotton-pad compresses.")],
     [("What is in the formula?", "Just three ingredients: water, butylene glycol and centella asiatica extract. Mixsoon describes it as 100% centella asiatica extract, with no other actives."),
      ("Can I use it on active breakouts?", "Yes, it is designed to calm skin that is inflamed from acne. Pat it on gently, or use a soaked cotton pad as a 10-minute compress. It soothes but is not an acne treatment."),
      ("Is it an essence or a toner?", "It is an essence: use it after toner and before serums and creams to calm and prepare the skin.")],
     "needs-review",
     "NEEDS REVIEW: the three-ingredient INCI (water, butylene glycol, centella asiatica extract) used in the opening, Key Ingredients, a bullet and FAQ 1 comes from Beauty Bay only (Superdrug gives no INCI) – please check the pack. EAN 8809732910289 = Superdrug mp-00035534 (Soondy Centella Asiatica Essence 100ml). 100ml = Superdrug + Beauty Bay. '100% centella extract' = Superdrug + Beauty Bay; INCI water/butylene glycol/centella = Beauty Bay only. "
     "Antioxidant/anti-inflammatory, redness, acne inflammation, rashes = Superdrug + Beauty Bay. Acne-prone/uneven tone/compromised barrier = both. Face and neck, settle/pat in = both; cotton pad 10 min + AM/PM after toner + patch test = Superdrug. "
     "Vegan + cruelty-free (Beauty Bay only) left out. 27% irritation claim (both) left out. Supplier form 'Face Toner' kept in sheet; listed as an essence (face-serum taxonomy). Supplier gender Unisex kept.")

for p in P:
    print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
