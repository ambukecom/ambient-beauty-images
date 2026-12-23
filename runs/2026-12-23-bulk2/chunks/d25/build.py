import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
D = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d25"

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
AV, LP, SF = "Aveda", "L'Oréal", "Salvatore Ferragamo"

# ---------------------------------------------------------------- 1 Nautica Voyage EDT 100ml
frag(bc="0031655531908", vendor="Nautica", title="Nautica Voyage Eau de Toilette 100ml", gender="Men", size="100", price="23.99", qty=5,
     pyr=[("Top", "Apple, Green Leaves"), ("Heart", "Lotus, Mimosa"), ("Base", "Cedarwood, Musk, Oakmoss, Amber")],
     family="Aquatic · Woody · Fresh", best_for="Daytime, work and warm-weather weekends – spring and summer especially",
     hook="A crisp, sea-air freshness for men – juicy apple and green leaves gliding into watery lotus and a smooth cedarwood finish.",
     opening="Nautica Voyage Eau de Toilette 100ml is a light, aquatic-woody men's fragrance and a long-standing favourite from the nautical-inspired American brand. "
             "The first spray is bright and green, with crunchy apple and freshly crushed leaves. "
             "As it settles, a soft, watery floral heart of lotus and mimosa comes through, keeping the scent airy rather than sweet. "
             "The dry-down turns gently woody and warm with cedarwood, musk, oakmoss and amber, giving the freshness a clean, grounded trail. "
             "As an eau de toilette it wears lightly, so it is easy to top up during the day.",
     love=[("Clean without trying", "an uncomplicated, fresh scent that feels right from a morning commute to a weekend by the coast."),
           ("A sensible everyday size", "the 100ml bottle gives plenty of daily wear while still fitting easily on a shelf or in a holdall."),
           ("Comfortable in the heat", "its airy, watery character stays pleasant on warm days when heavier scents feel too much."),
           ("Safe-bet gifting", "a well-known, easy-to-like fragrance for anyone who prefers subtle, fresh scents.")],
     faqs=[("Is Nautica Voyage a summer fragrance?", "It shines most in spring and summer thanks to its fresh apple and watery lotus, but its clean, light character means many men wear it all year."),
           ("Is it suitable for the office?", "Yes. It is fresh and unobtrusive, so it suits workplaces where a strong scent would feel out of place."),
           ("How strong is an eau de toilette?", "Eau de toilette is a lighter concentration than eau de parfum, giving a fresher, softer projection – a spray or two more can be added through the day if you want it to last.")],
     note="EAN 0031655531908 = Perfumeforever (UPC 031655531908, Voyage EDT 100ml). EDT 100ml = Perfumeforever + Chemist Warehouse AU/NZ + Kmart AU. "
          "Notes = Perfumeforever (apple, green leaves / mimosa, lotus, marine / cedarwood, oakmoss, musk, amber) + Notino UK + JustMyLook (per our Voyage 200ml draft, c17 bulk run: identical apple, green leaves / lotus, mimosa / musk, cedar, oakmoss, amber); "
          "Chemist Warehouse lists apple, green leaf, lotus / cedarwood, amber, musk. 'Marine' (one source) left out. Aquatic woody = CW + Perfumeforever ('fresh and salty'). "
          "Launch year/perfumer not stated. Another size (200ml, 16162886615380) exists as a draft – not a duplicate. Men = supplier + sources.",
     seo_t="Nautica Voyage Eau de Toilette 100ml – Men's Aquatic Woody",
     seo_d="Shop Nautica Voyage 100ml Eau de Toilette for men. A crisp aquatic scent with apple, green leaves, lotus and cedarwood. Free UK delivery over £40.",
     of=["Aquatic", "Woody", "Fresh"], fr=["Aquatic", "Fresh", "Woody"], pname="Voyage Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Ferragamo Fiamma EDP 100ml Refill
frag(bc="8052464896684", vendor=SF, title="Salvatore Ferragamo Fiamma Eau de Parfum 100ml Refill", gender="Women", size="100", price="43.99", qty=3,
     pyr=[("Top", "White Pear, Saffron, Cherry"), ("Heart", "Jasmine, Gardenia"), ("Base", "Ambrox, Patchouli, Musk")],
     family="Woody · Floral", best_for="Evenings, celebrations and confident daytime wear – autumn and winter especially",
     hook="A radiant woody floral – luminous white pear and saffron, a creamy gardenia-jasmine heart and warm ambrox and patchouli.",
     opening="Salvatore Ferragamo Fiamma Eau de Parfum 100ml Refill is the refill bottle for Fiamma, the 2025 women's fragrance named after Fiamma Ferragamo and the house's first women's scent under creative director Maximilian Davis. "
             "It opens fresh and lively with white pear, a glowing thread of saffron and a touch of cherry. "
             "The heart is rich and floral, with gardenia and jasmine giving it a creamy, sunlit softness. "
             "It dries down to ambrox, patchouli and musk, an earthy, warm base that gives the scent its 'flame' – strength wrapped in softness. "
             "This 100ml refill is designed to top up the refillable Fiamma bottle, so you can keep wearing your fragrance while reusing the flacon.",
     extra_blocks=[("About the Refill", "<p>This is the 100ml refill bottle of Fiamma Eau de Parfum. It is intended for refilling the refillable Fiamma spray bottle (sold separately) rather than being worn as a spray on its own.</p>")],
     love=[("A modern Ferragamo signature", "a new chapter for the house, blending a bright, fruity glow with a confident, warm finish."),
           ("Refill and reuse", "keep your Fiamma bottle on the dressing table and simply top it up, with less packaging than buying a new flacon."),
           ("Floral with depth", "gardenia and jasmine are grounded by patchouli and ambrox, so it never feels purely sweet."),
           ("Generous 100ml", "a full 100ml of eau de parfum for those who have made Fiamma their signature.")],
     faqs=[("Does the refill have a spray?", "No. This is a refill bottle designed to top up the refillable Fiamma spray flacon, which is sold separately."),
           ("What does Fiamma smell like?", "Bright and warm at once: a juicy pear and saffron opening, a creamy white-floral heart of gardenia and jasmine, and an earthy, ambery base of ambrox, patchouli and musk."),
           ("Who is Fiamma named after?", "It is a tribute to Fiamma Ferragamo, daughter of founder Salvatore Ferragamo, and marks the first women's fragrance under creative director Maximilian Davis.")],
     note="EAN 8052464896684 = Inter Parfums product page (Ferragamo Fiamma EDP Refill 100ml, ref JFE19053; packaging glass bottle, metal cap). 100ml refill = Inter Parfums + Beautyscene (100ml EDP and 100ml refill). "
          "Notes = Flannels + Lyko (identical: white pear, saffron, cherry / jasmine, gardenia / ambrox, patchouli, musk) + Beautyscene (longer list incl. these); Perfumer & Flavorist gives a short version (pear / gardenia, spices / amber). "
          "Woody floral = P&F + Flannels + Lyko. 2025 launch = P&F + Beautyscene. Fiamma Ferragamo tribute = Lyko; first women's scent under Maximilian Davis = Beautyscene + Lyko. "
          "Perfumer (Clément Gavarry) only in P&F – left out. Whether the refill pours or screws in is not stated – described as a refill for the refillable bottle; product form Liquid, no spray dispenser metafield. Women = supplier + sources.",
     seo_t="Salvatore Ferragamo Fiamma Eau de Parfum 100ml Refill – Women's",
     seo_d="Shop the Salvatore Ferragamo Fiamma 100ml Eau de Parfum refill for women: woody floral with white pear, gardenia and patchouli. Free UK delivery over £40.",
     of=["Woody", "Floral"], fr=["Floral", "Jasmine", "Woody"], pname="Fiamma Eau de Parfum Refill",
     volume="100ml / 3.4 fl oz (refill bottle)")
P[-1]["mf"]["product-form"] = ["Liquid"]
P[-1]["mf"].pop("dispenser-type")

# ---------------------------------------------------------------- 3 Aveda Color Viscosity 125ml
item("Haircare", "0018084978252", "Aveda Color Viscosity Hair Colour Thickener 125ml", AV, "Unisex", "21.99", 5,
     "Hair Treatment", "125", "ml", "hair-color", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Hair Colour", "Colour Additive", "Professional", "Salon"],
     ("Aveda Color Viscosity Hair Colour Thickener 125ml – Professional",
      "Shop Aveda Color Viscosity 125ml, a professional thickener for Aveda hair colour mixes, for even, controlled application. Free UK delivery over £40."),
     "A professional colour additive that gives an Aveda hair colour mix a thicker consistency for more controlled application.",
     "Aveda Color Viscosity Hair Colour Thickener 125ml is a unisex, salon-use additive from Aveda's professional hair colour system. "
     "It is designed to be added to Aveda colour formulas to thicken the mix, helping the colour stay where it is placed and give even coverage without weighing the hair down. "
     "It belongs alongside Aveda's colour catalysts and is intended for colour professionals and experienced users who already work with Aveda hair colour.",
     [("Good to Know", ul(["A professional product for use with Aveda hair colour – it is not a colour on its own.",
                           "Follow the mixing amounts and processing times in the Aveda professional colour instructions.",
                           "Hair colour can cause allergic reactions: carry out the skin allergy test described in the colour's instructions before every colour service."]))],
     [("Brand", AV), ("Product Name", "Color Viscosity"), ("Product Type", "Hair colour thickener (colour additive)"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Unisex"), ("For Use With", "Aveda professional hair colour"),
      ("Best For", "Thickening colour mixes for precise, even application")],
     [("More control", "a thicker colour mix is easier to place exactly where you want it."),
      ("Even coverage", "helps colour spread evenly without feeling heavy on the hair."),
      ("Made for the Aveda system", "designed to work with the Aveda professional colour range."),
      ("Handy 125ml size", "a compact bottle for the colour bar or trolley.")],
     [("Is Color Viscosity a hair dye?", "No. It is not a hair colour on its own – it is an additive mixed into an Aveda hair colour formula to give it a thicker consistency."),
      ("Who is it for?", "It is a professional product intended for colourists and experienced users of Aveda hair colour."),
      ("How much should I add?", "Use the amounts given in Aveda's professional colour instructions for the formula you are mixing; the exact ratio is not stated on retail listings.")],
     "needs-review",
     "NEEDS REVIEW: only one retailer page found for this professional product. EAN 0018084978252 = Galaxus AT/DE (GTIN 18084978252, 'Aveda Colour Catalysts Color Viscosity 125ml/4.2 fl oz', hair colour thickener that thickens colour for even coverage without weighing hair down, works with the Aveda colour range); "
     "Shop-Apotheke AT title 'Aveda Viskosität Haarfarbe Verstärker' (page would not load). No brand page, no INCI, no mixing ratio or instructions found – kept general; please check the pack for usage and safety wording. "
     "Allergy-test wording is general hair-colour advice, not brand text. Taxonomy hair colour hb-3-10-2. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Aveda Color Control Rich Shampoo 200ml
item("Haircare", "0018084059760", "Aveda Color Control Rich Shampoo 200ml", AV, "Unisex", "26.99", 5,
     "Shampoo", "200", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [AV, "Unisex", "Haircare", "Shampoo", "Color Control", "Colour Protect", "Sulphate-Free", "Silicone-Free", "Vegan"],
     ("Aveda Color Control Rich Shampoo 200ml – Colour-Treated Thick Hair",
      "Shop Aveda Color Control Rich Shampoo 200ml, a sulphate-free colour-protecting shampoo with apricot kernel oil for medium to thick coloured hair."),
     "A sulphate-free, plant-powered shampoo that helps keep colour-treated medium to thick hair vibrant and glossy.",
     "Aveda Color Control Rich Shampoo 200ml is a unisex colour-protecting shampoo for colour-treated, medium to thick hair. "
     "It cleanses gently with sulphate-free cleansers to minimise colour washout, and Aveda says it helps protect colour for up to eight weeks. "
     "Apricot kernel oil and bio-fermented arginine nourish the hair and help seal the cuticle for shine, while naturally derived ingredients help neutralise colour-dulling particles. "
     "The formula is 94% naturally derived, silicone-free and 100% vegan, scented with Aveda's Pure-Fume aroma of osmanthus, organic orange, cypress and cedarwood.",
     [keys(("Apricot kernel oil", "nourishes thicker hair for a soft, glossy finish."),
           ("Bio-fermented arginine", "helps seal the cuticle so hair reflects more shine."),
           ("Gentle, sulphate-free cleansers", "cleanse without stripping colour.")),
      how("Massage into wet hair from roots to ends.",
          "Rinse thoroughly.",
          "Follow with Aveda Color Control Conditioner and, for extra care, Color Control Leave-In Treatment Rich.")],
     [("Brand", AV), ("Product Name", "Color Control Rich Shampoo"), ("Product Type", "Colour-protecting shampoo"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Colour-treated, medium to thick hair"),
      ("Aroma", "Osmanthus, organic orange, cypress and cedarwood"), ("Best For", "Keeping hair colour vibrant between salon visits")],
     [("Colour that lasts", "designed to help reduce fade so your shade stays fresher for longer."),
      ("Richer care for thicker hair", "a nourishing version of Color Control made for medium to thick textures."),
      ("Gentle on colour", "sulphate-free and silicone-free cleansing that respects colour-treated hair."),
      ("Vegan and plant-powered", "94% naturally derived, 100% vegan and Leaping Bunny approved.")],
     [("What is the difference between Color Control and Color Control Rich?", "Both protect colour; the Rich version is made especially for medium to thick hair, with nourishing apricot kernel oil for extra softness and shine."),
      ("Is it safe for highlighted or chemically treated hair?", "Yes. Aveda says it is safe for colour-treated, highlighted and chemically processed hair."),
      ("Is it sulphate-free?", "Yes. It uses sulphate-free cleansers and is also silicone-free.")],
     "done",
     "Supplier name 'Plant Powered Protection Rich Shampoo' = Aveda's Color Control Rich Shampoo (supplier used the claim line). EAN 018084059760 = Cosmeterie (Aveda Color Control RICH Shampoo 200ml). "
     "200ml = Cosmeterie + Aveda UK + Lookfantastic/Cult Beauty + David Jones. Medium to thick, colour-treated hair = Aveda UK + Cult Beauty + Cosmeterie. Sulphate- and silicone-free = Aveda UK + Cosmeterie. "
     "Up to 8 weeks colour protection = Aveda UK + Cosmeterie. Apricot kernel oil + arginine = Aveda UK + Cosmeterie. 94% naturally derived, 100% vegan, Leaping Bunny, Pure-Fume aroma, safe for highlighted/chemically processed hair, how to use = Aveda UK (how to use also Cosmeterie). "
     "Rich vs original comparison is general (Rich = medium to thick per sources). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 L'Oreal Curl Expression Intensive Moisturiser Mask 500ml
item("Haircare", "3474637069162", "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Mask 500ml", LP, "Unisex", "29.99", 1,
     "Hair Mask", "500", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [LP, "Unisex", "Haircare", "Hair Mask", "Curl Expression", "Curly Hair", "Hydrating", "Professional"],
     ("L'Oréal Professionnel Curl Expression Intensive Moisturiser Mask 500ml",
      "Shop L'Oréal Professionnel Curl Expression Intensive Moisturiser Mask 500ml with glycerin and Urea H to hydrate curls. Free UK delivery over £40."),
     "A deeply hydrating mask for curls and coils, with glycerin and Urea H to soften, pre-detangle and calm frizz.",
     "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Mask 500ml is a unisex salon-quality mask for wavy, curly and coily hair. "
     "It is formulated to deeply hydrate and pre-detangle, leaving curls shiny, frizz-controlled and free-moving. "
     "The formula combines 2.5% glycerin, a humectant that draws in moisture, with Urea H (hydroxyethyl urea) to help hair hold on to hydration, plus hibiscus seed extract, in a fresh floral-marine scent. "
     "This is the original, lighter Intensive Moisturiser Mask; the range also includes a separate Rich Mask for very thick or dry curls. The 500ml professional size is ideal for regular use.",
     [keys(("Glycerin (2.5%)", "a humectant that attracts and holds moisture in the hair."),
           ("Urea H (hydroxyethyl urea)", "helps retain moisture for longer-lasting hydration."),
           ("Hibiscus seed extract", "part of the Curl Expression care complex.")),
      how("After shampooing, gently squeeze excess water from the hair.",
          "Apply evenly through towel-dried lengths and massage in.",
          "Leave on for 10 minutes.",
          "Rinse thoroughly.")],
     [("Brand", "L'Oréal Professionnel"), ("Product Name", "Serie Expert Curl Expression Intensive Moisturiser Mask"), ("Product Type", "Hydrating hair mask"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Wavy, curly and coily hair, including sensitised hair"),
      ("Scent", "Floral and marine"), ("Best For", "Deep hydration and easier detangling for curls")],
     [("Curls that drink it in", "a moisture boost that leaves waves, curls and coils soft and bouncy."),
      ("Easier detangling", "pre-detangles so combing through after washing is gentler."),
      ("Less frizz, more shine", "helps define and smooth for a glossy, controlled finish."),
      ("Salon-size value", "the 500ml size lasts for many treatments.")],
     [("How is this different from the Rich Mask?", "This Intensive Moisturiser Mask is the lighter option for wavy to curly and coily hair; the Rich Mask has an extremely rich, buttery texture for curly hair that needs more nourishment."),
      ("How long should I leave it on?", "L'Oréal Professionnel recommends leaving it on towel-dried hair for 10 minutes before rinsing thoroughly."),
      ("Can it be used on sensitised hair?", "Yes. The brand says it is suitable for sensitised curly and coily hair.")],
     "done",
     "EAN 3474637069162 = Galaxus CH/AT/FR (Curl Expression Intense Moisturizing Mask 500ml; glycerin, Urea H, hibiscus seed; 10 minutes on towel-dried hair). Not the Rich Mask: Galaxus gives the Rich Mask 500ml as 3474637069100 (already a draft, 16162967978324). "
     "Name, curls & coils + sensitised hair, deep hydration + pre-detangle, shine/frizz control, 2.5% glycerin, Urea H, hibiscus seed, floral-marine scent, 10-minute use = L'Oréal Professionnel UK + Galaxus. Wavy hair = Galaxus. "
     "Title uses 'Serie Expert' to match existing store listings (supplier wrote 'Série'). The 'lighter than Rich' comparison is from Galaxus (Rich = 'extremely rich, buttery'). "
     "Existing 'Hair Mask for Curls & Coils 250ml' (no barcode) is another size – not a duplicate. Vendor L'Oréal per items.json. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Aramis Intuition Post-Shave Moisturiser 95ml
item("Skincare", "0022548445594", "Aramis Intuition Post-Shave Moisturiser 95ml", "Aramis", "Men", "31.99", 5,
     "Face Lotion", "95", "ml", "aftershave", GPC["skin-care"], {"product-form": ["Lotion"]},
     ["Aramis", "Men", "Skincare", "Post-Shave", "Moisturiser", "Intuition", "Hyaluronic Acid", "Shaving"],
     ("Aramis Intuition Post-Shave Moisturiser 95ml – Men's Aftershave Balm",
      "Shop Aramis Intuition Post-Shave Moisturiser 95ml for men, a light, fast-absorbing moisturiser with hyaluronic acid and shea butter to comfort skin."),
     "A lightweight post-shave moisturiser that comforts freshly shaved skin with hyaluronic acid, shea butter and jojoba, scented with Aramis Intuition.",
     "Aramis Intuition Post-Shave Moisturiser 95ml is a men's aftershave moisturiser that soothes and hydrates the skin after shaving. "
     "It has a lightweight, fast-absorbing texture, so it sinks in quickly without leaving a greasy feel. "
     "Hyaluronic acid, shea butter, jojoba oil and vitamin E give long-lasting hydration and help protect the skin against environmental stressors. "
     "It carries the fresh, airy scent of Aramis Intuition and comes in a matte glass bottle with a pump.",
     [keys(("Hyaluronic acid", "helps draw in and hold moisture."),
           ("Shea butter", "softens and comforts the skin."),
           ("Jojoba oil", "a light oil that nourishes without heaviness."),
           ("Vitamin E", "an antioxidant that helps defend against environmental stressors.")),
      how("Shave as usual and pat the skin dry.",
          "Pump a small amount into your palm.",
          "Smooth over the face and neck for instant comfort.",
          "Can also be used at any time of day when skin feels dry.")],
     [("Brand", "Aramis"), ("Product Name", "Intuition Post-Shave Moisturiser"), ("Product Type", "Post-shave moisturiser"),
      ("Volume", "95ml / 3.2 fl oz"), ("Gender", "Men"), ("Texture", "Lightweight, fast-absorbing"),
      ("Scent", "Aramis Intuition"), ("Best For", "Soothing and hydrating skin after shaving")],
     [("Comfort after the razor", "calms and hydrates freshly shaved skin."),
      ("Light and quick to absorb", "no sticky or greasy after-feel, so you can get dressed straight away."),
      ("Subtle signature scent", "a gentle hint of Intuition that pairs with the matching fragrance."),
      ("Smart pump bottle", "a matte glass bottle with a pump for clean, easy dosing.")],
     [("Can I use it on days I don't shave?", "Yes. Aramis says it can be used after shaving or any time your skin needs moisture."),
      ("Does it sting like an alcohol aftershave?", "It is a moisturiser rather than a splash, designed to comfort and hydrate the skin after shaving."),
      ("Does it match the Intuition fragrance?", "Yes. It is scented with Aramis Intuition, so it layers well with the Intuition eau de parfum.")],
     "done",
     "EAN 0022548445594 not shown on retailer pages opened (M&S, John Lewis, Lyko – none list EANs); 95ml + name match M&S + John Lewis + Lyko + Dis-Chem + Galaxus. "
     "Soothes/hydrates after shaving, hyaluronic acid + shea butter + jojoba + vitamin E, lightweight fast-absorbing, environmental stressors, use after shaving or any time = M&S + John Lewis + Lyko. Pump + matte glass bottle = John Lewis + Lyko. "
     "Lyko lists scent notes (grapefruit, lavender, vetiver) – one source, left out. 'Does it sting' FAQ answer kept general (no alcohol claim). Taxonomy aftershave hb-3-14-1, product form Lotion. Men = supplier + sources.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(D)
