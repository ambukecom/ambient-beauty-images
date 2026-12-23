import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"   # runtime addition (given by coordinator)

def item(bc, title, gender, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, vendor="Medicube", cat_name="Skincare"):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=GPC["skin-care"], tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
M = "Medicube"

# ---------------------------------------------------------------- 1 PDRN Collagen Glow Jelly Serum 30ml
item("8800289479496", "Medicube PDRN Collagen Glow Jelly Serum 30ml", "Unisex", "24.99", 5,
     "Face Serum", "30", "ml", "face-serum", {"product-form": ["Liquid"]},
     [M, "Unisex", "Skincare", "Serum", "PDRN", "Collagen", "Niacinamide", "Glow", "K-Beauty"],
     ("Medicube PDRN Collagen Glow Jelly Serum 30ml – Firming Glow Serum",
      "Shop Medicube PDRN Collagen Glow Jelly Serum 30ml, a bouncy jelly serum with salmon PDRN, collagen and niacinamide for firmer, glowing skin."),
     "A bouncy jelly serum that wakes up tired-looking skin with salmon PDRN, collagen and niacinamide.",
     "Medicube PDRN Collagen Glow Jelly Serum 30ml is a unisex Korean face serum with a light, jelly texture, suitable for all skin types. "
     "It is made for skin that looks tired and flat: PDRN, a marine active derived from salmon DNA, helps skin look firmer and more luminous, while collagen supports a smoother, plumper look. "
     "Niacinamide helps even the look of skin tone and refine texture, and several forms of hyaluronic acid keep the skin hydrated. "
     "It pats in to a fresh, dewy finish that sits comfortably under the rest of your routine.",
     [keys(("Salmon PDRN", "a marine active from salmon DNA that helps boost the look of firmness and radiance."),
           ("Collagen", "helps skin look smoother, plumper and more supple."),
           ("Niacinamide", "helps even the look of skin tone and refine texture."),
           ("Hyaluronic acid", "several forms draw in and hold moisture.")),
      how("After cleansing and toning, apply a few drops to the face and neck.",
          "Pat gently until absorbed, then follow with moisturiser.",
          "For external use only. Patch test first and stop use if discomfort occurs.")],
     [("Brand", M), ("Product Name", "PDRN Collagen Glow Jelly Serum"), ("Product Type", "Jelly-texture face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, tired-looking skin"),
      ("Key Ingredients", "Salmon PDRN, collagen, niacinamide, hyaluronic acid"), ("Best For", "Morning and evening glow and firmness")],
     [("Jelly you can feel working", "a cushiony texture that spreads easily and melts into the skin without stickiness."),
      ("Glow without shine", "leaves a fresh, dewy radiance rather than a greasy finish."),
      ("Layers beautifully", "light enough to sit under moisturiser, SPF and make-up."),
      ("Three hero actives", "PDRN, collagen and niacinamide work together on firmness, smoothness and tone.")],
     [("What does PDRN do in a serum?", "PDRN is a marine active derived from salmon DNA. In this serum it is used to help skin look firmer, smoother and more radiant."),
      ("Can I use it with vitamin C or retinol?", "It is a gentle hydrating serum, so it layers easily with other actives. Introduce one new product at a time and patch test if your skin is sensitive."),
      ("Is it suitable for oily skin?", "Yes. It is described as suitable for all skin types and its jelly texture is lightweight, so it doesn't feel heavy on oilier skin.")],
     "done",
     "Supplier EAN 8800289479496 not found on any retailer page (stockfile also lists 8800366240346); name + size match. "
     "Jelly serum, 30ml, PDRN (salmon DNA) + collagen, firmness/radiance/fine lines, all skin types = Lookfantastic 17986622 + Sukoshi. Niacinamide + hyaluronic acid = LF INCI + Sukoshi (Sukoshi says 5% niacinamide – % left out). "
     "How to use (after toner, pat in) = LF + Sukoshi; patch test = Sukoshi. Retail name sometimes 'PDRN Pink Collagen Glow Jelly Serum' (Skinsort). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 PDRN Hydrating Gel Cleanser 200ml
item("8800289473852", "Medicube PDRN Hydrating Gel Cleanser 200ml", "Unisex", "25.99", 5,
     "Cleansing Gel", "200", "ml", "face-cleanser", {"age-group": ["Adults"], "product-form": ["Gel"]},
     [M, "Unisex", "Skincare", "Cleanser", "Gel Cleanser", "PDRN", "LHA", "Ceramides", "K-Beauty"],
     ("Medicube PDRN Hydrating Gel Cleanser 200ml – Gel-to-Foam Face Wash",
      "Shop Medicube PDRN Hydrating Gel Cleanser 200ml, a low-pH gel-to-foam face wash with PDRN, gentle LHA and ceramides. Free UK delivery over £40."),
     "A low-pH gel cleanser that foams softly to clear pores while PDRN and ceramides keep skin hydrated.",
     "Medicube PDRN Hydrating Gel Cleanser 200ml is a unisex face wash from the Korean brand's PDRN range, suitable for all skin types. "
     "The smooth gel turns into a light foam on damp skin, lifting away dirt, excess oil and build-up around the pores. "
     "Gentle LHA helps loosen dead skin and keep pores clear without the stinging, stripped feeling of harsher cleansers, while salmon PDRN, collagen and a ceramide complex support a comfortable, healthy-looking skin barrier. "
     "Hyaluronic acid and panthenol leave skin feeling soft and bouncy after rinsing.",
     [keys(("Salmon PDRN", "a salmon DNA-derived active that helps skin look renewed."),
           ("LHA", "a gentle exfoliating acid that helps clear dead skin and unclog pores."),
           ("Ceramide complex", "helps support the skin barrier while you cleanse."),
           ("Hyaluronic acid and panthenol", "help skin stay hydrated and comfortable.")),
      how("Apply a small amount to a wet face.",
          "Massage gently to work into a light foam, focusing on areas with visible pores.",
          "Rinse thoroughly with lukewarm water. Use morning and evening.")],
     [("Brand", M), ("Product Name", "PDRN Hydrating Gel Cleanser"), ("Product Type", "Low-pH gel-to-foam facial cleanser"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive; good for visible pores"),
      ("Key Ingredients", "Salmon PDRN, LHA, ceramides, hyaluronic acid, panthenol"), ("Best For", "Twice-daily cleansing")],
     [("Clean but never tight", "skin feels fresh and bouncy after rinsing, not squeaky or stripped."),
      ("Gentle pore care", "LHA helps keep pores clear as part of an everyday wash."),
      ("Barrier-friendly", "low pH and ceramides make it a comfortable choice for sensitive skin."),
      ("Lasts for months", "a generous 200ml tube for morning and evening use.")],
     [("Does it remove make-up?", "It cleans away dirt and excess oil. For long-wear make-up or sunscreen, use an oil or balm cleanser first and follow with this gel."),
      ("Will the LHA irritate sensitive skin?", "LHA is a gentle exfoliating acid and the formula is low-pH, so it is designed not to sting. Still, avoid the eyes and patch test if your skin reacts easily."),
      ("Can I use it twice a day?", "Yes. It is gentle enough for both morning and evening cleansing.")],
     "done",
     "EAN 8800289473852 = Dodoskin SKU (PDRN Hydrating Gel Cleanser 200ml). Gel-to-foam, PDRN 99% salmon, LHA, ceramides, hyaluronic acid, panthenol = Dodoskin + Justmylook ('PDRN Pink Hydrating Gel Cleanser'). "
     "Collagen = Dodoskin + Justmylook. Low pH + morning and evening + sensitive skin = Justmylook; all skin types = Dodoskin + JML. How to use = Dodoskin + JML. Contains rosemary and peppermint oils (Dodoskin INCI). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 PDRN Lip Sleeping Mask 10g
item("8800289470455", "Medicube PDRN Lip Sleeping Mask 10g", "Unisex", "22.49", 5,
     "Lip Mask", "10", "g", "lip-balm", {},
     [M, "Unisex", "Skincare", "Lip Mask", "Lip Balm", "PDRN", "Overnight", "K-Beauty"],
     ("Medicube PDRN Lip Sleeping Mask 10g – Overnight Lip Treatment",
      "Shop Medicube PDRN Lip Sleeping Mask 10g, a non-sticky overnight lip mask with salmon PDRN, collagen and shea butter for softer, plumper lips."),
     "A soft, melting lip mask with salmon PDRN, collagen and shea butter for plumper, glossier lips by morning.",
     "Medicube PDRN Lip Sleeping Mask 10g is a unisex lip treatment that works both as a daytime balm and as an intensive overnight mask. "
     "Its soft, melting swirl texture glides on without stickiness and leaves a glossy, glowy finish. "
     "Salmon PDRN is paired with collagen and peptides to help lips look smoother, firmer and plumper, while shea butter wraps them in long-lasting moisture. "
     "Apply a thin layer whenever lips feel dry, or a generous layer at bedtime to wake up to softer lips.",
     [keys(("Salmon PDRN", "helps lips look plumper and smoother."),
           ("Hydrolysed collagen and peptides", "help lips look firmer and fuller."),
           ("Shea butter", "a rich butter that softens and locks in moisture.")),
      how("Daytime: apply a light layer whenever lips feel dry.",
          "Overnight: apply a generous layer before bed and wipe off any excess in the morning.",
          "For external use only. Stop use if irritation occurs.")],
     [("Brand", M), ("Product Name", "PDRN Lip Sleeping Mask"), ("Product Type", "Overnight lip mask and balm"),
      ("Size", "10g / 0.35 oz"), ("Gender", "Unisex"), ("Suitable For", "Dry, rough or dehydrated lips"),
      ("Key Ingredients", "Salmon PDRN, collagen, peptides, shea butter"), ("Best For", "Overnight repair and daily glossy moisture")],
     [("Two uses in one pot", "a daytime glossy balm and a night-time lip mask in a single product."),
      ("Never sticky", "a soft, melting texture that feels comfortable even when applied generously."),
      ("Wake up to softer lips", "an overnight layer leaves lips smooth and ready for lipstick."),
      ("Pocket-sized", "a compact 10g jar that fits easily into a handbag or travel kit.")],
     [("Can I wear it under lipstick?", "Yes. Apply a thin layer, let it settle for a minute and blot any excess before applying lip colour."),
      ("Does it have a colour?", "It isn't sold as a tinted product. It gives a glossy, glowy finish; some users notice a faint pink sheen."),
      ("How much should I use overnight?", "Apply a generous layer at bedtime and wipe away whatever is left in the morning.")],
     "done",
     "EAN 8800289470455 = Life Pharmacy listing (PDRN Lip Sleeping Mask 10g, code ...0455) + search hits on Vitacost/Skinsort for the code. "
     "10g, non-sticky melting texture, glossy finish, PDRN + collagen + shea butter, day + overnight use (wipe excess in morning) = Ulta + StyleKorean. Peptides + adenosine = Ulta INCI. "
     "Pink sheen only mentioned by reviewers (Ulta) – worded softly. Taxonomy lip balms & treatments. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 PDRN Pink Caffeine Night Wrapping Mask 75ml
item("8800289466861", "Medicube PDRN Pink Caffeine Night Wrapping Mask 75ml", "Unisex", "26.49", 5,
     "Face Mask", "75", "ml", "face-mask", {"product-form": ["Gel"]},
     [M, "Unisex", "Skincare", "Face Mask", "Overnight Mask", "PDRN", "Caffeine", "Firming", "K-Beauty"],
     ("Medicube PDRN Pink Caffeine Night Wrapping Mask 75ml – Overnight Mask",
      "Shop Medicube PDRN Pink Caffeine Night Wrapping Mask 75ml, an overnight mask with PDRN, caffeine and niacinamide for firmer, brighter-looking skin."),
     "An overnight wrapping mask with PDRN, caffeine and niacinamide that helps you wake up to firmer, brighter, less puffy-looking skin.",
     "Medicube PDRN Pink Caffeine Night Wrapping Mask 75ml is a unisex leave-on night mask, suitable for all skin types. "
     "Smoothed on as the last step of your evening routine, its lightweight, skin-hugging formula sets into a fine film flecked with shimmering pink pearls that seals in moisture while you sleep. "
     "Salmon-derived PDRN helps skin look plumper and smoother, caffeine helps refresh skin that looks tired or puffy, and niacinamide works on dullness and uneven tone. "
     "In the morning you simply rinse it away for a dewy, luminous complexion.",
     [keys(("PDRN (sodium DNA)", "helps skin look smoother, plumper and more resilient."),
           ("Caffeine", "helps refresh dull, tired and puffy-looking skin."),
           ("Niacinamide", "helps brighten the look of uneven skin tone."),
           ("Hyaluronic acid, collagen and peptides", "hydrate and help skin look firmer.")),
      how("At night, after toner and cream, apply a thin, even layer over the whole face, avoiding the eyes and lips.",
          "Let it dry for around 15 minutes before going to bed.",
          "Remove or rinse off the next morning.")],
     [("Brand", M), ("Product Name", "PDRN Pink Caffeine Night Wrapping Mask"), ("Product Type", "Overnight wrapping face mask"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, tired or puffy-looking skin"),
      ("Key Ingredients", "PDRN, caffeine, niacinamide, hyaluronic acid, collagen, peptides"), ("Best For", "Overnight hydration, firming and radiance")],
     [("Skincare while you sleep", "the wrapping film locks in your evening routine so it keeps working overnight."),
      ("Wake-up effect", "caffeine helps tired, puffy-looking skin look fresher by morning."),
      ("Pretty pink shimmer", "fine pink pearls add a soft glow as it sets."),
      ("Easy morning routine", "just rinse it off – no scrubbing or peeling needed.")],
     [("Is this a peel-off mask?", "It sets into a light film overnight, but Medicube's instruction is to remove or rinse it off in the morning, so you don't need to peel it."),
      ("How is it different from the Collagen Night Wrapping Mask?", "This version is from the PDRN Pink range and adds caffeine for a fresher, less puffy look, alongside niacinamide for brightness."),
      ("Can I use it over my moisturiser?", "Yes. It is designed as the final step at night, applied after your toner and cream.")],
     "done",
     "EAN 8800289466861 = Superdrug mp-00542121 (PDRN Pink Caffeine Night Wrapping Mask 75ml); stockfile alt 8800289474774 = Dodoskin SKU for same product. 75ml = Superdrug + LF 17902007 + Dodoskin. "
     "PDRN + caffeine = Superdrug + LF + Dodoskin; niacinamide, hyaluronic acid, collagen, peptides = LF INCI + Dodoskin. Overnight, rinse in morning = LF + Dodoskin; after toner and cream, 15 min to dry, avoid eyes/lips = Dodoskin. "
     "Lightweight skin-hugging = Superdrug; pink pearls = Dodoskin; puffy/tired = Superdrug + Dodoskin. All skin types = Dodoskin. Superdrug files it as peel-off – not per brand directions. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 PDRN Pink Collagen Exosome Shot Serum 7500 30ml
item("8800256115549", "Medicube PDRN Pink Collagen Exosome Shot Serum 7500 30ml", "Unisex", "25.49", 5,
     "Face Serum", "30", "ml", "face-serum", {"product-form": ["Liquid"]},
     [M, "Unisex", "Skincare", "Serum", "Exosome", "PDRN", "Spicule", "Pore Care", "K-Beauty"],
     ("Medicube PDRN Pink Collagen Exosome Shot Serum 7500 30ml – Spicule",
      "Shop Medicube PDRN Pink Collagen Exosome Shot Serum 7500 30ml, a spicule serum with 7500ppm exosomes, PDRN and collagen for firmer, smoother skin."),
     "A concentrated spicule serum with 7500ppm exosomes, salmon PDRN and collagen for smoother, firmer-looking skin and refined pores.",
     "Medicube PDRN Pink Collagen Exosome Shot Serum 7500 30ml is a unisex intensive face serum, the stronger 7500ppm version of the brand's Exosome Shot. "
     "It contains fine bio-spicules – needle-like particles you press into the skin – so a light prickling or tingling, and some temporary warmth or redness, is a normal part of using it. "
     "The formula combines 7500ppm exosomes with salmon PDRN, collagen and eight types of hyaluronic acid, plus niacinamide and adenosine, to help skin look firmer, smoother and more hydrated, with pores that appear tighter and texture that looks refined. "
     "It is designed for evening use as a targeted treatment step.",
     [keys(("7500ppm exosomes", "milk- and lactobacillus-derived vesicles at the heart of the concentrated formula."),
           ("Bio-spicules", "needle-like particles that give the serum its 'shot' sensation."),
           ("Salmon PDRN and collagen", "help skin look firmer, plumper and more elastic."),
           ("Eight types of hyaluronic acid", "provide layered hydration.")),
      how("In the evening, after cleansing (and toner), press a small amount over the face, avoiding the eyes and lips.",
          "Follow with a soothing serum or moisturiser.",
          "Start with a couple of evenings a week and build up only if your skin is comfortable. Patch test first if your skin is sensitive.")],
     [("Brand", M), ("Product Name", "PDRN Pink Collagen Exosome Shot Serum 7500"), ("Product Type", "Spicule face serum (7500ppm exosomes)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; ideal for dull, dry or textured skin with visible pores"),
      ("Key Ingredients", "Exosomes, spicules, salmon PDRN, collagen, hyaluronic acid, niacinamide"), ("Best For", "Evening treatment for texture, pores and firmness")],
     [("A treatment you can feel", "the spicules give a noticeable prickle, so you know the serum is at work."),
      ("Texture and pores", "aimed at rough texture and enlarged-looking pores for a smoother, glassier finish."),
      ("Concentrated 7500 strength", "the higher-strength version of the Exosome Shot for experienced users."),
      ("Small routine, big step", "used just a few evenings a week, a 30ml bottle goes a long way.")],
     [("Is the tingling normal?", "Yes. The serum contains needle-like spicules, so a prickling feeling, warmth or mild redness can be expected for a while after application. Stop using it if the reaction is severe or doesn't settle."),
      ("How is the 7500 different from the 2000?", "The number refers to the exosome concentration. The 7500 is the stronger version; if you are new to spicule products, a lower-strength version may be a gentler start."),
      ("Can I use it every night?", "Start with about two evenings a week. If your skin tolerates it well, you can gradually use it more often. Avoid using it alongside other strong exfoliants on the same night.")],
     "done",
     "EAN 8800256115549 = Dodoskin SKU (PDRN Pink Collagen Exosome Shot Serum 7500 30ml); stockfile alt 8800289461910. 30ml + 7500ppm exosomes + salmon PDRN + collagen + 8 hyaluronic acids + niacinamide/adenosine/panthenol = Dodoskin + Cult Beauty 17750364. "
     "Spicules = Dodoskin ('needle-like', tingling/redness/heat warning) + Cult Beauty reviews ('bio spicules'). Elasticity/pores/texture/hydration = Dodoskin + Cult. Evening use + slow start = Dodoskin (2x week) + Cult (start once at night, 'twice-weekly routine'). "
     "Contains alcohol + milk (Dodoskin + Cult INCI). Supplier form 'Face Cream' but it is a serum (all sources) – taxonomy Face Serums. Different product from existing draft 'PDRN Pink Collagen Exosome Shot Serum 2000 30ml'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 PDRN Pink Collagen Glow Jelly Mist Serum 100ml
item("8800289478772", "Medicube PDRN Pink Collagen Glow Jelly Mist Serum 100ml", "Unisex", "24.99", 5,
     "Face Mist", "100", "ml", "face-serum", {"product-form": ["Liquid"]},
     [M, "Unisex", "Skincare", "Face Mist", "Mist Serum", "PDRN", "Collagen", "Hydrating", "K-Beauty"],
     ("Medicube PDRN Pink Collagen Glow Jelly Mist Serum 100ml – Face Mist",
      "Shop Medicube PDRN Pink Collagen Glow Jelly Mist Serum 100ml, a two-layer mist serum with collagen water, PDRN and niacinamide for a dewy glow."),
     "A two-layer jelly mist serum that sprays on collagen water, PDRN and niacinamide for an instant plump, dewy glow.",
     "Medicube PDRN Pink Collagen Glow Jelly Mist Serum 100ml is a unisex face mist that doubles as a serum, suitable for all skin types. "
     "Its water and oil layers mix when shaken and leave the bottle as an ultra-fine mist that spreads evenly and sinks in quickly without stickiness. "
     "Collagen water makes up most of the formula, joined by salmon PDRN, niacinamide, adenosine, hyaluronic acid and squalane to hydrate, support bounce and elasticity and brighten dull-looking skin. "
     "Spray it close for a richer serum step, or from further away for a light refresh during the day – even over make-up.",
     [keys(("Collagen water", "the main ingredient, for plump, bouncy-looking hydration."),
           ("Salmon PDRN", "helps skin look firmer and more radiant."),
           ("Niacinamide", "helps brighten a dull, uneven-looking complexion."),
           ("Hyaluronic acid and squalane", "hydrate and soften without a heavy feel.")),
      how("Shake well to mix the two layers.",
          "Close your eyes and spray evenly over the face – close to the skin as a serum step, or from 10–20cm away as a light mist.",
          "Use at the serum step of your routine or whenever skin needs a boost, including over make-up.")],
     [("Brand", M), ("Product Name", "PDRN Pink Collagen Glow Jelly Mist Serum"), ("Product Type", "Two-layer mist serum"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry or dull skin"),
      ("Key Ingredients", "Collagen water, salmon PDRN, niacinamide, hyaluronic acid, squalane"), ("Best For", "Instant hydration at home, at work or on the go")],
     [("Serum or mist – you choose", "change the spray distance to switch between a rich serum layer and a light refresh."),
      ("Glow on demand", "an instant dewy finish that brings tired skin back to life in seconds."),
      ("Make-up friendly", "the fine mist can be spritzed over make-up without disturbing it."),
      ("Handbag hero", "a 100ml bottle that is easy to keep at your desk or in your bag.")],
     [("Why do I need to shake it?", "The formula has a water layer and an oil layer. Shaking mixes them so you get the full blend of hydrating and nourishing ingredients in every spray."),
      ("Can I use it instead of a serum?", "Yes. Sprayed close to the skin and pressed in, it works as your serum step. You can still layer a moisturiser on top."),
      ("Will it make make-up slide?", "It is a fine, quick-absorbing mist that leaves no sticky residue, so a light spritz over make-up adds glow without smudging.")],
     "done",
     "EAN 8800289478772 = Superdrug mp-00530429 (PDRN Pink Collagen Glow Jelly Mist Serum 100ml) + Dodoskin SKU. 100ml = Superdrug + Dodoskin + Justmylook. "
     "Jelly-to-mist / serum + mist, plump dewy glow = Superdrug + Dodoskin + JML. Two layers, shake = Dodoskin + JML; spray distance close vs 10-20cm, over make-up = JML. "
     "Collagen water 80.9%, PDRN (sodium DNA), niacinamide, adenosine, hyaluronic acid, squalane = Dodoskin INCI; PDRN + niacinamide + hyaluronic acid = JML. Glutathione claimed by JML/Dodoskin copy but not seen in INCI – left out. "
     "All skin types = Dodoskin. Taxonomy Face Serums (as existing Kojic Acid Jelly Mist Serum draft). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 PDRN Pink Glutathione Capsule Cleansing Foam 120g
item("8800366240650", "Medicube PDRN Pink Glutathione Capsule Cleansing Foam 120g", "Unisex", "22.99", 5,
     "Cleansing Mousse", "120", "g", "face-cleanser", {"age-group": ["Adults"], "product-form": ["Foam"]},
     [M, "Unisex", "Skincare", "Cleanser", "Cleansing Foam", "PDRN", "Glutathione", "Brightening", "K-Beauty"],
     ("Medicube PDRN Pink Glutathione Capsule Cleansing Foam 120g – Face Wash",
      "Shop Medicube PDRN Pink Glutathione Capsule Cleansing Foam 120g, a micro-foam face wash with PDRN, glutathione and niacinamide for brighter skin."),
     "A brightening capsule cleansing foam that whips into a dense micro-foam, with PDRN, glutathione and niacinamide.",
     "Medicube PDRN Pink Glutathione Capsule Cleansing Foam 120g is a unisex daily face wash from the PDRN Pink range, aimed at dull, uneven-looking skin. "
     "Its capsule formula lathers into a dense, cushiony micro-foam that clears away impurities, excess oil and pore build-up without leaving skin tight. "
     "Salmon PDRN and glutathione team up with niacinamide to help even the look of skin tone and bring back radiance, while hyaluronic acid, collagen and ceramides keep the skin feeling hydrated and supported. "
     "It is gentle enough for daily use and can also be left on briefly as a quick brightening wash-off mask.",
     [keys(("Salmon PDRN", "helps skin look plumper, firmer and more luminous."),
           ("Glutathione and niacinamide", "help brighten and even the look of skin tone."),
           ("Hyaluronic acid and collagen", "help skin stay hydrated and supple after cleansing."),
           ("Ceramides", "help support the skin barrier.")),
      how("Work a small, coin-sized amount into a foam with water.",
          "Massage gently over the face in circular motions, avoiding the eyes.",
          "Rinse thoroughly with lukewarm water. For a quick brightening mask, leave the foam on for about one minute before rinsing.")],
     [("Brand", M), ("Product Name", "PDRN Pink Glutathione Capsule Cleansing Foam"), ("Product Type", "Brightening capsule cleansing foam"),
      ("Size", "120g / 4.2 oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, uneven-looking skin and visible pores"),
      ("Key Ingredients", "Salmon PDRN, glutathione, niacinamide, hyaluronic acid, collagen, ceramides"), ("Best For", "Daily morning and evening cleansing")],
     [("Dense, cushiony foam", "the capsule formula whips into a rich micro-foam that feels soft on the skin."),
      ("Brightening from step one", "glutathione and niacinamide start working on dullness as you wash."),
      ("No tight feeling", "hydrating and barrier-supporting ingredients balance the deep cleanse."),
      ("Doubles as a mask", "leave it on for a minute when your skin needs extra radiance.")],
     [("What is glutathione?", "Glutathione is an antioxidant used in skincare to help brighten the look of dull, uneven skin. Here it works alongside niacinamide and PDRN."),
      ("Can I use it as a mask?", "Yes. Apply it, leave it on for around one minute, then massage with damp hands and rinse well."),
      ("Is it good for oily skin with visible pores?", "Yes. It is designed to clear pore build-up and excess oil while keeping the skin hydrated, so it suits oily and combination skin as well as normal skin.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8800366240650 not found online; Dodoskin lists SKU 8800289461415 for the 120g foam – please check the barcode on the pack. Name + size match. "
     "120g, capsule/micro-foam, PDRN + glutathione + niacinamide + hyaluronic acid + collagen + ceramides, brightening/tone/pores = Lookfantastic 17986618 + Dodoskin + Justmylook. "
     "1-minute wash-off mask = Justmylook (Dodoskin/LF don't mention). Application: LF says damp skin, JML dry skin then add water – worded generally. All skin types = Dodoskin; daily use = LF. Contains glycolic acid (LF + Dodoskin INCI). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 PDRN Pink Niacinamide Milky Toner 150ml
item("8800256119653", "Medicube PDRN Pink Niacinamide Milky Toner 150ml", "Unisex", "22.99", 5,
     "Face Toner", "150", "ml", "face-toner", {"product-form": ["Liquid"]},
     [M, "Unisex", "Skincare", "Toner", "Milky Toner", "PDRN", "Niacinamide", "Hydrating", "K-Beauty"],
     ("Medicube PDRN Pink Niacinamide Milky Toner 150ml – Hydrating Toner",
      "Shop Medicube PDRN Pink Niacinamide Milky Toner 150ml, a light, milky toner with PDRN, niacinamide, ceramides and peptides. Free UK delivery over £40."),
     "A light, milky toner that floods skin with moisture and a pink-toned glow, with PDRN, niacinamide and ceramides.",
     "Medicube PDRN Pink Niacinamide Milky Toner 150ml is a unisex hydrating toner, suitable for all skin types including sensitive and acne-prone skin. "
     "Its milky texture feels richer than a watery toner yet absorbs quickly, with no stickiness or residue. "
     "Niacinamide helps refine texture and even the look of skin tone, PDRN (sodium DNA) supports a radiant complexion, peptides help with the look of elasticity, and ceramides, centella and panthenol support a healthy skin barrier. "
     "It has been tested as non-comedogenic, making it an easy first hydrating step after cleansing.",
     [keys(("Niacinamide", "helps refine texture and even the look of skin tone."),
           ("PDRN (sodium DNA)", "helps support a radiant, healthy-looking glow."),
           ("Peptides", "help skin look firmer and more elastic."),
           ("Ceramides, centella asiatica and panthenol", "soothe and support the skin barrier.")),
      how("After cleansing, pour an appropriate amount into your palms or onto a cotton pad.",
          "Apply following the skin's texture and pat lightly until absorbed.",
          "Follow with serum and moisturiser. Use morning and evening.")],
     [("Brand", M), ("Product Name", "PDRN Pink Niacinamide Milky Toner"), ("Product Type", "Hydrating milky toner"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive and acne-prone"),
      ("Key Ingredients", "Niacinamide, PDRN, peptides, ceramides, centella asiatica"), ("Best For", "Daily hydration after cleansing")],
     [("Milky but light", "a creamy-feeling toner that sinks in fast and never feels tacky."),
      ("Hydration you can see", "leaves a dewy, glass-like finish ready for the rest of your routine."),
      ("Gentle on breakouts", "non-comedogenic tested and suitable for acne-prone skin."),
      ("Barrier care built in", "ceramides and centella help keep skin calm and comfortable.")],
     [("What is a milky toner?", "It is a toner with a light, milk-like texture. It gives more moisture and cushion than a watery toner while still absorbing quickly."),
      ("Will it clog pores?", "It has been tested as non-comedogenic and is described as suitable for acne-prone skin."),
      ("Does it tint my skin pink?", "No. 'Pink' refers to the PDRN Pink range and its rosy, healthy-looking glow – it isn't a tinted product.")],
     "done",
     "EAN 8800256119653 = Superdrug mp-00298676 (PDRN Pink Niacinamide Milky Toner 150ml). 150ml = Superdrug + Sephora UK. Milky, light, absorbs quickly = Superdrug + Sephora. "
     "Niacinamide, PDRN, peptides, ceramides = Superdrug + Sephora INCI; centella, madecassoside, panthenol, adenosine = Sephora INCI. Non-comedogenic = Superdrug + Sephora; acne-prone/sensitive = Superdrug + Sephora (all skin types). "
     "How to use (after washing, pat in) = Sephora; morning/evening is standard toner use, not brand-stated. Superdrug: +48.3% hydration in 2 weeks (not used). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 PDRN Pink Niacinamide Whip Cleanser 120g
item("8800289473159", "Medicube PDRN Pink Niacinamide Whip Cleanser 120g", "Unisex", "22.99", 5,
     "Face Wash", "120", "g", "face-cleanser", {"age-group": ["Adults"], "product-form": ["Foam"]},
     [M, "Unisex", "Skincare", "Cleanser", "Whip Cleanser", "PDRN", "Niacinamide", "Pore Care", "K-Beauty"],
     ("Medicube PDRN Pink Niacinamide Whip Cleanser 120g – Pore Cleanser",
      "Shop Medicube PDRN Pink Niacinamide Whip Cleanser 120g, a marshmallow-like whip cleanser with PDRN and niacinamide for clear pores and bright skin."),
     "A sticky, marshmallow-like whip cleanser that clings to pores, then melts into a creamy foam – with PDRN and niacinamide.",
     "Medicube PDRN Pink Niacinamide Whip Cleanser 120g is a unisex, low-irritation face wash, suitable for all skin types including sensitive skin. "
     "Massaged onto dry skin, the whipped, marshmallow-like texture grips onto the skin to draw out dirt and pore build-up; add a splash of water and it turns into a soft, creamy foam that rinses clean. "
     "Niacinamide (20,000ppm) and PDRN target dullness and uneven-looking tone, a touch of salicylic acid helps with clogged pores, and hyaluronic acid, ceramides and madecassoside keep the skin hydrated and comfortable. "
     "It also works as a one-minute wash-off mask when skin needs a brighter, smoother look.",
     [keys(("Niacinamide (20,000ppm)", "helps brighten and even the look of skin tone."),
           ("PDRN (sodium DNA)", "helps skin look smoother and more radiant."),
           ("Salicylic acid", "helps clear dirt and oil from pores."),
           ("Hyaluronic acid, ceramides and madecassoside", "hydrate, soothe and support the skin barrier.")),
      how("Daily cleanse: massage onto dry skin, add a little water to work it into a foam, then rinse with lukewarm water.",
          "Wash-off mask: spread an even layer over dry skin, avoiding the eyes and lips, leave for one minute, massage with damp hands and rinse.")],
     [("Brand", M), ("Product Name", "PDRN Pink Niacinamide Whip Cleanser"), ("Product Type", "Whip-to-foam facial cleanser"),
      ("Size", "120g / 4.2 oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive; good for enlarged pores and dull tone"),
      ("Key Ingredients", "Niacinamide, PDRN, salicylic acid, hyaluronic acid, ceramides"), ("Best For", "Daily pore cleansing and a quick brightening mask")],
     [("A texture like no other", "the sticky, marshmallow whip clings to the skin to lift impurities before it foams."),
      ("Pores feel clearer", "a deep yet gentle cleanse for congested, uneven-looking skin."),
      ("Brightening dose", "a high level of niacinamide works on dullness as you wash."),
      ("Cleanser and mask in one", "leave it on for a minute for an instant glow-boosting treatment.")],
     [("Why apply it to dry skin?", "On dry skin the whipped texture can grip onto the skin and pores. Adding water afterwards turns it into a foam that rinses away the lifted impurities."),
      ("Is it suitable for sensitive skin?", "It is described as low-irritation and suitable for sensitive skin. It does contain salicylic acid, so avoid the eye area and patch test if you react easily."),
      ("How is it different from the Glutathione Capsule Cleansing Foam?", "Both are from the PDRN Pink range. The Whip Cleanser has a sticky, marshmallow texture and a high niacinamide dose for pores and tone, while the Capsule Foam lathers into a micro-foam with glutathione for brightening.")],
     "done",
     "EAN 8800289473159 = Carrefour UAE (product code/image = 8800289473159, PDRN Pink Niacinamide Whip Cleanser 120g). 120g = Carrefour + Feel22. "
     "Sticky marshmallow texture that clings then foams, low irritation, pores + brightening, all skin types = Carrefour + Feel22. Niacinamide 20,000ppm, PDRN 50ppm, salicylic acid, hyaluronic acid, ceramides, madecassoside = Feel22 INCI. "
     "Daily cleanse on dry skin + 1-min wash-off mask = Feel22. Sensitive skin = Feel22. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 PDRN Pink Peptide Eye Cream 30ml
item("8800256119042", "Medicube PDRN Pink Peptide Eye Cream 30ml", "Unisex", "23.99", 5,
     "Eye Contour Cream", "30", "ml", "eye-cream", {"product-form": ["Cream"]},
     [M, "Unisex", "Skincare", "Eye Cream", "Eye Serum", "PDRN", "Peptides", "Retinol", "K-Beauty"],
     ("Medicube PDRN Pink Peptide Eye Cream 30ml – Eye Cream with Retinol",
      "Shop Medicube PDRN Pink Peptide Eye Cream 30ml, a light eye cream with PDRN, peptides, retinol and caffeine for smoother, brighter under-eyes."),
     "A lightweight, silky eye cream with PDRN, peptides, gentle retinol and caffeine to smooth, firm and brighten the eye area.",
     "Medicube PDRN Pink Peptide Eye Cream 30ml is a unisex treatment for the delicate skin around the eyes, sold in some shops as the PDRN Pink Peptide Eye Serum. "
     "Its silky, fast-absorbing texture sinks in without feeling heavy or sticky. "
     "Salmon PDRN and peptides help the eye area look firmer, plumper and smoother, a gentle form of retinol softens the look of fine lines, and niacinamide, caffeine and turmeric help tired, shadowy and puffy-looking under-eyes look brighter and fresher. "
     "Use it morning and night as part of your everyday routine.",
     [keys(("Salmon PDRN", "helps the eye area look plumper and more resilient."),
           ("Peptides", "help improve the look of firmness and elasticity."),
           ("Gentle retinol", "helps soften the look of fine lines."),
           ("Niacinamide, caffeine and turmeric root extract", "help brighten and refresh tired, puffy-looking eyes.")),
      how("Morning and night, take a small amount on your ring finger.",
          "Tap gently around the eye area until absorbed, avoiding the eyes themselves.",
          "Because it contains retinol, wear sunscreen during the day.")],
     [("Brand", M), ("Product Name", "PDRN Pink Peptide Eye Cream"), ("Product Type", "Lightweight eye cream / eye serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; for fine lines, puffiness and dark circles"),
      ("Key Ingredients", "Salmon PDRN, peptides, retinol, niacinamide, caffeine, turmeric"), ("Best For", "Morning and evening eye care")],
     [("Light enough for mornings", "absorbs fast, so it sits comfortably under concealer."),
      ("Multi-tasking formula", "works on fine lines, firmness, puffiness and dullness in one step."),
      ("Gentle retinol", "a soft introduction to retinol for the delicate eye area."),
      ("Generous 30ml", "a larger size than most eye creams for twice-daily use.")],
     [("Is this the same as the PDRN Pink Peptide Eye Serum?", "Yes. Some retailers call it the Eye Serum and others the Eye Cream; it is the same 30ml PDRN Pink Peptide eye treatment."),
      ("Can I use it if I'm new to retinol?", "It contains a gentle form of retinol. Start slowly, avoid getting it in the eyes and use sunscreen in the daytime. Patch test first if your skin is sensitive."),
      ("Will it help with puffiness?", "It contains caffeine and is designed to help puffy, tired-looking eyes look fresher, alongside its smoothing and brightening benefits.")],
     "done",
     "EAN 8800256119042 = Superdrug mp-00287470 (PDRN Pink Peptide Eye Cream 30ml). 30ml = Superdrug + Lookfantastic 17753005 ('Eye Serum'). Lightweight, fast-absorbing = Superdrug + LF. "
     "PDRN, peptides, retinol, niacinamide, caffeine = Superdrug + LF; turmeric = Superdrug. Fine lines/firmness/brightening = Superdrug + LF; puffiness/dark circles = Superdrug. "
     "How to use (ring finger, morning + night) = LF; SPF advice = general retinol guidance. Superdrug clinical figures not used. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c27")
