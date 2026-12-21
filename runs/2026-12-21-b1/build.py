import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
AT, AA, AC, CL = "Atralia", "Aromatherapy Associates", "American Crew", "Clarins"

# ---------------------------------------------------------------- 1 Atralia Prestige Oud EDP 100ml
frag(bc="6297000324838", vendor=AT, title="Atralia Prestige Oud Eau de Parfum 100ml", gender="Unisex",
     size="100", price="29.49", qty=5, pyr=[],
     family="Woody · Oriental", best_for="Evenings and special occasions, autumn and winter",
     hook="A warm, woody oriental built around oud – rich, smooth and made to be noticed.",
     opening="Atralia Prestige Oud Eau de Parfum 100ml, sold by some retailers as Atralia 1878 Prestige Oud, is a unisex woody oriental fragrance from the UAE-based house Atralia. "
             "True to its name, oud sits at the centre of the composition, giving it the deep, resinous woodiness that oud lovers look for, softened by the warmth of an oriental accord. "
             "It has a smooth, woody character that deepens as it wears, settling into a warm, enveloping base that feels refined rather than heavy. "
             "As an eau de parfum it has good presence on the skin and a lasting trail.",
     love=[("Oud for everyone", "a unisex woody oriental that works just as well on him as on her."),
           ("An evening statement", "warm and rich, it suits dinners, celebrations and colder months."),
           ("Middle Eastern craftsmanship", "from a UAE perfume house known for oud-led, oriental fragrances."),
           ("Generous and gift-ready", "a full 100ml bottle that makes an impressive present for a fragrance lover.")],
     faqs=[("What does Prestige Oud smell like?", "Warm and woody, with oud giving a deep, smoky-resinous richness that is rounded off by a smooth oriental warmth."),
           ("Is Prestige Oud for men or women?", "It is a unisex fragrance, so anyone who enjoys rich woody scents can wear it."),
           ("Is it a good choice for oud beginners?", "Yes, if you like warm fragrances: the oud is wrapped in a smooth oriental accord, which makes it more approachable than very raw, smoky ouds.")],
     note="NEEDS REVIEW – notes not confirmed: perfume.com (top grapefruit, saffron, pink pepper / rose, cinnamon, clove / oud, leather, patchouli), FragranceX (two different pyramids on one page) and Husain Fragrance disagree, and perfume.com/FragranceX may share a feed – pyramid left out, please confirm from the box. "
          "Name 'Atralia 1878 Prestige Oud', EDP 100ml, unisex = perfume.com + FragranceX + Husain Fragrance; woody oriental = perfume.com + FragranceX + Husain. Brand UAE = Parfumo only. EAN 6297000324838 not found online. Supplier gender Unisex kept.",
     seo_t="Atralia Prestige Oud Eau de Parfum 100ml – Unisex Woody Oriental",
     seo_d="Shop Atralia Prestige Oud 100ml Eau de Parfum, a unisex woody oriental fragrance built around rich, smooth and warm oud. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental"], pname="Prestige Oud (1878 Prestige Oud)", status="needs-review", **EDP)

# ---------------------------------------------------------------- 2 Atralia Royal Oud EDP 100ml
frag(bc="0850051296330", vendor=AT, title="Atralia Royal Oud Eau de Parfum 100ml", gender="Men",
     size="100", price="29.49", qty=5, pyr=[],
     family="Oriental · Woody", best_for="Evenings, formal occasions and colder days, autumn and winter",
     hook="A bold, woody oud with a fresh citrus lift and a warm, ambery finish.",
     opening="Atralia Royal Oud Eau de Parfum 100ml, also sold as Atralia 1878 Royal Oud, is an oriental woody fragrance listed by us for men, from the UAE-based perfume house Atralia. "
             "The 'royal' in its name comes through as a confident, polished take on oud: a bright citrus opening gives way to a woody heart, and oud provides the deep, regal backbone. "
             "As it dries down, the scent turns warmer and smoother, with sandalwood and amber softening the oud into a rich, lingering trail. "
             "As an eau de parfum it wears with strong presence, ideal when you want a scent that is noticed.",
     love=[("A confident signature", "a masculine-leaning oud with real presence for evenings and special occasions."),
           ("Fresh start, warm finish", "citrus brightness at first, then a smooth woody, ambery drydown."),
           ("Great value oud", "a generous 100ml eau de parfum at an accessible price."),
           ("A strong gift choice", "ideal for anyone who loves rich, Middle Eastern-style fragrances.")],
     faqs=[("What does Royal Oud smell like?", "It starts fresh and citrusy, then turns woody, before settling into a warm, smooth blend of oud, sandalwood and amber."),
           ("Can women wear Royal Oud?", "We list it for men, following our supplier, but most retailers describe it as unisex, so anyone who enjoys bold woody scents may love it."),
           ("When is the best time to wear it?", "Its warmth and depth make it a natural choice for evenings, formal events and the cooler months.")],
     note="NEEDS REVIEW – (1) notes not confirmed: perfume.com, FragranceX (description vs FAQ) and Husain Fragrance give different pyramids – pyramid left out; only bergamot/citrus top and sandalwood/amber base recur, used in general wording. "
          "(2) gender: supplier 'Men' kept, but perfume.com, FragranceX, Nearstore and Husain market it as unisex (often shelved under men's). (3) EAN 0850051296330 is a US-style UPC not found online – please check it against the box. "
          "Name 'Atralia 1878 Royal Oud', EDP 100ml = perfume.com + FragranceX + Nearstore; oriental woody = perfume.com + FragranceX + Husain. Not on Fragrantica/Parfumo.",
     seo_t="Atralia Royal Oud Eau de Parfum 100ml – Men's Oriental Woody",
     seo_d="Shop Atralia Royal Oud 100ml Eau de Parfum for men. A bold oriental woody oud fragrance with citrus, sandalwood and amber. Free UK delivery over £40.",
     of=["Oriental", "Woody"], fr=["Oriental", "Woody"], pname="Royal Oud (1878 Royal Oud)", status="needs-review", **EDP)

# ---------------------------------------------------------------- 3 Aromatherapy Associates Oil to Foam Cleanser 140ml
item("Skincare", "0642498019760", "Aromatherapy Associates Oil to Foam Cleanser 140ml", AA, "Unisex", "17.99", 5,
     "Face Wash", "140", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Liquid"]},
     [AA, "Unisex", "Skincare", "Face Cleanser", "Oil Cleanser", "Makeup Remover", "Squalane", "Niacinamide", "Vegan"],
     ("Aromatherapy Associates Oil to Foam Cleanser 140ml – Face Cleanser",
      "Shop Aromatherapy Associates Oil to Foam Cleanser 140ml. A silky oil that turns to foam, with squalane, niacinamide and rosehip. Free UK delivery over £40."),
     "A silky cleansing oil that melts away make-up, then turns into a soft foam with water – with squalane, niacinamide and rosehip oil.",
     "Aromatherapy Associates Oil to Foam Cleanser 140ml is a unisex face cleanser that starts as a silky oil and transforms into a light foam when you add water. "
     "The oil phase dissolves make-up and everyday impurities, while the foam rinses everything away cleanly, so one step does the work of a gentle double cleanse. "
     "Squalane and rosehip oil help keep skin comfortable rather than stripped, and niacinamide supports a smoother, more even-looking complexion. "
     "True to the brand, it carries a calming blend of essential oils including lavender, ylang ylang, vetiver and sandalwood, turning a daily cleanse into a small moment of calm. It is suitable for vegans.",
     [keys(("Squalane", "a lightweight emollient that helps skin feel soft and supple after cleansing."),
           ("Niacinamide", "vitamin B3, which helps refine the look of the skin's texture and tone."),
           ("Rosehip oil", "a nourishing plant oil that helps keep skin comfortable."),
           ("Essential oils", "lavender, patchouli, ylang ylang, vetiver and sandalwood, with blue tansy and chamomile.")),
      how("Wet your face with warm water.",
          "Dispense one pump into your hands and massage over the face in small circles.",
          "Add a little water to turn the oil into a foam, then rinse thoroughly.")],
     [("Brand", AA), ("Product Name", "Oil to Foam Cleanser"), ("Product Type", "Oil-to-foam face cleanser and make-up remover"),
      ("Volume", "140ml / 4.7 fl oz"), ("Gender", "Unisex"), ("Texture", "Silky oil that turns to foam"),
      ("Suitable For", "Vegans"), ("Best For", "Morning and evening cleansing, all year round")],
     [("Two textures in one", "an oil that lifts make-up, then a foam that rinses clean."),
      ("Clean without tightness", "squalane and rosehip oil help skin feel soft after washing."),
      ("A calming ritual", "a soothing blend of lavender, ylang ylang, vetiver and sandalwood essential oils."),
      ("Vegan formula", "made without animal-derived ingredients.")],
     [("Does it remove make-up?", "Yes. The oil texture breaks down make-up and impurities first, and the foam then rinses them away, so you can use it as your evening cleanse."),
      ("Will it leave my skin feeling oily?", "No. Once you add water it emulsifies into a foam and rinses off cleanly, while squalane and rosehip oil keep the skin comfortable rather than greasy."),
      ("Does it have a scent?", "Yes, a gentle natural aroma from its essential oils, including lavender, ylang ylang, vetiver and sandalwood.")],
     "done",
     "Oil-to-foam cleanser/make-up remover, squalane + niacinamide + rosehip, how-to = brand + Lookfantastic + Pure Beauty. Essential oils = brand INCI + John Lewis. Vegan = brand + John Lewis. 140ml = brand + John Lewis. "
     "Single-source claims left out (Leaping Bunny, pregnancy-safe, all skin types, non-comedogenic). Brand says 'no artificial fragrance' but INCI lists parfum – not used. John Lewis lists it as discontinued. EAN 0642498019760 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Aromatherapy Associates Radiance Boost Serum 30ml
item("Skincare", "0642498019395", "Aromatherapy Associates Radiance Boost Serum 30ml", AA, "Unisex", "20.49", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [AA, "Unisex", "Skincare", "Face Serum", "Radiance", "Alpine Rose", "Prebiotics", "Glow"],
     ("Aromatherapy Associates Radiance Boost Serum 30ml – Glow Serum",
      "Shop Aromatherapy Associates Radiance Boost Serum 30ml. A nourishing face serum with Alpine Rose, Pink Rock Rose and prebiotics for luminous skin."),
     "A nourishing glow serum with Alpine Rose, Pink Rock Rose and prebiotics to bring back radiance to tired-looking skin.",
     "Aromatherapy Associates Radiance Boost Serum 30ml is a unisex face serum designed to nourish the skin and boost its natural luminosity. "
     "Alpine Rose and Pink Rock Rose extracts work alongside prebiotics to support the skin barrier and its natural renewal, helping a dull, tired complexion look brighter and more radiant. "
     "It is applied with the brand's signature tap-and-pinch technique, which makes it easy to work into the skin and turns your routine into a quick facial massage. "
     "Use it on clean skin before your moisturiser for a fresher, healthier-looking glow.",
     [keys(("Alpine Rose", "a hardy mountain plant extract chosen to help support and protect the skin."),
           ("Pink Rock Rose", "a botanical extract included to help skin look calmer and more radiant."),
           ("Prebiotics", "help support the skin's natural balance and barrier.")),
      how("Apply a few drops to clean skin.",
          "Tap the serum gently into the face, then lightly pinch across the skin, working upwards and outwards.",
          "Follow with your usual moisturiser.")],
     [("Brand", AA), ("Product Name", "Radiance Boost Serum"), ("Product Type", "Radiance face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Key Benefit", "Nourishes and boosts luminosity"),
      ("Best For", "Daily use under moisturiser, especially when skin looks dull or tired")],
     [("Instant pick-me-up", "made to bring luminosity back to tired, lacklustre skin."),
      ("Barrier support", "prebiotics help keep the skin balanced and resilient."),
      ("A mini facial", "the tap-and-pinch application feels like a quick massage."),
      ("Easy to layer", "slots in after cleansing and before your moisturiser.")],
     [("What does Radiance Boost Serum do?", "It nourishes the skin and boosts its natural luminosity, using Alpine Rose, Pink Rock Rose and prebiotics to help a dull complexion look brighter and healthier."),
      ("How do I apply it?", "Tap it onto clean skin, then gently pinch across the face, working upwards and outwards, before applying your moisturiser."),
      ("Can I use it with my other skincare?", "Yes. It is a serum, so it sits between cleansing and moisturising in your routine and layers easily under creams.")],
     "done",
     "Radiance/luminosity serum, Alpine Rose + Pink Rock Rose (IBR-Chill) = brand + Next + Lookfantastic + McGrocer; prebiotics = brand + Next + McGrocer; 30ml = Next + Lookfantastic + McGrocer; tap-and-pinch how-to = brand + Lookfantastic. "
     "Single-source left out: dry/dehydrated skin (brand), vegan (Lookfantastic), essential oils (brand). EAN 0642498019395 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 American Crew Heavy Hold Pomade 85g
item("Haircare", "0738678002742", "American Crew Heavy Hold Pomade 85g", AC, "Men", "21.99", 5,
     "Pomade", "85", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Pomade", "Heavy Hold", "High Shine", "Water-Based", "Men's Styling"],
     ("American Crew Heavy Hold Pomade 85g – Men's High Shine Pomade",
      "Shop American Crew Heavy Hold Pomade 85g. A water-based men's pomade with heavy hold and high shine for sleek, sculpted styles. Free UK delivery over £40."),
     "A water-based pomade with heavy hold and high shine for sleek, sculpted styles that stay put.",
     "American Crew Heavy Hold Pomade 85g is a men's styling pomade that delivers a heavy, high hold with a high-shine finish. "
     "It is ideal for sleek, sculpted looks such as slick-backs, side parts and pompadours, keeping hair firmly in place while leaving it glossy. "
     "Being water-based, it washes out easily with shampoo, so there is no heavy build-up at the end of the day. "
     "A small amount goes a long way, making the 85g pot a long-lasting part of your grooming routine.",
     [keys(("Water-based formula", "gives a strong hold that rinses out easily."),
           ("PVP", "a styling polymer that helps hold hair in shape."),
           ("Glycerin", "helps keep the hair flexible rather than stiff.")),
      how("Take a small amount and work it evenly through dry or towel-dried hair.",
          "Comb or shape into your chosen style.",
          "Add a little more for extra hold and shine; wash out with shampoo.")],
     [("Brand", AC), ("Product Name", "Heavy Hold Pomade"), ("Product Type", "Water-based hair pomade"),
      ("Size", "85g / 3 oz"), ("Gender", "Men"), ("Hold", "Heavy"), ("Shine", "High"),
      ("Best For", "Slick-backs, side parts and sculpted classic styles, every day")],
     [("Serious hold", "keeps structured styles in place from morning to night."),
      ("Glossy finish", "high shine for a polished, classic barbershop look."),
      ("Easy to wash out", "water-based, so it shampoos out without residue."),
      ("Classic styling", "made for timeless looks such as slick-backs, side parts and pompadours.")],
     [("How strong is the hold?", "Heavy. American Crew describes it as a high, heavy hold, made for sleek, structured styles that need to stay put."),
      ("Is it hard to wash out?", "No. It is water-based, so it rinses out with an ordinary shampoo."),
      ("Should I use it on wet or dry hair?", "Either works: American Crew recommends working a small amount evenly through dry or towel-dried hair, then styling as desired.")],
     "done",
     "Water-based, heavy hold, high shine, washes out = brand + Ulta + Lookfantastic/Superdrug; how-to = brand + Ulta (identical); 85g/3oz = brand + Superdrug + John Lewis; PVP, glycerin = brand INCI + Ulta INCI. "
     "EAN 0738678002742 = Superdrug marketplace (85g) only; brand page shows a different (US) barcode. Hair-type wording single-source – left general. Supplier gender Men kept.")

# ---------------------------------------------------------------- 6 American Crew Medium Hold Pomade 50g
item("Haircare", "0738678002797", "American Crew Medium Hold Pomade 50g", AC, "Men", "19.49", 3,
     "Pomade", "50", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Pomade", "Medium Hold", "High Shine", "Water-Based", "Travel Size"],
     ("American Crew Medium Hold Pomade 50g – Men's High Shine Pomade",
      "Shop American Crew Medium Hold Pomade 50g. The classic water-based pomade with flexible medium hold and high shine with lanolin. Free UK delivery over £40."),
     "The classic American Crew pomade – flexible medium hold and high shine for polished, restylable looks.",
     "American Crew Medium Hold Pomade 50g is the brand's classic men's pomade, giving a flexible medium hold with a high-shine finish. "
     "It suits polished, traditional styles – slick-backs, neat side parts and controlled textured looks – while staying pliable enough to restyle through the day. "
     "Lanolin helps give that soft, flexible hold, and the water-based formula shampoos out easily without build-up. "
     "The compact 50g size is handy for travel, the gym bag or trying the formula for the first time.",
     [keys(("Lanolin", "helps create a flexible, pliable hold."),
           ("Glycerin", "helps keep hair soft and manageable."),
           ("Water-based formula", "rinses out easily with shampoo.")),
      how("Rub a small amount between your palms.",
          "Work it evenly through damp or dry hair.",
          "Comb or shape into style, and restyle as needed during the day.")],
     [("Brand", AC), ("Product Name", "Pomade (Medium Hold, High Shine)"), ("Product Type", "Water-based hair pomade"),
      ("Size", "50g / 1.75 oz"), ("Gender", "Men"), ("Hold", "Medium, flexible"), ("Shine", "High"),
      ("Hair Type", "Straight to curly hair"), ("Best For", "Classic polished styles, everyday wear and travel")],
     [("Hold that moves with you", "flexible enough to rework your style during the day."),
      ("Polished shine", "a high-shine finish for neat, classic looks."),
      ("No build-up", "water-based, so it washes out easily."),
      ("Travel-friendly", "a compact 50g pot for your bag or gym kit.")],
     [("What is the difference between this and Heavy Hold Pomade?", "This is American Crew's classic pomade with a medium, flexible hold for restylable looks; Heavy Hold Pomade gives a firmer hold for more structured styles. Both have a high shine."),
      ("Does it work on curly hair?", "Yes. It is designed for straight through to curly hair and can be worked through damp or dry hair."),
      ("Is this the same formula as the 85g pot?", "Yes, it is the same Pomade in a smaller 50g size, ideal for travel or trying it out.")],
     "done",
     "Brand name 'Pomade' (medium hold, high shine); EAN 0738678002797 = 50g on Superdrug + aio.lv + brand UPC list (1.7 oz). Medium flexible hold, high shine, water-based, lanolin = brand + Superdrug + Notino; glycerin = brand + Notino INCI; how-to = brand + Notino + Lookfantastic; "
     "straight to curly = brand + Notino. 50g = Lookfantastic + Superdrug + aio.lv. Safflower oil brand-only – left out. Supplier gender Men kept (the 85g draft is listed Unisex).")

# ---------------------------------------------------------------- 7/8 Clarins Tinted Oleo-Serum 30ml
def oleo(bc, shade, price, qty, shade_spec, shade_q, shade_a, note, status="done"):
    item("Makeup", bc, f"Clarins Tinted Oleo-Serum 30ml – {shade}", CL, "Unisex", price, qty,
         "Tinted Serum", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
         [CL, "Unisex", "Makeup", "Foundation", "Skin Tint", "Tinted Serum", "Oleo-Serum", shade, "Dry Skin"],
         (f"Clarins Tinted Oleo-Serum 30ml – {shade} Serum Foundation",
          f"Shop Clarins Tinted Oleo-Serum 30ml in {shade}. A skincare skin tint with hazelnut, jojoba and squalane for a light buildable glow. Free UK delivery over £40."),
         "A skincare-first skin tint that evens and illuminates – mineral pigments blended with hazelnut oil, jojoba oil and plant squalane.",
         f"Clarins Tinted Oleo-Serum 30ml in shade {shade} is a tinted serum foundation – Clarins' first tinted skincare serum – that combines mineral pigments with a nourishing blend of plant oils. "
         "Its Tri-Oleo Complex of hazelnut oil, organic jojoba oil and plant squalane helps keep the skin comfortable, while ceramide NP and vitamin E support the skin's moisture barrier. "
         "Coverage is light and buildable drop by drop: two drops for a natural glow, three to even the complexion, four or more for fuller coverage. "
         "The finish is a luminous, shine-free glow. The formula is 98% natural-origin and suits normal to dry skin, even very dry skin.",
         [keys(("Tri-Oleo Complex", "hazelnut oil, organic jojoba oil and plant squalane to nourish and comfort the skin."),
               ("Ceramide NP", "helps support the skin's barrier."),
               ("Vitamin E (tocopherol)", "an antioxidant that helps protect the skin."),
               ("Mineral pigments", "titanium dioxide and iron oxides give the tint.")),
          how("Shake well before use.",
              "Apply 2–4 drops to clean, moisturised skin with your fingertips, a brush or a sponge.",
              "Blend from the centre of the face outwards, adding drops where you want more coverage.")],
         [("Brand", CL), ("Product Name", "Tinted Oleo-Serum"), ("Shade", shade_spec),
          ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage", "Light to medium, buildable"),
          ("Finish", "Natural, luminous, shine-free"), ("Skin Type", "Normal to dry, including very dry"),
          ("Best For", "Everyday no-make-up make-up, all year round")],
         [("Skincare and colour in one", "a serum texture with plant oils that cares for skin while it evens tone."),
          ("Coverage by the drop", "build from a sheer glow to fuller coverage, exactly as you like it."),
          ("Comfort for dry skin", "oils, ceramide and vitamin E keep the complexion supple."),
          ("Mostly natural", "a 98% natural-origin formula from Clarins.")],
         [(shade_q, shade_a),
          ("Is it a foundation or a serum?", "Both, in a way: it is a skin tint with a serum-like, oil-based texture, giving light buildable coverage while plant oils, ceramide NP and vitamin E care for the skin."),
          ("Does it contain SPF?", "No. It does not contain sun protection, so apply your usual SPF in the morning.")],
         status, note + " EAN %s = Superdrug marketplace only (Lyko lists the shade as discontinued)." % bc +
         " Tinted serum foundation, Tri-Oleo Complex (hazelnut, organic jojoba, plant squalane), mineral pigments = Clarins UK/AU/USA + Boots + Sephora + Lyko; ceramide NP + tocopherol = Clarins AU + USA + Sephora; 98% natural = Clarins UK/AU/USA + Lyko + Sephora; "
         "2/3/4 drops coverage = Clarins UK + Boots + Lyko + Sephora; luminous shine-free finish = Clarins AU + USA; normal-dry skin = Clarins USA + AU + Lyko; how-to = Boots + Sephora + Lyko + Clarins USA. No SPF stated anywhere. Shade count disputed (10/11) – not stated. Supplier gender Unisex kept.")

oleo("3666057161537", "02.5", "25.49", 5, "02.5 – light-medium",
     "What skin tone is shade 02.5?", "02.5 is a light-medium shade. As the coverage is light and buildable, it blends easily into skin that sits around light to mid tones.",
     "Shade 02.5 light-medium = Superdrug ('light to mid tones') + Sephora UK ('light-medium'); no undertone given anywhere.")
oleo("3666057161551", "04", "23.49", 3, "04",
     "How do I choose the right shade?", "Because the coverage is light and the oils let it melt into the skin, it is forgiving – match it along the jawline in daylight. If in doubt between two shades, go for the one that disappears into your skin.",
     "Shade 04 depth/undertone conflicting (Superdrug: light, neutral-to-warm; Sephora UK: medium) – no shade description given.")

# ---------------------------------------------------------------- 9 Aromatherapy Associates Deep Relax Sleep Well Body Butter 50ml
item("Bath & Body", "0642498015663", "Aromatherapy Associates Deep Relax Sleep Well Body Butter 50ml", AA, "Unisex", "13.49", 5,
     "Body Butter", "50", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [AA, "Unisex", "Bath & Body", "Body Butter", "Deep Relax", "Sleep", "Vetiver", "Travel Size"],
     ("Aromatherapy Associates Deep Relax Sleep Well Body Butter 50ml",
      "Shop Aromatherapy Associates Deep Relax Sleep Well Body Butter 50ml. A rich evening body butter with vetiver, chamomile and sandalwood oils for sleep."),
     "A rich, calming evening body butter with vetiver, chamomile and sandalwood essential oils to help you unwind before sleep.",
     "Aromatherapy Associates Deep Relax Sleep Well Body Butter 50ml is a unisex, ultra-hydrating body butter made for the end of the day. "
     "It leaves skin soft and nourished, while its Deep Relax blend of essential oils – vetiver, chamomile and sandalwood, with ylang ylang – creates a soothing, grounding aroma designed to help you wind down for a restful night. "
     "Jojoba esters, sunflower seed oil and aloe leaf juice help keep skin comfortable and moisturised. "
     "The 50ml size slips easily into a wash bag, making it a lovely travel companion or an introduction to the Deep Relax range.",
     [keys(("Vetiver, chamomile and sandalwood", "the Deep Relax essential oil blend, known for its calming, earthy aroma."),
           ("Jojoba esters and sunflower seed oil", "help nourish and soften the skin."),
           ("Aloe leaf juice", "helps soothe and hydrate.")),
      how("After a bath or shower, massage over the body in circular motions.",
          "Focus on drier areas such as elbows, knees and heels.",
          "Breathe in the aroma as you apply it to help you relax before bed.",
          "For adults only; avoid broken skin.")],
     [("Brand", AA), ("Product Name", "Deep Relax Sleep Well Body Butter"), ("Product Type", "Evening body butter"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Scent", "Calming, earthy – vetiver, chamomile, sandalwood"),
      ("Best For", "Evening body care and bedtime routines, travel")],
     [("A bedtime ritual", "the Deep Relax aroma turns moisturising into a moment to unwind."),
      ("Soft, nourished skin", "rich hydration with jojoba esters, sunflower oil and aloe."),
      ("Travel size", "a 50ml pot that fits easily into your weekend bag."),
      ("A thoughtful gift", "ideal for anyone who needs a little help switching off.")],
     [("What does Deep Relax smell like?", "Earthy, warm and soothing – grounding vetiver and sandalwood softened by gentle chamomile and a touch of floral ylang ylang."),
      ("When should I use it?", "In the evening, after your bath or shower, as part of a wind-down routine before bed."),
      ("Is it the same as the Deep Relax Body Butter?", "Yes – the brand now calls this 50ml travel size Deep Relax Body Butter, while some retailers sell it as Sleep Well Body Butter. It is the same nourishing, calming body butter.")],
     "done",
     "Name: brand 'Travel Deep Relax Body Butter 50ml', Lookfantastic 'Sleep Well Body Butter 50ml', Harrods 200ml 'Deep Relax Sleep Well Body Butter'. Hydrating evening body butter for sleep = brand + Lookfantastic; vetiver, sandalwood, chamomile = brand + Lookfantastic + Harrods; ylang ylang = Lookfantastic + Harrods; "
     "jojoba esters, sunflower oil, aloe = brand INCI + Lookfantastic; how-to = Lookfantastic + Harrods (+ brand). Adults only = brand + Lookfantastic. Vegan/Leaping Bunny/MTick brand-only – left out. EAN 0642498015663 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aromatherapy Associates Revive Body Gel 200ml
item("Bath & Body", "0642498000829", "Aromatherapy Associates Revive Body Gel 200ml", AA, "Unisex", "17.99", 5,
     "Body Gel", "200", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [AA, "Unisex", "Bath & Body", "Body Gel", "Revive", "Grapefruit", "Rosemary", "Invigorating"],
     ("Aromatherapy Associates Revive Body Gel 200ml – Invigorating",
      "Shop Aromatherapy Associates Revive Body Gel 200ml. A cooling leave-on body gel with grapefruit, rosemary and juniper oils. Free UK delivery over £40."),
     "A lightweight, cooling leave-on body gel with grapefruit, rosemary and juniper berry oils to wake up skin and senses.",
     "Aromatherapy Associates Revive Body Gel 200ml is a unisex, leave-on body gel – not a shower gel – that you massage into the skin after bathing for an instant refresh. "
     "Its light, cooling texture absorbs quickly, while the Revive blend of grapefruit, rosemary and juniper berry essential oils, supported by citrus, peppermint, eucalyptus and pine oils, gives an invigorating, uplifting aroma. "
     "Massaged in daily, it helps skin look more even in tone and texture, and you can focus it on areas such as the hips, thighs and stomach. "
     "It makes an energising start to the day or a reviving lift after exercise.",
     [keys(("Grapefruit, rosemary and juniper berry", "the signature Revive essential oils, fresh and invigorating."),
           ("Peppermint, eucalyptus and pine", "add a cool, clarifying lift."),
           ("Lightweight gel base", "cools and absorbs quickly.")),
      how("After a shower or bath, massage into the skin until absorbed.",
          "Focus on areas such as the hips, thighs, stomach, ankles and feet.",
          "Use daily for best results.",
          "For adults only; consult a doctor before use if pregnant.")],
     [("Brand", AA), ("Product Name", "Revive Body Gel"), ("Product Type", "Leave-on body gel"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Texture", "Lightweight, cooling gel"),
      ("Scent", "Fresh, citrusy and herbal"), ("Best For", "Mornings, after exercise and warm weather")],
     [("Instant wake-up", "a cooling gel and zesty oils that refresh skin and mind."),
      ("Light and fast-absorbing", "no heavy or sticky feel, so you can dress straight away."),
      ("Smoother-looking skin", "daily massage helps skin look more even in tone and texture."),
      ("Spa-style aromatherapy", "a fresh blend of grapefruit, rosemary and juniper berry.")],
     [("Is it a shower gel?", "No. Revive Body Gel is a leave-on treatment: massage it into clean skin after your shower or bath and let it absorb."),
      ("What does it smell like?", "Fresh and invigorating – zesty grapefruit and citrus with herbal rosemary, crisp juniper berry and a cool touch of peppermint and eucalyptus."),
      ("Can I use it during pregnancy?", "It is intended for adults, and the brand advises consulting your doctor before use if you are pregnant.")],
     "done",
     "Supplier form 'Body Gel' correct – it is a LEAVE-ON body gel (not a wash) = Lookfantastic + Boots + thebeautiful + brand. Lightweight cooling = brand + Superdrug + thebeautiful; grapefruit, rosemary, juniper berry = brand + Boots + Lookfantastic + thebeautiful + Superdrug; "
     "other oils = Boots + Lookfantastic; even tone/texture = Boots + Lookfantastic; how-to and target areas = Boots (+ Lookfantastic); adults/pregnancy = Boots + brand. EAN 0642498000829 = Superdrug marketplace. Boots shows it temporarily unavailable. Supplier gender Unisex kept.")

write_outputs()
