import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
TAXON["makeup-remover"] = "hb-3-2-9-11"  # Skin Care > Makeup Removers (looked up 23/12/2026)

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SP = "Skin Proud"
SK = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Bright Boost 2% Vitamin C Serum 25ml
item("Skincare", "5056183609306", "Skin Proud Bright Boost 2% Vitamin C Serum 25ml", SP, "Women", "16.99", 5,
     "Face Serum", "25", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [SP, "Women", "Skincare", "Face Serum", "Vitamin C", "Brightening", "Kakadu Plum", "Vegan"],
     ("Skin Proud Bright Boost 2% Vitamin C Serum 25ml – Brightening Serum",
      "Shop Skin Proud Bright Boost 2% Vitamin C Serum 25ml, a lightweight brightening serum with kakadu plum, lemon extract and vitamin E for a fresh glow."),
     "A light, glow-giving serum that pairs 2% vitamin C with kakadu plum and lemon extract to wake up a dull-looking complexion.",
     "Skin Proud Bright Boost 2% Vitamin C Serum 25ml is a women's brightening face serum with a lightweight, fast-sinking texture. "
     "Its vitamin C comes from 3-O-ethyl ascorbic acid, a stable form of the vitamin, backed up by kakadu plum – a fruit naturally rich in vitamin C – and lemon extract to help skin look brighter and more even. "
     "Vitamin E adds antioxidant care, while panthenol (vitamin B5) and sodium hyaluronate soothe and hydrate so the formula feels comfortable rather than tight. "
     "At 2%, it is a gentle introduction to vitamin C that slips easily between cleanser and moisturiser.",
     [keys(("2% vitamin C (3-O-ethyl ascorbic acid)", "a stable vitamin C derivative that helps brighten the look of dull, tired skin."),
           ("Kakadu plum extract", "an Australian fruit extract naturally rich in vitamin C."),
           ("Lemon extract", "adds a fresh, brightening boost."),
           ("Vitamin E, panthenol (B5) and sodium hyaluronate", "antioxidant, soothing and hydrating support.")),
      how("Cleanse the face.",
          "Press 1–2 pumps onto the face and neck.",
          "Follow with your moisturiser.")],
     [("Brand", SP), ("Product Name", "Bright Boost 2% Vitamin C Serum"), ("Product Type", "Brightening face serum"),
      ("Volume", "25ml / 0.85 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Ingredients", "2% vitamin C, kakadu plum, lemon extract, vitamin E, panthenol"), ("Best For", "Dull or uneven-looking skin that needs a glow")],
     [("A gentle start with vitamin C", "a 2% concentration that brings the glow without feeling harsh."),
      ("Multi-vitamin formula", "vitamins C, E and B5 work together in one lightweight layer."),
      ("Layers easily", "a watery serum that sits neatly under moisturiser and make-up."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("Is 2% vitamin C strong enough to make a difference?", "It is a gentle level designed for everyday glow rather than an intensive treatment, which makes it a good first vitamin C serum or a choice for skin that dislikes stronger formulas."),
      ("Can I use it if my skin is sensitive?", "It is described as suitable for all skin types including sensitive, and the ingredient list contains no added fragrance. As with any new active, patch test first."),
      ("Where does it go in my routine?", "After cleansing and before moisturiser – one or two pumps are enough for the face and neck.")],
     "done",
     "EAN 5056183609306 not shown on retailer pages found (Superdrug had no listing for this item). 25ml = Beauty Bay + Watsons UAE (x2 listings). 2% vitamin C, kakadu plum, lemon extract, vitamin E = Beauty Bay + Watsons + INCIDecoder INCI; panthenol B5 = Watsons + INCI; sodium hyaluronate = Beauty Bay INCI + INCIDecoder. "
     "3-O-ethyl ascorbic acid = Beauty Bay + INCIDecoder. How to use (1–2 pumps after cleansing, before moisturiser) = Beauty Bay + Watsons. All skin types incl. sensitive = Watsons only (general wording). Vegan + cruelty-free = Beauty Bay only. No parfum in INCI (INCIDecoder). Supplier gender Women kept (brand markets it generally).")

# ---------------------------------------------------------------- 2 Bright Eye Pomegranate Eye Gel Cream 15ml
item("Skincare", "5056183607432", "Skin Proud Bright Eye Pomegranate Eye Gel Cream 15ml", SP, "Women", "17.49", 5,
     "Eye Contour Cream", "15", "ml", "eye-cream", SK, {"product-form": ["Cream"]},
     [SP, "Women", "Skincare", "Eye Cream", "Pomegranate", "Niacinamide", "Brightening", "Hydrating"],
     ("Skin Proud Bright Eye Pomegranate Eye Gel Cream 15ml – Brightening",
      "Shop Skin Proud Bright Eye Pomegranate Eye Gel Cream 15ml, a light eye gel-cream with pomegranate, niacinamide and shea butter to brighten tired eyes."),
     "A cooling gel-cream for tired eyes, made with antioxidant pomegranate, niacinamide and softening shea butter.",
     "Skin Proud Bright Eye Pomegranate Eye Gel Cream 15ml is a women's eye cream with a light gel-cream texture that is made for the delicate under-eye area. "
     "Pomegranate extract brings antioxidant care, while niacinamide (vitamin B3) helps the eye contour look brighter and more even, so tired-looking eyes appear fresher. "
     "Shea butter and glycerin add moisture and comfort, and the gel-cream feel absorbs quickly, leaving the area smooth and ready for concealer.",
     [keys(("Pomegranate extract", "an antioxidant-rich fruit extract at the heart of the formula."),
           ("Niacinamide (vitamin B3)", "helps the under-eye area look brighter and more even."),
           ("Shea butter", "moisturises and softens the delicate eye contour."),
           ("Vitamin E", "adds antioxidant protection.")),
      how("After cleansing (and serum, if you use one), take a small amount on your ring finger.",
          "Gently tap it along the orbital bone around the eye contour, avoiding the eyes themselves.",
          "Let it absorb before moisturiser or make-up. Use morning and evening.")],
     [("Brand", SP), ("Product Name", "Bright Eye Pomegranate Eye Gel Cream"), ("Product Type", "Brightening eye gel-cream"),
      ("Volume", "15ml / 0.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Tired or dehydrated-looking under-eyes"),
      ("Key Ingredients", "Pomegranate extract, niacinamide, shea butter, vitamin E"), ("Best For", "Morning and evening eye care")],
     [("Fresher-looking eyes", "niacinamide and pomegranate target a dull, tired-looking eye area."),
      ("Light but moisturising", "a gel-cream that feels fresh yet still softens with shea butter."),
      ("Make-up friendly", "absorbs quickly so concealer sits smoothly on top."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("Is it a gel or a cream?", "Both: it is a gel-cream, lighter than a traditional eye cream but with shea butter for extra moisture."),
      ("Can I wear it under concealer?", "Yes. Let it absorb for a minute and it creates a smooth, hydrated base for concealer."),
      ("Does it contain fragrance?", "Yes, the ingredient list includes parfum, so if you are fragrance-sensitive, patch test first.")],
     "done",
     "EAN 5056183607432 = Superdrug Marketplace (Bright Eye Pomegranate Eye Gel Cream 15ml). 15ml = Superdrug + Beauty Bay + Elryan + Watsons. Gel-cream = Superdrug + Beauty Bay + INCIDecoder. "
     "Pomegranate + niacinamide = Superdrug + Beauty Bay + INCIDecoder INCI; shea butter + vitamin E = Beauty Bay + INCI. Hyaluronic acid (Superdrug only) and vitamin C (Beauty Bay headline only) not in INCI – left out. "
     "How to use = Superdrug (Beauty Bay's directions look copied from a mask – ignored). Vegan + cruelty-free = Beauty Bay only. Contains parfum (INCI). Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Clear Off Makeup Remover Pads
item("Skincare", "5056183603809", "Skin Proud Clear Off Makeup Remover Pads", SP, "Unisex", "16.99", 4,
     "Makeup Remover", "", "", "makeup-remover", SK, {},
     [SP, "Unisex", "Skincare", "Makeup Remover", "Cleansing Pads", "Microfibre", "Water Only"],
     ("Skin Proud Clear Off Makeup Remover Pads – Microfibre Cleansing Pads",
      "Shop Skin Proud Clear Off Makeup Remover Pads, soft microfibre pads that lift everyday make-up with water alone. A simple, gentle cleansing step."),
     "Soft microfibre pads that take off everyday make-up with nothing more than water.",
     "Skin Proud Clear Off Makeup Remover Pads are unisex microfibre cleansing pads designed to remove make-up using water alone, with no added cleanser. "
     "Soaked and swept across the skin, the soft fibres lift foundation, concealer, powder, lipstick and eye make-up, making them a gentle option for the delicate eye area. "
     "Rinsed and left to dry after use, they can be machine washed and used again, making them a practical swap for disposable wipes at home or when travelling.",
     [("What's Inside", ul(["Skin Proud Clear Off microfibre makeup remover pads (the Superdrug listing for this barcode states a pack of 2)."])),
      how("Soak the pad thoroughly with water.",
          "Gently wipe across the face – no need to scrub.",
          "For eye make-up, hold the damp pad over closed eyes for a few moments, then wipe away.",
          "Rinse with warm water and let it dry fully; machine wash regularly and air dry between uses.")],
     [("Brand", SP), ("Product Name", "Clear Off Makeup Remover Pads"), ("Product Type", "Microfibre makeup remover pads"),
      ("Material", "Soft microfibre"), ("Gender", "Unisex"), ("Skin Type", "All skin types; gentle around the eyes"),
      ("Use With", "Water only"), ("Best For", "Everyday make-up removal at home or on the go")],
     [("Just add water", "no micellar water or cleanser needed to lift everyday make-up."),
      ("Gentle on eyes", "soft fibres that do not need scrubbing, even around the eye area."),
      ("Wash and reuse", "a longer-lasting alternative to single-use wipes."),
      ("Travel-friendly", "light and compact for gym bags and weekends away.")],
     [("Will they remove waterproof mascara?", "They are designed for everyday make-up. Very long-wear or waterproof formulas may need a second pass or an oil cleanser first."),
      ("How do I keep the pads clean?", "Rinse with warm water after each use, let them dry fully, and machine wash them regularly."),
      ("Do I need to use a cleanser as well?", "No cleanser is needed to remove make-up, but you can follow with your usual cleanser if you like a double cleanse.")],
     "needs-review",
     "NEEDS REVIEW: only one reliable source found. EAN 5056183603809 = Superdrug Marketplace 'Clear Off Makeup Remover Pads x 2' (reusable microfibre, water only, wash instructions) – all facts from that page. "
     "Cosmetify describes it instead as pre-saturated single-use pads (looks auto-generated, contradicts Superdrug) – ignored. Please confirm pack count (Superdrug says 2) and that the pads are reusable when the stock arrives. No size given. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Detox Tonic 145ml
item("Skincare", "5056183607425", "Skin Proud Detox Tonic Exfoliating Tonic 145ml", SP, "Women", "15.99", 5,
     "Face Toner", "145", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [SP, "Women", "Skincare", "Face Toner", "Exfoliating Toner", "AHA", "BHA", "Niacinamide"],
     ("Skin Proud Detox Tonic Exfoliating Tonic 145ml – AHA & BHA Toner",
      "Shop Skin Proud Detox Tonic Exfoliating Tonic 145ml, a daily AHA and BHA toner with niacinamide and aloe that refines pores and smooths texture."),
     "A daily exfoliating tonic that blends lactic, glycolic and salicylic acids with niacinamide to clear pores and smooth skin.",
     "Skin Proud Detox Tonic Exfoliating Tonic 145ml is a women's daily exfoliating toner that works without any scrubbing. "
     "Lactic and glycolic acids (AHAs) loosen dull surface cells, while salicylic acid (BHA) works inside pores to help with congestion and excess oil – the 'detox' in its name. "
     "Niacinamide, hyaluronic acid and aloe keep skin hydrated and comfortable, and apple extract rounds off the fruity formula. "
     "Used after cleansing, it leaves skin looking smoother, clearer and ready for serum.",
     [keys(("Lactic acid and glycolic acid (AHAs)", "gently dissolve dead surface cells for smoother, brighter-looking skin."),
           ("Salicylic acid (BHA)", "helps unclog pores and reduce the look of congestion."),
           ("Niacinamide (vitamin B3)", "helps refine the look of pores and support the skin barrier."),
           ("Hyaluronic acid and aloe vera", "hydrate and soothe so skin does not feel stripped.")),
      how("After cleansing, soak a cotton pad and sweep it over the face and neck, avoiding the eyes.",
          "Let it absorb, then follow with serum and moisturiser.",
          "Wear SPF during the day while using exfoliating products.")],
     [("Brand", SP), ("Product Name", "Detox Tonic Exfoliating Tonic"), ("Product Type", "AHA/BHA exfoliating toner"),
      ("Volume", "145ml / 4.9 fl oz"), ("Gender", "Women"), ("Skin Type", "Combination, oily, congested or dull-looking skin"),
      ("Key Ingredients", "Lactic, glycolic and salicylic acids, niacinamide, hyaluronic acid, aloe"), ("Best For", "Daily exfoliation and pore care")],
     [("Exfoliation without scrubbing", "acids do the work, so there are no gritty particles."),
      ("Clearer-looking pores", "salicylic acid and niacinamide target congestion and shine."),
      ("Hydrating too", "hyaluronic acid and aloe balance the acids for a comfortable feel."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("Can I use an acid toner every day?", "It is designed as a daily tonic. If your skin is new to acids, start every other day and build up as your skin gets used to it."),
      ("Should I use it morning or evening?", "Either works, though many people prefer the evening. If you use it in the morning, always follow with SPF."),
      ("Can I use it with retinol?", "Introduce them slowly and on alternate evenings if your skin is sensitive, as using several exfoliating actives at once can cause irritation.")],
     "done",
     "EAN 5056183607425 = Superdrug Marketplace (Detox Tonic Exfoliating Tonic 145ml). 145ml = Superdrug + Lyko + Life Pharmacy; Beauty Bay lists a 150ml version. Lactic acid = Superdrug + Beauty Bay + Lyko; glycolic = Beauty Bay + Lyko; salicylic = Superdrug + Beauty Bay; niacinamide = all three; "
     "hyaluronic acid, aloe, apple extract = Beauty Bay + Lyko. 5% lactic (Lyko only) left out. Cotton pad after cleansing = Superdrug + Lyko; SPF advice = Superdrug + Lyko; daily use = all. Combination/oily/congested skin = Superdrug only. "
     "Vegan + cruelty-free = Beauty Bay only. Retinol FAQ is general advice. Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Everything Balm 20g
item("Skincare", "5056183601942", "Skin Proud Everything Balm Multi-Use Skin Balm 20g", SP, "Unisex", "15.49", 5,
     "Face Balm", "20", "g", "body-balm", SK, {},
     [SP, "Unisex", "Skincare", "Multi-Use Balm", "Skin Balm", "Dry Skin", "Shea Butter", "Travel Size"],
     ("Skin Proud Everything Balm Multi-Use Skin Balm 20g – Dry Skin Balm",
      "Shop Skin Proud Everything Balm 20g, a multi-use skin balm with shea butter, coconut and jojoba oils for dry lips, cuticles, elbows and rough patches."),
     "One compact balm for every dry spot – a rich, melting balm of shea butter, coconut oil and jojoba oil.",
     "Skin Proud Everything Balm Multi-Use Skin Balm 20g is a unisex balm made to rescue dry, tired skin wherever it needs it, from lips and cuticles to elbows and rough patches. "
     "Shea butter and coconut oil cushion and soften, jojoba seed oil adds lightweight nourishment and vitamin E brings antioxidant care, all held in a protective petrolatum base that helps lock moisture in. "
     "The texture is rich yet melts on contact with warm skin, and the compact 20g size travels easily in a pocket or make-up bag.",
     [keys(("Shea butter", "a rich butter that softens and comforts dry skin."),
           ("Coconut oil", "nourishes and smooths rough areas."),
           ("Jojoba seed oil", "a light, skin-friendly oil that adds hydration."),
           ("Vitamin E", "antioxidant care for stressed skin.")),
      how("Warm a small amount between your fingertips.",
          "Massage into dry areas – lips, cuticles, hands, elbows or any rough patch – until absorbed.",
          "Reapply through the day as needed.")],
     [("Brand", SP), ("Product Name", "Everything Balm Multi-Use Skin Balm"), ("Product Type", "Multi-use skin balm"),
      ("Size", "20g / 0.7 oz"), ("Gender", "Unisex"), ("Skin Type", "Dry or dehydrated skin"),
      ("Key Ingredients", "Shea butter, coconut oil, jojoba seed oil, vitamin E"), ("Best For", "Lips, cuticles, elbows and dry patches – a winter essential")],
     [("Truly multi-purpose", "one balm for lips, hands, cuticles and dry patches."),
      ("Seals in moisture", "a rich, protective texture that helps stop moisture escaping."),
      ("Pocket-sized", "a 20g size that lives happily in a coat pocket or handbag."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("Can I use it on my lips?", "Yes. Lips are one of the areas it is made for, along with cuticles and other dry spots."),
      ("Is it suitable for the face?", "It can be used on dry patches, but it is rich and contains petrolatum, so people with oily or breakout-prone skin may prefer to keep it for lips, hands and body."),
      ("Is it fragranced?", "Yes, it contains parfum and has a gentle scent, so patch test if you are fragrance-sensitive.")],
     "done",
     "EAN 5056183601942 = Superdrug Marketplace (Everything Multi Use Skin Balm 20g). 20g = Superdrug + Beauty Bay + Watsons + Centrepoint. Shea butter = Superdrug + Beauty Bay + INCIDecoder; coconut + jojoba = Beauty Bay + INCIDecoder; vitamin E = Superdrug + INCI. "
     "Squalane (Superdrug only) not in INCI – left out. Uses (lips, cuticles, dry patches) = Superdrug + Beauty Bay. Contains petrolatum and parfum (INCI). Vegan + cruelty-free = Beauty Bay only. Title adds 'Multi-Use Skin Balm' (Superdrug + Beauty Bay naming). "
     "Supplier form 'Face Balm' kept in sheet; Shopify category set to Body Butters & Balms as it is a multi-use balm. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Face Melt Cleansing Balm 70g
item("Skincare", "5056183607746", "Skin Proud Face Melt Gentle Hydrating Cleansing Balm 70g", SP, "Unisex", "13.99", 5,
     "Face Balm", "70", "g", "face-cleanser", SK, {},
     [SP, "Unisex", "Skincare", "Cleansing Balm", "Makeup Remover", "Hydrating", "Double Cleanse", "Hyaluronic Acid"],
     ("Skin Proud Face Melt Gentle Hydrating Cleansing Balm 70g – Cleanser",
      "Shop Skin Proud Face Melt Cleansing Balm 70g, a sorbet-textured balm-to-oil cleanser with hyaluronic acid and plant oils that melts away make-up and SPF."),
     "A sorbet-soft cleansing balm that melts into a silky oil, dissolving make-up and SPF while plant oils keep skin comfortable.",
     "Skin Proud Face Melt Gentle Hydrating Cleansing Balm 70g is a unisex balm-to-oil cleanser and an easy first step in a double cleanse. "
     "Massaged onto dry skin, its sorbet-like balm melts into an oil that loosens make-up, sunscreen and the day's grime; add water and it turns milky, rinsing away cleanly. "
     "It lives up to the 'hydrating' in its name with hyaluronic acid and a blend of rice bran, argan, coconut, rosehip, olive and sunflower seed oils, plus vitamin E, so skin feels soft rather than stripped after cleansing.",
     [keys(("Hyaluronic acid (sodium hyaluronate)", "helps skin hold on to moisture while you cleanse."),
           ("Rice bran, argan and rosehip oils", "nourishing oils that dissolve make-up and condition the skin."),
           ("Coconut, olive and sunflower seed oils", "melt the balm into a silky cleansing oil."),
           ("Vitamin E", "adds antioxidant care.")),
      how("Massage a small amount onto dry skin, focusing on areas with make-up and SPF.",
          "Add a little warm water to turn it into a milk.",
          "Rinse with lukewarm water or remove with a warm, damp flannel.",
          "Follow with your usual cleanser and skincare routine.")],
     [("Brand", SP), ("Product Name", "Face Melt Gentle Hydrating Cleansing Balm"), ("Product Type", "Balm-to-oil cleanser"),
      ("Size", "70g / 2.5 oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, normal, combination and sensitive skin"),
      ("Key Ingredients", "Hyaluronic acid, rice bran, argan, rosehip and coconut oils, vitamin E"), ("Best For", "Evening make-up removal and double cleansing")],
     [("Melts make-up away", "dissolves foundation, mascara and sunscreen without rubbing."),
      ("Never tight", "plant oils and hyaluronic acid leave skin soft and comfortable."),
      ("Rinses clean", "turns milky with water for an easy, residue-free rinse."),
      ("A soothing ritual", "the sorbet texture makes evening cleansing feel like a treat.")],
     [("Do I need a second cleanser afterwards?", "It works well as the first step of a double cleanse; follow with your usual gentle cleanser for a thorough finish."),
      ("Will it remove waterproof mascara?", "Balm cleansers are good at breaking down long-wear make-up. Massage gently over closed eyes, then rinse thoroughly."),
      ("Does it have a scent?", "It contains bergamot oil, limonene and linalool, which give a light natural scent, so patch test if you have reactive skin.")],
     "done",
     "EAN 5056183607746 = Superdrug Marketplace (Face Melt Gentle Hydrating Cleansing Balm 70g). 70g = Superdrug + Beauty Bay + Watsons + Life Pharmacy. Balm-to-oil, turns milky with water = Superdrug + Beauty Bay. "
     "Hyaluronic acid, rice bran, argan, coconut, rosehip, olive, sunflower oils = Beauty Bay + INCIDecoder INCI; vitamin E = Superdrug + INCI. Squalane and glycerin (Superdrug only) not in INCI – left out. "
     "Skin types = Superdrug only. Bergamot oil, limonene, linalool = INCI. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Frozen Over 50ml
item("Skincare", "5056183602918", "Skin Proud Frozen Over Gel-To-Ice Hydrator 50ml", SP, "Unisex", "18.99", 5,
     "Face Toner", "50", "ml", "face-moisturizer", SK, {"product-form": ["Gel"]},
     [SP, "Unisex", "Skincare", "Moisturiser", "Gel Moisturiser", "Hyaluronic Acid", "Cooling", "Vegan"],
     ("Skin Proud Frozen Over Gel-To-Ice Hydrator 50ml – Cooling Moisturiser",
      "Shop Skin Proud Frozen Over Gel-To-Ice Hydrator 50ml, a cooling hyaluronic acid gel moisturiser with aloe that you can freeze for an icy, de-puffing slush."),
     "A cooling hyaluronic acid gel you can pop in the freezer for an icy, de-puffing hit of hydration.",
     "Skin Proud Frozen Over Gel-To-Ice Hydrator 50ml is a unisex gel moisturiser that brings a little cold therapy to your routine. "
     "At room temperature it is a light, fresh gel; after a few hours in the freezer it turns into a slushy, ice-like texture that cools and helps skin look de-puffed – exactly what the 'gel-to-ice' name promises. "
     "Hyaluronic acid floods skin with moisture, aloe vera soothes and calms, and lemon extract adds a bright finish for a fresh, dewy look.",
     [keys(("Hyaluronic acid", "in several forms, to hydrate and plump the look of skin."),
           ("Aloe vera", "soothes and cools."),
           ("Lemon extract", "adds a brightening touch."),
           ("Xylitol", "a sugar-derived humectant that supports hydration.")),
      how("After cleansing, apply to the face and neck and pat in until absorbed.",
          "For the icy version, place it in the freezer for 2–3 hours, then apply the slushy texture.",
          "Try it frozen in the morning to wake up the skin and at room temperature in the evening.")],
     [("Brand", SP), ("Product Name", "Frozen Over Gel-To-Ice Hydrator"), ("Product Type", "Cooling gel moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry, dehydrated or tired-looking skin"),
      ("Key Ingredients", "Hyaluronic acid, aloe vera, lemon extract"), ("Best For", "Morning de-puffing and summer hydration")],
     [("Two textures in one", "a fresh gel or, once frozen, an icy slush."),
      ("Wakes up tired skin", "the cold feel helps skin look refreshed and less puffy."),
      ("Weightless hydration", "hyaluronic acid moisturises without heaviness."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("How long should I freeze it?", "Around two to three hours gives the slushy texture. If it freezes solid, let it soften for a few minutes before using."),
      ("Is it a serum or a moisturiser?", "It is a lightweight gel hydrator that most people use as a moisturiser; drier skin types can layer a richer cream on top."),
      ("Is it suitable for oily skin?", "Yes. It is described as suitable for all skin types, and the gel texture feels light on oilier complexions.")],
     "done",
     "EAN 5056183602918 = Superdrug Marketplace (Frozen Over Gel-To-Ice Hydrator 50ml). 50ml = Superdrug + Beauty Bay + Lyko + Life Pharmacy. Hyaluronic acid + aloe = Superdrug + Beauty Bay + Stylist; lemon extract = Beauty Bay + Stylist; xylitol = Beauty Bay INCI. "
     "Freezer / slush texture + de-puffing = Beauty Bay + Stylist (2–3 hours, frozen AM / room temp PM = Stylist). All skin types = Superdrug + Stylist. Vegan + cruelty-free = Beauty Bay. "
     "Supplier form 'Face Toner' kept in sheet but product is a gel moisturiser (Beauty Bay, Stylist; Superdrug copy calls it a serum) – Shopify category Facial Moisturisers. Supplier name 'Hyaluronic Acid Serum' dropped from title. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Fruit Smoothie 150ml
item("Skincare", "5056183602895", "Skin Proud Fruit Smoothie Gentle Enzyme Exfoliator 150ml", SP, "Unisex", "17.49", 5,
     "Face Wash", "150", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [SP, "Unisex", "Skincare", "Exfoliator", "Exfoliating Toner", "AHA", "PHA", "Fruit Enzyme"],
     ("Skin Proud Fruit Smoothie Gentle Enzyme Exfoliator 150ml – AHA & PHA",
      "Shop Skin Proud Fruit Smoothie Gentle Enzyme Exfoliator 150ml, a liquid AHA and PHA exfoliant from lemon, blueberry and grapefruit, with matcha."),
     "A fruity liquid exfoliant that uses AHAs and PHAs from lemon, blueberry and grapefruit, softened with magnolia and matcha.",
     "Skin Proud Fruit Smoothie Gentle Enzyme Exfoliator 150ml is a unisex leave-on exfoliating liquid, swept over the skin with a cotton pad like a toner. "
     "Its 'smoothie' is a blend of fruit-derived AHA and PHA acids from lemon, blueberry and grapefruit, which gently loosen dead surface cells to reveal a smoother, more radiant-looking complexion. "
     "Antioxidant-rich magnolia and matcha extracts join niacinamide and glycerin to keep skin refreshed and hydrated, so it exfoliates without leaving skin feeling dry.",
     [keys(("Fruit AHAs and PHAs", "from lemon, blueberry and grapefruit, for gentle chemical exfoliation."),
           ("Magnolia extract", "an antioxidant-rich botanical."),
           ("Matcha extract", "green tea antioxidants for a refreshed look."),
           ("Niacinamide and glycerin", "help keep skin balanced and hydrated.")),
      how("After cleansing, apply to a cotton pad and sweep over the face and neck, avoiding the eyes.",
          "Let it absorb – there is no need to rinse.",
          "Follow with serum and moisturiser, and wear SPF during the day.")],
     [("Brand", SP), ("Product Name", "Fruit Smoothie Gentle Enzyme Exfoliator"), ("Product Type", "Liquid AHA/PHA exfoliant"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; dull or uneven-looking skin"),
      ("Key Ingredients", "Fruit AHAs and PHAs, magnolia extract, matcha extract, niacinamide"), ("Best For", "A gentle glow-boosting exfoliation step")],
     [("Gentle acid blend", "PHAs are known as some of the mildest exfoliating acids, paired here with fruit AHAs."),
      ("Glow without grit", "a liquid exfoliant, so there is nothing abrasive to rub in."),
      ("Fresh and fruity", "a smoothie-inspired formula with botanical antioxidants."),
      ("Vegan and cruelty-free", "a vegan formula that is not tested on animals.")],
     [("Is it a toner or an exfoliator?", "It is an exfoliating liquid used like a toner: swipe it on with a cotton pad after cleansing and leave it on."),
      ("How often should I use it?", "Start a few times a week and increase if your skin is comfortable. Avoid using it on the same night as other strong exfoliants."),
      ("Do I need sunscreen when using it?", "Yes. Exfoliating acids can make skin more sensitive to the sun, so wear SPF every day.")],
     "done",
     "EAN 5056183602895 = Superdrug Marketplace ('Fruit Smoothie Exfoliating Toner 150ml', copy calls it Gentle Enzyme Exfoliator). 150ml = Superdrug + Beauty Bay + Lyko. "
     "Liquid applied with cotton pad, leave-on; AHA/PHA from lemon, blueberry, grapefruit; magnolia + matcha = Beauty Bay + Lyko. Niacinamide + glycerin = Beauty Bay INCI. "
     "Superdrug's marketplace copy instead lists papaya/pineapple enzymes and rinse-off use – contradicts Beauty Bay + Lyko, ignored. SPF advice = Superdrug + general for acids; frequency is general advice (no brand frequency). "
     "Vegan + cruelty-free = Beauty Bay. Contains alcohol denat. and parfum (Beauty Bay INCI). Supplier form 'Face Wash' kept in sheet; Shopify category Toners as it is a leave-on liquid exfoliant. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Glow Dust 40g
item("Skincare", "5056183609085", "Skin Proud Glow Dust Exfoliating Powder Cleanser 40g", SP, "Unisex", "16.99", 5,
     "Face Wash", "40", "g", "face-cleanser", SK, {},
     [SP, "Unisex", "Skincare", "Face Wash", "Powder Cleanser", "Exfoliator", "Vitamin C", "Papaya Enzyme"],
     ("Skin Proud Glow Dust Exfoliating Powder Cleanser 40g – Exfoliator",
      "Shop Skin Proud Glow Dust Exfoliating Powder Cleanser 40g, a water-activated powder with vitamin C and papaya enzyme that foams up to buff away dullness."),
     "A water-activated powder that turns into a soft lather, using papaya enzyme and vitamin C to polish skin to a glow.",
     "Skin Proud Glow Dust Exfoliating Powder Cleanser 40g is a unisex micro-exfoliating cleanser that starts as a fine dry powder. "
     "Mixed with a little water in your palms, it becomes a soft, milky foam that lifts away impurities while papaya enzyme gently digests dull surface cells – the 'glow' in Glow Dust. "
     "Vitamin C helps a tired complexion look brighter, so skin feels smoother and looks fresher after rinsing. "
     "Because it is a powder, you control how much you use and how often.",
     [keys(("Papaya enzyme (papain)", "a fruit enzyme that gently exfoliates dead surface cells."),
           ("Vitamin C", "helps brighten the look of dull skin.")),
      how("Shake about half a teaspoon of powder into wet hands.",
          "Add a few drops of water and rub your hands together to make a lather.",
          "Massage onto damp skin in small circles, avoiding the eye area, then rinse with lukewarm water.",
          "Use a few times a week, depending on your skin.")],
     [("Brand", SP), ("Product Name", "Glow Dust Exfoliating Powder Cleanser"), ("Product Type", "Water-activated exfoliating powder cleanser"),
      ("Size", "40g / 1.4 oz"), ("Gender", "Unisex"), ("Skin Type", "Dull, uneven or tired-looking skin"),
      ("Key Ingredients", "Papaya enzyme, vitamin C"), ("Best For", "A brightening cleanse a few times a week")],
     [("Cleanse and exfoliate in one", "foams up to wash the face while enzymes smooth the surface."),
      ("You set the strength", "use more water for a softer milk, less for a richer lather."),
      ("Brighter-looking skin", "vitamin C and papaya enzyme target dullness."),
      ("Travel-friendly", "a dry powder, so no worries about liquid limits.")],
     [("How is a powder cleanser different from a scrub?", "It exfoliates mainly with papaya enzyme rather than large gritty particles, so it feels much softer on the skin than a traditional scrub."),
      ("How often should I use it?", "A few times a week is ideal; skin that is sensitive may prefer once or twice a week."),
      ("Can I use it instead of my daily cleanser?", "On the days you use it, yes – it cleanses as it exfoliates. On other days, use your usual gentle cleanser.")],
     "done",
     "EAN 5056183609085 = Superdrug Marketplace (Glow Dust Exfoliating Powder Cleanser 40g, listing mp-00528622; a second Superdrug listing uses 5056183607869 – likely older/other edition). 40g = Superdrug + Lyko + Watsons. "
     "Water-activated powder to lather, avoid eyes = Superdrug + Lyko. Papaya enzyme + vitamin C = Superdrug (both listings) + Lyko. Niacinamide, rice powder, licorice, moringa each only one source – left out. "
     "Frequency 'a few times a week' = Superdrug + Lyko (2–3x). Half a teaspoon = Lyko. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Icicle Eye Stick 9g
item("Skincare", "5056183609498", "Skin Proud Icicle Cooling Eye Serum Stick 9g", SP, "Women", "17.49", 5,
     "Eye Contour Serum", "9", "g", "eye-cream", SK, {},
     [SP, "Women", "Skincare", "Eye Serum", "Eye Stick", "Cooling", "Hyaluronic Acid", "Cica"],
     ("Skin Proud Icicle Cooling Eye Serum Stick 9g – Hyaluronic Acid",
      "Shop Skin Proud Icicle Cooling Eye Serum Stick 9g, a cooling under-eye balm stick with hyaluronic acid and cica that refreshes tired eyes on the go."),
     "A cooling, swipe-on eye stick that refreshes tired under-eyes with a hyaluronic acid complex and soothing cica.",
     "Skin Proud Icicle Cooling Eye Serum Stick 9g is a women's under-eye serum in a solid, balm-like stick that feels instantly cool as it glides on – the 'icicle' effect. "
     "A hyaluronic acid complex hydrates the delicate eye area so it looks fresher and smoother, while Centella asiatica (cica) soothes and vitamin E adds antioxidant care. "
     "Because it comes in a stick, there is no need to dip your fingers into a pot: swipe it on in the morning, in the evening or over make-up whenever your eyes need a wake-up.",
     [keys(("Hyaluronic acid complex", "hydrates and helps the under-eye area look smoother and plumper."),
           ("Centella asiatica (cica)", "a calming botanical that soothes delicate skin."),
           ("Vitamin E", "antioxidant care."),
           ("Glycerin and xylitol", "help hold moisture in the skin.")),
      how("Glide the stick gently under the eyes from the inner to the outer corner.",
          "Tap in any remaining product with your ring finger.",
          "Use on bare skin after cleansing, or over make-up through the day.")],
     [("Brand", SP), ("Product Name", "Icicle Cooling Eye Serum Stick"), ("Product Type", "Cooling under-eye serum stick"),
      ("Size", "9g / 0.3 oz"), ("Gender", "Women"), ("Skin Type", "All skin types; tired-looking under-eyes"),
      ("Key Ingredients", "Hyaluronic acid complex, centella asiatica, vitamin E"), ("Best For", "Morning wake-ups and on-the-go refreshes")],
     [("Instant cool", "a refreshing sensation the moment it touches the skin."),
      ("Hygienic stick", "apply straight from the stick, no fingers needed."),
      ("Works over make-up", "a quick refresh at your desk or on the move."),
      ("Fragrance-free", "no added fragrance or essential oils in the ingredient list.")],
     [("Can I use it over concealer?", "Yes. It is designed to be used on bare skin or over make-up – glide it on gently and tap in."),
      ("Does it help with puffiness?", "The cooling stick and hydrating hyaluronic acid help tired, puffy-looking eyes look refreshed, though it is a cosmetic pick-me-up rather than a treatment."),
      ("Should I keep it in the fridge?", "The brand does not require it, but many people like storing eye sticks somewhere cool for an extra-chilled feel.")],
     "done",
     "EAN 5056183609498 = Superdrug Marketplace (Icicle Cooling Eye Serum Stick 9g). Superdrug, Lyko and Watsons also list a 10g version – supplier 9g kept (matches EAN listing). Hyaluronic acid = Superdrug + Beauty Bay + Lyko + INCIDecoder; five-part HA complex = Beauty Bay + Lyko; "
     "centella + vitamin E + xylitol + glycerin = Beauty Bay + INCIDecoder. Caffeine and aloe (Superdrug only) not in INCI – left out. Bare skin or over make-up = Beauty Bay + Lyko. Inner-to-outer + tap in = Superdrug. "
     "Fragrance-free = INCIDecoder (no parfum in INCI). Fridge FAQ is general (no brand storage advice). Supplier gender Women kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c33")
