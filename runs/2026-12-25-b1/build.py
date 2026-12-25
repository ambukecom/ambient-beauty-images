import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SH, HP, BP = "Shiseido", "Hair Proud", "Body Proud"
FACE = ("face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})

# ---------------------------------------------------------------- 1 Benefiance Brightening Gel Cream 50ml
item("Skincare", "0729238222588", "Shiseido Benefiance Brightening Gel Cream 50ml", SH, "Unisex", "47.99", 5,
     "Gel Cream", "50", "ml", *FACE[:2], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [SH, "Unisex", "Skincare", "Moisturiser", "Benefiance", "Brightening", "Gel Cream", "Dark Spots"],
     ("Shiseido Benefiance Brightening Gel Cream 50ml – Gel Moisturiser",
      "Shop Shiseido Benefiance Brightening Gel Cream 50ml, a dewy gel moisturiser with vitamin C ethyl and 4MSK for a brighter, more even-looking tone."),
     "A light, dewy gel cream that hydrates while it works on dullness and dark spots for a brighter, more even-looking complexion.",
     "Shiseido Benefiance Brightening Gel Cream 50ml is a unisex brightening moisturiser for all skin types. "
     "Its soft gel texture melts onto the skin without heaviness, giving a fresh, dewy finish that suits both morning and evening routines. "
     "Shiseido pairs its ReNeuraRED Technology with two brightening actives, 4MSK and vitamin C ethyl, to target dullness and the look of dark spots, "
     "while botanical extracts help keep skin hydrated so fine lines caused by dryness look less noticeable.",
     [keys(("ReNeuraRED Technology", "Shiseido's technology designed to help skin respond to its own care."),
           ("4MSK", "a brightening ingredient that targets the look of dark spots."),
           ("Vitamin C ethyl (2-O-ethyl ascorbic acid)", "a stable form of vitamin C for a brighter-looking tone."),
           ("Rehmannia root and hawthorn extracts", "botanical extracts in the hydrating base.")),
      how("Use morning and evening as the final step of your skincare routine.",
          "Take two pearl-sized drops with the spatula and dot onto the cheeks, forehead and nose.",
          "Smooth outwards from the centre of the face until absorbed.")],
     [("Brand", SH), ("Product Name", "Benefiance Brightening Gel Cream"), ("Product Type", "Brightening gel cream moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Texture", "Light, dewy gel cream"), ("Best For", "Dullness, uneven tone and dark spots, morning and evening")],
     [("Brightness you can see", "vitamin C ethyl and 4MSK work together on dullness and the look of dark spots."),
      ("Hydration without weight", "the gel cream sinks in quickly and leaves a fresh, dewy finish."),
      ("Fits any routine", "use it morning and night as the last step, under make-up or on its own."),
      ("A refined gift", "a premium Benefiance jar that makes a thoughtful skincare present.")],
     [("Is this the same as Shiseido White Lucent Brightening Gel Cream?", "No. This is the Benefiance Brightening Gel Cream, a separate product with ReNeuraRED Technology, 4MSK and vitamin C ethyl."),
      ("Can I wear it under make-up?", "Yes. The light gel texture absorbs quickly, so it sits well under make-up as the final step of your morning routine."),
      ("Is it fragrance-free?", "No. It contains fragrance, so if your skin is sensitive to perfume, patch test before first use.")],
     "done",
     "EAN 0729238222588 = Shiseido Canada (item no. 0729238222588, 50ml); same product on Shiseido HK + Mecca AU (Mecca: no longer available). "
     "Actives ReNeuraRED + 4MSK + vitamin C ethyl = CA + HK; rehmannia/hawthorn = CA + Mecca. Not the UK White Lucent gel cream (EAN 729238149328). "
     "Not found on UK sites – may be a non-UK/discontinued line. Test percentages left out. Contains fragrance.")

# ---------------------------------------------------------------- 2 Benefiance Wrinkle Smoothing Cream 30ml
item("Skincare", "0729238190436", "Shiseido Benefiance Wrinkle Smoothing Cream 30ml", SH, "Unisex", "47.99", 5,
     "Face Cream", "30", "ml", *FACE,
     [SH, "Unisex", "Skincare", "Moisturiser", "Benefiance", "Anti-Wrinkle", "Face Cream", "Anti-Ageing"],
     ("Shiseido Benefiance Wrinkle Smoothing Cream 30ml – Anti-Ageing",
      "Shop Shiseido Benefiance Wrinkle Smoothing Cream 30ml, a rich anti-wrinkle moisturiser with KOMBU-BOUNCE Complex. Free UK delivery over £40."),
     "A rich, silky anti-wrinkle cream that smooths, plumps and deeply moisturises for skin that looks firmer and more resilient.",
     "Shiseido Benefiance Wrinkle Smoothing Cream 30ml is a unisex anti-wrinkle moisturiser for all skin types, designed to target wrinkles, dryness and loss of resilience. "
     "The rich, silky texture spreads easily and leaves skin feeling soft and cushioned. "
     "At its heart is ReNeura Technology+ with KOMBU-BOUNCE Complex, a blend of three types of algae, supported by niacinamide and caffeine, "
     "to help visibly smooth lines and give skin a plumper, more supple look.",
     [keys(("ReNeura Technology+", "Shiseido's technology to help skin respond to the care it receives."),
           ("KOMBU-BOUNCE Complex", "three types of algae that target the look of lines and wrinkles."),
           ("Niacinamide", "helps skin look smoother and more even."),
           ("Caffeine", "a revitalising ingredient in the formula.")),
      how("After cleansing and toning, take a small amount with the spatula.",
          "Apply to the cheeks, forehead, nose and chin.",
          "Smooth outwards from the centre of the face, starting with the larger areas.")],
     [("Brand", SH), ("Product Name", "Benefiance Wrinkle Smoothing Cream"), ("Product Type", "Anti-wrinkle moisturising cream"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Texture", "Rich, silky cream"), ("Best For", "Wrinkles, dryness and loss of firmness")],
     [("Visibly smoother skin", "algae-powered KOMBU-BOUNCE Complex targets the look of lines and wrinkles."),
      ("Deep, comforting moisture", "the rich, silky cream leaves skin soft and cushioned."),
      ("Dermatologist tested", "suitable for all skin types."),
      ("Try-me size", "the 30ml jar is an easy way to start with Benefiance or to give as a gift.")],
     [("Is it suitable for mature skin?", "Yes. It is designed for skin concerned with wrinkles, dryness and loss of resilience, and is suitable for all skin types."),
      ("Is it too rich for daytime?", "It is a rich, silky cream, but it absorbs well when smoothed outwards from the centre of the face, so it can be used after cleansing and toning in the morning."),
      ("Does it contain fragrance?", "Yes, it has a light floral green scent. If you are sensitive to fragrance, patch test before first use.")],
     "done",
     "EAN 0729238190436 = Shiseido UK page URL (729238190436; 30/50/75ml). 30ml = Boots + Lookfantastic. ReNeura Technology+, KOMBU-BOUNCE (3 algae), niacinamide, caffeine = brand + Boots/LF. "
     "Brand test percentages contradict each other – left out. Morning (brand) vs morning and night (LF) – frequency not stated. Dermatologist tested = Boots + LF. Contains fragrance.")

# ---------------------------------------------------------------- 3 Essential Energy Hydrating Cream 30ml
item("Skincare", "0729238190429", "Shiseido Essential Energy Hydrating Cream 30ml", SH, "Unisex", "38.49", 5,
     "Face Cream", "30", "ml", *FACE,
     [SH, "Unisex", "Skincare", "Moisturiser", "Essential Energy", "Hydrating", "Hyaluronic Acid", "Face Cream"],
     ("Shiseido Essential Energy Hydrating Cream 30ml – Moisturiser",
      "Shop Shiseido Essential Energy Hydrating Cream 30ml, an airy day and night moisturiser with Hyaluronic Acid RED for soft, supple skin. Free UK delivery."),
     "An airy, fast-absorbing moisturiser with Hyaluronic Acid RED that floods skin with hydration and leaves it soft, supple and fresh.",
     "Shiseido Essential Energy Hydrating Cream 30ml is a unisex lightweight moisturiser for day and night, suitable for all skin types including normal, dry and combination. "
     "The airy texture absorbs quickly without stickiness and layers smoothly under make-up. "
     "It combines Hyaluronic Acid RED with Ginseng RED, vitamin C derivative 2-O-ethyl ascorbic acid and citrus unshiu peel extract "
     "to keep skin hydrated and help it look smoother, more supple and healthy.",
     [keys(("Hyaluronic Acid RED", "two forms of hyaluronic acid for lasting hydration."),
           ("Ginseng RED (Panax ginseng root extract)", "part of the energising complex."),
           ("2-O-ethyl ascorbic acid", "a vitamin C derivative."),
           ("Citrus unshiu peel extract", "a botanical extract in the formula.")),
      how("Use morning and evening after cleanser and serum.",
          "Dot a small amount onto the cheeks, forehead, nose and chin.",
          "Smooth outwards from the centre of the face, extending to the neck.")],
     [("Brand", SH), ("Product Name", "Essential Energy Hydrating Cream"), ("Product Type", "Lightweight hydrating moisturiser"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including normal, dry and combination"),
      ("Texture", "Airy, quick-absorbing cream"), ("Best For", "Everyday hydration, morning and evening")],
     [("Instant comfort", "Hyaluronic Acid RED delivers a wave of hydration that keeps skin soft and supple."),
      ("Weightless feel", "absorbs quickly without stickiness, so it works under make-up."),
      ("Day and night", "one cream for both ends of your routine."),
      ("Dermatologist tested", "suitable for all skin types.")],
     [("Is it suitable for combination skin?", "Yes. It is suitable for all skin types, and its airy, non-sticky texture makes it comfortable on combination skin."),
      ("What is Hyaluronic Acid RED?", "It is Shiseido's pairing of sodium hyaluronate and sodium acetylated hyaluronate, two forms of hyaluronic acid used for hydration."),
      ("Is this the same cream as the Essential Energy Day Cream SPF20?", "No. This is the Hydrating Cream without SPF, for morning and evening use; the Day Cream SPF20 is a separate product.")],
     "done",
     "30ml = Boots IE + Cult Beauty/Lookfantastic + John Lewis. Name/ingredients (HA RED, Ginseng RED, 2-O-ethyl ascorbic acid, citrus unshiu) = Shiseido UK + Boots/Notino. "
     "EAN 0729238190429 NOT found on any page (UK site lists only 50ml 729238182851); runs on from Benefiance 30ml 190436 – check box. Test percentages and refill claim left out. Contains fragrance.")

# ---------------------------------------------------------------- 4 Hair Proud Hair Revival Leave-In 150ml
item("Haircare", "5056183611569", "Hair Proud Hair Revival Leave-In Scalp and Hair Moisturiser 150ml", HP, "Unisex", "13.99", 5,
     "Hair Treatment", "150", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Spray"]},
     [HP, "Unisex", "Haircare", "Leave-In Conditioner", "Scalp Care", "Vegan", "Anti-Frizz", "Hair Revival"],
     ("Hair Proud Hair Revival Leave-In Scalp & Hair Moisturiser 150ml",
      "Shop Hair Proud Hair Revival Leave-In Scalp and Hair Moisturiser 150ml, a light vegan spray with coconut oil and prebiotics. Free UK delivery over £40."),
     "A lightweight leave-in spray that moisturises hair and scalp, tames frizz and adds shine without rinsing.",
     "Hair Proud Hair Revival Leave-In Scalp and Hair Moisturiser 150ml is a unisex leave-in spray for both the hair and the scalp. "
     "Misted onto damp hair after washing, it nourishes the lengths, helps smooth frizz and adds shine, while scalp-soothing prebiotics support a comfortable, balanced scalp. "
     "A moisturising oil complex of coconut, sesame and rapeseed oils is paired with inulin, biotin and lemon balm leaf extract, in a vegan formula free from SLS, SLES, phthalates and parabens.",
     [keys(("Moisturising oil complex", "coconut, sesame seed and rapeseed oils to nourish and soften."),
           ("Inulin", "a prebiotic that helps soothe the scalp."),
           ("Biotin", "a B vitamin included in the formula."),
           ("Lemon balm leaf extract", "a botanical extract for the scalp.")),
      how("After washing and conditioning, spray generously onto damp hair and scalp.",
          "Comb through. Do not rinse.",
          "Style as usual.")],
     [("Brand", HP), ("Product Name", "Hair Revival Leave-In Scalp and Hair Moisturiser"), ("Product Type", "Leave-in scalp and hair spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, frizzy or over-styled hair; all scalps"),
      ("Free From", "SLS, SLES, phthalates and parabens; vegan"), ("Best For", "Daily moisture and frizz control after washing")],
     [("Two jobs in one", "cares for the scalp and the lengths in a single spray."),
      ("No rinsing needed", "spray, comb through and style – it fits into any wash day."),
      ("Smoother, shinier hair", "helps tame frizz and repair the look of over-styling."),
      ("Clean, vegan formula", "free from SLS, SLES, phthalates and parabens.")],
     [("Will it make my hair greasy?", "It is a lightweight spray designed to be left in, so it moisturises without weighing hair down when applied to damp hair after washing."),
      ("Can I use it on my scalp?", "Yes. It is made for the scalp as well as the hair, with prebiotic inulin to help soothe it."),
      ("Is it vegan?", "Yes. The formula is vegan and free from SLS, SLES, phthalates and parabens.")],
     "done",
     "150ml + leave-in spray + actives (oil complex, prebiotics, coconut oil, inulin, biotin, lemon balm) = Beauty Bay + Cosmetify (+ Lyko); INCI Beauty Bay = Skinsort. "
     "Vegan/SLS/SLES/phthalate/paraben-free = Beauty Bay + Cosmetify. EAN not found online. 'Hair growth' claim (Beauty Bay only) left out. Contains parfum. Range appears discontinued at retailers.")

# ---------------------------------------------------------------- 5 Hair Proud Hydrate & Nourish Hair Mask 200ml (needs-review)
item("Haircare", "5056183608422", "Hair Proud Hydrate & Nourish Hair Mask 200ml", HP, "Unisex", "14.99", 5,
     "Hair Mask", "200", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [HP, "Unisex", "Haircare", "Hair Mask", "Hydrate & Nourish", "Dry Hair", "Hydrating"],
     ("Hair Proud Hydrate & Nourish Hair Mask 200ml – Dry Hair Mask",
      "Shop Hair Proud Hydrate & Nourish Hair Mask 200ml, a weekly rinse-out mask that brings moisture and softness back to dry hair. Free UK delivery."),
     "A rinse-out hair mask from the Hydrate & Nourish range, made to bring moisture and softness back to dry, tired lengths.",
     "Hair Proud Hydrate & Nourish Hair Mask 200ml is a unisex rinse-out treatment for hair that feels dry, rough or stressed by heat and styling. "
     "Used once a week after shampooing, it works through the mid-lengths and ends to leave hair feeling softer and more manageable. "
     "It belongs to Hair Proud's Hydrate & Nourish range, alongside the range's leave-in and oil treatments.",
     [how("After shampooing, apply to towel-dried hair from mid-lengths to ends.",
          "Leave for a few minutes.",
          "Rinse thoroughly.")],
     [("Brand", HP), ("Product Name", "Hydrate & Nourish Hair Mask"), ("Product Type", "Rinse-out hair mask"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, tired hair"),
      ("Range", "Hydrate & Nourish"), ("Best For", "A weekly moisture boost")],
     [("A weekly reset", "a quick rinse-out step that brings softness back to dry lengths."),
      ("Focus on the ends", "applied from mid-lengths to tips, where hair is usually driest."),
      ("Part of a routine", "pairs with the Hydrate & Nourish range for a complete hydration regime.")],
     [("How often should I use it?", "Use it once a week, or whenever your hair feels dry, in place of your usual conditioner after shampooing."),
      ("Do I apply it to my roots?", "No. Apply it from the mid-lengths to the ends, where hair tends to be driest, then rinse thoroughly."),
      ("Is it suitable for all genders?", "Yes. It is a unisex mask for anyone whose hair feels dry or rough.")],
     "needs-review",
     "EAN 5056183608422 = Glow Empire (variant barcode); 200ml = Glow Empire + Cosmetify + Perfume Click. Ingredients/INCI not found on any readable source; detailed claims Cosmetify only – "
     "description kept general, no ingredients listed. Brand US range page shows a 'Clean & Strong pre-cleanse mask' instead – may be the same product, not confirmed: check the pack.")

# ---------------------------------------------------------------- 6 Hair Proud Locks Of Love Rescue Oil 100ml
item("Haircare", "5056183611064", "Hair Proud Locks Of Love Scalp & Hair Rescue Oil 100ml", HP, "Unisex", "13.99", 5,
     "Hair Oil", "100", "ml", "hair-oil", GPC["hair-care"], {"product-form": ["Liquid"]},
     [HP, "Unisex", "Haircare", "Hair Oil", "Scalp Care", "Hydrate & Nourish", "Rosemary", "Squalane"],
     ("Hair Proud Locks Of Love Scalp & Hair Rescue Oil 100ml – Hair Oil",
      "Shop Hair Proud Locks Of Love Scalp & Hair Rescue Oil 100ml, a light oil with rosemary and squalane for glossy hair. Free UK delivery over £40."),
     "A lightweight scalp and hair oil with rosemary and squalane that adds shine and helps protect lengths from breakage.",
     "Hair Proud Locks Of Love Scalp & Hair Rescue Oil 100ml is a unisex leave-in oil from the Hydrate & Nourish range, made for both the scalp and the lengths. "
     "It feels light and non-greasy, so a few drops can be massaged into the scalp or smoothed through dry ends without weighing hair down. "
     "Rosemary extract and squalane lead a blend of nourishing oils, including argan, avocado, olive, sunflower, sweet almond and tea tree, with vitamin E, "
     "to leave hair smoother and shinier and help protect it against breakage.",
     [keys(("Rosemary extract", "a headline botanical for scalp care."),
           ("Squalane", "a lightweight emollient that helps smooth and soften."),
           ("Argan, avocado, olive and sunflower oils", "nourishing plant oils for shine."),
           ("Tea tree leaf oil and vitamin E", "complete the blend.")),
      how("Scalp: apply a few drops and massage in.",
          "Lengths: smooth a few drops through dry hair, focusing on the ends.",
          "Leave in – no need to rinse.")],
     [("Brand", HP), ("Product Name", "Locks Of Love Scalp & Hair Rescue Oil"), ("Product Type", "Leave-in scalp and hair oil"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry lengths and brittle ends"),
      ("Range", "Hydrate & Nourish"), ("Best For", "Shine and breakage care, any time")],
     [("Light, never greasy", "absorbs quickly so hair stays soft and swingy."),
      ("Scalp and lengths", "one oil for a scalp massage or a finishing touch on the ends."),
      ("A rich oil blend", "rosemary and squalane with argan, avocado and olive oils."),
      ("Less breakage, more shine", "helps protect against breakage for smoother-looking hair.")],
     [("Can I use it on my scalp?", "Yes. Massage a few drops into the scalp, or smooth it through dry lengths – it is made for both."),
      ("Will it weigh fine hair down?", "It is a lightweight, non-greasy oil, so start with a few drops and build up only if your hair needs more."),
      ("Does it contain nut oils?", "Yes. It contains sweet almond oil and soybean oil, so avoid it if you are allergic to either.")],
     "done",
     "Official name 'Locks Of Love – Scalp & Hair Rescue Oil' (Hydrate & Nourish range) = brand US collection + Skinsort + eBay; supplier name shortened. 100ml = SkinSAFE + eBay + Cosmetify. "
     "INCI Skinsort = SkinSAFE (contains almond + soy oils, parfum). Rosemary + squalane = SkinSAFE + eBay. Breakage + shine = SkinSAFE + Cosmetify. Ylang ylang/hair-growth claims left out. "
     "Vegan not stated (brand wording not confirmed). EAN not found online.")

# ---------------------------------------------------------------- 7 Baldessarini Classic Shower Gel 150ml
item("Bath & Body", "4011700902330", "Baldessarini Classic Shower Gel 150ml", "Baldessarini", "Men", "13.49", 5,
     "Shower Gel", "150", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     ["Baldessarini", "Men", "Bath & Body", "Shower Gel", "Baldessarini Classic", "Body Wash", "Men's Grooming"],
     ("Baldessarini Classic Shower Gel 150ml – Men's Spicy Woody Body Wash",
      "Shop Baldessarini Classic Shower Gel 150ml for men, a creamy body wash in the spicy-woody scent of citrus, mint, clove and sandalwood. Free UK delivery."),
     "A creamy men's shower gel scented with the original Baldessarini – fresh mandarin and mint over warm spices, patchouli and sandalwood.",
     "Baldessarini Classic Shower Gel 150ml is a men's body wash in the signature scent of the original 2002 Baldessarini fragrance. "
     "The creamy gel lathers well, cleanses thoroughly without drying the skin and leaves it refreshed and subtly scented. "
     "The fragrance opens with bright mandarin, orange and mint, warms through cumin and clove and settles into patchouli, sandalwood and musk – "
     "a refined, classically masculine spicy-woody character.",
     [("Scent", ul(["<strong>Fresh:</strong> mandarin, orange, mint", "<strong>Spicy:</strong> cumin, clove",
                    "<strong>Warm:</strong> patchouli, sandalwood, musk"])),
      how("Lather onto wet skin in the bath or shower.", "Rinse well.")],
     [("Brand", "Baldessarini"), ("Product Name", "Baldessarini Classic Shower Gel"), ("Product Type", "Perfumed shower gel"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Scent Family", "Spicy · Woody · Citrus"),
      ("Best For", "Daily use; layering with Baldessarini Classic fragrance")],
     [("Signature scent", "the original Baldessarini character, from fresh citrus to warm woods."),
      ("Creamy lather", "cleanses thoroughly while leaving skin comfortable, not dry."),
      ("Perfect for layering", "start the day with the gel and finish with the matching fragrance."),
      ("Easy gift", "a stylish grooming treat for a man who loves classic, refined scents.")],
     [("Which Baldessarini scent is this?", "It is the Classic – the original Baldessarini scent from 2002 – not Signature, Ambré or Black."),
      ("What does it smell like?", "Fresh and spicy-woody: mandarin and mint at first, then cumin and clove, drying down to patchouli, sandalwood and musk."),
      ("Will it dry out my skin?", "It is a creamy gel designed to lather well without drying the skin, so it is suitable for daily use.")],
     "done",
     "EAN 4011700902330 = Superdrug (marketplace) + Proshop.de; eBay.de + Qogita name it 'Classic' – title uses Classic (not Signature). "
     "Notes mandarin, orange, mint, cumin, clove, patchouli, sandalwood, musk = Proshop (EAN page) + ScentAdvice (2002 EDC); amber left out. Creamy, non-drying = Proshop; refreshed = Superdrug.")

# ---------------------------------------------------------------- 8 Body Proud Bright Boost Body Cleanser 60ml
item("Bath & Body", "5056183609894", "Body Proud Bright Boost Body Cleanser 60ml", BP, "Unisex", "12.99", 5,
     "Body Wash", "60", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Foam"]},
     [BP, "Unisex", "Bath & Body", "Body Wash", "Bright Boost", "Niacinamide", "Travel Size", "Vegan"],
     ("Body Proud Bright Boost Body Cleanser 60ml – Brightening Body Wash",
      "Shop Body Proud Bright Boost Body Cleanser 60ml, a travel-size foaming body wash with niacinamide, caffeine and PHA for brighter-looking skin."),
     "A refreshing foaming body wash with niacinamide, caffeine and PHA that gently exfoliates for brighter, more radiant-looking skin.",
     "Body Proud Bright Boost Body Cleanser 60ml is a unisex foaming body wash in a handy travel size. "
     "The lightweight, non-drying foam cleanses while gently exfoliating, leaving skin feeling refreshed and looking brighter. "
     "Niacinamide, caffeine and the gentle exfoliant PHA (gluconolactone) lead the formula, with hyaluronic acid, glycerin, centella and coffee seed extract, "
     "wrapped in an uplifting lotus and seaweed scent.",
     [keys(("Niacinamide", "helps skin look brighter and more even."),
           ("Caffeine", "an energising ingredient."),
           ("PHA (gluconolactone)", "a gentle exfoliant for smoother-feeling skin."),
           ("Hyaluronic acid and glycerin", "help keep skin hydrated.")),
      how("Rub a small amount between wet palms to create a lather.",
          "Massage over the body, then rinse.",
          "Follow with Bright Boost Body Moisturiser.")],
     [("Brand", BP), ("Product Name", "Bright Boost Body Cleanser"), ("Product Type", "Foaming body wash"),
      ("Volume", "60ml / 2 fl oz (travel size)"), ("Gender", "Unisex"), ("Scent", "Lotus and seaweed"),
      ("Best For", "Daily showers, travel and gym bags")],
     [("Glow in the shower", "gentle PHA exfoliation and niacinamide for brighter-looking skin."),
      ("Non-drying foam", "lightweight lather that leaves skin comfortable."),
      ("Uplifting scent", "exotic lotus and seaweed for a mood-boosting shower."),
      ("Travel-ready", "a 60ml size for weekends away and the gym.")],
     [("Is it an exfoliating body wash?", "Yes. It contains PHA (gluconolactone), a gentle exfoliant, so it cleanses and smooths at the same time."),
      ("Is this a full-size bottle?", "No. This is the 60ml travel size, ideal for trips, gym bags or trying the Bright Boost range."),
      ("Is it vegan?", "Yes. Body Proud describes the Bright Boost Body Cleanser as vegan and cruelty-free.")],
     "done",
     "60ml = Cosmetify (Perfume Click, Direct Beauty) + brand US 'Mini' page title – travel size. Niacinamide, caffeine, PHA = Beauty Bay + INCI (Skinsort, Skincarisma). "
     "Vegan = Beauty Bay + GCI Magazine. Lotus + seaweed scent = Beauty Bay (range scent = GCI). Cosmetify actives text (glycolic/vit C/papaya) contradicts INCI – ignored. EAN not found online.")

# ---------------------------------------------------------------- 9 Body Proud Bright Boost Body Moisturiser 360ml
item("Bath & Body", "5056183609061", "Body Proud Bright Boost Body Moisturiser 360ml", BP, "Unisex", "15.49", 5,
     "Body Cream", "360", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [BP, "Unisex", "Bath & Body", "Body Moisturiser", "Bright Boost", "Niacinamide", "Caffeine", "Vegan"],
     ("Body Proud Bright Boost Body Moisturiser 360ml – Brightening Body Gel",
      "Shop Body Proud Bright Boost Body Moisturiser 360ml, a lightweight gel-cream with niacinamide, caffeine and magnolia for an instant glow boost."),
     "A lightweight gel-cream body moisturiser with niacinamide, caffeine and magnolia that hydrates and gives skin an instant glow boost.",
     "Body Proud Bright Boost Body Moisturiser 360ml is a unisex body moisturiser with a fresh gel-to-cream texture that sinks in quickly. "
     "It hydrates, helps skin look brighter and more radiant and leaves it feeling energised, and it can be reapplied whenever skin feels dry. "
     "Niacinamide, caffeine and magnolia bark extract are the key actives, with Body Proud's mood-boosting lotus and seaweed fragrance.",
     [keys(("Niacinamide", "helps skin look brighter and more radiant."),
           ("Caffeine", "an invigorating, energising ingredient."),
           ("Magnolia extract", "a botanical in the formula.")),
      how("Apply to damp or dry skin as needed.",
          "Massage until absorbed.",
          "Reapply throughout the day whenever skin needs it.")],
     [("Brand", BP), ("Product Name", "Bright Boost Body Moisturiser"), ("Product Type", "Gel-cream body moisturiser"),
      ("Volume", "360ml / 12.2 fl oz"), ("Gender", "Unisex"), ("Scent", "Lotus and seaweed"),
      ("Best For", "Everyday hydration and a radiant glow")],
     [("Instant glow", "niacinamide and caffeine help skin look brighter and more awake."),
      ("Light gel-cream", "absorbs fast with no heavy, sticky feel."),
      ("Generous 360ml", "a large bottle for daily all-over use."),
      ("Mood-boosting scent", "fresh lotus and seaweed lift your routine.")],
     [("Can I use it on damp skin?", "Yes. Apply it to damp or dry skin and massage until absorbed."),
      ("Does it work with the Bright Boost Body Cleanser?", "Yes. It is designed to follow the Bright Boost Body Cleanser for a complete brightening routine."),
      ("Is it vegan?", "Yes. It is described as vegan and cruelty-free.")],
     "done",
     "360ml = Lyko + Cosmetify + Nihet Beauty (+ Walmart.ca title). Niacinamide, caffeine, magnolia = Beauty Bay + Lyko + Nihet. How to use = Beauty Bay + Lyko. Vegan = Beauty Bay + Nihet + Walmart title. "
     "Lotus + seaweed = Lyko + Nihet. EAN not found online; Lyko lists as discontinued.")

# ---------------------------------------------------------------- 10 Body Proud Exfoliating Body & Scalp Brush
item("Bath & Body", "5056183609078", "Body Proud Exfoliating Body and Scalp Brush", BP, "Unisex", "13.99", 5,
     "Brushes", "", "", "bath-brush", GPC["personal-care"], {"age-group": ["Adults"]},
     [BP, "Unisex", "Bath & Body", "Body Brush", "Scalp Brush", "Exfoliating", "Silicone", "Duck Brush"],
     ("Body Proud Exfoliating Body and Scalp Brush – Silicone Duck Brush",
      "Shop the Body Proud Exfoliating Body and Scalp Brush, a duck-shaped silicone brush that exfoliates skin and lifts product build-up from the scalp."),
     "A playful duck-shaped brush with soft silicone nubs that exfoliates the body, massages the scalp and lifts away product build-up.",
     "The Body Proud Exfoliating Body and Scalp Brush is a unisex wet-or-dry brush for skin and scalp, shaped like Body Proud's little duck. "
     "Its gentle silicone nubs buff away dead skin and stimulate circulation without drying, and on the scalp they help lift product build-up during shampooing. "
     "Smoother skin and a cleaner scalp also help your body and hair products work better, and the silicone design is easy to rinse clean.",
     [how("Body: use on wet or dry skin with gentle circular movements.",
          "Scalp: massage over a dry scalp, or use while shampooing to work the lather in.",
          "Rinse the brush after use and leave to dry.")],
     [("Brand", BP), ("Product Name", "Exfoliating Body and Scalp Brush"), ("Product Type", "Silicone exfoliating brush"),
      ("Contents", "1 brush"), ("Gender", "Unisex"), ("Material", "Soft silicone nubs"),
      ("Best For", "Exfoliating the body and massaging the scalp")],
     [("Two-in-one", "one brush for body exfoliation and scalp massage."),
      ("Gentle nubs", "soft silicone exfoliates without harsh scratching."),
      ("Lifts build-up", "helps clear product residue from the scalp while you shampoo."),
      ("Fun little gift", "the cute duck design makes it a great stocking filler.")],
     [("Can I use it on wet and dry skin?", "Yes. It can be used on wet or dry skin, and on the scalp either dry or while shampooing."),
      ("Is it hygienic?", "The silicone nubs are easy to rinse clean – rinse after each use and leave to air dry."),
      ("Is it too harsh for sensitive skin?", "The nubs are soft and gentle, but use light pressure on sensitive areas and stop if skin feels irritated.")],
     "done",
     "Same duck brush as Beauty Bay 'Sami The Duck Scalp & Body Brush' + TalkShopLive 'Exfoliating and Cleansing Body & Scalp Brush' (brand site offline). "
     "Silicone nubs = TalkShopLive + Beauty Bay (rubber nubs); claims (exfoliates, build-up, circulation, non-drying) = both. Wet/dry use = Beauty Bay only. "
     "Hair-growth claim left out. EAN not matched online – small chance of a different version; check pack. Vegan tag = Beauty Bay only (left out of description).")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs()
