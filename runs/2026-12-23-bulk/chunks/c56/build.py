import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c56"
MO["product-form"]["Lotion"] = "652383027540"
MO["product-form"]["Foam"] = "186960413012"
CREAM = {"product-form": ["Cream"]}
SPRAY = {"product-form": ["Spray"]}  # dispenser-type rejected by hb-3-10-14

def item(bc, title, gender, price, qty, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def benefits(*b): return ("The 10 Benefits", ul(list(b)))
COLOUR_SAFETY = ("Professional hair colour: follow the instruction leaflet in the box, including the skin allergy alert test 48 hours before every colouring "
                 "and a strand test, and observe all of the pack's warnings.")
CS_NOTE = ("Colorsmetique 1 colour : 1½ Creme Peroxide = revlonprofessional.com colour charts + Solo Salon Supplies IE; first application 50 min (20 lengths + 30 roots) = brand charts + Solo; "
           "allergy test 48 h before colouring = Red Label Outlet UK ('follow leaflet'). Formula claims (metal protection, hyaluronic acid, phyto-keratin – brand + Red Label) left out because the 7501 (Mexico) EAN "
           "may be a Latin-American pack – check pack wording when photos arrive. ")

# ---------------------------------------------------------------- 1 Satinescent .102 Smoky Silver
item("7501015904862", "Revlon Revlonissimo Colorsmetique Satinescent 60ml – .102 Smoky Silver", "Women", "13.49", 5,
     "Hair Colourant", "60", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Satinescent", "Metallic Effect", "Silver"],
     ("Revlon Colorsmetique Satinescent 60ml .102 Smoky Silver – Metallic",
      "Shop Revlon Colorsmetique Satinescent 60ml in .102 Smoky Silver, a permanent colour for a cool, smoky metallic-effect silver. Free UK delivery over £40."),
     "A cool, smoky silver with a satin-metallic sheen – Revlon's trend shade for steely, modern colour.",
     "Revlon Revlonissimo Colorsmetique Satinescent 60ml in .102 Smoky Silver is a professional hair colour for women from Revlon's Satinescent collection, created for clients who want a metallic-effect finish. "
     "Rather than a flat grey, Smoky Silver gives a cool, smoked-steel reflect with the soft, satin shine the Satinescent shades are known for. "
     "It can be used as a permanent colour or, with Revlon's colour-bath technique, as a lighter-touch gloss to refresh and tone. "
     "Like the rest of the collection, it is intermixable within Revlonissimo Colorsmetique and develops with Creme Peroxide.",
     [how("Permanent colour: in a non-metallic bowl, mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide.",
          "First application on natural hair: apply to the lengths and ends for 20 minutes, then to the roots for a further 30 minutes (about 50 minutes in total).",
          "Retouch: Revlon gives processing times of 15–40 minutes depending on the service.",
          "Colour bath: Revlon describes mixing 1 part colour, 1 part 10 vol (3%) Creme Peroxide and 1 part Magnet Color Lock in Shampoo, processed for 15 minutes.",
          "Emulsify, rinse thoroughly and shampoo.", COLOUR_SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Satinescent"), ("Shade", ".102 Smoky Silver (metallic effect)"),
      ("Product Type", "Permanent cream hair colour (also usable as a colour bath)"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Smoky, metallic silver and steely toned looks")],
     [("Modern metallic finish", "a smoky silver that catches the light with a satin sheen."),
      ("Two ways to use it", "full permanent colour or a quick colour bath to tone and refresh."),
      ("Cool and grown-up", "steel tones that sit well with silver-grey trends."),
      ("Salon control", "mixes within the Colorsmetique system for custom formulas.")],
     [("Will Smoky Silver show on dark hair?", "Silver and metallic shades show best on light or pre-lightened bases. On darker hair the effect is much more subtle, so a colourist may need to lighten first – always strand test."),
      ("What is a colour bath?", "It is a softer service Revlon describes for the Satinescent shades: colour, 10 vol Creme Peroxide and Magnet Color Lock in Shampoo mixed in equal parts and left for 15 minutes."),
      ("Is .102 the same as 'Smokey Silver'?", "Yes. The shade is listed by some retailers as Smokey Silver; it is the Satinescent .102 shade.")],
     "done",
     "Shade = brand Colorsmetique mixers/Satinescent digital chart (Smoky Silver, image file 'smoky-silver-.102') + Solo Salon Supplies IE ('Satinescent .102 Smokey Silver 60ml'). "
     "Satinescent = metallic effect, satin finish (Solo; eCosmetics: satin finish, metallic shades, permanent or demi-permanent with colour bath). 1:1½, 50 min first application, retouch 15–40 min = brand chart + Solo. "
     "Colour-bath recipe (1:1:1 with 10 vol + Magnet shampoo, 15 min) = brand chart only (eCosmetics confirms colour-bath technique). "
     "Supplier name says 'Permanent Hair Colour - 102'; title uses Satinescent .102 per brand/Solo. EAN 7501015904862 not found online. Allergy test 48 h = Red Label leaflet note. KER-HA claim left out (Mexico EAN). Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 4.65 Medium Mahogany Red Brown
item("7501073184435", "Revlon Revlonissimo Colorsmetique 60ml – 4.65 Medium Mahogany Red Brown", "Women", "13.49", 5,
     "Hair Colourant", "60", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Mahogany", "Level 4"],
     ("Revlon Colorsmetique 60ml 4.65 Medium Mahogany Red Brown – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 4.65 Medium Mahogany Red Brown, permanent colour for a deep, wine-tinted red-brown. Free UK delivery over £40."),
     "A deep brunette lit from within by red and mahogany – rich, glossy and full of warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 4.65 Medium Mahogany Red Brown is a professional permanent hair colour for women, from the reds family of Revlon's Colorsmetique range. "
     "It starts from a level 4 medium brown and layers in a red (.6) primary reflect with a mahogany (.5) secondary tone, so the colour reads as a dark, berry-wine brunette rather than a bright red. "
     "In low light it looks like a rich brown; in sunlight the red and mahogany glow through. "
     "Revlon states up to 100% grey coverage for its permanent reds, and the cream mixes with Creme Peroxide in the standard Colorsmetique ratio.",
     [how("In a non-metallic bowl, mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide.",
          "On natural hair, apply to the lengths and ends first for 20 minutes, then apply to the roots and process for a further 30 minutes.",
          "For a regrowth retouch, apply to the roots first and bring the colour through the lengths only for the last few minutes.",
          "Emulsify with a little water, rinse until clear, then shampoo and condition.", COLOUR_SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "4.65 Medium Mahogany Red Brown (level 4, red-mahogany)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Deep red-brown and mahogany brunettes")],
     [("Red that stays wearable", "mahogany depth keeps the red rich and sophisticated."),
      ("Light-reactive colour", "subtle indoors, glowing red-wine in daylight."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for the permanent shades."),
      ("Professional system", "precise mixing with Revlonissimo Creme Peroxide.")],
     [("Is 4.65 more red or more brown?", "It is a medium brown base with a red primary and mahogany secondary reflect, so it looks like a rich red-brown – warmer than a natural brown but deeper than a true red."),
      ("Is this the same shade as 'Medium Red Mahogany Brown'?", "Yes. Revlon's reds chart names shade 4.65 Medium Red Mahogany Brown; some retailers list it as Medium Mahogany Red Brown."),
      ("Will it work on lighter hair?", "It will deposit a deeper red-brown on lighter hair. Going from a light base to level 4 may need a filler or pre-pigmentation – ask a colourist and strand test first.")],
     "done",
     CS_NOTE + "4.65: brand reds page lists 'Medium Red Mahogany Brown (4.65)', up to 100% grey coverage, 60ml; Red Label Outlet UK + Solo = '4.65 Medium Mahogany Red Brown 60ml'; Galaxus IT '465 medium brown red mahogany'. "
     "Reflect reading (.6 red/.5 mahogany) is Revlon numbering convention. Filler advice general. EAN 7501073184435 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 6.4 Dark Copper Blonde
item("7501073183933", "Revlon Revlonissimo Colorsmetique 60ml – 6.4 Dark Copper Blonde", "Women", "13.49", 5,
     "Hair Colourant", "60", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Copper", "Level 6"],
     ("Revlon Colorsmetique 60ml 6.4 Dark Copper Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 6.4 Dark Copper Blonde, a permanent colour for a warm, spiced copper on a dark blonde base. Free UK delivery over £40."),
     "A spiced, autumnal copper on a dark blonde base – warm, vibrant and naturally flattering.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.4 Dark Copper Blonde is a professional permanent hair colour for women, from the copper family of the Colorsmetique range. "
     "It pairs a level 6 dark blonde depth with a pure copper (.4) reflect, giving a warm, cinnamon-toned colour that looks natural on many skin tones yet still has real vibrancy. "
     "Because it is a single, clean copper reflect, it is also a useful base for colourists building custom copper formulas. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide and follow the standard first-application or retouch timings.",
     [how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl.",
          "Virgin hair: lengths and ends first for 20 minutes, then the root area for another 30 minutes.",
          "Retouch: work on the regrowth first, then refresh the lengths towards the end of the processing time.",
          "Rinse thoroughly, shampoo and follow with a colour-care conditioner.", COLOUR_SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "6.4 Dark Copper Blonde (level 6, copper)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Warm, natural-looking copper and auburn tones")],
     [("Flattering copper", "warm and vibrant without looking artificial."),
      ("Clean copper reflect", "a dependable building block for custom copper formulas."),
      ("Autumn-ready colour", "a classic seasonal switch to warmer tones."),
      ("Professional results", "clear Revlon timings for first colour and retouch.")],
     [("How bright is 6.4?", "It is a natural-looking copper on a dark blonde base – noticeably warm and coppery but softer than the Intense Copper shades."),
      ("Will it cover grey hair?", "Revlon states up to 100% grey coverage for its Colorsmetique permanent shades; coppers can look brighter on white hair, so a strand test is wise."),
      ("How do I keep copper from fading?", "Copper and red tones fade fastest, so wash with lukewarm water and colour-safe products and use heat protection when styling.")],
     "done",
     CS_NOTE + "6.4 Dark Copper Blonde: Red Label Outlet UK (60ml, salon permanent) + Solo ('6.4 Dark Copper Blonde 60ml') + Galaxus IT ('64 dark blonde copper') + shop-apotheke AT. "
     "Fade-care FAQ = general haircare advice. EAN 7501073183933 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- Cromatics helpers
CROM_HOW = how("Use on its own or intermix with any Revlonissimo Colorsmetique shade to intensify a reflect.",
               "Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl.",
               "Process for about 30 minutes when intensifying a global colour, or 15–30 minutes for highlights and fantasy effects, as shown on Revlon's chart.",
               "Emulsify, rinse thoroughly and shampoo.", COLOUR_SAFETY)
CROM_NOTE = ("Cromatics: brand Colorsmetique mixers digital chart = 'intense & translucent color effects', intermixable with all Colorsmetique shades, 1 colour + 1½ Creme Peroxide, ~30 min global / 15–30 min highlights & fantasy; "
             "brand chart text also says 'metallic shades' – left out as it contradicts other sources. Brand chart lists level ranges (natural 3-4-5 / coloured 4-5-6) with unlabelled units – left out. "
             "Shade names = Solo Salon Supplies IE ('Chromatics C50 Purple Red' / 'C60 Fire Red', 60ml) + brand Cromatics INCI PDF (C20/C46/C50/C60). ")

# ---------------------------------------------------------------- 4 Cromatics C50 Purple Red
item("7501073180482", "Revlon Revlonissimo Cromatics 60ml – C50 Purple Red", "Women", "13.49", 5,
     "Hair Colourant", "60", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Women", "Haircare", "Hair Colour", "Cromatics", "Revlonissimo", "Colorsmetique", "Purple Red", "Fashion Colour"],
     ("Revlon Revlonissimo Cromatics 60ml C50 Purple Red – Vivid Hair Colour",
      "Shop Revlon Revlonissimo Cromatics 60ml in C50 Purple Red, an intense, translucent violet-red colour and mixer for bold looks. Free UK delivery over £40."),
     "A vivid violet-red with translucent depth – for statement berry and plum-red colour.",
     "Revlon Revlonissimo Cromatics 60ml in C50 Purple Red is a professional hair colour for women from the Cromatics line of the Colorsmetique system, designed for intense, translucent colour effects. "
     "C50 sits between red and violet, so it can be used alone for a bold berry-red or added to another Colorsmetique shade to push its reflect towards a richer purple-red. "
     "The translucency means the natural depth of the hair shows through, giving dimension rather than a flat, opaque finish. "
     "It mixes with Creme Peroxide like the rest of the Colorsmetique range.",
     [CROM_HOW],
     [("Brand", RV), ("Product Name", "Revlonissimo Cromatics"), ("Shade", "C50 Purple Red"),
      ("Product Type", "Intense colour / Colorsmetique mixer"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Bold violet-red looks, highlights and fantasy effects")],
     [("Statement colour", "a striking purple-red for confident, fashion-led looks."),
      ("Translucent depth", "the hair's own depth shows through for dimension."),
      ("Booster or base", "use alone or intermix to strengthen violet-red reflects."),
      ("Quick creative services", "15–30 minutes for highlights and fantasy effects.")],
     [("Can C50 be used on its own?", "Yes. Revlon's chart shows Cromatics used to intensify a global colour as well as for highlights and fantasy effects, and they are intermixable with all Colorsmetique shades."),
      ("How is C50 Purple Red different from C60 Fire Red?", "C50 leans towards violet for a berry or plum-red, while C60 is a brighter, warmer fire red."),
      ("Will it be vivid on dark hair?", "Because Cromatics are translucent, the result depends on the starting colour: it gives rich reflects on darker hair and a more vivid purple-red on lighter bases. Strand test first.")],
     "done",
     CROM_NOTE + "C50: The Beauty Store UK (60ml, vibrant purple-red) + Galaxus DE ('C50 purple purple red') + Solo. EAN 7501073180482 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 5 Cromatics C60 Fire Red
item("7501073180499", "Revlon Revlonissimo Cromatics 60ml – C60 Fire Red", "Women", "13.49", 5,
     "Hair Colourant", "60", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Women", "Haircare", "Hair Colour", "Cromatics", "Revlonissimo", "Colorsmetique", "Fire Red", "Red Hair Colour"],
     ("Revlon Revlonissimo Cromatics 60ml C60 Fire Red – Intense Red Colour",
      "Shop Revlon Revlonissimo Cromatics 60ml in C60 Fire Red, an intense, translucent red colour and booster for blazing results. Free UK delivery over £40."),
     "A blazing, high-energy red with translucent intensity – made for head-turning colour.",
     "Revlon Revlonissimo Cromatics 60ml in C60 Fire Red is a professional hair colour for women, part of the Cromatics line Revlon created for intense, translucent colour effects within Colorsmetique. "
     "As the name promises, C60 is a hot, saturated red: worn alone it gives a fiery, eye-catching result, and as a booster it lifts the red intensity of other Colorsmetique shades. "
     "Its translucent character lets the hair's natural depth add dimension, so reds look luminous rather than painted on. "
     "Creative placements such as highlights and fantasy effects process in as little as 15 minutes.",
     [CROM_HOW],
     [("Brand", RV), ("Product Name", "Revlonissimo Cromatics"), ("Shade", "C60 Fire Red"),
      ("Product Type", "Intense colour / Colorsmetique mixer"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Fiery red global colour, red boosting and creative highlights")],
     [("True fire-red impact", "a bold red that instantly makes a statement."),
      ("Red booster", "intermix to intensify reds across the Colorsmetique range."),
      ("Luminous result", "translucent colour lets natural depth add dimension."),
      ("Creative freedom", "ideal for panels, highlights and fantasy placements.")],
     [("Can I mix C60 with other Colorsmetique shades?", "Yes – Revlon states the Cromatics are intermixable with all Revlonissimo Colorsmetique shades, so C60 can be used to boost the red in a formula."),
      ("How long does it take?", "Around 30 minutes when intensifying a global colour, or 15–30 minutes for highlights and fantasy effects."),
      ("How can I make a fire red last longer?", "Reds fade fastest, so rinse with cooler water, use colour-safe shampoo and conditioner, and protect hair from heat and strong sun.")],
     "done",
     CROM_NOTE + "C60: Solo ('Chromatics C60 Fire Red 60ml') + brand chart + brand INCI PDF. Second retailer listing for C60 not fetched beyond Solo – identity matches supplier name. Fade-care FAQ = general advice. "
     "EAN 7501073180499 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- Uniq One helpers
UNIQ_BEN = benefits("Repairs dry and damaged hair", "Strengthens and reduces breakage", "Conditions and detangles", "Controls frizz",
                    "Instantly moisturises", "Heat protection", "Boosts shine and protects colour", "Softness and manageability",
                    "Helps prevent split ends", "Refreshes your hairstyle")
UNIQ_HOW = how("On wet hair: spray from about 20cm onto the mid-lengths and ends – roughly 6–8 sprays for short hair, 7–12 for medium and 10–15 for long.",
               "Comb through to detangle. Do not rinse; style as usual.",
               "On dry hair: spray into your palm, rub your hands together and smooth over the mid-lengths and ends, then refresh with a dryer or straightener if needed.")
UNIQ_SRC = ("10 benefits list + 'apply wet or dry, pre & post styling, no need to wash out' = Superdrug (EAN-matched listing) + Sally Beauty IE + Tesco; spray counts (6–8 / 7–12 / 10–15), 20cm, palm method = Sally Beauty IE + Cocoon Center UK. "
            "UV filters in INCI (Superdrug). Leave-in spray, not a rinse-out mask – taxonomy Hair Treatments, sheet form 'Hair Treatment' (supplier form 'Hair Mask'/'Hair Treatment'). ")

# ---------------------------------------------------------------- 6 Uniq One Coconut
item("8432225129891", "Revlon Uniq One All in One Coconut Hair Treatment 150ml", "Women", "18.99", 5,
     "Hair Treatment", "150", "hair-treatment", GPC["hair-care"], SPRAY,
     [RV, "Women", "Haircare", "Hair Treatment", "Uniq One", "Leave-In", "Coconut", "Heat Protection", "Vegan"],
     ("Revlon Uniq One Coconut Hair Treatment 150ml – 10-in-1 Leave-In Spray",
      "Shop Revlon Uniq One All in One Coconut Hair Treatment 150ml, a vegan 10-in-1 leave-in spray with a creamy coconut scent. Free UK delivery over £40."),
     "Ten haircare benefits in one leave-in spray, wrapped in a creamy, tropical coconut-milk scent.",
     "Revlon Uniq One All in One Coconut Hair Treatment 150ml is a multi-benefit leave-in spray for women, made to repair and protect dry, damaged hair in one quick step. "
     "It delivers the full set of ten Uniq One benefits – from detangling and frizz control to heat protection, shine and split-end prevention – and works on wet or dry hair, before or after styling. "
     "This edition is scented with a creamy, fresh, tropical fragrance inspired by coconut milk, so hair is left soft and lightly perfumed. "
     "The formula is vegan-friendly and never needs rinsing out.",
     [UNIQ_BEN, UNIQ_HOW],
     [("Brand", RV), ("Product Name", "Uniq One All in One Hair Treatment – Coconut"), ("Product Type", "Leave-in multi-benefit spray"),
      ("Size", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance", "Creamy, tropical coconut milk"), ("Formula", "Vegan-friendly"),
      ("Best For", "Dry, damaged or frizz-prone hair that needs quick daily care")],
     [("A holiday scent all year", "creamy coconut-milk fragrance that lingers softly in the hair."),
      ("Routine in one bottle", "replaces a detangler, heat protector and shine spray."),
      ("Wet or dry", "use it after washing or to revive styles between washes."),
      ("Vegan-friendly", "a leave-in formula with no animal-derived ingredients.")],
     [("Is the coconut version different from the original Uniq One?", "It offers the same ten benefits as the original leave-in treatment; the difference is the creamy, tropical coconut-milk fragrance."),
      ("Does it protect against heat styling?", "Yes – heat protection is one of its ten benefits, so spray it on before blow-drying or straightening."),
      ("Will it make fine hair greasy?", "Use the lighter end of Revlon's guide (6–8 sprays for short hair) and focus on mid-lengths and ends to keep fine hair light.")],
     "done",
     "EAN 8432225129891 = Superdrug mp-00168704 (Coconut fragrance, 10 benefits, wet or dry, no wash-out, INCI) + Dunnes Stores IE / Sephora UK listings. "
     "Sally Beauty IE 815542: 'deliciously creamy, fresh, tropical fragrance based on the coconut milk aroma', vegan friendly formula, spray directions. "
     + UNIQ_SRC + "Product-form Spray (dispenser-type rejected by category). Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 Uniq One Green Tea
item("8432225129853", "Revlon Uniq One All in One Green Tea Hair Treatment 150ml", "Women", "19.49", 5,
     "Hair Treatment", "150", "hair-treatment", GPC["hair-care"], SPRAY,
     [RV, "Women", "Haircare", "Hair Treatment", "Uniq One", "Leave-In", "Green Tea", "Heat Protection", "Frizz Control"],
     ("Revlon Uniq One Green Tea Hair Treatment 150ml – 10-in-1 Leave-In",
      "Shop Revlon Uniq One All in One Green Tea Hair Treatment 150ml, a 10-in-1 leave-in spray with a fresh green tea fragrance. Free UK delivery over £40."),
     "A fresh green-tea-scented leave-in that repairs, detangles and protects in a single mist.",
     "Revlon Uniq One All in One Green Tea Hair Treatment 150ml is a leave-in spray for women that brings ten professional haircare benefits together in one product. "
     "It conditions and detangles, tames frizz, adds instant moisture and shields hair from heat styling, while helping to strengthen lengths, boost shine, protect colour and prevent split ends. "
     "The green tea edition swaps the classic scent for a clean, fresh green tea fragrance – a crisp, uplifting finish for anyone who prefers something lighter than sweet or floral. "
     "Use it on wet hair after washing or on dry hair to refresh your style; there is no need to rinse.",
     [UNIQ_BEN, UNIQ_HOW],
     [("Brand", RV), ("Product Name", "Uniq One All in One Hair Treatment – Green Tea"), ("Product Type", "Leave-in multi-benefit spray"),
      ("Size", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance", "Fresh green tea"),
      ("Best For", "Everyday detangling, frizz control and heat protection")],
     [("Clean, fresh scent", "green tea fragrance for a light, just-washed feel."),
      ("Ten benefits at once", "fewer bottles, faster mornings."),
      ("Colour-friendly", "helps protect colour and boost shine between salon visits."),
      ("Travels well", "a 150ml spray for gym bags and touch-ups on the go.")],
     [("What does the green tea version smell like?", "It has a fresh green tea fragrance – cleaner and lighter than the coconut or lotus editions – while the ten benefits are the same as the original."),
      ("Can I use it on coloured hair?", "Yes. Boosting shine and protecting colour is one of its ten listed benefits."),
      ("Do I need to rinse it out?", "No. Uniq One is a leave-in treatment – apply to wet or dry hair before or after styling and leave it in.")],
     "done",
     "EAN 8432225129860 (stockfile alt barcode) = Superdrug mp-00168710 (Green Tea fragrance, 10 benefits, wet/dry pre & post styling, no wash-out, INCI). Just My Look UK: 150ml leave-in spray, all hair types, wet/dry directions. "
     "Main barcode 8432225129853 not matched online – both barcodes are from the stockfile. Vegan not claimed (not confirmed for this edition). "
     + UNIQ_SRC + "Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Uniq One Original
item("8432225129778", "Revlon Uniq One All in One Hair Treatment 150ml", "Women", "18.99", 5,
     "Hair Treatment", "150", "hair-treatment", GPC["hair-care"], SPRAY,
     [RV, "Women", "Haircare", "Hair Treatment", "Uniq One", "Leave-In", "Original", "Heat Protection", "Vegan"],
     ("Revlon Uniq One All in One Hair Treatment 150ml – Original Leave-In",
      "Shop Revlon Uniq One All in One Hair Treatment 150ml, the original vegan 10-in-1 leave-in spray for dry, damaged hair. Free UK delivery over £40."),
     "The original Uniq One – the cult leave-in spray that packs ten benefits into every spritz.",
     "Revlon Uniq One All in One Hair Treatment 150ml is the original fragrance of Revlon Professional's best-known leave-in, made for women whose hair needs repair, smoothness and protection without a long routine. "
     "One product repairs dry, damaged hair, reduces breakage, conditions and detangles, controls frizz and adds instant moisture. "
     "It also guards against heat styling, boosts shine, helps protect colour, keeps hair soft and manageable, helps prevent split ends and revives your style between washes. "
     "The vegan-friendly formula goes on wet or dry hair and is never rinsed out.",
     [UNIQ_BEN, UNIQ_HOW],
     [("Brand", RV), ("Product Name", "Uniq One All in One Hair Treatment (Original)"), ("Product Type", "Leave-in multi-benefit spray"),
      ("Size", "150ml / 5 fl oz"), ("Gender", "Women"), ("Formula", "Vegan-friendly"),
      ("Best For", "Dry, damaged and frizzy hair; pre-styling heat protection")],
     [("The classic formula", "the original Uniq One scent and texture."),
      ("Instant detangling", "comb glides through wet hair without tugging."),
      ("Heat-ready", "protects before blow-drying, curling or straightening."),
      ("Makes a great stocking filler", "a useful, crowd-pleasing haircare gift.")],
     [("Which hair types is it for?", "It is designed above all for dry and damaged hair, and its detangling, frizz-control and shine benefits make it a useful everyday spray for most hair types."),
      ("How many sprays should I use?", "Revlon's guide is about 6–8 sprays for short hair, 7–12 for medium and 10–15 for long hair, applied to mid-lengths and ends."),
      ("Can I use it on dry hair between washes?", "Yes – spray a little into your palms, smooth it over the ends and refresh with a dryer or straightener.")],
     "done",
     "EAN 8432225129785 (stockfile alt barcode) = Cocoon Center UK (150ml leave-in, 10 benefits, 20cm spray, palm method). Sally Beauty IE 815540 Original: 10 benefits, spray counts, vegan friendly formula; Tesco 323781335: 10 benefits list, 150ml, suitable for vegans. "
     "Main barcode 8432225129778 not matched online. Scent not described by sources – left out. 'Stocking filler' = gifting copy. " + UNIQ_SRC + "Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Uniq One Lotus Flower
item("8432225129877", "Revlon Uniq One All in One Lotus Flower Hair Treatment 150ml", "Women", "19.49", 5,
     "Hair Treatment", "150", "hair-treatment", GPC["hair-care"], SPRAY,
     [RV, "Women", "Haircare", "Hair Treatment", "Uniq One", "Leave-In", "Lotus Flower", "Floral", "Heat Protection"],
     ("Revlon Uniq One Lotus Flower Hair Treatment 150ml – Floral Leave-In",
      "Shop Revlon Uniq One All in One Lotus Flower Hair Treatment 150ml, a 10-in-1 leave-in spray with a soft, delicate floral scent. Free UK delivery over £40."),
     "A delicate lotus-flower leave-in that softens, smooths and protects while leaving a subtle floral trail.",
     "Revlon Uniq One All in One Lotus Flower Hair Treatment 150ml is a lightweight leave-in spray for women that combines ten haircare benefits with a gentle floral fragrance. "
     "Every spritz works to repair dry and damaged hair, detangle, control frizz and protect against heat, while boosting shine, protecting colour and helping to prevent split ends. "
     "The lotus flower edition is scented with a delicate, subtle floral note, ideal if you love your hair to smell freshly pampered without anything heavy. "
     "Apply to damp or dry hair, before or after styling, and leave in.",
     [UNIQ_BEN, UNIQ_HOW],
     [("Brand", RV), ("Product Name", "Uniq One All in One Hair Treatment – Lotus Flower"), ("Product Type", "Leave-in multi-benefit spray"),
      ("Size", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance", "Delicate lotus flower (floral)"),
      ("Best For", "Daily softness, shine and frizz control for all hair types")],
     [("Softly floral", "a delicate lotus scent that feels fresh and feminine."),
      ("Lightweight feel", "multi-benefit care without weighing hair down."),
      ("Smoother styling", "detangles and protects before heat tools."),
      ("Pretty gift", "an easy treat for anyone who loves floral scents.")],
     [("How strong is the lotus fragrance?", "It is a delicate, subtle floral scent – noticeable after styling but soft rather than overpowering."),
      ("Is it suitable for daily use?", "Yes. It is a lightweight leave-in designed for daily use on all hair types, on wet or dry hair."),
      ("Does it protect coloured hair?", "Yes – boosting shine and protecting colour is one of its ten benefits.")],
     "done",
     "EAN 8432225129884 (stockfile alt barcode) = Superdrug mp-00168726 (Lotus fragrance, 10 benefits, wet/dry pre & post styling, no wash-out, INCI). "
     "Clear Chemist UK: lightweight leave-in, delicate lotus flower / subtle floral scent, daily use on all hair types, damp or dry hair. Heat temperature (230°C) only on Clear Chemist – left out. "
     "Main barcode 8432225129877 not matched online. Vegan not claimed. " + UNIQ_SRC + "Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 Uniq One Shampoo 100ml
item("8432225129839", "Revlon Uniq One All in One Shampoo 100ml", "Unisex", "15.49", 5,
     "Shampoo", "100", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [RV, "Unisex", "Haircare", "Shampoo", "Uniq One", "10 Benefits", "Frizz Control", "Travel Size", "Vegan"],
     ("Revlon Uniq One All in One Shampoo 100ml – 10-Benefit Shampoo",
      "Shop Revlon Uniq One All in One Shampoo 100ml, a vegan 10-benefit shampoo for smoothness and frizz control on all hair types. Free UK delivery over £40."),
     "The Uniq One promise in a shampoo – ten benefits, smoother hair and frizz control from the very first wash.",
     "Revlon Uniq One All in One Shampoo 100ml is a unisex, multi-benefit shampoo that brings the ten-benefit Uniq One concept into the shower. "
     "It cleanses while helping to repair dry and damaged hair, reduce breakage, detangle and control frizz, leaving hair soft, shiny and easier to style. "
     "Revlon describes the vegan formula as giving spectacular smoothness, and it is suitable for all hair types. "
     "The 100ml bottle is perfect for travel, the gym or trying the shampoo before committing to the full-size 490ml.",
     [how("Apply a little shampoo to damp hair.", "Massage gently into the scalp and through the lengths.",
          "Rinse with plenty of water and repeat if necessary.",
          "Follow with Uniq One All in One Hair Treatment on towel-dried hair for the full routine.",
          "Avoid contact with the eyes; if it happens, rinse with water.")],
     [("Brand", RV), ("Product Name", "Uniq One All in One Shampoo"), ("Product Type", "Multi-benefit shampoo"),
      ("Size", "100ml / 3.4 fl oz (travel size)"), ("Gender", "Unisex"), ("Hair Type", "All hair types"), ("Formula", "Vegan"),
      ("Best For", "Smooth, frizz-free, manageable hair; travel and gym bags")],
     [("Ten benefits from the first step", "starts the Uniq One routine at the wash stage."),
      ("Smooth and manageable", "helps control frizz and detangle for easier styling."),
      ("Travel-ready", "a 100ml bottle that fits hand-luggage liquid rules."),
      ("For everyone", "a unisex formula suitable for all hair types.")],
     [("Is this the same formula as the 490ml Uniq One Shampoo?", "Yes – Revlon offers the All in One Shampoo in 490ml and 100ml; this is the smaller, travel-friendly size."),
      ("Is it sulphate-free?", "No. The ingredient list includes sodium laureth sulfate, so it is not a sulphate-free shampoo."),
      ("Should I use it with the Uniq One leave-in treatment?", "They are designed to work together: wash with the shampoo, then apply the leave-in treatment to towel-dried hair for detangling and heat protection.")],
     "done",
     "EAN 8432225129839 = Cocoon Center UK (100ml, 10 benefits, hydrates/protects scalp, softness, shine, frizz, breakage; wet hair, massage, rinse, repeat). "
     "Brand page revlonprofessional.com UniqOne All in One Shampoo: 10 real benefits, spectacular smoothness and frizz control, all hair types, vegan formula, 490ml and 100ml, damp hair/massage/rinse/repeat, INCI includes sodium laureth sulfate. "
     "Pairing with leave-in = range logic (general). Hand-luggage line = 100ml general fact. Supplier gender Unisex kept.")

write_outputs(OUT)
