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
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
AD, AA, AV, CL, RI, SDJ, BE = "Auraa Desire", "Aromatherapy Associates", "Aveda", "Clarins", "Rituals", "Sol de Janeiro", "Basic Essentiel"
CONC = "Supplier form column says Eau de Parfum, but the supplier name and all sources say Extrait de Parfum – Extrait used. "
MAKER = "UAE brand = Parfumo + Beautyworld Saudi exhibitor list (Savia Perfume Industry). "

# ---------------------------------------------------------------- 1 Auraa Desire Beyond Time Extrait 100ml
frag(bc="6290360832173", vendor=AD, title="Auraa Desire Beyond Time Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Bergamot, Pink Pepper, Raspberry"), ("Heart", "Orris, Caramel, Jasmine, Cardamom"),
          ("Base", "Virginia Cedarwood, Benzoin, Styrax, Patchouli, Peru Balsam, Musk, Vanilla, Leather")],
     family="Oriental · Woody", best_for="Evenings and special occasions, autumn and winter",
     hook="A rich oriental woody scent where sparkling raspberry and pink pepper melt into caramel, leather and vanilla.",
     opening="Auraa Desire Beyond Time Extrait de Parfum 100ml is a unisex oriental woody fragrance from the UAE house Auraa Desire. "
             "It opens with a bright, juicy burst of bergamot and raspberry, given a gentle spark by pink pepper. "
             "The heart turns softer and more indulgent, with powdery orris and warm cardamom wrapped around a touch of caramel and jasmine. "
             "As it dries down, cedarwood, balsams and resins build a deep, smooth base, with leather and vanilla leaving a warm, lingering finish that lives up to the promise of a scent that lasts beyond the moment. "
             "As an extrait de parfum, it is a concentrated formula with a rich, long-lasting presence on the skin.",
     love=[("Fruit meets leather", "a playful raspberry opening that grows into something dark, warm and grown-up."),
           ("Concentrated strength", "an extrait formula, so a few sprays are all you need."),
           ("Shared by everyone", "a unisex scent that suits anyone who loves warm, ambery fragrances."),
           ("A gift with presence", "a full 100ml bottle that makes a generous present for evening-scent lovers.")],
     faqs=[("What does Beyond Time smell like?", "It starts fruity and peppery, softens into a powdery, slightly sweet heart, then settles into a warm blend of woods, resins, leather and vanilla."),
           ("Is Beyond Time a daytime or evening fragrance?", "Its warmth and depth make it best for evenings, dinners and the colder months, though a single spray can work on a cool day."),
           ("What is the difference between extrait de parfum and eau de parfum?", "An extrait de parfum has a higher concentration of perfume oils than an eau de parfum, so it usually feels richer and stays on the skin for longer.")],
     note=CONC + "Pyramid identical on ArabicParfums + eBay (EAN 6290360832173 match) + Orioudh + FilledWithBarakah; Qudo (EAN match) gives a different saffron/rose/oud pyramid and Parfumo entry looks unreliable – both ignored. "
          "Oriental woody = ArabicParfums + Qudo. " + MAKER + "Unisex = ArabicParfums + eBay + Perfume Specialist (Orioudh/fresh-store say men) – supplier Unisex kept. 'Inspired by Ombré Leather' single-source – not used.",
     seo_t="Auraa Desire Beyond Time Extrait de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Auraa Desire Beyond Time Extrait de Parfum 100ml, a unisex oriental woody scent of raspberry, caramel, leather and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody"], fr=["Oriental", "Woody", "Vanilla"], pname="Beyond Time", **EXT)

# ---------------------------------------------------------------- 2 Auraa Desire Desert Dew Extrait 100ml
frag(bc="6290360832388", vendor=AD, title="Auraa Desire Desert Dew Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Saffron, Tangerine, Peony, Iris"), ("Heart", "Violet, Nutmeg, Cashmere Wood, Sandalwood"),
          ("Base", "Patchouli, Dry Woods, Moss, Musk")],
     family="Woody · Floral", best_for="Day to evening, all year round, especially spring and autumn",
     hook="A soft, airy woody floral where saffron and tangerine glow over violet, sandalwood and creamy cashmere wood.",
     opening="Auraa Desire Desert Dew Extrait de Parfum 100ml is a unisex woody floral fragrance from the UAE house Auraa Desire. "
             "True to its name, it captures the contrast of warm desert air and cool morning freshness: saffron brings a dry, golden warmth while tangerine, peony and iris add a fresh, dewy lift. "
             "In the heart, violet and a hint of nutmeg drift over cashmere wood and sandalwood, giving a smooth, skin-like softness. "
             "The drydown is quietly earthy, with patchouli, dry woods and moss grounded by clean musk. "
             "As an extrait de parfum, it is a concentrated formula that stays close and lasting on the skin.",
     love=[("Warm yet fresh", "saffron warmth balanced by bright citrus and soft florals."),
           ("Easy to wear", "a smooth woody floral that moves comfortably from office to evening."),
           ("Made for everyone", "unisex, so it suits anyone drawn to soft, woody scents."),
           ("Long-lasting extrait", "a concentrated formula, so a little goes a long way.")],
     faqs=[("What does Desert Dew smell like?", "Golden saffron and juicy tangerine at first, then a soft floral heart of violet over creamy woods, finishing earthy and musky."),
           ("Is Desert Dew suitable for everyday wear?", "Yes. It is softer than many oud-led Middle Eastern scents, so it works for daytime as well as evenings."),
           ("Is it a good gift?", "It makes a thoughtful gift for anyone who likes woody, skin-close fragrances, and as a unisex scent it is easy to choose for him or her.")],
     note=CONC + "Pyramid identical on Superdrug (EAN 6290360832388 match) + DubaiPerfumeShop + ArabicParfums (cashmeran) + eBay (EAN match, no dry woods). Woody floral = Superdrug + ArabicParfums. " + MAKER +
          "Unisex = Superdrug + ArabicParfums + eBay (Parfumo says women) – supplier Unisex kept. 'Reminds of Santal 33' single-source – not used.",
     seo_t="Auraa Desire Desert Dew Extrait de Parfum 100ml – Unisex Woody Floral",
     seo_d="Shop Auraa Desire Desert Dew Extrait de Parfum 100ml, a unisex woody floral with saffron, tangerine, violet and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Floral"], fr=["Woody", "Floral", "Sandalwood"], pname="Desert Dew", **EXT)

# ---------------------------------------------------------------- 3 Auraa Desire Destiny Extrait 100ml
frag(bc="6290360832197", vendor=AD, title="Auraa Desire Destiny Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Bergamot, Lemon, Verbena"), ("Heart", "Jasmine, Rose, Ylang-Ylang, Geranium"),
          ("Base", "Oud, Nutmeg, Cedarwood, Ambergris")],
     family="Floral · Oriental · Spicy", best_for="Evenings and special occasions, spring through winter",
     hook="A radiant floral oriental where bright citrus opens onto rose and jasmine, then deepens into spiced oud.",
     opening="Auraa Desire Destiny Extrait de Parfum 100ml is a unisex floral oriental fragrance from the UAE house Auraa Desire. "
             "It begins fresh and luminous, with bergamot, lemon and verbena giving a crisp citrus sparkle. "
             "A lush bouquet of jasmine, rose, ylang-ylang and geranium forms the heart, rich and full without feeling heavy. "
             "As it settles, oud and nutmeg bring a warm, spicy depth, with cedarwood and ambergris rounding it into a smooth, lingering trail. "
             "As an extrait de parfum, it is a concentrated formula with a long-lasting presence.",
     love=[("Bright to deep", "a fresh citrus start that turns into a rich floral heart and a warm oud finish."),
           ("A gentle introduction to oud", "the oud sits under florals and citrus, so it feels approachable rather than smoky."),
           ("For him or her", "unisex, with a floral heart and a woody base that suit everyone."),
           ("Celebration-ready", "a polished scent for weddings, dinners and special evenings.")],
     faqs=[("What does Destiny smell like?", "Fresh lemon and bergamot first, then a bouquet of rose, jasmine and ylang-ylang, before a warm, spicy finish of oud, nutmeg, cedarwood and ambergris."),
           ("Can men wear Destiny?", "Yes. It is a unisex fragrance, and the oud, nutmeg and cedarwood base gives the florals a warmth that suits men as well as women."),
           ("When is the best time to wear it?", "It shines in the evening and at special occasions, and its fresh opening also makes it pleasant on milder spring days.")],
     note=CONC + "Pyramid identical on FrenchArabianPerfume (EAN 6290360832197 match) + ArabicParfums; EAN also on Jomashop + Parfüm365 (Extrait). Galaxus lists a different EAN/garbled pyramid – ignored. "
          "Family: oriental floral (ArabicParfums), sweet floral & spicy oud (FrenchArabianPerfume). " + MAKER + "Unisex = Jomashop + FrenchArabianPerfume + ArabicParfums. 'Inspired by Roja Amber Aoud' single-source – not used.",
     seo_t="Auraa Desire Destiny Extrait de Parfum 100ml – Unisex Floral Oriental",
     seo_d="Shop Auraa Desire Destiny Extrait de Parfum 100ml, a unisex floral oriental with lemon, rose, jasmine and warm spiced oud. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Spicy"], fr=["Floral", "Rose", "Jasmine"], pname="Destiny", **EXT)

# ---------------------------------------------------------------- 4 Aromatherapy Associates Rose Pink Clay Mask 200ml
item("Skincare", "0642498013164", "Aromatherapy Associates Rose Pink Clay Mask 200ml", AA, "Unisex", "17.99", 5,
     "Face Mask", "200", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     [AA, "Unisex", "Skincare", "Face Mask", "Clay Mask", "Hair Mask", "Pink Clay", "Rose", "Vegan"],
     ("Aromatherapy Associates Rose Pink Clay Mask 200ml – Face & Hair Mask",
      "Shop Aromatherapy Associates Rose Pink Clay Mask 200ml. A multi-use pink clay mask for face, body, hair and scalp with sweet almond oil and rose."),
     "A multi-use pink clay mask that draws out impurities from face, body, hair and scalp, wrapped in a soft rose, geranium and palmarosa aroma.",
     "Aromatherapy Associates Rose Pink Clay Mask 200ml is a unisex treatment mask designed to work wherever you need it – on the face, body, hair and scalp. "
     "French pink clay helps lift away impurities and build-up, while sweet almond oil and shea butter condition, so skin and hair are left feeling clean and soft rather than dry. "
     "A blend of rose, geranium and palmarosa essential oils gives it a floral aroma, turning ten minutes of masking into a calming self-care ritual. "
     "The full 200ml jar gives plenty of product for regular treatments across face, body and hair.",
     [keys(("French pink clay", "a gentle clay that helps draw out impurities from skin, hair and scalp."),
           ("Sweet almond oil", "a nourishing plant oil that helps condition skin and hair."),
           ("Shea butter", "a rich butter that helps keep skin and hair soft."),
           ("Rose, geranium and palmarosa", "the essential oil blend that gives the mask its floral aroma.")),
      how("For hair and scalp, comb through dry hair before shampooing; for face or body, sweep over the skin before cleansing.",
          "Breathe in the aroma and leave for 10 minutes.",
          "Rinse off thoroughly. Avoid the eye area and do not use on broken skin.")],
     [("Brand", AA), ("Product Name", "Rose Pink Clay Mask"), ("Product Type", "Multi-use clay mask for face, body, hair and scalp"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Scent", "Floral – rose, geranium and palmarosa"),
      ("Suitable For", "Vegans; contains nuts (sweet almond oil)"), ("Best For", "A weekly pampering treatment, all year round")],
     [("One jar, many uses", "a single mask for face, body, hair and scalp."),
      ("Deep clean without dryness", "clay purifies while almond oil and shea butter condition."),
      ("A floral spa moment", "rose, geranium and palmarosa make masking feel like a treat."),
      ("Vegan formula", "made without animal-derived ingredients.")],
     [("Can I use it on my hair as well as my face?", "Yes. It is designed for face, body, hair and scalp – comb it through dry hair before shampooing, or apply to skin before cleansing."),
      ("How long should I leave it on?", "Leave it for 10 minutes, then rinse thoroughly."),
      ("Is it suitable if I have a nut allergy?", "No. The formula contains sweet almond oil, so it is not suitable for anyone with a nut allergy.")],
     "done",
     "Name/200ml full size = brand + John Lewis + Lookfantastic + Boots.ie; EAN 0642498013164 = Superdrug only. Multi-use face/body/hair/scalp mask = brand + JL + Boots.ie + LF. French pink clay, sweet almond oil, shea, rose/geranium/palmarosa oils = brand INCI + Boots + LF + JL. "
     "How-to (dry hair before shampoo, 10 min, avoid eyes/broken skin) = Boots.ie + LF. Contains nuts = brand + Boots. Vegan = brand FAQ + JL. Single-source left out: skin types (JL), Leaping Bunny (brand), free-from list (JL), pregnancy note (JL). JL/LF show it unavailable/sold out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Basic Essentiel Bare Essentiels Beard & Hair Oil 30ml
item("Skincare", "3430750078399", "Basic Essentiel Bare Essentiels Nourishing Skin, Beard & Hair Oil for Men 30ml", BE, "Men", "17.49", 5,
     "Hair Oil", "30", "ml", "beard-oil", GPC["personal-care"], {},
     [BE, "Men", "Skincare", "Beard Oil", "Hair Oil", "Men's Grooming", "Multi-Use Oil"],
     ("Basic Essentiel Bare Essentiels Skin, Beard & Hair Oil for Men 30ml",
      "Shop Basic Essentiel Bare Essentiels Nourishing Skin, Beard & Hair Oil for Men 30ml – one multifunction grooming oil for face, beard and hair."),
     "One nourishing multifunction oil for men that takes care of skin, beard and hair in a single step.",
     "Basic Essentiel Bare Essentiels Multifunction For Men Nourishing Skin, Beard & Hair Oil 30ml is a men's grooming oil designed to cover three jobs at once. "
     "Instead of separate products for face, facial hair and hair, it gives one simple step to help skin feel comfortable and to leave beards and hair looking softer and better groomed. "
     "The compact 30ml bottle sits easily on a shelf or in a wash bag, making it a straightforward addition to a minimalist routine.",
     [("What It Does", ul(["Nourishes the skin for a more comfortable feel.",
                            "Conditions the beard so it looks softer and neater.",
                            "Adds a groomed finish to hair."])),
      how("Warm a few drops between your palms.",
          "Smooth over the beard and the skin beneath it, or through the lengths of the hair.",
          "Add a little more if needed; a small amount goes a long way.")],
     [("Brand", BE), ("Product Name", "Bare Essentiels Multifunction For Men Nourishing Skin, Beard & Hair Oil"),
      ("Product Type", "Multi-use grooming oil for skin, beard and hair"), ("Volume", "30ml / 1 fl oz"), ("Gender", "Men"),
      ("Best For", "Daily grooming, all year round")],
     [("Three in one", "a single oil for skin, beard and hair keeps your routine simple."),
      ("Softer-feeling beard", "helps facial hair look and feel better groomed."),
      ("Travel-friendly", "a compact 30ml bottle that fits easily in a wash bag."),
      ("An easy gift", "a practical grooming extra for men who like a no-fuss routine.")],
     [("Can I use it on my face as well as my beard?", "Yes. It is a multifunction oil made for skin, beard and hair, so it can be used on the skin under your beard too."),
      ("How much should I use?", "Start with a few drops warmed between your palms, and add more only if your beard or hair needs it."),
      ("Can I use it on the hair on my head?", "Yes. Smooth a small amount through the lengths for a groomed finish.")],
     "needs-review",
     "NEEDS REVIEW – supplier brand 'Basic Essentiel' vs name 'Bare Essentiels': all sources (INCI Beauty EAN page, perfumeshops.co.uk EAN 3430750078399, perfume-click, Cosmetify) use brand Basic Essentiel + product name Bare Essentiels…, so both kept. "
     "Only '30ml men's oil for skin, beard and hair' is confirmed by 2+ sources; ingredients (almond/argan/jojoba/vit E – Cosmetify only), scent (perfumeshops only) and how-to (perfumeshops only) not confirmed – left out, how-to written as general oil guidance; please check the box for ingredients. No brand site or major UK retailer found. "
     "Taxonomy Beard Oil. Supplier category Skincare, gender Men kept.")

# ---------------------------------------------------------------- 6 Aveda Botanical Repair Step 1 Equalizing Primer 250ml
item("Haircare", "0018084018590", "Aveda Botanical Repair Step 1 Equalizing Primer 250ml", AV, "Unisex", "26.99", 5,
     "Hair Styling", "250", "ml", "hair-treatment", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Hair Treatment", "Botanical Repair", "Pre-Colour Primer", "Strengthening", "Vegan", "Professional"],
     ("Aveda Botanical Repair Step 1 Equalizing Primer 250ml – Pre-Colour",
      "Shop Aveda Botanical Repair Step 1 Equalizing Primer 250ml, a vegan professional primer that evens porosity and strengthens hair before colouring."),
     "A professional pre-colour primer that evens out the hair's porosity and strengthens it, so colour goes on more evenly with less breakage.",
     "Aveda Botanical Repair Step 1 Equalizing Primer 250ml is a unisex, professional-use hair treatment from Aveda's Botanical Repair strengthening system. "
     "Used before a colour service, it works inside the hair to even out porosity, so that colour can deposit more evenly from roots to ends. "
     "At the same time it strengthens the hair in a single treatment and helps reduce breakage during the colouring process. "
     "The naturally derived formula is vegan, cruelty-free and silicone-free, and suits all hair types and textures. This is the 250ml salon size.",
     [("What It Does", ul(["Evens out hair porosity before colouring for more uniform results.",
                            "Strengthens hair in one treatment.",
                            "Helps reduce breakage during the colour service."])),
      how("Apply to dry hair before a colour service, or to wet hair after cleansing.",
          "Distribute evenly from roots to ends.",
          "Continue with the colour service as directed by your colourist.")],
     [("Brand", AV), ("Product Name", "Botanical Repair Step 1 Equalizing Primer"), ("Product Type", "Professional pre-colour strengthening primer"),
      ("Volume", "250ml / 8.5 fl oz (salon size)"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures"),
      ("Formula", "Naturally derived, vegan, cruelty-free, silicone-free"), ("Best For", "Preparing hair before colouring, especially porous or uneven lengths")],
     [("More even colour", "balances porosity so colour takes evenly along the hair."),
      ("Stronger hair", "strengthens in one treatment and helps cut breakage during colouring."),
      ("Clean formula", "naturally derived, vegan, cruelty-free and silicone-free."),
      ("Salon-size value", "a generous 250ml professional bottle.")],
     [("Is this a shampoo or a styling product?", "Neither. It is a pre-colour primer, the first step of Aveda's Botanical Repair system, used before colouring to even out porosity and strengthen the hair."),
      ("Can I use it at home?", "It is a professional product made for use with a colour service, so it is best used by a colourist or by experienced home colourers following the colour instructions."),
      ("Does it suit all hair types?", "Yes. It is made for all hair types and textures, and is especially helpful where lengths are more porous than roots.")],
     "needs-review",
     "NEEDS REVIEW – professional/salon-use pre-colour primer (OZ Cosmetics + Maritime Beauty + Aveda trade site), not a retail styling product; supplier form 'Hair Styling'. Key ingredients not confirmed (INCI on EasyCosmetic only) – no ingredient section; EasyCosmetic's 'leave 1–3 min, rinse' directions conflict with others – not used. "
     "EAN 0018084018590 = Qogita + OZ Cosmetics. Evens porosity, strengthens, reduces breakage, vegan, cruelty-free, silicone-free, naturally derived, all hair types, how-to = OZ + Maritime. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Aveda Be Curly Advanced Curl Enhancer Cream 200ml
item("Haircare", "0018084053959", "Aveda Be Curly Advanced Curl Enhancer Cream 200ml", AV, "Unisex", "29.49", 5,
     "Hair Cream", "200", "ml", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [AV, "Unisex", "Haircare", "Curl Cream", "Be Curly Advanced", "Curly Hair", "Anti-Frizz", "Vegan"],
     ("Aveda Be Curly Advanced Curl Enhancer Cream 200ml – Curl Cream",
      "Shop Aveda Be Curly Advanced Curl Enhancer Cream 200ml. A vegan curl cream with plant proteins and kokum butter for defined, frizz-free curls."),
     "A hydrating curl cream that defines waves and curls, fights humidity frizz and adds shine, with plant proteins and kokum butter.",
     "Aveda Be Curly Advanced Curl Enhancer Cream 200ml is a unisex styling cream for wavy and curly hair. "
     "It hydrates and defines each curl, adds shine and helps protect against frizz in humid weather, with up to 72 hours of humidity frizz protection. "
     "A curl-perfecting peptide made from hydrolysed pea and vegetable proteins helps shape and support curls, while kokum seed butter adds softness. "
     "The formula is 98% naturally derived, vegan and cruelty-free.",
     [keys(("Plant protein peptide", "hydrolysed pea and vegetable proteins that help define and support curls."),
           ("Kokum seed butter", "a plant butter that helps keep curls soft and hydrated.")),
      how("Smooth generously through damp hair.",
          "Scrunch or rake through to encourage your curl pattern.",
          "Air-dry or diffuse.")],
     [("Brand", AV), ("Product Name", "Be Curly Advanced Curl Enhancer Cream"), ("Product Type", "Curl-defining styling cream"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Wavy to curly hair"),
      ("Formula", "98% naturally derived, vegan, cruelty-free"), ("Best For", "Everyday curl definition, especially in humid weather")],
     [("Defined, bouncy curls", "hydrates and shapes waves and curls with shine."),
      ("Humidity-proof", "up to 72 hours of frizz protection in high humidity."),
      ("Plant-powered", "a peptide from pea and vegetable proteins plus kokum butter."),
      ("Conscious formula", "98% naturally derived, vegan and cruelty-free.")],
     [("Does it work on wavy hair as well as curls?", "Yes. It is designed for wavy to curly hair, helping define the natural pattern and control frizz."),
      ("Will it help with frizz on humid days?", "Yes. It gives up to 72 hours of frizz protection in high humidity."),
      ("Should I apply it to wet or dry hair?", "Apply it generously to damp hair, then air-dry or use a diffuser.")],
     "done",
     "200ml (also 40ml) = Lookfantastic + Sephora UK + Harrods. Hydrating curl cream, definition, frizz/humidity, shine = LF + Harrods + Sephora UK. Pea/vegetable protein peptide = Sephora UK + M&S; kokum butter = INCI on Sephora UK + LF + Harrods + Cult Beauty. "
     "72h humidity frizz + 98% naturally derived = Sephora UK + M&S. Vegan = 5 retailers; cruelty-free = Sephora UK + M&S + Cult Beauty. Wavy-curly = Sephora UK + M&S. How-to = Sephora UK + LF + Cult Beauty. Single-source left out: % results, citrus scent, 'tight curls' (conflict). EAN 0018084053959 not found online (Aveda prefix fits). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Clarins Tinted Oleo-Serum 30ml 05
item("Makeup", "3666057161568", "Clarins Tinted Oleo-Serum 30ml – 05", CL, "Unisex", "25.49", 4,
     "Tinted Serum", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
     [CL, "Unisex", "Makeup", "Foundation", "Skin Tint", "Tinted Serum", "Oleo-Serum", "05", "Buildable Coverage"],
     ("Clarins Tinted Oleo-Serum 30ml – 05 Tinted Serum Foundation",
      "Shop Clarins Tinted Oleo-Serum 30ml in shade 05. An oil-serum skin tint with hazelnut and jojoba oils for light, buildable and glowy coverage."),
     "A glow-giving oil-serum skin tint in shade 05 – light, buildable colour with hazelnut oil, jojoba oil and plant squalane.",
     "Clarins Tinted Oleo-Serum 30ml in shade 05 is a unisex tinted serum that sits halfway between skincare and foundation. "
     "Mineral pigments even out the complexion, while the Tri-Oleo Complex of hazelnut oil, jojoba oil and plant squalane gives a nourishing, comfortable feel. "
     "You control the coverage by the number of drops, from a sheer glow to a more even, polished finish, and it settles into a natural satin glow that is never greasy. "
     "It suits all skin types.",
     [keys(("Tri-Oleo Complex", "hazelnut oil, jojoba oil and plant squalane for a nourished, comfortable finish."),
           ("Mineral pigments", "provide the light, buildable tint.")),
      how("Apply to clean, moisturised skin.",
          "Use 2 drops for a natural glow, 3 to even out skin tone, 4 or more for fuller coverage.",
          "Blend with fingertips, a brush or a sponge.")],
     [("Brand", CL), ("Product Name", "Tinted Oleo-Serum"), ("Shade", "05"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage", "Light and buildable"),
      ("Finish", "Natural satin glow, non-greasy"), ("Skin Type", "All skin types"),
      ("Best For", "Fresh, natural-looking make-up for every day")],
     [("You choose the coverage", "add drops until it looks just right, from sheer to even."),
      ("A glow, not a shine", "a satin finish that looks healthy without feeling greasy."),
      ("Care in every drop", "plant oils keep the skin feeling soft and comfortable."),
      ("Simple routine", "one step that works like a tinted serum and a light foundation.")],
     [("How many drops should I use?", "Two drops give a natural glow, three help even out your skin tone, and four or more build fuller coverage."),
      ("Is it suitable for oily skin?", "It is designed for all skin types, and its finish is non-greasy, so it can be used on combination and oily skin as well as dry."),
      ("How do I know if shade 05 is right for me?", "As the coverage is light and buildable, shade matching is forgiving – test it along the jawline in daylight and choose the one that melts into your skin.")],
     "done",
     "Shade 05 exists = Superdrug + Next + Sephora UK + Rackhams; EAN 3666057161568 = Superdrug only. Tinted oil-serum hybrid = SD + Sephora + Rackhams + brand. Tri-Oleo Complex (hazelnut, jojoba, plant squalane) + mineral pigments = brand + JL + Next + Sephora. "
     "Natural satin non-greasy finish = JL + Next + Sephora + SD; light buildable coverage = brand + JL + Next + SD; 2/3/4 drops = brand + Sephora; all skin types = Sephora + JL. "
     "Shade 05 depth conflicting (Superdrug: fair-light warm; Sephora UK: medium) – not described. Single-source left out: 98% natural (this run's sources), ceramides, shake before use. JL lists it unavailable. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Rituals Sakura Shampoo & Body Bar 100g
item("Bath & Body", "8719134155068", "Rituals The Ritual of Sakura Shampoo & Body Bar 100g", RI, "Unisex", "19.49", 5,
     "Shampoo", "100", "g", "bar-soap", GPC["body-wash"], {"age-group": ["Adults"], "fragrance": ["Floral"]},
     [RI, "Unisex", "Bath & Body", "Shampoo Bar", "Body Bar", "The Ritual of Sakura", "Cherry Blossom", "Rice Milk", "2-in-1"],
     ("Rituals The Ritual of Sakura Shampoo & Body Bar 100g – 2-in-1 Bar",
      "Shop Rituals The Ritual of Sakura Shampoo & Body Bar 100g. A soap-free, pH-balanced 2-in-1 bar for hair and body with rice milk and cherry blossom."),
     "A soap-free 2-in-1 bar that gently cleanses hair and body, scented with rice milk and cherry blossom.",
     "Rituals The Ritual of Sakura Shampoo & Body Bar 100g is a unisex, solid cleansing bar that washes both hair and body in one step. "
     "Soap-free and pH-balanced, it cleanses without stripping away the natural oils of the skin and hair, and it does not sting the eyes. "
     "Rice milk and cherry blossom extracts give it the soft, floral fragrance of The Ritual of Sakura collection. "
     "With 91% natural-origin ingredients, it is gentle enough for sensitive skin.",
     [keys(("Rice milk", "oryza sativa extract, part of the signature Sakura blend."),
           ("Cherry blossom", "prunus extract that gives the bar its delicate floral character.")),
      how("Lather the bar between wet hands.",
          "Massage the foam into wet skin and hair.",
          "Rinse with warm water. Use morning or evening.")],
     [("Brand", RI), ("Product Name", "The Ritual of Sakura Shampoo & Body Bar"), ("Product Type", "Solid 2-in-1 shampoo and body wash"),
      ("Size", "100g"), ("Gender", "Unisex"), ("Scent", "Floral – rice milk and cherry blossom"),
      ("Formula", "Soap-free, pH-balanced, 91% natural-origin ingredients"), ("Suitable For", "Sensitive skin"),
      ("Best For", "Daily showers, travel and the gym, all year round")],
     [("Two products in one", "one bar for hair and body keeps your shower shelf simple."),
      ("Gentle cleansing", "soap-free and pH-balanced, so it does not strip natural oils."),
      ("Sakura scent", "the soft floral fragrance of rice milk and cherry blossom."),
      ("Travel-friendly", "a solid bar with no liquids to worry about in your bag.")],
     [("Can I really use it on my hair and body?", "Yes. It is a 2-in-1 bar designed to cleanse both hair and skin – simply lather between wet hands and massage in."),
      ("Is it suitable for sensitive skin?", "Yes. It is soap-free and pH-balanced, made to suit sensitive skin, and it does not sting the eyes."),
      ("What does it smell like?", "It has the soft, floral scent of The Ritual of Sakura – rice milk and cherry blossom.")],
     "done",
     "Name/100g = Rituals UK (code 1123018) + Lookfantastic + Beauty Bay; EAN 8719134155068 = galeria.de + bol.com (+ proshop.nl, Marionnaud). Soap-free, pH-balanced 2-in-1, cleanses without stripping = Rituals + Beauty Bay + LF. "
     "Rice milk + cherry blossom = LF + Beauty Bay + bol.com INCI; scent = Rituals + LF + Beauty Bay + galeria. 91% natural origin = Rituals + Beauty Bay + galeria. How-to = Rituals + LF + Beauty Bay + galeria. No sting = Rituals + galeria. Sensitive skin = Rituals + LF. "
     "Single-source left out: vegan (Beauty Bay), plastic-free packaging (Rituals), all hair types (Rituals). Taxonomy bar soap (no shampoo-bar category used). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Sol de Janeiro Cheirosa '40 Mist 240ml
item("Bath & Body", "0810912031968", "Sol de Janeiro Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist 240ml", SDJ, "Women", "34.99", 5,
     "Body Mist", "240", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fruity"], "fragrance": ["Floral", "Jasmine", "Vanilla"]},
     [SDJ, "Women", "Bath & Body", "Body Mist", "Hair Mist", "Cheirosa 40", "Bom Dia Bright", "Warm Floral", "Vegan"],
     ("Sol de Janeiro Cheirosa '40 Hair & Body Fragrance Mist 240ml – Women's",
      "Shop Sol de Janeiro Cheirosa '40 Hair & Body Fragrance Mist 240ml. A warm floral mist with black amber plum, jasmine, orchid and vanilla woods."),
     "A sultry warm floral mist where black amber plum and cassis glow over jasmine, Brazilian orchid and vanilla woods.",
     "Sol de Janeiro Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist 240ml is a women's all-over fragrance mist in the Cheirosa '40 scent from the Bom Dia Bright collection. "
     "It opens juicy and rich with black amber plum and crème de cassis, then blooms into a heart of jasmine and Brazilian orchid. "
     "The drydown is soft and enveloping, with vanilla woods and warm musk leaving a cosy glow on skin and hair. "
     "Light enough to spritz generously from head to toe, it is vegan and cruelty-free, and the large 240ml bottle is made for everyday layering.",
     [("Fragrance Notes", kd([("Top", "Black Amber Plum, Crème de Cassis"), ("Heart", "Jasmine, Brazilian Orchid"), ("Base", "Vanilla Woods, Warm Musk")])),
      how("Spritz all over the body and through the hair.",
          "Reapply through the day whenever you want a refresh.",
          "Layer with other Cheirosa '40 products for a longer-lasting scent.")],
     [("Brand", SDJ), ("Product Name", "Brazilian Crush Cheirosa '40 Hair & Body Fragrance Mist"), ("Product Type", "Hair and body fragrance mist"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Warm floral"),
      ("Formula", "Vegan, cruelty-free"), ("Best For", "Everyday wear and evenings out, autumn and winter")],
     [("Warm and sultry", "dark fruit and florals melting into vanilla and musk."),
      ("Hair and body", "one mist for an all-over veil of scent."),
      ("Big-bottle value", "the 240ml size for generous, everyday spritzing."),
      ("Vegan and cruelty-free", "a feel-good formula from Sol de Janeiro.")],
     [("What does Cheirosa '40 smell like?", "Rich and warm: juicy plum and cassis first, then jasmine and orchid, drying down to soft vanilla woods and musk."),
      ("Can I spray it on my hair?", "Yes. It is a hair and body mist, so you can spritz it through your hair as well as on your skin."),
      ("How is it different from a perfume?", "A fragrance mist is lighter than an eau de parfum, so you can spray it more freely and top it up during the day.")],
     "done",
     "240ml (also 90ml) = Space NK + Beauty Bay + Lookfantastic. Notes identical on Space NK + Beauty Bay; warm floral = Space NK + Beauty Bay; how-to (body + hair) = Space NK + Beauty Bay; vegan + cruelty-free = Space NK + Beauty Bay. "
     "Bom Dia Bright pairing = Space NK (+ Woolworths SA). EAN: Space NK shows 8109120319688 beside the 240ml – likely same item, exact 0810912031968 not found – please check the box. Size-only near-match: live 90ml Cheirosa '40 product exists (not a duplicate). "
     "Layering how-to step is general guidance. Supplier gender Women kept (sources give no gender).")

write_outputs()
