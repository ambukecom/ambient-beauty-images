import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c30"

def item(bc, title, gender, price, qty, form, size, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor="Revox", type="Skincare", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=GPC["skin-care"], tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
RV = "Revox B77"
LIQ = {"product-form": ["Liquid"]}

# ---------------------------------------------------------------- 1 Hyaluronic Acid 5%
item("5060565101357", "Revox B77 Just Hyaluronic Acid 5% Hydrating Fluid 30ml", "Unisex", "16.49", 5, "Face Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "Hyaluronic Acid", "Hydrating", "Revox B77 Just", "Fragrance-Free", "Vegan"],
     ("Revox B77 Just Hyaluronic Acid 5% Hydrating Fluid 30ml – Face Serum",
      "Shop Revox B77 Just Hyaluronic Acid 5% Hydrating Fluid 30ml, a light, fragrance-free face serum with panthenol for plump, hydrated skin. Vegan."),
     "A featherlight, water-based hydrating fluid that floods thirsty skin with moisture – hyaluronic acid and provitamin B5 in a fragrance-free formula.",
     "Revox B77 Just Hyaluronic Acid 5% Hydrating Fluid 30ml is a unisex face and neck serum for all skin types, and especially for dry or dehydrated skin. "
     "Its light, quickly absorbed texture helps the skin hold on to moisture, so it looks plumper, smoother and more supple through the day, softening the look of fine lines caused by dryness. "
     "Sodium hyaluronate does the hydrating, while panthenol (provitamin B5) helps the skin feel calm and comfortable. "
     "The formula is oil-free, alcohol-free, silicone-free and fragrance-free, vegan and dermatologically tested.",
     [keys(("Hyaluronic acid (sodium hyaluronate)", "a humectant that attracts and holds water in the skin for a plumper, hydrated look."),
           ("Panthenol (provitamin B5)", "helps soothe and soften the skin.")),
      how("Apply 4–5 drops to cleansed skin of the face and neck, morning and/or evening.",
          "Massage gently until absorbed and let it dry before the next step.",
          "Follow with a moisturiser to seal in hydration.",
          "Do a sensitivity test before first use; stop if discomfort occurs.")],
     [("Brand", RV), ("Product Name", "Just Hyaluronic Acid 5% Hydrating Fluid"), ("Product Type", "Hydrating face and neck serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry or dehydrated skin"),
      ("Key Ingredients", "Sodium hyaluronate, panthenol"), ("Free From", "Fragrance, oil, alcohol, silicone, gluten; vegan and cruelty-free"),
      ("Best For", "Daily hydration, morning or evening")],
     [("Instant comfort", "a watery fluid that sinks in quickly and leaves no sticky film."),
      ("Plays well with others", "a simple, single-focus hydrator that layers easily under creams, oils and SPF."),
      ("Kind formula", "fragrance-free, oil-free and alcohol-free – a calm choice for sensitive routines."),
      ("Everyday value", "a full 30ml dropper bottle of a hard-working hydration basic.")],
     [("Can I use it with acids or retinol?", "Yes. Hyaluronic acid is a gentle hydrator and is often used alongside exfoliants or retinoids to keep skin comfortable. Revox advises not layering it with other Revox B77 hyaluronic acid products at the same time."),
      ("Should I apply it to damp or dry skin?", "Revox suggests applying it to cleansed skin, and notes it works well on slightly damp skin. Always follow with a moisturiser to lock the hydration in."),
      ("Is it suitable for oily skin?", "Yes. It is oil-free and lightweight, so it hydrates without adding grease – dehydrated oily skin often benefits most.")],
     "done",
     "EAN 5060565101357 = Notino UK RVX02590 (EAN in image paths). 30ml water-based hydrating fluid, sodium hyaluronate + panthenol, full INCI, all/dry skin, vegan, fragrance/oil/alcohol/silicone-free, 4–5 drops AM/PM = revoxb77.com + Notino UK; Cosmetify (lightweight, plumps, fine lines). "
     "Brand: do not combine with other Revox HA products; sensitivity test. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Mandelic Acid 10% + HA
item("5060565103887", "Revox B77 Just Mandelic Acid 10% + HA Mild Exfoliator 30ml", "Unisex", "16.49", 5, "Face Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "Mandelic Acid", "AHA", "Exfoliator", "Revox B77 Just", "Sensitive Skin"],
     ("Revox B77 Just Mandelic Acid 10% + HA Mild Exfoliator 30ml – AHA Serum",
      "Shop Revox B77 Just Mandelic Acid 10% + HA 30ml, a gentle AHA exfoliating serum that smooths rough texture and pores, suited to sensitive skin."),
     "A gentle overnight exfoliator for smoother, brighter-looking skin – mandelic acid AHA balanced with hydrating hyaluronic acid.",
     "Revox B77 Just Mandelic Acid 10% + HA Mild Exfoliator 30ml is a unisex leave-on exfoliating serum for the face and neck, suitable for all skin types including sensitive and acne-prone skin. "
     "Mandelic acid is an alpha hydroxy acid with a larger molecule than glycolic acid, so it works more gently, loosening dead skin cells to reveal a smoother, more even surface. "
     "Used regularly, it helps refine the look of rough texture, enlarged pores and fine lines, while sodium hyaluronate keeps the skin hydrated. "
     "The pH 4 formula is fragrance-free, oil-free, alcohol-free and vegan.",
     [keys(("Mandelic acid 10% (AHA)", "a gentle alpha hydroxy acid that lifts away dead skin cells."),
           ("Sodium hyaluronate", "hydrates to help keep skin comfortable while it exfoliates.")),
      how("Use in the evening, 1–3 times a week, on clean, completely dry skin.",
          "Apply 2–4 drops to the face and neck, avoiding the eye area.",
          "Let it dry, then follow with moisturiser or oil.",
          "Do not combine with other exfoliating acids or retinoids, and do not use on irritated, sunburnt or damaged skin.",
          "Use sun protection during use and for a week afterwards. Patch test 24 hours before first use; rinse off if it stings or burns.")],
     [("Brand", RV), ("Product Name", "Just Mandelic Acid 10% + HA"), ("Product Type", "Mild exfoliating serum (AHA)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive and acne-prone"),
      ("Key Ingredients", "Mandelic acid 10%, sodium hyaluronate"), ("pH", "4"),
      ("Best For", "Evening exfoliation 1–3 times a week for rough texture and dullness")],
     [("Exfoliation without the drama", "mandelic acid is a gentler AHA – a good first acid for sensitive skin."),
      ("Smoother by morning", "used at night, it helps skin feel softer and look more even when you wake."),
      ("Pore and texture refiner", "helps the look of rough patches and enlarged pores."),
      ("Hydration built in", "hyaluronic acid helps balance the exfoliating step.")],
     [("How is mandelic acid different from glycolic acid?", "Both are AHAs, but mandelic acid has a larger molecule, so it penetrates more slowly and is generally gentler – which is why it suits sensitive skin."),
      ("How often should I use it?", "Start once a week in the evening and build up to a maximum of three times a week as your skin gets used to it."),
      ("Do I need sunscreen with it?", "Yes. AHAs make skin more sensitive to the sun, so use SPF every day while using it and for a week after you stop.")],
     "done",
     "EAN 5060565103887 not found online (no page shows it) – identity clear from name. 30ml, mandelic acid + sodium hyaluronate, pH 4, all/sensitive/acne-prone, 2–4 drops PM 1–3x/week, texture/pores/fine lines, sun protection, no other acids/retinoids = revoxb77.com + Cosmetify. "
     "Gentler than glycolic = brand. Vegan/fragrance/alcohol-free = brand. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Niacinamide 10%
item("5060565101364", "Revox B77 Just Niacinamide 10% Daily Moisturiser 30ml", "Unisex", "16.49", 5, "Face Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "Niacinamide", "Vitamin B3", "Blemish-Prone", "Revox B77 Just", "Vegan"],
     ("Revox B77 Just Niacinamide 10% Daily Moisturiser 30ml – Face Serum",
      "Shop Revox B77 Just Niacinamide 10% Daily Moisturiser 30ml, a light vitamin B3 and zinc serum that helps reduce blemishes and smooth texture."),
     "A light, everyday vitamin B3 serum that helps calm the look of blemishes and smooth uneven texture, with a touch of zinc.",
     "Revox B77 Just Niacinamide 10% Daily Moisturiser 30ml is a unisex face and neck serum for all skin types, aimed at rough texture, dryness and blemishes. "
     "Niacinamide, a form of vitamin B3, helps reduce the appearance of imperfections, refine the complexion and support the skin barrier against moisture loss and everyday pollutants. "
     "Zinc citrate sits alongside it in a light, fast-drying formula that can be used morning and night. "
     "It is fragrance-free, oil-free, alcohol-free, silicone-free, vegan and dermatologically tested.",
     [keys(("Niacinamide 10% (vitamin B3)", "helps reduce the look of blemishes, smooth texture and strengthen the skin barrier."),
           ("Zinc citrate", "complements niacinamide in blemish-prone routines.")),
      how("Apply 4–5 drops to cleansed, completely dry skin of the face and neck, morning and/or evening.",
          "Massage until absorbed and let it dry before the next product.",
          "Use before moisturisers and facial oils.",
          "Do a sensitivity test before first use; stop if discomfort occurs.")],
     [("Brand", RV), ("Product Name", "Just Niacinamide 10%"), ("Product Type", "Daily niacinamide face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; blemish-prone, rough or dry skin"),
      ("Key Ingredients", "Niacinamide 10%, zinc citrate"), ("pH", "6"), ("Best For", "Twice-daily use for clearer, smoother-looking skin")],
     [("A true all-rounder", "one serum for blemishes, uneven texture and a stronger-feeling barrier."),
      ("Morning and night", "light enough to wear under SPF and make-up as well as at bedtime."),
      ("No fuss formula", "fragrance-free, oil-free and alcohol-free, with a short ingredient list."),
      ("Easy to layer", "dries down quickly so the rest of your routine goes on smoothly.")],
     [("Can I use niacinamide with vitamin C?", "Many routines combine them. If your skin is sensitive, try using them at different times of day – for example vitamin C in the morning and niacinamide at night."),
      ("Is 10% niacinamide too strong for sensitive skin?", "It is designed for all skin types, but because 10% is a concentrated level, patch test first and start once a day before moving to twice daily."),
      ("Why is it called a daily moisturiser?", "Revox describes it as a daily hydrator: it helps prevent moisture loss, but it is a serum, so follow with your usual cream if your skin is dry.")],
     "done",
     "EAN 5060565101364 = Notino UK RVX02586 (EAN in image paths). 30ml, niacinamide 10% + zinc citrate (identical INCI), all skin types, blemishes/texture/barrier, 4–5 drops AM/PM, vegan, dermatologically tested = revoxb77.com + Notino UK. "
     "pH 6 + fragrance/oil/alcohol/silicone-free = brand. Vitamin C pairing advice is general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Peptides 10%
item("5060565101371", "Revox B77 Just Peptides 10% Multi-Cocktail Serum 30ml", "Unisex", "16.49", 5, "Face Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "Peptides", "Anti-Ageing", "Firming", "Revox B77 Just", "Mature Skin"],
     ("Revox B77 Just Peptides 10% Multi-Cocktail Serum 30ml – Firming Serum",
      "Shop Revox B77 Just Peptides 10% Multi-Cocktail Serum 30ml, a light firming face serum with peptides and hyaluronic acid, ideal for mature skin."),
     "A lightweight firming serum with a cocktail of peptides, hyaluronic acid and amino acids to target wrinkles and lost elasticity.",
     "Revox B77 Just Peptides 10% Multi-Cocktail Serum 30ml is a unisex face and neck serum for all skin types, especially mature skin showing wrinkles and a loss of firmness. "
     "Palmitoyl tripeptide-1 and palmitoyl tetrapeptide-7 are signal peptides that support the skin's own collagen and elastin, helping to minimise the look of wrinkles over time. "
     "Sodium hyaluronate adds hydration, while amino acids such as arginine, serine and proline and a hydrolysed vegetable protein round out the 'multi-cocktail'. "
     "The light, quickly absorbed formula is fragrance-free, oil-free, alcohol-free and vegan.",
     [keys(("Palmitoyl tripeptide-1 and palmitoyl tetrapeptide-7", "peptides that help support collagen and elastin for firmer-looking skin."),
           ("Sodium hyaluronate", "hydrates and plumps."),
           ("Arginine, serine and proline", "amino acids that help condition the skin."),
           ("Hydrolysed vegetable protein", "helps leave skin feeling smooth.")),
      how("Apply 4–5 drops to cleansed skin of the face and neck, morning and/or evening.",
          "Massage until absorbed and let it dry before the next product.",
          "Do not combine with Revox B77 Just Vitamin C 20% or direct acids, which may reduce its effect and irritate.",
          "Do a sensitivity test before first use; stop if discomfort occurs.")],
     [("Brand", RV), ("Product Name", "Just Peptides 10% Multi-Cocktail Serum"), ("Product Type", "Firming peptide face and neck serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially mature skin"),
      ("Key Ingredients", "Palmitoyl tripeptide-1, palmitoyl tetrapeptide-7, sodium hyaluronate, arginine"), ("pH", "5.5"),
      ("Best For", "Daily anti-ageing care, morning and/or evening")],
     [("Peptide power, simply", "two well-known signal peptides in one easy daily step."),
      ("Firmness focus", "targets wrinkles and the loss of elasticity that comes with time."),
      ("Light as water", "absorbs quickly with no residue, so it fits under any moisturiser."),
      ("Neck included", "made for the face and neck, where firmness is often first to go.")],
     [("Can I use peptides with retinol?", "Revox's main caution is against using it with vitamin C 20% and direct acids. Peptides are generally comfortable alongside retinoids – if you combine them, introduce slowly and patch test."),
      ("When will I see results?", "Peptides work gradually by supporting the skin's own collagen and elastin, so consistent daily use over several weeks is key."),
      ("Is it only for mature skin?", "No. It suits all skin types, though it is especially aimed at skin showing wrinkles or loss of firmness – it can also be used as a preventative step.")],
     "done",
     "EAN 5060565101371 not found online – identity clear from name. 30ml multi-cocktail serum, palmitoyl tripeptide-1 + tetrapeptide-7, sodium hyaluronate, arginine, hydrolysed vegetable protein, collagen/elastin, wrinkles/firmness, mature skin, AM/PM, no vitamin C 20%/acids = revoxb77.com + Cosmetify. "
     "Full INCI (serine, proline), pH 5.5, fragrance/oil/alcohol-free, vegan = brand. Retinol FAQ is general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Retinol Toner 250ml
item("5060565105928", "Revox B77 Just Retinol Rejuvenating Toner 250ml", "Unisex", "16.49", 5, "Face Toner", "250", "face-toner", LIQ,
     ["Revox", "Unisex", "Skincare", "Toner", "Retinol", "Anti-Ageing", "Revox B77 Just", "Mature Skin", "Alcohol-Free"],
     ("Revox B77 Just Retinol Rejuvenating Toner 250ml – Anti-Ageing Toner",
      "Shop Revox B77 Just Retinol Rejuvenating Toner 250ml, an alcohol-free toner with retinyl palmitate, hyaluronic acid and rosemary for mature skin."),
     "An alcohol-free daily toner that clears away residue and gives skin a gentle dose of retinol, with hyaluronic acid, jasmine and rosemary.",
     "Revox B77 Just Retinol Rejuvenating Toner 250ml is a unisex face and neck toner for all skin types, especially mature and acne-prone skin. "
     "Swept on after cleansing, it removes lingering impurities and oil build-up and leaves skin fresh and prepared for serums. "
     "Its retinol, in the form of retinyl palmitate (vitamin A palmitate), supports skin renewal to help with fine lines, dark spots and blemishes, while sodium hyaluronate and panthenol hydrate and soothe, and jasmine flower extract and rosemary leaf oil complete the blend. "
     "The pH 5.5 formula is alcohol-free, silicone-free and vegan.",
     [keys(("Retinyl palmitate (vitamin A)", "a gentle retinol derivative that supports skin renewal."),
           ("Sodium hyaluronate", "adds hydration."),
           ("Panthenol", "helps soothe and soften."),
           ("Rosemary leaf oil and jasmine flower extract", "botanicals that help balance and refresh the skin.")),
      how("After cleansing, soak a cotton pad and sweep over clean, dry face and neck, avoiding the eye area.",
          "Use morning and/or evening; no need to rinse.",
          "Do not combine with direct exfoliating acids.",
          "Apply a high-SPF sunscreen during the day. Do a sensitivity test before first use; if irritation occurs, rinse and stop use.")],
     [("Brand", RV), ("Product Name", "Just Retinol Rejuvenating Toner"), ("Product Type", "Retinol face toner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially mature and acne-prone skin"),
      ("Key Ingredients", "Retinyl palmitate, sodium hyaluronate, panthenol, rosemary leaf oil, jasmine flower extract"), ("pH", "5.5"),
      ("Best For", "Daily toning with a gentle retinol boost")],
     [("Retinol made easy", "a gentle vitamin A step that slots into your routine with a cotton pad."),
      ("Fresh, clean finish", "lifts the last traces of cleanser, oil and grime."),
      ("Alcohol-free", "tones without the tight, stripped feeling."),
      ("Big 250ml bottle", "plenty for daily use, morning and evening.")],
     [("Is this toner strong enough to replace a retinol serum?", "It uses retinyl palmitate, a gentle form of vitamin A, so it is a softer daily boost rather than a high-strength treatment – ideal for beginners or for layering under other care."),
      ("Can I use it in the morning?", "Yes, morning and/or evening – but always follow with a high-SPF sunscreen in the daytime."),
      ("Can I use it with AHA or BHA exfoliants?", "Revox advises not combining it with direct exfoliating acids. Use them on different evenings if you want both.")],
     "done",
     "EAN 5060565105928 = Notino IE RVX02628 (EAN in image paths). 250ml, retinyl palmitate, sodium hyaluronate, panthenol, rosemary, jasmine (full INCI), all skin/mature, cotton pad AM/PM no rinse, SPF in day, alcohol-free, silicone-free, vegan = revoxb77.com + Notino IE. "
     "Brand: mature + acne-prone skin, pH 5.5, no direct acids. Retinol % not stated anywhere – not claimed. 250ml = 8.5 fl oz (brand page says 10.56 fl oz, apparently an error). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Eye Care Fluid
item("5060565103429", "Revox B77 Just Rose Water Avocado Oil Eye Care Fluid 30ml", "Unisex", "16.49", 5, "Eyelash Serum", "30", "eye-cream", {"product-form": ["Lotion"]},
     ["Revox", "Unisex", "Skincare", "Eye Care", "Rose Water", "Avocado Oil", "Dark Circles", "Revox B77 Just", "Vegan"],
     ("Revox B77 Just Rose Water Avocado Oil Eye Care Fluid 30ml – Eye Fluid",
      "Shop Revox B77 Just Rose Water Avocado Oil Eye Care Fluid 30ml, a light eye fluid with shea butter and almond oil for dark circles and puffiness."),
     "A light, soothing eye fluid that hydrates the delicate under-eye area – rose water and avocado oil with sweet almond oil and shea butter.",
     "Revox B77 Just Rose Water Avocado Oil Eye Care Fluid 30ml is a unisex eye contour fluid for all skin types, made for tired, dull or dehydrated skin around the eyes. "
     "Lighter than a traditional eye cream, it hydrates deeply and helps reduce the look of puffiness, dark circles and fine lines, leaving the area looking fresher and more rested. "
     "Rose water soothes, while avocado oil, sweet almond oil and shea butter nourish and soften. "
     "It is fragrance-free, alcohol-free, silicone-free, vegan and dermatologically tested.",
     [keys(("Rose flower water", "helps soothe and refresh."),
           ("Avocado oil", "a nourishing plant oil for soft, supple skin."),
           ("Sweet almond oil", "helps soften and smooth."),
           ("Shea butter", "cushions and moisturises the delicate eye area.")),
      how("Use morning and night on cleansed skin.",
          "Gently pat a small amount around the eye contour until absorbed.",
          "Its light texture sits well under concealer in the morning.",
          "Stop use if discomfort occurs.")],
     [("Brand", RV), ("Product Name", "Just Rose Water Avocado Oil Eye Care Fluid"), ("Product Type", "Eye contour fluid"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; tired, dull or dehydrated eye area"),
      ("Key Ingredients", "Rose water, avocado oil, sweet almond oil, shea butter"), ("pH", "5.5"),
      ("Best For", "Daily morning and evening eye care")],
     [("Wake-up look", "helps the eye area look less puffy and more rested."),
      ("Light but nourishing", "a fluid texture with plant oils and shea butter – comfortable all day."),
      ("Make-up friendly", "absorbs quickly, so concealer goes on smoothly."),
      ("Generous size", "30ml is a lot of eye care for the price.")],
     [("Is it an eye cream or a serum?", "It is a light eye fluid – lighter than Revox's Eye Care Cream, which makes it especially comfortable for daytime use."),
      ("Will it help dark circles?", "It hydrates and helps reduce the look of dark circles and puffiness caused by tiredness and dryness. Circles that are genetic or pigment-related may only soften slightly."),
      ("Can I use it on my eyelashes?", "No – it is made for the skin around the eyes, not as a lash serum. Pat it onto the eye contour and keep it out of the eyes.")],
     "done",
     "EAN 5060565103429 not found online – identity clear from name. 30ml eye contour fluid, rose water, avocado oil, almond oil, shea butter, all skin types, dark circles/puffiness/fine lines, AM/PM pat around eye contour, vegan = revoxb77.com + Notino UK. "
     "Full INCI, pH 5.5, fragrance/alcohol/silicone-free, lighter than Eye Care Cream = brand. Supplier form 'Eyelash Serum' is wrong (it is an eye contour fluid, not a lash serum) – kept in sheet column G, please correct if needed. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Salicylic Acid 2%
item("5060565101395", "Revox B77 Just Salicylic Acid 2% Peeling Solution 30ml", "Unisex", "16.49", 5, "Face Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "Salicylic Acid", "BHA", "Oily Skin", "Revox B77 Just", "Blemish-Prone"],
     ("Revox B77 Just Salicylic Acid 2% Peeling Solution 30ml – BHA Exfoliant",
      "Shop Revox B77 Just Salicylic Acid 2% Peeling Solution 30ml, a BHA exfoliant that clears dead skin and excess oil for oily and blemish-prone skin."),
     "A clarifying BHA treatment that works inside pores – salicylic acid to lift dead skin cells and excess oil for fresher, clearer-looking skin.",
     "Revox B77 Just Salicylic Acid 2% Peeling Solution 30ml is a unisex evening exfoliant for oily, combination and acne-prone skin. "
     "Salicylic acid is a beta hydroxy acid that is oil-soluble, so it can work into pores to clear away dead skin cells and excess sebum that lead to congestion and breakouts. "
     "With regular use, skin looks smoother, fresher and more even in tone. "
     "The single-active, pH 4 formula is fragrance-free, oil-free, alcohol-free, silicone-free, vegan and dermatologically tested.",
     [keys(("Salicylic acid 2% (BHA)", "an oil-soluble exfoliant that helps unclog pores and regulate excess oil.")),
      how("Use in the evening, 1–3 times a week, on clean, completely dry skin.",
          "Apply 4–5 drops, avoiding the eye area, and massage gently until absorbed.",
          "Let it dry, then follow with a hydrating serum or moisturiser.",
          "Do not combine with other exfoliating acids or retinoids, and do not use on sensitive, peeling, irritated, sunburnt or damaged skin.",
          "Use sunscreen and avoid direct sun. Patch test inside the elbow for 24 hours first; rinse with plenty of water if it stings or burns.")],
     [("Brand", RV), ("Product Name", "Just Salicylic Acid 2%"), ("Product Type", "BHA peeling solution"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and acne-prone skin"),
      ("Key Ingredients", "Salicylic acid 2%"), ("pH", "4"), ("Best For", "Evening exfoliation 1–3 times a week for congested skin")],
     [("Goes where breakouts start", "oil-soluble BHA reaches into pores rather than just the surface."),
      ("Shine control", "helps tackle excess sebum on oily T-zones."),
      ("Straightforward", "one active ingredient, no fragrance, no oils."),
      ("Pairs nicely", "follow with Revox B77 Just Hyaluronic Acid 5% to keep skin hydrated.")],
     [("Is it suitable for sensitive skin?", "It is made for oily, combination and acne-prone skin. Revox advises against using it on sensitive, peeling or damaged skin, so a gentler option such as mandelic acid may suit sensitive skin better."),
      ("Can I use it every night?", "Revox recommends 1–3 times a week in the evening. Start slowly and increase only if your skin tolerates it."),
      ("Can I use it with niacinamide?", "Yes – niacinamide is not an exfoliating acid, so it can be used in the same routine. Just avoid other AHAs, BHAs and retinoids on the same night.")],
     "done",
     "EAN 5060565101395 = Notino IE RVX02598 (EAN in image paths). 30ml, salicylic acid 2% single active (identical INCI), oily/combination/acne-prone, 4–5 drops PM, silicone-free, vegan, dermatologically tested = revoxb77.com + Notino IE. "
     "1–3x/week, pH 4, warnings (no other acids/retinoids, not on sensitive/damaged skin, sunscreen, elbow patch test), pair with HA 5% = brand. Niacinamide FAQ is general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Squalane Cleanser
item("5060565103818", "Revox B77 Just Squalane Cleanser Facial Impurities & Makeup Remover 30ml", "Unisex", "16.49", 5, "Face Wash", "30", "face-cleanser", {},
     ["Revox", "Unisex", "Skincare", "Cleanser", "Makeup Remover", "Squalane", "Double Cleanse", "Revox B77 Just", "Vegan"],
     ("Revox B77 Just Squalane Cleanser & Makeup Remover 30ml – Face Cleanser",
      "Shop Revox B77 Just Squalane Cleanser 30ml, a gentle melting makeup remover with squalane and fruit juices that cleanses without drying. Vegan."),
     "A gentle, melting first-step cleanser that dissolves make-up, SPF and grime – squalane and glycerin with apple, lime and kiwi juices.",
     "Revox B77 Just Squalane Cleanser Facial Impurities & Makeup Remover 30ml is a unisex face cleanser for all skin types, including dry, dehydrated and sensitive skin and sensitive eyes. "
     "Its melting formula breaks down make-up, sunscreen, daily oil and dirt, then rinses away without leaving the skin tight or dry, making it an ideal first step in a double cleanse. "
     "Squalane helps lock moisture into the skin, glycerin hydrates, and apple, lime and kiwi juices add a fresh touch. "
     "It is fragrance-free, alcohol-free, vegan and dermatologically tested.",
     [keys(("Squalane", "a lightweight emollient that helps keep skin soft and hydrated."),
           ("Glycerin", "draws moisture into the skin."),
           ("Apple, lime and kiwi fruit juices", "fruit extracts that refresh the skin.")),
      how("Warm a small amount between your palms.",
          "Massage onto dry skin for about a minute, avoiding direct contact with the eyes.",
          "Rinse thoroughly with lukewarm water.",
          "For oily skin, follow with a second, water-based cleanser. Do a sensitivity test before first use.")],
     [("Brand", RV), ("Product Name", "Just Squalane Cleanser"), ("Product Type", "Makeup-removing facial cleanser"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dry, dehydrated and sensitive skin"),
      ("Key Ingredients", "Squalane, glycerin, apple, lime and kiwi juices"), ("pH", "6"),
      ("Best For", "Evening make-up and SPF removal; first step of a double cleanse")],
     [("Melts it all away", "lifts make-up, sunscreen and the day's grime in one massage."),
      ("Soft, not stripped", "squalane and glycerin leave skin comfortable after rinsing."),
      ("Double-cleanse ready", "the perfect first step before your usual face wash."),
      ("Travel friendly", "a compact 30ml size for the wash bag.")],
     [("Does it remove waterproof make-up?", "It is designed to break down make-up, SPF and oil on dry skin. For heavy waterproof mascara, give it a little extra massage time and rinse well."),
      ("Is it suitable for oily skin?", "Yes – Revox suggests oily skin follows it with a second, water-based cleanser for a thorough double cleanse."),
      ("Can I use it around the eyes?", "It is suitable for sensitive eyes, but avoid getting it directly in the eyes and rinse carefully.")],
     "done",
     "EAN 5060565103818 = Notino UK RVX02626 (EAN in image paths). 30ml makeup-removing cleanser, squalane, glycerin, apple/lime/kiwi juices (identical INCI), sensitive/all/dry skin, massage on dry skin then rinse, vegan, alcohol-free = revoxb77.com + Notino UK. "
     "Melting formula, double cleanse, sensitive eyes, pH 6, fragrance-free = brand. NOT silicone-free (contains dimethicone crosspolymer) – no such claim made. Notino calls it a 'cleansing balm', brand says melting formula – product-form metafield left empty. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Antioxidant Serum SPF30+
item("5060565106949", "Revox B77 Just Antioxidant Serum SPF30+ 30ml", "Unisex", "17.49", 5, "Anti-Ageing Serum", "30", "face-serum", LIQ,
     ["Revox", "Unisex", "Skincare", "Face Serum", "SPF30", "Antioxidant", "Vitamin E", "Revox B77 Just", "Day Serum"],
     ("Revox B77 Just Antioxidant Serum SPF30+ 30ml – Brightening Day Serum",
      "Shop Revox B77 Just Antioxidant Serum SPF30+ 30ml, a brightening morning serum with vitamin E and vitamin C esters plus SPF30+ UV filters for the face."),
     "A brightening morning serum with built-in SPF30+ – vitamin E and vitamin C esters to help defend against free radicals and pollution.",
     "Revox B77 Just Antioxidant Serum SPF30+ 30ml is a unisex face and neck serum for the morning, suited to normal, dry, dehydrated and mature skin. "
     "It combines SPF30+ UV filters with vitamin E (tocopheryl acetate) and two vitamin C esters, ascorbyl tetraisopalmitate and tetrahexyldecyl ascorbate, to help shield skin from environmental aggressors and revive a natural glow. "
     "The water-free formula targets fine lines, pigmentation and dryness, and is designed to go under your sunscreen or make-up rather than replace a dedicated sunscreen. "
     "It is oil-free, alcohol-free, silicone-free and vegan; it does contain fragrance.",
     [keys(("UV filters (SPF30+)", "including ethylhexyl salicylate, butyl methoxydibenzoylmethane and terephthalylidene dicamphor sulfonic acid."),
           ("Vitamin E (tocopheryl acetate)", "an antioxidant that helps protect against free radicals."),
           ("Vitamin C esters", "ascorbyl tetraisopalmitate and tetrahexyldecyl ascorbate, for a brighter-looking complexion.")),
      how("Every morning, apply 4–5 drops to the face and neck after water-based products, avoiding the eye area.",
          "Massage until absorbed.",
          "Finish with your sunscreen; make-up can go on top.",
          "Do not combine with exfoliating acids. Avoid midday sun and long exposure. Do a sensitivity test before first use.")],
     [("Brand", RV), ("Product Name", "Just Antioxidant Serum SPF30+"), ("Product Type", "Antioxidant day serum with SPF30+"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, dehydrated and mature skin"),
      ("Key Ingredients", "SPF30+ UV filters, vitamin E, vitamin C esters"), ("Best For", "Morning brightening and environmental defence")],
     [("Two jobs in one", "antioxidant care and an extra layer of UV defence in a single morning step."),
      ("Glow getter", "vitamin C esters and vitamin E help skin look brighter and more radiant."),
      ("Make-up base", "slips on smoothly before sunscreen and foundation."),
      ("City-ready", "helps shield skin from pollution and everyday aggressors.")],
     [("Can I use this instead of sunscreen?", "No. Revox says it is not intended to be used as a sunscreen on its own – apply it first, then finish with your usual SPF for proper protection."),
      ("Does it contain vitamin C?", "Yes, in the form of two oil-soluble vitamin C esters (ascorbyl tetraisopalmitate and tetrahexyldecyl ascorbate), alongside vitamin E."),
      ("Is it fragrance-free?", "No – it contains fragrance (parfum), so patch test first if your skin is reactive to scented products.")],
     "done",
     "EAN 5060565106949 = Galaxus DE (GTIN shown). 30ml, SPF30+, UV filters (ethylhexyl salicylate, butyl methoxydibenzoylmethane, terephthalylidene dicamphor sulfonic acid), contains fragrance = revoxb77.com + Galaxus + Cosmetify; vitamin E = brand + Cosmetify. "
     "Vitamin C esters (INCI), morning use 4–5 drops then sunscreen, 'not intended as sunscreen', dry/mature/normal skin, fine lines/pigmentation, vegan, oil/alcohol/silicone-free = brand. Galaxus lists gender Women – supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
