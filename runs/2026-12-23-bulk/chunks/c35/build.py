import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SP, S1 = "Skin Proud", "SKIN1004"
SP_SRC = ("Superdrug marketplace copy (Beauté Focus) names extra ingredients (aloe/niacinamide) that are not in the Beauty Bay INCI – left out; INCI from Beauty Bay used. "
          "Vegan + cruelty-free = Beauty Bay (brand claim). Supplier gender kept.")

# ---------------------------------------------------------------- 1 Smooth Talk 25ml
item("Skincare", "5056183601973", "Skin Proud Smooth Talk 2% Hyaluronic Acid Serum 25ml", SP, "Women", "16.99", 5,
     "Face Serum", "25", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Gel"]},
     [SP, "Women", "Skincare", "Serum", "Hyaluronic Acid", "Hydrating", "Peptide", "Vegan"],
     ("Skin Proud Smooth Talk 2% Hyaluronic Acid Serum 25ml – Hydrating Serum",
      "Shop Skin Proud Smooth Talk 2% Hyaluronic Acid Serum 25ml, a vegan gel serum with peptides and pineapple for plump, dewy skin. Free UK delivery over £40."),
     "A lightweight hydrating gel serum with 2% hyaluronic acid, a smoothing peptide and pineapple extract for plump, dewy-looking skin.",
     "Skin Proud Smooth Talk 2% Hyaluronic Acid Serum 25ml is a women's face serum with a fresh gel texture that sinks in quickly without feeling sticky. "
     "It is built around hyaluronic acid to draw moisture into the skin, helping dehydrated, tired-looking skin feel smoother and look plumper. "
     "Acetyl hexapeptide-8, a well-known smoothing peptide, and pineapple fruit extract sit alongside panthenol (pro-vitamin B5) and glycerin to round out the hydration. "
     "It slots in after cleansing and before moisturiser, morning and night.",
     [keys(("Hyaluronic acid (sodium hyaluronate)", "the hydrating hero that helps skin hold on to moisture."),
           ("Acetyl hexapeptide-8", "a peptide included for a smoother-looking complexion."),
           ("Pineapple fruit extract", "a fruit extract the brand adds for a clearer, fresher look."),
           ("Panthenol and glycerin", "humectants that soften and support the skin's moisture.")),
      how("Cleanse (and tone, if you use a toner).",
          "Apply 1–2 pumps to the face and neck and pat or massage in until absorbed.",
          "Follow with your moisturiser; use morning and evening, with sunscreen during the day.")],
     [("Brand", SP), ("Product Name", "Smooth Talk 2% Hyaluronic Acid Serum"), ("Product Type", "Hydrating gel serum"),
      ("Volume", "25ml / 0.85 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; ideal for dry or dehydrated skin"),
      ("Key Ingredients", "Hyaluronic acid, acetyl hexapeptide-8, pineapple extract, panthenol"), ("Best For", "Daily hydration under moisturiser")],
     [("A quick drink for thirsty skin", "the light gel absorbs fast, so it layers easily under moisturiser and make-up."),
      ("Plumper, dewier look", "hyaluronic acid helps skin look bouncier and smoother where dehydration shows."),
      ("More than hyaluronic acid", "a peptide, pineapple extract and pro-vitamin B5 work alongside it in one step."),
      ("Vegan and cruelty-free", "a vegan, cruelty-free formula in a handy pump bottle.")],
     [("What does 2% hyaluronic acid mean?", "It refers to the hyaluronic acid complex in the formula – a generous level for a serum whose main job is hydration rather than exfoliation."),
      ("Can I use it with retinol or vitamin C?", "Yes. Hydrating serums like this are easy to pair with other actives; apply it after a thinner treatment and before your moisturiser."),
      ("Is it fragrance-free?", "No. The ingredient list includes parfum, so patch test first if your skin reacts to fragrance.")],
     "done",
     "EAN 5056183601973 = Superdrug (Smooth Talk 2% Hyaluronic Acid Serum 25ml). 25ml = Superdrug + Beauty Bay (+ Life Pharmacy, Whites). Gel serum = Beauty Bay title + Superdrug ('lightweight'). "
     "Hyaluronic acid + panthenol + glycerin = Superdrug + Beauty Bay INCI; peptides + pineapple = Beauty Bay description + INCI (acetyl hexapeptide-8, ananas sativus). How to use = Superdrug + Beauty Bay (after cleansing, before moisturiser). "
     "All skin types/dehydrated = Superdrug. Contains parfum (INCI). Superdrug/Beauty Bay show it unavailable. " + SP_SRC)

# ---------------------------------------------------------------- 2 Sorbet Skin 50ml
item("Skincare", "5056183609351", "Skin Proud Sorbet Skin Jelly Moisturiser 50ml", SP, "Unisex", "17.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Gel"]},
     [SP, "Unisex", "Skincare", "Moisturiser", "Gel Moisturiser", "Hyaluronic Acid", "Hydrating", "Vegan"],
     ("Skin Proud Sorbet Skin Jelly Moisturiser 50ml – Hyaluronic Gel Cream",
      "Shop Skin Proud Sorbet Skin Jelly Moisturiser 50ml, a light vegan gel moisturiser with a four-part hyaluronic acid complex and rose water for hydration."),
     "A bouncy, sorbet-cool jelly moisturiser with a four-part hyaluronic acid complex and rose water for fresh, comfortable skin.",
     "Skin Proud Sorbet Skin Jelly Moisturiser 50ml is a unisex everyday moisturiser with a light, jelly-like texture that melts into the skin and leaves a fresh, dewy finish rather than a greasy film. "
     "Its hydration comes from a complex of four forms of hyaluronic acid, backed up by glycerin and a moisture-binding biosaccharide gum. "
     "Rose flower water adds a softening touch, making it a good fit for skin that wants moisture without heaviness, including combination and oilier types. "
     "Use it morning and night after cleansing; it sits comfortably under sunscreen and make-up.",
     [keys(("Four-part hyaluronic acid complex", "sodium hyaluronate, acetylated, cross-linked and hydrolysed forms for layered hydration."),
           ("Glycerin", "a humectant that helps keep skin soft and supple."),
           ("Biosaccharide gum-1", "a plant-derived sugar that helps hold moisture on the skin."),
           ("Rose flower water", "a gentle, refreshing floral water.")),
      how("Cleanse and apply any serum first.",
          "Smooth a small amount over the face and neck, morning and night.",
          "Let it absorb before sunscreen in the morning or the rest of your evening routine.")],
     [("Brand", SP), ("Product Name", "Sorbet Skin Everyday Jelly Moisturiser"), ("Product Type", "Jelly (gel-cream) moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; ideal for normal, combination and dehydrated skin"),
      ("Key Ingredients", "Hyaluronic acid complex, glycerin, biosaccharide gum-1, rose water"), ("Best For", "Lightweight everyday moisture, morning and night")],
     [("Weightless hydration", "the jelly texture feels cool and light, so it never sits heavily on the skin."),
      ("Make-up friendly", "absorbs quickly and leaves a soft, dewy base for sunscreen and foundation."),
      ("Four types of hyaluronic acid", "a layered hydration complex in an everyday moisturiser."),
      ("Vegan and cruelty-free", "a vegan, cruelty-free everyday moisturiser.")],
     [("Is it suitable for oily or combination skin?", "Yes. The light, jelly texture is a good match for combination and oilier skin that still needs hydration without a heavy cream."),
      ("Will it work on very dry skin?", "It hydrates well, but very dry skin may prefer to layer a richer cream on top at night."),
      ("Does it contain SPF?", "No. It has no SPF, so follow with a sunscreen during the day.")],
     "done",
     "EAN 5056183609351 = Superdrug (Sorbet Skin Jelly Moisturiser 50ml); stockfile also lists 5056183609412. 50ml = Superdrug + Beauty Bay + Lyko + Life Pharmacy. Jelly/lightweight, daily morning & night = Superdrug + Beauty Bay. "
     "Four-part HA complex = Beauty Bay description + INCI; rose water, biosaccharide gum-1, glycerin = Beauty Bay INCI. Combination/oily/dehydrated skin = Superdrug. Contains silicones, parfum and CI 14700 (INCI). " + SP_SRC)

# ---------------------------------------------------------------- 3 Unplug Clay Stick Mask 35g
item("Skincare", "5056183609283", "Skin Proud Unplug Pore Detox Clay Stick Mask 35g", SP, "Women", "15.49", 5,
     "Face Mask", "35", "g", "face-mask", GPC["skin-care"], {},
     [SP, "Women", "Skincare", "Face Mask", "Clay Mask", "Mask Stick", "Pore Care", "Vegan"],
     ("Skin Proud Unplug Pore Detox Clay Stick Mask 35g – Pore Clay Mask",
      "Shop Skin Proud Unplug Pore Detox Clay Stick Mask 35g, a mess-free vegan clay mask stick to purify pores and absorb shine. Free UK delivery over £40."),
     "A twist-up clay mask stick that sweeps on mess-free to purify congested pores and soak up excess oil.",
     "Skin Proud Unplug Pore Detox Clay Stick Mask 35g is a women's purifying face mask in a handy solid stick, so there is no jar, spatula or messy fingers. "
     "Its base of kaolin, a soft white clay, helps lift oil and impurities from congested pores and leaves skin looking clearer and less shiny. "
     "Sesame and borage seed oils are added to keep the clay from feeling harsh or tight as it dries. "
     "Glide it onto clean, dry skin, leave it to set and rinse away – an easy weekly pore reset.",
     [keys(("Kaolin (white clay)", "absorbs excess oil and helps draw out pore-clogging impurities."),
           ("Sesame seed oil", "adds a touch of nourishment so skin does not feel stripped."),
           ("Borage seed oil", "a softening plant oil."),
           ("Artichoke leaf extract", "a botanical extract in the brand's formula.")),
      how("Cleanse and dry the skin.",
          "Twist up the stick and glide an even layer over the face, avoiding the eyes and lips.",
          "Leave for about 10 minutes until it sets, then rinse with warm water and remove any excess.",
          "Use once or twice a week, then follow with your usual serum and moisturiser.")],
     [("Brand", SP), ("Product Name", "Unplug Pore Detox Clay Mask Stick"), ("Product Type", "Solid clay mask stick"),
      ("Size", "35g / 1.23 oz"), ("Gender", "Women"), ("Skin Type", "Oily, combination and congested skin"),
      ("Key Ingredients", "Kaolin clay, sesame seed oil, borage seed oil"), ("Best For", "Weekly pore purifying and shine control")],
     [("No mess, no jar", "the twist-up stick applies straight to the skin and is easy to take travelling."),
      ("Targeted use", "swipe it only where you need it, such as the T-zone, for multi-masking."),
      ("Fresher-looking pores", "clay helps lift oil and grime so skin looks clearer and more matte."),
      ("Vegan and cruelty-free", "a vegan, cruelty-free formula.")],
     [("Can I use it only on my T-zone?", "Yes. The stick format makes it easy to apply just to oilier areas such as the forehead, nose and chin."),
      ("How long should I leave it on?", "Leave it until it sets – around 10 minutes – then rinse off with warm water. Avoid leaving it on until the skin feels tight."),
      ("Is it suitable for dry skin?", "It is designed mainly for oily, combination and congested skin. Drier skin types should use it sparingly and follow with a good moisturiser.")],
     "needs-review",
     "NEEDS REVIEW: Beauty Bay and Superdrug describe charcoal powder (and Beauty Bay AHAs), but neither appears in the Beauty Bay INCI (kaolin, sesame/borage oils, phytic acid, artichoke, contains parfum + CI 16035/42090) – charcoal/AHA left out; please check the ingredients on the pack. "
     "EAN 5056183609283 = Superdrug listing mp-00528717 (another Superdrug listing shows 5056183607456). 35g = Superdrug + Beauty Bay + Watsons UAE. Clay mask stick, pore detox = Superdrug + Beauty Bay. "
     "How to use (dry skin, leave to dry, rinse) = Superdrug (10–15 min) + Beauty Bay (5–10 min) – 'about 10 minutes' used; 1–2 times a week = Superdrug. Oily/combination/congested = Superdrug. Vegan/cruelty-free = Beauty Bay. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Velvet Cloud 150ml
item("Skincare", "5056183609375", "Skin Proud Velvet Cloud Cleansing Foam 150ml", SP, "Unisex", "17.49", 5,
     "Face Wash", "150", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Foam"]},
     [SP, "Unisex", "Skincare", "Cleanser", "Foaming Cleanser", "Face Wash", "Niacinamide", "Vegan"],
     ("Skin Proud Velvet Cloud Cleansing Foam 150ml – Whipped Face Wash",
      "Shop Skin Proud Velvet Cloud Cleansing Foam 150ml, a vegan whipped mousse cleanser that lifts make-up and grime while leaving skin soft, not stripped."),
     "A whipped, cloud-soft mousse cleanser that melts away make-up and grime while leaving skin soft and comfortable.",
     "Skin Proud Velvet Cloud Cleansing Foam 150ml is a unisex daily face wash with an airy, whipped mousse texture that turns into a creamy, velvety lather on wet skin. "
     "It uses gentle, sugar- and amino-acid-derived cleansers to break down make-up, sunscreen and the day's build-up, for people who dislike the tight, squeaky feel of harsher foams. "
     "Glycerin and betaine help keep moisture in, while niacinamide, inulin and extracts of magnolia, peony and green tea add a caring finish. "
     "Use it morning and evening as the first step of your routine.",
     [keys(("Mild cleansers (decyl glucoside, sodium lauroyl glutamate)", "gentle surfactants that cleanse without a stripped feeling."),
           ("Glycerin and betaine", "help skin hold on to moisture while you wash."),
           ("Niacinamide", "vitamin B3, a skin-conditioning favourite."),
           ("Magnolia, peony and green tea extracts", "botanical extracts in the brand's formula.")),
      how("Dispense a small amount of foam onto damp hands.",
          "Massage onto wet skin in circular motions, avoiding the eyes.",
          "Rinse thoroughly with lukewarm water and pat dry; use morning and evening.")],
     [("Brand", SP), ("Product Name", "Velvet Cloud Foaming Cleanser"), ("Product Type", "Whipped mousse cleansing foam"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including dry and sensitive"),
      ("Key Ingredients", "Glycerin, betaine, niacinamide, inulin, botanical extracts"), ("Best For", "Everyday morning and evening cleansing")],
     [("Mousse straight from the pump", "a ready-whipped foam that feels luxurious and spreads easily."),
      ("Clean but never tight", "mild cleansers lift make-up and grime while skin stays soft."),
      ("Gentle enough for daily use", "suits morning and evening cleansing for most skin types."),
      ("Vegan and cruelty-free", "a vegan, cruelty-free formula.")],
     [("Does it remove make-up?", "Yes, it is designed to break down everyday make-up and sunscreen. For heavy or waterproof make-up, use a cleansing oil or balm first."),
      ("Is it suitable for dry or sensitive skin?", "It is designed not to strip skin and suits all skin types, including drier skin. It contains fragrance, so patch test if you are sensitive."),
      ("Can I use it twice a day?", "Yes, it is gentle enough to use morning and evening.")],
     "done",
     "EAN 5056183609375 = Superdrug (Velvet Cloud Cleanser Whipped Mousse Cleansing Foam 150ml). 150ml = Superdrug + Beauty Bay + Walmart (5.07 fl oz). Whipped mousse texture, removes make-up/dirt without stripping = Superdrug + Beauty Bay. "
     "Ingredients = Beauty Bay INCI (glycerin, betaine, niacinamide, inulin, magnolia, peony, green tea; contains parfum). All skin types incl. dry/sensitive = Superdrug + Walmart. How to use = Superdrug + Beauty Bay. " + SP_SRC)

# ---------------------------------------------------------------- 5 Wonder Clay 75ml
item("Skincare", "5056183607319", "Skin Proud Wonder Clay Cream Cleanser 75ml", SP, "Women", "16.99", 5,
     "Cleansing Lotion", "75", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Cream"]},
     [SP, "Women", "Skincare", "Cleanser", "Clay Cleanser", "Pink Clay", "Tea Tree", "Oily Skin"],
     ("Skin Proud Wonder Clay Cream Cleanser 75ml – 2-in-1 Clay Mask",
      "Shop Skin Proud Wonder Clay Cream Cleanser 75ml, a 2-in-1 pink clay mask and foaming cleanser with tea tree and neem for clearer-looking skin."),
     "A clever pink clay cream that works as a purifying mask, then foams into a cleanser with a splash of water – tea tree and neem included.",
     "Skin Proud Wonder Clay Cream Cleanser 75ml is a women's two-in-one clay mask and cleanser, made for skin that gets oily, congested or prone to breakouts. "
     "Applied to clean skin and left for a few minutes, the kaolin clay helps draw out impurities and excess oil from pores. "
     "Add water and it transforms into a creamy foam that cleanses the mask away, with tea tree and neem leaf extracts to clarify, and marshmallow root and allantoin to soothe. "
     "The result is skin that looks clearer and feels smooth and supple, not tight.",
     [keys(("Kaolin clay", "absorbs excess oil and lifts impurities from pores."),
           ("Tea tree and neem leaf extracts", "botanicals with a clarifying reputation for oily, blemish-prone skin."),
           ("Marshmallow root and allantoin", "soothing ingredients that keep skin comfortable."),
           ("Glycerin", "helps skin stay soft as it cleanses.")),
      how("As a mask: apply to clean skin and leave for about 10 minutes.",
          "Splash with water and massage to turn the clay into a foaming cleanser.",
          "Rinse thoroughly and pat dry.",
          "For a quick daily cleanse, massage onto damp skin and rinse straight away.")],
     [("Brand", SP), ("Product Name", "Wonder Clay Clarifying Pink Clay Cream Cleanser"), ("Product Type", "2-in-1 clay mask and cream cleanser"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Oily, combination, congested and blemish-prone skin"),
      ("Key Ingredients", "Kaolin, tea tree, neem, marshmallow root, allantoin"), ("Best For", "Clarifying cleansing and a quick pore mask")],
     [("Two steps in one tube", "a clay mask that turns into a cleanser saves time on busy evenings."),
      ("Clearer-looking skin", "clay with tea tree and neem helps manage oil and congestion."),
      ("No tight feeling", "glycerin, marshmallow root and allantoin keep skin comfortable after rinsing."),
      ("Travel friendly", "a compact 75ml tube that replaces both a mask and a cleanser in your wash bag.")],
     [("Can I use it every day?", "Yes, as a quick cleanser massaged onto damp skin. Use the 10-minute mask step a few times a week, depending on how oily your skin is."),
      ("Is it suitable for sensitive skin?", "It contains soothing marshmallow root and allantoin, but also tea tree and orange peel oil, so patch test first if your skin is sensitive."),
      ("Does it contain fragrance?", "No parfum is listed in the ingredients, but it contains orange peel oil, which gives it a light natural citrus scent.")],
     "done",
     "EAN 5056183607319 = Superdrug (Wonder Clay Cream Cleanser 75ml). 75ml = Superdrug + Beauty Bay + Elryan. Clay cream cleanser removing oil/impurities = Superdrug + Beauty Bay. 2-in-1 mask-to-foam use = Beauty Bay (+ Skinsort 'Cream To Clay Cleanser' name). "
     "Kaolin + glycerin = Superdrug + Beauty Bay INCI; tea tree, neem, marshmallow, allantoin, orange peel oil = Beauty Bay INCI. Oily/combination/blemish-prone = Superdrug + Beauty Bay (prevents breakouts, manages oil). "
     "'Pink clay' from Beauty Bay product name; no parfum in INCI but orange peel oil. Vegan not stated for this one – left out. " + SP_SRC)

# ---------------------------------------------------------------- 6 Poremizing Deep Cleansing Foam 125ml
item("Skincare", "8809913831235", "SKIN1004 Madagascar Centella Poremizing Deep Cleansing Foam 125ml", S1, "Unisex", "19.49", 5,
     "Cleansing Mousse", "125", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Foam"]},
     [S1, "Unisex", "Skincare", "Cleanser", "Foaming Cleanser", "Centella", "Pore Care", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Poremizing Deep Cleansing Foam 125ml",
      "Shop SKIN1004 Madagascar Centella Poremizing Deep Cleansing Foam 125ml, a creamy K-beauty cleanser with kaolin, papain and centella for clearer pores."),
     "A rich, creamy pore-care cleanser that pairs kaolin and pink mineral salt with papaya enzyme and soothing Madagascar centella.",
     "SKIN1004 Madagascar Centella Poremizing Deep Cleansing Foam 125ml is a unisex Korean foaming cleanser from the brand's pore-focused Poremizing range. "
     "Its creamy lather is designed to lift sunscreen residue, everyday grime and excess sebum from pores, with kaolin and Himalayan pink salt minerals doing the deep-cleansing work. "
     "Papain, an enzyme from papaya, and a touch of vinegar gently help clear away dull surface cells for a smoother feel. "
     "Centella asiatica from Madagascar and aloe keep the experience soothing, so skin feels fresh rather than stripped.",
     [keys(("Kaolin and pink mineral salt", "help absorb excess sebum and draw out impurities."),
           ("Papain (papaya enzyme)", "gently helps loosen dead skin cells for mild exfoliation."),
           ("Madagascar centella asiatica", "SKIN1004's signature soothing ingredient."),
           ("Aloe, apple and lemon extracts", "refreshing botanicals that round out the formula.")),
      how("Wet your hands and work a small amount into a rich foam.",
          "Gently massage over the face, avoiding the eyes.",
          "Rinse thoroughly with lukewarm water.")],
     [("Brand", S1), ("Product Name", "Madagascar Centella Poremizing Deep Cleansing Foam"), ("Product Type", "Deep cleansing foam"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for oily skin and visible pores"),
      ("Key Ingredients", "Kaolin, mineral salt, papain, centella asiatica"), ("Best For", "Evening deep cleansing and pore care")],
     [("Deep clean for pores", "clay and mineral salt help clear sebum and sunscreen build-up from congested areas."),
      ("Gentle exfoliation built in", "papaya enzyme smooths skin without a gritty scrub."),
      ("Soothing K-beauty favourite", "centella keeps the cleanse calm and comfortable."),
      ("Rich, creamy foam", "a little lathers a lot, so the tube goes a long way.")],
     [("How is it different from the Madagascar Centella Ampoule Foam?", "The Ampoule Foam is a very mild, hydrating daily cleanser. The Poremizing Deep Cleansing Foam adds kaolin, mineral salt and papain for a deeper, pore-focused clean."),
      ("Can I use it every day?", "It is designed for daily cleansing. If your skin is dry or sensitive, you may prefer it in the evening only, when there is sunscreen and grime to remove."),
      ("Does it remove sunscreen?", "Yes, it is designed to lift sunscreen residue. For heavy or waterproof make-up, remove that first with a cleansing oil.")],
     "done",
     "Supplier EAN 8809913831235 not matched on a retailer page (8809913 is a SKIN1004 prefix used on other items). 125ml = Lookfantastic + Sephora UK + Ulta (4.22 oz) + Watsons PH. "
     "Creamy foam with kaolin, mineral/Himalayan pink salt, papain removing sebum/sunscreen = Sephora UK + Ulta; vinegar + papain exfoliation = Sephora UK; centella, aloe, apple, lemon = Sephora UK + INCIDecoder INCI (+ Ulta centella/apple). "
     "All skin types = Ulta; how to use = Sephora UK + Ulta. Name includes 'Madagascar' on all retailer pages (supplier name omits it). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Ampoule shared
AMP_NOTE = ("Ampoule: soothing/hydrating, light watery texture, all skin types incl. acne-prone/sensitive = Ulta + Nudie Glow + Sukoshi + Cult Beauty image claims. "
            "INCI water, glycerin, butylene glycol, centella asiatica extract, 1,2-hexanediol, cellulose gum, ethylhexylglycerin = Ulta + Nudie Glow + Sukoshi; older packs/retailers advertise '100% centella extract' – not claimed. "
            "Fragrance-free (no parfum in INCI). How to use = Ulta + Nudie Glow + Sukoshi. Sizes 30/55/100ml = Nudie Glow + Sukoshi. Supplier EANs not matched on a retailer page (SKIN1004 prefixes). Supplier gender Unisex kept.")

def ampoule(bc, size, floz, price, hook, opening, love, faqs, seo_d, extra):
    item("Skincare", bc, f"SKIN1004 Madagascar Centella Ampoule {size}ml", S1, "Unisex", price, 5,
         "Face Serum", size, "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
         [S1, "Unisex", "Skincare", "Ampoule", "Serum", "Centella", "Soothing", "K-Beauty"],
         (f"SKIN1004 Madagascar Centella Ampoule {size}ml – Soothing Serum", seo_d),
         hook, opening,
         [keys(("Centella asiatica extract from Madagascar", "the star ingredient, known for calming and soothing the skin."),
               ("Glycerin and butylene glycol", "humectants that help draw moisture into the skin."),
               ("Cellulose gum", "gives the ampoule its light, slightly silky body.")),
          how("After cleansing and toning, apply 2–3 drops with the dropper.",
              "Spread over the face and pat gently to help it absorb.",
              "Follow with moisturiser; use morning and night.")],
         [("Brand", S1), ("Product Name", "Madagascar Centella Ampoule"), ("Product Type", "Soothing ampoule (serum)"),
          ("Volume", f"{size}ml / {floz}"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive and acne-prone"),
          ("Key Ingredients", "Madagascar centella asiatica extract"), ("Best For", "Calming, hydrating daily care")],
         love, faqs, "done", extra + " " + AMP_NOTE)

ampoule("8809576260663", "100", "3.4 fl oz", "23.49",
        "The full-size bottle of SKIN1004's cult soothing ampoule – a light, watery serum built around Madagascar centella.",
        "SKIN1004 Madagascar Centella Ampoule 100ml is a unisex Korean ampoule in the largest size, for anyone who already uses it daily or likes to apply it generously. "
        "The formula is deliberately short and simple, centred on centella asiatica extract from Madagascar, a plant prized in K-beauty for calming stressed, reactive skin. "
        "Its water-light texture spreads easily, absorbs without stickiness and leaves skin feeling hydrated and comfortable. "
        "It suits all skin types, including sensitive and breakout-prone skin, and layers under any moisturiser.",
        [("Best-value size", "100ml lasts for months of twice-daily use and works out cheaper per ml than the smaller bottles."),
         ("Minimal ingredient list", "a short formula with no added fragrance, ideal when skin is easily upset."),
         ("Calm, comfortable skin", "centella helps soothe redness-prone, irritated-feeling skin."),
         ("Light and non-sticky", "the watery texture absorbs in seconds and layers well.")],
        [("Can I use the 100ml as a toner too?", "Its watery texture means some people pat a little extra onto the skin as a hydrating layer, but it is designed as an ampoule – a few drops after toner is all you need."),
         ("Is it safe for acne-prone skin?", "Yes. It is suitable for all skin types including acne-prone skin, and the brand describes it as non-comedogenic tested."),
         ("Does it have a scent?", "No fragrance is added; any faint smell comes from the plant extract itself.")],
        "Shop SKIN1004 Madagascar Centella Ampoule 100ml, a light, fragrance-free K-beauty serum with centella to calm and hydrate. Free UK delivery over £40.",
        "100ml = Cult Beauty + Lookfantastic + Ulta (3.38 oz) + Nudie Glow + Sukoshi; stockfile also lists 8809913830795. Non-comedogenic tested = Cult Beauty + Ulta.")

ampoule("8809576260618", "30", "1 fl oz", "17.49",
        "A handy 30ml bottle of SKIN1004's soothing centella ampoule – the perfect way to try it or keep it in your bag.",
        "SKIN1004 Madagascar Centella Ampoule 30ml is the brand's soothing Korean ampoule in its smallest size, made for both women and men who want to try centella before committing to a bigger bottle. "
        "Centella asiatica extract from Madagascar is the hero of a short, fragrance-free formula designed to calm and hydrate skin that feels stressed or sensitised. "
        "A few drops of the light, watery liquid sink in quickly with no sticky residue. "
        "The compact bottle is easy to pack for travel or to keep at the gym.",
        [("Try before you commit", "a smaller bottle to see how your skin gets on with centella."),
         ("Travel and gym friendly", "compact enough for a wash bag."),
         ("Gentle on sensitive skin", "a short, fragrance-free ingredient list centred on soothing centella."),
         ("Plays well with others", "the light texture layers under any moisturiser or SPF.")],
        [("How long does a 30ml bottle last?", "Used as 2–3 drops morning and night, a 30ml bottle typically lasts several weeks."),
         ("Is the 30ml the same formula as the bigger bottles?", "Yes, it is the same Madagascar Centella Ampoule, just in a smaller size."),
         ("Can I use it with retinol or acids?", "Yes. Many people use it to keep skin comfortable alongside stronger actives – apply it after them and before moisturiser.")],
        "Shop SKIN1004 Madagascar Centella Ampoule 30ml, a travel-size, fragrance-free K-beauty serum with Madagascar centella for calm, hydrated skin.",
        "30ml = Nudie Glow (Mini) + Sukoshi; stockfile also lists 8809913830788.")

ampoule("8809913830528", "55", "1.86 fl oz", "20.99",
        "The classic 55ml bottle of SKIN1004's best-selling centella ampoule – soothing, light and made for daily use.",
        "SKIN1004 Madagascar Centella Ampoule 55ml is the unisex Korean ampoule in its everyday size, the bottle most people reach for first. "
        "It is built around centella asiatica extract sourced from Madagascar, valued for helping irritated, reactive skin feel calmer and more balanced. "
        "The texture is thin and fluid, so it spreads easily and absorbs quickly, leaving a hydrated, comfortable finish rather than any stickiness. "
        "With no added fragrance and a short ingredient list, it fits easily into both morning and evening routines.",
        [("The everyday size", "a 55ml dropper bottle that suits a twice-daily routine."),
         ("A soothing reset", "centella helps skin feel calmer after sun, wind or harsher treatments."),
         ("Fragrance-free and simple", "a short formula that suits sensitive skin."),
         ("Weightless feel", "absorbs quickly and never leaves a tacky layer.")],
        [("When should I use it in my routine?", "After cleansing and toning, before moisturiser – morning and night. In the morning, finish with sunscreen."),
         ("Is it suitable for dry skin?", "Yes. It hydrates and suits all skin types; drier skin may want a richer moisturiser on top."),
         ("Will it help with redness?", "Centella is known for its calming properties and helps skin feel soothed, but it is a cosmetic ampoule, not a treatment for rosacea or medical skin conditions.")],
        "Shop SKIN1004 Madagascar Centella Ampoule 55ml, a light, fragrance-free K-beauty serum with Madagascar centella that soothes and hydrates daily.",
        "55ml = Nudie Glow + Sukoshi + The Iconic + Mirai Skin.")

# ---------------------------------------------------------------- 10 Ampoule Foam 20ml
item("Skincare", "8809576261219", "SKIN1004 Madagascar Centella Ampoule Foam 20ml", S1, "Unisex", "15.99", 5,
     "Cleansing Mousse", "20", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Foam"]},
     [S1, "Unisex", "Skincare", "Cleanser", "Foaming Cleanser", "Centella", "Travel Size", "K-Beauty"],
     ("SKIN1004 Madagascar Centella Ampoule Foam 20ml – Travel Size Cleanser",
      "Shop SKIN1004 Madagascar Centella Ampoule Foam 20ml, a travel-size low-pH foaming cleanser with centella and hyaluronic acid for calm, fresh skin."),
     "A travel-size, low-pH foaming cleanser rich in Madagascar centella that cleans gently and leaves skin calm and fresh.",
     "SKIN1004 Madagascar Centella Ampoule Foam 20ml is the travel size of the brand's unisex daily foaming cleanser. "
     "Centella asiatica extract from Madagascar is the hero, with around 30% in the formula according to retailers, alongside sodium hyaluronate for hydration and cocoa extract. "
     "Coconut-derived cleansers whip into a soft foam that lifts away the day without a tight, squeaky feeling, and the formula is mildly acidic at around pH 5 to respect the skin's natural balance. "
     "It is a gentle cleanser for tired or easily irritated skin, sized for wash bags and short trips.",
     [keys(("Madagascar centella asiatica extract", "the soothing star of the formula."),
           ("Sodium hyaluronate", "a form of hyaluronic acid that helps skin stay hydrated."),
           ("Coconut-derived cleansers", "mild surfactants that foam softly without stripping."),
           ("Cocoa extract", "an antioxidant-rich botanical.")),
      how("Use morning and night, after removing make-up.",
          "Wet your hands and face, then lather a small amount into foam.",
          "Massage gently over the face, avoiding the eyes and mouth, then rinse with lukewarm water.")],
     [("Brand", S1), ("Product Name", "Madagascar Centella Ampoule Foam"), ("Product Type", "Low-pH foaming cleanser (travel size)"),
      ("Volume", "20ml / 0.68 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for sensitive or tired-looking skin"),
      ("Key Ingredients", "Centella asiatica, sodium hyaluronate, cocoa extract"), ("Best For", "Travel, gym bags and trying the cleanser")],
     [("Ready for hand luggage", "a 20ml travel size that fits easily into a travel liquids bag."),
      ("Gentle low-pH clean", "mildly acidic at around pH 5, so skin does not feel tight afterwards."),
      ("Soothing centella", "a generous dose of SKIN1004's signature ingredient."),
      ("Try it first", "an easy way to test the cult cleanser before buying the full 125ml.")],
     [("Is it the same as the full-size Ampoule Foam?", "Yes, it is the same Madagascar Centella Ampoule Foam in a 20ml travel size."),
      ("Does it remove make-up?", "It is a gentle second-step cleanser. Remove make-up first with a cleansing oil or micellar water, then use the foam."),
      ("Is it fragrance-free?", "Yes. The ingredient list contains no added fragrance, which makes it a good choice for sensitive skin.")],
     "done",
     "EAN 8809576261219 = Superdrug (Ampoule Foam 20ml travel size) + Apotea SE (20ml); stockfile also lists 8809913831167. 20ml = Superdrug + Apotea + Dodoskin + Nahdi. "
     "Centella (Apotea 30%, Beauty Bay 33% – '~30%' used), sodium hyaluronate, cocoa = Beauty Bay + Apotea INCI; coconut-derived cleansing = Superdrug + INCI; pH 5 mildly acidic = Beauty Bay + Apotea (+ Superdrug 'mildly acidic'). "
     "How to use = Beauty Bay + Apotea. Fragrance-free = Beauty Bay + INCI. Superdrug/Apotea show it discontinued/unavailable. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c35")
