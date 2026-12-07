import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(t, h, b): return ("Fragrance Notes", kd([("Top", t), ("Heart", h), ("Base", b)]))

MIST_HOW = ("How to Use", ul(["Hold about 15–20cm from the body and mist over clean, dry skin.",
                              "Spritz after a bath or shower, and refresh through the day whenever you like.",
                              "Avoid the eyes and any irritated or broken skin."]))
FIZZ_HOW = ("How to Use", ul(["Run a warm bath and drop in one fizzer.",
                              "Let it fizz and dissolve, then relax and enjoy the scent.",
                              "Avoid contact with the eyes; if this happens, rinse with clean warm water. Stop use if irritation occurs."]))
ROLL_HOW = ("How to Use", ul(["Apply to clean, dry underarms once a day.",
                              "Let it dry for a moment before dressing.",
                              "Do not use on broken or irritated skin."]))

# 1 Armaf Odyssey Wild One Body Spray 200ml
item("6294015190694", "Armaf Odyssey Wild One Body Spray 200ml", "Armaf", "Men", "13.99", 4, "Body Spray", "200", "ml",
     "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Spicy", "Woody", "Fresh"], "fragrance": ["Spicy", "Woody", "Citrus"]},
     ["Armaf", "Men", "Bath & Body", "Body Spray", "Odyssey", "Wild One", "Spicy Woody"],
     ("Armaf Odyssey Wild One Body Spray 200ml – Men's Spicy Woody",
      "Shop Armaf Odyssey Wild One Body Spray 200ml for men. A fresh spicy woody scent with pepper, mint, lavender and sandalwood. Free UK delivery over £40."),
     "A fresh, spicy woody scent for men – peppery citrus and cool mint over lavender and ginger, settling on sandalwood and cedar.",
     "Armaf Odyssey Wild One Body Spray 200ml is a men's perfumed body spray with the bold, outdoorsy character of the Odyssey Wild One scent. "
     "It opens with a sharp, invigorating burst of pepper, bergamot, lemon and mint, then turns aromatic and warmer as lavender, vetiver, ginger and pink pepper come through. "
     "The dry-down is smooth and woody – sandalwood, cedar, patchouli and elemi wrapped in soft musk – so the 'wild' in the name comes from that untamed spice and green freshness rather than heaviness. "
     "A generous all-over spray, it is an easy way to wear the scent every day.",
     [notes("Pepper, Bergamot, Lemon, Mint", "Lavender, Vetiver, Ginger, Pink Pepper", "Sandalwood, Patchouli, Elemi, Cedar, Musk"),
      ("How to Use", ul(["Hold the can about 15–20cm from the body.",
                         "Spray over clean, dry skin – chest, neck and arms – and let it dry before dressing.",
                         "Avoid the eyes and any irritated or broken skin."]))],
     [("Brand", "Armaf"), ("Product Name", "Odyssey Wild One"), ("Product Type", "Perfumed body spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Spicy · Woody · Fresh"),
      ("Best For", "Everyday wear, after the gym and casual weekends; spring and summer")],
     [("Fresh with a kick", "pepper and mint give a lively, wide-awake start that feels clean rather than sweet."),
      ("Big 200ml can", "plenty to spray freely from head to toe, at a very friendly price."),
      ("Layers with the Eau de Parfum", "the notes match Odyssey Wild One, so it works as a light base before the perfume."),
      ("A simple add-on gift", "an easy stocking filler for anyone who already likes the Odyssey range.")],
     [("What does Odyssey Wild One smell like?", "Crisp and spicy at first, like cracked pepper and lemon with a cool mint edge, then herbal lavender and ginger, drying down to warm, clean woods."),
      ("Is it a deodorant?", "No. It is a perfumed body spray designed to scent the skin, not an antiperspirant, so use your usual deodorant as well."),
      ("When is it best to wear?", "Its fresh, peppery character shines in warmer weather and after the gym or a shower – spray it on in the morning and top up whenever you want a lift.")],
     "done",
     "EAN 6294015190694 matched on Superdrug marketplace ('ARMAF Odyssey Wild One Perfumed Body Spray 200ml', men's body sprays, now unavailable); Cosmetify + Rackhams list the 200ml perfumed body spray; FragranceNet 6.7 oz for men. Notes agreed by Superdrug, Rackhams (spray) + Parfumo, Scento, IntenseOud (scent) – identical to EDP. Family spicy woody (Parfumo, Scento). Not a deodorant (IntenseOud sells a separate 'Gold Edition Deodorant'). Launch 2023 Parfumo only – not stated. Duo pack (15706691010900, DRAFT) is a separate listing. Men.")

# 2 Baylis & Harding Jasmine & Apple Blossom Antibacterial Hand Wash 500ml
item("0017854064836", "Baylis & Harding Jasmine & Apple Blossom Antibacterial Hand Wash 500ml", "Baylis & Harding", "Unisex",
     "12.99", 5, "Hand Wash", "500", "ml", "hand-soap", GPC["body-wash"],
     {"age-group": ["Adults"], "product-form": ["Liquid"], "fragrance": ["Jasmine", "Floral"]},
     ["Baylis & Harding", "Unisex", "Bath & Body", "Hand Wash", "Antibacterial", "Signature Collection", "Jasmine & Apple Blossom", "Vegan"],
     ("Baylis & Harding Jasmine & Apple Blossom Antibacterial Hand Wash 500ml",
      "Shop Baylis & Harding Jasmine & Apple Blossom Antibacterial Hand Wash 500ml. A fresh floral vegan hand wash that kills 99.9% of bacteria. Made in the UK."),
     "A fresh, floral antibacterial hand wash with the delicate scent of jasmine and apple blossom.",
     "Baylis & Harding Jasmine & Apple Blossom Antibacterial Hand Wash 500ml is a unisex liquid hand wash from the Signature Collection, made in the UK. "
     "Its antibacterial formula kills 99.9% of bacteria while leaving hands lightly scented with a fresh, sophisticated floral – soft jasmine brightened by the crisp sweetness of apple blossom. "
     "The 500ml pump bottle sits neatly by the kitchen or bathroom sink, and the formula is suitable for vegans.",
     [("Key Features", ul(["Antibacterial – kills 99.9% of bacteria.",
                           "Fresh floral jasmine and apple blossom fragrance.",
                           "Registered with The Vegan Society.",
                           "Made in the UK; recyclable bottle (remove the pump before recycling)."])),
      ("How to Use", ul(["Pump a little onto wet hands.", "Lather well, then rinse.",
                         "Avoid contact with the eyes; if this happens, rinse with clean warm water. Stop use if irritation occurs.",
                         "Avoid contact with natural stone and stainless steel surfaces."]))],
     [("Brand", "Baylis & Harding"), ("Product Name", "Signature Collection Jasmine & Apple Blossom Antibacterial Hand Wash"),
      ("Product Type", "Antibacterial liquid hand wash"), ("Volume", "500ml"), ("Gender", "Unisex"),
      ("Scent", "Fresh · Floral"), ("Best For", "Everyday handwashing in the kitchen, bathroom or guest cloakroom; all year")],
     [("Clean and fragranced", "antibacterial cleansing with a pretty floral scent, so washing your hands feels like a small treat."),
      ("Big pump bottle", "500ml lasts a busy household well and looks smart by the sink."),
      ("Vegan and UK-made", "registered with The Vegan Society and made in the UK."),
      ("Easy gift or home top-up", "a stylish, useful extra for a new home or guest bathroom.")],
     [("What does Jasmine & Apple Blossom smell like?", "Light and fresh – soft white jasmine with the crisp, slightly sweet note of apple blossom, more like a spring garden than a strong perfume."),
      ("Does it really kill bacteria?", "Yes. It is an antibacterial hand wash that kills 99.9% of bacteria when used as directed – lather well and rinse."),
      ("Is it vegan?", "Yes. It is registered with The Vegan Society, so it contains no animal-derived ingredients.")],
     "done",
     "EAN 0017854064836 matched on Superdrug ('Baylis & Harding Signature Antibacterial Hand Wash 500ml', jasmine & apple blossom, discontinued online). Boots, Sainsbury's, Morrisons and baylisandharding.com list the 500ml. Antibacterial 99.9%, vegan, made in UK, pump bottle recyclable/pump not: 2–3 sources each (Boots, Sainsbury's, Morrisons). Paraben-free NOT claimed (old formula on Superdrug lists parabens). Scent kept to 'fresh floral jasmine & apple blossom' (note lists differ between retailers). Unisex. Taxonomy Liquid Hand Soap hb-3-2-1-8 (no target-gender attribute).")

# 3 Baylis & Harding Jojoba, Vanilla & Almond Oil 3 bath fizzers 120g
item("0017854110175", "Baylis & Harding Jojoba, Vanilla & Almond Oil Bath Fizzer Gift Set 3 x 120g", "Baylis & Harding", "Unisex",
     "18.99", 2, "Bath Bomb", "120", "g", "bath-bomb", GPC["body-wash"],
     {"age-group": ["Adults"], "fragrance": ["Vanilla"]},
     ["Baylis & Harding", "Unisex", "Bath & Body", "Bath Bombs", "Gift Set", "Jojoba Vanilla & Almond Oil", "Vegan"],
     ("Baylis & Harding Jojoba, Vanilla & Almond Oil Bath Fizzer Set 3 x 120g",
      "Shop the Baylis & Harding Jojoba, Vanilla & Almond Oil bath fizzer gift set: three 120g fizzers with a soft vanilla scent. Free UK delivery over £40."),
     "Three softly scented bath fizzers with the warm, comforting Jojoba, Vanilla & Almond Oil fragrance – a ready-made pamper gift.",
     "The Baylis & Harding Jojoba, Vanilla & Almond Oil Bath Fizzer Gift Set 3 x 120g is a unisex bath gift set of three individually wrapped fizzers, each 120g. "
     "Dropped into a warm bath, each one fizzes away and fills the bathroom with the range's delicate, comforting scent – creamy vanilla with a soft, nutty almond warmth. "
     "The set is suitable for vegans, not tested on animals, and its outer packaging is plastic-free and fully recyclable, so it makes a thoughtful gift that is ready to give.",
     [("What's Inside", ul(["3 individually wrapped bath fizzers, 120g each (360g in total)."])),
      ("Key Features", ul(["Jojoba, Vanilla & Almond Oil fragrance from Baylis & Harding's Signature Collection.",
                           "Suitable for vegans and not tested on animals.",
                           "Plastic-free outer packaging that is 100% recyclable."])),
      FIZZ_HOW],
     [("Brand", "Baylis & Harding"), ("Product Name", "Jojoba, Vanilla & Almond Oil Bath Fizzer Gift Set"),
      ("Product Type", "Bath fizzer gift set"), ("Contents", "3 x 120g fizzers"), ("Gender", "Unisex"),
      ("Scent", "Soft · Sweet · Vanilla"), ("Best For", "Relaxing evening baths, birthdays, Christmas and Mother's Day")],
     [("Three baths of me-time", "each fizzer is wrapped on its own, so you can enjoy them one at a time."),
      ("Cosy, gentle scent", "the soft vanilla-almond fragrance is calming rather than overpowering."),
      ("Gift-ready", "arrives as a presented set, so there is no need to wrap extras."),
      ("Kinder packaging", "vegan, not tested on animals, with plastic-free recyclable outer packaging.")],
     [("What does Jojoba, Vanilla & Almond Oil smell like?", "Soft, warm and comforting – sweet vanilla with a gentle, nutty almond note, like a cosy bakery-meets-spa scent rather than a sugary one."),
      ("How many baths will I get?", "Three: the set contains three 120g fizzers, and you use one per bath."),
      ("Is it a good gift?", "Yes. It is presented as a gift set with each fizzer individually wrapped, which makes it an easy present for birthdays, Christmas or a thank-you.")],
     "done",
     "Barcode not matched online. Cosmetify lists the exact supplier name (3 x 120g, individually wrapped, heart-shaped keepsake box); Tesco, Boots, Rowlands, Next, Trolley sell the same scent as 'Luxury Bath Bomb Heart Trio Gift Set' 3 x 120g. 3 x 120g individually wrapped, vegan / not tested on animals, plastic-free recyclable outer: 3+ sources (Boots, Rowlands, Next). 'Heart-shaped' NOT written (supplier name doesn't say it) – check box. Jojoba/almond oil/vitamin E NOT claimed as ingredients (Boots INCI has none – range name only). Unisex. Taxonomy Bath Bombs hb-3-2-1-11 (no target-gender).")

# 4 Baylis & Harding Signature Sweet Mandarin & Grapefruit 4 x Bath Bomb 125g
item("0017854109698", "Baylis & Harding Sweet Mandarin & Grapefruit Bath Bomb Gift Set 4 x 125g", "Baylis & Harding", "Unisex",
     "18.49", 2, "Bath Bomb", "125", "g", "bath-bomb", GPC["body-wash"],
     {"age-group": ["Adults"], "fragrance": ["Citrus"]},
     ["Baylis & Harding", "Unisex", "Bath & Body", "Bath Bombs", "Gift Set", "Signature Collection", "Sweet Mandarin & Grapefruit", "Vegan"],
     ("Baylis & Harding Sweet Mandarin & Grapefruit Bath Bomb Set 4 x 125g",
      "Shop the Baylis & Harding Sweet Mandarin & Grapefruit bath bomb gift set of four. Zesty citrus with soft jasmine for an uplifting soak. Free UK delivery."),
     "A zesty, uplifting bath bomb set – sweet mandarin, grapefruit and lemon softened by jasmine and orange.",
     "The Baylis & Harding Signature Sweet Mandarin & Grapefruit Bath Bomb Gift Set 4 x 125g is a unisex set of four individually wrapped bath bombs from the Signature Collection. "
     "Each one fizzes into a warm bath with a bright, juicy burst of sweet mandarin, grapefruit and lemon, before a softer floral heart of jasmine and orange rounds the scent off – "
     "a cheerful, energising soak rather than a sleepy one. The set is suitable for vegans and comes in recyclable packaging.",
     [("What's Inside", ul(["4 individually wrapped bath bombs, 125g each."])),
      ("Scent", ul(["Zesty citrus: sweet mandarin, grapefruit and lemon.", "Softened by jasmine and orange."])),
      ("Key Features", ul(["Signature Collection Sweet Mandarin & Grapefruit fragrance.", "Suitable for vegans.",
                           "Recyclable outer packaging."])),
      FIZZ_HOW],
     [("Brand", "Baylis & Harding"), ("Product Name", "Signature Collection Sweet Mandarin & Grapefruit Bath Bomb Gift Set"),
      ("Product Type", "Bath bomb gift set"), ("Contents", "4 x 125g bath bombs"), ("Gender", "Unisex"),
      ("Scent", "Citrus · Fresh · Floral"), ("Best For", "Uplifting baths, Secret Santa and birthday gifts; all year")],
     [("A sunny pick-me-up", "bright mandarin and grapefruit make bath time feel fresh and energising."),
      ("Four baths in one box", "each bomb is wrapped separately so the scent stays fresh until you use it."),
      ("Easy to give", "a ready-made gift set for friends, colleagues or teachers."),
      ("Vegan-friendly", "suitable for vegans, with recyclable packaging.")],
     [("What does Sweet Mandarin & Grapefruit smell like?", "Fresh and fruity, like peeling a juicy mandarin next to a sharp grapefruit, with a soft floral jasmine note underneath."),
      ("Are the bath bombs wrapped separately?", "Yes. Each of the four bath bombs is individually wrapped, so you can use them one at a time."),
      ("Will it make me feel relaxed or energised?", "It is more uplifting than sleepy – the citrus scent is great for a refreshing soak after a long day or before a night out.")],
     "needs-review",
     "needs-review: PACK WEIGHT – supplier says 4 x 125g; brand site 'Luxury Bath Bomb Gift Set' BH22MG4BF (MG = Mandarin & Grapefruit prefix) says four 120g fizzers; Cosmetify title 4 x 125g but its text says six 45g. Title kept to supplier 4 x 125g – check pack and correct title/description if 120g. Barcode not matched online. Scent mandarin, grapefruit, lemon + jasmine, orange: Ocado, Cosmetify, Essentials Hub. Individually wrapped: brand site + Medino. Vegan + recyclable packaging: Ocado, Medino. Made in UK NOT claimed (Ocado 3-pack origin China). Unisex. Taxonomy Bath Bombs hb-3-2-1-11.")

# 5 Baylis & Harding Wild Fig & Pomegranate 3 x 100g
item("0017854110281", "Baylis & Harding Wild Fig & Pomegranate Bath Fizzer Gift Set 3 x 100g", "Baylis & Harding", "Unisex",
     "17.99", 2, "Bath Bomb", "100", "g", "bath-bomb", GPC["body-wash"],
     {"age-group": ["Adults"], "fragrance": ["Fruity"]},
     ["Baylis & Harding", "Unisex", "Bath & Body", "Bath Bombs", "Gift Set", "Wild Fig & Pomegranate", "Vegan"],
     ("Baylis & Harding Wild Fig & Pomegranate Bath Fizzer Set 3 x 100g",
      "Shop the Baylis & Harding Wild Fig & Pomegranate bath fizzer gift set: three 100g fizzers with a rich, fruity scent. Free UK delivery over £40."),
     "Three rich, fruity bath fizzers scented with ripe fig and juicy pomegranate – a little luxury for a slow, warm soak.",
     "The Baylis & Harding Wild Fig & Pomegranate Bath Fizzer Gift Set 3 x 100g is a unisex luxury gift set of three individually wrapped fizzers, each 100g. "
     "As each one dissolves in a warm bath it releases a deep, fruity fragrance of ripe wild fig and juicy pomegranate – richer and more grown-up than a typical sweet bath bomb, "
     "and lovely on darker evenings. The fizzers are vegan and not tested on animals, and the outer packaging is plastic-free and fully recyclable.",
     [("What's Inside", ul(["3 individually wrapped bath fizzers, 100g each."])),
      ("Key Ingredients", ul(["Sodium bicarbonate and citric acid – create the fizz.", "Glycerin.", "Wild Fig & Pomegranate fragrance."])),
      ("Key Features", ul(["Suitable for vegans and not tested on animals.", "Plastic-free outer packaging that is 100% recyclable."])),
      FIZZ_HOW],
     [("Brand", "Baylis & Harding"), ("Product Name", "Wild Fig & Pomegranate Luxury Bath Fizzer Gift Set"),
      ("Product Type", "Bath fizzer gift set"), ("Contents", "3 x 100g fizzers"), ("Gender", "Unisex"),
      ("Scent", "Fruity · Rich · Sweet"), ("Best For", "Evening baths, Christmas and birthday gifts; autumn and winter")],
     [("Rich, fruity scent", "fig and pomegranate feel indulgent and a little festive."),
      ("One for each night", "three separately wrapped fizzers mean three relaxing baths."),
      ("Ready to give", "a presented luxury gift set that needs no extra wrapping."),
      ("Thoughtful packaging", "vegan, not tested on animals, plastic-free recyclable outer.")],
     [("What does Wild Fig & Pomegranate smell like?", "Deep and juicy – soft, jammy fig with the bright, slightly tart sweetness of pomegranate, a warm fruity scent that suits cosy evenings."),
      ("How do I use the fizzers?", "Drop one fizzer into a warm bath and let it fizz and dissolve. Each fizzer is for one bath."),
      ("Is it the same as the Moonlight Fig set?", "No. Wild Fig & Pomegranate is its own fruity fragrance; Moonlight Fig is a different Baylis & Harding range.")],
     "done",
     "EAN 0017854110281 matched on Superdrug marketplace ('Baylis & Harding Wild Fig & Pomegranate Luxury Gift Set 3x', discontinued online). 3 x 100g individually wrapped: Next IE + brand site (BH22WF3FIZZERS 'Luxury Bath Fizzer Trio'); Cosmetify, Medino. Vegan/not tested on animals + plastic-free recyclable outer: Next, Medino. Ingredients agreed by Cosmetify + Medino. Box colour (Medino only) not stated. Unisex. Taxonomy Bath Bombs hb-3-2-1-11.")

# 6 Biotherm Lait Corporel Anti-Drying Body Milk 400ml
item("3367729117264", "Biotherm Lait Corporel Anti-Drying Body Milk 400ml", "Biotherm", "Unisex", "24.99", 3, "Body Milk", "400", "ml",
     "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     ["Biotherm", "Unisex", "Bath & Body", "Body Lotion", "Body Milk", "Lait Corporel", "Dry Skin", "Hydrating"],
     ("Biotherm Lait Corporel Anti-Drying Body Milk 400ml – Dry Skin",
      "Shop Biotherm Lait Corporel Anti-Drying Body Milk 400ml. A light, non-greasy body milk with Life Plankton for up to 48h hydration of dry skin."),
     "A light, fresh-scented body milk that sinks in fast and keeps dry skin comfortable for up to 48 hours.",
     "Biotherm Lait Corporel Anti-Drying Body Milk 400ml is a unisex body lotion for dry skin, from Biotherm's best-known body care line. "
     "Its fluid milk texture spreads easily, absorbs quickly and leaves no sticky or greasy feel, so you can dress straight away. "
     "Life Plankton™, Biotherm's signature thermal plankton extract, works with glycerin and vitamin E to provide up to 48 hours of hydration and help reduce flakiness, "
     "while citrus extracts give it the light, fresh citrus scent Lait Corporel is known for. The 400ml pump bottle makes it practical for all-over daily use.",
     [("Key Ingredients", ul(["<strong>Life Plankton™:</strong> Biotherm's thermal plankton extract.",
                              "<strong>Glycerin:</strong> draws in and holds moisture.",
                              "<strong>Vitamin E:</strong> helps care for dry skin.",
                              "<strong>Citrus extracts:</strong> give the light, fresh scent."])),
      ("Suits", ul(["Dry and normal skin on the body.", "Anyone who dislikes heavy, greasy body creams."])),
      ("How to Use", ul(["Apply daily to clean, dry skin, ideally after a shower.", "Massage in until absorbed, focusing on drier areas such as legs and elbows."]))],
     [("Brand", "Biotherm"), ("Product Name", "Lait Corporel Anti-Drying Body Milk"), ("Product Type", "Body milk / lotion"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry and normal skin"),
      ("Best For", "Daily after-shower moisturising; all year, especially in winter")],
     [("Light but effective", "a fluid milk that absorbs quickly with no sticky or greasy finish."),
      ("Long-lasting comfort", "up to 48 hours of hydration helps keep dry skin soft and less flaky."),
      ("Fresh citrus scent", "a clean, uplifting fragrance that makes the daily routine feel like a treat."),
      ("Value 400ml pump", "a big, easy-to-use bottle for all-over, everyday use.")],
     [("Is it good for very dry skin?", "It is designed for dry skin, giving up to 48 hours of hydration and helping to reduce flakiness, with a light texture rather than a thick cream."),
      ("Does it feel greasy?", "No. It is a light, fluid body milk that absorbs quickly and leaves no sticky or greasy film, so you can get dressed straight away."),
      ("Can men use it?", "Yes. It is a unisex body lotion with a fresh citrus scent, suitable for anyone with dry or normal skin.")],
     "done",
     "EAN 3367729117264 matched on vidal.fr ('Lait anti-desséchant' 400ml pump), caretobeauty ('Lait Corporel L'Original Anti-Drying Body Milk 400ml') and bezali; Look Fantastic + biotherm.com list it. Up to 48h hydration, Life Plankton, citrus extracts, light non-greasy texture, dry skin: 3 sources each. Vitamin E (bezali, biotherm.com), glycerin (caretobeauty, biotherm.com), reduces flakiness (bezali, caretobeauty). Sensitive skin, olive oil, % claims, 'no allergens' NOT used (single source). Unisex (main Biotherm range). Taxonomy Lotions & Moisturizers hb-3-2-9-10.")

# 7 Biotherm Deo Pure Roll-On Antiperspirant 75ml
item("3367729018981", "Biotherm Deo Pure Roll-On Antiperspirant 75ml", "Biotherm", "Women", "24.49", 3, "Deodorant Roll On", "75", "ml",
     "antiperspirant", GPC["personal-care"], {},
     ["Biotherm", "Women", "Bath & Body", "Antiperspirant", "Roll-On", "Deo Pure", "48h Protection", "Sensitive Skin"],
     ("Biotherm Deo Pure Roll-On Antiperspirant 75ml – Women's 48H",
      "Shop Biotherm Deo Pure Roll-On Antiperspirant 75ml. 48h protection with chamomile extract, suitable for sensitive skin and non-sticky. Free UK delivery."),
     "A gentle, non-sticky roll-on antiperspirant that gives 48-hour protection and suits even sensitive skin.",
     "Biotherm Deo Pure Roll-On Antiperspirant 75ml is a women's roll-on antiperspirant designed to keep underarms dry and fresh for 48 hours. "
     "Its fluid texture glides on through a wide roller ball and dries to a light, powdery feel, with no sticky film or residue. "
     "Aluminium chlorohydrate limits perspiration while silica helps absorb moisture, and soothing chamomile extract makes it comfortable for all skin types, including sensitive skin.",
     [("Key Ingredients", ul(["<strong>Aluminium chlorohydrate:</strong> the antiperspirant active that limits sweating.",
                              "<strong>Silica:</strong> helps absorb moisture for a dry feel.",
                              "<strong>Chamomile extract:</strong> chosen for its soothing properties."])),
      ("Suits", ul(["All skin types, including sensitive skin."])), ROLL_HOW],
     [("Brand", "Biotherm"), ("Product Name", "Deo Pure Roll-On Antiperspirant"), ("Product Type", "Roll-on antiperspirant"),
      ("Volume", "75ml"), ("Gender", "Women"), ("Protection", "48 hours"), ("Best For", "Everyday use, work and busy days; all year")],
     [("48-hour protection", "helps you stay dry and fresh from morning to night and beyond."),
      ("Comfortable on sensitive skin", "a gentle formula with chamomile extract, suitable for all skin types."),
      ("No sticky feel", "the fluid texture dries quickly to a light, powdery finish without residue."),
      ("Wide roller ball", "glides on smoothly and evenly.")],
     [("Is it a deodorant or an antiperspirant?", "It is an antiperspirant: it contains aluminium chlorohydrate to limit sweating as well as keeping you fresh, for up to 48 hours."),
      ("Is it suitable for sensitive skin?", "Yes. It is formulated for all skin types, including sensitive skin, and contains soothing chamomile extract."),
      ("Will it leave marks or feel sticky?", "It is designed to dry quickly with no sticky film and no residue, so it is comfortable to dress straight after applying.")],
     "done",
     "EAN 3367729018981 matched on easypara ('Deo Pure Roll-on Anti-transpirant 48H 75ml') and Redcare Pharmacie FR; Notino IE (discontinued) + Biotherm int. Original Deo Pure (not Invisible). 48h, sensitive skin, no sticky feel/no residue: 3–4 sources. Chamomile (Notino, Redcare), aluminium chlorohydrate (easypara INCI, Redcare), silica (easypara, Redcare, Notino). Alcohol-free (Notino, biotherm.com only, not on EAN pages) and 'no white marks' (brand only) NOT claimed. Plankton (current brand page) NOT claimed for this EAN. GENDER: supplier Women kept; no source markets it as women-only (main Biotherm range; Homme is the men's line) – owner may prefer Unisex. Taxonomy Anti-Perspirant hb-3-5-1.")

# 8 Biotherm Homme Day Control Deodorant Roll-On 75ml
item("3367729021028", "Biotherm Homme Day Control Deodorant Roll-On 75ml", "Biotherm", "Men", "24.99", 5, "Deodorant Roll On", "75", "ml",
     "antiperspirant", GPC["personal-care"], {},
     ["Biotherm", "Men", "Bath & Body", "Antiperspirant", "Roll-On", "Biotherm Homme", "Day Control", "48h Protection"],
     ("Biotherm Homme Day Control Deodorant Roll-On 75ml – Men's 48H",
      "Shop Biotherm Homme Day Control Deodorant Roll-On 75ml for men. An alcohol-free 48h antiperspirant roll-on with perlite and allantoin. Free UK delivery."),
     "A men's antiperspirant roll-on that keeps you dry and fresh for up to 48 hours, without alcohol or residue.",
     "Biotherm Homme Day Control Deodorant Roll-On 75ml is a men's roll-on antiperspirant from Biotherm Homme, made for long, active days. "
     "Despite the 'deodorant' name, it works as an antiperspirant: aluminium salts limit sweating for up to 48 hours, while perlite helps absorb moisture and allantoin soothes the skin. "
     "The alcohol-free formula suits all skin types, including sensitive skin, and is designed to leave no residue on skin or clothes.",
     [("Key Ingredients", ul(["<strong>Aluminium chlorohydrate:</strong> limits perspiration.",
                              "<strong>Perlite:</strong> a mineral that helps absorb moisture.",
                              "<strong>Allantoin:</strong> helps soothe the skin."])),
      ("Suits", ul(["All skin types, including sensitive skin.", "Men who want long-lasting dryness without alcohol."])), ROLL_HOW],
     [("Brand", "Biotherm"), ("Product Name", "Homme Day Control Deodorant Roll-On"), ("Product Type", "Roll-on antiperspirant"),
      ("Volume", "75ml"), ("Gender", "Men"), ("Protection", "Up to 48 hours"), ("Best For", "Work, sport and long days; all year")],
     [("Up to 48 hours of dryness", "built to keep going through long days, commutes and training."),
      ("Alcohol-free", "comfortable to use every day, including on sensitive skin."),
      ("Clean finish", "designed to leave no residue on skin or clothing."),
      ("Trusted men's skincare", "from Biotherm Homme's long-standing Day Control range.")],
     [("Is Day Control a deodorant or an antiperspirant?", "It is an antiperspirant roll-on. It contains aluminium chlorohydrate to reduce sweating and keeps you fresh for up to 48 hours."),
      ("Is this the 72-hour version?", "No. This is the 48-hour Day Control roll-on; the 72H version is a separate product with a different barcode."),
      ("Can I use it on sensitive skin?", "Yes. It is alcohol-free and suitable for all skin types, including sensitive skin, with soothing allantoin.")],
     "done",
     "EAN 3367729021028 matched on Galaxus, onlineshop-helgoland ('Biotherm Homme Day Control Deodorant Roll-on 75 ml') and samparfums ('Roll-On 48H'). 48h version (72H = EAN 3605540783023, different). Antiperspirant: Galaxus, samparfums, Notino UK + INCI. 48h: 5 sources. Alcohol-free + no residue: Galaxus, Helgoland. Sensitive skin: 4 sources. Perlite (Helgoland INCI, Notino), allantoin (Notino, samparfums). 'No white marks' (1 source) not claimed; scent not described. Men. Taxonomy Anti-Perspirant hb-3-5-1.")

# 9 Britney Spears Curious Fine Fragrance Mist 236ml
item("0719346621236", "Britney Spears Curious Fine Fragrance Mist 236ml", "Britney Spears", "Women", "16.49", 5, "Body Mist", "236", "ml",
     "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fruity", "Musky"], "fragrance": ["Floral", "Jasmine", "Vanilla"]},
     ["Britney Spears", "Women", "Bath & Body", "Body Mist", "Curious", "White Floral", "Fruity Floral"],
     ("Britney Spears Curious Fine Fragrance Mist 236ml – Women's Floral",
      "Shop Britney Spears Curious Fine Fragrance Mist 236ml for women. A white floral with magnolia, pear, tuberose, jasmine and vanilla musk. Free UK delivery."),
     "A soft, sensual white floral – sweet magnolia and pear over tuberose and jasmine, wrapped in vanilla musk.",
     "Britney Spears Curious Fine Fragrance Mist 236ml is a women's body mist carrying the iconic Curious fragrance in a light, all-over spray. "
     "It opens fresh and pretty with sweet magnolia, juicy pear and lotus, blossoms into a creamy white-floral heart of tuberose, jasmine and pink cyclamen, "
     "then settles into a warm, skin-soft base of vanilla-infused musk and woods. The mist gives a gentler veil of the scent than the Eau de Parfum – easy to spritz on after a shower or to refresh through the day.",
     [notes("Magnolia, Pear, Lotus", "Tuberose, Jasmine, Pink Cyclamen", "Musk, Vanilla, Woods"), MIST_HOW],
     [("Brand", "Britney Spears"), ("Product Name", "Curious"), ("Product Type", "Fine fragrance mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"),
      ("Best For", "Everyday wear, date nights and refreshing on the go; spring and summer")],
     [("A modern classic", "the much-loved Curious scent in a light, everyday format."),
      ("Soft and feminine", "creamy white flowers and vanilla musk feel romantic without being heavy."),
      ("Generous 236ml bottle", "plenty to mist freely over skin, morning and night."),
      ("Easy to layer", "wear it alone or under Curious Eau de Parfum for a longer-lasting trail.")],
     [("What does Britney Spears Curious smell like?", "Sweet and creamy – fresh magnolia and pear at first, then lush white flowers like tuberose and jasmine, finishing warm and soft with vanilla musk."),
      ("How is the mist different from Curious Eau de Parfum?", "It shares the Curious scent but is lighter, so it suits all-over spritzing and topping up during the day; layer it under the Eau de Parfum for more depth."),
      ("Is it a good gift?", "Yes. Curious is one of Britney's best-known fragrances, and the large mist is an affordable present for fans of soft, floral scents.")],
     "done",
     "EAN 0719346621236 matched only on weak sources (upcitemdb search title, aio.lv, eBay); name/size/form confirmed by Walmart ('Fine Fragrance Mist 8 fl oz / 236 ml') + Tesco; Justmylook 'Body Mist 236ml'. Notes agreed by Walmart, Tesco, Justmylook (mist pages); pink cyclamen Tesco + Justmylook. Family white floral (Walmart) / floral-musk (Tesco); fruity floral (Walmart, Cosmetify). Contains alcohol denat (Tesco). Women.")

# 10 Britney Spears Fantasy Fragrance Mist 236ml
item("0719346636933", "Britney Spears Fantasy Fragrance Mist 236ml", "Britney Spears", "Women", "15.99", 5, "Body Mist", "236", "ml",
     "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Fruity", "Floral", "Gourmand"], "fragrance": ["Fruity", "Floral"]},
     ["Britney Spears", "Women", "Bath & Body", "Body Mist", "Fantasy", "Fruity Floral", "Gourmand"],
     ("Britney Spears Fantasy Fragrance Mist 236ml – Women's Fruity Floral",
      "Shop Britney Spears Fantasy Fragrance Mist 236ml for women. A sweet fruity floral with red lychee, kiwi, cupcake accord and white chocolate orchid."),
     "A sweet, playful fruity floral – red lychee and kiwi, a cupcake accord and white chocolate orchid over soft musk.",
     "Britney Spears Fantasy Fragrance Mist 236ml is a women's body mist carrying Fantasy, the sweet, fun fragrance Britney launched in 2005. "
     "It opens juicy and bright with red lychee, golden quince and kiwi, then turns into the indulgent heart that made Fantasy famous – a cupcake accord, jasmine and white chocolate orchid – "
     "before drying down to a soft blend of musk, orris root and woods. As a mist it is lighter and airier than the Eau de Parfum, perfect for all-over spritzing.",
     [notes("Red Lychee, Golden Quince, Kiwi", "Cupcake Accord, Jasmine, White Chocolate Orchid", "Musk, Orris Root, Woods"), MIST_HOW],
     [("Brand", "Britney Spears"), ("Product Name", "Fantasy"), ("Product Type", "Fragrance mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Gourmand"),
      ("Best For", "Casual days, parties and sleepovers; autumn and winter")],
     [("Sweet treat scent", "cupcake and white chocolate notes make it irresistibly dessert-like."),
      ("Fun, fruity opening", "lychee and kiwi keep the sweetness fresh and playful."),
      ("Lighter, all-over wear", "the mist is perfect for a quick spritz head to toe."),
      ("A fan favourite since 2005", "an easy, affordable gift for anyone who loves Fantasy.")],
     [("What does Britney Spears Fantasy smell like?", "Like a fruity dessert – juicy lychee and kiwi at first, then a sweet cupcake and white chocolate heart, settling into soft, powdery musk."),
      ("Is it the same scent as Fantasy Eau de Parfum?", "It has the same Fantasy notes, but as a mist it is lighter and softer – ideal for all-over use or layering under the perfume."),
      ("Is it a good gift for a teenager?", "Yes. Its sweet, playful scent and large bottle make it a popular, affordable present for teens and young adults.")],
     "done",
     "EAN 0719346636933 matched only on weak sources (maznun.fashion, eBay UK 'Fantasy Fragrance Body Mist 235ml'); name/size confirmed by Walmart ('Fine Fragrance Mist 8 fl oz / 236 ml') + Tesco. Notes agreed by Walmart, Tesco, eBay, allbeauty (mist) + Notino EDP. Fruity floral (Notino, Tesco), gourmand Tesco only (supported by notes). 2005 (Tesco, allbeauty). Superdrug Fantasy mist has a different EAN (7640372090174); Sports Direct lists Midnight Fantasy notes – ignored. Aerosol vs pump unconfirmed (Tesco/Clicks say aerosol) – check stock for shipping. Women.")

write_outputs(".")
