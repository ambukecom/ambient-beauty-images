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
SH, SP, HP, RX, BP = "Shiseido", "Skin Proud", "Hair Proud", "Revox", "Body Proud"

# ---------------------------------------------------------------- 1 Vital Perfection Bright Revitalizing Lotion 150ml
item("Skincare", "0729238210431", "Shiseido Vital Perfection Bright Revitalizing Lotion 150ml", SH, "Unisex", "43.99", 5,
     "Face Toner", "150", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SH, "Unisex", "Skincare", "Face Lotion", "Vital Perfection", "Brightening", "Firming", "Toner"],
     ("Shiseido Vital Perfection Bright Revitalizing Lotion 150ml – Toner",
      "Shop Shiseido Vital Perfection Bright Revitalizing Lotion 150ml, a hydrating face lotion with safflower extract for brighter, firmer-looking skin."),
     "A hydrating face lotion that preps skin after cleansing and helps it look brighter, more even and visibly firmer.",
     "Shiseido Vital Perfection Bright Revitalizing Lotion 150ml is a unisex face lotion, the first step after cleansing in the Vital Perfection routine. "
     "Smoothed over the face with your palm or a cotton pad, it floods skin with moisture, so it feels softer and more supple and is ready for the serum and moisturiser that follow. "
     "With continued use, morning and night, it works on several visible signs of ageing at once: dark spots and dullness look less obvious, skin tone looks more even and skin feels firmer and looks more radiant. "
     "This is the original Bright Revitalizing Lotion; an Enriched version is also available for those who prefer it.",
     [keys(("Safflower flower extract", "a botanical at the heart of the revitalising formula."),
           ("Chai hu (Bupleurum falcatum) root extract", "one of the plant extracts in Shiseido's VP8 complex."),
           ("Tea leaf extract", "an antioxidant-rich botanical, also part of VP8."),
           ("4MSK (potassium methoxysalicylate)", "Shiseido's brightening ingredient that targets the look of dark spots.")),
      how("Use morning and night, straight after cleansing.",
          "Pour an appropriate amount onto the palm of your hand or a cotton pad.",
          "Smooth over the whole face, then follow with the Bright Revitalizing Emulsion or your usual moisturiser.")],
     [("Brand", SH), ("Product Name", "Vital Perfection Bright Revitalizing Lotion"), ("Product Type", "Hydrating face lotion (toner / softener)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Texture", "Lotion"),
      ("Best For", "Dark spots, dullness and loss of firmness, morning and night")],
     [("Brighter, more even look", "4MSK helps fade the look of dark spots and dullness."),
      ("Skin that feels firmer", "a revitalising formula that helps skin feel firmer and look more radiant."),
      ("Hydration from step one", "leaves skin soft and supple, so the rest of your routine goes on smoothly."),
      ("Dermatologist tested", "a considered formula from Shiseido's Vital Perfection range.")],
     [("What is the difference between this and the Enriched version?", "Both share the same brightening and firming purpose. This is the original Bright Revitalizing Lotion; choose the Enriched version if you prefer a richer feel for drier skin."),
      ("Do I need a cotton pad?", "No. You can pour it into your palm and press it in, or sweep it over the face with a cotton pad, whichever you prefer."),
      ("Can I use it if my skin is sensitive?", "It is dermatologist tested, but it contains fragrance and alcohol, so patch test first if your skin is easily irritated.")],
     "done",
     "Name/150ml = Shiseido HK (item 10121043101) + Tata CLiQ Luxury + Ballantynes NZ. Safflower, dark spots/dullness, firmer/radiant, how to use = HK + Ballantynes/Tata. "
     "VP8 (chai hu, tea, 4MSK) = HK; chai hu (bupleurum), tea, potassium methoxysalicylate in Tata INCI. Dermatologist tested = Ballantynes + Tata. Contains fragrance + alcohol (Tata INCI). "
     "Newer retail copy mentions ReNeuraRED technology – left out (version unclear; check box). Enriched comparison is general (no source states the texture difference). EAN 0729238210431 not found online. Test percentages left out.")

# ---------------------------------------------------------------- 2 Vital Perfection Uplifting and Firming Eye Cream 15ml
item("Skincare", "0729238163799", "Shiseido Vital Perfection Uplifting and Firming Eye Cream 15ml", SH, "Unisex", "28.49", 5,
     "Eye Contour Cream", "15", "ml", "eye-cream", GPC["skin-care"], {"product-form": ["Cream"]},
     [SH, "Unisex", "Skincare", "Eye Cream", "Vital Perfection", "Firming", "Dark Circles", "Anti-Ageing"],
     ("Shiseido Vital Perfection Uplifting and Firming Eye Cream 15ml",
      "Shop Shiseido Vital Perfection Uplifting and Firming Eye Cream 15ml, a rich lifting eye cream for dark circles, eye wrinkles and sagging skin."),
     "A silky, rich lifting eye cream that helps the eye area look firmer and smoother, with less visible dark circles and wrinkles.",
     "Shiseido Vital Perfection Uplifting and Firming Eye Cream 15ml is a unisex eye cream for all skin types, made to target the main signs of ageing around the eyes. "
     "One pump gives the right amount; tapped gently around the eye with the ring finger, the silky cream feels light yet nourishing and sinks in comfortably. "
     "Its formula is built on Shiseido's ReNeura Technology++ and MATSU-ProSculpt Complex, and is designed to visibly reduce dark circles, eye wrinkles and sagging, so the eye contour looks lifted, firmer and more radiant. "
     "It is dermatologist tested and can be used morning and night.",
     [keys(("ReNeura Technology++", "Shiseido technology at the core of the Vital Perfection firming range."),
           ("MATSU-ProSculpt Complex", "a complex with matsu (pine) extract, developed for the look of firmness."),
           ("Retinyl acetate", "a vitamin A derivative listed in the formula."),
           ("Caffeine", "a familiar eye-care ingredient, also in the formula.")),
      how("Use morning and night on clean skin.",
          "Press the pump once to release the right amount.",
          "With your ring finger, gently tap and smooth it around the eye area until absorbed.",
          "In the morning, finish your routine with sun protection.")],
     [("Brand", SH), ("Product Name", "Vital Perfection Uplifting and Firming Eye Cream"), ("Product Type", "Lifting eye cream"),
      ("Volume", "15ml / 0.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Texture", "Silky, rich cream with pump"), ("Best For", "Dark circles, eye wrinkles and sagging, morning and night")],
     [("Targets three concerns", "works on the look of dark circles, wrinkles and sagging around the eyes."),
      ("Lifted, firmer look", "made to help the eye contour look tighter and more defined."),
      ("Rich but comfortable", "a silky texture that nourishes without feeling heavy."),
      ("No-mess pump", "one press dispenses the right amount for both eyes, so the 15ml lasts.")],
     [("Will it help with dark circles?", "Yes, it is designed to visibly reduce the look of dark circles as well as eye wrinkles and sagging."),
      ("Can I wear it under concealer?", "Yes. Tap it in, let it absorb, then apply sun protection and concealer as usual in the morning."),
      ("Is it suitable for sensitive skin around the eyes?", "It is dermatologist tested and made for all skin types, but it contains fragrance and a vitamin A derivative, so patch test first if your eye area is sensitive.")],
     "done",
     "Name/15ml, ReNeura Technology++, MATSU-ProSculpt, dark circles/wrinkles/sagging, all skin types = Shiseido US + Boots UK (+ John Lewis). Silky rich texture = US; pump + ring-finger + AM/PM = Boots. "
     "Dermatologist tested = US + John Lewis. Fragrance, retinyl acetate, caffeine = Boots INCI. Supplier lists 3 barcodes (0729238163799, 0768614163794, 0768614222828); Shiseido US item no. 0730852163799 shares 163799 – EAN 0729238163799 used. "
     "John Lewis: no longer available; newer 'Advanced' eye cream exists (Sephora) – check box is this version. Test percentages left out.")

# ---------------------------------------------------------------- 3 Skin Proud Daily Saviour Skin Restoring Cream 50ml
item("Skincare", "5056183609337", "Skin Proud Daily Saviour Skin Restoring Cream 50ml", SP, "Unisex", "15.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SP, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Ceramides", "Niacinamide", "Hyaluronic Acid"],
     ("Skin Proud Daily Saviour Skin Restoring Cream 50ml – Face Moisturiser",
      "Shop Skin Proud Daily Saviour Skin Restoring Cream 50ml, a daily face moisturiser with ceramides, niacinamide and hyaluronic acid for dry skin."),
     "A rich yet lightweight daily moisturiser that restores comfort to dry, thirsty skin with ceramides, niacinamide and hyaluronic acid.",
     "Skin Proud Daily Saviour Skin Restoring Cream 50ml is a unisex face moisturiser for all skin types, especially dry and moisture-depleted skin. "
     "It has a rich yet lightweight texture that absorbs quickly and leaves a non-greasy finish, so it works morning and evening and sits comfortably under SPF and make-up. "
     "Ceramide NP, hyaluronic acid and niacinamide sit alongside shea butter, avocado oil, squalane and vitamins C and E, a blend designed to hydrate, nourish and help skin feel restored day after day.",
     [keys(("Ceramide NP", "a skin-identical lipid that supports a comfortable, well-moisturised feel."),
           ("Hyaluronic acid (sodium hyaluronate)", "draws in and holds moisture."),
           ("Niacinamide", "vitamin B3, a skin-care favourite for a smoother, more even look."),
           ("Shea butter, avocado oil and squalane", "nourishing emollients that soften dry skin."),
           ("Vitamins C and E", "sodium ascorbyl phosphate and tocopherol, both in the formula.")),
      how("Use morning and evening after cleansing and any serum or eye cream.",
          "Apply an even layer to the face and neck and massage in until absorbed.",
          "In the daytime, follow with SPF.")],
     [("Brand", SP), ("Product Name", "Daily Saviour Skin Restoring Cream"), ("Product Type", "Daily face moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially dry and dehydrated skin"),
      ("Texture", "Rich yet lightweight cream, non-greasy finish"), ("Best For", "Everyday hydration, morning and evening, all year round")],
     [("Comfort for dry skin", "ceramides, shea butter and squalane help thirsty skin feel soft again."),
      ("Three hero actives", "ceramides, niacinamide and hyaluronic acid in one daily cream."),
      ("No greasy shine", "absorbs quickly, so it layers neatly under SPF and make-up."),
      ("Easy everyday step", "one cream for morning and evening, face and neck.")],
     [("Is it heavy enough for very dry skin?", "It is made especially for dry, moisture-depleted skin, with shea butter, avocado oil and ceramides, but the texture stays lightweight and non-greasy."),
      ("Does it contain fragrance?", "No fragrance or parfum appears in its ingredient list."),
      ("Can I use it with other actives?", "Yes. Apply it after your serum and eye cream as the moisturising step, and use SPF in the daytime.")],
     "done",
     "EAN 5056183609337 = Superdrug (name 'Daily Saviour Skin Restoring Cream 50ml'). Ceramides, HA, niacinamide, all skin types esp. dry, texture, how to use = Superdrug; INCI (Ceramide NP, sodium hyaluronate, niacinamide, shea, avocado, squalane, SAP, tocopherol, no parfum) = Beauty Bay. "
     "AM/PM after serum + eye cream = Lyko + Cosmetify. Lyko marks it discontinued. No vegan/cruelty-free claim found – none made. Title uses the product's full name; supplier: Daily Saviour Restoring Face Cream.")

# ---------------------------------------------------------------- 4 Hair Proud Super Hydrating Shampoo 360ml
item("Haircare", "5056183608408", "Hair Proud Super Hydrating Shampoo 360ml", HP, "Unisex", "15.49", 5,
     "Shampoo", "360", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [HP, "Unisex", "Haircare", "Shampoo", "Super Hydrating", "Hyaluronic Acid", "Dry Hair", "Vegan"],
     ("Hair Proud Super Hydrating Shampoo 360ml – Hydrating Shampoo",
      "Shop Hair Proud Super Hydrating Shampoo 360ml, a vegan shampoo with hyaluronic acid, argan and jojoba oils to restore moisture to dry, thirsty hair."),
     "A moisture-boosting shampoo that cleanses dry hair while hyaluronic acid, argan and jojoba oils help restore its moisture balance.",
     "Hair Proud Super Hydrating Shampoo 360ml is a unisex hydrating shampoo made to re-establish a moisture balance in dry hair. "
     "It massages into damp hair and scalp and works up into a lather, cleansing without the SLS or SLES found in many shampoos. "
     "A hyaluronic acid complex, argan oil and jojoba oil leave hair feeling softer and more hydrated after rinsing, and it is designed to be followed by the matching Super Hydrating Conditioner.",
     [keys(("Hyaluronic acid complex", "helps hair hold on to moisture."),
           ("Argan oil", "a nourishing oil for softer-feeling hair."),
           ("Jojoba seed oil", "a light conditioning oil."),
           ("Vitamin E (tocopherol)", "also in the formula.")),
      how("Massage into damp hair and scalp and work into a lather.",
          "Rinse thoroughly and repeat if required.",
          "For best results, follow with Hair Proud Super Hydrating Conditioner and style as usual.")],
     [("Brand", HP), ("Product Name", "Super Hydrating Shampoo"), ("Product Type", "Hydrating shampoo"),
      ("Volume", "360ml / 12.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry hair"),
      ("Free From", "SLS, SLES, phthalates and parabens"), ("Best For", "Everyday washing of dry, thirsty hair")],
     [("Moisture where it is needed", "hyaluronic acid, argan and jojoba oils target dry, thirsty lengths."),
      ("Gentler formula", "free from SLS, SLES, phthalates and parabens."),
      ("Vegan and cruelty-free", "a conscious choice for your shower shelf."),
      ("Big 360ml bottle", "plenty for regular washing.")],
     [("Is it sulphate-free?", "It is free from SLS and SLES. It does use a milder olefin sulfonate cleanser, so it still lathers well."),
      ("Which conditioner should I use with it?", "Hair Proud recommends following with the Super Hydrating Conditioner from the same range."),
      ("Is it scented?", "Yes, it contains fragrance.")],
     "done",
     "360ml = Lyko. Claims (dry hair moisture balance), HA complex, argan + jojoba, how to use = Beauty Bay + Lyko. INCI (sodium hyaluronate, argan, jojoba, tocopherol, parfum, sodium C14-16 olefin sulfonate) = Beauty Bay + SkinSort. "
     "Vegan/cruelty-free = Beauty Bay + SkinSort; SLS/SLES/phthalate/paraben-free = Beauty Bay. Borage oil named in copy but NOT in INCI – left out. Lyko: discontinued; Beauty Bay out of stock. EAN not found online.")

# ---------------------------------------------------------------- 5 Revox B77 Just Multi Peptides Hair Density Serum 30ml
item("Haircare", "5060565105294", "Revox B77 Just Multi Peptides Hair Density Serum 30ml", RX, "Unisex", "16.49", 5,
     "Hair Serum", "30", "ml", "hair-serum", GPC["hair-care"], {"product-form": ["Liquid"]},
     [RX, "Unisex", "Haircare", "Hair Serum", "Scalp Serum", "Peptides", "Thinning Hair", "Vegan"],
     ("Revox B77 Just Multi Peptides Hair Density Serum 30ml – Scalp Serum",
      "Shop Revox B77 Just Multi Peptides Hair Density Serum 30ml, a leave-on scalp serum with peptides, caffeine and panthenol for fuller-looking hair."),
     "A light, leave-on scalp serum with peptides, caffeine and panthenol for hair that looks fuller, denser and stronger.",
     "Revox B77 Just Multi Peptides Hair Density Serum 30ml is a unisex scalp serum for thin, volume-less hair, and suits all hair types, including coloured hair. "
     "A few drops are massaged into a clean, dry scalp in the evening and left on overnight; the light, silicone-free formula absorbs without leaving a greasy feel. "
     "Biotinoyl tripeptide-1 and the Keratrix peptide complex work with caffeine and panthenol to tone and stimulate the follicles, promoting thicker, healthier-looking hair with regular daily use.",
     [keys(("Biotinoyl tripeptide-1", "a peptide used in hair-density care."),
           ("Keratrix peptide complex", "rich in biofunctional oligopeptides."),
           ("Caffeine", "a popular scalp-care ingredient."),
           ("Panthenol (provitamin B5)", "conditions and cares for the scalp and hair.")),
      how("In the evening, apply 5–6 drops to a clean, dry scalp.",
          "Massage in thoroughly; do not rinse, and leave it to work overnight.",
          "Use every evening; avoid contact with the eyes.")],
     [("Brand", "Revox B77"), ("Product Name", "Just Multi Peptides for Hair – Hair Density Serum"), ("Product Type", "Leave-on scalp serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially thin or thinning hair; colour-safe"),
      ("Free From", "Fragrance, silicones, oils and alcohol"), ("Best For", "Nightly scalp care for fuller-looking hair")],
     [("Fuller-looking hair", "peptides, caffeine and panthenol target thin, volume-less hair."),
      ("Weightless on the scalp", "silicone-free and oil-free, so roots never feel greasy."),
      ("Works while you sleep", "apply in the evening and leave it on overnight."),
      ("Clean formula", "vegan, cruelty-free and fragrance-free.")],
     [("How long before I see a difference?", "Revox B77 suggests using it every day over a three-month period to see results."),
      ("Can I use it on coloured hair?", "Yes. The brand confirms it can be used on coloured hair."),
      ("Do I need to wash it out?", "No. It is a leave-on serum: massage it into a clean, dry scalp and leave it overnight.")],
     "done",
     "30ml, density/thickness claims, biotinoyl tripeptide-1, Keratrix, caffeine, panthenol, 5–6 drops on clean dry scalp PM no rinse = Revox B77 brand site + Notino FR + Edenshop. Vegan/cruelty-free/fragrance/silicone/alcohol-free = brand + Notino. "
     "Coloured hair + 3-month results = brand FAQ. Makeupstore copy (aloe, mint, tea tree, damp hair) contradicts brand – ignored. Brand names it 'Just Multi Peptides for Hair'. EAN not found online.")

# ---------------------------------------------------------------- 6 Revox B77 Plex 5 piece set
item("Haircare", "5060565105669", "Revox B77 Plex Hair Rebuilding System 5 Piece Set", RX, "Unisex", "39.49", 5,
     "Hair Kit", "", "", "hair-kit", GPC["hair-care"], {},
     [RX, "Unisex", "Haircare", "Hair Gift Set", "Plex", "Bond Repair", "Damaged Hair", "Coloured Hair"],
     ("Revox B77 Plex Hair Rebuilding System 5 Piece Set – Bond Repair",
      "Shop the Revox B77 Plex Hair Rebuilding System 5 Piece Set: treatment, shampoo, conditioner, smoothing creme and oil for damaged, coloured hair."),
     "A complete five-step bond-care routine that cleanses, nourishes, smooths and adds shine to damaged and colour-treated hair.",
     "The Revox B77 Plex Hair Rebuilding System 5 Piece Set is a unisex at-home routine for all hair types, and especially hair that has been coloured, lightened or damaged by heat. "
     "It brings together steps 3 to 7 of the Plex system, from a pre-shampoo strengthening treatment to a finishing oil, so you can keep up salon-style care between appointments. "
     "Keratin, marine collagen, coconut oil, castor oil and shea butter run through the range to nourish and soften, while the smoothing creme tames frizz and the oil adds a lightweight, glossy finish.",
     [("What's Inside", kd([("Step 3 – Plex Hair Perfecting Treatment 260ml", "a pre-shampoo nourishing treatment to strengthen hair."),
                            ("Step 4 – Plex Bond Care Shampoo 260ml", "a treatment shampoo that cleanses gently."),
                            ("Step 5 – Plex Bond Care Conditioner 260ml", "softens hair and makes it easier to manage."),
                            ("Step 6 – Plex Bond Smoothing Creme 260ml", "a protective cream that smooths and tames frizz."),
                            ("Step 7 – Plex Bond Repairing Oil 30ml", "adds shine with a lightweight finish.")])),
      how("Apply Step 3 once or twice a week before shampooing.",
          "Follow with Step 4 and Step 5 every time you wash your hair.",
          "Use Step 6 daily for styling, then finish with Step 7 to boost moisture and shine.",
          "Avoid contact with the eyes; if the product gets into the eyes, rinse thoroughly with water.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Hair Rebuilding System Set for Salon & Home"), ("Product Type", "5-piece haircare set"),
      ("Contents", "4 × 260ml + 1 × 30ml"), ("Gender", "Unisex"), ("Hair Type", "All hair types; damaged, coloured and lightened hair"),
      ("Best For", "Keeping colour-treated or heat-damaged hair soft and smooth between salon visits")],
     [("A full routine in one box", "treatment, shampoo, conditioner, styling creme and oil that work together."),
      ("Made for damaged hair", "designed for coloured, lightened and heat-styled hair and dry ends."),
      ("Smooth, glossy finish", "the creme tames frizz and the oil adds shine without weight."),
      ("Great value gift", "a generous set for anyone who loves their salon blow-dry.")],
     [("Does it include Steps 1 and 2?", "No. Steps 1 and 2 are the in-salon steps; this set contains Steps 3 to 7 for home care."),
      ("Is it safe for colour-treated hair?", "Yes. The range is colour-safe and made for coloured, lightened and damaged hair."),
      ("How often should I use the treatment?", "Use Step 3 once or twice a week, and the shampoo and conditioner every time you wash.")],
     "done",
     "Contents (steps 3–7, 4×260ml + 1×30ml) = Lyko + Notino IE + Cosmetify (same 5 items). Who it is for = Revox B77 + Notino + Lyko. How to use = Notino IE; key ingredients (keratin, marine collagen, coconut, castor, shea) = brand + Notino. "
     "Step 1–2 = salon steps inferred from the set name 'for Salon & Home' and step numbering – check. Supplier name 'Plex Hair Restorative Set' (Cosmetify title); brand name 'Hair Rebuilding System Set for Salon & Home' used. Supplier form says Shampoo – listed as a hair kit. EAN only in Notino image file names.")

# ---------------------------------------------------------------- 7 Body Proud Thirst Quencher Body Cleanser 60ml
item("Bath & Body", "5056183609849", "Body Proud Thirst Quencher Body Cleanser 60ml", BP, "Unisex", "12.99", 5,
     "Body Wash", "60", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Foam"]},
     [BP, "Unisex", "Bath & Body", "Body Wash", "Thirst Quencher", "Hyaluronic Acid", "Niacinamide", "Vegan"],
     ("Body Proud Thirst Quencher Body Cleanser 60ml – Hydrating Body Wash",
      "Shop Body Proud Thirst Quencher Body Cleanser 60ml, a hydrating body wash with niacinamide and hyaluronic acid. Pear scent. Free UK delivery over £40."),
     "A hydrating body cleanser that lathers into a rich foam and leaves skin feeling soft, with a fresh scent of pear and bamboo water.",
     "Body Proud Thirst Quencher Body Cleanser 60ml is a unisex hydrating body wash in a handy travel-friendly size. "
     "Rubbed between the palms it turns into a rich, creamy foam that cleanses and gently exfoliates, while glycerin and niacinamide soothe and hydrate. "
     "Hyaluronic acid, centella asiatica and a gentle PHA (gluconolactone) round out the formula, and the mood-boosting scent of pear and bamboo water makes it an uplifting start to the day.",
     [keys(("Glycerin and niacinamide", "a soothing, hydrating blend."),
           ("Hyaluronic acid", "helps skin feel moisturised after washing."),
           ("Gluconolactone (PHA)", "a gentle exfoliating acid."),
           ("Centella asiatica extract", "a calming botanical.")),
      how("Apply a small amount to the palms and rub together to create a rich lather.",
          "Massage over damp skin, then rinse thoroughly.",
          "Pat dry and follow with Thirst Quencher Body Moisturiser.")],
     [("Brand", BP), ("Product Name", "Thirst Quencher Body Cleanser"), ("Product Type", "Hydrating body wash"),
      ("Volume", "60ml / 2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal to dry skin"),
      ("Scent", "Pear and bamboo water"), ("Best For", "Daily showers, travel and the gym bag")],
     [("Hydrating cleanse", "glycerin, niacinamide and hyaluronic acid keep skin comfortable."),
      ("Gentle exfoliation", "a mild PHA helps skin feel smoother with every wash."),
      ("Mood-boosting scent", "fresh pear and bamboo water notes."),
      ("Travel size", "the 60ml bottle is perfect for weekends away and the gym.")],
     [("What does it smell like?", "A fresh, juicy blend of pear and bamboo water, light enough for every day."),
      ("Is it vegan?", "Yes, it is vegan and cruelty-free."),
      ("Is it suitable for sensitive skin?", "It contains fragrance and a gentle exfoliating acid, so if your skin is sensitive, patch test before using it all over.")],
     "done",
     "60ml = Cosmetify (+ supplier; 360ml also exists). Rich foam, glycerin + niacinamide hydrate/gently exfoliate, pear & bamboo water scent, how to use, vegan/cruelty-free = Beauty Bay; INCI (niacinamide, gluconolactone, HA, centella, parfum) = Beauty Bay + SkinSort + SkinCarisma; vegan = SkinSort + SkinCarisma. "
     "Cosmetify's aloe/panthenol/chamomile copy is NOT in the INCI – left out. Sulphate-free not claimed (sources disagree; contains olefin sulfonate). Skin type spec 'normal to dry' is general – no source states one. EAN not found online.")

# ---------------------------------------------------------------- 8 Body Proud Thirst Quencher Body Moisturiser 360ml
item("Bath & Body", "5056183609023", "Body Proud Thirst Quencher Body Moisturiser 360ml", BP, "Unisex", "15.49", 5,
     "Body Cream", "360", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [BP, "Unisex", "Bath & Body", "Body Moisturiser", "Thirst Quencher", "Hyaluronic Acid", "Aloe Vera", "Body Gel"],
     ("Body Proud Thirst Quencher Body Moisturiser 360ml – Hydrating Body Gel",
      "Shop Body Proud Thirst Quencher Body Moisturiser 360ml, a cream-to-gel body moisturiser with hyaluronic acid and aloe vera. Free UK delivery over £40."),
     "A lightweight cream-to-gel body moisturiser that hydrates and soothes with hyaluronic acid and aloe vera, without a greasy finish.",
     "Body Proud Thirst Quencher Body Moisturiser 360ml is a unisex daily body moisturiser in a generous size, made to hydrate and soothe dry skin. "
     "Its lightweight cream-to-gel texture glides on to damp or dry skin and absorbs quickly, so you can get dressed straight away without a greasy feel. "
     "Hyaluronic acid and aloe vera leaf juice lead the formula with glycerin, niacinamide and vitamin E, and the same mood-boosting pear and bamboo water scent as the Thirst Quencher Body Cleanser.",
     [keys(("Hyaluronic acid", "helps skin hold on to moisture."),
           ("Aloe vera leaf juice", "soothes and refreshes."),
           ("Glycerin", "a classic humectant for soft skin."),
           ("Niacinamide and vitamin E", "skin-caring extras in the formula.")),
      how("Apply to damp or dry skin, massaging gently until absorbed.",
          "Repeat as needed throughout the day.",
          "Pair with Thirst Quencher Body Cleanser for the full routine.")],
     [("Brand", BP), ("Product Name", "Thirst Quencher Body Moisturiser"), ("Product Type", "Hydrating body moisturiser"),
      ("Volume", "360ml / 12.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry skin"),
      ("Texture", "Lightweight cream-to-gel, non-greasy"), ("Best For", "Everyday all-over hydration, all year round")],
     [("Quick hydration", "hyaluronic acid and aloe vera quench dry skin."),
      ("No sticky finish", "the cream-to-gel texture sinks in fast."),
      ("Uplifting scent", "pear and bamboo water notes to match the cleanser."),
      ("Generous 360ml", "plenty for daily, all-over use.")],
     [("Is it greasy?", "No. It has a lightweight cream-to-gel texture that absorbs quickly without a greasy finish."),
      ("Can I apply it to damp skin?", "Yes, apply it to damp or dry skin, for example straight after your shower."),
      ("Is it fragrance-free?", "No. It contains fragrance, with a pear and bamboo water scent.")],
     "done",
     "360ml = Cosmetify (+ supplier; Lyko lists 120ml). HA + aloe, cream-to-gel texture, scent, damp or dry skin how-to = Lyko; HA, glycerin, vitamin E, quick absorbing = Cosmetify; INCI (aloe, glycerin, niacinamide, sodium hyaluronate, tocopheryl acetate, parfum, mineral oil, dimethicone) = SkinSort. "
     "Vegan/cruelty-free = SkinSort only – not claimed. Cosmetify calls it fragrance-free and post-procedure/hypoallergenic – contradicted by INCI or single-source, left out. Lyko: discontinued (120ml). EAN not found online.")

# ---------------------------------------------------------------- 9 Guy Laroche Drakkar Noir Deodorant Spray 150ml
item("Bath & Body", "3360372079927", "Guy Laroche Drakkar Noir Deodorant Spray 150ml", "Guy Laroche", "Men", "15.99", 5,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     ["Guy Laroche", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Drakkar Noir", "Fougere"],
     ("Guy Laroche Drakkar Noir Deodorant Spray 150ml – Men's Fougère",
      "Shop Guy Laroche Drakkar Noir Deodorant Spray 150ml for men. The classic aromatic fougère scent of Drakkar Noir in a refreshing deodorant spray."),
     "The timeless, assertive aromatic fougère of Drakkar Noir, with lavender and patchouli, in a fresh deodorant spray.",
     "Guy Laroche Drakkar Noir Deodorant Spray 150ml is a men's deodorant that carries the famous scent of Drakkar Noir. "
     "Sprayed on to clean, dry underarms, it gives a fresh, clean feel and helps keep odour at bay, while releasing the aromatic fougère trail the fragrance is known for: aromatic herbs and lavender at its heart, settling into a deep, mossy, patchouli base. "
     "It is a deodorant rather than an antiperspirant, so it freshens and fragrances without blocking sweat, and it is ideal for layering with Drakkar Noir Eau de Toilette.",
     [("Scent", kd([("Character", "Aromatic fougère – herbal, fresh and masculine"),
                    ("Heart", "Lavender"), ("Base", "Patchouli")])),
      how("Shake well and hold the can about 15cm from clean, dry skin.",
          "Spray onto the underarms and allow to dry before dressing.",
          "Avoid the eyes and broken skin; use in a well-ventilated area and keep away from heat and flames.")],
     [("Brand", "Guy Laroche"), ("Product Name", "Drakkar Noir Deodorant Spray"), ("Product Type", "Deodorant spray (not an antiperspirant)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère"),
      ("Best For", "Everyday freshness and layering with Drakkar Noir Eau de Toilette")],
     [("An icon in a can", "the instantly recognisable Drakkar Noir signature for everyday use."),
      ("Freshness on demand", "a quick spray after the shower or the gym."),
      ("Perfect for layering", "pairs with Drakkar Noir Eau de Toilette for a longer-lasting trail."),
      ("Easy gift", "a simple, affordable present for any Drakkar Noir fan.")],
     [("Does it smell like Drakkar Noir aftershave?", "Yes. It carries the same aromatic fougère scent, with lavender and a mossy patchouli base, in a lighter deodorant form."),
      ("Is it an antiperspirant?", "No. It is a deodorant: it helps control odour and adds fragrance, but it does not stop sweating."),
      ("Can I use it with the Eau de Toilette?", "Yes. Layering the deodorant with Drakkar Noir Eau de Toilette is a great way to build the scent.")],
     "done",
     "EAN 3360372079927 = Superdrug. Deodorant spray, aromatic fougère = Superdrug + Escentual + Tendance Parfums. Notes differ: Tendance (lemon, verbena, mint / lavender, basil, rosemary / patchouli, vetiver, oakmoss) vs Escentual (wormwood, coriander / juniper, geranium, lavender / treemoss, patchouli, fir balsam) – only agreed notes shown (heart lavender, base patchouli); top tier left out. "
     "Spray onto underarms = Escentual + Tendance. No antiperspirant (no aluminium in Tendance INCI). Escentual 'at least four hours' left out (single source). Safety/how-to wording is general aerosol advice.")

# ---------------------------------------------------------------- 10 Hackett London Bespoke Body Spray 150ml (needs-review)
item("Bath & Body", "8436581948011", "Hackett London Bespoke Body Spray 150ml", "Hackett London", "Men", "14.99", 5,
     "Body Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     ["Hackett London", "Men", "Bath & Body", "Body Spray", "Bespoke", "Woody", "Citrus"],
     ("Hackett London Bespoke Body Spray 150ml – Men's Citrus Woody",
      "Shop Hackett London Bespoke Body Spray 150ml for men. A modern aromatic body spray with fresh citrus, warm spice and woods. Free UK delivery over £40."),
     "A modern aromatic body spray for men that blends fresh citrus with warm spice and woods.",
     "Hackett London Bespoke Body Spray 150ml is a men's body spray inspired by the brand's Bespoke fragrance, made for a quick hit of freshness through the day. "
     "It opens bright and citrusy, then warms with a touch of spice before settling into a smooth, woody finish – polished and easy to wear, in the spirit of Hackett's tailored London style. "
     "Use it on its own after the shower, or as a lighter companion to Hackett London Bespoke Eau de Parfum.",
     [("Scent", kd([("Character", "Modern aromatic – fresh, warm and woody"),
                    ("Accords", "Citrus, spice and woods")])),
      how("Shake well and hold the can about 15cm from the body.",
          "Spray over the chest and body after showering or whenever you want to freshen up.",
          "Avoid the eyes and broken skin; use in a well-ventilated area and keep away from heat and flames.")],
     [("Brand", "Hackett London"), ("Product Name", "Bespoke Body Spray"), ("Product Type", "Body spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Woody · Spicy"),
      ("Best For", "Everyday freshness, work and weekends, all year round")],
     [("Refined freshness", "citrus brightness with a warm, woody finish that never feels loud."),
      ("Gym-bag friendly", "a quick, all-over refresh whenever you need it."),
      ("Pairs with the fragrance", "a lighter way to wear the Bespoke scent alongside the Eau de Parfum."),
      ("Smart gift", "a stylish, affordable present from a classic British menswear brand.")],
     [("What does Bespoke Body Spray smell like?", "Fresh citrus up front, a touch of warm spice, and a smooth woody dry-down – clean and quietly confident."),
      ("Is it a deodorant?", "It is sold as a body spray to fragrance and freshen the body; no antiperspirant claim is made."),
      ("Is it a good gift?", "Yes. It is an easy, affordable present for anyone who likes Hackett's polished British style.")],
     "needs-review",
     "EAN 8436581948011 = Superdrug ('modern aromatic body spray combining fresh citrus, spice, and woods'). Cosmetify: 'citrus, woody and fresh'. "
     "Detailed pyramid (oak-aged rum, juniper, coriander, cypress / pimento, cedarwood, olibanum / amber, leather, tobacco, vetiver; woody-amber; perfumer Tim Cage) only from Allbeauty + Fragrance Direct, which share the same catalogue text (same product ID) – not 2 independent sources, left out; description kept to citrus/spice/woods. "
     "Vegan-friendly (Allbeauty only) left out. Filed under deodorant category like earlier body sprays.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-25-b3")
