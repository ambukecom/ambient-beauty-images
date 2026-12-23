import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"   # looked up: metaobjects(type:"shopify--product-form")

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MC = "Medicube"
SK = GPC["skin-care"]
KAT = "Kojic Acid Turmeric"

# ---------------------------------------------------------------- 1 Vita Jelly Mist Serum 100ml
item("Skincare", "8800289479458", "Medicube Kojic Acid Turmeric Vita Jelly Mist Serum 100ml", MC, "Unisex", "24.99", 3,
     "Face Mist", "100", "ml", "face-serum", SK, {"product-form": ["Spray"]},
     [MC, "Unisex", "Skincare", "Face Mist", "Serum", KAT, "Brightening", "Hydrating", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Vita Jelly Mist Serum 100ml – Face Mist",
      "Shop Medicube Kojic Acid Turmeric Vita Jelly Mist Serum 100ml, a brightening jelly-to-mist with vitamin C and niacinamide. Free UK delivery over £40."),
     "A refreshing jelly-to-mist serum that sprays on fine and light, bringing brightening kojic acid, turmeric and vitamin C to dull skin.",
     "Medicube Kojic Acid Turmeric Vita Jelly Mist Serum 100ml is a unisex hybrid of face mist and serum, suitable for all skin types. "
     "A water-light vitamin jelly and a touch of oil sit in two layers in the bottle; shaken together, they spray out as a fine mist that sinks in quickly without stickiness. "
     "Kojic acid, turmeric root extract and a vitamin C derivative work on dullness and the look of uneven tone, while niacinamide, panthenol, squalane and several forms of hyaluronic acid add calming hydration. "
     "Spray it close for a serum-like layer or further away for a light refresh during the day.",
     [keys(("Kojic acid", "helps brighten the look of uneven, dull areas."),
           ("Turmeric root extract", "supports a radiant, healthy-looking glow."),
           ("Vitamin C (3-O-ethyl ascorbic acid)", "a stable vitamin C derivative for brightness."),
           ("Niacinamide, panthenol and hyaluronic acid", "hydrate and help keep skin calm and comfortable.")),
      how("Shake well to blend the jelly and oil layers.",
          "Close your eyes and spray evenly over the face.",
          "For serum-like care, spray close to the skin; for a light refresh, hold it 10–20cm away.",
          "Use after cleansing and toning, or whenever skin feels dry during the day.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Vita Jelly Mist Serum"), ("Product Type", "Jelly-to-mist face serum"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull or uneven-looking skin"),
      ("Key Ingredients", "Kojic acid, turmeric, vitamin C derivative, niacinamide, hyaluronic acid"), ("Best For", "A brightening hydration boost morning, evening or on the go")],
     [("Serum in a spray", "a jelly formula that turns into an ultra-fine mist, so you get serum care without rubbing it in."),
      ("Brightening on the go", "keep it in your bag to refresh dull, tired-looking skin through the day."),
      ("Light, never sticky", "absorbs fast and leaves a fresh, dewy finish."),
      ("Two ways to use", "close up as a treatment step, or at arm's length as a quick hydrating mist.")],
     [("Why do I need to shake it?", "The bottle holds a vitamin jelly and a small amount of oil in separate layers. Shaking blends them so each spray delivers both."),
      ("Can I spray it over make-up?", "Hold it at a distance of 10–20cm for a light mist; it is designed to hydrate without a sticky feel."),
      ("Is it suitable for sensitive skin?", "Medicube lists it for all skin types, including sensitive. It contains vitamin C and kojic acid, so patch test first if your skin reacts easily.")],
     "done",
     "EAN 8800289479458 = Dodoskin SKU (Vita Jelly Mist Serum 100ml). 100ml + jelly-to-mist = Dodoskin + Well.ca. Kojic acid, turmeric, 3-O-ethyl ascorbic acid, niacinamide, panthenol, squalane, hyaluronic acids = Dodoskin + Well.ca. "
     "Shake well + spray over face = Dodoskin + Well.ca; close vs 10–20cm distance = Well.ca. All skin types = Dodoskin; incl. sensitive = Well.ca. Retail name adds 'Vita' (supplier: 'Jelly Mist Serum with Kojic Acid Turmeric'). "
     "Taxonomy face serum (no face-mist category). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Gel to Foam Cleanser 500ml
item("Skincare", "8800289467554", "Medicube Kojic Acid Turmeric Gel to Foam Cleanser 500ml", MC, "Unisex", "26.99", 1,
     "Cleansing Gel", "500", "ml", "face-cleanser", SK, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Cleanser", "Gel Cleanser", KAT, "Brightening", "Large Size", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Gel to Foam Cleanser 500ml – Face Wash",
      "Shop Medicube Kojic Acid Turmeric Gel to Foam Cleanser 500ml, a brightening jelly face wash that lathers into foam. Free UK delivery over £40."),
     "A bouncy jelly cleanser that lathers into a soft foam, washing away oil and impurities while kojic acid and turmeric target dullness.",
     "Medicube Kojic Acid Turmeric Gel to Foam Cleanser 500ml is a unisex daily face wash in a generous family-size bottle. "
     "It starts as a moisture-rich jelly and transforms into a purifying lather as you massage it in, lifting away excess oil, impurities and make-up residue without leaving skin tight. "
     "Kojic acid and turmeric root extract help with the look of dark spots and uneven patches, niacinamide supports brightness, and hyaluronic acid, ceramides, panthenol and glycerin help keep skin hydrated after rinsing. "
     "It suits normal, combination and oily skin, and is gentle enough for morning and evening use.",
     [keys(("Kojic acid", "helps fade the look of dark spots and brighten dull tone."),
           ("Turmeric root extract", "helps soothe and even the look of skin tone."),
           ("Niacinamide", "supports a clearer, brighter-looking complexion."),
           ("Hyaluronic acid, ceramides and panthenol", "help keep skin soft and comfortable after cleansing.")),
      how("Work a small amount into a lather between wet hands.",
          "Massage gently over the face in circular motions.",
          "Rinse thoroughly with lukewarm water.",
          "Use morning and evening.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Gel to Foam Cleanser"), ("Product Type", "Gel-to-foam face cleanser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, combination and oily; blemish-prone or dull skin"),
      ("Key Ingredients", "Kojic acid, turmeric, niacinamide, hyaluronic acid, ceramides"), ("Best For", "Daily morning and evening cleansing")],
     [("Gel that turns to foam", "a cushiony jelly that becomes a rich lather, so a little goes a long way."),
      ("Clean, not stripped", "removes oil and residue while hydrating ingredients keep skin comfortable."),
      ("Big 500ml bottle", "a long-lasting size for everyday use – ideal to share or keep by the sink."),
      ("Brightening routine starter", "pairs with the rest of the Kojic Acid Turmeric range for a complete glow routine.")],
     [("Will it remove make-up?", "It lifts make-up residue, oil and impurities. For heavy or waterproof make-up, use a cleansing oil or balm first, then follow with this cleanser."),
      ("Is it suitable for oily, blemish-prone skin?", "Yes. It is aimed at normal, combination and oily skin, including skin prone to blemishes and dullness."),
      ("Why is it so large?", "The 500ml bottle is a value size of the same daily cleanser, so it lasts much longer than a standard tube.")],
     "done",
     "No retailer page shows EAN 8800289467554 (supplier barcode used). 500ml gel-to-foam = Justmylook UK + StyleKorean (+ Stylevana/Mirai 'Purifying Gel Cleanser 500ml'). "
     "Kojic acid + turmeric = JML + StyleKorean; niacinamide, hyaluronic acid, ceramides = JML; panthenol = JML + StyleKorean; glycerin = StyleKorean. Not stripping = JML + StyleKorean. "
     "Skin type normal/combination/oily = JML (StyleKorean says all types). How to use = JML + StyleKorean (AM/PM). Make-up residue = StyleKorean. Dermatologist-tested/cruelty-free (JML only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Niacinamide Serum 30ml
item("Skincare", "8800289467608", "Medicube Kojic Acid Turmeric Niacinamide Serum 30ml", MC, "Unisex", "24.99", 5,
     "Face Serum", "30", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Serum", "Niacinamide", KAT, "Dark Spots", "Brightening", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Niacinamide Serum 30ml – Dark Spot Serum",
      "Shop Medicube Kojic Acid Turmeric Niacinamide Serum 30ml, a capsule serum for dark spots, uneven tone and a strong skin barrier. Free UK delivery over £40."),
     "A silky capsule serum that bursts on contact, pairing kojic acid and turmeric with niacinamide to tackle dark spots and uneven tone.",
     "Medicube Kojic Acid Turmeric Niacinamide Serum 30ml is a unisex brightening serum for all skin types, made for dark spots, post-blemish marks and hyperpigmentation. "
     "Tiny snowflake-like capsules are suspended in the serum and break apart as you apply it, releasing their actives across the skin. "
     "Kojic acid and turmeric root extract target the look of uneven patches, niacinamide helps strengthen the moisture barrier and refine texture, and vitamin E adds antioxidant care. "
     "The texture is light and absorbs quickly, making it an easy first serum step after toner.",
     [keys(("Kojic acid", "helps fade the look of dark spots and hyperpigmentation."),
           ("Turmeric root extract", "helps brighten and calm the look of redness."),
           ("Niacinamide", "supports the moisture barrier and a more even-looking tone."),
           ("Vitamin E (tocopherol)", "antioxidant care for smooth, healthy-looking skin.")),
      how("After cleansing and toning, apply a few drops to the face.",
          "Pat gently and evenly until fully absorbed.",
          "Follow with moisturiser, and use SPF during the day.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Niacinamide Serum"), ("Product Type", "Brightening capsule serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dark spots and uneven tone"),
      ("Key Ingredients", "Kojic acid, turmeric, niacinamide, vitamin E"), ("Best For", "Targeting dark spots and post-blemish marks, morning and evening")],
     [("Capsules that melt in", "snowflake-like capsules release their actives as soon as they touch the skin."),
      ("Made for marks", "focused on dark spots, hyperpigmentation and marks left after blemishes."),
      ("Barrier support too", "niacinamide helps keep skin resilient while you work on tone."),
      ("Light and silky", "absorbs fast without stickiness, so it layers easily under moisturiser.")],
     [("When should I use it in my routine?", "Use it as the first treatment step after cleansing and toning, then follow with moisturiser."),
      ("Can I use it after spot treatments?", "Yes. Medicube positions it as a follow-up step after spot care, to help with the marks blemishes leave behind."),
      ("Do I need sunscreen with it?", "It is a brightening serum, so wearing SPF during the day is recommended to protect your results.")],
     "done",
     "Supplier EAN 8800289467608 not found on a retailer page (Dodoskin uses SKU 8800289477416 for this 30ml serum – likely another market code). Please check barcode on pack. "
     "30ml = Sephora UK + Dodoskin + Lookfantastic/Cult Beauty titles. Kojic acid, turmeric, niacinamide = Sephora UK + Dodoskin INCI; vitamin E = Dodoskin; snowflake capsules = Sephora UK + Dodoskin. "
     "Moisture barrier/after spot care = Sephora UK; dark spots/even tone = Sephora + Dodoskin. How to use = Sephora UK (few drops, pat) + Dodoskin (after toning). All skin types = Dodoskin. Clinical % figures left out. SPF advice general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Kojic Acid Turmeric Pad 70 Pads
item("Skincare", "8800289469367", "Medicube Kojic Acid Turmeric Pad 70 Pads", MC, "Unisex", "26.49", 1,
     "Face Pads", "", "", "face-toner", SK, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Toner Pads", "Exfoliating", KAT, "Glycolic Acid", "Brightening", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Pad 70 Pads – Exfoliating Toner Pads",
      "Shop Medicube Kojic Acid Turmeric Pad, 70 pre-soaked toner pads with kojic, glycolic and salicylic acid to exfoliate. Free UK delivery over £40."),
     "Pre-soaked toner pads that gently exfoliate and brighten in one swipe, with kojic acid, turmeric and glycolic acid.",
     "Medicube Kojic Acid Turmeric Pad 70 Pads is a unisex pack of pre-soaked exfoliating toner pads for all skin types. "
     "Each pad buffs away dead skin cells and dulling impurities, helping to refine the look of pores and texture while evening out tone. "
     "Kojic acid targets the look of dark spots and uneven patches, turmeric root extract helps calm, glycolic and salicylic acid gently exfoliate, and niacinamide boosts radiance, with hyaluronic acid, allantoin and panthenol for comfort. "
     "Use them all over the face after cleansing, or rest a pad on areas that need extra attention.",
     [keys(("Kojic acid", "helps fade the look of uneven patches and dark spots."),
           ("Turmeric root extract", "helps calm and protect the skin."),
           ("Glycolic acid and salicylic acid", "gently exfoliate to refine pores and texture."),
           ("Niacinamide and hyaluronic acid", "boost radiance and hydration.")),
      how("After cleansing, wipe a pad over the whole face along the skin texture, avoiding the eye area.",
          "For focused care, rest a pad on target areas for 3–5 minutes.",
          "Do not rinse; follow with serum and moisturiser.",
          "Can also be swiped over the shoulders or back.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Pad"), ("Product Type", "Exfoliating toner pads"),
      ("Quantity", "70 pads"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dull, uneven or congested skin"),
      ("Key Ingredients", "Kojic acid, turmeric, glycolic acid, salicylic acid, niacinamide"), ("Best For", "Daily exfoliation and brightening after cleansing")],
     [("Exfoliate and tone in one", "a quick swipe removes dead skin and preps skin for the next step."),
      ("Spot-treat with a pad mask", "leave a pad on dull or uneven areas for a few minutes of focused care."),
      ("Not just for the face", "also handy for marks on the shoulders and back."),
      ("70 pads per pack", "plenty for a regular brightening routine.")],
     [("Do I need to rinse after using a pad?", "No. Wipe it over clean skin and leave the formula on, then continue with your serum and moisturiser."),
      ("Can I use the pads as a mini mask?", "Yes. Place a pad on areas you want to focus on and leave it for 3–5 minutes."),
      ("Are they suitable for sensitive skin?", "They are made for all skin types, but they contain exfoliating acids, so patch test first and avoid the eye area.")],
     "done",
     "No retailer page shows EAN 8800289469367; stockfile second barcode 8800289477386 = Dodoskin SKU (Kojic Acid Turmeric Pad 70ea). 70 pads = Dodoskin + Cult Beauty UK + Lookfantastic. "
     "Kojic, glycolic, salicylic acid, turmeric, niacinamide, hyaluronic acids, allantoin = Dodoskin + Cult Beauty INCI; panthenol = Dodoskin. Exfoliate/brighten/pores/dark spots = Dodoskin + Cult Beauty. "
     "How to use: wipe after cleansing avoiding eyes = Dodoskin + Cult Beauty; 3–5 min spot care = Dodoskin; no rinse + shoulders/back = Cult Beauty. All skin types = Dodoskin. Retail name 'Pad' (supplier 'Pads'). "
     "Liquid volume (160ml on M&S) not confirmed for this pack – size left blank. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Peel Shot 80ml
item("Skincare", "8800366240490", "Medicube Kojic Acid Turmeric Peel Shot 80ml", MC, "Unisex", "24.99", 4,
     "Face Wash", "80", "ml", "face-cleanser", SK, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Exfoliator", "Peeling Gel", KAT, "BHA", "PHA", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Peel Shot 80ml – Exfoliating Peel",
      "Shop Medicube Kojic Acid Turmeric Peel Shot 80ml, a rinse-off face peel with BHA, PHA and kojic acid for rough, dull skin. Free UK delivery over £40."),
     "A rinse-off peeling shot that rolls away dead skin and buildup, using BHA and PHA with brightening kojic acid and turmeric.",
     "Medicube Kojic Acid Turmeric Peel Shot 80ml is a unisex face exfoliator for all skin types, designed for buildup, rough texture, visible pores and dullness. "
     "Massaged over freshly washed skin, it gently loosens dead skin cells, which you then rinse away to reveal a smoother, brighter-looking surface. "
     "Salicylic acid and capryloyl salicylic acid (BHA) and gluconolactone (PHA) exfoliate, kojic acid and turmeric root extract help even the look of tone, and niacinamide, centella, hyaluronic acid and ceramide NP help keep skin comfortable. "
     "It is a brightening exfoliating step that makes the rest of your routine feel more effective.",
     [keys(("Kojic acid and turmeric root extract", "help brighten and even the look of skin tone."),
           ("Salicylic acid and capryloyl salicylic acid (BHA)", "gently exfoliate and help clear pores."),
           ("Gluconolactone (PHA)", "a mild exfoliating acid for smoother texture."),
           ("Niacinamide, centella, hyaluronic acid and ceramide NP", "help soothe and hydrate.")),
      how("After washing your face, apply a suitable amount over the face, avoiding the eyes and mouth.",
          "Gently roll and massage over the skin.",
          "Once the dead skin has lifted, rinse off thoroughly with water.",
          "Follow with toner, serum and moisturiser.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Peel Shot"), ("Product Type", "Rinse-off exfoliating face peel"),
      ("Volume", "80ml / 2.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; rough, dull or congested skin"),
      ("Key Ingredients", "Kojic acid, turmeric, BHA, PHA, niacinamide, centella"), ("Best For", "A regular smoothing and brightening reset")],
     [("Visible smoothing", "lifts away dead skin and buildup for skin that feels softer straight after rinsing."),
      ("Exfoliation plus brightening", "acids smooth the surface while kojic acid and turmeric work on dullness."),
      ("Comfort ingredients", "centella, ceramide and hyaluronic acid help keep skin calm and hydrated."),
      ("Compact 80ml size", "easy to keep in the bathroom or pack for travel.")],
     [("Is this the same as the Kojic Acid Turmeric Body Peel Shot?", "No. This 80ml Peel Shot is the face version; the Body Peel Shot is a larger product made for the body."),
      ("Do I leave it on?", "No. Massage it over freshly washed skin, then rinse it off thoroughly once the dead skin has lifted."),
      ("Can sensitive skin use it?", "It is described as low-irritation and suitable for all skin types, but it contains exfoliating acids and fragrance, so patch test first and avoid the eyes and mouth.")],
     "done",
     "Supplier EAN 8800366240490 not found on a retailer page (Dodoskin SKU 8800289461217 for the 80ml Peel Shot – likely another market code). Please check barcode on pack. "
     "80ml = Dodoskin + W Cosmetics AU + Stylevana. Kojic acid, turmeric, salicylic + capryloyl salicylic acid, niacinamide, centella, hyaluronic acid, ceramide NP = Dodoskin + W Cosmetics INCI; gluconolactone = Dodoskin. "
     "How to use (apply after washing, roll, rinse) = Dodoskin; W Cosmetics gives no rinse detail. All skin types = Dodoskin; sensitive skin/low-irritation = W Cosmetics + Dodoskin. Fragrance in INCI = W Cosmetics. "
     "No frequency stated by sources – left out. Face product, not the 280ml Body Peel Shot already in store. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Toning Cleanser 120g
item("Skincare", "8800289474958", "Medicube Kojic Acid Turmeric Toning Cleanser 120g", MC, "Unisex", "22.99", 5,
     "Face Wash", "120", "g", "face-cleanser", SK, {"product-form": ["Foam"]},
     [MC, "Unisex", "Skincare", "Cleanser", "Foam Cleanser", KAT, "Pore Care", "Brightening", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Toning Cleanser 120g – Foam Cleanser",
      "Shop Medicube Kojic Acid Turmeric Toning Cleanser 120g, a rich foaming face wash with niacinamide to clear pores. Free UK delivery over £40."),
     "A rich, creamy foaming cleanser that clears pores and impurities while kojic acid, turmeric and niacinamide work towards a brighter tone.",
     "Medicube Kojic Acid Turmeric Toning Cleanser 120g is a unisex foaming face wash for all skin types. "
     "Mixed with a little water, it whips into a rich foam that cleanses pores and lifts impurities, leaving skin smooth and shine-free rather than tight. "
     "Kojic acid helps fade the look of uneven patches and hyperpigmentation, turmeric root extract helps soothe, and niacinamide refines texture and hydrates. "
     "It is a tone-focused everyday cleanser for anyone working on dullness and dark spots.",
     [keys(("Kojic acid", "helps fade the look of uneven patches and dark spots."),
           ("Turmeric root extract", "helps soothe irritated-looking skin."),
           ("Niacinamide", "refines the look of texture and supports hydration.")),
      how("Squeeze a suitable amount into your palm and add a little water.",
          "Work into a rich foam.",
          "Massage gently over the face.",
          "Rinse off with lukewarm water.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Toning Cleanser"), ("Product Type", "Foaming face cleanser"),
      ("Weight", "120g"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dullness and uneven tone"),
      ("Key Ingredients", "Kojic acid, turmeric, niacinamide"), ("Best For", "Daily pore-clearing cleansing")],
     [("Deep, rich foam", "a small amount lathers up generously for a thorough cleanse."),
      ("Pore care", "helps clear clogged pores and impurities for a smoother feel."),
      ("Tone-focused", "kojic acid and niacinamide target dullness and uneven patches."),
      ("Shine-free finish", "skin feels fresh and smooth after rinsing.")],
     [("How is it different from the Vita Capsule Cleansing Foam?", "The Toning Cleanser is a straightforward creamy foam focused on pores and tone; the Vita Capsule Cleansing Foam contains vitamin capsules that melt as you lather."),
      ("Can I use it twice a day?", "Yes, it is designed as a daily cleanser. If your skin is sensitive, start once a day and see how it feels."),
      ("Does it remove make-up?", "It removes everyday impurities; for heavy make-up or sunscreen, cleanse with an oil or balm first.")],
     "done",
     "EAN 8800289474958 = Dodoskin SKU + Carrefour UAE product code (Toning Cleanser 120g). 120g = Dodoskin + Carrefour + Well.ca/Myer titles. Kojic acid, turmeric, niacinamide + their roles = Dodoskin + Carrefour. "
     "Pores/impurities = Dodoskin; smooth shine-free = Carrefour. All skin types = Dodoskin + Carrefour. How to use (palm + water, foam, massage, rinse) = Dodoskin only (Carrefour none). Clinical claims left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Vita Capsule Cleansing Foam 120g
item("Skincare", "8800289461125", "Medicube Kojic Acid Turmeric Vita Capsule Cleansing Foam 120g", MC, "Unisex", "22.99", 4,
     "Cleansing Lotion", "120", "g", "face-cleanser", SK, {"product-form": ["Foam"]},
     [MC, "Unisex", "Skincare", "Cleanser", "Cleansing Foam", KAT, "Vitamin C", "Brightening", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Vita Capsule Cleansing Foam 120g",
      "Shop Medicube Kojic Acid Turmeric Vita Capsule Cleansing Foam 120g, a brightening foam with vitamin capsules that melt as used. Free UK delivery over £40."),
     "A cushiony foaming cleanser dotted with vitamin capsules that melt as you lather, for a brighter, more radiant wash.",
     "Medicube Kojic Acid Turmeric Vita Capsule Cleansing Foam 120g is a unisex brightening face wash from the Kojic Acid Turmeric range. "
     "Brown and orange capsules are suspended in the formula and burst as you work it into a lather, blending vitamins into a soft, cushiony foam that cleanses without stripping. "
     "Kojic acid and turmeric root extract help with dullness and the look of uneven tone, vitamin C and niacinamide support clarity and glow, vitamin E adds antioxidant care and rice extract helps smooth. "
     "It is gentle enough for morning and night.",
     [keys(("Kojic acid and turmeric root extract", "help brighten and even the look of skin tone."),
           ("Vitamin C and niacinamide", "support a clearer, glowing complexion."),
           ("Vitamin E", "antioxidant care."),
           ("Rice extract", "helps soften and smooth.")),
      how("Dampen your face and dispense a pea-sized amount onto wet hands.",
          "Lather between your palms to melt the capsules.",
          "Massage gently over the face for about a minute.",
          "Rinse thoroughly with lukewarm water. Use morning and night.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Vita Capsule Cleansing Foam"), ("Product Type", "Capsule foaming face cleanser"),
      ("Weight", "120g"), ("Gender", "Unisex"), ("Skin Type", "Combination, dry, oily and sensitive; dull or uneven-looking skin"),
      ("Key Ingredients", "Kojic acid, turmeric, vitamin C, niacinamide, vitamin E, rice extract"), ("Best For", "Brightening morning and evening cleansing")],
     [("Vitamin capsules", "colourful capsules melt into the lather, making every wash feel like a treat."),
      ("Brightening cleanse", "targets dullness and uneven tone as part of your everyday routine."),
      ("Soft, cushiony foam", "cleanses away make-up and impurities without that tight feeling."),
      ("Easy everyday step", "a pea-sized amount is all you need, morning and night.")],
     [("What do the capsules do?", "They hold vitamin-rich ingredients that melt into the foam as you lather, so they spread evenly over your face."),
      ("Can I use it morning and night?", "Yes. Medicube says it can be used both morning and night."),
      ("Is it suitable for sensitive skin?", "Medicube lists it for combination, dry, oily and sensitive skin. As with any brightening cleanser, patch test first if your skin reacts easily.")],
     "done",
     "No retailer page shows EAN 8800289461125 (supplier barcode used). 120g = Justmylook UK + Cult Beauty title + Ulta/Kiokii. Capsules that melt/burst when lathered = medicube.us + JML. "
     "Kojic acid, turmeric, vitamin C, vitamin E = medicube.us + JML; niacinamide + rice extract = JML + medicube.us INCI. Without stripping = JML; makeup/impurities = medicube.us. "
     "How to use = medicube.us + JML (pea-size, ~1 min = JML); AM/PM = medicube.us FAQ. Skin types = medicube.us (JML: normal). Supplier form 'Cleansing Lotion' kept in sheet; product form Foam. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Vita Capsule Cream 53g
item("Skincare", "8800289479588", "Medicube Kojic Acid Turmeric Vita Capsule Cream 53g", MC, "Unisex", "29.99", 5,
     "Face Cream", "53", "g", "face-moisturizer", SK, {"age-group": ["Adults"], "product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Gel Cream", KAT, "Niacinamide", "Brightening", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Vita Capsule Cream 53g – Gel Moisturiser",
      "Shop Medicube Kojic Acid Turmeric Vita Capsule Cream 53g, a mix-your-own gel cream with niacinamide and vitamin C for even tone. Free UK delivery over £40."),
     "A customisable moisturiser of orange gel and golden capsules that you blend yourself, with niacinamide, kojic acid and turmeric for an even, radiant tone.",
     "Medicube Kojic Acid Turmeric Vita Capsule Cream 53g is a unisex brightening moisturiser for all skin types, presented as a light orange gel alongside soft yellow capsules. "
     "You mix the two on the back of your hand as the final step of your routine: more gel gives a lighter, fresher feel, while more capsule gives richer hydration. "
     "Niacinamide leads the formula with kojic acid, turmeric root extract, vitamin C and alpha-arbutin to help with the look of dark spots, uneven patches and dullness, while ceramide NP and several hyaluronic acids keep skin hydrated. "
     "It absorbs quickly without a greasy or sticky finish.",
     [keys(("Niacinamide", "helps even the look of tone and supports a clearer complexion."),
           ("Kojic acid and alpha-arbutin", "help with the look of dark spots and uneven patches."),
           ("Turmeric root extract and vitamin C", "bring glow to dull, tired-looking skin."),
           ("Ceramide NP and hyaluronic acid", "help hydrate and support the skin barrier.")),
      how("Use as the last step of your skincare routine, morning and/or evening.",
          "Mix the capsules and gel on the back of your hand.",
          "Oily skin: more gel, less capsule. Dry skin: a full capsule with gel. Combination: a balanced mix.",
          "Massage gently into clean skin until absorbed.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Vita Capsule Cream"), ("Product Type", "Gel and capsule moisturiser"),
      ("Weight", "53g"), ("Gender", "Unisex"), ("Skin Type", "All skin types; dull skin, dark spots and uneven tone"),
      ("Key Ingredients", "Niacinamide, kojic acid, turmeric, vitamin C, alpha-arbutin, ceramide NP"), ("Best For", "Daily brightening hydration")],
     [("Mix it your way", "adjust the gel-to-capsule ratio to suit oily, dry or combination skin."),
      ("Brightening moisturiser", "hydrates while targeting dark spots and uneven tone."),
      ("Light and non-greasy", "absorbs quickly and leaves a fresh, comfortable finish."),
      ("Fun to use", "the two-colour gel and capsules make your final step feel a little special.")],
     [("How do I mix the gel and capsules?", "Take some of each onto the back of your hand and blend with a fingertip. Use more gel for a lighter feel and more capsule for extra moisture."),
      ("Does it contain retinol?", "The ingredient list includes a very small amount of retinol alongside vitamin C. If you are pregnant or very sensitive, check the full ingredient list first."),
      ("Can I use it in the morning?", "Yes, morning and/or evening. As it targets dark spots, follow with SPF during the day.")],
     "done",
     "EAN 8800289479588 = Dodoskin SKU (Vita Capsule Cream 53g); Apotea SE lists EAN 8800366240667 for the same 53g cream (other market code). 53g = Dodoskin + Apotea + Stylevana. "
     "Gel + capsules mixed on back of hand, adjustable ratio = Dodoskin + Apotea; oily/dry/combination ratios = Apotea. Niacinamide, kojic acid, turmeric, ascorbic acid, alpha-arbutin, retinol, ceramide NP, hyaluronic acids = Dodoskin + Apotea INCI. "
     "Non-greasy/fast-absorbing = Dodoskin + Apotea. AM and/or PM = Apotea; final step = Dodoskin. All skin types = Dodoskin. ppm figures left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Vita Eye Gel Serum 30ml
item("Skincare", "8800289479656", "Medicube Kojic Acid Turmeric Vita Eye Gel Serum 30ml", MC, "Unisex", "23.99", 5,
     "Eye Contour Serum", "30", "ml", "eye-cream", SK, {"product-form": ["Gel"]},
     [MC, "Unisex", "Skincare", "Eye Serum", "Eye Gel", KAT, "Caffeine", "Dark Circles", "K-Beauty"],
     ("Medicube Kojic Acid Turmeric Vita Eye Gel Serum 30ml – Eye Gel",
      "Shop Medicube Kojic Acid Turmeric Vita Eye Gel Serum 30ml, a light eye gel with caffeine and vitamin C for puffy, dark eyes. Free UK delivery over £40."),
     "A featherlight eye gel serum that brightens tired eyes, with kojic acid, turmeric, vitamin C and caffeine.",
     "Medicube Kojic Acid Turmeric Vita Eye Gel Serum 30ml is a unisex eye treatment for all skin types, made for puffiness, dark circles and dullness around the eyes. "
     "Its lightweight, non-sticky gel absorbs fast and forms a breathable layer, so it sits comfortably under concealer by day or alone at night. "
     "Kojic acid, turmeric root extract and vitamin C help brighten the delicate eye area, caffeine helps with the look of puffiness, and retinol, niacinamide, panthenol and hyaluronic acid help smooth and hydrate the look of fine lines. "
     "It can also be patted onto other dull areas of the face.",
     [keys(("Kojic acid and turmeric root extract", "help brighten the look of dark circles."),
           ("Vitamin C (ascorbic acid)", "adds radiance to tired-looking skin."),
           ("Caffeine", "helps reduce the look of puffiness."),
           ("Retinol, niacinamide and hyaluronic acid", "help smooth and hydrate the look of fine lines.")),
      how("After cleansing, apply a small amount around the eyes.",
          "Gently pat with your ring finger until absorbed.",
          "Also apply to other dull-looking areas if you like.",
          "Use morning and night; layer concealer on top as usual.")],
     [("Brand", MC), ("Product Name", "Kojic Acid Turmeric Vita Eye Gel Serum"), ("Product Type", "Brightening eye gel serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Kojic acid, turmeric, vitamin C, caffeine, retinol, niacinamide"), ("Best For", "Tired, puffy or dark-circled eyes, day and night")],
     [("Wakes up tired eyes", "targets the look of puffiness, dark circles and dullness in one step."),
      ("Light gel texture", "absorbs quickly with no stickiness, so it never feels heavy around the eyes."),
      ("Concealer-friendly", "a breathable layer that sits well under make-up."),
      ("Generous 30ml", "a larger size than many eye creams, with enough to use on other dull areas too.")],
     [("Will it sit well under concealer?", "Yes. The gel absorbs fast and forms a light, breathable layer, so concealer goes on smoothly on top."),
      ("Can I use it on my eyelids?", "Apply it around the orbital area and pat gently; avoid getting it directly into the eyes."),
      ("Is it suitable for daytime use?", "Yes, it is designed for day and night. It contains vitamin C and a little retinol, so wear SPF during the day.")],
     "done",
     "EAN 8800289479656 = Dodoskin SKU + Carrefour UAE product code (Vita Eye Gel Serum 30ml). 30ml = Dodoskin + Carrefour. Puffiness, dark circles, dullness, brighten/firm = Dodoskin + Carrefour. "
     "Kojic acid, turmeric, vitamin C = Dodoskin + Carrefour; caffeine, retinol, niacinamide, panthenol, hyaluronic acid = Dodoskin INCI (+ Skinsort). Light non-sticky gel = Dodoskin + Carrefour; breathable layer = Carrefour; under concealer/day & night = Dodoskin. "
     "How to use = Dodoskin. All skin types = Dodoskin. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 One Day Exosome Shot Pore Ampoule 2000 30ml
item("Skincare", "8809981334928", "Medicube One Day Exosome Shot Pore Ampoule 2000 30ml", MC, "Unisex", "23.99", 5,
     "Face Cream", "30", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [MC, "Unisex", "Skincare", "Ampoule", "Serum", "Exosome", "Spicule", "Pore Care", "K-Beauty"],
     ("Medicube One Day Exosome Shot Pore Ampoule 2000 30ml – Spicule Serum",
      "Shop Medicube One Day Exosome Shot Pore Ampoule 2000 30ml, a mild spicule serum with lacto exosomes and AHA, BHA, PHA for pores. Free UK delivery over £40."),
     "A mild spicule ampoule that brings a microneedle-inspired feel home, with lacto exosomes and triple acids to refine pores and texture.",
     "Medicube One Day Exosome Shot Pore Ampoule 2000 30ml is a unisex pore and texture treatment, the milder 2000 strength of the One Day Exosome Shot range (7500 is the stronger version). "
     "Inspired by microneedling, it uses micro-sized, needle-shaped spicules from hydrolysed sponge, coated with lactobacillus exosomes, to help actives work into the skin – a gentle tingling as you massage it in is normal. "
     "AHA, BHA and PHA exfoliate to smooth texture and refine the look of enlarged pores, niacinamide brightens and panthenol soothes. "
     "Used in the evening after cleansing, it helps skin look smoother, tighter-pored and more luminous over time.",
     [keys(("Hydrolysed sponge spicules (2000)", "micro-sized, needle-shaped particles for a microneedle-inspired treatment."),
           ("Lactobacillus exosomes", "peptide-rich lacto exosomes that coat the spicules."),
           ("AHA, BHA and PHA", "exfoliate to refine the look of pores and texture."),
           ("Niacinamide and panthenol", "brighten and soothe.")),
      how("Use in the evening after cleansing.",
          "Beginners: apply to targeted areas only. Standard: apply over the whole face as the first step.",
          "Avoid the eyes and lips; rub and press gently to help absorption.",
          "Finish with a moisturiser. Patch test first if your skin is sensitive.")],
     [("Brand", MC), ("Product Name", "One Day Exosome Shot Pore Ampoule 2000"), ("Product Type", "Spicule ampoule serum (mild strength)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; enlarged pores and rough texture"),
      ("Key Ingredients", "Hydrolysed sponge spicules, lactobacillus exosomes, AHA/BHA/PHA, niacinamide, panthenol"), ("Best For", "Evening pore and texture care")],
     [("Microneedle-inspired at home", "spicules give a professional-treatment feel without a device."),
      ("Pores and texture", "triple acids and exosomes work towards smoother, refined-looking skin."),
      ("The gentler strength", "2000 is the mild option – a good place to start before 7500."),
      ("Flexible routine", "start on targeted areas, then move to the whole face as your skin adapts.")],
     [("Is the tingling normal?", "Yes. The spicules can cause tingling, warmth or slight redness that may last a while; this is an expected reaction. Stop using it if irritation persists."),
      ("What is the difference between 2000 and 7500?", "2000 is the mild strength with fewer spicules, ideal for beginners; 7500 is the stronger version for skin already used to spicule products."),
      ("Can I use it with my beauty device?", "Medicube advises that people new to spicule products should not combine it with AGE-R devices. Start with the ampoule on its own and follow with a moisturiser.")],
     "done",
     "EAN 8809981334928 = Dodoskin SKU (One Day Exosome Shot 2000 30ml). Retail name 'One Day Exosome Shot Pore Ampoule 2000 30ml' = Lookfantastic + Cult Beauty UK. 30ml = Dodoskin + Cult Beauty. "
     "Spicules (hydrolysed sponge) + lacto exosome = Dodoskin + Cult Beauty; AHA/BHA/PHA, niacinamide, panthenol = Dodoskin + Cult Beauty. 2000 mild / 7500 strong = Dodoskin. "
     "Evening after cleansing, avoid eyes/lips, rub/press, moisturiser, beginner vs standard method = Dodoskin + Cult Beauty. Tingling expected, patch test = Dodoskin + Cult Beauty; AGE-R caution = Dodoskin. "
     "Supplier form 'Face Cream' kept in sheet but product is an ampoule (taxonomy face serum). Different product from the PDRN Pink Collagen Exosome Shot 2000 and the 7500 already in store. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c26")
