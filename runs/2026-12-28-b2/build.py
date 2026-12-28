import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
R = "Rituals"; AMS = "Amsterdam Collection"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def scent(*pairs): return ("Scent", kd(list(pairs)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
AMS_SCENT = scent(("Character", "Floral and spicy"), ("Signature notes", "Dutch tulip and yuzu"))

# ---------------------------------------------------------------- 1 Pierre Cardin Pour Femme L'Intense Body Lotion 150ml
item("3607346891964", "Pierre Cardin Pour Femme L'Intense Body Lotion 150ml", "Pierre Cardin", "Women", "15.49", 5,
     "Body Lotion", "150", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     ["Pierre Cardin", "Women", "Bath & Body", "Body Lotion", "Pour Femme L'Intense", "Floral", "Oriental"],
     ("Pierre Cardin Pour Femme L'Intense Body Lotion 150ml",
      "Shop Pierre Cardin Pour Femme L'Intense Body Lotion 150ml, a hydrating scented lotion with jasmine, heliotrope and vanilla. Free UK delivery over £40."),
     "A silky, hydrating body lotion scented with an oriental floral of jasmine, heliotrope and creamy vanilla.",
     "Pierre Cardin Pour Femme L'Intense Body Lotion 150ml is a women's body lotion fragranced with the brand's Pour Femme L'Intense perfume. "
     "Smoothed over the skin, it opens with a bright touch of bergamot, lily and freesia, then warms into a floral heart of jasmine, heliotrope and violet leaf. "
     "As it settles, sandalwood, vanilla and musk leave a soft, sensual trail – the 'intense' character comes from this warm, creamy oriental base rather than from strength. "
     "The silky texture hydrates and softens skin, and it is a lovely way to build up the scent before spraying the matching fragrance.",
     [notes(("Top", "Bergamot, Lily, Freesia"), ("Heart", "Jasmine, Heliotrope, Violet Leaf"), ("Base", "Sandalwood, Vanilla, White Musk")),
      how("Smooth over clean skin after a bath or shower, morning or evening.",
          "Massage in until absorbed, paying attention to drier areas such as elbows and knees.",
          "For a longer-lasting scent, follow with Pierre Cardin Pour Femme L'Intense fragrance.")],
     [("Brand", "Pierre Cardin"), ("Product Name", "Pour Femme L'Intense Body Lotion"), ("Product Type", "Scented body lotion"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Oriental · Floral"),
      ("Best For", "Everyday body care and evenings, especially autumn and winter")],
     [("Scent and care in one", "hydrates the skin while leaving the Pour Femme L'Intense fragrance on it."),
      ("Silky feel", "a smooth lotion that leaves skin feeling soft."),
      ("Fragrance layering", "wear it under the matching perfume for a richer, longer-lasting trail."),
      ("Affordable treat", "a pretty everyday luxury and an easy gift for fans of the scent.")],
     [("What does Pour Femme L'Intense Body Lotion smell like?", "Warm and feminine: fresh florals at first, then jasmine and powdery heliotrope, drying down to creamy sandalwood, vanilla and musk."),
      ("Can I wear it on its own?", "Yes. The lotion leaves a soft scent on the skin by itself; spray the Pour Femme L'Intense fragrance on top when you want more presence."),
      ("Is it suitable for daily use?", "Yes – use it after your shower each morning or evening to keep skin hydrated and lightly scented.")],
     "done",
     "EAN 3607346891964 + 150ml body lotion + women + silky, hydrates, fragrance trail = Superdrug (Lazeco marketplace, no longer available). "
     "Body lotion 150ml, women, softens and hydrates = Cosmetify; Notino IE and La Central del Perfume also 150ml women lotion. "
     "Notes are those of the Pour Femme L'Intense perfume (La Central + Kiwla lotion pages, Parfumo + makeup.ie EDP): top bergamot, lily, freesia / heart jasmine, heliotrope, violet leaf / base sandalwood, vanilla (all 4), white musk (3 of 4). "
     "No source lists ingredients or how to use – how-to kept generic. 'Quick-absorbing, non-greasy' (1 source) left out. Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 Police Instinct Deodorant Spray 200ml
item("0679602283168", "Police Instinct Deodorant Spray 200ml", "Police", "Men", "13.49", 5,
     "Deodorant Spray", "200", "ml", "deodorant", GPC["personal-care"], {},
     ["Police", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Instinct", "Woody", "Spicy"],
     ("Police Instinct Deodorant Spray 200ml | Men's Woody Spicy",
      "Shop Police Instinct Deodorant Spray 200ml for men, a woody spicy scented deodorant of grapefruit, black pepper and vetiver. Free UK delivery over £40."),
     "A confident woody-spicy deodorant – zesty grapefruit and black pepper over a dry base of vetiver and patchouli.",
     "Police Instinct Deodorant Spray 200ml is a men's scented deodorant that carries the Police Instinct fragrance into your daily routine. "
     "It starts bright and sharp with bergamot, grapefruit and a kick of black pepper, before geranium and cedarwood give it an aromatic, woody backbone. "
     "Vetiver and patchouli finish it with a dry, earthy warmth, so you get long-lasting odour protection with a scent that feels clean and masculine.",
     [notes(("Top", "Bergamot, Grapefruit, Black Pepper"), ("Heart", "Geranium, Cedarwood"), ("Base", "Vetiver, Patchouli")),
      how("Shake well and spray onto clean, dry underarms from about 15cm.",
          "Can also be misted lightly over the body for an all-over hit of the Instinct scent.",
          "Avoid the eyes and broken skin. Pressurised container: keep away from heat and flames.")],
     [("Brand", "Police"), ("Product Name", "Instinct Deodorant Spray"), ("Product Type", "Scented deodorant spray (not an anti-perspirant)"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Spicy · Aromatic"),
      ("Best For", "Everyday wear, the gym and the office, all year round")],
     [("Fresh start to the day", "a peppery citrus burst that wakes you up."),
      ("Long-lasting odour protection", "keeps you smelling clean from morning to evening."),
      ("Signature scent, everyday price", "the Police Instinct fragrance in a handy deodorant."),
      ("Big 200ml can", "plenty for daily use and gym-bag top-ups.")],
     [("What does Police Instinct smell like?", "Fresh and spicy to start, with grapefruit and black pepper, settling into a woody, earthy finish of cedarwood, vetiver and patchouli."),
      ("Is it an anti-perspirant?", "No – it is a deodorant. It fights odour and scents the skin but does not claim to stop sweating."),
      ("Can I wear it with Police Instinct Eau de Toilette?", "Yes. It shares the same woody-spicy character, so it layers neatly under the matching fragrance.")],
     "done",
     "EAN 679602283168 + 200ml scented deodorant spray + men + woody spicy + notes = Proshop (SE/NL). Flannels: 200ml deodorant spray, men, woody spicy, same notes (no aluminium in INCI). "
     "Cosmetify + The Beauty Store: deodorant, long-lasting odour protection. Notes bergamot, grapefruit, black pepper / geranium, cedarwood / vetiver, patchouli agree in 4 sources (incl. FragranceX, Beauty Store EDT). "
     "Parfumo's 2020 unisex 'Instinct' is a different scent – not used. How-to generic (no source). Supplier gender Men kept.")

# ---------------------------------------------------------------- 3 Rituals Amsterdam Collection Body Lotion Mousse 150ml
item("8719134221640", "Rituals Amsterdam Collection Body Lotion Mousse 150ml", R, "Women", "21.99", 5,
     "Body Lotion", "150", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Foam"]},
     [R, "Women", "Bath & Body", "Body Lotion", "Body Mousse", AMS, "Floral", "Spicy"],
     ("Rituals Amsterdam Collection Body Lotion Mousse 150ml",
      "Shop Rituals Amsterdam Collection Body Lotion Mousse 150ml, an airy mousse that melts into a nourishing oil, scented with tulip and yuzu. Free UK delivery."),
     "An airy body mousse that melts into a silky oil, scented with a floral-spicy blend of Dutch tulip and yuzu.",
     "Rituals Amsterdam Collection Body Lotion Mousse 150ml is a women's body lotion with a difference: it comes out as a light, cloud-like mousse and turns into a nourishing, oily layer as you massage it in. "
     "That layer locks in moisture, leaving skin silky and radiant rather than sticky. "
     "The scent is the floral and spicy signature of the Amsterdam Collection – fresh Dutch tulip brightened with citrusy yuzu – a soft, uplifting fragrance that lingers lightly on the skin.",
     [AMS_SCENT,
      keys(("Shea butter", "a rich butter that helps nourish and soften skin"), ("Tulip extract", "from the Dutch flower at the heart of the collection"),
           ("Yuzu extract", "the Japanese citrus that gives the scent its zest")),
      how("Shake the can well before use.", "Dispense a small amount of mousse into your palm after showering, on damp or dry skin.",
          "Massage it in and feel it transform into a nourishing oil.", "Pressurised container: keep away from heat and do not pierce.")],
     [("Brand", R), ("Product Name", "Amsterdam Collection Body Lotion Mousse"), ("Product Type", "Mousse-to-oil body lotion"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral · Spicy · Citrus"),
      ("Best For", "Daily after-shower care, all year round")],
     [("Mousse-to-oil texture", "a light foam that melts into a silky, moisture-locking layer."),
      ("Radiant finish", "leaves skin looking glowy and feeling soft."),
      ("Amsterdam scent", "a cheerful floral-spicy blend of tulip and yuzu."),
      ("Gift-worthy", "a beautifully designed Rituals can that makes a lovely present.")],
     [("How is a body mousse different from a normal lotion?", "It is airy and light as you apply it, then turns into an oil on the skin, so you get the comfort of a body oil without a heavy feel."),
      ("Can I use it on damp skin?", "Yes. Rituals recommends using it after showering on damp or dry skin – on damp skin it spreads especially easily."),
      ("What does the Amsterdam Collection smell like?", "Floral and gently spicy: fresh Dutch tulip with a zesty, citrusy note of yuzu.")],
     "done",
     "Rituals UK (art. 1122164): Body Lotion Mousse 150ml, mousse turns into nourishing oily layer locking in moisture, silky radiant skin, floral and spicy, Dutch tulip + yuzu, shake well, damp or dry skin after showering. "
     "John Lewis: same name/size, tulip + yuzu, exclusive to JL and Rituals. EAN 8719134221640 = Salling.dk (Rituals Body Lotion Mousse 150ml). INCI (Rituals CZ + Frankfurt Airport shop): shea butter, yuzu + tulip extracts, aerosol propellants. "
     "Rituals CZ shows another EAN (08720296076948) for the same item – probably another market. Skin type not stated. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 Rituals Amsterdam Collection Body Mist 50ml
item("8719134162738", "Rituals Amsterdam Collection Body Mist 50ml", R, "Unisex", "25.99", 5,
     "Body Mist", "50", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Spicy", "Woody"], "fragrance": ["Floral", "Spicy", "Citrus", "Sandalwood"]},
     [R, "Unisex", "Bath & Body", "Body Mist", "Hair & Body Mist", AMS, "Floral", "Spicy"],
     ("Rituals Amsterdam Collection Body Mist 50ml | Tulip & Yuzu",
      "Shop Rituals Amsterdam Collection Body Mist 50ml, a water-based hair and body mist of tulip, yuzu, black pepper and sandalwood. Free UK delivery over £40."),
     "A refreshing hair and body mist – Dutch tulip and yuzu, warmed with black pepper and sandalwood.",
     "Rituals Amsterdam Collection Body Mist 50ml is a unisex, water-based hair and body mist that wraps you in a light veil of the collection's floral and spicy signature. "
     "The first spritz is fresh and bright with Dutch tulip and zesty yuzu, then a pinch of black pepper adds a spicy edge before warm sandalwood softens the trail. "
     "It leaves the skin feeling refreshed and hydrated, and the compact 50ml bottle slips easily into a bag for a pick-me-up wherever you are.",
     [notes(("Fresh", "Dutch Tulip, Yuzu"), ("Spicy", "Black Pepper"), ("Warm", "Sandalwood")),
      how("Spritz all over the body and through the hair whenever you want a refresh.",
          "For a longer-lasting scent, layer it over the Amsterdam Collection Foaming Shower Gel and a body cream.",
          "Avoid the eyes.")],
     [("Brand", R), ("Product Name", "Amsterdam Collection Body Mist"), ("Product Type", "Water-based hair & body mist"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Floral · Spicy · Woody"),
      ("Best For", "Everyday refreshes, travel and handbag top-ups, spring and summer")],
     [("Hair and body in one", "a fine mist you can use on skin and through the hair."),
      ("Light and refreshing", "water-based, so it feels cool and hydrating rather than heavy."),
      ("Handbag size", "the 50ml bottle is ideal for travel and top-ups on the go."),
      ("Layer the collection", "pair it with the Amsterdam shower foam and body care for a scent that lasts.")],
     [("What does the Amsterdam Body Mist smell like?", "Floral and spicy: fresh Dutch tulip and yuzu with black pepper and a warm sandalwood finish."),
      ("Can I spray it on my hair?", "Yes – it is a hair and body mist, so a light spritz through the lengths adds a soft scent."),
      ("Is it unisex?", "Yes. The floral-spicy blend with pepper and sandalwood suits anyone who likes fresh, slightly warm scents.")],
     "done",
     "Rituals NL (art. 1116273) + Rituals Oman (URL with EAN 8719134162738): Amsterdam Collection Body Mist 50ml, water-based hair & body mist, refreshed/hydrated skin, Dutch tulip + yuzu with black pepper and sandalwood, floral spicy, spritz all over, layer with foaming shower gel + body cream. "
     "John Lewis: Body Mist 50ml, same notes. 'Alcohol-free / sensitive skin' only on Rituals NL – left out. Rituals UK page not reachable. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Rituals Amsterdam Collection Body Scrub 200ml
item("8719134150872", "Rituals Amsterdam Collection Body Scrub 200ml", R, "Unisex", "22.99", 5,
     "Body Scrub", "200", "ml", "body-scrub", GPC["body-scrub"], {},
     [R, "Unisex", "Bath & Body", "Body Scrub", "Exfoliator", AMS, "Floral", "Spicy"],
     ("Rituals Amsterdam Collection Body Scrub 200ml | Tulip",
      "Shop Rituals Amsterdam Collection Body Scrub 200ml, a creamy exfoliating scrub and body mask with tulip, spices and sandalwood. Free UK delivery over £40."),
     "A creamy body scrub with a floral-spicy scent of Dutch tulip, black pepper and warm sandalwood.",
     "Rituals Amsterdam Collection Body Scrub 200ml is a unisex scrub cream that exfoliates gently yet thoroughly while nourishing and moisturising, leaving skin soft and silky. "
     "As you massage it in, a bouquet of fragrant flowers and a Dutch tulip accord rises with exotic spices and black pepper, all balanced by the smooth warmth of sandalwood. "
     "It doubles as a body mask: leave it on for ten minutes for an extra-pampering moment before rinsing away.",
     [scent(("Character", "Floral and spicy"), ("Signature notes", "Dutch tulip accord, black pepper, sandalwood")),
      how("Massage over damp skin with circular movements, then rinse with warm water.",
          "As a body mask, leave it on for 10 minutes before rinsing.",
          "Adapt how often you use it to your skin type, and avoid broken or irritated skin.")],
     [("Brand", R), ("Product Name", "Amsterdam Collection Body Scrub"), ("Product Type", "Exfoliating body scrub cream"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Spicy · Woody"),
      ("Best For", "A weekly pamper and smoother skin before tanning or special occasions")],
     [("Scrub and mask in one", "exfoliate in the shower or leave on as a 10-minute body mask."),
      ("Soft, silky skin", "exfoliates while nourishing and moisturising."),
      ("Uplifting scent", "tulip and spice turn a routine shower into a small ritual."),
      ("Lovely to give", "pairs perfectly with other Amsterdam Collection pieces as a gift.")],
     [("Is the Amsterdam Body Scrub harsh?", "No – Rituals describes it as gentle yet thorough, a creamy scrub that exfoliates while it nourishes."),
      ("How do I use it as a body mask?", "Apply it to the body, leave it on for 10 minutes, then rinse with warm water."),
      ("Does it suit men too?", "Yes. Its floral-spicy scent with black pepper and sandalwood is unisex, and it suits anyone wanting smoother skin.")],
     "done",
     "Rituals NL (art. 1115087) + Rituals Oman (URL/images with EAN 8719134150872): Body Scrub 200ml, scrub cream, exfoliates, nourishes, moisturises, soft silky skin, fragrant flowers, Dutch tulip accord, exotic spices, black pepper, sandalwood; body mask 10 min. "
     "John Lewis: Body Scrub 200ml, same scent. Rituals Oman calls it a Rijksmuseum limited edition. '1–2x per week' and INCI only 1 source – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Rituals Amsterdam Collection Foaming Shower Gel 200ml
item("8719134155617", "Rituals Amsterdam Collection Foaming Shower Gel 200ml", R, "Unisex", "18.99", 5,
     "Shower Mousse", "200", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Foam"]},
     [R, "Unisex", "Bath & Body", "Shower Gel", "Shower Foam", AMS, "Floral", "Spicy"],
     ("Rituals Amsterdam Collection Foaming Shower Gel 200ml",
      "Shop Rituals Amsterdam Collection Foaming Shower Gel 200ml, a gel-to-foam wash with tulip, yuzu and sandalwood for soft skin. Free UK delivery over £40."),
     "A gel that bursts into a rich, fragrant foam – floral and spicy with Dutch tulip, yuzu and sandalwood.",
     "Rituals Amsterdam Collection Foaming Shower Gel 200ml is a unisex shower gel that turns into a rich, vibrant foam the moment it meets water. "
     "Its aromatic blend of fragrant flowers and warm spices brings together Dutch tulip, fresh yuzu and creamy sandalwood, filling the bathroom with an uplifting, floral-spicy scent. "
     "Tulip extract is known for its moisturising qualities and yuzu for conditioning the skin, so you step out of the shower feeling silky soft.",
     [AMS_SCENT,
      keys(("Tulip extract", "moisturising and regenerating"), ("Yuzu extract", "soothing and skin-conditioning")),
      how("Squeeze a small amount into your hand.", "Lather onto wet skin, where it turns into a rich foam, then rinse.",
          "Pressurised container: keep away from heat, do not pierce and do not expose to temperatures above 50°C.")],
     [("Brand", R), ("Product Name", "Amsterdam Collection Foaming Shower Gel"), ("Product Type", "Gel-to-foam shower gel"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Spicy · Woody"),
      ("Best For", "Daily showers, morning or evening, all year round")],
     [("Gel-to-foam texture", "a little goes a long way as it whips into a rich foam."),
      ("Silky soft skin", "with moisturising tulip and skin-conditioning yuzu."),
      ("Mood-lifting scent", "a bright floral-spicy start to the day."),
      ("Collection favourite", "layer with the Amsterdam body mist and body care.")],
     [("What does the Amsterdam Foaming Shower Gel smell like?", "Floral and spicy – Dutch tulip and fresh yuzu with a warm, creamy touch of sandalwood."),
      ("Why does it come in a can?", "It is a foaming gel: the pressurised can lets the gel expand into a rich foam when it touches water."),
      ("Can the whole family use it?", "Yes – the scent is unisex and it is made for everyday showering.")],
     "done",
     "Rituals UK (art. 1115561): Foaming Shower Gel 200ml, turns into rich foam with water, silky soft skin, floral and spicy, Dutch tulip, yuzu, sandalwood; tulip moisturising/regenerating, yuzu soothing/conditioning. "
     "John Lewis: same name/size, tulip, yuzu, sandalwood. EAN 8719134155617 in Rituals Oman/Saudi URLs + INCI Beauty. Aerosol warnings from Rituals Oman. Supplier form 'Shower Mousse'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Rituals Amsterdam Collection Kitchen Hand Balm 175ml
item("8719134164145", "Rituals Amsterdam Collection Kitchen Hand Balm 175ml", R, "Unisex", "22.49", 5,
     "Hand Cream", "175", "ml", "hand-cream", GPC["skin-care"], {},
     [R, "Unisex", "Bath & Body", "Hand Cream", "Hand Balm", AMS, "Floral", "Citrus"],
     ("Rituals Amsterdam Collection Kitchen Hand Balm 175ml",
      "Shop Rituals Amsterdam Collection Kitchen Hand Balm 175ml, a nourishing balm for very dry hands with a tulip and yuzu scent. Free UK delivery over £40."),
     "An intensely nourishing hand balm for busy, dry hands, scented with Dutch tulip and zesty yuzu.",
     "Rituals Amsterdam Collection Kitchen Hand Balm 175ml is a unisex hand balm from the Rituals kitchen range, made to sit by the sink and care for hands that are washed often. "
     "Its rich formula is designed for very dry skin, sinking in to leave hands soft and comfortable. "
     "The scent follows the Amsterdam Collection's floral and spicy signature – fresh tulip lifted by citrusy Japanese yuzu – so every application brings a little brightness to the kitchen.",
     [scent(("Character", "Floral, spicy and citrusy"), ("Signature notes", "Tulip and Japanese yuzu")),
      how("Massage a small amount into hands and cuticles.", "Use daily, especially after washing up or washing your hands.")],
     [("Brand", R), ("Product Name", "Amsterdam Collection Kitchen Hand Balm"), ("Product Type", "Nourishing hand balm"),
      ("Volume", "175ml"), ("Gender", "Unisex"), ("Skin Type", "Dry to very dry hands"), ("Scent Family", "Floral · Spicy · Citrus"),
      ("Best For", "Kitchen and bathroom sinks, everyday use, especially in cold weather")],
     [("Made for the kitchen", "a generous balm to keep by the sink for after washing up."),
      ("Intense nourishment", "formulated for very dry hands and cuticles."),
      ("Fresh, cheerful scent", "tulip and yuzu make hand care feel like a treat."),
      ("Housewarming gift", "a thoughtful present for anyone who loves to cook.")],
     [("Why is it called a Kitchen Hand Balm?", "It belongs to Rituals' kitchen range: a large-size balm designed to stay by the sink and soothe hands that are washed often."),
      ("Is it good for very dry hands?", "Yes – Rituals formulated it for very dry skin, and it is massaged into hands and cuticles daily."),
      ("Does it leave a scent on the hands?", "Yes, a light floral-citrus scent of tulip and yuzu from the Amsterdam Collection.")],
     "done",
     "Rituals UK (art. 1116414): Kitchen Hand Balm 175ml, intensely nourishing, formulated for very dry skin, floral and spicy, tulip + Japanese yuzu, massage into hands and cuticles daily. "
     "Rituals Saudi (URL with EAN 8719134164145): same name, tulip + yuzu, quickly absorbed. bol.com: EAN 8719134164145 = 'Rituals Amsterdam Hand Cream 175ml', tulip + yuzu, says all skin types (Rituals wording used). "
     "Middle East titles say 175g – supplier + Rituals UK say 175ml, kept ml (check the bottle). Not the newer Hand Balm 175ml (art. 1118639). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Rituals The Ritual of Karma Softening Body Scrub 300g
item("8719134152760", "Rituals The Ritual of Karma Softening Body Scrub 300g", R, "Unisex", "22.99", 5,
     "Body Scrub", "300", "g", "body-scrub", GPC["body-scrub"], {},
     [R, "Unisex", "Bath & Body", "Body Scrub", "Salt Scrub", "The Ritual of Karma", "Floral", "Lotus"],
     ("Rituals The Ritual of Karma Softening Body Scrub 300g",
      "Shop Rituals The Ritual of Karma Softening Body Scrub 300g, an oil-rich sea salt scrub with lotus flower and white tea for soft skin. Free UK delivery."),
     "An oil-rich sea salt scrub with a fresh, floral scent of lotus flower and white tea.",
     "Rituals The Ritual of Karma Softening Body Scrub 300g is a unisex salt scrub that combines sea salt crystals and sea minerals with a blend of nourishing oils. "
     "The salt buffs away dry, rough skin with a moderate exfoliation, while oils such as sweet almond, macadamia, jojoba, argan and avocado leave a soft, cared-for feel. "
     "Its scent is the light, floral Karma signature of lotus flower and white tea – a holiday-fresh fragrance that stays with you after you rinse.",
     [scent(("Character", "Fresh and floral"), ("Signature notes", "Lotus flower and white tea")),
      keys(("Sea salt and sea minerals", "for a moderate exfoliation"),
           ("Sweet almond, macadamia, jojoba, argan and avocado oils", "to nourish and soften"),
           ("Natural origin", "94% natural origin ingredients")),
      how("Massage over damp skin in circular movements.", "Rinse with warm water.", "Use once or twice a week. Avoid freshly shaved or broken skin.")],
     [("Brand", R), ("Product Name", "The Ritual of Karma Softening Body Scrub"), ("Product Type", "Oil-based sea salt body scrub"),
      ("Weight", "300g / 10.6 oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Fresh"),
      ("Best For", "Weekly exfoliation, especially for dry skin and before summer")],
     [("Salt plus oils", "exfoliates and nourishes in one step."),
      ("Holiday feeling", "the fresh lotus and white tea scent of the Karma ritual."),
      ("Ideal for dry skin", "sea salt is an excellent exfoliant for rough, dry areas."),
      ("Generous 300g size", "plenty for regular weekly scrubbing.")],
     [("What does The Ritual of Karma smell like?", "Fresh and floral, with sweet lotus flower and a delicate note of white tea."),
      ("How often should I use it?", "Once or twice a week on damp skin, rinsing with warm water afterwards."),
      ("Will it leave my skin oily?", "It is an oil-based scrub, so it leaves a soft, nourished feel; simply pat dry after rinsing and let the oils sink in.")],
     "done",
     "EAN 8719134152760 = Superdrug (Fragrance Centre marketplace, unavailable) + Next ingredients PDF AF0192: 'The Ritual of Karma Softening Body Scrub 300g'. "
     "Rituals UK now names it 'Salt Body Scrub' 300g: oil-based sea salt scrub with sea minerals, moderate exfoliation, lotus flower + white tea, 94% natural origin (also Lookfantastic), massage on damp skin, rinse, 1–2x a week (Rituals + Lookfantastic). "
     "INCI (Next PDF + Lookfantastic) incl. sweet almond, macadamia, jojoba, argan, avocado oils. Vegan claim (Superdrug only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Rituals The Ritual of Karma Shimmering Body Oil 100ml
item("8719134152517", "Rituals The Ritual of Karma Shimmering Body Oil 100ml", R, "Women", "26.99", 5,
     "Body Oil", "100", "ml", "body-oil", GPC["skin-care"], {},
     [R, "Women", "Bath & Body", "Body Oil", "Shimmer", "The Ritual of Karma", "Floral", "Lotus"],
     ("Rituals The Ritual of Karma Shimmering Body Oil 100ml",
      "Shop Rituals The Ritual of Karma Shimmering Body Oil 100ml, a fast-absorbing oil with a soft shimmer, lotus flower and white tea. Free UK delivery."),
     "A fast-absorbing body oil with a pearly shimmer and the fresh, floral scent of lotus flower and white tea.",
     "Rituals The Ritual of Karma Shimmering Body Oil 100ml is a women's body oil that nourishes the skin and gives it a radiant glow. "
     "A blend of jojoba, olive and safflower oils absorbs quickly, while fine pearlescent mineral particles catch the light on shoulders, arms and legs. "
     "It carries the airy Karma scent of white tea and lotus flower, so your skin smells fresh and floral as it shimmers.",
     [scent(("Character", "Fresh and floral"), ("Signature notes", "White tea and lotus flower")),
      keys(("Jojoba, olive and safflower oils", "to nourish the skin"), ("Pearlescent mineral particles", "for a soft, radiant shimmer")),
      how("Shake well before use.", "Apply straight after showering and smooth over the body.", "Allow about 5 minutes to absorb and dry before dressing.")],
     [("Brand", R), ("Product Name", "The Ritual of Karma Shimmering Body Oil"), ("Product Type", "Shimmering body oil"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Scent Family", "Floral · Fresh"),
      ("Best For", "Summer evenings, holidays and parties")],
     [("Instant glow", "a subtle shimmer that makes legs and shoulders look radiant."),
      ("Quick to absorb", "nourishing oils that sink in fast."),
      ("Holiday scent", "the light lotus and white tea fragrance of the Karma ritual."),
      ("Party-ready gift", "a glamorous treat for summer or the festive season.")],
     [("Is the shimmer very sparkly?", "It gives a soft, pearly glow rather than glitter – enough to make the skin look radiant."),
      ("Will it mark my clothes?", "Give it about 5 minutes to absorb and dry after applying, then get dressed."),
      ("When is it best to wear?", "It is perfect for bare-skin moments – summer days, holidays and evenings out.")],
     "done",
     "EAN 8719134152517 = Next ingredients PDF AF0208 'The Ritual of Karma Shimmering Body Oil 100ml'; fresh-store.eu + j-v-m.dk list the same EAN (search level). "
     "Rituals IE (art. 1115251) + Next: jojoba, olive, safflower oils, pearlescent mineral shimmer, absorbs quickly, radiant look, white tea + lotus flower; shake, apply after shower, 5 min to dry (Rituals IE + NL). "
     "Supplier name says 'Soul' Shimmering Body Oil – that name belongs to an older EAN (8719134039597, Superdrug), so 'Soul' dropped from the title. Natural-origin % conflicts (96% Next vs 90% Rituals NL) – left out. Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 Rituals The Ritual of Sakura 24h Anti-Perspirant Spray 150ml
item("8719134163681", "Rituals The Ritual of Sakura 24h Anti-Perspirant Spray 150ml", R, "Unisex", "19.49", 4,
     "Deodorant Spray", "150", "ml", "antiperspirant", GPC["personal-care"], {},
     [R, "Unisex", "Bath & Body", "Anti-Perspirant", "Deodorant Spray", "The Ritual of Sakura", "Floral", "Cherry Blossom"],
     ("Rituals The Ritual of Sakura 24h Anti-Perspirant Spray 150ml",
      "Shop Rituals The Ritual of Sakura 24h Anti-Perspirant Spray 150ml, quick-drying sweat and odour protection with cherry blossom and rice milk."),
     "A quick-drying, 24-hour anti-perspirant with the soft floral scent of cherry blossom and rice milk.",
     "Rituals The Ritual of Sakura 24h Anti-Perspirant Spray 150ml is a unisex anti-perspirant that protects against sweat and odour for 24 hours. "
     "The quick-dry formula leaves no stains on clothing and is formulated to be mild on the skin. "
     "It is scented with the Sakura ritual's fresh floral blend of cherry blossom and rice milk, with crisp green notes and a soft, milky warmth – a calming scent to start the day.",
     [scent(("Character", "Fresh floral with a soft milky warmth"), ("Signature notes", "Cherry blossom and rice milk")),
      how("Shake well before use – this prevents white stripes on clothing.", "Hold the can 15cm from the underarm and spray.",
          "Do not use on broken or irritated skin. Extremely flammable aerosol: keep away from heat and flames.")],
     [("Brand", R), ("Product Name", "The Ritual of Sakura 24h Anti-Perspirant Spray"), ("Product Type", "Anti-perspirant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Fresh"),
      ("Best For", "Everyday wear, warm days and busy schedules")],
     [("24-hour protection", "against sweat and odour, from morning to night."),
      ("No stains", "a quick-dry formula that keeps clothing clean."),
      ("Mild on skin", "formulated to soothe as it protects."),
      ("Sakura scent", "delicate cherry blossom and rice milk for a calm, fresh feeling.")],
     [("Is it an anti-perspirant or a deodorant?", "It is an anti-perspirant: it helps reduce sweat as well as odour for 24 hours."),
      ("How do I avoid white marks?", "Shake the can well before each use and spray from about 15cm away, then let it dry for a moment."),
      ("Can men use it?", "Yes. The soft cherry blossom and rice milk scent is light and clean, so anyone can wear it.")],
     "done",
     "EAN 8719134163681 = Galaxus DE + Proshop NL: Rituals Sakura 24H anti-perspirant spray 150ml, 24h sweat + odour protection, quick dry, no stains, mild. "
     "Rituals UK (art. 1116368): Anti-perspirant Spray 150ml, cherry blossom & rice milk, formulated to soothe, shake well to prevent white stripes, 15cm from underarm (also Lookfantastic). "
     "Contains aluminium chlorohydrate (Lookfantastic INCI only). Skin type conflicts (all skin types vs normal skin) – left out. Supplier gender Unisex kept.")

write_outputs()
