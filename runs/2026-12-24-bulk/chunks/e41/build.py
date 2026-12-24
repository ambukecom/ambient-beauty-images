import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e41"
MX, SH = "Mixsoon", "Shiseido"
SK = GPC["skin-care"]


def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs,
         status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor=vendor, type="Skincare", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=SK, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)


def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))


# ---------------------------------------------------------------- 1 Mixsoon Soybean Milk Serum 50ml
item("8809732912528", "Mixsoon Soybean Milk Serum 50ml", MX, "Unisex", "30.49", 5, "Face Serum", "50", "ml", "face-serum",
     {"age-group": ["Adults"]},
     [MX, "Unisex", "Skincare", "Serum", "Korean Skincare", "Bean", "Fermented Skincare", "Ceramides", "Peptides"],
     ("Mixsoon Soybean Milk Serum 50ml – Fermented Soybean Face Serum",
      "Shop Mixsoon Soybean Milk Serum 50ml, a light Korean serum with fermented soybean, ceramide NP and peptides for soft, nourished, glowing skin."),
     "A silky, milky serum that pairs fermented soybean with ceramides and peptides for skin that looks nourished and plump.",
     "Mixsoon Soybean Milk Serum 50ml is a unisex, lightweight face serum from the brand's fermented Bean line. "
     "Lactobacillus/soybean ferment extract sits at its heart, joined by fermented rice, Job's tears (coix seed) and potato extracts, a ginseng root ferment and ceramide NP to support the moisture barrier. "
     "A trio of peptides and soluble collagen round out the formula, aimed at skin that wants more bounce and a healthier-looking glow. "
     "It absorbs quickly, so a few drops pressed in after toner leave skin comfortable rather than sticky.",
     [keys(("Lactobacillus/soybean ferment extract", "the hero of Mixsoon's Bean range, for nourished-feeling skin."),
           ("Fermented rice, coix seed and potato extracts", "a fermented botanical blend that helps skin look brighter and feel hydrated."),
           ("Ceramide NP", "a skin-identical lipid that supports the moisture barrier."),
           ("Peptides and soluble collagen", "oligopeptide-29, oligopeptide-32 and palmitoyl pentapeptide-4 for a smoother, firmer-looking finish.")),
      how("Cleanse, then apply your toner (and essence, if you use one).",
          "Dispense a few drops into your palms.",
          "Smooth over the whole face, then press and pat gently until absorbed.",
          "Follow with your moisturiser.")],
     [("Brand", MX), ("Product Name", "Soybean Milk Serum"), ("Product Type", "Fermented face serum"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive skin"),
      ("Key Ingredients", "Soybean ferment, rice/coix/potato ferments, ceramide NP, peptides"), ("Best For", "Daily nourishment and glow, morning and night")],
     [("Milky but light", "a serum texture that sinks in quickly without a greasy film."),
      ("Fermentation-focused", "several ferments in one bottle, led by soybean."),
      ("Barrier and bounce", "ceramide NP for comfort, peptides for a firmer-looking finish."),
      ("Easy to layer", "slots between toner and moisturiser in any routine.")],
     [("What makes it a 'milk' serum?", "It has a soft, milky serum texture built on fermented soybean extract and hydrolysed soy protein, while still absorbing quickly like a lightweight serum."),
      ("Can I use it with other Mixsoon Bean products?", "Yes. It is part of the fermented Bean family and sits after a toner or essence and before your cream."),
      ("Is it suitable for sensitive skin?", "Retailers describe it as suitable for sensitive skin, and it contains soothing green tea, thyme and apple mint leaf extracts. Patch test on the wrist or behind the ear before first use.")],
     "done",
     "EAN 8809732912528 = Superdrug mp-00136811 (Soybean Milk Serum 50ml, EAN shown) + MiiN Trade URL 8809732912528. 50ml = Superdrug + MiiN + Pure Seoul. "
     "Full INCI (soybean ferment, rice/coix/potato ferments, ginseng ferment, ceramide NP, peptides, soluble collagen, green tea/thyme/apple mint) = Superdrug + Pure Seoul; peptides + collagen + nano-ceramides = MiiN + Pure Seoul. "
     "Lightweight, fast-absorbing = Superdrug + MiiN + Pure Seoul; sensitive skin = Superdrug + Pure Seoul; after toner, few drops, pat in = Superdrug + Pure Seoul. "
     "Superdrug's anti-inflammatory/acne claims and MiiN's 72-hour fermentation not used. Supplier form 'Face Cream' – it is a serum, so form written as Face Serum and taxonomy Face Serums. No product-form label set. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Shiseido Benefiance Wrinkle Smoothing Cream 50ml
item("0729238149533", "Shiseido Benefiance Wrinkle Smoothing Cream 50ml", SH, "Women", "28.99", 5, "Face Cream", "50", "ml",
     "face-moisturizer", {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SH, "Women", "Skincare", "Moisturiser", "Anti-Ageing", "Face Cream", "Benefiance", "Wrinkle Care"],
     ("Shiseido Benefiance Wrinkle Smoothing Cream 50ml – Anti-Ageing Cream",
      "Shop Shiseido Benefiance Wrinkle Smoothing Cream 50ml, a rich anti-ageing moisturiser with ReNeura Technology+ for smoother, softer-looking skin."),
     "A rich yet non-greasy anti-wrinkle cream from Shiseido's Benefiance line, built around ReNeura Technology+.",
     "Shiseido Benefiance Wrinkle Smoothing Cream 50ml is a women's anti-ageing face moisturiser designed for skin concerned with wrinkles, fine lines and dryness. "
     "At its core is ReNeura Technology+, Shiseido's Benefiance technology created to keep skin responsive to the cream's care. "
     "The moisturising formula, which includes niacinamide, caffeine and glycerin, nourishes and softens, helping lines look less visible and skin look smoother and more rested. "
     "Despite its richness, it leaves a non-greasy finish that sits comfortably under make-up.",
     [keys(("ReNeura Technology+", "Shiseido's signature Benefiance technology, designed to help skin stay receptive to skincare."),
           ("Niacinamide", "a well-known skincare ingredient in the formula."),
           ("Glycerin", "a humectant that helps hold moisture in the skin."),
           ("Caffeine", "part of the formula's energising blend.")),
      how("Use in the morning after cleansing and applying your softener or lotion.",
          "Take a small amount on your fingertips and dot it on the cheeks, forehead, nose and chin.",
          "Smooth gently over the face, starting with the larger areas and working from the centre outwards.")],
     [("Brand", SH), ("Product Name", "Benefiance Wrinkle Smoothing Cream"), ("Product Type", "Anti-ageing moisturising cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "Skin concerned with wrinkles, dryness and loss of resilience"),
      ("Key Ingredients", "ReNeura Technology+, niacinamide, glycerin, caffeine"), ("Best For", "Daily morning anti-ageing moisture")],
     [("Targets visible lines", "made to reduce the look of wrinkles and fine lines."),
      ("Rich, never greasy", "a nourishing cream with a comfortable, non-greasy finish."),
      ("Signature technology", "ReNeura Technology+ sits at the heart of the Benefiance range."),
      ("A luxurious gift", "a classic Shiseido jar for anyone building an anti-ageing routine.")],
     [("When should I apply it?", "Shiseido recommends it each morning after cleansing and balancing the skin with a softener, before make-up."),
      ("What is ReNeura Technology+?", "It is the technology found across Shiseido's Benefiance products, designed to keep skin responsive to the anti-ageing care in the formula."),
      ("Will it feel heavy?", "It is a rich, moisturising cream, but retailers describe the finish as non-greasy, so it layers comfortably under make-up.")],
     "done",
     "Stockfile barcodes 0729238149533 + 0768614149538; 0768614149538 = shiseido.co.uk product URL (Benefiance Wrinkle Smoothing Cream, 50ml option). 50ml = shiseido.co.uk + Harrods. "
     "ReNeura Technology+, reduces look of wrinkles/fine lines, moisturising = shiseido.co.uk + Harrods; niacinamide, glycerin, caffeine in INCI = shiseido.co.uk + Harrods. Non-greasy = Harrods; morning use, centre-outwards application = shiseido.co.uk. "
     "KOMBU-Bounce Complex and the 2-week/consumer-test claims are only on shiseido.co.uk (may be a newer formula) – not used. Shiseido markets it to all skin types; supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Shiseido Benefiance Wrinkle Smoothing Contour Serum 30ml
item("0729238155800", "Shiseido Benefiance Wrinkle Smoothing Contour Serum 30ml", SH, "Women", "51.49", 5, "Anti-Ageing Serum", "30", "ml",
     "face-serum", {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [SH, "Women", "Skincare", "Serum", "Anti-Ageing", "Retinol", "Benefiance", "Wrinkle Care"],
     ("Shiseido Benefiance Wrinkle Smoothing Contour Serum 30ml – Retinol",
      "Shop Shiseido Benefiance Wrinkle Smoothing Contour Serum 30ml, a retinol anti-ageing serum with ReNeura Technology+ to smooth the look of wrinkles."),
     "A silky retinol serum that uses Shiseido's Soft Caps and ReNeura Technology+ to smooth and plump the look of wrinkles.",
     "Shiseido Benefiance Wrinkle Smoothing Contour Serum 30ml is a women's anti-ageing face serum that targets deep-set wrinkles and lines, including vertical lines. "
     "Retinol Soft Caps break open as the serum is applied, releasing their retinol while ReNeura Technology+, with ashitaba and natsume extracts, helps skin stay receptive to the treatment. "
     "The KOMBU-Bounce Complex, based on Japanese algae, adds to the plumping, contour-smoothing effect, and the light formula also moisturises for a suppler feel. "
     "It is dermatologist tested and fits between cleansing and moisturiser, morning and night.",
     [keys(("Retinol Soft Caps", "capsules that release retinol on application to visibly smooth wrinkles."),
           ("ReNeura Technology+", "with ashitaba and natsume extracts, designed to keep skin responsive to care."),
           ("KOMBU-Bounce Complex", "an algae-based complex that helps plump the look of lines.")),
      how("Use morning and evening after cleansing (and softener), before moisturiser.",
          "Press the pump twice and smooth over the cheeks, forehead, nose and chin.",
          "Finish with gentle upward strokes.",
          "When using it in the morning, follow with an SPF.")],
     [("Brand", SH), ("Product Name", "Benefiance Wrinkle Smoothing Contour Serum"), ("Product Type", "Retinol anti-ageing serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Retinol Soft Caps, ReNeura Technology+, KOMBU-Bounce Complex"), ("Best For", "Twice-daily wrinkle care")],
     [("Retinol made gentle", "Soft Caps release retinol as you smooth the serum on."),
      ("Works on deeper lines", "designed for wrinkles that need more than a moisturiser."),
      ("Lifting finish", "upward strokes on application make it a mini facial ritual."),
      ("Dermatologist tested", "a serum suitable for all skin types.")],
     [("Does it contain retinol?", "Yes. Its Retinol Soft Caps release retinol when the serum is applied, which is why it is recommended to wear SPF when using it in the day."),
      ("How much should I use?", "Two pumps are enough for the whole face. Smooth it on and finish with upward strokes, then apply your moisturiser."),
      ("Can I use it with the Benefiance Wrinkle Smoothing Cream?", "Yes. The serum goes on first, after cleansing and softener, and the cream follows as your moisturiser.")],
     "done",
     "Supplier name 'Wrinkle Smoothing Serum 30ml'; brand/retailer name is Benefiance Wrinkle Smoothing Contour Serum – title uses the full brand name (stockfile barcodes 0729238155800, 0768614155805, 0768614225591; shiseido.com US item 0730852155800 shares the 155800 stem). "
     "Retinol Soft Caps + ReNeura Technology+ = shiseido.com US + John Lewis + well.ca; ashitaba/natsume + KOMBU-Bounce = shiseido.com + John Lewis. Vertical wrinkles + moisturises + SPF in day = John Lewis; all skin types = shiseido.com + well.ca; dermatologist tested = all three. "
     "AM/PM after cleansing, before moisturiser = John Lewis + well.ca; 2 pumps = shiseido.com + well.ca; upward strokes = shiseido.com. Three barcodes may indicate different packaging/versions – check box. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Shiseido Firming Massage Mask 50ml
item("0729238143487", "Shiseido Firming Massage Mask 50ml", SH, "Women", "39.99", 5, "Face Mask", "50", "ml", "face-mask",
     {"age-group": ["Adults"]},
     [SH, "Women", "Skincare", "Face Mask", "Massage Mask", "Firming", "Hydrating", "Anti-Ageing"],
     ("Shiseido Firming Massage Mask 50ml – Firming Hydrating Face Mask",
      "Shop Shiseido Firming Massage Mask 50ml, a gel-cream massage mask that firms and hydrates in just minutes for smoother, more radiant-looking skin."),
     "A dewy gel-cream that turns a few minutes of facial massage into a firming, hydrating mask treatment.",
     "Shiseido Firming Massage Mask 50ml is a women's face mask that combines the relaxing, anti-ageing ritual of massage with the hydrating and firming benefits of a mask. "
     "Its dewy gel-cream texture is comfortable to work over the skin, and Shiseido's LAG Revitalizer helps energise and retexture the look of the complexion. "
     "After a 2–3 minute massage and a short 3-minute rest, the mask is simply tissued away, leaving skin looking smoother, suppler and more radiant. "
     "A spatula is included for hygienic application, and the mask is dermatologist tested.",
     [("What's Inside", ul(["LAG Revitalizer, to help energise and retexture the look of the skin",
                             "A dewy gel-cream base for rich hydration",
                             "Spatula included for hygienic use"])),
      how("Cleanse and balance the skin with your lotion or toner.",
          "Use the spatula to take a small amount into your palm.",
          "Smooth over the whole face with your fingertips and massage gently for 2–3 minutes.",
          "Leave on for about 3 minutes more, then remove with a tissue.")],
     [("Brand", SH), ("Product Name", "Firming Massage Mask"), ("Product Type", "Firming and hydrating massage mask"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Texture", "Dewy gel-cream"),
      ("Key Ingredients", "LAG Revitalizer"), ("Best For", "A quick at-home facial or pre-event skin boost")],
     [("Massage and mask in one", "a relaxing ritual with firming and hydrating results."),
      ("Done in minutes", "around 2–3 minutes of massage plus 3 minutes' rest."),
      ("No rinsing needed", "simply remove with a tissue and carry on with your routine."),
      ("Pampering gift", "a little jar of spa time for someone who loves skincare.")],
     [("Do I need to rinse it off?", "No. After massaging and leaving it for about 3 minutes, remove the mask with a tissue and continue with your skincare."),
      ("How long does the treatment take?", "About 5–6 minutes in total: 2–3 minutes of gentle massage, then roughly 3 minutes left on the skin."),
      ("Why is there a spatula?", "The spatula lets you scoop the gel-cream out without dipping your fingers into the jar, keeping the product clean.")],
     "done",
     "EAN 0729238143487 = shiseido.com US item 0729238143487 (Firming Massage Mask 50ml). 50ml = shiseido.com + Lyko + Lookfantastic title. "
     "Massage + mask, firming and hydrating, dewy gel-cream, LAG Revitalizer, dermatologist tested = shiseido.com + Lyko + Beautycourt. Use (spatula, massage 2–3 min, leave 3 min, tissue off) = all three. "
     "Vitamin E granules mentioned only on shiseido.com – left out. Shiseido US and Lyko mark it discontinued. Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Shiseido Men Cleansing Foam 125ml
item("0768614143857", "Shiseido Men Cleansing Foam 125ml", SH, "Men", "31.99", 5, "Cleansing Mousse", "125", "ml", "face-cleanser",
     {"age-group": ["Adults"], "product-form": ["Foam"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Cleanser", "Foam Cleanser", "Face Wash", "Shiseido Men"],
     ("Shiseido Men Cleansing Foam 125ml – Men's Daily Face Wash",
      "Shop Shiseido Men Cleansing Foam 125ml, a foaming men's face wash that removes dirt and excess oil without drying skin. Free UK delivery over £40."),
     "A daily foaming face wash for men that clears away dirt and oil while leaving skin soft rather than tight.",
     "Shiseido Men Cleansing Foam 125ml is a men's daily face wash that lathers on damp skin to lift away dirt, impurities and excess oil. "
     "It is designed to cleanse thoroughly without over-drying, so skin is left feeling fresh, clean and comfortable instead of stripped. "
     "Massaged into damp skin, it also works through facial hair, making it a natural first step before shaving. "
     "It suits all skin types and leads into the rest of the Shiseido Men routine.",
     [("What It Does", ul(["Removes dirt, impurities and excess oil",
                           "Cleanses without over-drying or leaving skin tight",
                           "Leaves skin feeling fresh, clean and soft"])),
      how("Wet your face.",
          "Work a small amount into a lather with water.",
          "Massage over the damp face and neck, including any facial hair.",
          "Rinse thoroughly, then follow with your Shiseido Men lotion or moisturiser.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Cleansing Foam"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Men"), ("Skin Type", "All skin types"),
      ("Format", "Lathers into a foam with water"), ("Best For", "Daily cleansing and pre-shave prep")],
     [("Deep clean, no tightness", "lifts oil and grime while keeping skin comfortable."),
      ("Face and beard in one", "massages through facial hair as well as skin."),
      ("Shave-ready skin", "a clean, fresh base before your razor."),
      ("Step one of the routine", "pairs with the rest of the Shiseido Men range.")],
     [("Can I use it before shaving?", "Yes. Massage it over damp skin and facial hair, rinse, and your skin is clean and ready for shaving cream."),
      ("Is it suitable for oily skin?", "Yes. It is made for all skin types and helps remove excess oil without over-drying."),
      ("How often should I use it?", "Use it as your daily face wash; many men use it once or twice a day, followed by a lotion or moisturiser.")],
     "done",
     "EAN 0768614143857 not shown on any page opened; identity by name/size (Lookfantastic 'Shiseido Men's Cleansing Foam 125ml' + Alza 'Shiseido Men Cleansing Foam 125 ml'). This is the earlier Shiseido Men cleanser – the current version is 'Shiseido Men Face Cleanser' 0768614171522 (not used). "
     "Removes dirt/impurities/excess oil without over-drying, all skin types, massage on damp skin and rinse = Lookfantastic + Alza. Softens facial hair before shaving + non-comedogenic = Lookfantastic only (used softly as 'works through facial hair'). "
     "Taxonomy Facial Cleansers, product-form Foam. Supplier form 'Cleansing Mousse' kept. Supplier gender Men kept.")

# ---------------------------------------------------------------- 6 Shiseido Men Energising Moisturiser Extra Light Fluid 100ml
item("0729238171541", "Shiseido Men Energising Moisturiser Extra Light Fluid 100ml", SH, "Men", "20.99", 5, "Face Cream", "100", "ml",
     "face-moisturizer", {"age-group": ["Adults"], "product-form": ["Lotion"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Moisturiser", "Lightweight", "Hydrating", "Shiseido Men"],
     ("Shiseido Men Energising Moisturiser Extra Light Fluid 100ml",
      "Shop Shiseido Men Energising Moisturiser Extra Light Fluid 100ml, a weightless men's fluid with antioxidant tsubaki extract for 32-hour hydration."),
     "An extra-light, non-greasy fluid for men that hydrates for up to 32 hours and helps skin look fresher.",
     "Shiseido Men Energising Moisturiser Extra Light Fluid 100ml is a lightweight men's face moisturiser made to reduce the look of fine lines, dullness and dryness. "
     "Its fluid texture absorbs immediately with no greasy feel, and Shiseido reports 32 hours of hydration in instrumental testing. "
     "Antioxidant tsubaki (camellia) extract, a Japanese botanical, is the highlighted ingredient, supported by rice germ oil and glycerin. "
     "It is light enough to be used around the eyes too, so one bottle covers the whole face, morning and night.",
     [keys(("Tsubaki (camellia) extract", "an antioxidant Japanese botanical."),
           ("Rice germ oil", "a nourishing oil in the formula."),
           ("Glycerin", "helps keep skin hydrated.")),
      how("Use morning and night after cleansing (and serum, if you use one).",
          "Press the pump twice into your palm.",
          "Spread evenly over the face; it can also be used around the eyes.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Energizing Moisturizer Extra Light Fluid"), ("Product Type", "Lightweight face moisturiser"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Texture", "Extra-light fluid, non-greasy"),
      ("Key Ingredients", "Tsubaki (camellia) extract, rice germ oil, glycerin"), ("Best For", "Daily lightweight hydration, day and night")],
     [("Weightless feel", "an extra-light fluid that disappears into skin."),
      ("32-hour hydration", "long-lasting moisture from a single application, per Shiseido's testing."),
      ("Face and eyes in one", "can double as an eye cream – one less product to buy."),
      ("Fresher-looking skin", "helps reduce the look of dullness and fine lines.")],
     [("Can I use it as an eye cream?", "Yes. Shiseido says this fluid can also be used around the eyes, so it works as a face and eye moisturiser in one."),
      ("Will it feel greasy?", "No. It is an extra-light fluid that absorbs immediately and leaves a non-greasy finish."),
      ("Does it contain SPF?", "No, it has no SPF. If you are out in the sun, add a separate sunscreen in the morning.")],
     "done",
     "EAN 0729238171541 = shiseido.com US item 0729238171541 (Men Energizing Moisturizer Extra Light Fluid 100ml); stockfile also 0768614171546. 100ml = shiseido.com + John Lewis. "
     "Fine lines/dullness/dryness, 32-hour hydration, tsubaki antioxidant, can be used as eye cream, absorbs fast/non-greasy, 2 pumps = shiseido.com + John Lewis; rice germ oil + glycerin in INCI = both. No SPF + day and night = John Lewis. "
     "Title uses UK spelling (Energising Moisturiser) as John Lewis/Lookfantastic; spec Product Name keeps brand's US spelling. Supplier form 'Face Cream' kept (it is a fluid; product-form Lotion). Supplier gender Men kept.")

# ---------------------------------------------------------------- 7 Shiseido Men Hydro Master Gel 75ml
item("0729238143944", "Shiseido Men Hydro Master Gel 75ml", SH, "Men", "15.99", 5, "Face Gel", "75", "ml", "face-moisturizer",
     {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Moisturiser", "Gel Moisturiser", "Pore Care", "Shiseido Men"],
     ("Shiseido Men Hydro Master Gel 75ml – Men's Hydrating Gel Moisturiser",
      "Shop Shiseido Men Hydro Master Gel 75ml, a light men's gel moisturiser with peony root extract that hydrates skin and refines the look of pores."),
     "A fresh, light gel moisturiser for men that hydrates dry patches while keeping shine and pores in check.",
     "Shiseido Men Hydro Master Gel 75ml is a men's gel moisturiser for skin that is dry in some places and oily in others. "
     "Shiseido's Hydro Master Technology delivers long-lasting moisture and softness, while peony root extract helps with excess oil and the look of enlarged pores. "
     "A Damage Defense Complex supports the skin against everyday signs of ageing, and the light gel absorbs quickly with a fresh feel. "
     "It is non-comedogenic and dermatologically tested, and goes on after cleansing or shaving.",
     [keys(("Hydro Master Technology", "Shiseido's technology for long-lasting hydration and softness."),
           ("Peony root extract", "helps control excess oil and the look of enlarged pores."),
           ("Damage Defense Complex", "helps defend skin against signs of ageing.")),
      how("Use after cleansing and shaving, day and night.",
          "Press the pump twice.",
          "Smooth evenly over the entire face.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Hydro Master Gel"), ("Product Type", "Hydrating gel moisturiser"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Skin Type", "Normal to combination skin with dry areas"),
      ("Key Ingredients", "Hydro Master Technology, peony root extract, Damage Defense Complex"), ("Best For", "Lightweight daily hydration after cleansing or shaving")],
     [("Balances dry and oily zones", "moisture where it is needed, less shine where it is not."),
      ("Light gel texture", "absorbs fast and feels fresh on the skin."),
      ("Pore-minded", "helps minimise the look of enlarged pores."),
      ("Post-shave friendly", "a quick, comfortable step after your razor.")],
     [("Is it good for oily or combination skin?", "Yes. It is a light gel designed for skin with both dry and oily areas, with peony root extract to help with excess oil, and it is non-comedogenic."),
      ("Can I apply it straight after shaving?", "Yes. Shiseido recommends it after cleansing and shaving, morning and night."),
      ("How much should I use?", "Two pumps are enough for the whole face.")],
     "done",
     "EAN 0729238143944 not shown on pages opened; Notino image path shows 768614143949 (same 14394x stem – EU code). Identity by name/size: Lookfantastic 'Men's Hydro Master Gel 75ml' + Notino IE 'Men Hydro Master Gel 75 ml'. "
     "Hydro Master Technology, peony root extract, Damage Defense Complex, pores/excess oil, softening, non-comedogenic, dermatologically tested, after cleansing/shaving, 2 pumps = Lookfantastic + Notino. Dry + oily areas = Lookfantastic (dry/rough) + Notino (dry and oily areas); normal/combination = Notino. "
     "Notino's 'cooling effect' used only as 'fresh feel'. Contains alcohol and fragrance (Notino INCI). Supplier gender Men kept.")

# ---------------------------------------------------------------- 8 Shiseido Men Moisturising Recovery Cream 50ml
item("0768614143819", "Shiseido Men Moisturising Recovery Cream 50ml", SH, "Men", "16.99", 5, "Face Cream", "50", "ml", "face-moisturizer",
     {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Moisturiser", "Face Cream", "Soothing", "Post-Shave", "Shiseido Men"],
     ("Shiseido Men Moisturising Recovery Cream 50ml – Men's Soothing Cream",
      "Shop Shiseido Men Moisturising Recovery Cream 50ml, a soothing men's face cream that quickly rehydrates dry, irritated and shaving-stressed skin."),
     "A soft, comforting cream for men whose skin feels dry, rough or sore after shaving and daily exposure.",
     "Shiseido Men Moisturising Recovery Cream 50ml is a men's face cream made to rehydrate and soothe skin that feels dry, coarse or irritated. "
     "It acts quickly on contact, giving generous moisture to skin stressed by shaving, weather and city life, and is aimed especially at men who experience stinging, burning or redness after a shave. "
     "A Damage Defence Complex helps protect against everyday environmental stress, while the soft, comfortable texture makes it easy to wear every day. "
     "Apply after cleansing or shaving and adjust the amount to how dry your skin feels.",
     [("What It Does", ul(["Rehydrates dry, irritated skin quickly",
                           "Soothes skin that feels stressed after shaving",
                           "Damage Defence Complex helps protect against environmental stress"])),
      how("Use after cleansing or shaving.",
          "Take an amount that suits how dry your skin feels.",
          "Smooth evenly over the face.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Moisturizing Recovery Cream"), ("Product Type", "Soothing moisturising cream"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Men"), ("Skin Type", "All skin types, especially dry or irritated skin"),
      ("Texture", "Soft, comfortable cream"), ("Best For", "Daily moisture and post-shave comfort")],
     [("Post-shave relief", "made for skin that stings or reddens after shaving."),
      ("Fast-acting moisture", "rehydrates dry, coarse skin as soon as it goes on."),
      ("Everyday protection", "a Damage Defence Complex helps shield against daily stress."),
      ("Comfortable texture", "soft and easy to wear, day after day.")],
     [("Is it suitable if my skin reacts to shaving?", "Yes. It is aimed at men whose skin stings, burns or goes red after shaving, and is designed to soothe and rehydrate."),
      ("How much should I use?", "Adjust the amount to your skin: a little more on dry or rough days, less when your skin feels balanced."),
      ("Can I use it every day?", "Yes. Apply it after cleansing or shaving as your daily moisturiser.")],
     "done",
     "EAN 0768614143819 not shown on pages opened; identity by name/size: Lookfantastic 'Men's Moisturizing Recovery Cream 50ml' + Lyko 'Men Moisturizing Recovery Cream 50 ml'. "
     "Rehydrates and soothes dry/irritated skin, after cleansing/shaving = Lookfantastic + Lyko; protects against environmental stress = Lyko + Lookfantastic (Damage Defence Complex). Stinging/burning/redness after shaving + all skin types = Lookfantastic; soft comfortable texture, adjust amount = Lyko; shaving/weather/urban stress = Cult Beauty. "
     "Lyko's 24-hour moisture claim not used (one source). Lyko marks it discontinued. Supplier gender Men kept.")

# ---------------------------------------------------------------- 9 Shiseido Men Total Revitalizer Eye Cream 15ml
item("0729238184107", "Shiseido Men Total Revitalizer Eye Cream 15ml", SH, "Men", "37.49", 5, "Eye Contour Cream", "15", "ml", "eye-cream",
     {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SH, "Men", "Skincare", "Men's Skincare", "Eye Cream", "Anti-Ageing", "Dark Circles", "Shiseido Men"],
     ("Shiseido Men Total Revitalizer Eye Cream 15ml – Men's Anti-Ageing Eye",
      "Shop Shiseido Men Total Revitalizer Eye Cream 15ml, a men's anti-ageing eye cream with Rice Bran Technology for fine lines and dark circles."),
     "A men's eye cream that uses Shiseido's Rice Bran Technology to take on lines, dullness and tired-looking eyes.",
     "Shiseido Men Total Revitalizer Eye Cream 15ml is a high-performance anti-ageing eye cream for men. "
     "Built on Rice Bran Technology, it addresses five concerns around the eye area – wrinkles, sagging, dullness, roughness and loss of firmness – and helps the look of dark circles. "
     "Rice-derived ingredients work alongside niacinamide, squalane, glycerin and shea butter in a texture that absorbs quickly. "
     "A small amount patted around the eye bone, morning and evening, is all it takes.",
     [keys(("Rice Bran Technology", "Shiseido's rice-derived complex at the heart of the Total Revitalizer range."),
           ("Niacinamide", "a skincare favourite included in the formula."),
           ("Squalane and shea butter", "help soften and nourish the delicate eye area."),
           ("Glycerin", "helps keep the skin hydrated.")),
      how("Use morning and evening as the last step of your routine.",
          "Take a small amount on your fingertip.",
          "Smooth or pat gently around the eye bone area.",
          "Avoid contact with the eyes; if it gets into them, rinse with cool or lukewarm water.")],
     [("Brand", SH), ("Product Name", "Shiseido Men Total Revitalizer Eye"), ("Product Type", "Anti-ageing eye cream"),
      ("Volume", "15ml / 0.5 fl oz"), ("Gender", "Men"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Rice Bran Technology, niacinamide, squalane, shea butter, glycerin"), ("Best For", "Twice-daily eye care")],
     [("Five concerns, one cream", "wrinkles, sagging, dullness, roughness and firmness."),
      ("Brighter-looking eyes", "helps with the look of dark circles."),
      ("Quick to absorb", "no lingering greasy feel around the eyes."),
      ("Compact 15ml tube", "easy to keep in a wash bag or gym kit.")],
     [("How is it different from the Total Revitalizer Cream?", "The eye cream is formulated for the delicate eye area and is applied around the eye bone, while the Total Revitalizer Cream is the face moisturiser in the same range."),
      ("How much do I need?", "Only a small amount – about pea-sized – patted gently around the eye bone."),
      ("When should I apply it?", "Morning and evening, as the last step of your skincare routine. In the morning, you can layer sunscreen over it.")],
     "done",
     "EAN 0729238184107 = shiseido.com US item 0729238184107 + Superdrug mp-00504560 (EAN shown). 15ml = shiseido.com + Superdrug + well.ca. "
     "Rice Bran Technology, five concerns (wrinkles, sagging, dullness, roughness, firmness), AM/PM last step, small amount around eye bone, avoid eyes/rinse = shiseido.com + well.ca; niacinamide, squalane, glycerin, shea butter in INCI = shiseido.com + well.ca. "
     "Dark circles = shiseido.com + Superdrug; fast-absorbing = shiseido.com + Superdrug; pea-sized/pat + under sunscreen = Superdrug; all skin types = shiseido.com (Superdrug: sensitive). Title adds 'Cream' as the brand's full name. Supplier gender Men kept.")

for p in P:
    print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
