import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
SDJ = "Sol de Janeiro"; WIT = "Whatever It Takes"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
FLAM = "For external use only. Flammable – keep away from heat and flames."
MIST_MF = lambda of, fr: {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}

# ---------------------------------------------------------------- 1 SDJ Cheirosa '62 90ml
item("0810912032576", "Sol de Janeiro Brazilian Crush Cheirosa '62 Perfume Mist 90ml", SDJ, "Women", "28.49", 5,
     "Body Mist", "90", "ml", "body-mist", GPC["fragrance"], MIST_MF(["Gourmand"], ["Vanilla"]),
     [SDJ, "Women", "Bath & Body", "Body Mist", "Perfume Mist", "Cheirosa 62", "Brazilian Crush", "Gourmand"],
     ("Sol de Janeiro Cheirosa '62 Perfume Mist 90ml | Pistachio",
      "Shop Sol de Janeiro Cheirosa '62 Perfume Mist 90ml, the warm pistachio, salted caramel and vanilla hair and body mist." + FREE),
     "A warm, sunny gourmand mist of creamy pistachio, salted caramel and vanilla – the scent of the cult Bum Bum Cream.",
     "Sol de Janeiro Brazilian Crush Cheirosa '62 Perfume Mist 90ml is a women's hair and body perfume mist inspired by Brazil in 1962. "
     "It opens nutty and bright with pistachio and almond, softens through a floral heart of heliotrope and jasmine petals, "
     "then dries down to a cosy, skin-warm blend of vanilla, salted caramel and sandalwood. "
     "Lighter than a perfume, it is made to be sprayed freely over skin, hair and clothes, and the 90ml bottle is easy to keep in a bag.",
     [notes(("Top", "Pistachio, Almond"), ("Heart", "Heliotrope, Jasmine Petals"), ("Base", "Vanilla, Salted Caramel, Sandalwood")),
      how("Spray all over the body, on pulse points, through the hair or onto clothes.",
          "Let it dry on the skin rather than rubbing it in.",
          "For a longer-lasting scent, layer it over Brazilian Bum Bum Cream, which shares the Cheirosa '62 fragrance.",
          "Patch-test first if your skin is sensitive. " + FLAM)],
     [("Brand", SDJ), ("Product Name", "Brazilian Crush Cheirosa '62 Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Floral"),
      ("Best For", "Everyday wear, holidays and cosy evenings; all year round")],
     [("The Bum Bum scent on its own", "the same sunny pistachio-caramel fragrance as the cult cream, in a mist you can wear anywhere."),
      ("Hair, body and clothes", "one bottle to scent you from head to toe."),
      ("Handbag size", "the 90ml bottle is ideal for topping up through the day or travelling."),
      ("An easy gift", "a well-loved scent that suits anyone with a sweet tooth for fragrance.")],
     [("What does Cheirosa '62 smell like?", "Like a warm day on the beach: creamy, nutty pistachio and almond melting into salted caramel and vanilla, with a soft floral touch."),
      ("Does it contain nuts?", "The brand says the pistachio scent is created synthetically and the formula has no tree nuts, though trace contamination can't be ruled out."),
      ("Is it the same scent as Brazilian Bum Bum Cream?", "Yes. Cheirosa '62 is the signature fragrance of the Bum Bum Cream, so the two layer together perfectly.")],
     "done",
     "Notes brand + Sephora UK + Space NK + Notino PL (all agree). 90ml: brand, Lookfantastic, Sephora UK. Barcode 810912032576 in Notino 90ml image names + Space NK code (not a labelled EAN). "
     "Brand: synthetic pistachio, no tree nuts. Supplier gender Women kept (John Lewis/Notino women).")

# ---------------------------------------------------------------- 2 SDJ Cheirosa '68 240ml
item("0810912032248", "Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 240ml", SDJ, "Women", "36.99", 5,
     "Body Mist", "240", "ml", "body-mist", GPC["fragrance"], MIST_MF(["Fruity", "Floral"], ["Fruity", "Jasmine"]),
     [SDJ, "Women", "Bath & Body", "Body Mist", "Perfume Mist", "Cheirosa 68", "Beija Flor", "Fruity Floral"],
     ("Sol de Janeiro Cheirosa '68 Perfume Mist 240ml | Tropical",
      "Shop Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 240ml, a juicy dragon fruit, jasmine and sun musk hair and body mist." + FREE),
     "A juicy, tropical fruity floral mist – pink dragon fruit and lychee over Brazilian jasmine, warmed by sheer vanilla and sun musk.",
     "Sol de Janeiro Cheirosa '68 Beija Flor Perfume Mist 240ml is a women's hair and body perfume mist inspired by Brazil's 1968 Tropicália movement. "
     "It bursts open with pink dragon fruit and lychee, then blooms into a breezy heart of Brazilian jasmine, hibiscus and ocean air, "
     "before settling into a soft, sun-warmed trail of sheer vanilla and musk. "
     "The generous 240ml bottle is made for spraying freely, from a morning spritz to a top-up before going out.",
     [notes(("Top", "Pink Dragon Fruit, Lychee"), ("Heart", "Brazilian Jasmine, Ocean Air, Hibiscus"), ("Base", "Sheer Vanilla, Sun Musk")),
      how("Spray all over the body, through the hair or onto clothes.",
          "Layer with Beija Flor Elasti-Cream, which shares the same scent, for longer wear.",
          FLAM)],
     [("Brand", SDJ), ("Product Name", "Cheirosa '68 Beija Flor Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Musky"),
      ("Best For", "Daytime, summer and holidays; bright days all year")],
     [("Instant holiday mood", "a tropical splash of fruit and flowers that feels like sunshine."),
      ("Light and breezy", "ocean air and sheer musk keep it fresh rather than sugary."),
      ("Big 240ml bottle", "plenty to spray from head to toe every day."),
      ("Perfect partner", "pairs with the Beija Flor Elasti-Cream for a matching body ritual.")],
     [("What does Cheirosa '68 smell like?", "Bright and tropical: juicy dragon fruit and lychee, a breezy floral heart of jasmine and hibiscus, and a soft sun-warmed musk."),
      ("When is it best to wear?", "It shines on warm, sunny days and holidays, but its light, fresh character makes it easy to wear all year."),
      ("Which Sol de Janeiro cream matches it?", "The Beija Flor Elasti-Cream is scented with Cheirosa '68, so the two layer together.")],
     "done",
     "Notes brand + Space NK + John Lewis (all agree). 240ml: brand, Lookfantastic. Barcode digits in Space NK code (page 240ml; not a labelled EAN). Supplier gender Women kept (John Lewis women's).")

# ---------------------------------------------------------------- 3 SDJ Rosa Charmosa Dewy Cream 75ml
item("0810912038356", "Sol de Janeiro Rosa Charmosa Dewy Body Cream 75ml", SDJ, "Unisex", "27.49", 5,
     "Body Cream", "75", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [SDJ, "Unisex", "Bath & Body", "Body Cream", "Rosa Charmosa", "Cheirosa 91", "Hydrating", "Vegan"],
     ("Sol de Janeiro Rosa Charmosa Dewy Body Cream 75ml | Glow",
      "Shop Sol de Janeiro Rosa Charmosa Dewy Body Cream 75ml, a whipped glow cream with rosewater, peptides and rich butters." + FREE),
     "A whipped, dewy body cream that leaves skin soft and glowing, scented with Rio pink rose, passionfruit and honey caramel.",
     "Sol de Janeiro Rosa Charmosa Dewy Body Cream 75ml is a unisex, luminosity-boosting body cream with a light, whipped texture that melts in without feeling greasy. "
     "Rosewater, Brazilian yacón root juice and a crystal peptide work with shea, murumuru and cupuaçu butters to hydrate and give skin a healthy, dewy sheen. "
     "It wears the Cheirosa '91 fragrance – a flirty floral of Rio pink rose and passionfruit that warms into honey caramel – and the 75ml size is perfect for travel or trying it first.",
     [notes(("Key notes", "Rio Pink Rose, Passionfruit, Honey Caramel")),
      keys(("Crystal Peptide", "palmitoyl tetrapeptide-10, for a smooth, luminous look"),
           ("Rosewater", "Rosa damascena flower water, soothing and fresh"),
           ("Brazilian yacón root juice", "part of the glow-boosting complex"),
           ("Shea, murumuru and cupuaçu butters", "rich butters that soften and moisturise")),
      how("Smooth generously over the body, massaging in with circular motions.",
          "Use daily after showering, on clean skin.",
          "Finish with Cheirosa '91 Perfume Mist for a matching scent.")],
     [("Brand", SDJ), ("Product Name", "Rosa Charmosa Dewy Cream"), ("Product Type", "Luminosity-boosting body cream"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull or dry-feeling skin"),
      ("Scent", "Cheirosa '91 – floral, fruity, warm"), ("Best For", "Daily body care and glowing skin for evenings out")],
     [("Dewy glow", "skin looks fresh, soft and luminous rather than shiny."),
      ("Whipped and fast-absorbing", "melts in quickly with no greasy feel."),
      ("Long-lasting hydration", "the brand says it hydrates for 48 hours."),
      ("Travel-friendly", "the 75ml tube fits in a wash bag and makes a lovely small gift.")],
     [("What does Rosa Charmosa smell like?", "A flirty rose: juicy passionfruit and pink rose up front, with a warm honey caramel finish."),
      ("Will it leave my skin greasy?", "No. The whipped formula absorbs quickly and leaves a dewy finish rather than a greasy one."),
      ("Is it vegan?", "Yes, retailers list Rosa Charmosa Dewy Cream as vegan.")],
     "done",
     "Brand + Sephora UK + Beauty Bay + Harrods + Ulta: 75ml whipped luminosity cream, crystal peptide, yacón, rosewater, shea/murumuru/cupuaçu, 48h hydration (Beauty Bay says 72h – 48h used), vegan. "
     "Key notes Rio pink rose, passionfruit, honey caramel (Sephora UK, Beauty Bay, Ulta; full pyramid brand only – not used). EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Sunkissed Miracle Balm (needs-review)
item("5055193548070", "Sunkissed Skin Protecting Miracle Balm 40ml", "Sunkissed", "Unisex", "13.99", 5,
     "Balm", "40", "ml", "body-balm", GPC["skin-care"], {},
     ["Sunkissed", "Unisex", "Bath & Body", "Balm", "Multi-Use Balm", "Dry Skin", "Vegan", "Cuticle Care"],
     ("Sunkissed Skin Protecting Miracle Balm 40ml | Multi-Use",
      "Shop Sunkissed Skin Protecting Miracle Balm 40ml, a vegan multi-use balm with perilla oil and vitamin E for dry areas." + FREE),
     "A nourishing multi-use balm that melts into dry patches and cuticles, with perilla seed oil, vitamin E and a fresh hint of grapefruit.",
     "Sunkissed Skin Protecting Miracle Balm 40ml is a unisex, multi-use balm for the areas that need a little extra care – dry patches, elbows, hands and cuticles. "
     "Its oil-based, water-free formula warms on contact and leaves a soft, protective layer on the skin, helping it feel comfortable when it is exposed to wind, cold or time outdoors. "
     "Perilla seed oil and vitamin E nourish, while grapefruit peel oil gives it a light, fresh scent. It is vegan and free from alcohol, parabens and sulphates.",
     [keys(("Perilla seed oil", "a nourishing plant oil"),
           ("Vitamin E (tocopheryl acetate)", "helps condition and soften dry skin"),
           ("Grapefruit peel oil", "a fresh, natural scent"),
           ("Emollient esters", "give the smooth, protective balm texture")),
      how("Warm a small amount between your fingertips.",
          "Press and smooth onto dry areas such as cuticles, hands, elbows and rough patches.",
          "Re-apply as often as needed. For external use only; avoid the eyes.")],
     [("Brand", "Sunkissed"), ("Product Name", "Skin Protecting Miracle Balm"), ("Product Type", "Multi-use nourishing balm"),
      ("Size", "40ml"), ("Gender", "Unisex"), ("Skin Type", "Dry or rough areas; all skin types"),
      ("Formula", "Vegan, cruelty-free, alcohol-, paraben- and sulphate-free"), ("Best For", "Winter, travel and everyday dry-skin rescue")],
     [("One balm, many uses", "cuticles, hands, elbows and dry patches all in one pot."),
      ("Comforting protective layer", "helps dry skin feel soothed in wind and cold."),
      ("Clean formula", "vegan and cruelty-free, with no alcohol, parabens or sulphates."),
      ("Pocket size", "40ml slips into a handbag, desk drawer or travel kit.")],
     [("Is this a cuticle remover?", "No. It is a nourishing balm: it softens and conditions cuticles and dry skin but does not dissolve or remove cuticles."),
      ("Does it contain SPF?", "No. 'Protecting' refers to the comforting layer it leaves on the skin; it is not a sunscreen, so use SPF as well in the sun."),
      ("Can I use it on my hands and elbows?", "Yes. It is designed for any dry or rough area – hands, cuticles, elbows and knees.")],
     "needs-review",
     "NEEDS REVIEW: supplier form 'Cuticle Remover' is wrong – it is a multi-use balm (described as for cuticles/dry areas, not a remover); check the pack. "
     "EAN 5055193548070 = Superdrug 'Sunkissed Skin Multi Use Miracle Balm 40ml' (marketplace). Cosmetify + Boozyshop + Superdrug: vegan, perilla oil, vitamin E, grapefruit oil, no alcohol/parabens/sulphates; Boozyshop also lists face, lips, neck. "
     "Lips NOT claimed (contains CI 26100). No SPF. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Umbro Motion Shower Gel (needs-review)
item("5013692271721", "Umbro Motion Shower Gel 300ml", "Umbro", "Unisex", "12.49", 2,
     "Shower Gel", "300", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     ["Umbro", "Unisex", "Bath & Body", "Shower Gel", "Body Wash", "Umbro Motion", "Sport", "Everyday"],
     ("Umbro Motion Shower Gel 300ml | Sporty Body Wash",
      "Shop Umbro Motion Shower Gel 300ml, a crisp, sporty everyday body wash with a rich lather that rinses clean after training." + FREE),
     "A crisp, sporty shower gel with a rich lather that lifts away sweat and the day – made for after training.",
     "Umbro Motion Shower Gel 300ml is a unisex everyday body wash from the football and sportswear brand. "
     "It works into a generous lather that lifts away sweat and dirt, then rinses off cleanly to leave skin feeling fresh, with a crisp, sporty fragrance. "
     "Glycerin helps keep skin comfortable, making it an easy daily shower gel for the gym bag or the family bathroom.",
     [keys(("Cleansing base", "sodium laureth sulfate and cocamidopropyl betaine for a rich lather"),
           ("Glycerin", "helps skin feel soft and comfortable"),
           ("Vitamin E (tocopheryl acetate)", "a skin-conditioning ingredient")),
      how("Squeeze onto wet skin or a sponge and work into a lather.", "Rinse thoroughly.", "Avoid contact with the eyes.")],
     [("Brand", "Umbro"), ("Product Name", "Motion Shower Gel"), ("Product Type", "Shower gel / body wash"),
      ("Volume", "300ml"), ("Gender", "Unisex"), ("Scent", "Crisp, sporty"), ("Best For", "Daily showers and after sport or the gym")],
     [("Post-workout fresh", "made to wash away sweat and leave you feeling clean."),
      ("Rich lather", "a little goes a long way."),
      ("Everyday value", "a 300ml bottle for daily use by the whole household."),
      ("Gym-bag friendly", "a handy companion for training days.")],
     [("Who is it for?", "It is a unisex shower gel – anyone who likes a crisp, sporty scent."),
      ("Is it good after exercise?", "Yes. It lathers well to lift sweat and dirt and rinses off cleanly."),
      ("Can I use it every day?", "Yes, it is designed as a daily body wash.")],
     "needs-review",
     "NEEDS REVIEW: only one product-detail source. GTIN 5013692271721 = Qogita 'Umbro Motion Body Wash Shower Gel' (no size; 400 g weight). Cosmetify: Umbro Motion Shower Gel 300ml, sporty lather, partial INCI. "
     "No notes or directions found. Other Umbro Motion items (body spray) are sold as women's (Well, makeup.uk) – supplier gender Unisex kept; owner may prefer Women.")

# ---------------------------------------------------------------- 6–10 Whatever It Takes Pink Whiff Of mists (needs-review)
WNOTE = ("NEEDS REVIEW: notes not confirmed by 2 sources, so no notes listed (Cosmetify 'notes' are generic family tags). "
         "Whatever It Takes 'Pink Whiff Of' range; supplier gender Women kept (Cosmetify/Superdrug women's). ")
MHOW = how("Spray generously over the body from about 15–20cm.",
           "Re-apply through the day whenever you want a refresh.",
           "Avoid the eyes and broken skin. " + FLAM)

def wit(bc, flower, title_flower, of, fr, ftags, seo, hook, opening, family, best, love, faqs, note):
    pname = f"Pink Whiff of {title_flower} Body Mist"
    item(bc, f"Whatever It Takes Pink Whiff of {title_flower} Body Mist 240ml", WIT, "Women", "14.49", 5,
         "Body Mist", "240", "ml", "body-mist", GPC["fragrance"], MIST_MF(of, fr),
         [WIT, "Women", "Bath & Body", "Body Mist", "Pink Whiff Of"] + ftags, seo, hook, opening, [MHOW],
         [("Brand", WIT), ("Product Name", pname), ("Product Type", "Body mist"), ("Volume", "240ml / 8.1 fl oz"),
          ("Gender", "Women"), ("Fragrance Family", family), ("Best For", best)],
         love, faqs, "needs-review", WNOTE + note)

wit("0815940026764", "freesia", "Freesia", ["Floral", "Fresh"], ["Floral", "Fresh"], ["Floral", "Freesia"],
    ("Whatever It Takes Pink Whiff of Freesia Body Mist 240ml",
     "Shop Whatever It Takes Pink Whiff of Freesia Body Mist 240ml for women, a light, uplifting freesia body spray for every day." + FREE),
    "A light, uplifting floral mist built around the fresh, delicate scent of freesia.",
    "Whatever It Takes Pink Whiff of Freesia Body Mist 240ml is a women's body mist with a bright, airy freesia character. "
    "It goes on fresh and refreshing, then settles into a soft floral veil that feels clean and easy to wear. "
    "The lightweight formula is made for spraying freely – after the shower, before heading out or as a quick pick-me-up – and the 240ml bottle lasts.",
    "Floral · Fresh", "Daytime and everyday wear, spring and summer",
    [("Fresh and uplifting", "a bright freesia scent that lifts your mood."),
     ("Featherlight", "a light mist you can spray from head to toe."),
     ("Generous 240ml", "plenty for daily use."),
     ("Easy gift", "an affordable treat for lovers of fresh florals.")],
    [("What does Pink Whiff of Freesia smell like?", "Fresh, light and floral – the airy, slightly sweet scent of freesia petals."),
     ("Is it strong?", "No. It is a body mist, so it is softer than a perfume and ideal for re-spraying through the day."),
     ("When should I wear it?", "It suits daytime best, especially in spring and summer, but it is gentle enough for any day.")],
    "EAN = Qogita GTIN 0815940026764 ('Pink Whatever It Takes Dreams Whiff Of Freesia Body Mist 240ml'). 240ml women: Cosmetify + Superdrug brand list. Scent description Cosmetify only.")

wit("0815940026818", "lotus", "Lotus", ["Floral", "Fresh"], ["Floral", "Fresh"], ["Floral", "Lotus"],
    ("Whatever It Takes Pink Whiff of Lotus Body Mist 240ml",
     "Shop Whatever It Takes Pink Whiff of Lotus Body Mist 240ml for women, a soft, romantic lotus floral mist that dries quickly." + FREE),
    "A soft, romantic floral mist with lotus at its heart – feather-light and quick-drying.",
    "Whatever It Takes Pink Whiff of Lotus Body Mist 240ml is a women's body mist with a gentle, romantic lotus-flower character. "
    "It sprays as a fine, feather-light mist that dries quickly without feeling sticky, leaving a delicate floral trail that is pretty rather than heavy. "
    "Easy from day to night in any season, it can be layered with a matching lotion or shower gel to make the scent last longer.",
    "Floral · Fresh", "Day to night, all year round",
    [("Soft and romantic", "a gentle lotus floral that feels calm and pretty."),
     ("Non-sticky, quick-drying", "a fine mist that leaves no residue."),
     ("Day-to-night", "light enough for work, pretty enough for evenings."),
     ("Big 240ml bottle", "spray generously, every day.")],
    [("What does Pink Whiff of Lotus smell like?", "A soft, romantic floral with lotus at its heart – fresh, clean and gentle."),
     ("Will it feel sticky on my skin?", "No. It is a fine, quick-drying mist that leaves no sticky feel."),
     ("How can I make the scent last longer?", "Spray onto moisturised skin, or layer it over a lotion, and re-spritz during the day.")],
    "EAN = Qogita GTIN 0815940026818, named 'Pink Whatever It Takes Dreams Whiff of Lotus Charm Rosed Body Mist 240ml' – check the label. "
    "Superdrug + Cosmetify: 240ml women's; Superdrug only: lotus floral, citrus top, woody base, non-sticky, day to night (notes not listed: 1 source).")

wit("0815940026757", "orchid", "Orchid", ["Floral"], ["Floral"], ["Floral", "Orchid"],
    ("Whatever It Takes Pink Whiff of Orchid Body Mist 240ml",
     "Shop Whatever It Takes Pink Whiff of Orchid Body Mist 240ml for women, a light, airy orchid-inspired floral spray for any day." + FREE),
    "A light, airy floral mist inspired by the soft, exotic scent of orchid.",
    "Whatever It Takes Pink Whiff of Orchid Body Mist 240ml is a women's body mist inspired by the orchid flower. "
    "Its light, airy formula leaves a soft, slightly exotic floral veil on the skin – feminine and graceful without being overpowering. "
    "Wear it every day or before a special occasion, and enjoy spraying freely from the generous 240ml bottle.",
    "Floral", "Everyday wear and special occasions, all year round",
    [("Graceful floral", "an orchid-inspired scent with a soft, exotic touch."),
     ("Light and airy", "a body mist that never feels heavy."),
     ("Every day or special days", "easy for the office and lovely for an evening out."),
     ("Generous 240ml", "a big bottle for spraying from head to toe.")],
    [("What does Pink Whiff of Orchid smell like?", "A soft, airy floral with an exotic orchid character – feminine and gentle."),
     ("Is it suitable for everyday wear?", "Yes. It is light enough to wear daily and to re-apply whenever you like."),
     ("Is it a nice gift?", "Yes – an affordable, pretty floral mist that suits anyone who loves light florals.")],
    "EAN = Qogita GTIN 0815940026757 ('Pink Whatever It Takes Dreams Whiff Of Orchid Body Mist 240ml'). 240ml women: Cosmetify + Superdrug brand list. Scent description Cosmetify only.")

wit("0815940026795", "rose", "Rose", ["Floral"], ["Rose", "Floral"], ["Floral", "Rose"],
    ("Whatever It Takes Pink Whiff of Rose Body Mist 240ml",
     "Shop Whatever It Takes Pink Whiff of Rose Body Mist 240ml for women, a soft, romantic mist with the scent of blooming roses." + FREE),
    "A soft, romantic body mist with the fresh scent of blooming roses.",
    "Whatever It Takes Pink Whiff of Rose Body Mist 240ml is a women's body mist that captures the gentle, romantic scent of roses in bloom. "
    "It feels fresh and uplifting as you spray, then softens into a delicate rosy veil that is easy to wear all day. "
    "Light and refreshing, it is perfect for spritzing after a shower or topping up on the go, and the 240ml bottle gives you plenty to enjoy.",
    "Floral", "Daytime and romantic evenings, all year round",
    [("Classic rose", "a soft, romantic floral that never goes out of style."),
     ("Uplifting and light", "a fresh mist you can wear every day."),
     ("Spray freely", "the 240ml bottle is made for generous use."),
     ("Thoughtful gift", "a pretty, affordable treat for rose lovers.")],
    [("What does Pink Whiff of Rose smell like?", "Like a bunch of fresh roses – soft, romantic and gently sweet."),
     ("Is a body mist the same as perfume?", "No. A body mist is lighter, so you can spray it more freely and re-apply through the day."),
     ("Can I wear it in the evening?", "Yes. Its soft, romantic rose works for date nights as well as daytime.")],
    "EAN not found online. 240ml women: Cosmetify + Superdrug brand list. Scent description ('blooming roses') Cosmetify only.")

wit("0815940026832", "white musk", "White Musk", ["Musky", "Fresh"], ["Fresh"], ["Musky", "White Musk"],
    ("Whatever It Takes Pink Whiff of White Musk Body Mist 240ml",
     "Shop Whatever It Takes Pink Whiff of White Musk Body Mist 240ml for women, a soft, clean white musk body spray for every day." + FREE),
    "A soft, clean and comforting mist built around the subtle warmth of white musk.",
    "Whatever It Takes Pink Whiff of White Musk Body Mist 240ml is a women's body mist with a soft, enchanting white musk character. "
    "It feels clean and gentle on the skin, like freshly washed linen, and leaves a subtle, cosy trail that is easy to wear close to the skin. "
    "Spray it freely after showering or whenever you want a fresh lift – the 240ml bottle goes a long way.",
    "Musky · Fresh", "Everyday wear, all year round",
    [("Clean and comforting", "a soft white musk that feels like fresh laundry."),
     ("Subtle, skin-close", "ideal if you prefer gentle scents."),
     ("All-year favourite", "works in any season and for any occasion."),
     ("Generous 240ml", "plenty for daily use.")],
    [("What does Pink Whiff of White Musk smell like?", "Soft, clean and cosy – a gentle white musk with a fresh, freshly-washed feel."),
     ("Is it good for people who don't like strong scents?", "Yes. White musk is soft and subtle, and a body mist is lighter than a perfume."),
     ("Can I layer it with my perfume?", "Yes. A clean musk mist makes an easy base under most fragrances.")],
    "ONLY ONE SOURCE (Cosmetify: 240ml women's, 'soft, enchanting', white musk); not in Superdrug's list; EAN not found online.")

write_outputs()
