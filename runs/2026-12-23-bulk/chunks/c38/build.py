import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c38"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
AV = "Aveda"

SI = ("Smooth Infusion range facts: plant polymer shield (silicone-free, repels water) + botanical smoothing oil blend of Kalahari melon seed oil and tamanu oil = aveda.com + Harvey Nichols UK; "
      "Kalahari melon = Citrullus lanatus (watermelon) seed oil, tamanu = Calophyllum inophyllum in Next UK INCI. 100% vegan + cruelty free = aveda.com + Harvey Nichols. "
      "Pure-Fume aroma (Australian sandalwood, bergamot, palmarosa) = aveda.com; not stated on HN – only named where aveda.com states it. Supplier gender kept.")

# ---------------------------------------------------------------- 1 Full Spectrum 2NN 80g
item("Haircare", "0018084025376", "Aveda Full Spectrum Pure Tone Hair Colour 80g 2NN", AV, "Unisex", "21.99", 5,
     "Hair Colourant", "80", "g", "hair-color", GPC["hair-care"], {"product-form": ["Cream"]},
     [AV, "Unisex", "Haircare", "Hair Colour", "Full Spectrum", "Permanent Colour", "Dark Brown", "Vegan", "Professional"],
     ("Aveda Full Spectrum Pure Tone Hair Colour 80g 2NN – Dark Brown",
      "Shop Aveda Full Spectrum Pure Tone Hair Colour 80g in 2NN, a vegan, plant-based permanent cream colour for deep, neutral dark brown salon results."),
     "A deep, neutral dark brown from Aveda's plant-based Full Spectrum permanent colour system, made for rich, even results.",
     "Aveda Full Spectrum Pure Tone Hair Colour 80g in shade 2NN is a unisex permanent cream hair colour from Aveda's professional Full Spectrum system. "
     "2NN is a dark brown with a neutral tone, designed to give a natural-looking, even result that blends with the existing base colour. "
     "Full Spectrum Permanent is a protective creme colour built on plant oils and offers grey coverage, and Aveda's hair colours are vegan and cruelty free. "
     "It is a professional colour, mixed with Aveda Color Catalyst developer as directed by an Aveda stylist or educator rather than used as a ready-to-go box dye.",
     [("What's Inside", "<p>One 80g tube of Aveda Full Spectrum permanent cream hair colour in shade 2NN (dark neutral brown).</p>"),
      keys(("Plant oil blend", "Aveda's Full Spectrum Permanent colour is formulated with a blend of plant oils, including castor, sunflower and jojoba."),
           ("Creme formula", "a conditioning permanent colour creme that leaves hair feeling soft.")),
      how("For professional use: mix with Aveda Color Catalyst developer following Aveda's Full Spectrum guidance for the chosen formula.",
          "Apply evenly, process and rinse thoroughly, as directed by the colourist.",
          "Follow the safety instructions supplied with the product, including the allergy alert test, before every colour service.")],
     [("Brand", AV), ("Product Name", "Full Spectrum Pure Tone Hair Colour"), ("Shade", "2NN – dark neutral brown"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "80g / 2.8 oz"), ("Gender", "Unisex"),
      ("Developer", "Aveda Color Catalyst (as directed by the stylist)"), ("Best For", "Deep natural brown results and grey coverage in salon colour")],
     [("Rich, natural depth", "a neutral dark brown that gives a deep, natural-looking colour without warm or ashy bias."),
      ("Plant-based colour", "a creme built on plant oils, from a brand known for botanical haircare."),
      ("Vegan and cruelty free", "Aveda's hair colours are made without animal-derived ingredients and are not tested on animals."),
      ("Generous 80g tube", "plenty of colour for root touch-ups or full-head formulas.")],
     [("What colour is 2NN?", "2NN is a very dark brown with a neutral tone – the double N indicates a neutral result rather than a warm or cool one."),
      ("Can I use it at home like a box dye?", "It is a professional salon colour that needs Aveda Color Catalyst developer and a colourist's formula, so it is best applied by a trained stylist."),
      ("Will it cover grey hair?", "Full Spectrum Permanent is designed to give grey coverage; your colourist will adjust the formula to the amount of grey and your natural base.")],
     "needs-review",
     "NEEDS REVIEW: professional salon colour – no brand-stated mixing ratio/processing time found (left out; only 'mix with Aveda Color Catalyst as directed by stylist' = Target listing for Full Spectrum 3N); "
     "allergy alert test advice kept general (brand wording not found). EAN 18084025376 = Galaxus NL/AT/FR (Aveda Full Spectrum 2NN dark brown). 80g = supplier + Europacosmetica (Galaxus says 80ml). "
     "Neutral/natural dark brown = Galaxus ('dark brown') + Europacosmetica ('natural, neutral-toned result'). Vegan + plant-based = Galaxus + Europacosmetica + Aveda UK colour brochure. "
     "Plant oils (castor, sunflower, jojoba) = Aveda UK colour brochure 2019 + Target 3N listing; grey coverage = Aveda brochure + Europacosmetica. 'Pure Tone' kept from supplier/Europacosmetica name although Aveda brochure lists NN shades as base shades. "
     "Naturally-derived % conflicts (93% brochure vs 96% Target) – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Shampure Nurturing Conditioner 250ml
item("Haircare", "0018084998083", "Aveda Shampure Nurturing Conditioner 250ml", AV, "Unisex", "23.99", 2,
     "Conditioner", "250", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling", "Shine"], "suitable-for-hair-type": ["Fine"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Shampure", "Detangling", "Silicone-Free", "Vegan"],
     ("Aveda Shampure Nurturing Conditioner 250ml – Fine to Medium Hair",
      "Shop Aveda Shampure Nurturing Conditioner 250ml, a vegan, silicone-free daily conditioner that detangles and adds shine with a calming aroma."),
     "A light daily conditioner with Abyssinian oil that detangles and adds shine, wrapped in Aveda's calming aroma of 25 flower and plant essences.",
     "Aveda Shampure Nurturing Conditioner 250ml is a unisex daily conditioner, best for fine to medium hair that wants softness without weight. "
     "It detangles and adds shine while giving lightweight, long-lasting nourishment, so lengths feel smooth rather than coated. "
     "Abyssinian seed oil leads the formula, supported by coconut oil and shea butter, and it is silicone-free. "
     "Its signature calming scent blends 25 flower and plant essences, including lavender, petitgrain and ylang-ylang.",
     [keys(("Abyssinian (crambe abyssinica) seed oil", "the hero oil, for lightweight nourishment and shine."),
           ("Coconut oil", "helps soften and condition."),
           ("Shea butter", "adds smoothness to the lengths.")),
      how("After shampooing with Shampure Nurturing Shampoo, smooth through wet hair, focusing on the lengths and ends.",
          "Leave on for a couple of minutes.",
          "Rinse thoroughly.")],
     [("Brand", AV), ("Product Name", "Shampure Nurturing Conditioner"), ("Product Type", "Daily nourishing conditioner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Best for fine to medium hair"),
      ("Aroma", "Calming blend of 25 flower and plant essences"), ("Best For", "Everyday conditioning and easy detangling")],
     [("Weightless softness", "nourishes without flattening fine or medium hair."),
      ("A calming ritual", "the signature Shampure aroma turns a quick rinse into a moment of calm."),
      ("Silicone-free shine", "detangles and adds gloss without silicones."),
      ("Thoughtful formula", "vegan, cruelty free and largely naturally derived.")],
     [("Will it weigh my hair down?", "No – it is designed for light daily conditioning and is best for fine to medium hair."),
      ("What does it smell like?", "It has Aveda's calming Shampure aroma of 25 flower and plant essences, with notes such as lavender, petitgrain and ylang-ylang."),
      ("Is it silicone-free?", "Yes. It conditions with Abyssinian oil, coconut oil and shea butter instead of silicones.")],
     "done",
     "EAN 0018084998083 = Harvey Nichols UK (Shampure Nurturing Conditioner 250ml, UPC shown) + Target/eBay search hits. 250ml = HN + Aveda UK + Lookfantastic + Cult Beauty. "
     "Abyssinian oil + coconut oil + shea butter = Aveda UK + Lookfantastic + HN INCI. Detangles, shine, lightweight nourishment = Aveda UK + HN. Fine to medium hair = Aveda UK (LF says all hair types). "
     "25 flower/plant essences = Aveda UK + LF + HN; lavender/petitgrain/ylang-ylang = Aveda UK + LF. Silicone-free = Aveda UK + LF. Vegan/cruelty free = Aveda UK + LF. 'Leave 2–3 minutes' = LF only – written as 'a couple of minutes'. "
     "Naturally derived % differs (98% Aveda/HN vs 99% LF) – kept general. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Shampure Nurturing Shampoo 250ml
item("Haircare", "0018084998045", "Aveda Shampure Nurturing Shampoo 250ml", AV, "Women", "23.99", 1,
     "Shampoo", "250", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Fine"]},
     [AV, "Women", "Haircare", "Shampoo", "Shampure", "Nourishing", "Silicone-Free", "Vegan"],
     ("Aveda Shampure Nurturing Shampoo 250ml – Women's Daily Shampoo",
      "Shop Aveda Shampure Nurturing Shampoo 250ml for women, a gentle, vegan daily shampoo with Abyssinian oil and a calming aroma of 25 plant essences."),
     "A gentle, soothing daily shampoo with Abyssinian oil and annatto, scented with Aveda's calming blend of 25 flower and plant essences.",
     "Aveda Shampure Nurturing Shampoo 250ml is a gentle women's daily shampoo that cleanses while giving hair weightless, long-lasting nourishment. "
     "It suits everyday use and is best for fine to medium hair, leaving it clean, soft and easy to manage. "
     "Abyssinian seed oil and annatto seed extract sit in a 95% naturally derived, silicone-free formula. "
     "Wash day becomes a moment of calm thanks to the Shampure aroma, a blend of 25 flower and plant essences with lavender, ylang-ylang and petitgrain.",
     [keys(("Abyssinian (crambe abyssinica) seed oil", "provides lightweight nourishment."),
           ("Annatto seed extract", "a plant extract included in the nourishing formula."),
           ("Glycerin", "helps hair feel soft and comfortable after washing.")),
      how("Massage a small amount into wet hair and scalp.",
          "Rinse thoroughly.",
          "Follow with Shampure Nurturing Conditioner.")],
     [("Brand", AV), ("Product Name", "Shampure Nurturing Shampoo"), ("Product Type", "Gentle daily shampoo"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Hair Type", "All hair types; best for fine to medium hair"),
      ("Aroma", "Calming blend of 25 flower and plant essences"), ("Best For", "Everyday cleansing with a soothing scent")],
     [("Gentle enough for every day", "cleanses without stripping, ideal for regular washing."),
      ("Signature calm", "one of Aveda's best-known aromas, with lavender and ylang-ylang."),
      ("Nourishment without weight", "Abyssinian oil keeps fine hair soft but full."),
      ("95% naturally derived", "a vegan, cruelty-free and silicone-free formula.")],
     [("Is it sulphate-free?", "No. It contains ammonium lauryl sulfate as a cleanser, but it is a gentle, silicone-free formula designed for daily use."),
      ("Which hair types is it best for?", "It works for all hair types and is especially well suited to fine to medium hair that needs light nourishment."),
      ("What should I pair it with?", "Follow with Aveda Shampure Nurturing Conditioner for the full calming, nourishing routine.")],
     "done",
     "EAN 0018084998045 = Harvey Nichols UK (Shampure Nurturing Shampoo 250ml, UPC shown). 250ml = HN + Aveda UK + Lookfantastic + Cult Beauty. "
     "Abyssinian oil + annatto + glycerin = Aveda UK + HN INCI. 95% naturally derived = Aveda UK + HN. Gentle/soothing, weightless long-lasting nourishment = Aveda UK + HN. "
     "25 essences = Aveda UK + HN; lavender/ylang-ylang/petitgrain = Aveda UK (conditioner sources LF also). Fine to medium = Aveda UK FAQ (marketed all hair types). Contains ammonium lauryl sulfate (Aveda UK + HN INCI) – not called sulphate-free. "
     "Silicone-free + vegan/Leaping Bunny = Aveda UK. Supplier gender Women kept (brand markets it unisex; matching conditioner is Unisex in supplier file).")

# ---------------------------------------------------------------- 4 Smooth Infusion Anti-Frizz Conditioner 40ml
item("Haircare", "0018084037447", "Aveda Smooth Infusion Anti-Frizz Conditioner 40ml", AV, "Unisex", "18.99", 5,
     "Conditioner", "40", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling"], "suitable-for-hair-type": ["Colored"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Smooth Infusion", "Anti-Frizz", "Travel Size", "Silicone-Free", "Vegan"],
     ("Aveda Smooth Infusion Anti-Frizz Conditioner 40ml – Travel Size",
      "Shop Aveda Smooth Infusion Anti-Frizz Conditioner 40ml, a travel-size vegan, silicone-free conditioner that detangles and shields hair from humidity."),
     "A travel-size anti-frizz conditioner whose plant polymer shield and Kalahari melon and tamanu oils keep hair smooth in humidity.",
     "Aveda Smooth Infusion Anti-Frizz Conditioner 40ml is the travel size of the unisex anti-frizz conditioner, the second step of the Smooth Infusion regimen. "
     "It moisturises, detangles and softens, helping to tame flyaways and keep hair smoother and sleeker for longer when the air turns humid. "
     "A silicone-free plant polymer shield coats each strand to repel water, while a botanical blend of Kalahari melon seed and tamanu oils smooths the cuticle. "
     "It suits all hair types and textures, from straight to coily, including colour-treated and chemically processed hair.",
     [keys(("Plant polymer shield", "a silicone-free, invisible shield that coats strands and repels humidity."),
           ("Kalahari melon seed oil", "part of the botanical blend that smooths and conditions."),
           ("Tamanu oil", "adds softness and shine to the cuticle.")),
      how("After Smooth Infusion Anti-Frizz Shampoo, massage into wet hair from roots to ends.",
          "Rinse well.",
          "Use daily or as needed – ideal to pack for trips.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Anti-Frizz Conditioner"), ("Product Type", "Anti-frizz conditioner (travel size)"),
      ("Volume", "40ml / 1.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures, incl. colour-treated"),
      ("Formula", "Silicone-free, 99% naturally derived, vegan"), ("Best For", "Frizz control on the go and in humid weather")],
     [("Holiday-ready size", "a 40ml bottle that slips into a wash bag for humid destinations."),
      ("Frizz defence", "helps hair resist humidity and flyaways after washing."),
      ("Silicone-free smoothness", "a plant polymer shield does the work instead of silicones."),
      ("Try before you commit", "an easy way to test the Smooth Infusion routine.")],
     [("Is the 40ml size the same formula as the full size?", "Yes. It is the same Smooth Infusion Anti-Frizz Conditioner in a smaller, travel-friendly bottle."),
      ("Can I use it on coloured hair?", "Yes. Aveda states it is safe for colour-treated and chemically processed hair."),
      ("How does it fight frizz without silicone?", "It uses a plant-derived polymer shield that coats each strand and repels water, helping hair stay smooth in humidity.")],
     "done",
     "EAN 0018084037447 = Harvey Nichols UK (Smooth Infusion Anti-Frizz Conditioner 40ml, UPC shown). 40ml = HN + aveda.com (1.4 fl oz travel size). "
     "Moisturise/detangle/soften/flyaways/humidity = HN + aveda.com. All hair types + textures 1A–4C + colour-treated = HN + aveda.com. 99% naturally derived = HN + aveda.com. " + SI)

# ---------------------------------------------------------------- 5 Smooth Infusion Anti-Frizz Shampoo 200ml
item("Haircare", "0018084037416", "Aveda Smooth Infusion Anti-Frizz Shampoo 200ml", AV, "Unisex", "28.49", 5,
     "Shampoo", "200", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [AV, "Unisex", "Haircare", "Shampoo", "Smooth Infusion", "Anti-Frizz", "Sulphate-Free", "Silicone-Free", "Vegan"],
     ("Aveda Smooth Infusion Anti-Frizz Shampoo 200ml – Sulphate-Free",
      "Shop Aveda Smooth Infusion Anti-Frizz Shampoo 200ml, a sulphate-free, silicone-free vegan shampoo that cleanses, softens and helps repel humidity."),
     "A creamy, sulphate-free anti-frizz shampoo that cleanses and softens while a plant polymer shield helps hair repel humidity.",
     "Aveda Smooth Infusion Anti-Frizz Shampoo 200ml is a unisex smoothing shampoo and the first step of Aveda's Smooth Infusion frizz-control regimen. "
     "It cleanses, moisturises and softens, helping to reduce flyaways and keep humidity from puffing hair up. "
     "The sulphate-free formula gives a creamy rather than bubbly lather, and pairs a silicone-free plant polymer shield with Kalahari melon seed and tamanu oils. "
     "It is 95% naturally derived and suitable for all hair types and textures, including colour-treated and chemically processed hair.",
     [keys(("Plant polymer shield", "an invisible, silicone-free polymer that helps repel water and humidity."),
           ("Kalahari melon seed oil", "helps smooth and condition the hair cuticle."),
           ("Tamanu oil", "a botanical oil for softness and smoothness.")),
      how("Massage into wet hair from roots to ends.",
          "Rinse thoroughly; on fine hair, use a little less product and more water.",
          "Follow with Smooth Infusion Anti-Frizz Conditioner.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Anti-Frizz Shampoo"), ("Product Type", "Sulphate-free anti-frizz shampoo"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures, incl. colour-treated"),
      ("Aroma", "Aveda pure-fume with Australian sandalwood, bergamot and palmarosa"), ("Best For", "Daily washing for frizz-prone hair")],
     [("Sulphate-free cleanse", "a creamy lather that cleans gently and leaves hair soft."),
      ("Humidity helper", "starts building smoothness from the very first step of your routine."),
      ("Fits every texture", "made for straight, wavy, curly and coily hair alike."),
      ("Full-size value", "a 200ml bottle for everyday use at home.")],
     [("Why doesn't it foam much?", "It is sulphate-free, so it creates a creamy lather rather than lots of bubbles – it is still cleansing effectively."),
      ("Is it safe for colour-treated hair?", "Yes. Aveda states it is safe for colour-treated and chemically processed hair."),
      ("Will it work on fine hair?", "Yes – use slightly less product and more water, and rinse thoroughly to keep fine hair light.")],
     "done",
     "EAN 0018084037416 = Harvey Nichols UK (Smooth Infusion Anti-Frizz Shampoo 200ml, UPC shown). 200ml = HN + aveda.com (6.7 fl oz) + Cult Beauty + Lookfantastic. "
     "Sulphate-free + creamy lather + fine-hair tip = HN (aveda.com INCI shows sodium cocoyl isethionate, no sulfates). Cleanses/moisturises/softens/flyaways = HN + aveda.com + Cult Beauty caption. "
     "95% naturally derived = HN + aveda.com. All textures 1A–4C + colour-treated = HN + aveda.com. " + SI)

# ---------------------------------------------------------------- 6 Smooth Infusion Anti-Frizz Shampoo 50ml
item("Haircare", "0018084037409", "Aveda Smooth Infusion Anti-Frizz Shampoo 50ml", AV, "Unisex", "18.99", 5,
     "Shampoo", "50", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [AV, "Unisex", "Haircare", "Shampoo", "Smooth Infusion", "Anti-Frizz", "Travel Size", "Sulphate-Free", "Vegan"],
     ("Aveda Smooth Infusion Anti-Frizz Shampoo 50ml – Travel Size",
      "Shop Aveda Smooth Infusion Anti-Frizz Shampoo 50ml, a travel-size, sulphate-free vegan shampoo that softens hair and helps prevent flyaways."),
     "A pocket-sized, sulphate-free smoothing shampoo – Kalahari melon and tamanu oils plus a plant polymer shield to keep frizz in check while you travel.",
     "Aveda Smooth Infusion Anti-Frizz Shampoo 50ml is the travel size of Aveda's unisex anti-frizz smoothing shampoo. "
     "It gently cleanses, moisturises and softens, helping prevent flyaways so hair starts its day smoother. "
     "Free from sulphate cleansers and silicones, it relies on a plant polymer shield and a botanical blend of Kalahari melon seed and tamanu oils. "
     "It is made for every hair type and texture, from straight to coily, and is safe for colour-treated hair.",
     [keys(("Plant polymer shield", "a 99% naturally derived, silicone-free shield that repels water."),
           ("Kalahari melon seed oil", "smooths the hair surface."),
           ("Tamanu oil", "conditions for softer-feeling lengths.")),
      how("Work into wet hair from roots to ends.",
          "Rinse.",
          "Pair with the Smooth Infusion Anti-Frizz Conditioner, also available in a travel size.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Anti-Frizz Shampoo"), ("Product Type", "Sulphate-free anti-frizz shampoo (travel size)"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures, incl. colour-treated"),
      ("Formula", "Sulphate-free, silicone-free, 95% naturally derived, vegan"), ("Best For", "Travel, gym bags and trying the range")],
     [("Cabin-bag friendly", "a 50ml bottle that fits hand-luggage liquid rules."),
      ("Smooth wherever you go", "keeps your frizz routine consistent away from home."),
      ("Gentle formula", "sulphate-free and silicone-free, yet effective."),
      ("A low-commitment trial", "see how your hair responds before buying the full size.")],
     [("Can I take it in hand luggage?", "Yes. At 50ml it is under the usual 100ml limit for liquids in cabin bags."),
      ("Is it sulphate-free?", "Yes. It is free from sulphate cleansers and silicones."),
      ("How many washes will 50ml give?", "It depends on hair length and thickness; as a travel size it is ideal for a short trip or for trying the formula.")],
     "done",
     "EAN 0018084037409 = Harvey Nichols UK (Smooth Infusion Anti-Frizz Shampoo 50ml, UPC shown). 50ml = HN + aveda.com (1.7 fl oz) + Cult Beauty. "
     "Sulphate-free = HN (50ml + 200ml pages). Cleanses/moisturises/softens/flyaways = HN + aveda.com. 95% / polymer 99% naturally derived = HN + aveda.com. All textures + colour-treated = HN + aveda.com. " + SI)

# ---------------------------------------------------------------- 7 Smooth Infusion Anti-Frizz Conditioner 200ml
item("Haircare", "0018084037454", "Aveda Smooth Infusion Anti-Frizz Conditioner 200ml", AV, "Unisex", "33.49", 5,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling", "Shine"], "suitable-for-hair-type": ["Colored"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Smooth Infusion", "Anti-Frizz", "Detangling", "Silicone-Free", "Vegan"],
     ("Aveda Smooth Infusion Anti-Frizz Conditioner 200ml – Frizz Control",
      "Shop Aveda Smooth Infusion Anti-Frizz Conditioner 200ml, a vegan, silicone-free conditioner with Kalahari melon and tamanu oils for sleek, soft hair."),
     "A silky, silicone-free anti-frizz conditioner with Kalahari melon and tamanu oils that detangles and keeps hair sleek when humidity rises.",
     "Aveda Smooth Infusion Anti-Frizz Conditioner 200ml is a unisex smoothing conditioner and step two of the Smooth Infusion regimen. "
     "It moisturises and softens while making detangling easier, and helps hair stay smoother and sleeker for longer in humid conditions. "
     "Shea butter and a botanical blend of Kalahari melon seed and tamanu oils condition the cuticle, while a silicone-free plant polymer shield helps repel water. "
     "The 99% naturally derived formula suits fine, medium and thick hair in every texture, including colour-treated hair.",
     [keys(("Plant polymer shield", "coats strands to repel humidity, without silicones."),
           ("Kalahari melon seed and tamanu oils", "a botanical smoothing blend for softness and shine."),
           ("Shea butter", "adds richness and helps detangle.")),
      how("Use after Smooth Infusion Anti-Frizz Shampoo.",
          "Massage into wet hair from roots to ends, then rinse.",
          "For very dry or damaged hair, add a weekly Aveda treatment masque.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Anti-Frizz Conditioner"), ("Product Type", "Anti-frizz smoothing conditioner"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine, medium and thick; straight to coily; colour-safe"),
      ("Aroma", "Aveda pure-fume with Australian sandalwood, bergamot and palmarosa"), ("Best For", "Frizz-prone hair and humid days")],
     [("Glides through tangles", "softens and detangles so combing is easy after washing."),
      ("Sleek for longer", "helps hair resist humidity and flyaways between washes."),
      ("Botanical smoothing", "Kalahari melon and tamanu oils instead of silicones."),
      ("A true regimen step", "works hand in hand with the shampoo and Smooth Infusion stylers.")],
     [("Does it work on curly or coily hair?", "Yes. It is designed for every texture from straight to coily, and for fine, medium and thick hair."),
      ("Does it contain silicones?", "No. It uses a plant-derived polymer shield and botanical oils to smooth instead of silicones."),
      ("What if my hair is very dry?", "Use it as your daily conditioner and add a weekly Aveda treatment masque, such as Botanical Repair or Nutriplenish, for extra care.")],
     "done",
     "EAN 0018084037454 = Harvey Nichols UK (UPC shown) + Next UK ingredient sheet AG6735 (EAN 18084037454). 200ml = HN + aveda.com (6.7 fl oz) + Lookfantastic + Cult Beauty. "
     "Shea butter = Next INCI. Moisturise/detangle/soften/humidity = HN + aveda.com. 99% naturally derived = HN + aveda.com. Weekly masque tip = HN + aveda.com. Textures + colour-safe = HN + aveda.com. "
     "Supplier name typo 'Anto-Frizz' corrected. " + SI)

# ---------------------------------------------------------------- 8 Smooth Infusion Perfect Blow Dry 200ml
item("Haircare", "0018084037539", "Aveda Smooth Infusion Perfect Blow Dry 200ml", AV, "Unisex", "34.99", 3,
     "Hair Styling", "200", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [AV, "Unisex", "Haircare", "Blow Dry Spray", "Smooth Infusion", "Heat Protection", "Anti-Frizz", "Vegan"],
     ("Aveda Smooth Infusion Perfect Blow Dry 200ml – Anti-Frizz Spray",
      "Shop Aveda Smooth Infusion Perfect Blow Dry 200ml, a vegan heat-activated spray that protects to 230°C and smooths frizz for a sleek blow-dry."),
     "A lightweight, heat-activated blow-dry spray that turns your dryer into a smoothing tool, with heat protection and a plant polymer shield against humidity.",
     "Aveda Smooth Infusion Perfect Blow Dry 200ml is a unisex, heat-activated anti-frizz spray for a smooth, sleek blow-dry. "
     "Sprayed onto towel-dried hair and activated by the heat of the dryer, it helps hair dry smoother and stay protected from humidity, with Aveda claiming up to 72 hours of frizz defence. "
     "It protects against heat styling up to 450°F (around 230°C), contains UV filters, and combines a silicone-free plant polymer shield with Kalahari melon seed and tamanu oils. "
     "It is best for straight, wavy and curly hair in fine to thick textures; for very curly or coily hair, Aveda recommends the Perfectly Sleek Heat Styling Cream.",
     [keys(("Plant polymer shield", "a silicone-free polymer that coats hair and repels humidity."),
           ("Kalahari melon seed and tamanu oils", "a botanical blend that smooths the cuticle."),
           ("Sand ginger (kaempferia galanga) root extract", "a naturally derived UV filter.")),
      how("Start with clean, towel-dried, detangled hair.",
          "Spray generously in sections from roots to ends.",
          "Blow dry thoroughly – the heat activates the formula. Do not layer with other pre-styling products.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Perfect Blow Dry"), ("Product Type", "Heat-activated anti-frizz blow-dry spray"),
      ("Volume", "200ml / 6.7 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to thick; straight, wavy and curly (1A–3C)"),
      ("Heat Protection", "Up to 450°F / approx. 230°C"), ("Best For", "Sleek blow-drys and humid weather")],
     [("Salon-smooth blow-drys", "heat-activated smoothing that makes a sleek finish easier at home."),
      ("Protection built in", "heat protection to 450°F plus UV filters in one step."),
      ("Long-lasting frizz control", "a humidity shield Aveda says lasts up to 72 hours."),
      ("Silicone-free and vegan", "smooths with a plant polymer instead of silicones.")],
     [("Do I need to blow dry for it to work?", "Yes. The formula is heat-activated, so it needs a thorough blow-dry to deliver its smoothing effect."),
      ("Is it a heat protector?", "Yes. It protects hair against heat styling up to 450°F (around 230°C) and also contains UV filters."),
      ("Is it right for coily hair?", "It is designed for straight, wavy and curly hair; for very curly or coily textures Aveda suggests Smooth Infusion Perfectly Sleek Heat Styling Cream.")],
     "done",
     "EAN 0018084037539 = Next UK ingredient sheet AG6638 (Smooth Infusion Perfect Blow Dry, EAN 18084037539); 200ml = aveda.com (6.7 fl oz) + Cult Beauty + Lookfantastic + Liberty. "
     "Heat-activated, 450°F, UV filters, 72h frizz, 1A–3C, coily → Perfectly Sleek, don't combine with other pre-stylers = aveda.com + Harvey Nichols (50ml page). Sand ginger = Kaempferia galanga in Next INCI + aveda (style-prep page names sand ginger UV filter). "
     "95% naturally derived = aveda.com + HN (not used in copy). 230°C is conversion of 450°F. Title drops 'Spray' per standard name used by Aveda. " + SI)

# ---------------------------------------------------------------- 9 Smooth Infusion Perfectly Sleek Heat Styling Cream 150ml
item("Haircare", "0018084039427", "Aveda Smooth Infusion Perfectly Sleek Heat Styling Cream 150ml", AV, "Unisex", "31.99", 5,
     "Hair Cream", "150", "ml", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [AV, "Unisex", "Haircare", "Styling Cream", "Smooth Infusion", "Curly Hair", "Heat Protection", "Silicone-Free", "Vegan"],
     ("Aveda Smooth Infusion Perfectly Sleek Heat Styling Cream 150ml",
      "Shop Aveda Smooth Infusion Perfectly Sleek Heat Styling Cream 150ml, a vegan cream with murumuru butter for sleek blowouts on curly and coily hair."),
     "A rich, heat-activated styling cream with murumuru butter that helps curly and coily hair blow out sleek and frizz-free until wash day.",
     "Aveda Smooth Infusion Perfectly Sleek Heat Styling Cream 150ml is a unisex, heat-activated smoothing cream created for curly and coily hair. "
     "Used with a blow dryer and flat iron, it helps achieve a sleek blowout or silk press without permanently changing the natural curl pattern, and defends against humidity and frizz until the next wash. "
     "Murumuru butter helps replenish moisture and elasticity, while Kalahari melon seed and tamanu oils and a silicone-free plant polymer shield smooth and protect. "
     "It protects against heat styling up to 450°F (around 230°C) and carries Aveda's pure-fume aroma with bergamot, Australian sandalwood and tonka.",
     [keys(("Murumuru butter", "a vegan butter that helps restore moisture and elasticity."),
           ("Kalahari melon seed and tamanu oils", "the Smooth Infusion botanical blend for a smooth cuticle."),
           ("Plant polymer shield", "silicone-free protection that repels humidity.")),
      how("Apply to clean, towel-dried, detangled hair.",
          "Distribute evenly through each section.",
          "Blow dry, then follow with a flat iron for a sleek finish.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Perfectly Sleek Heat Styling Cream"), ("Product Type", "Heat-activated smoothing cream"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Curly and coily hair (3A–4C), fine to thick; colour-safe"),
      ("Heat Protection", "Up to 450°F / approx. 230°C"), ("Best For", "Blowouts and silk presses on textured hair")],
     [("Made for textured hair", "formulated specifically for curly and coily patterns."),
      ("Sleek without commitment", "smooths for a blowout without permanently altering your curls."),
      ("Lasts to wash day", "humidity and frizz defence that holds until you next wash."),
      ("Moisture as you style", "murumuru butter helps hair stay soft and elastic under heat.")],
     [("Will it straighten my curls permanently?", "No. It helps create a sleek blowout or silk press with heat, and your curl pattern returns after washing."),
      ("Do I need to use heat?", "Yes. It is heat-activated and is designed to be used with a blow dryer followed by a flat iron."),
      ("I have wavy hair – is this the right product?", "For straight, wavy or looser curls, Aveda recommends Smooth Infusion Perfect Blow Dry; this cream is designed for curly and coily textures.")],
     "done",
     "EAN 0018084039427 = Next UK ingredient sheet AF4309 (Aveda Smooth Infusion Perfectly Sleek Heat Styling Cream, EAN 18084039427). 150ml = aveda.com (5 fl oz) + Selfridges + Cult Beauty + Lookfantastic. "
     "Curly/coily 3A–4C, murumuru butter, 450°F, humidity until next wash day, blow dry then flat iron = aveda.com + Harvey Nichols (40ml page); murumuru + tamanu + watermelon (Kalahari melon) seed oil in Next INCI. "
     "Doesn't permanently change curl pattern + wavy → Perfect Blow Dry = HN. Aroma bergamot/sandalwood/tonka = aveda.com only. Retailers call it 'Blow Heating Cream'/'Styling Cream' – title uses Aveda/Next name 'Heat Styling Cream'. "
     "Naturally derived % conflicts (97% vs 99%) – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Smooth Infusion Style-Prep Smoother 100ml
item("Haircare", "0018084854204", "Aveda Smooth Infusion Style-Prep Smoother 100ml", AV, "Unisex", "31.99", 5,
     "Hair Styling", "100", "ml", "hair-treatment", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Leave-In Treatment", "Smooth Infusion", "Pre-Styling", "Anti-Frizz", "Vegan"],
     ("Aveda Smooth Infusion Style-Prep Smoother 100ml – Leave-In Serum",
      "Shop Aveda Smooth Infusion Style-Prep Smoother 100ml, a lightweight, silicone-free leave-in serum that smooths hair and fights frizz before styling."),
     "A weightless pre-styling leave-in that smooths the hair surface and helps hold off frizz, prepping hair for an easier style.",
     "Aveda Smooth Infusion Style-Prep Smoother 100ml is a unisex, lightweight leave-in serum applied to damp hair before styling. "
     "It smooths the surface of the hair so styling is easier, adds weightless hydration and helps defend against humidity and frizz. "
     "The silicone-free formula uses a plant polymer shield with Kalahari melon seed and tamanu oils, and helps protect hair from heat styling. "
     "It suits fine, medium and thick hair from straight to curly, and is safe for colour-treated and chemically processed hair.",
     [keys(("Plant polymer shield", "helps repel moisture from the air to keep frizz down."),
           ("Kalahari melon seed and tamanu oils", "condition and add shine."),
           ("Sand ginger", "a naturally derived UV filter.")),
      how("Rub a small amount between your palms.",
          "Apply through damp hair.",
          "Style as desired.")],
     [("Brand", AV), ("Product Name", "Smooth Infusion Style-Prep Smoother"), ("Product Type", "Leave-in pre-styling smoothing serum"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to thick; straight, wavy and curly (1A–3C)"),
      ("Formula", "Silicone-free, vegan, cruelty free"), ("Best For", "Smoother styling and humid days")],
     [("Styling made easier", "a smoother surface means brushes and tools glide through."),
      ("Light as air", "hydrates without leaving hair heavy or greasy."),
      ("Frizz-fighting prep", "the first line of defence against humidity before you style."),
      ("Simple to use", "a small amount on damp hair, then style as usual.")],
     [("Is it a leave-in or a rinse-out?", "It is a leave-in: apply to damp hair after washing and style as usual without rinsing."),
      ("Will it make fine hair greasy?", "It is lightweight and only a small amount is needed, so it suits fine hair as well as medium and thick."),
      ("Can I use it with Perfect Blow Dry?", "Aveda advises not to combine Perfect Blow Dry with other pre-styling products, so choose one or the other for each style.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 0018084854204 not found online; current Style-Prep Smoother 100ml EAN is 18084037492 (Harvey Nichols + Next UK AF2892). Supplier EAN is probably an earlier formula/packaging – "
     "owner to check pack: claims written from current formula (plant polymer shield, Kalahari melon + tamanu, sand ginger UV filter, heat protection, 72h humidity) = aveda.com how-to article + Harvey Nichols; "
     "450°F and 72h not stated in copy beyond 'helps protect from heat'. Lightweight silicone-free leave-in serum, damp hair, style as desired, 1A–3C, colour-safe = aveda.com + HN. 100ml = HN + Lookfantastic + Cult Beauty + Liberty. "
     "Not combining Perfect Blow Dry with other pre-stylers = aveda.com + HN (Perfect Blow Dry pages). Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
