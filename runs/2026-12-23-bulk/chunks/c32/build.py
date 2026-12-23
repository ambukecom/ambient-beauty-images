import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c32"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SH = "Shiseido"
SC = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Refreshing Cleansing Water 180ml
item("Skincare", "0729238141681", "Shiseido Refreshing Cleansing Water 180ml", SH, "Women", "25.49", 5,
     "Toning Lotion", "180", "ml", "face-cleanser", SC, {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SH, "Women", "Skincare", "Cleanser", "Cleansing Water", "Makeup Remover", "Oil-Free", "Non-Comedogenic"],
     ("Shiseido Refreshing Cleansing Water 180ml – Oil-Free Face Cleanser",
      "Shop Shiseido Refreshing Cleansing Water 180ml, an oil-free wipe-off cleanser that lifts makeup, oil and impurities. Free UK delivery over £40."),
     "A weightless, oil-free cleansing water that wipes away makeup, excess oil and pore-clogging impurities without leaving skin tight.",
     "Shiseido Refreshing Cleansing Water 180ml is a water-based, wipe-off cleanser for women that removes makeup, oil and the impurities that can clog pores. "
     "Simply saturate a cotton pad and sweep it over the face – no rinsing or rubbing needed. "
     "The pH-balanced formula is oil-free and alcohol-free, helping to keep the skin's natural balance while leaving it feeling clean and refreshed rather than dry. "
     "Botanical extracts including peony root, witch hazel and rosemary sit alongside hydrating glycerin and sodium hyaluronate, and it is gentle enough to use around the eyes.",
     [keys(("Glycerin and sodium hyaluronate", "help keep skin hydrated as you cleanse."),
           ("Peony root extract", "a botanical extract in the cleansing formula."),
           ("Witch hazel and rosemary leaf extracts", "plant extracts that complement the refreshing feel.")),
      how("Use morning and evening as the first step of your routine.",
          "Press the pump 3–4 times to saturate a cotton pad.",
          "Sweep gently over the face to lift away makeup and impurities – no need to rinse.")],
     [("Brand", SH), ("Product Name", "Refreshing Cleansing Water"), ("Product Type", "Water-based wipe-off cleanser and makeup remover"),
      ("Volume", "180ml / 6 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; especially refreshing for oily to combination skin"),
      ("Formula", "Oil-free, alcohol-free, pH-balanced, non-comedogenic"), ("Best For", "Quick, gentle cleansing morning and night")],
     [("Cleanse without rinsing", "a fast, cotton-pad cleanse that is ideal for busy mornings or late nights."),
      ("Fresh, never tight", "lifts oil and makeup while leaving skin feeling hydrated and comfortable."),
      ("Light on pores", "an oil-free, non-comedogenic formula that is kind to oilier complexions."),
      ("Pump bottle", "a mess-free pump dispenses just the right amount onto your pad.")],
     [("Does it remove eye makeup?", "It is gentle enough to use around the eyes and removes everyday makeup. For waterproof mascara or long-wear lipstick, a dedicated bi-phase remover works faster."),
      ("Do I need to rinse it off?", "No. It is a wipe-off cleanser – simply sweep it over the skin with a cotton pad and continue with your routine."),
      ("Is it suitable for oily skin?", "Yes. It is oil-free and non-comedogenic, and it helps to combat the look of oily skin while keeping it hydrated.")],
     "done",
     "Item no. 729238141681 = Shiseido UK page (Refreshing Cleansing Water 180ml); Superdrug/Boots/John Lewis/Lookfantastic/Cult Beauty list the same 180ml product. "
     "Water-based wipe-off cleanser removing makeup, oil, impurities that clog pores = Shiseido UK + John Lewis + Boots. Oil-free/alcohol-free/non-comedogenic = Boots + Lookfantastic; dermatologist tested = Boots + John Lewis; pH-balanced = Boots. "
     "Peony root, witch hazel, rosemary = Shiseido UK INCI + Lookfantastic INCI; glycerin + sodium hyaluronate = Boots INCI. Usable around eyes = Lookfantastic. "
     "How to use = Shiseido UK (2–3 pumps) + Boots (3 pumps) + LF (4 pumps, morning and evening). Skin type: Shiseido UK/Boots all skin types, LF oily to combination. Contains fragrance and parabens (methylparaben). "
     "Supplier form 'Toning Lotion' kept in sheet but it is a cleansing water. Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 Instant Eye & Lip Makeup Remover 125ml
item("Skincare", "0730852143449", "Shiseido Instant Eye and Lip Makeup Remover 125ml", SH, "Unisex", "29.49", 5,
     "Makeup Remover", "125", "ml", "face-cleanser", SC, {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SH, "Unisex", "Skincare", "Makeup Remover", "Eye Makeup Remover", "Bi-Phase", "Waterproof Makeup", "The Skincare"],
     ("Shiseido Instant Eye and Lip Makeup Remover 125ml – Bi-Phase",
      "Shop Shiseido Instant Eye and Lip Makeup Remover 125ml, a dual-phase remover for waterproof mascara and long-wear lipstick. Free UK delivery over £40."),
     "A gentle dual-phase remover that melts away waterproof mascara, long-wear eye makeup and lipstick in seconds, with no harsh rubbing.",
     "Shiseido Instant Eye and Lip Makeup Remover 125ml is a unisex bi-phase makeup remover designed for the delicate eye and lip areas. "
     "Its two layers – a light oil phase and a refreshing water phase – combine when shaken to dissolve stubborn, waterproof and long-wearing makeup, including liquid lipsticks and eyeshadow. "
     "Because it works so quickly, there is no need to scrub, helping to keep these delicate areas comfortable. "
     "The non-drying formula rinses clean of makeup without leaving an oily or sticky residue, and it is suitable for all skin types.",
     [("What It Removes", ul(["Waterproof and long-wear mascara and eyeliner", "Eyeshadow", "Long-lasting and liquid lipsticks"])),
      how("Shake well to mix the two phases.",
          "Saturate a cotton pad.",
          "Hold it on closed eyes or lips for a moment, then sweep gently to remove makeup.",
          "Follow with your usual cleanser.")],
     [("Brand", SH), ("Product Name", "Instant Eye and Lip Makeup Remover"), ("Product Type", "Bi-phase (dual-phase) eye and lip makeup remover"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Formula", "Non-drying, no oily or sticky residue"), ("Best For", "Removing waterproof and long-wear eye and lip makeup")],
     [("Waterproof, sorted", "dissolves waterproof mascara and long-wear lipstick that ordinary cleansers leave behind."),
      ("No tugging", "makeup slides off quickly, so there is no need to rub the delicate eye area."),
      ("Clean finish", "a non-drying formula that leaves no greasy or sticky film."),
      ("Lasts for months", "a generous 125ml bottle – only a little is needed per pad.")],
     [("Why do I need to shake it?", "It is a bi-phase formula, so the oil and water layers separate in the bottle. Shaking mixes them so both work together to dissolve makeup."),
      ("Can I use it on my lips as well as my eyes?", "Yes. It is designed for both and removes long-lasting and liquid lipsticks as well as eye makeup."),
      ("Is it suitable for contact lens wearers?", "Shiseido does not make a specific claim for contact lens wearers. Remove lenses before use and avoid getting the product directly in the eyes.")],
     "done",
     "Item no. 730852143449 = Shiseido UK page (Instant Eye & Lip Makeup Remover 125ml); Boots, Sephora UK, Lookfantastic, Escentual list it as 125ml. Supplier name says 'The Skincare' (older range name) – current name used in title, 'The Skincare' kept as a tag. "
     "Dual-phase/bi-phase = Shiseido UK + Lookfantastic. Dissolves waterproof and long-wearing eye makeup and lipstick = Shiseido UK + LF (liquid lipsticks, waterproof mascara, eyeshadow). No rubbing = Shiseido UK meta. Non-drying, no oily/sticky residue = LF. "
     "All skin types = Shiseido UK + LF. How to use (shake, saturate cotton, closed lips, sweep eyes) = Shiseido UK + LF (cotton pad). Contact lens FAQ kept cautious (no source claim). Contains cyclomethicone/cyclopentasiloxane, alcohol, fragrance. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Treatment Softener 150ml
item("Skincare", "0729238145313", "Shiseido Treatment Softener 150ml", SH, "Women", "20.49", 5,
     "Face Lotion", "150", "ml", "face-toner", SC, {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SH, "Women", "Skincare", "Toner", "Softener", "Hydrating", "Witch Hazel", "Oily Skin"],
     ("Shiseido Treatment Softener 150ml – Hydrating Toner Lotion",
      "Shop Shiseido Treatment Softener 150ml, a light hydrating lotion with witch hazel that preps normal to oily skin. Free UK delivery over £40."),
     "A fresh, lightweight softening lotion that hydrates, refines and preps the skin with witch hazel and glycerin.",
     "Shiseido Treatment Softener 150ml is a hydrating toner-lotion for women, designed to prepare normal and combination to oily skin for the treatments that follow. "
     "Applied straight after cleansing, it soothes, softens and refreshes, helping to keep skin balanced and hydrated for up to 24 hours. "
     "Witch hazel helps visibly refine the look of pores, while glycerin and vitamin E help hold in moisture. "
     "Over time it helps skin look clearer, smoother and more radiant, with a soft, dewy finish.",
     [keys(("Witch hazel (hamamelis)", "helps visibly reduce the look of pores for a balanced complexion."),
           ("Glycerin", "a humectant that helps maintain moisture levels."),
           ("Vitamin E", "an emollient that helps lock in hydration.")),
      how("Use morning and evening, straight after cleansing.",
          "Pump about 3 times onto a cotton pad or into your palms.",
          "Smooth gently over the face, then follow with your serum and moisturiser.")],
     [("Brand", SH), ("Product Name", "Treatment Softener"), ("Product Type", "Hydrating softener (toner lotion)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Skin Type", "Normal and combination to oily skin"),
      ("Key Ingredients", "Witch hazel, glycerin, vitamin E"), ("Best For", "Prepping skin after cleansing, morning and night")],
     [("Better-prepped skin", "a hydrating first step that helps your serum and moisturiser feel more comfortable on the skin."),
      ("Balanced, not stripped", "lightweight hydration for combination and oily skin without heaviness."),
      ("Smoother texture", "helps skin look clearer and more refined with regular use."),
      ("Fast-absorbing", "a fresh, watery lotion that sinks in quickly.")],
     [("Is a softener the same as a toner?", "It does a similar job – it is applied after cleansing – but a softener focuses on hydrating and softening the skin to prepare it for the next steps."),
      ("Is this the regular or the Enriched version?", "This is the regular Treatment Softener, made for normal and combination to oily skin. The Enriched version is the richer option for drier skin."),
      ("Can I use it twice a day?", "Yes. Shiseido recommends using it morning and evening, immediately after cleansing.")],
     "done",
     "No retailer page shows EAN 0729238145313 (stockfile also lists 0768614145318, the newer code). Name + 150ml = Escentual + John Lewis + Lookfantastic + Boots IE (regular, not Enriched – Enriched is a separate listing at LF/Harrods). "
     "Softener prepping normal and combination to oily skin = Escentual + John Lewis; soothe/soften/refresh = Escentual; 24-hour hydration = John Lewis (instrumental test) + Escentual ('24-hour balancing lotion'). "
     "Witch hazel = Escentual + Lookfantastic; glycerin = LF + Escentual INCI; vitamin E = LF. Clarity/texture/fine lines/dewy = Escentual + John Lewis. How to use morning & evening after cleansing, 3 pumps = Escentual + John Lewis + LF. "
     "Contains alcohol and fragrance (LF). Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Vital Perfection Day Emulsion SPF30 75ml
item("Skincare", "0729238149380", "Shiseido Vital Perfection Uplifting and Firming Day Emulsion SPF30 75ml", SH, "Unisex", "28.49", 5,
     "Face Balm", "75", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SH, "Unisex", "Skincare", "Day Moisturiser", "SPF30", "Vital Perfection", "Anti-Ageing", "Firming", "Oily Skin"],
     ("Shiseido Vital Perfection Uplifting & Firming Day Emulsion SPF30 75ml",
      "Shop Shiseido Vital Perfection Uplifting and Firming Day Emulsion SPF30 75ml, a light anti-ageing moisturiser that lifts, firms and brightens."),
     "A featherlight, pale-pink anti-ageing day emulsion with SPF30 that visibly lifts, firms and brightens while protecting from UV.",
     "Shiseido Vital Perfection Uplifting and Firming Day Emulsion SPF30 75ml is a unisex anti-ageing daily moisturiser for normal to oily skin, combining lifting care with SPF30 sun protection. "
     "Its weightless emulsion texture sinks in without a greasy or heavy feel, making it a comfortable final morning step for skin that is prone to shine. "
     "It targets loss of elasticity, wrinkles and dark spots: Shiseido says skin looks visibly lifted in one week and firmer and brighter in four weeks. "
     "The formula is built on Shiseido's KURENAI-TruLift Complex, VP8 Complex with 4MSK and ReNeura Technology++.",
     [keys(("KURENAI-TruLift Complex", "a botanical blend including safflower extract and rose water, designed to support a firmer, more sculpted look."),
           ("VP8 Complex with 4MSK", "a brightening complex that targets the look of dark spots and dullness."),
           ("ReNeura Technology++", "Shiseido's technology developed to help skin respond better to skincare."),
           ("SPF30", "medium sun protection for everyday daytime wear.")),
      how("Use every morning as the last step of your skincare routine.",
          "Dispense one pump into your palm and apply to the entire face and neck.",
          "Use the full recommended amount – applying less reduces the SPF protection.",
          "Avoid direct contact with the eyes.")],
     [("Brand", SH), ("Product Name", "Vital Perfection Uplifting and Firming Day Emulsion SPF30"), ("Product Type", "Anti-ageing day moisturiser (emulsion) with SPF30"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination and oily skin"),
      ("Sun Protection", "SPF30"), ("Best For", "Daily morning lifting, firming and UV protection")],
     [("Two steps in one", "anti-ageing moisturiser and SPF30 in a single morning pump."),
      ("Light enough for oilier skin", "a weightless emulsion that leaves no greasy or thick residue."),
      ("Visible results", "brand testing shows a visibly lifted look in one week and firmer, brighter skin in four."),
      ("Luxury Japanese skincare", "part of Shiseido's Vital Perfection range for lifting and firming.")],
     [("What is the difference between the Day Emulsion and the Day Cream?", "Both offer SPF30 and the same lifting care. The emulsion is lighter and suits normal to oily skin, while the cream has a richer texture for drier skin."),
      ("Do I still need a separate sunscreen?", "It contains SPF30 for daily protection, but apply the full pump to the face and neck. On long days in the sun, reapply or add a dedicated sunscreen."),
      ("Can I wear it under makeup?", "Yes. Apply it as the last skincare step in the morning and let it absorb before applying makeup.")],
     "done",
     "No retailer page shows EAN 0729238149380; stockfile also lists 0768614149385 = Shiseido UK URL + Escentual image filename for this product. 75ml SPF30 = John Lewis + Escentual + Sephora UK + Space NK. "
     "Targets elasticity, wrinkles, dark spots; lifts in 1 week, firmer/brighter in 4 weeks = John Lewis + Escentual (brand claims). KURENAI-TruLift, VP8 + 4MSK, ReNeura Technology++ = Escentual + Cult Beauty; safflower + rose water in TruLift = Cult Beauty (+ rose flower water in Escentual INCI; 'Bulgarian' origin left out). "
     "Normal to oily skin = Escentual; John Lewis combination/normal/oily. Lightweight, no greasy residue = Escentual + Cult Beauty ('featherlight'). One pump, face (and neck), morning = Escentual + Cult Beauty. Contains alcohol, fragrance; flammable (Escentual). "
     "Day Cream comparison is general (range). Supplier form 'Face Balm' kept in sheet though it is an emulsion. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 WASO Clear Mega-Hydrating Cream 50ml
item("Skincare", "0729238139589", "Shiseido WASO Clear Mega-Hydrating Cream 50ml", SH, "Women", "16.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SH, "Women", "Skincare", "Moisturiser", "WASO", "Hydrating", "Carrot", "Non-Comedogenic"],
     ("Shiseido WASO Clear Mega-Hydrating Cream 50ml – Gel Moisturiser",
      "Shop Shiseido WASO Clear Mega-Hydrating Cream 50ml, a clear moisturiser with whole carrot cells for 24-hour hydration and less visible pores."),
     "A clear, bouncy moisturiser powered by whole carrot cells that hydrates for up to 24 hours and helps pores look smaller.",
     "Shiseido WASO Clear Mega-Hydrating Cream 50ml is a women's moisturiser from the WASO range, inspired by Japanese food-based beauty wisdom. "
     "Its distinctive clear texture moisture-charges the skin for up to 24 hours, helping to prevent dryness and reduce the appearance of pores. "
     "The key ingredient is whole carrot cells, supported by Shiseido's botanical PhytoResist System+, which helps heighten skin's resistance to internal and external stressors. "
     "It is non-comedogenic, dermatologist-tested and free from parabens and mineral oil, and it suits dry, oily, normal, combination and sensitive skin.",
     [keys(("Whole carrot cells", "the star of the formula, for intense, long-lasting hydration."),
           ("PhytoResist System+", "a botanical complex that helps skin resist everyday stressors."),
           ("Glycerin", "a humectant that helps draw moisture into the skin."),
           ("Caffeine and beta-carotene", "also present in the formula.")),
      how("Use as the last step of your morning and evening routine.",
          "Take two pearl-sized drops onto your fingertips.",
          "Smooth over the face.",
          "It can also be applied under or over makeup during the day for a moisture boost.")],
     [("Brand", SH), ("Product Name", "WASO Clear Mega-Hydrating Cream"), ("Product Type", "Clear hydrating moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry, oily, normal, combination and sensitive skin"),
      ("Free From", "Parabens, mineral oil"), ("Best For", "All-day hydration and smoother-looking pores")],
     [("Hydration that lasts", "moisture-charges the skin for up to 24 hours."),
      ("Pores look refined", "helps reduce the look of visible pores as it hydrates."),
      ("A texture you'll remember", "a clear, jelly-like cream that feels fresh rather than heavy."),
      ("Over makeup, too", "can be pressed on over makeup to refresh dry patches during the day.")],
     [("Is it suitable for sensitive skin?", "Yes. Shiseido lists it as suitable for sensitive skin, and it is dermatologist-tested. It does contain fragrance and alcohol, so patch test first if your skin is reactive."),
      ("Will it clog pores?", "It is non-comedogenic and is designed to help reduce the appearance of pores."),
      ("Can I use it over makeup?", "Yes. As well as using it as your final skincare step, you can apply a little over makeup during the day when skin feels dry.")],
     "done",
     "No retailer page shows EAN 0729238139589. Name + 50ml = Cult Beauty + Lyko + John Lewis + Lookfantastic + Notino. Product discontinued at Lyko/John Lewis (older stock). "
     "Whole carrot cells, 24-hour hydration, reduces look of pores, prevents dryness, resistance to stressors = Cult Beauty + Lyko; PhytoResist System+ = Lyko. Skin types (dry, oily, combination, sensitive; Lyko adds normal) = Cult Beauty + Lyko. "
     "Non-comedogenic, dermatologist-tested, paraben-free, mineral-oil-free = Lyko. How to use (two pearl drops, last step AM/PM, over makeup) = Cult Beauty; under/over makeup = Lyko. Glycerin, caffeine, beta-carotene, alcohol, fragrance = Cult Beauty INCI. "
     "Product-form 'Gel' chosen for the clear texture. Supplier gender Women kept (Ounass sells it as unisex).")

# ---------------------------------------------------------------- 6 WASO Purifying Peel Off Mask 100ml
item("Skincare", "0729238149366", "Shiseido WASO Purifying Peel Off Mask 100ml", SH, "Women", "19.49", 5,
     "Face Mask", "100", "ml", "face-mask", SC, {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SH, "Women", "Skincare", "Face Mask", "Peel Off Mask", "WASO", "Red Shiso", "Pore Care"],
     ("Shiseido WASO Purifying Peel Off Mask 100ml – Red Shiso Pore Mask",
      "Shop Shiseido WASO Purifying Peel Off Mask 100ml, a gel peel-off mask with red shiso that lifts impurities, hydrates and targets oil and pores."),
     "A skin-resetting gel peel-off mask with red shiso that lifts away dirt and pollutants to reveal smooth, fresh-looking skin.",
     "Shiseido WASO Purifying Peel Off Mask 100ml is a women's purifying face mask from the WASO range, inspired by Washoku, the traditional Japanese diet. "
     "The gel formula is applied to clean skin, dries in around 20 minutes and then peels away, taking dirt, pollutants and impurities with it. "
     "Red shiso, a plant rich in antioxidants and minerals, is joined by an anti-pollution powder and Shiseido's PhytoResist System+ to help clear pores, hydrate and target oiliness. "
     "It is dermatologist-tested, non-comedogenic and paraben-free.",
     [keys(("Red shiso", "a Japanese botanical rich in antioxidants and minerals."),
           ("Anti-pollution powder", "helps lift away dirt and pollutants from the skin's surface."),
           ("PhytoResist System+", "a botanical complex that helps build skin's resistance."),
           ("Loquat leaf", "another WASO botanical in the formula.")),
      how("Use once or twice a week after cleansing.",
          "Apply an even layer to clean, dry skin with your fingertips, avoiding the eyes, brows, lips and hairline.",
          "Leave for about 20 minutes until the mask is dry and no longer sticky.",
          "Peel off gently from the top down.")],
     [("Brand", SH), ("Product Name", "WASO Purifying Peel Off Mask"), ("Product Type", "Purifying gel peel-off face mask"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; ideal for normal to oily skin"),
      ("Free From", "Parabens"), ("Best For", "A weekly pore-clearing reset")],
     [("Satisfying peel", "a gel mask that dries and peels away in one piece – a genuine at-home spa moment."),
      ("Pore-focused", "helps clear pores, target oiliness and smooth uneven texture."),
      ("City-skin reset", "an anti-pollution powder helps lift the grime of a busy day."),
      ("Weekly treat", "a 100ml tube lasts for many once- or twice-weekly sessions.")],
     [("How often should I use it?", "Once or twice a week after cleansing is recommended."),
      ("Is it suitable for oily skin?", "Yes. It is designed to target oiliness and pores, and it is non-comedogenic, while also hydrating so skin does not feel stripped."),
      ("How long do I leave it on?", "About 20 minutes – wait until it is completely dry and no longer sticky before peeling it off from the top down.")],
     "done",
     "EAN 729238149366 appears in Notino UK image paths for WASO Purifying Peel Off Mask 100ml. 100ml = Notino + Lyko + Cult Beauty + ASOS + Lookfantastic. Discontinued at Lyko (older stock). "
     "Red shiso, PhytoResist System+, anti-pollution powder, removes dirt/pollutants, hydrates, targets oil and pores = Lyko + Notino; loquat leaf = Notino; Washoku inspiration = Notino + Lyko. "
     "Gel peel-off, ~20 minutes, once or twice a week, avoid eyes/lips/hairline, peel from top = Lyko + Notino. Dermatologist-tested, non-comedogenic = Lyko + Notino; paraben-free = Lyko. "
     "Skin type: Lyko all skin types, Notino oily/normal. Cult Beauty text calls it a 'clay mask' with 'rinse-off formula' – contradicts the other sources (likely a copy error), ignored. Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 White Lucent Overnight Cream & Mask 75ml
item("Skincare", "0729238149335", "Shiseido White Lucent Overnight Cream and Mask 75ml", SH, "Women", "28.99", 5,
     "Face Cream", "75", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SH, "Women", "Skincare", "Night Cream", "Overnight Mask", "White Lucent", "Brightening", "Dark Spots"],
     ("Shiseido White Lucent Overnight Cream and Mask 75ml – Brightening",
      "Shop Shiseido White Lucent Overnight Cream and Mask 75ml for women, a brightening gel-cream that targets dark spots and uneven tone overnight."),
     "A rich yet comforting brightening gel-cream that works as a night cream or overnight mask to fade the look of dark spots.",
     "Shiseido White Lucent Overnight Cream and Mask 75ml is a dual-purpose women's night treatment that brightens the skin and reduces the appearance of dark spots and discolouration. "
     "Use a little as a nightly cream, or a more generous layer as a sleeping mask, and wake to skin that looks more even, hydrated and dewy. "
     "It works on existing spots, hyperpigmentation and uneven tone, helps prevent the look of new pigmentation, and hydrates to soften the look of fine lines caused by dryness. "
     "The formula is powered by Shiseido's SAKURA-Bright Complex and ReNeura Technology+, and it is dermatologist-tested, allergy-tested, non-comedogenic and free from parabens and mineral oil.",
     [keys(("SAKURA-Bright Complex", "includes tormentilla and pyrola extracts to help skin resist the look of dark spots and uneven tone."),
           ("Yoshino cherry and hawthorn extracts", "help tackle dullness and sallowness."),
           ("ReNeura Technology+", "Shiseido's technology developed to help skin respond to skincare over time.")),
      how("As a night cream: after cleansing, place two pearl-sized amounts on the cheeks, forehead, nose and chin, then smooth outwards.",
          "As an overnight mask: smooth a generous, almond-sized amount evenly over the whole face as the last step of your routine.",
          "Leave on overnight and cleanse in the morning.")],
     [("Brand", SH), ("Product Name", "White Lucent Overnight Cream and Mask"), ("Product Type", "Brightening night cream and overnight mask (gel-cream)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Free From", "Parabens, mineral oil"), ("Best For", "Nightly brightening and targeting dark spots")],
     [("Two treatments in one", "a night cream on regular nights and a richer sleeping mask when skin needs extra care."),
      ("Targets dark spots", "works on existing spots and uneven tone and helps keep new discolouration at bay."),
      ("Wake up glowing", "up to 24-hour hydration for a dewy, radiant morning complexion."),
      ("Comforting texture", "a rich, cushiony gel-cream that leaves skin feeling soft and comfortable by morning.")],
     [("What is the difference between using it as a cream and as a mask?", "It is the same product – for a night cream use two pearl-sized amounts, and for an overnight mask apply a more generous, almond-sized layer over the whole face."),
      ("Is it suitable for sensitive or breakout-prone skin?", "It is dermatologist- and allergy-tested and non-comedogenic, and is listed as suitable for all skin types. It does contain fragrance, so patch test first if your skin is reactive."),
      ("Do I need sun protection during the day?", "Yes. When targeting dark spots, wearing a daily SPF is important to help prevent new discolouration.")],
     "done",
     "Shiseido UK URL uses 729238149335 for Overnight Cream and Mask (page now redirects to other masks); Shiseido US uses 0730852149335 for the same product. 75ml = Lookfantastic + Escentual + Harrods + Sephora UK + Space NK. "
     "Dual night cream + overnight mask, brightens, reduces dark spots/discolouration = Escentual + LF. Gel cream = Escentual (LF: night cream). Existing spots/hyperpigmentation/prevent new = Escentual; acne-scar claim (Escentual only) left out. "
     "ReNeura Technology+ = Escentual + LF; SAKURA-Bright Complex (tormentilla, pyrola), Yoshino cherry, hawthorn, 24h hydration, fine lines from dryness, fragranced = LF. "
     "Paraben/mineral-oil free, dermatologist/allergy tested, non-comedogenic = Escentual + LF. How to use = LF (pearl x2, five points; almond-size as mask) + Escentual. All skin types = LF. "
     "LF ingredient list shows US sunscreen actives (likely US Drug Facts copy) – no SPF claimed. Escentual laser-procedure claim left out. Supplier gender Women kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
