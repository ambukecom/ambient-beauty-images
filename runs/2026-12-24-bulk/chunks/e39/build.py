import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e39"
BRAND_COL.setdefault("Mixsoon", "742254346580")
MX = "Mixsoon"
GS = " Free UK delivery over £40."

def item(bc, title, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor=MX, type="Skincare", gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=GPC["skin-care"], tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))

# 1 ---------------------------------------------------------------- Centella Cleansing Water 300ml
item("8809732914393", "Mixsoon Centella Cleansing Water 300ml", "19.49", 5, "Cleansing Water", "300", "ml", "makeup-remover",
     {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Cleansing Water", "Makeup Remover", "Centella", "Korean Skincare", "Vegan", "Sensitive Skin"],
     ("Mixsoon Centella Cleansing Water 300ml – Gentle Makeup Remover",
      "Shop Mixsoon Centella Cleansing Water 300ml, a gentle vegan cleanser with centella, panthenol and betaine for all skin types." + GS),
     "A soft, watery cleanser that lifts make-up and grime while centella, panthenol and betaine keep skin calm and comfortable.",
     "Mixsoon Centella Cleansing Water 300ml is a unisex, water-based cleanser that removes make-up, everyday impurities and excess oil from the face, eyes and lips. "
     "Built around centella asiatica, the Korean skincare favourite for soothing, it is formulated to cleanse without leaving skin tight, dry or irritated. "
     "Panthenol and betaine add a touch of hydration, and the light, non-sticky texture means it can double as a gentle first step before the rest of your routine. "
     "It is suitable for all skin types, including sensitive skin, and is vegan.",
     [keys(("Centella asiatica", "the signature soothing botanical, chosen to help calm skin prone to redness."),
           ("Panthenol (pro-vitamin B5)", "helps keep skin comfortable and supple after cleansing."),
           ("Betaine", "a humectant that helps hold moisture in the skin."),
           ("Houttuynia cordata (heartleaf) extract", "a calming plant extract found in the formula.")),
      how("Soak a cotton pad with the cleansing water.",
          "Sweep gently over the face, eyes and lips, working from the centre outwards.",
          "For long-wear make-up, hold a soaked pad on the area for a moment before wiping.",
          "Use morning and evening as the first step of your routine.")],
     [("Brand", MX), ("Product Name", "Centella Cleansing Water"), ("Product Type", "Cleansing water / make-up remover"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive skin"),
      ("Key Ingredients", "Centella asiatica, panthenol, betaine"), ("Best For", "Removing make-up and daily impurities, morning and night")],
     [("Calm, comfortable cleansing", "a mild formula designed to cleanse without the tight, stripped feeling."),
      ("Face, eyes and lips", "one bottle takes care of make-up removal all over."),
      ("Big 300ml bottle", "plenty for twice-daily use, so you are not reaching for a refill every month."),
      ("Vegan K-beauty", "a vegan cleanser from one of Korea's best-known ingredient-focused brands.")],
     [("Do I need to rinse it off?", "No rinse is required, but if you prefer to double cleanse you can follow with a gentle water-based cleanser."),
      ("Will it remove waterproof mascara?", "It is designed to lift make-up from the eyes; for waterproof formulas, hold a soaked pad on the lashes for a moment first and wipe gently rather than rubbing."),
      ("Is it suitable for sensitive skin?", "Yes. It is made for all skin types and is especially aimed at sensitive or easily irritated skin. As with any new product, patch test first.")],
     "done",
     "EAN 8809732914393 = Miin Trade wholesale listing (EAN in product URL). 300ml = Pureseoul UK + Miin Trade (+ Lyko, Apotea, Dodoskin). "
     "Centella key ingredient + panthenol + betaine = Pureseoul INCI + Miin Trade; houttuynia = Pureseoul INCI only (listed as in-formula only). Removes make-up/impurities/excess oil, face/eyes/lips = Pureseoul + Miin Trade. "
     "All skin types + sensitive = Pureseoul + Miin Trade. Vegan = Pureseoul + Miin Trade. How to use (cotton pad, first step, AM/PM) = Miin Trade, face/eyes/lips = Pureseoul. Fragrance-free not claimed (not stated by sources). "
     "Taxonomy Makeup Removers (hb-3-2-9-11), no target-gender metafield. Supplier gender Unisex kept.")

# 2 ---------------------------------------------------------------- Centella Sun Cream 50g
item("8809732910791", "Mixsoon Centella Sun Cream SPF50+ PA++++ 50g", "19.99", 5, "Face Cream", "50", "g", "sunscreen",
     {"product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Sunscreen", "SPF50+", "PA++++", "Centella", "Korean Skincare", "Face Sun Cream"],
     ("Mixsoon Centella Sun Cream SPF50+ PA++++ 50g – Daily Face Sunscreen",
      "Shop Mixsoon Centella Sun Cream SPF50+ PA++++ 50g, a light, non-sticky daily face sunscreen with calming centella." + GS),
     "High SPF50+ PA++++ face protection in a light, serum-like cream, with centella to keep skin calm and hydrated.",
     "Mixsoon Centella Sun Cream SPF50+ PA++++ 50g is a unisex daily facial sunscreen that offers very high UVB protection (SPF50+) and the top PA++++ UVA rating. "
     "Rather than a heavy, chalky cream, it has a fresh, lightweight texture that sinks in without leaving a sticky film, so it sits comfortably under make-up or on its own. "
     "Centella asiatica extract runs through the formula to soothe and hydrate while it protects, and glycerin helps keep the skin moist. "
     "It is designed for everyday wear on all skin types as the final step of your morning routine.",
     [keys(("Centella asiatica extract", "Mixsoon's soothing hero botanical, included to calm and hydrate skin under the sun."),
           ("Glycerin", "a classic humectant that helps keep skin soft and moisturised."),
           ("Broad-spectrum UV filters", "SPF50+ against UVB and PA++++ against UVA.")),
      how("Use every morning as the last step of your skincare routine.",
          "Apply evenly to the face and any other areas exposed to the sun.",
          "Pat it in gently rather than rubbing, ideally around 30 minutes before going outside.",
          "Reapply during the day, especially after sweating, swimming or towel drying.")],
     [("Brand", MX), ("Product Name", "Centella Sun Cream"), ("Product Type", "Daily facial sunscreen"),
      ("Protection", "SPF50+ PA++++"), ("Size", "50g / 1.76 oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Centella asiatica extract, glycerin"), ("Best For", "Everyday UV protection, all year round")],
     [("Top-tier protection", "SPF50+ and PA++++, the highest ratings on the Korean scale, for confident daily wear."),
      ("Feels like skincare", "a light, serum-like texture with no greasy or sticky after-feel."),
      ("Make-up friendly", "sits smoothly as the final step before foundation or tinted products."),
      ("Soothing while it protects", "centella brings a calming touch to everyday sun care.")],
     [("Does it leave a white cast?", "It is described as giving a moist, glowy finish rather than a white, chalky look, and it absorbs without stickiness."),
      ("Can I wear it under make-up?", "Yes. Apply it as the last step of your skincare, let it settle for a few minutes, then apply make-up as usual."),
      ("Does it contain fragrance?", "The published ingredient list includes lavender oil, linalool and geraniol, so if you are sensitive to fragrance components, check the full list on the pack and patch test first.")],
     "done",
     "EAN 8809732910791 = Superdrug marketplace (EAN shown) + Dodoskin (SKU). SPF50+ PA++++ = Superdrug + Dodoskin (+ ASOS, YesStyle titles). Size: supplier + Dodoskin + ASOS say 50g; Superdrug says 50ml – supplier 50g kept. "
     "Centella = Superdrug + Dodoskin; glycerin = Superdrug INCI. Lightweight/no sticky = Superdrug + Dodoskin; glowy finish, no white cast = Dodoskin (+ review). All skin types = Dodoskin. "
     "How to use: last step of morning routine = Superdrug; pat in, 30 min before going out = Dodoskin; reapplication = general sunscreen advice. Lavender oil/linalool/geraniol in INCI per Superdrug. "
     "Filter type (chemical) not claimed in copy. Taxonomy Sunscreen hb-3-2-9-15, no target-gender metafield. Supplier gender Unisex kept.")

# 3 ---------------------------------------------------------------- Cica Hyal Deep Soothing Cream 50ml
item("8809732915154", "Mixsoon Cica Hyal Deep Soothing Cream 50ml", "24.49", 5, "Face Cream", "50", "ml", "face-moisturizer",
     {"age-group": ["Adults"], "product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Centella", "Hyaluronic Acid", "Korean Skincare", "Sensitive Skin"],
     ("Mixsoon Cica Hyal Deep Soothing Cream 50ml – Soothing Moisturiser",
      "Shop Mixsoon Cica Hyal Deep Soothing Cream 50ml, a light cica moisturiser with 11 hyaluronic acids for sensitive skin." + GS),
     "A light, soothing cream that pairs cica with eleven types of hyaluronic acid to calm and quench stressed, sensitive skin.",
     "Mixsoon Cica Hyal Deep Soothing Cream 50ml is a unisex face moisturiser made for sensitive skin that has been unsettled by external stress. "
     "Its name sums up the formula: 'Cica' for centella asiatica and its soothing actives, and 'Hyal' for a blend of eleven hyaluronic acids that hydrate at different levels for longer-lasting moisture. "
     "Panthenol, allantoin and ceramide NP support a comfortable, resilient moisture barrier. "
     "The texture is light and gel-like, so it absorbs easily and leaves a fresh, natural glow rather than a heavy film.",
     [keys(("Centella asiatica", "the 'cica' in the name, used to soothe skin that looks red or feels irritated."),
           ("11 types of hyaluronic acid", "a mix of molecule sizes for layered, long-lasting hydration."),
           ("Panthenol and allantoin", "comforting ingredients that help calm and soften the skin."),
           ("Ceramide NP", "supports the skin's moisture barrier.")),
      how("Use morning and/or evening after cleansing.",
          "Apply your toner and serum first.",
          "Smooth an appropriate amount over the face as the final step of your routine.",
          "In the morning, follow with sunscreen.")],
     [("Brand", MX), ("Product Name", "Cica Hyal Deep Soothing Cream"), ("Product Type", "Soothing face cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; suitable for all skin types"),
      ("Key Ingredients", "Centella asiatica, 11 hyaluronic acids, panthenol, allantoin, ceramide NP"), ("Best For", "Daily calming hydration, morning or night")],
     [("Calm and hydration in one", "cica for soothing and a hyaluronic acid complex for deep moisture."),
      ("Light, gel-like feel", "comfortable enough for the morning, nourishing enough for the evening."),
      ("Barrier-friendly", "ceramide NP and panthenol help keep skin feeling resilient."),
      ("Made for sensitive days", "a reliable go-to when skin feels reactive or stressed.")],
     [("What does 'Cica Hyal' mean?", "Cica refers to centella asiatica, a soothing plant extract, and Hyal to the eleven types of hyaluronic acid in the formula."),
      ("Is it rich enough for dry skin?", "It is a light, gel-like cream focused on hydration. Dry skin can layer it over a hydrating serum, or use a richer cream on top at night if needed."),
      ("Can I use it with actives like retinol?", "It is designed as a soothing moisturiser for sensitive skin, so it is often used alongside stronger treatments. Introduce actives gradually and patch test.")],
     "done",
     "EAN 8809732915154 = Superdrug marketplace (EAN) + Dodoskin (SKU). 50ml = Superdrug + Dodoskin + Lyko. Centella + 11 hyaluronic acids = Superdrug + Lyko (Dodoskin: several HA forms). "
     "Panthenol, allantoin, ceramide NP = Dodoskin + Lyko. Niacinamide/adenosine = Dodoskin only – left out. Sensitive skin soothing = Superdrug + Dodoskin + Lyko. Light gel-like texture = Dodoskin + Lyko. "
     "Use after toner/serum, final step = Dodoskin + Lyko. Supplier gender Unisex kept.")

# 4 ---------------------------------------------------------------- Collagen Cleansing Balm 50ml
item("8809732914317", "Mixsoon Collagen Cleansing Balm 50ml", "24.49", 5, "Cleansing Balm", "50", "ml", "face-cleanser",
     {"age-group": ["Adults"]},
     [MX, "Unisex", "Skincare", "Cleansing Balm", "Cleanser", "Collagen", "PDRN", "Korean Skincare", "Double Cleanse"],
     ("Mixsoon Collagen Cleansing Balm 50ml – Melting Makeup Remover",
      "Shop Mixsoon Collagen Cleansing Balm 50ml, a melting balm with collagen and PDRN that dissolves make-up and rinses clean." + GS),
     "A melting cleansing balm with collagen and PDRN that dissolves make-up and SPF, then turns milky and rinses away clean.",
     "Mixsoon Collagen Cleansing Balm 50ml is a unisex first-step cleanser that melts on contact with the skin to break down make-up, sunscreen and impurities. "
     "Massaged in with wet hands, it emulsifies into a soft milk that rinses off without leaving skin feeling stripped. "
     "Low-molecular collagen and PDRN are added to help skin stay hydrated and nourished through cleansing, so the face feels soft and dewy afterwards rather than tight. "
     "It comes in a clever twist-up dispenser that releases a measured amount, so there is no spatula to lose.",
     [keys(("Low-molecular collagen", "helps skin feel nourished and hydrated after cleansing."),
           ("PDRN", "a K-beauty favourite included to support soft, healthy-looking skin."),
           ("Balm-to-milk texture", "melts away make-up, then emulsifies with water for a clean rinse.")),
      how("Twist the top to dispense a small amount.",
          "Massage over a dry face to dissolve make-up and sunscreen.",
          "Wet your hands and keep massaging until the balm turns milky.",
          "Rinse thoroughly, then follow with a water-based cleanser if you double cleanse.")],
     [("Brand", MX), ("Product Name", "Collagen Cleansing Balm"), ("Product Type", "Cleansing balm (first cleanse)"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types, including dry skin"),
      ("Key Ingredients", "Low-molecular collagen, PDRN"), ("Best For", "Evening make-up and SPF removal; double cleansing")],
     [("Melts make-up away", "a balm that softens on skin and dissolves make-up and sunscreen with minimal rubbing."),
      ("Rinses clean", "turns into a light milk with water, leaving no greasy film."),
      ("No-mess dispenser", "the twist-up design gives a hygienic, measured dose every time."),
      ("Soft, comfortable finish", "collagen and PDRN help skin feel hydrated after cleansing.")],
     [("Do I use it on wet or dry skin?", "Start on dry skin with dry hands so it can dissolve make-up, then add water to emulsify before rinsing."),
      ("Will it remove eye make-up?", "Yes, it is designed to break down make-up. Keep your eyes closed while massaging and rinse well."),
      ("Do I need a second cleanser?", "It works as the oil-based first step of a double cleanse, so following with a gentle water-based cleanser is recommended for a thorough clean.")],
     "done",
     "EAN 8809732914317 = Superdrug marketplace (EAN shown). 50ml = Superdrug + Lyko + Mirai Skin. Collagen + PDRN = Superdrug + Lyko; low-molecular collagen = Superdrug + Mirai. "
     "Melts/emulsifies into milk, removes make-up & impurities = Superdrug + Lyko + Mirai. Hydrating, non-stripping = Superdrug + Lyko + Mirai. Twist/grinder no-spatula pack = Superdrug + Lyko (Mirai mentions spatula – older pack?). "
     "How to use = Lyko + Mirai; second cleanse = Mirai. 'French' collagen origin and hypoallergenic (Superdrug only) left out. Skin type kept general (Mirai: dry/sensitive/mature). Supplier gender Unisex kept.")

# 5 ---------------------------------------------------------------- Collagen Glass Skin Mask 80ml
item("8809732914843", "Mixsoon Collagen Glass Skin Mask 80ml", "22.99", 5, "Face Mask", "80", "ml", "face-mask",
     {},
     [MX, "Unisex", "Skincare", "Face Mask", "Peel-Off Mask", "Collagen", "PDRN", "Glass Skin", "Korean Skincare"],
     ("Mixsoon Collagen Glass Skin Mask 80ml – Peel-Off Hydrating Mask",
      "Shop Mixsoon Collagen Glass Skin Mask 80ml, a peel-off mask with collagen, peptides and PDRN for a dewy glass-skin glow." + GS),
     "A peel-off mask for an instant 'glass skin' glow, packed with low-molecular collagen, hyaluronic acid, peptides and PDRN.",
     "Mixsoon Collagen Glass Skin Mask 80ml is a unisex peel-off face mask that dries into a clear film on the skin, then lifts away to reveal a smoother, more luminous complexion. "
     "The 'glass skin' in the name refers to that dewy, reflective finish: low-molecular collagen and hyaluronic acid flood the skin with hydration, while peptides and PDRN support a firmer, bouncier look. "
     "It is aimed at skin that looks dull, dry or lacking in firmness, and is ideal as a treat before an event or a weekend self-care evening.",
     [keys(("Low-molecular collagen", "helps skin look plumper and more supple."),
           ("Hyaluronic acid", "draws in moisture for an instant hydration boost."),
           ("Peptides", "support a firmer, more elastic-looking complexion."),
           ("PDRN", "included to help restore radiance and a healthy-looking glow.")),
      how("Cleanse the skin and complete your usual skincare.",
          "Apply an even layer over the face, avoiding the eyes and lips.",
          "Leave on for around 30 minutes, until it turns transparent and dry.",
          "Peel off gently from the edges and wipe away any residue.")],
     [("Brand", MX), ("Product Name", "Collagen Glass Skin Mask"), ("Product Type", "Peel-off face mask"),
      ("Volume", "80ml / 2.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dull, dry or less firm-looking skin"),
      ("Key Ingredients", "Low-molecular collagen, hyaluronic acid, peptides, PDRN"), ("Best For", "Pre-event glow and weekly pampering")],
     [("That glass-skin glow", "a dewy, luminous finish straight after peeling."),
      ("Satisfying peel-off", "dries to a clear film that lifts away in one go – no rinsing needed."),
      ("Hydration plus bounce", "collagen and hyaluronic acid hydrate while peptides support firmness."),
      ("Great pre-make-up treat", "smooths and plumps the skin ahead of a night out.")],
     [("How long do I leave it on?", "Around 30 minutes, or until the layer is transparent and completely dry. Drying time can vary with how thickly you apply it and the room's humidity."),
      ("How do I remove it?", "Once it is fully dry and transparent, peel it off slowly, starting from the edges, then wipe away any residue. No rinsing is needed."),
      ("How often should I use it?", "The brand does not set a fixed frequency; most people use peel-off masks once or twice a week. Patch test first if your skin is sensitive.")],
     "done",
     "EAN 8809732914843 = Superdrug marketplace (EAN). 80ml = Superdrug + mixsoon.us + Lila Beauty. Peel-off = Superdrug + mixsoon.us + Lila. Low-molecular collagen, hyaluronic acid, peptides, PDRN = Superdrug + mixsoon.us + Lila. "
     "Glass skin glow, hydration, elasticity/firmness = Superdrug + mixsoon.us + Lila. 30 min, avoid eyes/lips, peel from edges = mixsoon.us + Lila. Frequency not stated by brand – general wording. "
     "French collagen origin left out. Dull/dry/sagging skin = Lila; skin type not stated elsewhere. No product-form metafield (no peel-off label). Supplier gender Unisex kept.")

# 6 ---------------------------------------------------------------- Collagen Toner Pad 110 pads
item("8809732914416", "Mixsoon Collagen Toner Pad 110 Pads", "24.49", 5, "Face Toner", "", "", "face-toner",
     {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Toner Pads", "Toner", "Collagen", "PDRN", "Niacinamide", "Korean Skincare"],
     ("Mixsoon Collagen Toner Pad 110 Pads – Firming Gel Toner Pads",
      "Shop Mixsoon Collagen Toner Pad 110 Pads, gel toner pads with vegan collagen, PDRN and niacinamide for firm, bright skin." + GS),
     "Soaked gel toner pads with plant-derived collagen, seaweed PDRN and niacinamide to hydrate, firm and brighten in one swipe.",
     "Mixsoon Collagen Toner Pad 110 Pads is a jar of unisex, essence-soaked gel pads that work as a wiping toner or a quick targeted mask. "
     "The collagen here is vegan, derived from enoki mushroom, and is paired with plant-based PDRN from seaweed to support skin that looks firmer and more elastic. "
     "Niacinamide helps brighten a dull tone and adenosine targets the look of fine lines, while the soothing, fast-absorbing essence leaves skin hydrated and smooth. "
     "With 110 pads in the jar, it is an easy everyday step after cleansing.",
     [keys(("Enoki mushroom collagen", "a vegan collagen that helps skin look plumper and more elastic."),
           ("Seaweed-derived PDRN", "a plant-based PDRN included to support firmness and resilience."),
           ("Niacinamide", "helps brighten a dull, uneven-looking tone."),
           ("Adenosine", "targets the appearance of fine lines and wrinkles.")),
      how("After cleansing, take one pad from the jar with clean fingers or tweezers.",
          "Wipe gently over the face, then pat any leftover essence into the skin.",
          "For a mini mask, place pads on dry or tired areas for 5–10 minutes.",
          "Tear a pad in half to cover the cheeks, forehead or neck. Close the lid tightly and store upright.")],
     [("Brand", MX), ("Product Name", "Collagen Toner Pad"), ("Product Type", "Gel toner pads"),
      ("Quantity", "110 pads"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, combination and sensitive skin"),
      ("Key Ingredients", "Enoki mushroom collagen, seaweed PDRN, niacinamide, adenosine"), ("Best For", "Daily toning and quick spot masking, morning or evening")],
     [("Toner and mask in one", "swipe for a quick tone or leave on as a mini mask."),
      ("Vegan collagen", "plant-derived collagen from enoki mushroom rather than animal sources."),
      ("Firm and bright", "PDRN and adenosine for bounce, niacinamide for radiance."),
      ("110 generous pads", "a well-stocked jar for months of daily use.")],
     [("Is the collagen animal-derived?", "No. The collagen is vegan, derived from enoki mushroom, and the PDRN is plant-based, from seaweed."),
      ("Can I use the pads as a mask?", "Yes. Lay a pad on areas that feel dry or tired for 5–10 minutes, then pat in the remaining essence."),
      ("Can I use them morning and night?", "Yes, they are designed as a toner step after cleansing, so you can use them in the morning and/or evening before serum and moisturiser.")],
     "done",
     "EAN 8809732914416 not shown on any page read (supplier EAN). 110 pads = StyleKorean + K-Towns (+ Notino '110x'). Gel pads, wipe or mask, tear in half = StyleKorean + K-Towns. "
     "Enoki mushroom (vegan) collagen + seaweed PDRN = StyleKorean + K-Towns. Niacinamide + adenosine = StyleKorean + K-Towns + Notino. Firming/elasticity, brightening, hydration = StyleKorean + K-Towns + Notino. "
     "Skin types normal/dry/combination/sensitive = StyleKorean (+ Notino normal/dry). Hyaluronic acid in INCI (K-Towns + Notino) not featured. Volume in ml not stated by sources – supplier size blank kept. Supplier gender Unisex kept.")

# 7 ---------------------------------------------------------------- Galactomyces Ferment Essence 30ml
item("8809732913945", "Mixsoon Galactomyces Ferment Essence 30ml", "21.99", 5, "Face Toner", "30", "ml", "face-serum",
     {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Essence", "Galactomyces", "Ferment", "Brightening", "Korean Skincare", "Even Tone"],
     ("Mixsoon Galactomyces Ferment Essence 30ml – Brightening Essence",
      "Shop Mixsoon Galactomyces Ferment Essence 30ml, an essence of 100% galactomyces ferment filtrate for a brighter, even tone." + GS),
     "A pure, water-light essence of 100% galactomyces ferment filtrate for a clearer, brighter and more even-looking complexion.",
     "Mixsoon Galactomyces Ferment Essence 30ml is a unisex single-ingredient-style essence made with 100% galactomyces ferment filtrate, a yeast ferment prized in Korean skincare. "
     "That minimalist approach is the point: one well-studied ferment, delivered in a lightweight, watery texture that sinks in fast with no greasy finish. "
     "It is designed to brighten dull-looking skin, help even out the look of uneven tone and give a dewy radiance, making it an easy addition to almost any routine. "
     "The 30ml bottle is a handy size to try it or to travel with.",
     [keys(("Galactomyces ferment filtrate (100%)", "a yeast-derived ferment that helps skin look brighter, clearer and more even."),),
      how("After cleansing and toning, dispense a few drops into your palms or onto a cotton pad.",
          "Press or smooth over the whole face.",
          "Pat gently until absorbed.",
          "Follow with your serum and moisturiser.")],
     [("Brand", MX), ("Product Name", "Galactomyces Ferment Essence"), ("Product Type", "Facial essence"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredient", "100% galactomyces ferment filtrate"), ("Best For", "Daily brightening, morning and evening")],
     [("Beautifully simple", "a minimalist essence built on one hero ferment."),
      ("Lit-from-within look", "helps dull skin look brighter and more radiant."),
      ("Water-light texture", "absorbs quickly and layers under anything."),
      ("Try-me size", "a 30ml bottle that is ideal for testing or travel.")],
     [("What is galactomyces?", "It is a yeast ferment filtrate, popular in Korean skincare for helping skin look brighter, clearer and more even in tone."),
      ("Where does an essence go in my routine?", "After cleansing and toner, before serums and moisturiser."),
      ("Can sensitive skin use it?", "It is described as suitable for all skin types including sensitive skin, with a minimal formula. Patch test first, as with any new product.")],
     "done",
     "EAN 8809732913945 not shown on any page read (supplier EAN). 30ml = StyleKorean + Holiholic (+ Ulta, Dis-Chem). 100% galactomyces ferment filtrate = StyleKorean + Holiholic. "
     "Brightening, even tone = StyleKorean + Holiholic. Lightweight, fast-absorbing = StyleKorean + Holiholic. How to use after toner, before serum = Holiholic; pat in after cleansing = StyleKorean. "
     "All skin types incl. sensitive = StyleKorean. Vegan = Holiholic only – not claimed. Supplier form 'Face Toner' kept in sheet; listed under serums/essences taxonomy (hb-3-2-9-21). Supplier gender Unisex kept.")

# 8 ---------------------------------------------------------------- Galactomyces Toner 300ml
item("8809732910135", "Mixsoon Galactomyces Toner 300ml", "20.99", 5, "Face Toner", "300", "ml", "face-toner",
     {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Toner", "Galactomyces", "Ferment", "Brightening", "Korean Skincare", "Pore Care"],
     ("Mixsoon Galactomyces Toner 300ml – Brightening Ferment Toner",
      "Shop Mixsoon Galactomyces Toner 300ml, a two-way galactomyces ferment toner to brighten, even tone and refine pores." + GS),
     "A generous two-way toner built on galactomyces ferment: wipe it on for clarity or pat it in for extra moisture.",
     "Mixsoon Galactomyces Toner 300ml is a unisex facial toner centred on galactomyces ferment filtrate, keeping the ingredient list short and focused. "
     "It is designed as a two-way toner: swept over the face on a cotton pad it gently lifts away dead skin cells for a clearer-looking tone, while patted in by hand it layers in extra hydration. "
     "Used daily, it helps brighten and even out the complexion, keeps pores and excess oil in check and leaves the skin smooth and refreshed. "
     "The large 300ml bottle makes it a practical everyday staple.",
     [keys(("Galactomyces ferment filtrate", "the hero ferment, chosen to help brighten, even out tone and refine the look of pores."),
           ("Minimal formula", "a short, focused ingredient list built around one gentle key ingredient.")),
      how("After cleansing, soak a cotton pad and wipe over the face for a clarifying step.",
          "Or pour a little into your palms and pat into the skin for extra hydration.",
          "Use morning and evening before essence, serum and moisturiser.",
          "Patch test on the wrist or behind the ear before first use.")],
     [("Brand", MX), ("Product Name", "Galactomyces Toner"), ("Product Type", "Two-way facial toner"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredient", "Galactomyces ferment filtrate"), ("Best For", "Everyday brightening and pore care")],
     [("Two ways to use", "wipe for clarity, pat for moisture – adapt it to how your skin feels."),
      ("Brighter, more even look", "galactomyces helps tackle dullness and uneven tone."),
      ("Fresh, clear skin", "helps control excess oil and keep pores looking refined."),
      ("Value 300ml", "a large bottle that lasts, even with generous wiping.")],
     [("How is this different from the Galactomyces Ferment Essence?", "The toner is a large-format first step you can wipe or pat on; the essence is a smaller, concentrated step layered afterwards."),
      ("Will it exfoliate?", "Wiped on with a cotton pad it gently helps remove dead skin cells, without being a strong acid peel."),
      ("Is it suitable for oily skin?", "Yes. It is made for all skin types and is described as helping control excess sebum and unclog pores.")],
     "done",
     "EAN 8809732910135 = Superdrug marketplace (EAN) + Dodoskin (SKU). 300ml = Superdrug + Dodoskin (+ Lyko, Apotea, Vitacost). Galactomyces ferment filtrate key ingredient = Superdrug + Dodoskin (98% = Dodoskin only, not used). "
     "Two-way wipe/pat = Dodoskin; gentle exfoliation, brightening, even tone, pores, sebum, hydration = Superdrug. Wipe for clearer tone = Dodoskin. All skin types = Dodoskin. Patch test = Superdrug. "
     "Melanin claim (Superdrug) left out. Supplier gender Unisex kept.")

# 9 ---------------------------------------------------------------- Glacier Water HA Serum 300ml
item("8809732910760", "Mixsoon Glacier Water Hyaluronic Acid Serum 300ml", "25.49", 5, "Face Toner", "300", "ml", "face-serum",
     {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Serum", "Hyaluronic Acid", "Hydrating", "Glacier Water", "Korean Skincare", "Vegan"],
     ("Mixsoon Glacier Water Hyaluronic Acid Serum 300ml – Hydrating Serum",
      "Shop Mixsoon Glacier Water Hyaluronic Acid Serum 300ml, a vegan, non-sticky serum with glacier water and triple hyaluronic acid." + GS),
     "A jumbo bottle of featherlight hydration: glacier water and three types of hyaluronic acid for plump, dewy skin.",
     "Mixsoon Glacier Water Hyaluronic Acid Serum 300ml is a unisex hydrating serum in an unusually large 300ml bottle, made for anyone who likes to layer moisture generously. "
     "Glacier water forms the base, combined with a triple blend of hyaluronic acid that draws hydration into the skin's layers and helps create a protective moisture barrier on the surface. "
     "The texture is light and non-sticky, so it absorbs easily and leaves skin looking plumper and glowy. "
     "It is vegan and cruelty-free and suits all skin types, especially dry or dehydrated skin.",
     [keys(("Glacier water", "the base of the formula, for a fresh, hydrating feel."),
           ("Triple hyaluronic acid blend", "three types of hyaluronic acid to hydrate on several levels."),
           ("Sodium hyaluronate", "helps hold moisture in the skin for a plumper look.")),
      how("After cleansing and toning, dispense a little into your palm or onto a cotton pad.",
          "Smooth, wipe or press over the face.",
          "Pat gently to help absorption.",
          "Follow with your moisturiser.")],
     [("Brand", MX), ("Product Name", "Glacier Water Hyaluronic Acid Serum"), ("Product Type", "Hydrating serum"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially dry or dehydrated skin"),
      ("Key Ingredients", "Glacier water, triple hyaluronic acid"), ("Best For", "Daily layering of hydration, morning and evening")],
     [("Jumbo size", "300ml means you can be generous – even on the neck and chest."),
      ("Weightless moisture", "a light, non-sticky serum that layers under any cream."),
      ("Instant bounce", "skin looks plumper and dewier straight away."),
      ("Vegan and cruelty-free", "a clean, simple formula with a short ingredient list.")],
     [("Is it a serum or a toner?", "It is a serum, but its watery texture means it can also be patted in or wiped on with a cotton pad like a hydrating toner."),
      ("Why is the bottle so big?", "The 300ml size is designed for generous, everyday layering, so you never need to ration it."),
      ("Can oily skin use it?", "Yes. It is lightweight and non-sticky and is suitable for all skin types, adding moisture without heaviness.")],
     "done",
     "EAN 8809732910760 = Pureseoul UK (barcode shown). 300ml serum = Beauty Bay + Pureseoul (+ Sephora UK, Superdrug). INCI aqua, glacier water, butylene glycol, 1,2-hexanediol, sodium hyaluronate = Beauty Bay + Pureseoul. "
     "Triple/three HA types, moisture barrier = Beauty Bay + Pureseoul. Vegan + cruelty-free = Beauty Bay + Pureseoul. Light, non-sticky = Beauty Bay + Pureseoul. All skin types, dry/dehydrated = Pureseoul. "
     "How to use (palm or cotton pad, wipe or pat) = Beauty Bay + Pureseoul. Supplier form 'Face Toner' kept in sheet; listed under serum taxonomy. Supplier gender Unisex kept.")

# 10 --------------------------------------------------------------- H.C.T. Bubble Cleanser 150ml
item("8809732911613", "Mixsoon H.C.T. Bubble Cleanser 150ml", "23.49", 3, "Cleansing Mousse", "150", "ml", "face-cleanser",
     {"product-form": ["Foam"]},
     [MX, "Unisex", "Skincare", "Cleanser", "Foaming Cleanser", "Bubble Cleanser", "Korean Skincare", "Sensitive Skin"],
     ("Mixsoon H.C.T. Bubble Cleanser 150ml – Foaming Face Cleanser",
      "Shop Mixsoon H.C.T. Bubble Cleanser 150ml, an airy foaming face wash that deep cleans pores without stripping skin." + GS),
     "An airy, bubbling face wash that lifts away oil and impurities from pores while keeping skin soft and balanced.",
     "Mixsoon H.C.T. Bubble Cleanser 150ml is a unisex foaming face cleanser that turns into a rich, airy lather to deep-clean the skin and pores. "
     "The bubbles help draw out impurities, excess oil and leftover make-up, while the formula is designed to be gentle and to respect the skin's natural moisture balance, so skin feels fresh rather than tight. "
     "It is suitable for everyday use on all skin types and is pitched especially at sensitive, easily irritated or blemish-prone skin.",
     [("Texture and Formula", "<p>A rich, airy, creamy foam designed for deep pore cleansing with a gentle, non-stripping finish.</p>"),
      how("Dispense an appropriate amount into your hands.",
          "Massage over the whole face, letting the bubbles work into the pores.",
          "Rinse thoroughly with lukewarm water.",
          "Patch test on the wrist or behind the ear before first use.")],
     [("Brand", MX), ("Product Name", "H.C.T. Bubble Cleanser"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially sensitive or blemish-prone skin"),
      ("Best For", "Daily cleansing, morning and evening")],
     [("Bubble-powered cleansing", "a lively foam that reaches into pores to lift oil and impurities."),
      ("Gentle on skin", "cleans thoroughly without leaving the face tight or stripped."),
      ("Fresh, balanced finish", "skin feels clean, soft and comfortable after rinsing."),
      ("Easy everyday step", "a quick, pleasant cleanse for morning and night.")],
     [("Can I use it to remove make-up?", "It helps remove light make-up and impurities. For heavy or waterproof make-up, use an oil or balm cleanser first and follow with this foam."),
      ("Is it suitable for sensitive skin?", "Yes, it is described as gentle and especially suited to sensitive or easily irritated skin. Patch test first."),
      ("Is it good for oily or blemish-prone skin?", "Its deep-cleansing foam is designed to remove excess oil and minimise the look of pores, which makes it a good fit for oilier and blemish-prone skin.")],
     "needs-review",
     "NEEDS REVIEW: key ingredients only confirmed by one page – Superdrug marketplace INCI lists salicylic acid (5,000ppm), tea tree, houttuynia (heartleaf) and centella extracts and citric acid (AHA/BHA); Dodoskin lists no ingredients and a second ingredient page could not be read (web-fetch limit). "
     "Ingredients and the meaning of 'H.C.T.' left out of the copy – please confirm from the pack and add a Key Ingredients section. "
     "EAN 8809732911613 = Superdrug marketplace. 150ml = Superdrug + Dodoskin (+ Lyko, Vitacost). Foaming bubble cleanser = Superdrug + Dodoskin. Deep cleansing, removes impurities/oil = Superdrug + Dodoskin. "
     "Sensitive skin = Superdrug + Dodoskin; acne-prone = Superdrug + Little Wonderland (search snippet). How to use: lather in hands, massage, rinse lukewarm = Superdrug + Dodoskin. Supplier gender Unisex kept.")

write_outputs(OUT)
