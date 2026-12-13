import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*x): return ("Key Ingredients", ul(list(x)))
def how(*steps): return ("How to Use", ul(list(steps)))
AAM, AN, AC, BM, AP, AR = "Ahmed Al Maghribi", "Anua", "American Crew", "bareMinerals", "Agent Provocateur", "Aramis"

# ---------------------------------------------------------------- 1 Ahmed Al Maghribi Kaaf EDP 100ml
FS("6290360616346", AAM, "Ahmed Al Maghribi Kaaf Eau de Parfum 100ml", "Unisex", "100", "27.99", 5,
   [("Top", "Red Fruits, Watermelon, Lavender, Orange"), ("Heart", "Lotus, Jasmine, Lily of the Valley, Sea Notes"),
    ("Base", "Sandalwood, Ambroxan, White Musk")],
   "Aquatic · Fruity · Floral", "Daytime, holidays and warm weather; spring and summer",
   "A cool, juicy aquatic – watermelon and red fruits splashed over lotus and a clean ambroxan musk.",
   "Ahmed Al Maghribi Kaaf Eau de Parfum 100ml is a unisex fragrance with a fresh, watery character, first presented in 2022. "
   "It opens with a burst of red fruits and juicy watermelon, sharpened by orange and a herbal touch of lavender. "
   "As it settles, a marine accord flows through soft lotus, jasmine and lily of the valley, giving the heart an airy, sea-breeze feel. "
   "The dry-down is smooth and skin-close: sandalwood, ambroxan and white musk leave a clean, slightly woody trail that keeps the freshness going.",
   [("Fresh without being sharp", "the fruity, watery opening feels cooling rather than citrus-bitter."),
    ("Made for sunshine", "a light, aquatic mood that suits hot days, holidays and the office alike."),
    ("Share it", "a genuinely unisex scent that works just as well on him as on her."),
    ("Generous bottle", "100ml of eau de parfum at an easy price – a great everyday signature or gift.")],
   [("What does Kaaf smell like?", "Like a cool drink by the sea – juicy watermelon and red fruits first, then watery florals and a sea-air accord, drying down to soft sandalwood and clean musk."),
    ("Is Kaaf good for summer?", "Yes – its aquatic, fruity character is at its best in warm weather and daytime wear, though it is easy enough to wear all year."),
    ("Can men and women both wear it?", "Yes – Kaaf is a unisex fragrance, balanced between fresh fruit, soft florals and a clean woody-musk base.")],
   "NEEDS REVIEW: possible duplicate – the shop already has 'Ahmed Al Maghribi Kaaf Extrait de Parfum 100ml' (ACTIVE, EAN 6290360614977, not found online). Supplier EAN 6290360616346 confirmed as 'Kaaf EDP 100ml' by Superdrug + Qogita, but retailers sell EDP and 'Extrait' Kaaf with identical notes and Parfumo has one Kaaf (2022) – probably the same scent in different packaging; please compare the boxes before publishing. Notes: Superdrug (2 pages) + Perfumebox + Tripletraders + Notino + Fragplace agree on all tiers (Superdrug EDP page swaps heart/base – page error); sea accord Superdrug + Notino + McGrocer. Aquatic family Notino + Fragplace + Arvella. 2022: Parfumo + Fragplace + Notino. Unisex = supplier + Notino + Perfumebox." + AW,
   "Ahmed Al Maghribi Kaaf Eau de Parfum 100ml – Unisex Aquatic Fragrance",
   "Shop Ahmed Al Maghribi Kaaf 100ml Eau de Parfum, unisex. A fresh aquatic fruity scent with watermelon, lotus, sea notes and white musk. Free UK delivery.",
   ["Aquatic", "Fruity", "Floral"], ["Aquatic", "Fruity", "Jasmine"], "Kaaf", status="needs-review")

# ---------------------------------------------------------------- 2 Anua BHA 2% Gentle Exfoliating Toner 150ml
item("Skincare", "8809640734519", "Anua BHA 2% Gentle Exfoliating Toner 150ml", AN, "Unisex", "26.99", 3,
     "Face Toner", "150", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [AN, "Unisex", "Skincare", "Toner", "Exfoliating Toner", "Salicylic Acid", "BHA", "Korean Skincare"],
     ("Anua BHA 2% Gentle Exfoliating Toner 150ml – Salicylic Acid Toner",
      "Shop Anua BHA 2% Gentle Exfoliating Toner 150ml. A salicylic acid toner with tea tree and hyaluronic acid to clear pores and smooth oily skin."),
     "A gentle daily-style exfoliating toner – 2% salicylic acid to clear pores, with tea tree to calm.",
     "Anua BHA 2% Gentle Exfoliating Toner 150ml is a Korean exfoliating face toner made with 2% salicylic acid (BHA), suitable for everyone and especially for oily, combination and breakout-prone skin. "
     "The salicylic acid works into the pores to loosen dead skin cells and congestion and help keep oil in check, so skin looks smoother and clearer. "
     "Tea tree leaf extract helps calm redness and breakouts, while hyaluronic acid, panthenol and ceramides support hydration and the skin's moisture barrier, keeping the exfoliation gentle.",
     [keys("<strong>2% salicylic acid (BHA):</strong> exfoliates dead skin cells, helps clear pores and controls oil",
           "<strong>Tea tree leaf extract:</strong> helps soothe and calm redness and breakouts",
           "<strong>Hyaluronic acid:</strong> hydrates",
           "<strong>Panthenol and ceramides:</strong> support the skin's moisture barrier"),
      how("After cleansing, apply to a cotton pad or your hands.",
          "Sweep over the face and neck, avoiding the eye area.",
          "Start by using it every 2–3 days and adjust to how your skin responds.",
          "Follow with your usual skincare and wear SPF 30 or higher in the daytime.")],
     [("Brand", AN), ("Product Name", "BHA 2% Gentle Exfoliating Toner"), ("Product Type", "Exfoliating face toner"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and breakout-prone skin"),
      ("Best For", "Clogged pores, shine and uneven texture; evening routines")],
     [("Clearer-looking pores", "salicylic acid gets to work on congestion and excess oil."),
      ("Gentle by design", "tea tree, hyaluronic acid, panthenol and ceramides balance the exfoliation."),
      ("Fragrance-free", "no added fragrance – just the active ingredients your skin needs."),
      ("Easy to use", "a quick swipe with a cotton pad after cleansing.")],
     [("How often should I use a BHA toner?", "Start every 2–3 days and increase only if your skin is comfortable. Because it exfoliates, wear SPF 30 or higher during the day."),
      ("Is it suitable for acne-prone skin?", "Yes – it is made with oily, combination and breakout-prone skin in mind, using salicylic acid to clear pores and tea tree to calm."),
      ("Can I use it with other exfoliants?", "Go slowly: it already contains 2% salicylic acid, so avoid layering it with other strong acids or scrubs on the same night unless your skin is used to them.")],
     "done",
     "EAN 8809640734519 matched Superdrug (marketplace) + Shop Apotheke; Apotea lists the same toner as 8809640735271 (supplier stockfile also shows both EANs – possibly a newer pack). Facts: Beauty Bay + John Lewis + StyleKorean + Apotea + Lyko + Shop Apotheke – 2% salicylic acid, tea tree, hyaluronic acid, panthenol/ceramides barrier, 150ml; fragrance-free Beauty Bay + Shop Apotheke; skin types Beauty Bay + John Lewis + StyleKorean; how-to + every 2–3 days + SPF Beauty Bay/StyleKorean/Lyko/Apotea. Ceramide count (6) and heartleaf not claimed (INCI conflicts). No Anua brand-site check (pages did not load). Unisex = supplier.")

# ---------------------------------------------------------------- 3 Anua Heartleaf 80% Soothing Ampoule 30ml
item("Skincare", "8809640730283", "Anua Heartleaf 80% Soothing Ampoule 30ml", AN, "Unisex", "26.99", 2,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [AN, "Unisex", "Skincare", "Serum", "Ampoule", "Heartleaf", "Soothing", "Korean Skincare"],
     ("Anua Heartleaf 80% Soothing Ampoule 30ml – Calming Face Serum",
      "Shop Anua Heartleaf 80% Soothing Ampoule 30ml. A lightweight calming serum with 80% heartleaf, panthenol and hyaluronic acid for sensitive skin."),
     "A light, fast-absorbing ampoule with 80% heartleaf to calm redness and comfort sensitive skin.",
     "Anua Heartleaf 80% Soothing Ampoule 30ml is a Korean face serum built around 80% Houttuynia cordata (heartleaf) extract, its very first ingredient, for anyone whose skin needs calming. "
     "The watery, lightweight texture sinks in quickly with no sticky residue, making it easy to layer under moisturiser morning and night. "
     "Heartleaf helps soothe the skin, reduce the look of redness and regulate sebum, while panthenol, betaine and hyaluronic acid add hydration – a good match for sensitive and acne-prone skin.",
     [keys("<strong>Heartleaf (Houttuynia cordata) extract, 80%:</strong> helps calm the skin, reduce redness and regulate sebum",
           "<strong>Panthenol:</strong> hydrates and comforts",
           "<strong>Betaine:</strong> helps keep skin hydrated",
           "<strong>Hyaluronic acid:</strong> adds lightweight moisture"),
      how("Cleanse and tone.", "Apply a few drops to the face.", "Pat gently until absorbed, then follow with moisturiser.")],
     [("Brand", AN), ("Product Name", "Heartleaf 80% Soothing Ampoule"), ("Product Type", "Soothing face ampoule (serum)"),
      ("Volume", "30ml / 1.01 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive and acne-prone skin"),
      ("Best For", "Redness, irritation and oily-but-sensitive skin; morning and evening")],
     [("Calm in a few drops", "heartleaf makes up 80% of the formula to soothe stressed skin."),
      ("Weightless feel", "a watery texture that absorbs fast and layers easily."),
      ("Hydration without heaviness", "panthenol, betaine and hyaluronic acid keep skin comfortable."),
      ("Sensitive-skin friendly", "made for skin that reacts easily or breaks out.")],
     [("What does heartleaf do for skin?", "Heartleaf (Houttuynia cordata) is used in Korean skincare to calm the skin and reduce the look of redness; in this ampoule it is the main ingredient at 80%."),
      ("Is it good for oily or acne-prone skin?", "Yes – it is lightweight, helps regulate sebum and is made for sensitive and acne-prone skin."),
      ("Where does it go in my routine?", "After cleansing and toning, before moisturiser. Pat a few drops in until absorbed.")],
     "done",
     "EAN 8809640730283 matched Superdrug marketplace + Apotea; Superdrug's own listing uses 8809640734717 (other pack/region; brand also calls it 'Heartleaf 80% Moisture Soothing Ampoule'). Facts: Superdrug (2 pages) + Beauty Bay + Apotea – 80% heartleaf first ingredient, calming/redness, sebum (Beauty Bay + Apotea), panthenol/betaine/hyaluronic acid, lightweight fast-absorbing, sensitive + acne-prone, how-to, 30ml; INCI Superdrug + Apotea. Non-comedogenic single-source – not used. Unisex = supplier.")

# ---------------------------------------------------------------- 4 American Crew Boost Powder 20g
item("Haircare", "7501015946879", "American Crew Boost Powder 20g", AC, "Men", "21.49", 3,
     "Hair Powder", "20", "g", "hair-powder", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Hair Powder", "Volume", "Matte Finish", "Styling"],
     ("American Crew Boost Powder 20g – Men's Volumising Hair Powder",
      "Shop American Crew Boost Powder 20g for men. A volumising styling powder that gives root lift, flexible hold and a matte, no-shine finish. Free UK delivery"),
     "Instant lift at the roots – a weightless styling powder with flexible hold and a matte finish.",
     "American Crew Boost Powder 20g is a men's volumising styling powder that gives flat hair anti-gravity lift in seconds. "
     "Sprinkled onto dry hair and worked into the roots, it builds volume and texture with a flexible hold and a completely matte, no-shine finish. "
     "Silica silylate is the powder's secret: it thickens the feel of the hair and holds the shape without stiffness. This is the larger 20g size of the classic Boost Powder.",
     [keys("<strong>Silica silylate:</strong> gives flexible hold and makes hair feel thicker"),
      how("Tap the container a few times to loosen the powder.",
          "Pour a small amount into your hand and sprinkle lightly and evenly over dry hair.",
          "Work it into the roots with your fingers for lift and separation. Combine with other styling products if you like.")],
     [("Brand", AC), ("Product Name", "Boost Powder"), ("Product Type", "Volumising hair powder"), ("Size", "20g / 0.7 oz"),
      ("Gender", "Men"), ("Hold / Shine", "Flexible hold · Matte, no shine"), ("Best For", "Adding volume and texture to flat hair; everyday styling")],
     [("Volume on demand", "lifts flat roots in seconds without heavy product."),
      ("Matte, natural look", "no shine and no wet look – just texture."),
      ("Flexible, not stiff", "hold that lets you move and rework your hair."),
      ("Bigger size", "20g lasts longer than the 10g original, as only a little is needed each time.")],
     [("Do I use it on wet or dry hair?", "On dry hair. Sprinkle a little over the roots and work it in with your fingers for lift."),
      ("Will it make my hair shiny?", "No – it gives a matte, no-shine finish."),
      ("Is it different from the 10g Boost Powder?", "It is the same Boost Powder formula and directions, just in a larger 20g size.")],
     "done",
     "EAN 7501015946879 matched brand site (0.7 oz SKU) + Superdrug marketplace + Apotea (750 = Mexican registration; same formula as 10g). 20g size: brand (0.7 oz) + Chemist Warehouse + Apotea. Facts: brand + Chemist Warehouse + Apotea + Superdrug – volume/lift, matte no shine, flexible hold, silica silylate role (brand + Chemist Warehouse), INCI, how-to on dry hair. Hair-type claims single-source – not used. Men = supplier + brand.")

# ---------------------------------------------------------------- 5 American Crew Classic Boost Powder 10g
item("Haircare", "0738678250013", "American Crew Classic Boost Powder 10g", AC, "Men", "22.99", 5,
     "Hair Powder", "10", "g", "hair-powder", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Hair Powder", "Root Lift", "Matte", "Classic"],
     ("American Crew Classic Boost Powder 10g – Men's Root Lift Powder",
      "Shop American Crew Classic Boost Powder 10g for men. A pocket-size texturising powder for root lift and a matte finish with a light, flexible hold."),
     "Pocket-size root lift – a few taps of powder for texture, volume and a no-shine finish.",
     "American Crew Classic Boost Powder 10g is American Crew's men's volumising Boost Powder in a compact, take-anywhere size. "
     "A light sprinkle at the roots of dry hair creates lift and separation straight away, so flat styles look fuller and more textured. "
     "The finish stays matte with zero shine, and the flexible hold – thanks to silica silylate – lets you push your hair around and restyle it without crunch.",
     [keys("<strong>Silica silylate:</strong> builds flexible hold and a thicker feel"),
      how("Tap the puck a few times to loosen the powder.", "Sprinkle a small amount evenly over dry hair.",
          "Massage into the roots for volume and separation; layer with your usual styler if needed.")],
     [("Brand", AC), ("Product Name", "Classic Boost Powder"), ("Product Type", "Volumising hair powder"), ("Size", "10g / 0.3 oz"),
      ("Gender", "Men"), ("Hold / Shine", "Flexible hold · Matte"), ("Best For", "Quick volume on the go, travel and gym bags")],
     [("Small but mighty", "a little powder gives a lot of lift."),
      ("Restyle any time", "flexible hold means you can rework your hair through the day."),
      ("No-shine finish", "a natural, matte texture rather than a slick look."),
      ("Fits in a pocket", "the compact 10g size is easy to carry.")],
     [("How much should I use?", "Very little – a light sprinkle over the roots of dry hair is usually enough. Add more only if you want extra lift."),
      ("Can I use it with other styling products?", "Yes – it can be combined with creams or other stylers to add volume and texture."),
      ("Is 'Classic Boost Powder' the same as Boost Powder?", "Yes – retailers use both names for the same American Crew Boost Powder; this is the 10g size.")],
     "done",
     "EAN 0738678250013 matched brand site (0.3 oz, barcode 738678250013) + Superdrug marketplace + Apotea. 'Classic' = same product as Boost Powder (Superdrug/Tommy Guns vs brand naming). 10g: brand + Superdrug + Apotea + LookFantastic title. Finish/hold/INCI/silica silylate/how-to: brand + Apotea (+ Chemist Warehouse for formula). Men = supplier + brand.")

# ---------------------------------------------------------------- 6 bareMinerals Complexion Rescue Luminizer Pink Pearl
item("Makeup", "0194248097585", "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml - Pink Pearl", BM, "Unisex", "15.99", 5,
     "Luminizer", "35", "ml", "luminizer", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Highlighter", "Luminizer", "Complexion Rescue", "SPF20", "Vegan"],
     ("bareMinerals Complexion Rescue All Over Luminizer 35ml – Pink Pearl",
      "Shop bareMinerals Complexion Rescue All Over Luminizer Mineral SPF20 35ml in Pink Pearl: an ultra-radiant skin tint and highlighter with hyaluronic acid."),
     "A pearly pink glow in one squeeze – highlighter, skin tint and moisturiser with mineral SPF 20.",
     "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml in Pink Pearl is a limited-edition multi-tasker that works as a glowing highlighter, a sheer skin tint and a moisturiser. "
     "Its customised pearl blend gives sheer-to-light coverage with an ultra-radiant finish, and the Pink Pearl shade brings a soft pink sheen to the complexion. "
     "Vegan hyaluronic acid and sugar care for the skin while it glows, and titanium dioxide provides mineral SPF 20. It suits all skin types, including sensitive skin.",
     [keys("<strong>Hyaluronic acid (vegan):</strong> smooths and hydrates",
           "<strong>Sugar:</strong> helps protect skin from everyday pollutants",
           "<strong>Customised pearl blend:</strong> creates the instant radiance",
           "<strong>Titanium dioxide:</strong> mineral SPF 20"),
      how("Squeeze a pea-sized amount onto your fingertips.",
          "Blend over the face for an all-over glow, or mix with or wear under foundation for a softer effect.",
          "Press a little extra onto the cheekbones and high points to highlight. If using a brush, finish by pressing in with your fingertips.")],
     [("Brand", BM), ("Product Name", "Complexion Rescue All-Over Luminizer Mineral SPF 20"), ("Shade", "Pink Pearl"),
      ("Volume", "35ml / 1.1 fl oz"), ("Gender", "Unisex"), ("Coverage / Finish", "Sheer to light · Ultra-radiant"),
      ("Best For", "Fresh, rosy glow for daytime; all skin types, including sensitive")],
     [("Soft pink radiance", "Pink Pearl adds a fresh, rosy luminosity to bare skin or over makeup."),
      ("One tube, three jobs", "highlight, tint and moisturise in a single step."),
      ("Skin-loving formula", "vegan, non-comedogenic and made with hyaluronic acid."),
      ("Collector's shade", "a limited-edition finish that is getting hard to find.")],
     [("How do I wear it as a highlighter?", "Press a little extra onto your cheekbones and other high points after blending it over the face, building up the glow gradually."),
      ("Is it suitable for sensitive skin?", "Yes – it is described as suitable for all skin types, including sensitive skin. Patch-test first if your skin reacts easily."),
      ("Can I wear it on its own?", "Yes – on its own it gives sheer-to-light coverage and an all-over glow; for more coverage, layer a tinted moisturiser or foundation over or under it.")],
     "done",
     "Supplier name says 'Tinted Moisturiser' – official product is 'Complexion Rescue All-Over Luminizer Mineral SPF 20' (titled as the 13/12 b1 Champagne draft). EAN 0194248097585 = Pink Pearl on Superdrug marketplace only (shade name confirmed by bareminerals.com + LookFantastic + Cult Beauty). Limited edition, discontinued/sold out at most retailers. Facts: bareminerals.com + Boots IE + Ulta + Mecca + John Lewis + LookFantastic – multi-use highlighter/tint/moisturiser, sheer-light, ultra-radiant, mineral SPF20 TiO2 (not 'broad spectrum'), hyaluronic acid, sugar, pearl blend, how-to, all skin types incl. sensitive, vegan, non-comedogenic (brand + Escentual), 35ml. Hydration % claims not used (panel sizes conflict). Shade tone only from the name. Body use not claimed. Unisex = supplier.")

# ---------------------------------------------------------------- 7 bareMinerals Complexion Rescue Luminizer Rose Gold
item("Makeup", "0194248097608", "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml - Rose Gold", BM, "Unisex", "15.99", 5,
     "Luminizer", "35", "ml", "luminizer", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Highlighter", "Luminizer", "Complexion Rescue", "Mineral SPF", "Cruelty Free"],
     ("bareMinerals Complexion Rescue Luminizer SPF20 35ml – Rose Gold",
      "Shop bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml in Rose Gold. A vegan glow-boosting tint and highlighter for all skin types, with SPF."),
     "Warm rose-gold luminosity with a sheer, hydrating tint – highlight and glow with mineral SPF 20.",
     "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml in Rose Gold is a sheer, hydrating luminizer that doubles as a skin tint and moisturiser, from a limited-edition shade collection. "
     "Blended all over, the Rose Gold shade leaves skin with a rose-gold sheen and an ultra-radiant finish; pressed onto the cheekbones it becomes a targeted highlight. "
     "Hyaluronic acid keeps skin hydrated and smooth, sugar helps defend it against pollutants, and titanium dioxide gives a mineral SPF 20 – all in a vegan, cruelty-free formula for every skin type.",
     [keys("<strong>Hyaluronic acid:</strong> helps hydrate and smooth the skin",
           "<strong>Sugar:</strong> helps shield skin from pollutants",
           "<strong>Pearl blend:</strong> gives the luminous, light-catching finish",
           "<strong>Titanium dioxide:</strong> mineral SPF 20"),
      how("Warm a pea-sized amount between your fingertips.",
          "Smooth it over bare skin for a glowing tint, or mix it into your foundation.",
          "Build intensity where you want more light by pressing on extra product.")],
     [("Brand", BM), ("Product Name", "Complexion Rescue All-Over Luminizer Mineral SPF 20"), ("Shade", "Rose Gold"),
      ("Volume", "35ml / 1.1 fl oz"), ("Gender", "Unisex"), ("Coverage / Finish", "Sheer to light · Radiant glow"),
      ("Best For", "Evening glow and special occasions; all skin types")],
     [("Rose-gold warmth", "a flattering warm glow for evenings and events."),
      ("Customisable", "sheer all over, subtle mixed into foundation, or bold on the cheekbones."),
      ("Hydrating glow", "hyaluronic acid keeps skin comfortable rather than dry."),
      ("Clean conscience", "vegan, cruelty-free and paraben-free.")],
     [("Can I mix it with my foundation?", "Yes – mixing it into foundation (or applying it underneath) gives a softer, all-over radiance."),
      ("Does it replace sunscreen?", "It contains mineral SPF 20 from titanium dioxide, which adds everyday protection; for long periods in the sun, use a dedicated sunscreen as well."),
      ("Is it vegan?", "Yes – the formula is vegan, and bareMinerals is cruelty-free.")],
     "done",
     "Supplier name says 'Tinted Moisturiser' – official product is 'Complexion Rescue All-Over Luminizer Mineral SPF 20'. EAN 0194248097608 = Rose Gold on Superdrug marketplace only (shade name confirmed by Superdrug + Lyko + Cult Beauty + Escentual + John Lewis). Limited edition, discontinued/sold out at most retailers. Facts: bareminerals.com + Boots IE + Ulta + Mecca + John Lewis + Lyko – highlighter/tint/moisturiser, sheer-light, radiant, mineral SPF20 TiO2 (not 'broad spectrum'), hyaluronic acid, sugar, pearl blend, how-to, all skin types, vegan, cruelty-free (Ulta + Mecca + Escentual), paraben-free (John Lewis + Escentual), 35ml. Shade tone only from the name. Unisex = supplier.")

# ---------------------------------------------------------------- 8 Agent Provocateur Compact Mirror in Pouch
item("Bath & Body", "5050456010493", "Agent Provocateur Compact Mirror in Pouch", AP, "Unisex", "18.49", 5,
     "Mirror", "", "", "compact-mirror", GPC["personal-care"], {},
     [AP, "Unisex", "Bath & Body", "Compact Mirror", "Pocket Mirror", "Beauty Accessories", "Gift"],
     ("Agent Provocateur Compact Mirror in Pouch – Pocket Mirror",
      "Shop the Agent Provocateur Compact Mirror in Pouch: a pocket-size handbag mirror that comes in its own protective pouch. A chic little gift for her or him."),
     "A designer touch for your handbag – a compact mirror from Agent Provocateur, kept safe in its own pouch.",
     "The Agent Provocateur Compact Mirror in Pouch is a pocket-size compact mirror from the London lingerie and fragrance house, supplied with a protective pouch. "
     "Small enough to slip into a clutch, handbag or make-up bag, it is ready for quick lipstick checks and touch-ups wherever you are, while the pouch helps keep the mirror protected from scratches in your bag. "
     "It makes an easy, stylish gift or stocking filler for anyone who loves the brand.",
     [("What's Inside", ul(["Agent Provocateur compact mirror", "Protective pouch"])),
      how("Open the compact for touch-ups on the go.", "Store it in its pouch to help protect the mirror when not in use.")],
     [("Brand", AP), ("Product Name", "Compact Mirror in Pouch"), ("Product Type", "Compact / pocket mirror"),
      ("Contents", "1 compact mirror + pouch"), ("Gender", "Unisex"), ("Best For", "Handbags, travel and make-up touch-ups; gifting")],
     [("Designer detail", "a little piece of Agent Provocateur to carry every day."),
      ("Handbag-friendly", "compact enough for clutches, pockets and make-up bags."),
      ("Protected", "the pouch helps keep the mirror scratch-free."),
      ("Easy gift", "a stylish stocking filler or add-on present.")],
     [("Does it come with a case?", "Yes – the compact mirror is supplied in its own pouch to help protect it."),
      ("Is it small enough for an evening bag?", "Yes – it is a compact, pocket-size mirror designed to be carried in a handbag or clutch."),
      ("Would it make a good gift?", "Yes – it is a simple, stylish accessory from a luxury brand, ideal as a stocking filler or alongside an Agent Provocateur fragrance.")],
     "needs-review",
     "NEEDS REVIEW: very little published – EAN 5050456010493 matched Superdrug (marketplace) + OnBuy; 'compact mirror in protective pouch' Superdrug + OnBuy + Cosmetify. Colour, material, size and whether it is dual-sided/magnifying (OnBuy only) are unconfirmed – please add from the item/box (photos will help). Gender: supplier Unisex (no source states one). Taxonomy Compact & Pocket Mirrors.")

# ---------------------------------------------------------------- 9 Aramis Intuition Shower Gel 200ml
item("Bath & Body", "0022548445624", "Aramis Intuition Shower Gel 200ml", AR, "Men", "26.99", 5,
     "Shower Gel", "200", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [AR, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Intuition", "Fragranced"],
     ("Aramis Intuition Shower Gel 200ml – Men's Fragranced Body Wash",
      "Shop Aramis Intuition Shower Gel 200ml for men, scented with Aramis Intuition Eau de Parfum: grapefruit, lavender and vetiver. Free UK delivery over £40."),
     "Start the day with Intuition – a men's shower gel with fresh grapefruit, lavender and a woody vetiver trail.",
     "Aramis Intuition Shower Gel 200ml is a men's body wash infused with the scent of Aramis Intuition Eau de Parfum, the house's woody, green neo-fougère launched in 2025. "
     "It lathers up on wet skin to cleanse, releasing a bright burst of grapefruit, an aromatic lavender heart and a dry, woody vetiver base. "
     "Used on its own it leaves a subtle trace of the fragrance; worn before the eau de parfum it builds a fuller, longer-lasting scent.",
     [("Scent", ul(["<strong>Fresh:</strong> grapefruit", "<strong>Aromatic:</strong> lavender", "<strong>Woody:</strong> vetiver"])),
      how("Apply to wet skin.", "Massage into a lather.", "Rinse thoroughly.")],
     [("Brand", AR), ("Product Name", "Intuition Shower Gel"), ("Product Type", "Fragranced shower gel"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Fougère"),
      ("Best For", "Daily showers; layering with Aramis Intuition Eau de Parfum")],
     [("Signature scent, from the shower", "the Intuition fragrance worked into an everyday body wash."),
      ("Layer for longevity", "use it before the eau de parfum to build a fuller scent."),
      ("Fresh start", "bright grapefruit and lavender make mornings feel awake."),
      ("Grooming gift", "an easy present for an Aramis fan, alone or with the fragrance.")],
     [("Does it smell like Aramis Intuition Eau de Parfum?", "Yes – it is infused with the scent of Aramis Intuition Eau de Parfum, with grapefruit, lavender and vetiver."),
      ("Is this the same as Intuition Intense shower gel?", "No – this is the original Intuition shower gel. Intuition Intense is a separate, deeper fragrance with its own shower gel."),
      ("Can I use it every day?", "Yes – apply to wet skin, lather and rinse, as part of your daily shower.")],
     "done",
     "EAN 0022548445624 matched Dis-Chem ('Aramis Intuition EDP Shower Gel 200ml') – single EAN source. Product/size/men/how-to: Notino UK (infused with Intuition EDP) + Parfumdreams. Intuition EDP 2025, woody green neo-fougère: The Perfume Shop + NST Perfume. Scent grapefruit/lavender/vetiver: Parfumdreams (gel) + NST. Not the Intuition Intense gel (M&S – different notes). New Aramis brand collection created (740711268692). Men = supplier + Notino.")

write_outputs()
