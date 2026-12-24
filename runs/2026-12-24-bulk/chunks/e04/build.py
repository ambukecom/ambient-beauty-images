import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e04"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
NR, NI = "Narciso Rodriguez", "Nina Ricci"

# ---------------------------------------------------------------- 1 All of Me EDP 150ml Refill
frag(bc="3423222106850", vendor=NR, title="Narciso Rodriguez All of Me Eau de Parfum 150ml Refill", gender="Women", size="150", price="56.99", qty=1,
     pyr=[("Top", "Magnolia"), ("Heart", "Rose, Geranium"), ("Base", "Musk, Sandalwood")],
     family="Floral · Musky", best_for="Everyday wear, from the office to evenings out – all year round",
     hook="A generous refill of a multifaceted modern floral – soft magnolia, rose and bold geranium resting on Narciso Rodriguez's signature musk.",
     opening="Narciso Rodriguez All of Me Eau de Parfum 150ml Refill is a large refill bottle of the women's All of Me eau de parfum, made to top up your existing All of Me spray rather than replace it. "
             "The scent opens with a clean, luminous touch of magnolia. "
             "Its heart pairs rose with geranium, a bolder, slightly green combination that gives the floral a confident, contemporary edge. "
             "It settles on the house's trademark musk with creamy sandalwood, leaving a soft, skin-close trail. "
             "Refilling is simple: unscrew the pump from your empty All of Me bottle, screw the refill on until filling stops automatically, then replace the pump.",
     love=[("Refill, don't replace", "keep your All of Me bottle and simply top it up – a more considered way to wear a favourite scent."),
           ("Plenty to go round", "150ml of eau de parfum is enough for several refills of the smaller spray bottles."),
           ("A floral with backbone", "geranium gives the rose a modern, slightly bold character, so it never feels too sweet."),
           ("The Narciso musk", "the brand's famous musk signature makes the dry-down feel soft, sensual and personal.")],
     faqs=[("How do I use the All of Me refill?", "Unscrew the pump dispenser from your empty All of Me bottle, screw the refill onto the bottle – filling stops automatically when it is full – then screw the pump back on."),
           ("Does the refill come with a spray?", "No. This is the 150ml refill bottle for topping up an All of Me eau de parfum spray you already own; it is not a spray bottle itself."),
           ("Is this the same as All of Me Intense?", "No. This refill contains the original All of Me Eau de Parfum. All of Me Intense is a separate, richer version with its own refill.")],
     note="EAN 3423222106850 = Escentual product image filename (All of Me EDP Refill 150ml); not shown as text on any page. 150ml EDP refill = Lookfantastic + Boots + Fenwick + Escentual + The Perfume Shop. "
          "Notes = Escentual + The Perfume Shop (magnolia / rose, geranium / musk, sandalwood); Boots + Fenwick only name rose, geranium, white musks. Origin words (centifolia, bourbon) left out. "
          "Floral = Fenwick + Escentual + Boots; floral musky = Lookfantastic. Refill steps = Boots + Fenwick + Escentual + TPS. Not the Intense refill (separate product). Launch year left out. Women = supplier + sources.",
     seo_t="Narciso Rodriguez All of Me Eau de Parfum 150ml Refill – Women's",
     seo_d="Shop Narciso Rodriguez All of Me 150ml Eau de Parfum refill for women. A floral musk with magnolia, rose and geranium. Free UK delivery over £40.",
     of=["Floral", "Musky"], fr=["Floral", "Rose"], pname="All of Me Eau de Parfum Refill",
     extra_specs=[("Format", "Refill bottle (no spray) for the All of Me Eau de Parfum spray")])
P[-1]["mf"]["product-form"] = ["Liquid"]; P[-1]["mf"].pop("dispenser-type")  # refill bottle, not a spray

# ---------------------------------------------------------------- 2 Bleu Noir EDP 50ml
frag(bc="3423478807556", vendor=NR, title="Narciso Rodriguez Bleu Noir Eau de Parfum 50ml", gender="Men", size="50", price="53.99", qty=3,
     pyr=[("Top", "Bergamot, Black Pepper"), ("Heart", "Musk"), ("Base", "Cedar, Ebony")],
     family="Woody · Musky · Amber", best_for="Evenings, dates and smart occasions – autumn and winter especially",
     hook="A magnetic, refined woody scent for him – peppered bergamot, a sensual musk heart and dark cedar and ebony woods.",
     opening="Narciso Rodriguez Bleu Noir Eau de Parfum 50ml is the eau de parfum of For Him Bleu Noir, an elegant men's fragrance with a deep, polished trail. "
             "It opens with fresh bergamot sharpened by black pepper, giving an immediate, crisp spark. "
             "At its heart sits the musk that runs through every Narciso Rodriguez fragrance, here sensual and close to the skin. "
             "The base of cedar and ebony woods, wrapped in a warm amber feel, is where the 'Noir' comes through: dark, dense and quietly intense rather than loud. "
             "As an eau de parfum, it gives a fuller and longer-lasting presence than the eau de toilette.",
     love=[("Quiet confidence", "a sophisticated scent that draws people in rather than announcing itself."),
           ("Dark, smooth woods", "ebony and cedar give it depth and an elegant, grown-up character."),
           ("Striking design", "the deep-blue bottle framed in black matches the scent's moody, refined mood."),
           ("Handy 50ml size", "a smaller bottle that is easy to carry and a great introduction to the line.")],
     faqs=[("What is the difference between Bleu Noir Eau de Parfum and Eau de Toilette?", "Both share the Bleu Noir woody-musk character, but the eau de parfum centres on amber, ebony and cedar woods for a warmer, deeper and more lasting trail."),
           ("Is Bleu Noir suitable for the office?", "Yes. Its trail is elegant rather than heavy, so a light application works well at work, while a few more sprays suit evenings out."),
           ("Is this the same as Bleu Noir Parfum?", "No. This is the Eau de Parfum. Bleu Noir Parfum is a separate, more concentrated version with its own composition.")],
     note="EAN 3423478807556 = supplier only; no retailer page showed it. EDP 50ml = Lookfantastic + Sephora UK + Harvey Nichols. "
          "Notes = Parfumo + John Lewis (bergamot, black pepper / musk / cedar, ebony); John Lewis also lists amber vetiver, Parfumo specifies blue atlas cedar – shortened to cedar. "
          "Amber + woods + musk heart = Sephora UK + John Lewis; woody = Parfumo. Blue bottle with black frame = Sephora + John Lewis. Launch year (2018 Parfumo only) left out. Men = supplier + sources.",
     seo_t="Narciso Rodriguez Bleu Noir Eau de Parfum 50ml – Men's Woody Musk",
     seo_d="Shop Narciso Rodriguez Bleu Noir 50ml Eau de Parfum for men. A woody musk with bergamot, black pepper, cedar and ebony. Free UK delivery over £40.",
     of=["Woody", "Musky", "Spicy"], fr=["Woody", "Spicy"], pname="For Him Bleu Noir Eau de Parfum")

# ---------------------------------------------------------------- 3 Narciso Radiante EDP 90ml
frag(bc="3423222121976", vendor=NR, title="Narciso Rodriguez Narciso Radiante Eau de Parfum 90ml", gender="Women", size="90", price="74.99", qty=1,
     pyr=[("Top", "Clove Blossom, Orange Blossom"), ("Heart", "Cotton Flower, White Vetiver, Musk"), ("Base", "Woody Notes")],
     family="Floral · Woody · Musky", best_for="Daytime, work and relaxed occasions – spring and summer especially",
     hook="A soft, luminous take on Narciso – airy orange blossom and clove blossom over cotton flower, white vetiver and a clean musk.",
     opening="Narciso Rodriguez Narciso Radiante Eau de Parfum 90ml is a bright, gentle women's fragrance from the Narciso collection, introduced in 2025. "
             "It opens with orange blossom and a delicate, faintly spicy clove blossom. "
             "The heart brings cotton flower and white vetiver around the house's signature musk, giving a calm, freshly laundered softness. "
             "It dries down on smooth woods for a clean, quiet finish. "
             "True to its name, Radiante is the lighter, glowing side of Narciso – less about depth and more about a luminous halo on the skin.",
     love=[("A gentle glow", "a soft, radiant scent that feels calm and effortless to wear."),
           ("Clean, not sweet", "cotton flower, vetiver and musk keep it fresh and polished."),
           ("Lilac-tinted bottle", "the Narciso cube in clear glass with a pastel lilac tint."),
           ("Generous 90ml", "the largest size, ideal if this becomes your everyday signature.")],
     faqs=[("How is Narciso Radiante different from the original Narciso Eau de Parfum?", "Radiante is a lighter, brighter interpretation. It swaps the original's deeper woody-musky warmth for soft white blossoms, cotton flower and vetiver, giving a more luminous, airy feel."),
           ("Does Narciso Radiante smell of musk?", "Yes, musk sits at its heart, as in every Narciso fragrance, but here it is clean and soft, framed by white flowers and vetiver."),
           ("Is it suitable for wearing to work?", "Very much so. Its soft, clean character is understated enough for the office and easy to wear all day.")],
     note="EAN 3423222121976 = Superdrug marketplace listing (Narciso Radiante EDP 90ml). EDP 90ml = Superdrug + John Lewis (30/50/90ml) + Adore Beauty + Frankfurt Airport shop. "
          "Notes = John Lewis + NST (clove blossom, orange blossom / white vetiver, cotton flower, musk / woods) + brand site (also lists cedar wood, aldehydes, lily of the valley, amber); Superdrug marketplace lists an unrelated generic pyramid – ignored. "
          "Woody musky = JL + NST; floral and woody = JL. 2025 = NST (13 Feb 2025 launch post). Lilac-tinted bottle = brand + John Lewis (pastel purple). Women = supplier + sources.",
     seo_t="Narciso Rodriguez Narciso Radiante Eau de Parfum 90ml – Women's",
     seo_d="Shop Narciso Rodriguez Narciso Radiante 90ml Eau de Parfum for women. A soft woody musk with orange blossom and cotton flower. Free UK delivery.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody"], pname="Narciso Eau de Parfum Radiante")

# ---------------------------------------------------------------- 4 Bella Gift Set
frag(bc="3137370351320", vendor=NI, title="Nina Ricci Bella Eau de Toilette 50ml Gift Set with 75ml Body Lotion", gender="Women", size="50", price="43.99", qty=5,
     pyr=[("Top", "Rhubarb, Green Mandarin"), ("Heart", "Freesia, Rose"), ("Base", "Vanilla, White Musk")],
     family="Fruity · Floral", best_for="Daytime, weekends and spring–summer outings – and birthday or Christmas gifting",
     hook="A bold, playful fruity floral – tangy rhubarb and green mandarin, a romantic rose heart and soft vanilla musk – with a matching body lotion.",
     opening="The Nina Ricci Bella Gift Set for women pairs a 50ml Bella Eau de Toilette spray with a 75ml Bella body lotion in the same scent. "
             "Bella, the third of the Les Belles de Nina fragrances alongside Nina and Luna, was created by Louise Turner and Sonia Constant. "
             "It opens with a crisp, vegetal rhubarb and zesty green mandarin – the daring note that gives Bella its character. "
             "Freesia and rose soften the heart into something more romantic, before it settles on a gentle base of vanilla and white musk. "
             "Smoothing on the lotion first lets the fragrance sit on soft, scented skin.",
     extra_blocks=[("What's Inside", ul(["Nina Ricci Bella Eau de Toilette spray, 50ml",
                                         "Nina Ricci Bella body lotion, 75ml"]))],
     love=[("Tangy and romantic", "rhubarb gives the rose an unexpected, mouth-watering twist that feels fun and fresh."),
           ("Layer it", "the body lotion and eau de toilette share the same scent for a softer, longer-lasting veil."),
           ("Ready to give", "a two-piece set that makes an easy present for a teenager or young-at-heart fragrance lover."),
           ("Light, wearable EDT", "a breezy eau de toilette strength that is easy to spritz every day.")],
     faqs=[("What is in the Nina Ricci Bella Gift Set?", "A 50ml Bella Eau de Toilette spray and a 75ml Bella body lotion."),
           ("What does Bella smell like?", "Fresh, tangy and fruity at first thanks to rhubarb and green mandarin, then softly floral with freesia and rose, finishing on a light vanilla-musk."),
           ("How is Bella different from Nina?", "Nina is a sweet, citrus-floral built around a toffee apple, while Bella is greener and tangier, led by rhubarb and rose.")],
     note="EAN 3137370351320 = supplier only (not found online); Superdrug sells the same Bella set (50ml EDT + 75ml body lotion) under EAN 3137370345923 (older edition?). Contents = Superdrug x2 + Cosmetify. "
          "Notes = Tendance Parfums (tiered: rhubarb, green mandarin, lemon / freesia, rose / vanilla, white musk) + Parfumo (same notes untiered, no lemon); lemon left out; tiers from Tendance only. "
          "Rhubarb + rose = Superdrug too. Fruity floral = Tendance + Cosmetify + Superdrug. Perfumers L. Turner + S. Constant = Parfumo + Tendance; third Belle after Nina and Luna = Tendance + TRBusiness. Women = supplier + sources.",
     seo_t="Nina Ricci Bella Eau de Toilette 50ml Gift Set – Women's Fruity Floral",
     seo_d="Shop the Nina Ricci Bella gift set for women: 50ml Eau de Toilette and 75ml body lotion. A tangy fruity floral with rhubarb and rose. Free UK delivery.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Rose", "Vanilla"], pname="Bella Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 75ml Body Lotion", **EDT)

# ---------------------------------------------------------------- 5 L'Air du Paradis EDT 100ml
frag(bc="3137370343134", vendor=NI, title="Nina Ricci L'Air du Paradis Eau de Toilette 100ml", gender="Women", size="100", price="47.99", qty=5,
     pyr=[("Top", "Passion Fruit, Kaffir Lime"), ("Heart", "Jasmine, Frangipani"), ("Base", "Driftwood, Woody Notes")],
     family="Fruity · Floral · Woody", best_for="Sunny days, holidays and summer daytime wear",
     hook="A sunny, exotic twist on a classic – juicy passion fruit and lime, frangipani and jasmine, and a warm driftwood finish.",
     opening="Nina Ricci L'Air du Paradis Eau de Toilette 100ml is a limited-edition women's fragrance, launched in 2018 as a joyful, tropical interpretation of the house's 1948 classic L'Air du Temps. "
             "It opens with a burst of passion fruit and zesty kaffir lime. "
             "The heart blooms with jasmine and frangipani, adding a creamy, exotic floral warmth. "
             "It dries down on driftwood and soft woody notes, like sun-warmed wood on a beach. "
             "The 'Paradis' of the name comes from that holiday mood – a lighter, brighter cousin of L'Air du Temps made for summer.",
     love=[("Holiday in a bottle", "tropical fruit and frangipani bring an instant feel-good, sunshine mood."),
           ("A collector's piece", "a limited edition from the L'Air du Temps family, created by Calice Becker."),
           ("Light and easy", "a fresh eau de toilette that is comfortable to wear on warm days."),
           ("Generous 100ml", "plenty to spritz freely all summer long.")],
     faqs=[("Is L'Air du Paradis the same as L'Air du Temps?", "No. It is a limited-edition flanker of L'Air du Temps. The original is a spicy floral with carnation, while L'Air du Paradis is fruity and tropical with passion fruit and frangipani."),
           ("What does L'Air du Paradis smell like?", "Bright and juicy at first, with passion fruit and lime, then softly exotic florals, finishing on a warm, sun-bleached woody note."),
           ("When is it best to wear?", "It shines in spring and summer, on holiday and for relaxed daytime wear.")],
     note="EAN 3137370343134 = supplier only (not found online). EDT 100ml = TJ Hughes + Ferwer + FragranceNet (3.4oz limited edition). "
          "Notes = NST + Ferwer (passion fruit, kaffir lime / jasmine, frangipani / driftwood, solar accord) + TJ Hughes + FragranceNet (passionfruit, lime / frangipani, jasmine, exotic florals, barberry / woody notes); solar accord + mahonia/barberry left out. "
          "2018 = NST + Ferwer + TJ Hughes + FragranceNet; Calice Becker = NST + Ferwer; L'Air du Temps flanker / limited edition = NST + Ferwer + FragranceNet. Floral fruity = Ferwer + TJ Hughes + FragranceNet. Women = supplier + sources.",
     seo_t="Nina Ricci L'Air du Paradis Eau de Toilette 100ml – Women's Fruity",
     seo_d="Shop Nina Ricci L'Air du Paradis 100ml Eau de Toilette for women. A sunny fruity floral with passion fruit, frangipani and driftwood. Free UK delivery.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Jasmine", "Woody"], pname="L'Air du Paradis Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 L'Air du Temps Body Lotion 200ml
item("Bath & Body", "3137370207078", "Nina Ricci L'Air du Temps Body Lotion 200ml", NI, "Women", "32.49", 5,
     "Body Lotion", "200", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     [NI, "Women", "Bath & Body", "Body Lotion", "L'Air du Temps", "Scented Body Lotion", "Shea Butter"],
     ("Nina Ricci L'Air du Temps Body Lotion 200ml – Women's Scented",
      "Shop Nina Ricci L'Air du Temps Body Lotion 200ml for women. A light, fast-absorbing lotion with shea butter and camellia oil in the iconic spicy floral."),
     "The timeless spicy floral of L'Air du Temps in a light, quick-absorbing lotion that leaves skin soft, smooth and delicately scented.",
     "Nina Ricci L'Air du Temps Body Lotion 200ml is a women's moisturising body lotion scented with L'Air du Temps, Nina Ricci's classic spicy floral fragrance from 1948. "
     "Its light texture melts into the skin quickly, so it hydrates and smooths without feeling heavy. "
     "Shea butter and camellia oil help nourish and soften, while carob gum adds a smoothing touch, and the skin is left with a soft veil of carnation, rose, jasmine and sandalwood. "
     "Use it on its own as a gentle scent, or under the eau de toilette to help the fragrance feel richer and last longer.",
     [keys(("Shea butter", "a rich, nourishing butter that helps keep skin soft."),
           ("Camellia oil", "a light plant oil that helps hydrate and smooth."),
           ("Carob gum", "helps leave skin feeling silky and soft."),
           ("Glycerin and sodium hyaluronate", "help attract and hold moisture in the skin.")),
      how("Apply generously to clean, dry skin all over the body.",
          "Focus on warmer areas such as the arms, neck and décolleté, where the scent blooms.",
          "For a stronger, longer-lasting scent, follow with L'Air du Temps Eau de Toilette on the pulse points.")],
     [("Brand", NI), ("Product Name", "L'Air du Temps Body Lotion"), ("Product Type", "Scented moisturising body lotion"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Scent", "L'Air du Temps – spicy floral (carnation, rose, jasmine, sandalwood)"), ("Best For", "Daily all-over hydration and fragrance layering")],
     [("A classic, gently worn", "the much-loved L'Air du Temps scent in a soft, subtle form for every day."),
      ("Light and fast", "the fluid texture absorbs quickly, so you can dress straight away."),
      ("Soft, smooth skin", "shea butter and camellia oil leave skin comfortable and supple."),
      ("Perfect layering partner", "wear it under the eau de toilette for a fuller, longer-lasting trail.")],
     [("Does the lotion smell like L'Air du Temps perfume?", "Yes. It is scented with the L'Air du Temps fragrance, so it carries the same spicy floral character in a softer, skin-close way."),
      ("Is it suitable for all skin types?", "Nina Ricci says it suits all skin types. As with any fragranced product, avoid broken or irritated skin and stop using it if irritation occurs."),
      ("Can I wear it with a different perfume?", "You can, but it works best with L'Air du Temps Eau de Toilette, which builds on the same notes for a seamless, longer-lasting scent.")],
     "done",
     "EAN 3137370207078 = supplier; search results for this EAN show Lookfantastic + Lyko + brand pages (Galaxus CH lists a different EAN 3137370133827 for the same 200ml lotion – older code?). "
     "200ml = brand site + Lookfantastic + Galaxus. Shea butter, camellia oil, carob gum, light quick-absorbing texture, all skin types, how-to-use = brand site; hydrates/softens/smooths = Lookfantastic + brand + Galaxus. "
     "Scent notes named = brand site + Lookfantastic + Well + Tendance (carnation, rose, jasmine, sandalwood agreed; origin words left out). 1948 = Galaxus + Well + Tendance. Women = supplier + brand.",
     ptype="Body Lotion")

# ---------------------------------------------------------------- 7 L'Air du Temps EDT 100ml
frag(bc="3137370207016", vendor=NI, title="Nina Ricci L'Air du Temps Eau de Toilette 100ml", gender="Women", size="100", price="54.49", qty=5,
     pyr=[("Top", "Carnation, Gardenia, Peach, Bergamot"), ("Heart", "Rose, Jasmine, Ylang-Ylang"), ("Base", "Sandalwood, Iris, Vetiver, Cedar")],
     family="Floral · Spicy", best_for="Daytime, special occasions and timeless everyday elegance – all year round",
     hook="A legendary spicy floral – peppery carnation and gardenia, a soft bouquet of rose and jasmine, and a powdery sandalwood-iris finish.",
     opening="Nina Ricci L'Air du Temps Eau de Toilette 100ml is the house's iconic women's fragrance, first created in 1948 as a poetic celebration of peace, love and femininity, and often described as the first spicy floral in perfumery. "
             "It opens with the clove-like warmth of carnation and creamy gardenia, lifted by soft peach and bergamot. "
             "The heart is a graceful bouquet of rose, jasmine and ylang-ylang. "
             "It settles on sandalwood, iris, vetiver and cedar, giving a soft, powdery and slightly woody dry-down. "
             "As an eau de toilette, it is fresh and delicate enough to wear every day.",
     love=[("A true icon", "one of the best-known fragrances of the 20th century, still loved more than 75 years on."),
           ("Spice meets softness", "carnation's gentle spice keeps the florals elegant and never sugary."),
           ("Graceful and versatile", "refined enough for special occasions yet light enough for daily wear."),
           ("A gift with history", "a meaningful choice for someone who loves classic, feminine perfumes.")],
     faqs=[("What does L'Air du Temps smell like?", "Softly spicy and floral: carnation and gardenia first, then a delicate rose-jasmine bouquet, settling into a powdery, woody sandalwood and iris finish."),
           ("Is L'Air du Temps old-fashioned?", "It is a classic from 1948, but its fresh, delicate eau de toilette style feels timeless and elegant rather than heavy."),
           ("Is there a matching body lotion?", "Yes. Nina Ricci makes a L'Air du Temps body lotion, which can be worn underneath the eau de toilette for a softer, longer-lasting scent.")],
     note="EAN 3137370207016 = Carrefour UAE product code DJ3137370207016 (L'Air du Temps EDT 100ml). EDT 100ml = Carrefour + Well.co.uk + Tendance (30/50/100ml). "
          "Notes = Well.co.uk + Nina Ricci brand lotion page (carnation, gardenia / rose, jasmine / sandalwood, iris) + Tendance (long list incl. all chosen notes); peach, bergamot, ylang, vetiver, cedar also in Lookfantastic lotion list. Origin words (centifolia, Grasse, Mysore) left out; rosemary (Well + Tendance) left out for brevity. "
          "Spicy floral = Well + Tendance + brand lotion page; 'first spicy floral' = Well. 1948 = Well + Tendance + Galaxus. Peace/love/femininity = Well + Tendance. Perfumer (Fabron, Tendance only) left out. Women = supplier + sources.",
     seo_t="Nina Ricci L'Air du Temps Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Nina Ricci L'Air du Temps 100ml Eau de Toilette for women. The iconic spicy floral with carnation, rose, jasmine and sandalwood. Free UK delivery.",
     of=["Floral", "Spicy"], fr=["Floral", "Spicy", "Rose", "Sandalwood"], pname="L'Air du Temps Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 8 Nina Body Lotion 200ml
item("Bath & Body", "3137370209133", "Nina Ricci Nina Body Lotion 200ml", NI, "Women", "25.49", 1,
     "Body Lotion", "200", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     [NI, "Women", "Bath & Body", "Body Lotion", "Nina", "Scented Body Lotion", "Vegan"],
     ("Nina Ricci Nina Body Lotion 200ml – Women's Scented Body Lotion",
      "Shop Nina Ricci Nina Body Lotion 200ml for women. A silky, vegan hydrating lotion scented with lemon, lime, toffee apple and white musk. Free UK delivery."),
     "A silky, hydrating lotion wrapped in the playful scent of Nina – sparkling lemon and lime, a sweet toffee apple and soft white musk.",
     "Nina Ricci Nina Body Lotion 200ml is a women's scented body lotion that matches Nina Eau de Toilette, the citrus-floral fragrance in the famous apple bottle. "
     "It melts into the skin and absorbs quickly, leaving it hydrated with a silky-soft finish. "
     "The scent opens with bright lemon and lime, moves to a gourmand toffee apple with gardenia, and settles on cedarwood and white musk. "
     "The formula is described by Nina Ricci as vegan, with a high proportion of ingredients of natural origin.",
     [keys(("Glycerin", "a humectant that helps draw moisture into the skin."),
           ("Caprylic/capric triglyceride", "a light emollient that leaves skin feeling smooth and soft."),
           ("Sunflower seed oil and vitamin E (tocopherol)", "help nourish and care for the skin.")),
      how("Apply generously to dry skin all over the body.",
          "Massage in until absorbed.",
          "For a longer-lasting scent, follow with Nina Eau de Toilette.")],
     [("Brand", NI), ("Product Name", "Nina Body Lotion"), ("Product Type", "Scented hydrating body lotion"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Normal to dry skin needing everyday hydration"),
      ("Scent", "Nina – lemon, lime, toffee apple, gardenia, cedarwood, white musk"), ("Best For", "Daily hydration and layering with Nina Eau de Toilette")],
     [("Sweet, playful scent", "the toffee apple signature of Nina in a soft, skin-close form."),
      ("Silky, quick-absorbing", "leaves skin soft and hydrated without a sticky feel."),
      ("Vegan formula", "Nina Ricci presents it as vegan and not tested on animals."),
      ("Layer for longevity", "use under the eau de toilette for a fuller, longer-lasting scent.")],
     [("Does it smell the same as Nina perfume?", "Yes. It is scented with the Nina fragrance – lemon and lime, toffee apple and gardenia, with cedarwood and white musk – in a softer, gentler form."),
      ("Is Nina Body Lotion vegan?", "Nina Ricci describes it as a vegan formula with no animal-derived ingredients and says it does not test on animals."),
      ("Can I use it every day?", "Yes. It is designed for everyday all-over hydration; simply apply generously whenever your skin feels dry.")],
     "done",
     "EAN 3137370209133 = Galaxus DE (Nina Body Lotion 200ml) + Encapture store. 200ml = brand site + Galaxus + Encapture. "
     "Scent notes = brand site (lemon, lime / gardenia, toffee apple / cedarwood, white musk) + Encapture (lemon, lime, toffee apple) + Nina EDT notes (Notino). Hydrating, silky finish, vegan, apply generously to dry skin = brand site; melts in/absorbs quickly = Encapture. "
     "Key ingredients taken from the brand INCI list only (brand marketing names apple extract, shea butter, cherry stone oil but they are not in the INCI – left out). Natural-origin % left vague (brand gives 97% and 98%). Women = supplier + sources.",
     ptype="Body Lotion")

# ---------------------------------------------------------------- 9 Nina EDT 80ml
frag(bc="3137370180760", vendor=NI, title="Nina Ricci Nina Eau de Toilette 80ml", gender="Women", size="80", price="60.49", qty=5,
     pyr=[("Top", "Lemon, Lime"), ("Heart", "Gardenia, Toffee Apple"), ("Base", "Cedarwood, White Musk")],
     family="Citrus · Floral · Gourmand", best_for="Daytime, parties and festive gifting – all year round",
     hook="A sparkling, playful classic – zesty lemon and lime, a sweet toffee apple and gardenia, and soft cedarwood musk.",
     opening="Nina Ricci Nina Eau de Toilette 80ml is the house's much-loved women's fragrance, created in 2006 by perfumer Olivier Cresp and housed in its famous apple-shaped bottle. "
             "It opens with a fizzy burst of lemon and lime. "
             "The heart brings the signature toffee apple, softened by creamy gardenia, giving Nina its sweet, gourmand character. "
             "It dries down on cedarwood and white musk, keeping the sweetness light and clean rather than heavy. "
             "As an eau de toilette, it is bright and easy to wear whenever you want a playful lift.",
     love=[("The iconic apple bottle", "a reinterpretation of Nina Ricci's 1952 'Fille d'Ève' apple flacon that looks lovely on any dressing table."),
           ("Sweet but fresh", "citrus keeps the toffee apple bright and fun rather than sugary."),
           ("Large 80ml size", "the largest spray bottle in the range, for everyday wear."),
           ("A favourite to gift", "a cheerful, crowd-pleasing scent that suits teenagers and adults alike.")],
     faqs=[("What does Nina smell like?", "Bright and sweet: sparkling lemon and lime, then a candy-like toffee apple with gardenia, settling into soft cedarwood and white musk."),
           ("Is Nina a good fragrance for a teenager?", "Yes. Its playful, fruity-sweet character and pretty apple bottle make it a popular first fragrance, though it is equally loved by adults."),
           ("Is there a matching body lotion?", "Yes. Nina Body Lotion shares the same scent and can be layered under the eau de toilette for a softer, longer-lasting trail.")],
     note="EAN 3137370180760 = supplier; stockfile also lists 3137370357476 = Superdrug marketplace 'Nina Rechargeable 80ml EDT Spray'. EDT 80ml = brand site (30/50/80ml) + Superdrug + Lookfantastic + Notino. "
          "Notes = brand site + Notino (lemon, lime / gardenia, toffee apple / cedarwood, white musk); Superdrug adds praline, peony, moonflower, vanilla – left out. "
          "Citrus-floral = brand; citrus floral gourmand = Notino; gourmand = Superdrug. Olivier Cresp = brand + Notino; 2006 = brand + Superdrug. Apple bottle = brand + Notino + Superdrug; Fille d'Ève 1952 = brand. "
          "Brand says the 80ml is refillable (newer edition) – not claimed in the listing since stock may be the older code. Bottle colour not stated (brand pink vs retailers red). Women = supplier + sources.",
     seo_t="Nina Ricci Nina Eau de Toilette 80ml – Women's Citrus Floral",
     seo_d="Shop Nina Ricci Nina 80ml Eau de Toilette for women. A playful citrus floral with lemon, lime, toffee apple and white musk. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Gourmand"], fr=["Citrus", "Fruity", "Floral"], pname="Nina Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Nina Fleur EDT 80ml
frag(bc="3137370357339", vendor=NI, title="Nina Ricci Nina Fleur Eau de Toilette 80ml", gender="Women", size="80", price="46.99", qty=5,
     pyr=[("Top", "Granny Smith Apple, Lemon"), ("Heart", "Orange Blossom, Neroli"), ("Base", "Cedar, White Musk")],
     family="Fruity · Floral · Citrus", best_for="Spring and summer daytime, weekends and casual outings",
     hook="A bright, blooming twist on Nina – crisp green apple and lemon, a sunny heart of orange blossom and neroli, and soft cedar musk.",
     opening="Nina Ricci Nina Fleur Eau de Toilette 80ml is a fresh fruity floral for women, launched in 2022 by perfumer Olivier Cresp as a floral sister to the original Nina. "
             "It opens with juicy Granny Smith apple and a zesty lemon – Nina Ricci uses an upcycled lemon, made from fruit the food industry would otherwise discard. "
             "The heart blooms with orange blossom and neroli, giving it the bright, flowering character its name promises. "
             "It settles on cedar and white musk for a clean, gentle finish. "
             "The formula is vegan and made with 92% ingredients of natural origin.",
     love=[("Nina in bloom", "the playful apple spirit of Nina, made fresher and more floral."),
           ("Clean and vegan", "a vegan formula with 92% natural-origin ingredients and an upcycled lemon."),
           ("Pretty floral bottle", "the apple flacon dressed in a two-toned pink floral print inspired by Nina Ricci fashion."),
           ("Easy everyday wear", "a light, cheerful eau de toilette that suits warm days and casual plans.")],
     faqs=[("How is Nina Fleur different from the original Nina?", "Nina is sweeter, built around toffee apple and gardenia. Nina Fleur is fresher and more floral, pairing crisp green apple and lemon with orange blossom and neroli."),
           ("Is Nina Fleur vegan?", "Yes. Nina Ricci describes Nina Fleur as a vegan eau de toilette made with 92% ingredients of natural origin."),
           ("What does Nina Fleur smell like?", "Crisp and sunny: green apple and lemon up top, a bright orange blossom and neroli heart, and a soft cedar and white musk finish.")],
     note="EAN 3137370357339 = Superdrug marketplace (Nina Fleur EDT 80ml spray; page body says EDP, title EDT – brand calls it EDT). Perfumes Club URL p_357339 (lists 50ml EAN 3137370357322). "
          "Notes = Tendance + Perfumes Club + FragranceNet (Granny Smith apple, lemon / orange blossom, neroli / cedar, white musk); Superdrug same notes untiered. "
          "Fruity floral = brand + Tendance + Superdrug. 2022 = Superdrug + FragranceNet; Olivier Cresp = Tendance + Superdrug. Vegan, 92% natural origin = brand + Tendance + Perfumes Club; upcycled lemon = brand + Perfumes Club. Pink floral-print bottle = brand + Superdrug (pink hue). Women = supplier + sources.",
     seo_t="Nina Ricci Nina Fleur Eau de Toilette 80ml – Women's Fruity Floral",
     seo_d="Shop Nina Ricci Nina Fleur 80ml Eau de Toilette for women. A fresh fruity floral with green apple, orange blossom and white musk. Free UK delivery.",
     of=["Fruity", "Floral", "Citrus"], fr=["Fruity", "Floral", "Citrus"], pname="Nina Fleur Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
