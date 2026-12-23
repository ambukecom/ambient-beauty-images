import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c31"

# runtime additions (looked up 23/12/2026 via metaobjects(type:"shopify--product-form"))
MO["product-form"]["Foam"] = "186960413012"
MO["product-form"]["Lotion"] = "652383027540"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SH, RI = "Shiseido", "Rituals"
SK = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Rituals Karma Sun Face Cream SPF30 50ml
item("Skincare", "8719134152593", "Rituals The Ritual of Karma Sun Protection Face Cream SPF30 50ml", RI, "Unisex", "20.99", 3,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [RI, "Unisex", "Skincare", "Sun Cream", "SPF30", "The Ritual of Karma", "Face Sunscreen", "Water Resistant", "Hydrating"],
     ("Rituals The Ritual of Karma Sun Protection Face Cream SPF30 50ml",
      "Shop Rituals The Ritual of Karma Sun Protection Face Cream SPF30 50ml, a water-resistant face sunscreen with white tea and lotus. Free UK delivery over £40"),
     "A lightweight, water-resistant SPF30 face cream that hydrates thirsty skin and sinks in without a white cast, scented with white tea and lotus.",
     "Rituals The Ritual of Karma Sun Protection Face Cream SPF30 50ml is a unisex daily face sunscreen offering broad-spectrum UVA and UVB protection. "
     "Its moisturising, non-sticky texture absorbs quickly and dries to a mostly matte finish, without pilling or leaving a white cast. "
     "A Hydra-Boost Complex of aloe vera, squalane and algae helps soothe dehydrated skin, while an antioxidant blend of white tea, lotus flower and vitamin E sits alongside red and micro-algae extracts. "
     "It carries the fresh, summery white tea and lotus scent of The Ritual of Karma collection.",
     [keys(("Hydra-Boost Complex", "aloe vera, squalane and algae to hydrate and comfort thirsty skin."),
           ("White tea, lotus flower and vitamin E", "an antioxidant blend that gives the range its signature character."),
           ("Red and micro-algae", "marine extracts that the brand says help boost the SPF naturally.")),
      how("Apply generously to the face about 30 minutes before going outdoors.",
          "Reapply regularly, especially after sweating, swimming or towel-drying.",
          "Use every day, including on cloudy days.")],
     [("Brand", RI), ("Product Name", "The Ritual of Karma Sun Protection Face Cream SPF30"), ("Product Type", "Face sun cream, broad-spectrum SPF30"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Finish", "Mostly matte, no white cast"),
      ("Key Ingredients", "Aloe vera, squalane, algae, white tea, lotus flower, vitamin E"), ("Best For", "Daily UV protection, holidays and outdoor days")],
     [("No white cast", "blends in clear and dries mostly matte, so it sits comfortably under make-up or on its own."),
      ("Holiday-proof", "water resistant, so it keeps up with swimming and warm-weather days when reapplied as directed."),
      ("Hydration built in", "aloe, squalane and algae keep skin moisturised while it is protected."),
      ("The Karma scent", "the light white tea and lotus fragrance makes sun care feel like a treat.")],
     [("Is it water resistant?", "Yes. It is water resistant, but you should still reapply after swimming, sweating or towel-drying."),
      ("Can I wear make-up over it?", "Yes. It absorbs quickly, does not pill and leaves a mostly matte finish, so it makes a smooth base for make-up."),
      ("Is it fragranced?", "Yes. It contains fragrance with the white tea and lotus scent of The Ritual of Karma, so patch test first if your skin is sensitive to perfume.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8719134152593 not found on any retailer page (search returned no product match) and Rituals no longer uses the word 'Invisible' – please check the pack is the SPF30 Sun Protection Face Cream 50ml (Rituals codes 1115259 current / 1103948 older). "
     "50ml SPF30, UVA/UVB broad spectrum, water resistant, rapidly absorbed, no white cast/no pilling, mostly matte, Hydra-Boost Complex (aloe, squalane, algae), white tea + lotus + vitamin E antioxidants, red and micro-algae boost SPF = rituals.com en-nl + Sephora UK. "
     "White tea & lotus scent = rituals.com + Lookfantastic product title; Sephora INCI lists parfum. How to use = rituals.com + Sephora. Vegan only on Sephora badge – left out. Skin type not stated by either – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Complete Cleansing Microfoam 180ml
item("Skincare", "0729238155947", "Shiseido Complete Cleansing Microfoam 180ml", SH, "Women", "20.49", 5,
     "Cleansing Mousse", "180", "ml", "face-cleanser", SK, {"product-form": ["Foam"]},
     [SH, "Women", "Skincare", "Cleanser", "Cleansing Foam", "Make-up Remover", "All Skin Types", "Hydrating"],
     ("Shiseido Complete Cleansing Microfoam 180ml – Foam Cleanser",
      "Shop Shiseido Complete Cleansing Microfoam 180ml, a dense pump foam that lifts make-up and impurities without friction. Free UK delivery over £40."),
     "A dense, ultra-fine pump foam that lifts away make-up, dirt and pollutants without friction, leaving skin smooth and hydrated.",
     "Shiseido Complete Cleansing Microfoam 180ml is a women's foaming cleanser for all skin types that dispenses as a rich, ready-made microfoam. "
     "The foam holds its shape as you massage, so it can lift long-wear make-up, impurities and pollutants while skin keeps its natural moisture. "
     "Kirishima mineral spring water and rice germ oil help the skin feel soft afterwards, while Shiseido's InternalPowerResist technology with ImuCalm Compound and witch hazel extract supports the skin barrier. "
     "It is designed for use morning and evening as the first step of a routine.",
     [keys(("InternalPowerResist technology with ImuCalm Compound", "Shiseido's barrier-supporting complex."),
           ("Hamamelis (witch hazel) extract", "for antioxidant protection."),
           ("Rice germ oil and Kirishima mineral spring water", "help leave skin soft and comfortable after rinsing.")),
      how("Pump 2–3 times into your palm.",
          "Gently massage the foam over the face, avoiding the eyes.",
          "Rinse thoroughly and follow with your softener or toner. Use morning and evening.")],
     [("Brand", SH), ("Product Name", "Complete Cleansing Microfoam"), ("Product Type", "Pump foam cleanser and make-up remover"),
      ("Volume", "180ml / 6 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "ImuCalm Compound, witch hazel, rice germ oil, Kirishima mineral spring water"), ("Best For", "Morning and evening cleansing and make-up removal")],
     [("Foam straight from the pump", "no lathering needed – the microfoam is ready to use instantly."),
      ("Gentle on the skin", "the dense foam cushions the face, so it cleans without rubbing or friction."),
      ("Takes off make-up too", "removes long-lasting make-up as well as everyday dirt and pollution."),
      ("Soft, not tight", "skin is left smooth and hydrated rather than stripped.")],
     [("Does it remove waterproof or long-wear make-up?", "It is designed to remove long-lasting make-up along with impurities. Avoid the eye area and use a dedicated eye make-up remover there."),
      ("Do I need to add water to make it foam?", "No. It comes out of the pump as a dense, ready-made foam – just massage it over the face and rinse."),
      ("Is it suitable for dry skin?", "Yes. It is made for all skin types and is designed to cleanse while leaving skin smooth and hydrated.")],
     "done",
     "EAN 0729238155947 not shown on retailer pages; Shiseido US item 0768614155942 (Superdrug EAN) has the same item code 15594 – Shiseido uses 0729238/0768614/0730852 prefixes for one product. Shiseido UK current item 729238233485 (newer pack). "
     "180ml, removes make-up incl. long-lasting, ultra-fine dense foam without friction, InternalPowerResist + ImuCalm + hamamelis, all skin types, pump 2–3 times AM/PM = shiseido.co.uk + John Lewis; rice germ oil + Kirishima water = Escentual INCI/description; "
     "Escentual also all skin types + pump 2–3 times. Vegan claim only on John Lewis – left out. Supplier gender Women kept (brand markets it unisex).")

# ---------------------------------------------------------------- 3 Deep Cleansing Foam 125ml
item("Skincare", "0729238145283", "Shiseido Deep Cleansing Foam 125ml", SH, "Women", "19.49", 5,
     "Cleansing Mousse", "125", "ml", "face-cleanser", SK, {"product-form": ["Foam"]},
     [SH, "Women", "Skincare", "Cleanser", "Foaming Cleanser", "Oily Skin", "Pore Cleansing", "Combination Skin"],
     ("Shiseido Deep Cleansing Foam 125ml – Oily & Combination Skin",
      "Shop Shiseido Deep Cleansing Foam 125ml, a purifying foam for oily and combination skin that absorbs excess oil and clears pores. Free UK delivery over £40"),
     "A purifying, oil-absorbing cleansing foam that clears pores and smooths roughness for a fresh, balanced complexion.",
     "Shiseido Deep Cleansing Foam 125ml is a women's foaming cleanser made for oily, combination and blemish-prone skin. "
     "Worked into a lather with water, it absorbs excess sebum and lifts away pore-clogging impurities and pollutants, while fine cleansing granules polish away roughness. "
     "Kirishima mineral spring water and rice germ oil help keep the skin feeling moisturised and balanced rather than tight, ready for the rest of your routine. "
     "It is part of Shiseido's essential cleansing range and is dermatologist tested.",
     [keys(("Sebum-absorbing powder and cleansing granules", "help tone pores and smooth rough texture."),
           ("Kirishima mineral spring water", "Japanese mineral water that supplements the skin's minerals."),
           ("Rice germ oil", "helps keep skin moisturised after cleansing.")),
      how("Wet your face with cool or lukewarm water.",
          "Lather a pearl-sized amount in your palms with a little water.",
          "Massage over the face in gentle circles, avoiding the eyes, then rinse thoroughly. Use morning and evening.")],
     [("Brand", SH), ("Product Name", "Deep Cleansing Foam"), ("Product Type", "Purifying foaming cleanser"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Women"), ("Skin Type", "Oily, combination and blemish-prone skin"),
      ("Key Ingredients", "Sebum-absorbing powder, Kirishima mineral spring water, rice germ oil"), ("Best For", "Daily deep cleansing of shine-prone skin")],
     [("Takes care of shine", "absorbs excess oil so skin looks fresher and less shiny."),
      ("Clearer-looking pores", "cleansing granules lift impurities from pores and smooth rough patches."),
      ("Balanced, not stripped", "rice germ oil and mineral water help skin feel moisturised after rinsing."),
      ("A little goes far", "a pearl-sized amount whips into a rich lather, so the tube lasts.")],
     [("Is it suitable for dry skin?", "It is designed for oily, combination and blemish-prone skin. For dry skin, a richer, soap-free option such as a cleansing milk is a better match."),
      ("Can I use it twice a day?", "Yes. Shiseido recommends it morning and evening as the first step of your routine."),
      ("Does it exfoliate?", "It contains fine cleansing granules that help polish away roughness as you cleanse, but it is a daily cleanser rather than a scrub.")],
     "done",
     "EAN 0729238145283 matches Shiseido item 145283 (shiseido.com US 0730852145283; stockfile also 0768614145288). 125ml, oily/blemish-prone, sebum-absorbing powder + cleansing granules, Kirishima water, rice germ oil, AM/PM, pearl-sized lather = shiseido.com US + Boots (Boots: oily/combination, dermatologist tested). "
     "John Lewis (older listing) agrees on purifying granules, Kirishima water, rice germ oil, oily to combination; peony root (JL only) left out. Shiseido US marks this pack discontinued (newer version exists). Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Essential Energy Hydrating Day Cream SPF20 50ml
item("Skincare", "0729238182875", "Shiseido Essential Energy Hydrating Day Cream SPF20 50ml", SH, "Unisex", "23.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [SH, "Unisex", "Skincare", "Day Cream", "Moisturiser", "SPF20", "Essential Energy", "Hyaluronic Acid"],
     ("Shiseido Essential Energy Hydrating Day Cream SPF20 50ml – Moisturiser",
      "Shop Shiseido Essential Energy Hydrating Day Cream SPF20 50ml with hyaluronic acid and ginseng for plump, soft skin. Free UK delivery over £40."),
     "A lightweight SPF20 day cream with hyaluronic acid and ginseng that plumps skin with long-lasting hydration.",
     "Shiseido Essential Energy Hydrating Day Cream SPF20 50ml is a unisex daytime moisturiser for all skin types, especially skin that feels dehydrated. "
     "Its light gel-cream texture sinks in easily and works as a smooth base for make-up, while broad-spectrum SPF20 helps protect against the sun. "
     "Hyaluronic acid delivers and holds moisture, and ginseng root extract supports the skin's own moisture barrier, leaving the face feeling plump and soft – Shiseido claims up to 24-hour hydration. "
     "It is the morning partner of the Essential Energy range.",
     [keys(("Hyaluronic acid", "attracts and retains moisture for a plumper feel."),
           ("Ginseng root extract", "supports the skin's natural moisture barrier."),
           ("SPF20 UV filters", "broad-spectrum daytime protection.")),
      how("Use every morning as the last step of your skincare routine.",
          "Scoop two pearl-sized amounts with the spatula and dot onto the forehead, nose, chin and cheeks.",
          "Smooth outwards over the face, then sweep a little more upwards over the neck.")],
     [("Brand", SH), ("Product Name", "Essential Energy Hydrating Day Cream SPF20"), ("Product Type", "Hydrating day cream with SPF20"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dehydrated skin"),
      ("Key Ingredients", "Hyaluronic acid, ginseng root extract"), ("Best For", "Daily morning hydration and light sun protection")],
     [("Moisture plus SPF", "one step hydrates and adds SPF20 protection for everyday wear."),
      ("Weightless feel", "a gel-cream that sinks in quickly and never feels heavy."),
      ("Make-up friendly", "leaves a smooth, comfortable base for foundation."),
      ("Hydration that lasts", "designed to keep skin feeling plump and soft all day.")],
     [("Is SPF20 enough on its own?", "SPF20 is designed for everyday daytime protection. For long periods outdoors or strong sun, add a dedicated higher-SPF sunscreen."),
      ("Is it suitable for sensitive skin?", "Shiseido describes it as suitable for all skin types, dermatologist tested and non-comedogenic. Patch test first if your skin is very reactive."),
      ("Can I use it at night?", "It is a day cream with sunscreen, so it is best used in the morning; choose a night cream for your evening routine.")],
     "done",
     "EAN 0729238182875 matches Shiseido item 182875 (shiseido.com US 0730852182875). 50ml SPF20, hyaluronic acid + ginseng root extract, all skin types, lightweight, make-up base = Harrods (INCI incl. avobenzone/homosalate/octisalate/octocrylene) + shiseido.com US; "
     "24-hour hydration = shiseido.com + Lookfantastic meta; gel-cream, non-comedogenic, spatula how-to = shiseido.com US. Retail name 'Hydrating Day Cream' (LF, John Lewis, Cult Beauty). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Protective Lip Conditioner SPF10 4g
item("Skincare", "0730852143463", "Shiseido Protective Lip Conditioner SPF10 4g", SH, "Women", "14.99", 1,
     "Lip Balm", "4", "g", "lip-balm", SK, {},
     [SH, "Women", "Skincare", "Lip Balm", "Lip Care", "SPF10", "Moisturising", "Essentials"],
     ("Shiseido Protective Lip Conditioner SPF10 4g – Lip Balm",
      "Shop Shiseido Protective Lip Conditioner SPF10 4g, an everyday lip balm with macadamia oil and hyaluronic acid that softens lips and helps stop chapping."),
     "An everyday SPF10 lip balm that moisturises, smooths and helps shield lips from sun and drying air.",
     "Shiseido Protective Lip Conditioner SPF10 4g is a women's lip balm from Shiseido's essentials skincare line, made to keep lips soft day to day. "
     "It moisturises and smooths, helping to guard against drying and chapping from the weather, central heating and air conditioning, while SPF10 adds light protection from UV rays. "
     "The formula combines macadamia seed oil and glycerin with hyaluronic acid, allantoin and vitamin E. "
     "The compact 4g stick is easy to keep in a bag or on your desk and reapply as needed.",
     [keys(("Macadamia seed oil", "a nourishing oil that softens the lips."),
           ("Sodium hyaluronate (hyaluronic acid) and glycerin", "help attract and hold moisture."),
           ("Allantoin and vitamin E", "comforting, conditioning care for dry lips.")),
      how("Apply directly to the lips whenever they feel dry.",
          "Use as part of your morning or evening routine and reapply through the day.",
          "Reapply after eating or drinking to keep protection in place.")],
     [("Brand", SH), ("Product Name", "Protective Lip Conditioner SPF10"), ("Product Type", "Moisturising lip balm with SPF10"),
      ("Size", "4g / 0.14 oz"), ("Gender", "Women"), ("Suitable For", "Dry, chapped or weather-exposed lips"),
      ("Key Ingredients", "Macadamia seed oil, hyaluronic acid, glycerin, allantoin, vitamin E"), ("Best For", "Everyday lip care, especially in winter and dry indoor air")],
     [("Softer lips every day", "macadamia oil and hyaluronic acid keep lips smooth and comfortable."),
      ("A little sun defence", "SPF10 adds light UV protection for days out and about."),
      ("Fights the winter dry", "helps protect against chapping from cold weather and central heating."),
      ("Small enough for any bag", "a slim 4g balm for desk drawers, coat pockets and handbags.")],
     [("Is SPF10 enough for a beach holiday?", "SPF10 gives light, everyday protection. For long hours in strong sun, choose a lip product with a higher SPF and reapply often."),
      ("Is it tinted?", "It is a lip conditioner rather than a lip colour; the brand does not describe it as tinted."),
      ("Can I wear it under lipstick?", "Yes. It is a conditioning balm, so it can be used to smooth and moisturise lips before your lip colour.")],
     "done",
     "EAN 0730852143463 = Notino UK product image file name (Protective Lip Conditioner 4g, SHI0166). 4g, moisturises/smooths, protects vs drying/chapping + UV = Lookfantastic NO + Notino UK + Cosmetify; SPF10 = Cosmetify + Skincarisma + GoPicky titles + supplier. "
     "Macadamia seed oil, glycerin, sodium hyaluronate, allantoin, tocopherol = LF INCI + Notino INCI. Contains mica/iron oxides/titanium dioxide – not described as tinted by any source, so no tint claim. Supplier gender Women kept.")

# ---------------------------------------------------------------- 6 Eudermine Activating Essence 145ml
item("Skincare", "0729238196476", "Shiseido Eudermine Activating Essence 145ml", SH, "Women", "28.99", 5,
     "Face Cream", "145", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [SH, "Women", "Skincare", "Essence", "Toner", "Eudermine", "Hydrating", "Hyaluronic Acid"],
     ("Shiseido Eudermine Activating Essence 145ml – Hydrating Essence",
      "Shop Shiseido Eudermine Activating Essence 145ml with kefir ferment and bio-hyaluronic acid to hydrate and boost your routine. Free UK delivery over £40."),
     "Shiseido's iconic Eudermine essence – a softening lotion with kefir ferment and bio-hyaluronic acid that hydrates and preps skin for what follows.",
     "Shiseido Eudermine Activating Essence 145ml is a women's treatment essence for all skin types, applied straight after cleansing. "
     "More than a toner, it is a liquid treatment designed to restore the skin's balance and help the serum and cream you use afterwards work better. "
     "Fermented kefir extract supports the skin's balance and barrier, while bio-hyaluronic acid delivers inner hydration, helping dull, uneven-looking skin appear smoother and more radiant. "
     "Its hydration is designed to keep skin comfortable whatever the climate or season.",
     [keys(("Kefir ferment extract", "a prebiotic ferment that supports skin balance and barrier function."),
           ("Bio-hyaluronic acid", "for deep, lasting hydration."),
           ("Ethyl ascorbic acid (vitamin C)", "helps skin look brighter and more even.")),
      how("Use morning and evening after cleansing.",
          "Soak a cotton pad, or pour a little into your palm.",
          "Smooth outwards over the face and neck, then follow with your serum and moisturiser.")],
     [("Brand", SH), ("Product Name", "Eudermine Activating Essence"), ("Product Type", "Treatment essence / softening lotion"),
      ("Volume", "145ml / 4.9 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Kefir ferment extract, bio-hyaluronic acid, vitamin C derivative"), ("Best For", "Twice-daily prep step for dull or dehydrated skin")],
     [("A Shiseido classic", "the Eudermine essence, reformulated with fermented kefir for today's routines."),
      ("Boosts the next step", "preps skin so the serum and cream you layer on top feel more effective."),
      ("Radiance and comfort", "hydrates and helps dull, uneven-looking skin appear smoother and brighter."),
      ("Refillable", "a refill pack is available from the brand, so you can keep the bottle.")],
     [("Is it a toner or an essence?", "Both, in a sense: it is used in the toner step right after cleansing, but it is a treatment essence designed to hydrate and boost the products that follow."),
      ("Should I use a cotton pad or my hands?", "Either works. A cotton pad gives a gentle sweep, while pressing it in with your palms is softer on the skin."),
      ("Does it contain alcohol?", "Yes. The ingredient list includes denatured alcohol and fragrance, so patch test first if your skin is sensitive.")],
     "done",
     "EAN 0729238196476 = shiseido.co.uk item 729238196476 (Activating Essence 145ml). 145ml, kefir ferment extract, bio-hyaluronic acid, all skin types, after cleansing AM/PM with cotton pad or palm, boosts serum/cream = shiseido.co.uk + Mecca AU. "
     "Vitamin C (ethyl ascorbic acid) + hydration whatever the climate = Mecca; dullness/uneven tone = shiseido.co.uk + Mecca. Alcohol denat. + fragrance = Mecca INCI. Refill = shiseido.co.uk + Mecca. Supplier form 'Face Cream' kept in sheet; Shopify category toner (it is an essence). Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 Extra Rich Cleansing Milk 125ml
item("Skincare", "0729238145306", "Shiseido Extra Rich Cleansing Milk 125ml", SH, "Women", "30.99", 5,
     "Cleansing Milk", "125", "ml", "face-cleanser", SK, {"product-form": ["Lotion"]},
     [SH, "Women", "Skincare", "Cleanser", "Cleansing Milk", "Dry Skin", "Sensitive Skin", "Soap-Free"],
     ("Shiseido Extra Rich Cleansing Milk 125ml – Dry & Sensitive Skin",
      "Shop Shiseido Extra Rich Cleansing Milk 125ml, a soap-free cleanser for dry and sensitive skin with rice germ oil and yuzu. Free UK delivery over £40."),
     "A soap-free, extra-rich cleansing milk that cleans without stripping, wrapping dry skin in moisture with rice germ oil and yuzu.",
     "Shiseido Extra Rich Cleansing Milk 125ml is a women's soap-free cleanser for dry, very dry and sensitive skin. "
     "Its milky texture turns into a soft, airy lather with a little water, lifting away impurities and pollutants without stripping the skin's natural oils. "
     "Rice germ oil softens, Japanese yuzu seed extract helps improve moisture and Kirishima mineral spring water supplements the skin's minerals, while InternalPowerResist technology supports the skin barrier. "
     "Skin is left soft and comfortable, with a dewy finish.",
     [keys(("Rice germ oil", "softens and wraps the skin in moisture."),
           ("Japanese yuzu seed extract", "helps improve the skin's moisture level."),
           ("Kirishima mineral spring water", "supplements the skin's essential minerals."),
           ("InternalPowerResist technology with witch hazel", "supports the skin barrier with antioxidant care.")),
      how("Pump 2–3 times into your palm and smooth over the skin.",
          "Add a little cool or lukewarm water to create a light lather.",
          "Rinse thoroughly, avoiding the eyes, and follow with your softener.")],
     [("Brand", SH), ("Product Name", "Extra Rich Cleansing Milk"), ("Product Type", "Soap-free cleansing milk"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry, very dry and sensitive skin"),
      ("Key Ingredients", "Rice germ oil, yuzu seed extract, Kirishima mineral spring water"), ("Best For", "Gentle daily cleansing, especially in cold or dry weather")],
     [("Comfort for dry skin", "cleans without the tight, stripped feeling foaming cleansers can leave."),
      ("Soap-free and gentle", "a dermatologist-tested formula suited to sensitive skin."),
      ("Milk to soft lather", "the milky texture turns airy with water for a pleasant cleanse."),
      ("Dewy finish", "skin feels soft and moisturised, ready for the rest of your routine.")],
     [("Is it suitable for oily skin?", "It is made for dry, very dry and sensitive skin. Oilier skin types may prefer a purifying foam cleanser."),
      ("Do I need water with it?", "Yes. Smooth it over the skin, then add a little water to lather before rinsing off thoroughly."),
      ("Can it be used every day?", "Yes. It is a gentle, soap-free cleanser designed for daily use.")],
     "done",
     "EAN 0729238145306 matches Shiseido item 145306 (shiseido.com US 0730852145306; UK site 768614145301). 125ml, soap-free, dry/sensitive skin, rice germ oil, yuzu seed extract, Kirishima water, InternalPowerResist + hamamelis, pump 2–3 times + water lather + rinse = Boots + Lookfantastic. "
     "Very dry = Boots; airy lather, dewy finish, dry skin = Harrods (INCI rice germ oil, citrus junos seed extract). Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Gentle Cleansing Cream 125ml
item("Skincare", "0729238114906", "Shiseido Gentle Cleansing Cream 125ml", SH, "Women", "28.49", 5,
     "Cleansing Balm", "125", "ml", "face-cleanser", SK, {"product-form": ["Cream"]},
     [SH, "Women", "Skincare", "Cleanser", "Cleansing Cream", "Make-up Remover", "Lightweight", "Essentials"],
     ("Shiseido Gentle Cleansing Cream 125ml – Make-up Remover",
      "Shop Shiseido Gentle Cleansing Cream 125ml, a lightweight cleansing cream that melts away make-up while skin keeps its moisture. Free UK delivery over £40."),
     "A lightweight cleansing cream that melts away make-up and impurities while helping skin keep its moisture.",
     "Shiseido Gentle Cleansing Cream 125ml is a women's facial cleanser and daily make-up remover with an ultra-light cream texture. "
     "Massaged over the face, it dissolves make-up and stubborn impurities without stripping away the skin's essential moisture, so the complexion feels clean but comfortable. "
     "It is flexible to use: wipe it away with a tissue or rinse it off with water. "
     "The brand describes the formula as non-pore-clogging, with xylitol among its ingredients.",
     [keys(("Xylitol", "a moisture-supporting ingredient that helps skin look smoother."),
           ("Light cleansing cream base", "melts make-up and impurities with gentle massage.")),
      how("Smooth a generous amount over the face using gentle circular motions.",
          "Massage thoroughly to loosen make-up and impurities.",
          "Wipe off with a tissue or rinse with water.")],
     [("Brand", SH), ("Product Name", "Gentle Cleansing Cream"), ("Product Type", "Cleansing cream and make-up remover"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Women"), ("Texture", "Ultra-light cream"),
      ("Key Ingredients", "Xylitol"), ("Best For", "Evening make-up removal and daily cleansing")],
     [("Melts make-up", "a light cream that dissolves foundation and impurities as you massage."),
      ("Water optional", "tissue it off at the end of the day or rinse at the sink."),
      ("Keeps moisture in", "cleans without leaving skin feeling tight or dry."),
      ("Light, not greasy", "an ultra-light texture rather than a heavy cold cream.")],
     [("Can I use it without water?", "Yes. After massaging it in, you can simply wipe it off with a tissue, or rinse with water if you prefer."),
      ("Does it remove make-up?", "Yes. It is designed as a daily make-up remover as well as a cleanser."),
      ("Will it clog pores?", "The brand describes it as non-pore-clogging, and its texture is ultra-light rather than greasy.")],
     "done",
     "EAN 0729238114906 not shown on any retailer page found (older Shiseido essentials code). 125ml, lightweight cleanser and daily make-up remover that retains moisture, circular massage then tissue off or rinse = Space NK UK + Cosmetify. "
     "Ultra-light, with or without water, non-pore-clogging, xylitol (key ingredient + INCI) = Space NK only – kept as brand-led wording. All skin types (Space NK only) left out. Both retailers show it out of stock – possibly discontinued. Supplier form 'Cleansing Balm' kept in sheet (it is a cream). Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Men Hydrating Lotion 150ml
item("Skincare", "0729238208506", "Shiseido Men Hydrating Lotion 150ml", SH, "Men", "26.99", 5,
     "Face Lotion", "150", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Toner", "Aftershave Lotion", "Hydrating", "Shiseido Men"],
     ("Shiseido Men Hydrating Lotion 150ml – Men's Toner & Aftershave",
      "Shop Shiseido Men Hydrating Lotion 150ml, a watery men's lotion that hydrates and soothes razor burn after shaving. Free UK delivery over £40."),
     "A fresh, watery hydrating lotion for men that quenches skin after cleansing and calms it after shaving.",
     "Shiseido Men Hydrating Lotion 150ml is a lightweight men's face lotion – the softening step of the Shiseido Men routine. "
     "Its watery texture absorbs quickly without feeling greasy, giving instant and lasting hydration while helping to support the skin barrier and make pores look less visible over time. "
     "It doubles as an aftershave, helping to calm roughness and razor burn. "
     "Humectants such as xylitol work with tsubaki (camellia) seed extract, and the formula is non-comedogenic and dermatologist tested.",
     [keys(("Xylitol", "a humectant that helps moisturise and support the skin barrier."),
           ("Tsubaki (camellia japonica) seed extract", "brings antioxidant care."),
           ("Glycerin", "helps draw moisture into the skin.")),
      how("After cleansing or shaving, pour a little into your palms.",
          "Pat and smooth evenly over the face.",
          "Follow with your serum and moisturiser.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Hydrating Lotion"), ("Product Type", "Hydrating face lotion / aftershave"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Texture", "Watery, fast-absorbing, non-greasy"),
      ("Key Ingredients", "Xylitol, tsubaki seed extract, glycerin"), ("Best For", "Daily hydration after cleansing or shaving")],
     [("Two jobs in one", "a hydrating toner that also works as a soothing aftershave."),
      ("Light as water", "absorbs in seconds with no greasy feel – easy for a quick routine."),
      ("Calmer after shaving", "helps ease roughness and razor burn."),
      ("Pore-friendly", "non-comedogenic and designed to make pores look less visible over time.")],
     [("Can I use it as an aftershave?", "Yes. Pat it on after shaving to hydrate and help calm roughness and razor burn."),
      ("Where does it go in my routine?", "Use it after cleansing or shaving and before your serum and moisturiser."),
      ("Will it sting?", "It contains alcohol, so it may tingle on freshly shaved or broken skin. Patch test first if you are sensitive.")],
     "done",
     "EAN 0729238208506 = shiseido.com US item 0729238208506 (Men Hydrating Lotion 150ml); stockfile also 0768614143864. 150ml, watery/non-greasy, hydration, barrier support, pores, aftershave for roughness/razor burn, pat after cleansing or shaving, non-comedogenic, dermatologist tested = shiseido.com US + well.ca. "
     "Xylitol + camellia japonica seed extract + glycerin = shiseido.com + well.ca INCI. Contains alcohol denat. (shiseido.com + well.ca + Notino). Notino describes an older formula (thiotaurine) – not used. Supplier gender Men kept.")

# ---------------------------------------------------------------- 10 Men Total Revitalizer Cream 50ml
item("Skincare", "0729238184084", "Shiseido Men Total Revitalizer Cream 50ml", SH, "Men", "26.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Moisturiser", "Anti-Ageing", "Face Cream", "Shiseido Men"],
     ("Shiseido Men Total Revitalizer Cream 50ml – Men's Anti-Ageing",
      "Shop Shiseido Men Total Revitalizer Cream 50ml, an anti-ageing men's moisturiser with rice bran oil and nicotinamide. Free UK delivery over £40."),
     "A fast-absorbing anti-ageing cream for men that targets five signs of ageing with Shiseido's rice bran technology.",
     "Shiseido Men Total Revitalizer Cream 50ml is a men's anti-ageing moisturiser for normal to dry skin, made to tackle wrinkles, sagging, dullness, roughness and loss of firmness. "
     "Its non-sticky cream absorbs quickly with no residue, so it suits a fast morning routine as well as the evening. "
     "Shiseido's Rice Bran Technology combines a rice bran oil complex with xylitol for moisture and barrier support and nicotinamide to support collagen, and the brand claims up to 48-hour hydration. "
     "It is non-comedogenic and dermatologist tested.",
     [keys(("Rice bran oil complex", "the heart of Shiseido's Rice Bran Technology."),
           ("Xylitol", "helps moisturise and support the skin barrier."),
           ("Nicotinamide", "supports collagen for firmer-looking skin.")),
      how("Use morning and night after cleansing and/or shaving (tone first with a lotion if you like).",
          "Take a pearl-sized amount on your fingertips.",
          "Smooth evenly over the face, avoiding the eyes.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Total Revitalizer Cream"), ("Product Type", "Anti-ageing moisturising cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Men"), ("Skin Type", "Normal to dry skin"),
      ("Key Ingredients", "Rice bran oil complex, xylitol, nicotinamide"), ("Best For", "Twice-daily anti-ageing moisture")],
     [("Five signs in one step", "targets wrinkles, sagging, dullness, roughness and loss of firmness."),
      ("No greasy finish", "a non-sticky cream that sinks in fast and leaves no residue."),
      ("Long-lasting moisture", "designed to keep skin hydrated well beyond the morning."),
      ("A grown-up gift", "a premium men's moisturiser that makes a thoughtful present.")],
     [("What age is it for?", "It is designed for men who want to address visible signs of ageing such as fine lines, loss of firmness and dullness."),
      ("Can I use it after shaving?", "Yes. Apply it after cleansing and/or shaving, morning and night."),
      ("Is it suitable for oily skin?", "It is made for normal to dry skin. It is non-comedogenic, but very oily skin may prefer a lighter lotion.")],
     "done",
     "EAN 0729238184084 = shiseido.com US item 0729238184084 (Men Total Revitalizer Cream 50ml); stockfile also 0768614184089. 50ml, five signs of ageing, 48-hour hydration, Rice Bran Technology (rice bran oil complex, xylitol, nicotinamide), non-sticky fast-absorbing, AM/PM after cleansing/shaving = shiseido.com US + John Lewis. "
     "Normal to dry = shiseido.com (JL: normal skin, dryness). Pearl-sized amount = shiseido.com; tone first optional = John Lewis. Non-comedogenic + dermatologist tested = shiseido.com. Supplier gender Men kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
