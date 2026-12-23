import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"
MO["product-form"]["Lotion"] = "652383027540"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c29"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SK = "Skincare"; RV = "Revox"; SC = GPC["skin-care"]
REV_SRC = "revoxb77.com"

# ---------------------------------------------------------------- 1 Medicube PDRN Pink Collagen Bubble Serum 95ml
item(SK, "8800289478796", "Medicube PDRN Pink Collagen Bubble Serum 95ml", "Medicube", "Unisex", "24.99", 5,
     "Face Serum", "95", "ml", "face-serum", SC, {"product-form": ["Foam"]},
     ["Medicube", "Unisex", "Skincare", "Face Serum", "PDRN", "Collagen", "Niacinamide", "K-Beauty"],
     ("Medicube PDRN Pink Collagen Bubble Serum 95ml – Korean Glow Serum",
      "Shop Medicube PDRN Pink Collagen Bubble Serum 95ml, a light Korean bubble serum with PDRN, collagen and niacinamide for hydrated, glowing skin."),
     "A playful Korean bubble serum that melts into the skin, pairing PDRN with collagen and niacinamide for a plump, glowing finish.",
     "Medicube PDRN Pink Collagen Bubble Serum 95ml is a unisex Korean face serum with a lightweight formula that turns into a soft bubble texture as you apply it. "
     "Shaken before use, it spreads easily, absorbs quickly and leaves skin feeling hydrated, smooth and refreshed rather than sticky. "
     "PDRN (sodium DNA) is combined with collagen, niacinamide, adenosine and several forms of hyaluronic acid to help skin look more radiant, supple and even.",
     [keys(("PDRN (sodium DNA)", "the headline ingredient of Medicube's PDRN Pink range, used to help boost the look of radiance."),
           ("Collagen", "helps support the look of elasticity and bounce."),
           ("Niacinamide", "helps skin look more even and refined."),
           ("Adenosine and hyaluronic acid", "help smooth the look of fine lines and keep skin hydrated."),
           ("Ceramide NP and panthenol", "comforting ingredients that support the moisture barrier.")),
      how("Shake the bottle well to activate the formula.",
          "After cleansing and toning, apply an appropriate amount evenly over the face.",
          "Massage gently in circular motions until absorbed – there is no need to rinse.",
          "Follow with your moisturiser.")],
     [("Brand", "Medicube"), ("Product Name", "PDRN Pink Collagen Bubble Serum"), ("Product Type", "Leave-on bubble face serum"),
      ("Volume", "95ml / 3.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types (patch test if sensitive)"),
      ("Key Ingredients", "PDRN (sodium DNA), collagen, niacinamide, adenosine, hyaluronic acid"), ("Best For", "Daily hydration and a glowing, plump-looking complexion")],
     [("A fun bubble texture", "the serum turns into soft bubbles that melt into the skin, making the routine feel like a treat."),
      ("Glow without stickiness", "absorbs quickly and leaves a fresh, non-sticky finish under moisturiser."),
      ("A generous 95ml", "a larger bottle than most serums, so it lasts through plenty of routines."),
      ("K-beauty favourite", "part of Medicube's popular PDRN Pink collection.")],
     [("Is this a cleanser or a serum?", "It is a leave-on serum. Despite the bubbles, you massage it in until absorbed and do not rinse it off."),
      ("Why do I need to shake it?", "Shaking mixes the formula and activates the bubble texture before you apply it."),
      ("Does it contain retinol?", "Retinol appears in the ingredient list, but it is not the main active. If you already use a strong retinoid, introduce it gradually and wear SPF during the day.")],
     "needs-review",
     "NEEDS REVIEW: supplier vendor field said 'Mediheal' but the product is Medicube (name + Superdrug + Sukoshi + Yami) – vendor set to Medicube (matches existing Medicube listings), please confirm. "
     "EAN 8800289478796 = Superdrug (marketplace) + Dodoskin SKU. 95ml = Superdrug + Sukoshi + Yami + Dodoskin. Bubble texture that melts into skin = Superdrug + Sukoshi + Yami. "
     "Sodium DNA (PDRN), collagen, niacinamide, adenosine, retinol, ceramide NP, hyaluronic acids = Sukoshi + Dodoskin INCI; panthenol = Yami + Dodoskin. Shake, apply, massage in (leave-on) = Sukoshi + Yami. "
     "All skin types = Yami + Dodoskin specs. Yami's '99% salmon PDRN' and '5% niacinamide' only on one source – left out. Dodoskin wrongly describes it as a gel-to-foam cleanser – ignored. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Neutrogena Hydro Boost Gel Cream 50ml
item(SK, "3574661287256", "Neutrogena Hydro Boost Gel Cream 50ml", "Neutrogena", "Women", "16.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SC, {"age-group": ["Adults"], "product-form": ["Cream"]},
     ["Neutrogena", "Women", "Skincare", "Moisturiser", "Gel Cream", "Hydro Boost", "Hyaluronic Acid", "Oil-Free"],
     ("Neutrogena Hydro Boost Gel Cream 50ml – Hyaluronic Acid Moisturiser",
      "Shop Neutrogena Hydro Boost Gel Cream 50ml, an oil-free hyaluronic acid moisturiser with ceramides for up to 72-hour hydration. Free UK delivery over £40."),
     "A cushiony, oil-free gel cream that floods dry skin with hyaluronic acid and keeps it comfortable for up to 72 hours.",
     "Neutrogena Hydro Boost Gel Cream 50ml is a women's daily face moisturiser that combines the fresh feel of a gel with the comfort of a cream. "
     "It absorbs quickly without feeling greasy, making it a good choice for dry and dehydrated skin that still wants a light texture. "
     "The current formula contains 20% more hyaluronic acid than the previous version, alongside ceramides, amino acids and electrolytes, and is clinically proven to hydrate for up to 72 hours.",
     [keys(("Hyaluronic acid (sodium hyaluronate)", "draws in and holds moisture – 20% more than the previous formula."),
           ("Ceramide NP", "helps support the skin's moisture barrier."),
           ("Amino acids and electrolytes", "work with the skin's natural moisturising factors."),
           ("Glycerin and urea", "classic humectants that keep skin soft and supple.")),
      how("Cleanse your face, rinse with lukewarm water and pat dry.",
          "Dispense a 5p-sized amount and dot it over the face and neck.",
          "Massage in until absorbed, morning and night.",
          "Wait a few minutes before applying make-up or other products.")],
     [("Brand", "Neutrogena"), ("Product Name", "Hydro Boost Gel Cream"), ("Product Type", "Hydrating gel-cream moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "Dry and dehydrated skin"),
      ("Key Ingredients", "Hyaluronic acid, ceramide NP, amino acids, electrolytes, glycerin"), ("Best For", "Morning and evening hydration, under make-up")],
     [("Up to 72-hour hydration", "clinically proven, long-lasting moisture from a single daily routine."),
      ("Light but comforting", "a creamier take on the Hydro Boost gel that still sinks in fast."),
      ("Oil-free and fragrance-free", "a simple formula developed with dermatologists."),
      ("Recyclable glass jar", "comes in a glass jar and carton that are fully recyclable.")],
     [("What is the difference between the Gel Cream and the Water Gel?", "Both use hyaluronic acid, but the Gel Cream has a richer, creamier texture designed for dry skin, while the Water Gel is lighter and more watery."),
      ("Can I wear it under make-up?", "Yes. It absorbs quickly – leave it a few minutes before applying foundation."),
      ("Will it clog pores?", "It is oil-free and described by retailers as non-comedogenic, so it suits most skin that dislikes heavy creams.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 3574661287256 not found on any retailer page; Superdrug and Well Pharmacy show 3574661287232 for Hydro Boost Gel Cream 50ml – possibly a different market/packaging code, please check the pack. "
     "50ml gel cream = Tesco + Superdrug + Well + Lookfantastic. Hyaluronic acid = all; 20% more HA vs previous formula + up to 72h hydration = Tesco + Well. Ceramide NP, glycerin, urea, amino acids = Tesco INCI + Well. "
     "Oil-free = Tesco + Superdrug + Well; fragrance-free = Superdrug + Well; non-comedogenic + recyclable glass jar = Well only (wording kept soft). Dry skin = Superdrug + LF title; Well says all skin types. "
     "How to use = Tesco (5p amount) + Superdrug + Well (morning and night). Supplier gender Women kept (retailers do not gender it).")

# ---------------------------------------------------------------- 3 Revox AHA 30%
item(SK, "5060565101333", "Revox B77 Just AHA Acids 30% Peeling Solution 30ml", RV, "Unisex", "14.49", 5,
     "Face Serum", "30", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Face Serum", "Exfoliator", "AHA", "Peeling Solution", "Vegan"],
     ("Revox B77 Just AHA Acids 30% Peeling Solution 30ml – Face Exfoliant",
      "Shop Revox B77 Just AHA Acids 30% Peeling Solution 30ml, a vegan fruit acid peel that smooths rough texture and evens tone. Free UK delivery over £40."),
     "A weekly fruit-acid peel that resurfaces dull, rough skin for a smoother, fresher-looking complexion.",
     "Revox B77 Just AHA Acids 30% Peeling Solution 30ml is a unisex at-home face peel with a 30% alpha hydroxy acid blend and a pH of 4. "
     "Applied to dry skin and rinsed off after 10–15 minutes, it exfoliates the surface layers to target uneven tone, fine lines and rough texture. "
     "The light, fast-absorbing liquid is enriched with apple, kiwi and lime juices, and is vegan and free from fragrance, oil, alcohol and silicones.",
     [keys(("AHA acids 30%", "alpha hydroxy acids that loosen dull surface cells for a smoother feel."),
           ("Apple, kiwi and lime juices", "fruit extracts that sit at the heart of the formula."),
           ("pH 4", "an acidic pH designed for effective exfoliation.")),
      how("Use in the evening, 1–3 times a week.",
          "Apply 4–5 drops to clean, completely dry skin, avoiding the eye area, and massage gently.",
          "Leave for 10–15 minutes, then rinse thoroughly with water.",
          "Let skin dry before your next product. Do not combine with other direct acids or vitamin A.",
          "Patch test first on the inner elbow. Wear sunscreen during use and for a week after; do not use on irritated or damaged skin, and rinse off at once if it stings or burns.")],
     [("Brand", "Revox B77"), ("Product Name", "Just AHA Acids 30% Peeling Solution"), ("Product Type", "Rinse-off AHA face peel"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination, oily and acne-prone skin"),
      ("Key Ingredients", "30% AHA blend, apple, kiwi and lime juices"), ("Best For", "A weekly evening resurfacing treatment")],
     [("Salon-style results at home", "a concentrated peel that fits into a 15-minute evening ritual."),
      ("Smoother, brighter-looking skin", "targets rough texture, uneven tone and the look of fine lines."),
      ("Clean formula", "vegan, cruelty-free and free from fragrance, oil, alcohol and silicones."),
      ("Small bottle, big value", "only a few drops per use, a few times a week.")],
     [("Do I need to rinse it off?", "Yes. This is a rinse-off peel: leave it on for 10–15 minutes, then rinse thoroughly with water."),
      ("Can I use it with retinol?", "No. Revox advises not combining it with other direct acids or vitamin A products – use them on different nights."),
      ("Is it suitable for beginners?", "At 30% it is a strong peel. Always patch test first, start with once a week and use sunscreen every day while using it.")],
     "done",
     "EAN 5060565101333 = Notino UK image files. 30ml, 30% AHA, apple/kiwi/lime juices = revoxb77.com + Notino UK INCI. Peeling/exfoliating, uneven tone, fine lines, texture = brand + Notino. "
     "pH 4, use 1–3x/week PM, 4–5 drops, rinse after 10–15 min, patch test, SPF for a week, no acids/vit A = revoxb77.com (Notino gives only general use, no rinse info – brand instructions used). "
     "Vegan, fragrance/oil/alcohol/silicone-free = brand + Notino. Skin types oily/normal/combination/acne-prone = brand + Notino. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Revox Argan Oil
item(SK, "5060565101319", "Revox B77 Just Argan Oil 100% 30ml", RV, "Unisex", "16.49", 5,
     "Face Serum", "30", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Face Oil", "Argan Oil", "Dry Skin", "Vegan", "Fragrance-Free"],
     ("Revox B77 Just Argan Oil 100% 30ml – Nourishing Face Oil",
      "Shop Revox B77 Just Argan Oil 100% 30ml, a pure, fragrance-free argan face oil with vitamin E that nourishes dry, dull skin. Free UK delivery over £40."),
     "A pure argan kernel oil that sinks in fast, leaving dry, tired skin soft, nourished and glowing.",
     "Revox B77 Just Argan Oil 100% 30ml is a unisex face oil made from argan kernel oil with a touch of vitamin E, and nothing else. "
     "It feels silky rather than greasy and absorbs quickly, making it an easy final step for normal, dry and very dry skin. "
     "Rich in essential fatty acids and antioxidant vitamin E, it helps soften the look of fine lines, support the skin barrier and bring back radiance to dull skin.",
     [keys(("Argania spinosa kernel oil", "argan oil rich in essential fatty acids for deep nourishment."),
           ("Vitamin E (tocopheryl acetate)", "an antioxidant that helps protect skin.")),
      how("After cleansing and drying the skin, warm a few drops between your fingertips.",
          "Massage gently over the whole face and neck for a few minutes.",
          "Use daily, or as needed – ideally as the last step of your evening routine.",
          "Do not layer with other oils or oil-based products. Patch test before first use.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Argan Oil 100%"), ("Product Type", "Pure face oil"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry and very dry skin"),
      ("Key Ingredients", "Argan kernel oil, vitamin E"), ("Best For", "Evening nourishment, especially in colder months")],
     [("Just two ingredients", "argan oil and vitamin E – a short, transparent formula."),
      ("Non-greasy finish", "absorbs quickly and leaves skin soft rather than oily."),
      ("Comfort for dry skin", "replenishes skin that feels tight, dry or dull."),
      ("Vegan and fragrance-free", "cruelty-free and free from fragrance, alcohol and silicones.")],
     [("Can I use it on my hair too?", "Revox's FAQ says it can be applied to hair – a drop or two on the ends helps smooth dryness."),
      ("When should I apply it?", "Use it as the last step of your evening routine, after serums, so it seals everything in."),
      ("Which Revox products pair well with it?", "Revox suggests pairing it with its Niacinamide 10% or Hyaluronic Acid 5% serums – apply those first, then the oil.")],
     "done",
     "EAN 5060565101319 = supplier; not seen on retailer pages (Lyko also sells a 'Bio Argan Oil 100% Pure' version – different listing). 30ml, argan kernel oil + tocopheryl acetate = revoxb77.com INCI; argan + vitamin E/fatty acids = PromoFarma. "
     "Non-greasy fast absorbing, antioxidant, dry/dull skin, fine lines = brand + PromoFarma. Normal/dry/very dry skin, how to use, no other oils, hair use (FAQ), pairings = revoxb77.com. "
     "Vegan/cruelty-free/fragrance/alcohol/silicone-free = brand. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Revox Azelaic Acid 10%
item(SK, "5060565102835", "Revox B77 Just Azelaic Acid 10% Brightening Solution 30ml", RV, "Unisex", "16.49", 5,
     "Face Cream", "30", "ml", "face-serum", SC, {"product-form": ["Lotion"]},
     [RV, "Unisex", "Skincare", "Face Treatment", "Azelaic Acid", "Brightening", "Blemish-Prone Skin", "Vegan"],
     ("Revox B77 Just Azelaic Acid 10% Brightening Solution 30ml – Blemish",
      "Shop Revox B77 Just Azelaic Acid 10% Brightening Solution 30ml, a light vegan emulsion that targets blemishes and dark spots. Free UK delivery over £40."),
     "A water-light azelaic acid emulsion that tackles blemishes and dark spots for a clearer, brighter-looking complexion.",
     "Revox B77 Just Azelaic Acid 10% Brightening Solution 30ml is a unisex evening face treatment with a light, water-based emulsion texture. "
     "Built around 10% azelaic acid, it targets the causes of imperfections, refines the skin's surface and helps fade the look of dark spots and uneven tone. "
     "It absorbs quickly and is vegan and free from fragrance, oil and alcohol, making it a good fit for oily, combination and blemish-prone skin.",
     [keys(("Azelaic acid 10%", "helps reduce the look of blemishes, dark spots and uneven tone."),
           ("Silky emulsion base", "a water-light texture that absorbs quickly without heaviness.")),
      how("Use in the evening only.",
          "Apply a small amount to clean, completely dry skin, avoiding the eye area.",
          "Massage gently until absorbed and let it dry before applying moisturiser.",
          "Do not combine with direct acids or retinoids. Patch test first and wear sunscreen during use and for a week after; avoid inflamed, sunburnt or irritated skin.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Azelaic Acid 10% Brightening Solution"), ("Product Type", "Brightening face emulsion"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and blemish-prone skin"),
      ("Key Ingredients", "Azelaic acid 10%"), ("Best For", "Evening care for blemishes, marks and dull tone")],
     [("Clearer-looking skin", "targets imperfections and helps blur the look of dark spots."),
      ("Lightweight feel", "a refreshing emulsion that sits comfortably under moisturiser."),
      ("Simple and vegan", "fragrance-, oil- and alcohol-free and dermatologically tested."),
      ("Fits any budget", "a focused 10% treatment at an accessible price.")],
     [("Is it a cream or a serum?", "It is a light emulsion – somewhere between a serum and a fluid cream – used as a treatment step before your moisturiser."),
      ("Can I use it in the morning?", "Revox recommends evening use only. Use sunscreen during the day while using it."),
      ("Can I pair it with other Revox products?", "Revox suggests their Salicylic Acid for rough texture or Argan Oil for dry skin, but not other direct acids or retinoids in the same routine.")],
     "done",
     "EAN 5060565102835 = Notino UK image files. 30ml, 10% azelaic acid, INCI = Notino UK + ORAS. Brightening, blemishes, dark spots, uneven tone = Notino + ORAS. Water-light emulsion = Notino. "
     "Oily/combination/problem skin = Notino + ORAS. Evening use on dry skin, avoid eyes, follow with moisturiser = Notino + ORAS; no acids/retinoids, SPF a week after, patch test, pairings = ORAS (Revox official reseller). "
     "Vegan, fragrance/oil/alcohol-free = Notino. Supplier form 'Face Cream' kept in sheet; title drops 'Face Cream'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Revox Caffeine 5%
item(SK, "5060565101340", "Revox B77 Just Caffeine 5% Eye Contour Serum 30ml", RV, "Unisex", "14.49", 5,
     "Eye Contour Serum", "30", "ml", "eye-cream", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Eye Serum", "Caffeine", "Dark Circles", "Puffiness", "Vegan"],
     ("Revox B77 Just Caffeine 5% Eye Contour Serum 30ml – Depuffing",
      "Shop Revox B77 Just Caffeine 5% Eye Contour Serum 30ml, a vegan morning eye serum with caffeine and green tea for puffiness and dark circles."),
     "A wake-up serum for tired eyes – 5% caffeine and green tea to visibly depuff and brighten the eye area.",
     "Revox B77 Just Caffeine 5% Eye Contour Serum 30ml is a unisex morning eye treatment for dull, tired-looking skin around the eyes. "
     "Caffeine has a tightening effect that helps reduce the look of puffiness and dark circles, while also acting as an antioxidant against everyday stressors such as pollution. "
     "Green tea leaf extract adds extra antioxidant care, and the fluid formula absorbs easily with a pH of 5.5. It is vegan and free from fragrance, oil, alcohol and silicones.",
     [keys(("Caffeine 5%", "helps tighten and reduce the look of puffiness and dark circles."),
           ("Green tea leaf extract", "an antioxidant botanical that supports tired-looking skin.")),
      how("Use every morning.",
          "Apply 4–5 drops to cleansed, completely dry skin around the eyes.",
          "Gently tap in until absorbed and let it dry.",
          "Follow with moisturiser or oils. Avoid evening use, as Revox notes it may dehydrate the skin. Patch test before first use.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Caffeine 5% Eye Contour Serum"), ("Product Type", "Eye contour serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for tired under-eyes"),
      ("Key Ingredients", "Caffeine 5%, green tea leaf extract"), ("Best For", "Morning depuffing before make-up")],
     [("A morning pick-me-up", "helps eyes look fresher after a short night."),
      ("Light, easy texture", "a fluid serum that absorbs quickly and sits well under concealer."),
      ("Gentle formula", "pH 5.5, fragrance-free and dermatologically tested."),
      ("Generous 30ml", "a larger bottle than most eye treatments.")],
     [("Can I use it at night?", "Revox recommends mornings only, as caffeine may dehydrate the skin when used in the evening."),
      ("Will it help with dark circles?", "It is designed to reduce the appearance of puffiness and dark circles; results vary depending on what causes them."),
      ("Can I apply concealer on top?", "Yes. Let it dry completely, then apply your eye cream and make-up as usual.")],
     "done",
     "EAN 5060565101340 = Galaxus DE (GTIN). 30ml, caffeine 5%, green tea (camellia sinensis) extract = revoxb77.com INCI + Skinsort + Galaxus (caffeine). Eye contour serum, fluid = brand + Galaxus. "
     "Puffiness/dark circles, antioxidant, pH 5.5, AM only, 4–5 drops, tap in, avoid evening use = revoxb77.com. All skin types = brand + Galaxus. Vegan/fragrance-free/oil-free = brand + Skinsort. Supplier gender Unisex kept (Galaxus lists women).")

# ---------------------------------------------------------------- 7 Revox Coenzyme Q10
item(SK, "5060565101388", "Revox B77 Just Coenzyme Q10 Anti-Ageing Serum 30ml", RV, "Unisex", "16.49", 5,
     "Face Serum", "30", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Face Serum", "Coenzyme Q10", "Anti-Ageing", "Vitamin E", "Mature Skin"],
     ("Revox B77 Just Coenzyme Q10 Anti-Ageing Serum 30ml – Antioxidant Serum",
      "Shop Revox B77 Just Coenzyme Q10 Anti-Ageing Serum 30ml, a light oil-based serum with Q10 and vitamin E for mature, dry skin. Free UK delivery over £40."),
     "A silky, antioxidant-rich night serum where coenzyme Q10 and vitamin E help mature skin look firmer and smoother.",
     "Revox B77 Just Coenzyme Q10 Anti-Ageing Serum 30ml is a unisex face and neck serum for mature and dry skin showing signs of ageing. "
     "Coenzyme Q10 is naturally found in the skin and acts as an antioxidant against free radicals; here it supports the look of elasticity and helps soften the appearance of wrinkles and expression lines. "
     "Vitamin E adds further antioxidant protection in a light, oil-like, water-free base that feels nourishing without greasiness – only a few drops are needed.",
     [keys(("Coenzyme Q10 (ubiquinone)", "an antioxidant that helps skin look firmer and smoother."),
           ("Vitamin E (tocopheryl acetate)", "protects against oxidative stress and conditions the skin."),
           ("Caprylic/capric triglyceride", "a light emollient base that carries the actives.")),
      how("Use every evening after cleansing.",
          "Apply 4–5 drops to the face and neck, avoiding the eye area.",
          "Massage until absorbed and let it settle before moisturiser.",
          "Do not combine with other nourishing oils. Patch test before first use.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Coenzyme Q10 Anti-Ageing Serum"), ("Product Type", "Antioxidant face serum (water-free)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Mature and dry skin"),
      ("Key Ingredients", "Coenzyme Q10, vitamin E"), ("Best For", "A nightly anti-ageing step")],
     [("Targets visible ageing", "helps smooth the look of wrinkles and improve elasticity."),
      ("Antioxidant care", "Q10 and vitamin E help defend skin against free radicals."),
      ("A little goes a long way", "a few drops cover the face and neck."),
      ("Vegan formula", "vegan, cruelty-free and fragrance-free.")],
     [("Is it oily?", "It has a light, oil-like texture because it is water-free, but it absorbs without feeling greasy. Very oily skin may prefer to use less."),
      ("Can I use it with vitamin C?", "Yes. Revox says it can be used with its Just Vitamin C 20% serum."),
      ("Morning or night?", "Revox recommends evening use, every night, before moisturiser.")],
     "done",
     "EAN 5060565101388 = supplier (not seen on retailer pages). 30ml, Q10 + vitamin E = revoxb77.com + PromoFarma. Wrinkles/elasticity/antioxidant = brand + PromoFarma. Mature/dry skin = brand; PromoFarma says all skin types incl. mature. "
     "INCI caprylic/capric triglyceride, ubiquinone, tocopheryl acetate, BHT = brand; Skinsort also lists cyclopentasiloxane, so 'silicone-free' NOT claimed. PM daily, 4–5 drops, no other oils, vitamin C pairing, water-free = revoxb77.com. "
     "Title uses UK 'Anti-Ageing' (supplier 'Anti-aging Face Serum'). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Revox Glycolic 20%
item(SK, "5060565101425", "Revox B77 Just Glycolic Acid 20% Toning Solution 30ml", RV, "Unisex", "16.49", 5,
     "Face Serum", "30", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Face Serum", "Glycolic Acid", "Exfoliator", "Pigmentation", "Vegan"],
     ("Revox B77 Just Glycolic Acid 20% Toning Solution 30ml – AHA Treatment",
      "Shop Revox B77 Just Glycolic Acid 20% Toning Solution 30ml, a vegan rinse-off AHA treatment for pigmentation, uneven tone and dull-looking skin."),
     "A concentrated glycolic acid treatment that renews dull skin and helps fade the look of pigmentation for a fresher, dewier glow.",
     "Revox B77 Just Glycolic Acid 20% Toning Solution 30ml is a unisex exfoliating treatment for the face and neck with a pH of 4. "
     "Glycolic acid has small molecules that penetrate well, so routine use helps the skin renew itself and look fresher, smoother and more even. "
     "It is designed to target pigmentation, uneven skin tone and signs of ageing, and is used as a short, rinse-off evening treatment once or twice a week.",
     [keys(("Glycolic acid 20%", "an alpha hydroxy acid that exfoliates and encourages skin renewal."),
           ("pH 4", "formulated for effective yet controlled exfoliation.")),
      how("Use in the evening, 1–2 times a week.",
          "Apply 4–5 drops to clean, completely dry skin, avoiding the eye area, and massage gently.",
          "Rinse thoroughly with water after 10–15 minutes and let skin dry before the next product.",
          "Do not combine with other exfoliating acids or retinoids. Patch test first, avoid irritated or sunburnt skin and wear sunscreen during use and for a week after.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Glycolic Acid 20% Toning Solution"), ("Product Type", "Rinse-off glycolic acid treatment"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination, oily, acne-prone and pigmented skin"),
      ("Key Ingredients", "Glycolic acid 20%"), ("Best For", "Weekly evening renewal for marks and uneven tone")],
     [("Visible renewal", "helps skin look fresher and more even with regular use."),
      ("Targets pigmentation", "a focused option for marks, uneven tone and dullness."),
      ("Quick routine", "on, wait 10–15 minutes, rinse off – once or twice a week."),
      ("Clean formula", "vegan, cruelty-free and free from fragrance, oil, alcohol and silicones.")],
     [("Is this a daily toner?", "No. Despite the name it is a strong 20% treatment used only once or twice a week and rinsed off after 10–15 minutes."),
      ("What should I pair it with?", "Revox suggests following with its Argan Oil 100% to nourish; avoid other acids and retinoids on the same night."),
      ("Do I need sunscreen?", "Yes. Use sunscreen every day while using it and for a week after, as acids make skin more sensitive to the sun.")],
     "done",
     "EAN 5060565101425 = supplier (not seen on retailer pages). 30ml, 20% glycolic acid, toning/exfoliating face and neck, pigmentation/uneven tone/ageing = revoxb77.com + PromoFarma. "
     "pH 4, INCI, skin types, PM 1–2x/week, 4–5 drops, rinse after 10–15 min, patch test, SPF a week, argan oil pairing = revoxb77.com (PromoFarma gives no usage). Vegan etc. = brand. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Revox Glycolic 7% Toner 250ml
item(SK, "5060565105935", "Revox B77 Just Glycolic Acid 7% Toner 250ml", RV, "Unisex", "14.49", 5,
     "Face Toner", "250", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [RV, "Unisex", "Skincare", "Toner", "Glycolic Acid", "Exfoliating Toner", "Aloe Vera", "Vegan"],
     ("Revox B77 Just Glycolic Acid 7% Toner 250ml – Exfoliating Toner",
      "Shop Revox B77 Just Glycolic Acid 7% Toner 250ml, a gentle exfoliating toner with aloe vera and hyaluronic acid for smoother, brighter skin."),
     "A gentle glycolic toner, softened with aloe vera, that smooths texture and brings back radiance swipe by swipe.",
     "Revox B77 Just Glycolic Acid 7% Toner 250ml is a unisex exfoliating toner for the face and neck, made for skin prone to blemishes, pigmentation or early signs of ageing. "
     "At 7%, glycolic acid gently exfoliates the surface to brighten, even out tone and refine the look of pores and fine lines. "
     "Aloe vera, panthenol, urea and hyaluronic acid are added to keep skin comfortable while it works, in a large 250ml bottle for regular use.",
     [keys(("Glycolic acid 7%", "a gentle AHA that smooths and brightens."),
           ("Aloe vera leaf extract", "a soothing botanical."),
           ("Hyaluronic acid and urea", "help keep skin hydrated."),
           ("Panthenol", "comforting pro-vitamin B5.")),
      how("Use in the evening, a few times a week.",
          "Apply with a cotton pad to clean, completely dry skin on the face and neck, avoiding the eye area.",
          "Follow with your serum and moisturiser; if you feel stinging or burning, rinse with plenty of water.",
          "Do a sensitivity test first, do not use on sensitive or irritated skin, avoid combining with other direct acids or retinoids, and use sun protection.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Glycolic Acid 7% Toner"), ("Product Type", "Exfoliating face toner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination, oily and blemish-prone skin"),
      ("Key Ingredients", "Glycolic acid 7%, aloe vera, hyaluronic acid, urea, panthenol"), ("Best For", "Regular evening exfoliation for texture and glow")],
     [("Gentle everyday-strength exfoliation", "a milder 7% acid that is easy to fit into an evening routine."),
      ("Brighter, smoother skin", "helps even tone and refine the look of pores."),
      ("Soothing extras", "aloe vera and panthenol help balance the acid."),
      ("Big 250ml bottle", "plenty of product for months of use.")],
     [("How is this different from the Glycolic Acid 20%?", "This toner is a gentler 7% swipe-on step that stays on the skin, while the 20% solution is a stronger rinse-off treatment used once or twice a week."),
      ("Do I rinse it off?", "No – apply with a cotton pad and continue your routine. Only rinse with water if you feel stinging or burning."),
      ("Can sensitive skin use it?", "Revox advises against using it on sensitive or irritated skin; it is best for normal, oily and combination skin.")],
     "done",
     "EAN 5060565105935 = Notino UK image files + Wlidaty. 250ml, 7% glycolic acid, exfoliating toner face and neck = Notino UK + Lyko. Aloe vera = Notino + Lyko; HA, urea, panthenol = Notino INCI (+ Lyko staff comment). "
     "Brightening, tone, pores, fine lines, acne/pigmentation/early ageing = Notino; smoother texture/radiance = Lyko. Cotton pad on dry skin = Notino + Lyko; PM, few times weekly, no acids/retinoids, sensitivity test, sun protection, not for sensitive skin = Lyko. "
     "Skin types oily/normal/combination/problem = Notino. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Revox HA 3% Face Wash 250ml
item(SK, "5060565104976", "Revox B77 Just Hyaluronic Acid 3% Hydrating Face Wash 250ml", RV, "Unisex", "16.49", 5,
     "Face Wash", "250", "ml", "face-cleanser", SC, {"product-form": ["Gel"]},
     [RV, "Unisex", "Skincare", "Cleanser", "Face Wash", "Hyaluronic Acid", "Hydrating", "Vegan"],
     ("Revox B77 Just Hyaluronic Acid 3% Hydrating Face Wash 250ml",
      "Shop Revox B77 Just Hyaluronic Acid 3% Hydrating Face Wash 250ml, a vegan gel cleanser that removes impurities without leaving skin feeling tight."),
     "A hydrating gel face wash with hyaluronic acid that cleans thoroughly but never leaves skin feeling tight.",
     "Revox B77 Just Hyaluronic Acid 3% Hydrating Face Wash 250ml is a unisex daily gel cleanser suitable for all skin types, and especially kind to dry, dehydrated and sensitive skin. "
     "It lathers lightly to lift away impurities, excess oil and the build-up of the day or night, while hyaluronic acid helps the skin hold on to moisture. "
     "With a skin-friendly pH of 5.5 and no fragrance, oil, alcohol or silicones, it is a simple first step for morning and evening routines.",
     [keys(("Hyaluronic acid 3% (sodium hyaluronate)", "binds water to help keep skin hydrated as you cleanse."),
           ("Glycerin", "a humectant that helps prevent that tight, stripped feeling."),
           ("Inulin and alpha-glucan oligosaccharide", "prebiotic ingredients included in the formula.")),
      how("Use morning and evening.",
          "Apply a small amount to a wet face, avoiding the eye area.",
          "Massage gently into a light lather.",
          "Rinse well with lukewarm water and continue your routine. Revox suggests its Squalane Cleanser first for a double cleanse.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Hyaluronic Acid 3% Hydrating Face Wash"), ("Product Type", "Hydrating gel face wash"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including dry, dehydrated and sensitive"),
      ("Key Ingredients", "Hyaluronic acid, glycerin, inulin"), ("Best For", "Daily morning and evening cleansing")],
     [("Clean, not stripped", "removes impurities while helping skin stay soft and comfortable."),
      ("pH 5.5", "a balanced cleanser that suits daily use."),
      ("Fragrance-free and vegan", "dermatologically tested and cruelty-free."),
      ("Large 250ml bottle", "a generous size for twice-daily cleansing.")],
     [("Does it remove make-up?", "It cleans away daily impurities and oil. For heavy make-up or SPF, Revox suggests double cleansing with its Squalane Cleanser first."),
      ("Is it suitable for oily skin?", "Yes. It is made for all skin types and lifts excess oil, while the hyaluronic acid keeps skin from feeling tight."),
      ("Does it foam?", "It is a gel that forms a light lather when massaged onto wet skin.")],
     "done",
     "EAN 5060565104976 = Notino IE image files + Loja Glamourosa. 250ml, gel face wash with sodium hyaluronate, glycerin = revoxb77.com INCI + Notino IE. Removes impurities, not tight = brand + Notino. "
     "All skin types incl. dry/sensitive = brand + Notino. AM/PM on damp face, lather, rinse = brand + Notino. pH 5.5, fragrance/oil/alcohol/silicone-free, squalane double cleanse, inulin = brand; vegan + dermatologically tested = brand + Notino. "
     "Contains SLS (not stated in copy). Supplier gender Unisex kept.")

if __name__ == "__main__":
    for p in P:
        print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
    write_outputs(OUT)
