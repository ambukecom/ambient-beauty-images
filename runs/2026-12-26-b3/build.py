import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
BRAND_COL["Lancaster"] = "716313854292"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
SK, RX, LT = "Sunkissed", "Revox", "Lattafa"

# ---------------------------------------------------------------- 1 Sunkissed Night Repair Serum 30ml
item("Skincare", "5055193544263", "Sunkissed Night Repair Serum 30ml", SK, "Unisex", "13.99", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Face Serum", "Night Serum", "Niacinamide", "Hyaluronic Acid", "Hydrating"],
     ("Sunkissed Night Repair Serum 30ml – Niacinamide Overnight Face Serum",
      "Shop Sunkissed Night Repair Serum 30ml, an overnight face serum with niacinamide and hyaluronic acid to hydrate and refresh skin while you sleep."),
     "A lightweight overnight serum that pairs niacinamide with hyaluronic acid to hydrate, balance and refresh skin while you sleep.",
     "Sunkissed Night Repair Serum 30ml is a unisex face serum made to work while you rest, so you wake up to a fresher, more hydrated complexion. "
     "Its light texture absorbs quickly with no sticky residue, letting sodium hyaluronate, a form of hyaluronic acid, help plump and hydrate the skin overnight. "
     "Niacinamide helps balance oily skin and congestion and helps keep blemishes and breakouts in check, while a trio of ferments – galactomyces, rice bran and bifida – rounds out the formula. "
     "Pressed in after cleansing and toning, it slips easily under your usual night cream and suits all skin types.",
     [keys(("Niacinamide", "helps balance oily skin and congestion and helps fight blemishes."),
           ("Sodium hyaluronate (hyaluronic acid)", "helps plump and hydrate the skin."),
           ("Galactomyces, rice bran and bifida ferments", "fermented ingredients that complete the overnight formula."),
           ("Glycerin", "a humectant that supports hydration.")),
      how("At night, cleanse and tone your skin.",
          "Press a small amount into the face and neck, working from the centre outwards.",
          "Follow with your usual night cream.")],
     [("Brand", SK), ("Product Name", "Night Repair Serum"), ("Product Type", "Overnight face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including oily and congestion-prone skin"),
      ("Formula", "Lightweight, fast-absorbing; contains fragrance"), ("Best For", "Evening routines, all year round")],
     [("Works while you sleep", "an easy overnight step for a fresher-looking morning complexion."),
      ("Balancing and hydrating", "niacinamide and hyaluronic acid in one serum."),
      ("No sticky finish", "a light texture that sinks in fast under night cream."),
      ("Everyday price", "a simple way to add a targeted serum to your routine.")],
     [("Can I use it if I have oily skin?", "Yes. Niacinamide is included to help balance oily skin and congestion, and the formula suits all skin types."),
      ("Can I use it in the morning?", "It is designed as a night serum, applied after cleansing and toning and before your night cream."),
      ("Does it contain fragrance?", "Yes. It contains parfum, citronellol and linalool, so patch test first if your skin reacts to fragrance.")],
     "done",
     "EAN 5055193544263 + 30ml + overnight hydrate/refresh, hyaluronic acid plump/hydrate, niacinamide for oily skin/congestion/blemishes, all skin types, full INCI, how to use = Superdrug (no longer online). "
     "30ml + rejuvenating night serum, lightweight, absorbs quickly with no sticky residue, vegan/cruelty-free = Cosmetify. Vegan claim single-source – not made. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Sunkissed Twist To Swirl Cleansing Balm 40g (needs-review)
item("Skincare", "5055193553739", "Sunkissed Twist To Swirl Cleansing Balm 40g", SK, "Unisex", "13.99", 5,
     "Cleansing Balm", "40", "g", "face-cleanser", GPC["skin-care"], {"age-group": ["Adults"]},
     [SK, "Unisex", "Skincare", "Cleanser", "Cleansing Balm", "Makeup Remover", "Vegan", "Cruelty Free"],
     ("Sunkissed Twist To Swirl Cleansing Balm 40g – Vegan Face Cleanser",
      "Shop Sunkissed Twist To Swirl Cleansing Balm 40g, a vegan, cruelty-free face cleansing balm made without alcohol, parabens, silicones or sulphates."),
     "A comforting cleansing balm that takes the first step of your routine from makeup-on to fresh, clean skin.",
     "Sunkissed Twist To Swirl Cleansing Balm 40g is a unisex face cleanser in a rich balm format, made for anyone who likes a gentle, cushioning way to cleanse. "
     "Like other cleansing balms, it is worked over dry skin to loosen makeup, sunscreen and the day's grime, then rinsed away to leave the face feeling clean and soft rather than stripped. "
     "It is vegan and cruelty-free, and formulated without alcohol, parabens, phthalates, silicones or sulphates. "
     "The 40g size is easy to keep by the sink or pack in a wash bag.",
     [("What's Inside", kd([("Formula", "a vegan cleansing balm with no animal-derived ingredients."),
                            ("Formulated without", "alcohol, parabens, phthalates, silicones and sulphates.")])),
      how("Massage a small amount over dry skin to loosen makeup and impurities.",
          "Add a little warm water to emulsify, then rinse thoroughly or remove with a warm cloth.",
          "Follow with your usual toner, serum and moisturiser.")],
     [("Brand", SK), ("Product Name", "Twist To Swirl Cleansing Balm"), ("Product Type", "Face cleansing balm"),
      ("Weight", "40g / 1.4 oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types"),
      ("Formula", "Vegan, cruelty-free; without alcohol, parabens, phthalates, silicones, sulphates"), ("Best For", "Evening cleansing and makeup removal, all year round")],
     [("Gentle first cleanse", "a balm texture that feels cushioning on the skin."),
      ("Clean formula", "made without alcohol, parabens, phthalates, silicones or sulphates."),
      ("Vegan and cruelty-free", "no animal-derived ingredients."),
      ("Handy size", "a compact 40g pot for home or travel.")],
     [("How is a cleansing balm different from a face wash?", "A balm is massaged onto dry skin to melt away makeup and grime before rinsing, so it feels more cushioning than a foaming wash."),
      ("Is it vegan?", "Yes. It is listed as vegan friendly and cruelty-free, with no animal-derived ingredients."),
      ("Can I use it to remove makeup?", "Yes. Cleansing balms are designed to loosen makeup as the first step of cleansing; rinse thoroughly and keep it away from the eyes.")],
     "needs-review",
     "Name + 40g + vegan friendly, cruelty free, without alcohol/parabens/phthalates/silicone/sulphates = Cosmetify (no description, INCI or EAN). Supplier sheet + Stockfile name/size. "
     "NEEDS REVIEW: only one thin source – no INCI, official description or how-to found (Superdrug search blocked); description and how to use are general cleansing-balm wording. Check the pack.")

# ---------------------------------------------------------------- 3 Sunkissed Vitamin C Energising Face Mist 100ml
item("Skincare", "5055193550158", "Sunkissed Vitamin C Energising Face Mist 100ml", SK, "Unisex", "12.99", 5,
     "Face Mist", "100", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Spray"]},
     [SK, "Unisex", "Skincare", "Face Mist", "Vitamin C", "Aloe Vera", "Refreshing", "Vegan"],
     ("Sunkissed Vitamin C Energising Face Mist 100ml – Refreshing Face Spray",
      "Shop Sunkissed Vitamin C Energising Face Mist 100ml, a vegan facial spritz with vitamin C and aloe that leaves skin feeling hydrated and revitalised."),
     "A zesty, refreshing facial spritz with vitamin C and aloe that wakes up tired skin in a single mist.",
     "Sunkissed Vitamin C Energising Face Mist 100ml is a unisex facial spray for an instant pick-me-up whenever skin feels dull or tight. "
     "One spritz delivers a fine veil of moisture, as glycerin and aloe barbadensis leaf extract leave the skin feeling hydrated and revitalised. "
     "Ascorbic acid, the pure form of vitamin C, gives the mist its energising character, with vitamin E (tocopheryl acetate) also in the formula. "
     "Made with over 95% naturally derived ingredients and suitable for vegans, it can be used before moisturiser or misted over makeup throughout the day.",
     [keys(("Ascorbic acid (vitamin C)", "the star of the energising formula."),
           ("Aloe barbadensis leaf extract", "a soothing, hydrating plant extract."),
           ("Glycerin", "helps skin feel hydrated."),
           ("Tocopheryl acetate (vitamin E)", "a skin-conditioning antioxidant.")),
      how("Close your eyes and mist directly onto the face.",
          "Let it absorb, then follow with moisturiser – or spritz before or after makeup.",
          "Reapply throughout the day whenever skin needs a refresh. Avoid contact with the eyes.")],
     [("Brand", SK), ("Product Name", "Vitamin C Energising Face Mist"), ("Product Type", "Refreshing facial mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dull, tired or dehydrated-feeling skin"),
      ("Formula", "Over 95% naturally derived ingredients; suitable for vegans; contains fragrance"), ("Best For", "On-the-go refreshing, especially in summer and centrally heated rooms")],
     [("Instant refresh", "a quick spritz for skin that feels tired or tight."),
      ("Vitamin C boost", "ascorbic acid and aloe in a light, energising mist."),
      ("Over makeup too", "use it before moisturiser or before and after makeup."),
      ("Vegan formula", "over 95% naturally derived ingredients.")],
     [("Can I spray it over makeup?", "Yes. Close your eyes and mist it before or after makeup for a refreshing burst of hydration."),
      ("How often can I use it?", "As often as you like during the day – it is designed to be spritzed whenever skin needs a pick-me-up."),
      ("Is it suitable for sensitive skin?", "It contains fragrance and citrus peel oil, so patch test first and stop using it if irritation occurs.")],
     "done",
     "EAN 5055193550158 + 100ml + hydrated and revitalised, >95% naturally derived, suitable for vegans, full INCI (ascorbic acid, aloe, glycerin, tocopheryl acetate, parfum, citrus aurantium peel oil…), how to use + eye warning = Superdrug (no longer online). "
     "Same name/100ml + same INCI, >95% natural incl. ascorbic acid and aloe, suitable for vegans, before moisturiser / before and after makeup = McGrocer. Vegan/PETA = Druni. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Revox B77 Plex Step 6 Bond Smoothing Crème 260ml
item("Haircare", "5060565104945", "Revox B77 Plex Step 6 Bond Smoothing Crème 260ml", RX, "Unisex", "18.99", 5,
     "Hair Cream", "260", "ml", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [RX, "Unisex", "Haircare", "Hair Cream", "Leave-In", "B77 Plex", "Bond Repair", "Anti-Frizz", "Damaged Hair"],
     ("Revox B77 Plex Step 6 Bond Smoothing Crème 260ml – Leave-In Hair Cream",
      "Shop Revox B77 Plex Step 6 Bond Smoothing Crème 260ml, a leave-in cream with keratin and shea butter that repairs, smooths frizz and adds shine."),
     "A concentrated leave-in cream with keratin, collagen and shea butter that smooths frizz and leaves damaged hair sleek and shiny.",
     "Revox B77 Plex Step 6 Bond Smoothing Crème 260ml is a unisex leave-in treatment and the sixth step of the B77 Plex hair rebuilding system. "
     "Smoothed through the lengths of clean hair, its creamy formula helps repair damage while protecting hair from harmful external factors, with hydrolysed keratin and collagen amino acids supporting stronger-feeling strands. "
     "Castor oil, shea butter and a coconut-derived emollient tame frizz and boost sleekness and shine, and on air-dried curls it adds definition and bounce. "
     "Colour-safe and suitable for all hair types, it can be styled straight away or left on overnight.",
     [keys(("Hydrolysed keratin", "a protein that helps strengthen damaged hair."),
           ("Collagen amino acids", "help condition and support the hair fibre."),
           ("Shea butter and castor oil", "nourish and smooth for a sleek, frizz-free finish."),
           ("Coco-caprylate/caprate", "a coconut-derived emollient that softens the lengths.")),
      how("Use on clean hair, damp or dry.",
          "Apply a small amount along the lengths, avoiding the roots, and comb through.",
          "Style as usual or leave it to work overnight. Follow with Step 7 Bond Repairing Oil if you like.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 6 Bond Smoothing Crème"), ("Product Type", "Leave-in smoothing cream"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially damaged, colour-treated and heat-styled hair and dry ends"),
      ("Part Of", "B77 Plex Hair Rebuilding System, step 6"), ("Best For", "Daily styling on damp or dry hair, and overnight treatment")],
     [("Smooth, shiny finish", "tames frizz and boosts sleekness without rinsing."),
      ("Repair as you style", "keratin and collagen amino acids help care for damaged lengths."),
      ("Curl friendly", "adds definition and bounce to air-dried curls."),
      ("Colour-safe", "suitable for all hair types, including colour-treated hair.")],
     [("Do I rinse it out?", "No. It is a leave-in cream: apply it to the lengths of clean, damp or dry hair and style as usual, or leave it on overnight."),
      ("Can I use it on curly hair?", "Yes. Used on air-dried curls it helps define and condition them, adding bounce."),
      ("Do I need the other B77 Plex steps?", "No, it works on its own, but it is step 6 of the system and pairs well with the Step 5 conditioner and Step 7 Bond Repairing Oil.")],
     "done",
     "GTIN 5060565104945 + 260ml + leave-in styling formula, sleekness/shine, repairs and prevents damage, frizz, curl definition, all hair types incl. colour-treated, how to use = Care to Beauty. "
     "Brand site: concentrated leave-in cream, repairs and protects from external factors, curls, colour-safe all hair types, key ingredients keratin/collagen/coconut oil/castor oil/shea, full INCI, how to use + overnight, follow with Bond Repairing Oil. "
     "Notino matches INCI. INCI has alcohol denat. + cetearyl alcohol – no alcohol-free claim. Faster drying, cruelty-free, gluten-free, pregnancy-safe = brand only – not made. Title uses 'Crème' as the brand writes it.")

# ---------------------------------------------------------------- 5 Lancaster Le Parfum Solaire Body Lotion 150ml (needs-review)
item("Bath & Body", "3614220783673", "Lancaster Le Parfum Solaire Hydrating Sunny Body Lotion 150ml", "Lancaster", "Women", "20.99", 5,
     "Body Lotion", "150", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     ["Lancaster", "Women", "Bath & Body", "Body Lotion", "Le Parfum Solaire", "Perfumed Body Lotion", "Hydrating"],
     ("Lancaster Le Parfum Solaire Body Lotion 150ml – Women's Scented Lotion",
      "Shop Lancaster Le Parfum Solaire Hydrating Sunny Body Lotion 150ml for women, a light perfumed lotion with a sunny floral scent and lasting hydration."),
     "A lightweight, sunny perfumed body lotion that wraps the skin in hydration and a fresh, floral, musky glow.",
     "Lancaster Le Parfum Solaire Hydrating Sunny Body Lotion 150ml is a women's perfumed body lotion from Lancaster's Le Parfum Solaire line, made to carry a holiday feeling into every day. "
     "Its lightweight texture absorbs quickly, giving the skin long-lasting hydration and leaving it soft with a subtle, radiant finish. "
     "The scent is fresh and floral with a soft musky warmth, evoking sun-drenched beaches and warm summer skin. "
     "It is a moisturising, scented body lotion rather than a sun cream, so it is the perfect after-shower ritual or a way to layer the sunny scent.",
     [("Scent", kd([("Character", "Fresh, floral and softly musky, with a sunny, beach-holiday feel"),
                    ("Line", "Le Parfum Solaire by Lancaster")])),
      how("Smooth over clean, dry skin after a bath or shower.",
          "Massage gently until absorbed, focusing on drier areas.",
          "Use daily. No SPF is stated for this lotion, so use your usual sun protection in the sun.")],
     [("Brand", "Lancaster"), ("Product Name", "Le Parfum Solaire Hydrating Sunny Body Lotion"), ("Product Type", "Perfumed hydrating body lotion"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral · Fresh · Musky"),
      ("Skin Type", "All skin types, especially dry-feeling skin"), ("Best For", "After-shower moisturising, spring and summer, holidays")],
     [("Holiday mood", "a sunny scent that recalls warm beach days."),
      ("Light and quick-absorbing", "hydrates without a heavy feel."),
      ("Soft, radiant skin", "leaves a subtle glow after every use."),
      ("Lovely gift", "an elegant Lancaster treat for anyone who loves summer scents.")],
     [("Does it contain SPF?", "No sun protection is claimed for this lotion. It is a scented moisturiser, so use a dedicated sun cream when you are in the sun."),
      ("What does Le Parfum Solaire smell like?", "Fresh and floral with a soft, musky warmth – a sunny scent that evokes the beach and warm summer skin."),
      ("Is it greasy?", "No. It has a lightweight formula that absorbs quickly.")],
     "needs-review",
     "EAN 3614220783673 + 150ml = Superdrug (no description). Lightweight, absorbs quickly, long-lasting hydration, subtle radiant glow, sun-drenched beaches, citrus/fruity/floral/fresh, made in Monaco/France = Cosmetify. "
     "Le Parfum Solaire notes (aldehydes, petitgrain, lily of the valley, ylang / cinnamon, rose, jasmine, hyacinth / white musk, vanilla, violet, cabreuva), 'flowery-musky', 150ml lotion in line = Fragrantica. "
     "NEEDS REVIEW: notes single-source – described generally; no INCI or how-to found; SPF not stated anywhere – lotion described as no SPF claimed. Supplier gender Women kept.")

# ---------------------------------------------------------------- body mists (Bath & Body)
def mist(bc, title, vendor, gender, price, qty, size, tags, seo, hook, opening, pyr, howto, specs, love, faqs, of, fr, status, note):
    item("Bath & Body", bc, title, vendor, gender, price, qty, "Body Mist", size, "ml", "body-mist", GPC["fragrance"],
         {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr},
         tags, seo, hook, opening, [notes(*pyr), how(*howto)], specs, love, faqs, status, note)

LMH = ("Spray generously over the skin, through the hair or lightly on clothing.",
       "Reapply during the day whenever you want a refresh.",
       "Avoid the eyes and irritated skin. Flammable until dry.")

# 6 Lancôme Ô Oui Juicy Hair & Body Mist 100ml
mist("3614274708448", "Lancôme Ô Oui Juicy Hair & Body Mist 100ml", "Lancôme", "Women", "34.49", 3, "100",
     ["Lancôme", "Women", "Bath & Body", "Body Mist", "Hair Mist", "Ô de Lancôme", "Floral Fruity", "Lychee"],
     ("Lancôme Ô Oui Juicy Hair & Body Mist 100ml – Women's Floral Fruity",
      "Shop Lancôme Ô Oui Juicy Hair & Body Mist 100ml for women, a joyful floral fruity mist with lychee, raspberry, rose and vanilla. Free UK delivery over £40."),
     "A joyful, mouth-watering floral fruity mist of juicy lychee and sparkling raspberry on a soft rose and vanilla trail.",
     "Lancôme Ô Oui Juicy Hair & Body Mist 100ml is a women's hair and body perfume mist from the Ô de Lancôme family, made for a light, euphoric burst of scent at any moment. "
     "It opens with juicy lychee and sparkling raspberry for a sweet, sun-drenched sparkle, before a luminous rose heart blooms through. "
     "As it settles, a delicate vanilla base softens the fruit into a gentle, comforting trail. "
     "Light enough to spray all over – on skin, through the hair or on clothes – it is the 'juicy' way to top up your mood through the day.",
     [("Top", "Lychee, Raspberry"), ("Heart", "Rose"), ("Base", "Vanilla")], LMH,
     [("Brand", "Lancôme"), ("Product Name", "Ô Oui Juicy Hair & Body Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity"),
      ("Best For", "Daytime, holidays and on-the-go refreshing, spring and summer")],
     [("Instant mood boost", "a bright, juicy scent designed to feel joyful."),
      ("Hair and body in one", "spritz it on skin, through the hair or on clothes."),
      ("Light and wearable", "a fresher, more casual take than an eau de parfum."),
      ("Bag-friendly", "a 100ml mist that is easy to carry for top-ups.")],
     [("What does Ô Oui Juicy smell like?", "Like a bowl of fresh summer fruit with flowers: sweet lychee and raspberry first, a radiant rose in the middle and a soft vanilla finish."),
      ("Can I spray it on my hair?", "Yes. It is made as a hair and body mist, so you can spray it through the hair as well as on skin and clothing."),
      ("Is it as long-lasting as a perfume?", "A mist is lighter than an eau de parfum, so it is designed to be sprayed generously and reapplied through the day.")],
     ["Floral", "Fruity"], ["Fruity", "Rose", "Vanilla"], "done",
     "Notes lychee, raspberry / rose / vanilla (+ white musk), floral fruity, spray generously over hair and body = Lookfantastic. Lychee, raspberry, rose, vanilla, joyful summer scent, skin/hair/clothes, alcohol first ingredient = Escentual. "
     "Sparkling lychee, rose, vanilla base, euphoric, skin/hair/clothes = Lancôme USA (3.3 fl oz). Eye/irritated skin warning, flammable, no sun protection = Parfumdreams. "
     "White musk single-source – not listed. EAN not printed anywhere; 3614274708448 appears in Lancôme's own image file names. Supplier gender Women kept.")

# 7 Lattafa Fakhar Perfumed Body Mist 250ml
mist("6290362348818", "Lattafa Fakhar Perfumed Body Mist 250ml", LT, "Women", "18.99", 5, "250",
     [LT, "Women", "Bath & Body", "Body Mist", "Fakhar", "Floral Fruity", "Perfume Mist"],
     ("Lattafa Fakhar Perfumed Body Mist 250ml – Women's Floral Fruity Mist",
      "Shop Lattafa Fakhar Perfumed Body Mist 250ml for women, a floral fruity mist of lily, pomegranate, tuberose and jasmine on vanilla and white musk."),
     "An elegant floral fruity mist where lily and pomegranate open onto tuberose and jasmine, settling on soft vanilla and white musk.",
     "Lattafa Fakhar Perfumed Body Mist 250ml is a women's all-over perfume mist in Fakhar – 'pride' in Arabic – the feminine scent from Lattafa's Fakhar line. "
     "It opens with a fresh, fruity lift of pomegranate alongside luminous lily, then blossoms into a rich white-floral heart of tuberose and jasmine. "
     "The drydown turns soft and warm as vanilla and white musk wrap the flowers in a smooth, skin-like finish. "
     "Light and generous, the 250ml bottle is made for spritzing from head to toe whenever you want a floral lift.",
     [("Top", "Lily, Pomegranate"), ("Heart", "Tuberose, Jasmine"), ("Base", "Vanilla, White Musk")],
     ("Spray over the body from a short distance, focusing on the neck, arms and chest.",
      "Reapply throughout the day as often as you like.",
      "Avoid the eyes and irritated skin."),
     [("Brand", LT), ("Product Name", "Fakhar Perfumed Body Mist"), ("Product Type", "Perfumed body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"),
      ("Best For", "Everyday wear and after-shower refreshing, spring and summer")],
     [("Feminine and elegant", "a polished white-floral scent for every day."),
      ("Soft, warm finish", "vanilla and white musk keep the flowers smooth rather than sharp."),
      ("Generous 250ml", "a big bottle for spritzing freely."),
      ("Easy to gift", "a lovely, affordable present for fans of floral scents.")],
     [("What does Fakhar for women smell like?", "Fresh and feminine: juicy pomegranate and lily first, then creamy tuberose and jasmine, drying down to soft vanilla and white musk."),
      ("Is this the women's or men's Fakhar?", "This is the women's Fakhar, a floral fruity scent. The men's Fakhar is a different, separate fragrance."),
      ("How is a body mist different from the eau de parfum?", "A body mist is lighter than an eau de parfum, so it can be sprayed more generously and topped up through the day.")],
     ["Floral", "Fruity", "Musky"], ["Floral", "Fruity", "Jasmine", "Vanilla"], "done",
     "EAN 6290362348818 + Body Mist 250ml + women's floral-fruity body mist + notes bergamot, lily, pomegranate / rose, jasmine, honeysuckle, tuberose, peony, gardenia / vanilla, sandalwood, ambroxan, white musk = Anabis. "
     "250ml + women's, fruity-floral, lily and pomegranate / tuberose and jasmine / vanilla and white musk = Cosmetify. Only notes both agree on shown. Arabic Parfums: female, floral rose. 'Fakhar' = pride (Anabis 'Pride of Lattafa'). Supplier gender Women kept.")

# 8 Lattafa Mayar Cherry Intense Perfumed Body Mist 250ml
mist("6290362348788", "Lattafa Mayar Cherry Intense Perfumed Body Mist 250ml", LT, "Women", "18.99", 5, "250",
     [LT, "Women", "Bath & Body", "Body Mist", "Mayar", "Cherry", "Fruity Gourmand", "Perfume Mist"],
     ("Lattafa Mayar Cherry Intense Body Mist 250ml – Women's Fruity Gourmand",
      "Shop Lattafa Mayar Cherry Intense Perfumed Body Mist 250ml for women, a fruity gourmand mist with strawberry, cherry jam and cacao on warm vanilla."),
     "A playful fruity gourmand mist of strawberry and cherry jam, deepened with cacao and warmed by vanilla and amber.",
     "Lattafa Mayar Cherry Intense Perfumed Body Mist 250ml is a women's all-over perfume mist in the cherry-rich version of Lattafa's Mayar. "
     "It opens bright and sweet with strawberry lifted by a touch of bergamot, then the 'cherry intense' promise arrives in a sticky, jammy heart of cherry jam blended with dark cacao. "
     "As it dries down, vanilla, patchouli and amber add a warm, slightly oriental depth that keeps the sweetness grown-up. "
     "In a generous 250ml bottle, it is made for spritzing freely whenever you want a burst of dessert-like fruit.",
     [("Top", "Strawberry, Bergamot"), ("Heart", "Cherry Jam, Cacao"), ("Base", "Vanilla, Patchouli, Amber")],
     ("Spray over the body from a short distance, focusing on the neck, arms and chest.",
      "Reapply throughout the day for a fresh burst of scent.",
      "Avoid the eyes and irritated skin."),
     [("Brand", LT), ("Product Name", "Mayar Cherry Intense Perfumed Body Mist"), ("Product Type", "Perfumed body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Gourmand · Oriental"),
      ("Best For", "Casual days, evenings out and cosy autumn and winter wear")],
     [("Cherry lovers' treat", "jammy cherry is the star of this sweet, playful scent."),
      ("Sweet but warm", "cacao, vanilla and amber give the fruit depth."),
      ("Generous 250ml", "plenty for head-to-toe spritzing."),
      ("Fun to gift", "an easy present for anyone who loves gourmand scents.")],
     [("What does Mayar Cherry Intense smell like?", "Like a cherry dessert: juicy strawberry first, then cherry jam and cacao, finishing on warm vanilla, patchouli and amber."),
      ("How is it different from the original Mayar?", "Cherry Intense is the fruitier, more gourmand version, built around cherry jam and cacao."),
      ("Is it a good gift?", "Yes. Its sweet, playful character and big 250ml bottle make it a popular present for fans of fruity gourmand scents.")],
     ["Fruity", "Gourmand", "Oriental"], ["Fruity", "Vanilla"], "done",
     "UPC 6290362348788 + Mayar Cherry Intense Perfume Mist Women 250ml + notes strawberry, bergamot / cherry jam, cacao / vanilla, patchouli, amber = Lattafa USA. "
     "Same notes + fruity-gourmand-oriental + for women = Arabic Parfums. EAN + 250ml women's body mist = Anabis (lists different notes: cherry, saffron / raspberry, patchouli, white flowers / amber, musk, vanilla – base agrees). "
     "Supplier calls it 'Mayar Cherry'; title uses brand name 'Mayar Cherry Intense'. Supplier gender Women kept.")

# 9 Lattafa Sehr Perfumed Body Mist 250ml
mist("6290362348856", "Lattafa Sehr Perfumed Body Mist 250ml", LT, "Unisex", "18.99", 5, "250",
     [LT, "Unisex", "Bath & Body", "Body Mist", "Sehr", "Oriental", "Perfume Mist"],
     ("Lattafa Sehr Perfumed Body Mist 250ml – Unisex Woody Oriental Mist",
      "Shop Lattafa Sehr Perfumed Body Mist 250ml, a unisex oriental mist with bitter almond, cinnamon, jasmine and a creamy vanilla, tonka and amber base."),
     "A warm, spicy oriental mist where bitter almond and cinnamon melt into jasmine and a creamy vanilla, tonka and amber base.",
     "Lattafa Sehr Perfumed Body Mist 250ml is a unisex all-over perfume mist that brings the rich oriental character of Lattafa's Sehr into a lighter, sprayable form. "
     "It opens with bitter almond and warm cinnamon for a spicy, slightly sweet start, before a heart of woody akigalawood, pomarose and jasmine adds depth and a soft floral glow. "
     "The drydown is creamy and enveloping, as vanilla absolute, tonka bean and amber leave a smooth, comforting trail. "
     "The 250ml bottle makes it easy to spritz generously from head to toe.",
     [("Top", "Bitter Almond, Cinnamon"), ("Heart", "Akigalawood, Pomarose, Jasmine"), ("Base", "Vanilla Absolute, Tonka Bean, Amber")],
     ("Spray over the body from a short distance, focusing on the neck, arms and chest.",
      "Reapply throughout the day as you like.",
      "Avoid the eyes and irritated skin."),
     [("Brand", LT), ("Product Name", "Sehr Perfumed Body Mist"), ("Product Type", "Perfumed body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Oriental · Spicy · Woody"),
      ("Best For", "Evenings and cooler days, autumn and winter")],
     [("Cosy and rich", "almond, cinnamon and vanilla feel warm and comforting."),
      ("Made to share", "a unisex scent that suits anyone who loves sweet spice."),
      ("Light way to wear Sehr", "a sprayable mist for generous, everyday use."),
      ("Great value", "a big 250ml bottle at an affordable price.")],
     [("What does Sehr smell like?", "Warm and spicy-sweet: bitter almond and cinnamon first, then jasmine with woody notes, finishing on creamy vanilla, tonka and amber."),
      ("Can men wear it?", "Yes. Sehr is a unisex scent, and its spicy, ambery warmth suits men and women alike."),
      ("When is the best time to wear it?", "Its rich oriental character shines on cooler days and evenings, especially in autumn and winter.")],
     ["Oriental", "Spicy", "Woody"], ["Spicy", "Vanilla", "Jasmine"], "done",
     "UPC 6290362348856 + Sehr Perfume Mist 250ml + notes bitter almond, cinnamon / akigalawood, pomarose, jasmine / vanilla absolute, tonka bean, amber + 'rich oriental accords' = Lattafa USA. "
     "Same three-tier notes = Scent Advice. 250ml unisex, woody/oriental/spicy/sweet, bitter almond and cinnamon then jasmine, vanilla/tonka/amber = Cosmetify. Lattafa.com: 250ml, unisex (no notes). Supplier gender Unisex kept.")

# 10 Lattafa Yara Tous Perfumed Body Mist 250ml
mist("6290362348764", "Lattafa Yara Tous Perfumed Body Mist 250ml", LT, "Women", "18.99", 5, "250",
     [LT, "Women", "Bath & Body", "Body Mist", "Yara Tous", "Tropical", "Fruity Gourmand", "Perfume Mist"],
     ("Lattafa Yara Tous Perfumed Body Mist 250ml – Women's Tropical Mist",
      "Shop Lattafa Yara Tous Perfumed Body Mist 250ml for women, a tropical fruity mist of mango, coconut and passion fruit on creamy vanilla and musk."),
     "A sunny, tropical mist of mango, coconut and passion fruit softened by orange blossom and a creamy vanilla-musk finish.",
     "Lattafa Yara Tous Perfumed Body Mist 250ml is a women's all-over perfume mist in Yara Tous, the orange, tropical member of Lattafa's Yara family. "
     "It bursts open with juicy mango, creamy coconut and tangy passion fruit, like a holiday cocktail on the skin. "
     "A floral heart of jasmine, orange blossom and powdery heliotrope keeps it soft and pretty, before vanilla and musk melt everything into a creamy, comforting trail. "
     "Light and refreshing in a 250ml bottle, it is made for generous spritzing on warm days.",
     [("Top", "Mango, Coconut, Passion Fruit"), ("Heart", "Jasmine, Orange Blossom, Heliotrope"), ("Base", "Vanilla, Musk")],
     ("Spray over the body from a short distance, focusing on the neck, arms and chest.",
      "Reapply throughout the day for a tropical refresh.",
      "Avoid the eyes and irritated skin."),
     [("Brand", LT), ("Product Name", "Yara Tous Perfumed Body Mist"), ("Product Type", "Perfumed body mist"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Gourmand · Floral"),
      ("Best For", "Everyday wear, holidays and warm days, spring and summer")],
     [("Holiday in a spray", "mango, coconut and passion fruit for an instant tropical mood."),
      ("Creamy, not sharp", "vanilla and musk give the fruit a smooth, soft finish."),
      ("Light and refreshing", "a mist made for spritzing freely on warm days."),
      ("Big 250ml bottle", "great value for everyday use.")],
     [("What does Yara Tous smell like?", "Like a tropical getaway: juicy mango, coconut and passion fruit, softened by jasmine and orange blossom and finished with creamy vanilla and musk."),
      ("How is Yara Tous different from the original Yara?", "Yara Tous is the orange, tropical version of Yara, built around mango, coconut and passion fruit."),
      ("When should I wear it?", "It is at its best on warm spring and summer days and holidays, when a light, fruity scent feels just right.")],
     ["Fruity", "Gourmand", "Floral"], ["Fruity", "Vanilla", "Jasmine"], "done",
     "Yara Tous Perfume Mist 250ml, women, notes mango, coconut, passion fruit / heliotrope, jasmine, orange blossom / vanilla, musk, cashmere, tropical fruity-gourmand-floral, spring/summer, 'the orange Yara' = Orient Fragance. "
     "Same name/250ml, female, mango, coconut, passion fruit / jasmine, orange blossom, heliotrope / vanilla, musk, cashmeran = Arabic Parfums. Cashmere vs cashmeran disagree – left out. "
     "EAN 6290362348764 not shown on any page (Anabis failed) – please check the box. Supplier gender Women kept.")

write_outputs()
