import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c58"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
W, WP = "Wella", "Wella Professionals"
HC = "Haircare"

# ---------------------------------------------------------------- 1 EIMI Dry Me 65ml
item(HC, "8005610563879", "Wella Professionals EIMI Dry Me Dry Shampoo 65ml", W, "Unisex", "17.99", 4,
     "Dry Shampoo", "65", "ml", "shampoo", GPC["hair-care"], {"product-form": ["Spray"]},
     [W, "Unisex", HC, "Dry Shampoo", "EIMI", "Volume", "Matte Finish", "Travel Size"],
     ("Wella Professionals EIMI Dry Me Dry Shampoo 65ml – Volumising",
      "Shop Wella Professionals EIMI Dry Me Dry Shampoo 65ml, a travel-size tapioca starch spray that soaks up oil for fresh, lifted, matte hair between washes."),
     "A handbag-size dry shampoo that soaks up oil with tapioca starch, leaving second-day hair fresh, matte and full of lift.",
     "Wella Professionals EIMI Dry Me Dry Shampoo 65ml is a unisex volumising dry shampoo from the EIMI styling range, made for refreshing hair between washes. "
     "Its tapioca starch absorbs excess oil at the roots, so hair looks and feels lighter and cleaner without water. "
     "As well as refreshing, it leaves a soft matte finish and builds lift, making flat or limp hair easier to style. "
     "The compact 65ml can is easy to carry for busy mornings, the gym or travel.",
     [keys(("Tapioca starch", "absorbs excess oil to refresh hair between washes."),
           ("Silica", "a fine powder that helps give a matte, textured finish.")),
      how("Shake the can well before use.",
          "Spray evenly onto dry hair, concentrating on the roots.",
          "Leave in for a moment, then brush through.",
          "Style as usual.")],
     [("Brand", WP), ("Product Name", "EIMI Dry Me Dry Shampoo"), ("Product Type", "Volumising dry shampoo (aerosol)"),
      ("Volume", "65ml / 2.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; ideal for oily roots and flat hair"),
      ("Finish", "Matte, with added lift"), ("Best For", "Refreshing hair between washes and on the go")],
     [("Fresh hair in seconds", "a quick spray and brush-through revives roots when there is no time to wash."),
      ("Lift as well as freshness", "adds body and a matte texture rather than just covering oil."),
      ("Fits in any bag", "the 65ml size is ideal for travel, the gym or keeping in a desk drawer."),
      ("Salon brand", "from Wella Professionals' EIMI styling range, used by hairdressers.")],
     [("Will it leave a white cast on dark hair?", "It is a fine powder spray, so brush it through thoroughly and hold the can at a distance; working it in well helps it disappear into darker hair."),
      ("Can I use it for volume on clean hair?", "Yes. Many people spray a little at the roots of freshly dried hair for extra lift and a matte, textured finish."),
      ("Is the 65ml the same formula as the larger can?", "Yes. Dry Me is also sold in a 180ml can; the 65ml is the travel-friendly size of the same dry shampoo.")],
     "needs-review",
     "NEEDS REVIEW (barcode): supplier EAN 8005610563879 not found online; Wella IE professional store lists 65ml as 8005610532417 and Apotea SE as 8005610533674 (Wella has several codes for this item) – please check the pack. "
     "Product identity clear: EIMI Dry Me 65ml = Wella IE professional store + Apotea + Galaxus + Lookfantastic (65ml/180ml). Tapioca starch absorbs oil, matte look, lift = Wella store + Apotea + LF. "
     "Silica in INCI = Wella store + Apotea. How to use (shake, apply to dry hair, brush through) = Wella store + Apotea + LF. Hold level 1 = Wella store only (not stated as a number). 180ml size = LF + Apotea. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 EIMI Dynamic Fix 500ml
item(HC, "4064666218113", "Wella Professionals EIMI Dynamic Fix Flexible Hold Hair Spray 500ml", W, "Unisex", "24.99", 4,
     "Hair Spray", "500", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [W, "Unisex", HC, "Hair Spray", "EIMI", "Flexible Hold", "Crafting Spray", "Humidity Protection", "Salon Size"],
     ("Wella Professionals EIMI Dynamic Fix Hair Spray 500ml – Flexible Hold",
      "Shop Wella EIMI Dynamic Fix Hair Spray 500ml, a flexible level 2 crafting spray that gives 45 seconds to sculpt, with humidity, UV and heat protection."),
     "A flexible crafting spray that gives you 45 seconds to sculpt and shape before it sets, with protection against humidity, UV and heat.",
     "Wella Professionals EIMI Dynamic Fix Flexible Hold Hair Spray 500ml is a unisex crafting hairspray with a light-to-medium, flexible hold (EIMI hold level 2). "
     "Unlike a finishing spray that locks hair in place straight away, it stays workable for around 45 seconds, so you can mould curls, waves, texture and up-dos with your fingers before the style sets. "
     "Once set, it holds the look with natural movement and helps shield it from humidity, UV rays and heat. "
     "It suits both long and short styles and has a fresh, floral scent. The 500ml can is a generous salon size.",
     [keys(("Flexible film-forming polymer", "builds a workable hold that sets after about 45 seconds."),
           ("Panthenol and glycerin", "conditioning ingredients that help hair feel soft rather than crunchy."),
           ("UV filter", "helps protect styled hair from UV rays.")),
      how("Hold the can at arm's length and spray onto dry hair.",
          "Work the style with your fingers or shape it as you like.",
          "Let it set – it fixes in about 45 seconds.")],
     [("Brand", WP), ("Product Name", "EIMI Dynamic Fix"), ("Product Type", "Crafting hair spray (aerosol)"),
      ("Hold", "Flexible, light to medium (EIMI level 2)"), ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "All hair types; long and short styles"), ("Best For", "Sculpting, shaping and setting styles with movement")],
     [("Time to perfect it", "around 45 seconds of workability lets you shape the style before it sets."),
      ("Hold that moves", "flexible hold keeps hair touchable instead of stiff."),
      ("Weather-ready", "helps protect styles against humidity, UV and heat."),
      ("Big 500ml can", "a salon-size can that lasts, ideal for regular stylers.")],
     [("What does 'crafting spray' mean?", "It is a hairspray you style with: spray, then shape the hair with your fingers while it is still workable. It sets after about 45 seconds."),
      ("Is the hold strong enough for an up-do?", "It has a flexible, light-to-medium hold that suits soft up-dos and textured styles; for very firm, all-day structure a strong-hold spray from the EIMI range may suit better."),
      ("Can I brush it out?", "Yes. Its flexible hold is designed to keep natural movement, and it brushes out easily when you want to restyle.")],
     "done",
     "EAN 4064666218113 = Superdrug marketplace listing (Wella Eimi Dynamic Fix Flexible Hold Hair Spray 500ml). 500ml = Superdrug + Lookfantastic + Sally Beauty UK + Justmylook. "
     "Hold level 2 flexible = LF + Sally + Superdrug + Wella NL; light-medium = Superdrug + Wella NL. 45 seconds = Superdrug + LF + Sally + Wella NL. Humidity/UV/heat protection = Superdrug + LF + Sally + Wella NL. "
     "Long and short styles = LF + Wella NL. Floral fresh scent = Wella NL (floral, fresh) + LF (floral, marine). Panthenol, glycerin, UV filter (ethylhexyl methoxycinnamate), butyl ester of PVM/MA copolymer = LF + Wella NL INCI. "
     "How to use = Sally Beauty. Brushes out easily = Wella NL only. Up to 24h hold (Wella only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 EIMI Extra Volume 75ml
item(HC, "4064666213897", "Wella Professionals EIMI Extra Volume Strong Hold Mousse 75ml", W, "Unisex", "15.49", 5,
     "Hair Mousse", "75", "ml", "hair-mousse", GPC["hair-care"], {},
     [W, "Unisex", HC, "Hair Mousse", "EIMI", "Volume", "Strong Hold", "Heat Protection", "Travel Size"],
     ("Wella Professionals EIMI Extra Volume Mousse 75ml – Strong Hold",
      "Shop Wella Professionals EIMI Extra Volume Mousse 75ml, a strong hold volumising foam with built-in heat protection for big, bouncy blow-dries."),
     "A strong-hold volumising mousse that pumps up blow-dries with body and bounce while protecting against heat.",
     "Wella Professionals EIMI Extra Volume Strong Hold Mousse 75ml is a unisex volumising foam with the strongest hold in the EIMI volume line (hold level 3). "
     "Worked through damp hair before blow-drying, it builds body and fullness from root to tip, giving the look of a bouncy, salon-style blowout that keeps its shape. "
     "It also helps protect hair from heat and from drying out during blow-drying, and contains panthenol for conditioning. "
     "The 75ml can is a handy travel size.",
     [keys(("Polyquaternium-11", "a styling polymer that gives body and strong hold."),
           ("Panthenol (pro-vitamin B5)", "helps condition the hair while you style.")),
      how("Shake the can well.",
          "Dispense a ball of mousse and apply to damp hair, spreading evenly from roots to ends.",
          "Blow-dry for full, voluminous support.")],
     [("Brand", WP), ("Product Name", "EIMI Extra Volume"), ("Product Type", "Volumising mousse (styling foam)"),
      ("Hold", "Strong (EIMI level 3)"), ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "Hair that needs a boost of body and volume"), ("Best For", "Big, bouncy blow-dries that hold")],
     [("Maximum lift", "the strong hold keeps volume in place long after the blow-dry."),
      ("Heat protection built in", "helps guard hair against the heat of the dryer."),
      ("Travel-ready", "a 75ml can that fits easily in a wash bag or handbag."),
      ("Professional results at home", "a salon favourite from Wella Professionals' EIMI range.")],
     [("How much mousse should I use?", "Start with a golf-ball-sized amount for shoulder-length hair and add more for longer or thicker hair, spreading it evenly from roots to ends."),
      ("Will strong hold make my hair crispy?", "It gives firm support for volume, but brushing through once hair is fully dry softens the finish while keeping the lift."),
      ("How is it different from EIMI Natural Volume?", "Natural Volume is a light-hold mousse for soft, airy body, while Extra Volume has a strong hold for maximum, longer-lasting fullness.")],
     "done",
     "EAN 4064666213897 not found online (Wella 4064666 prefix; supplier code kept). 75ml = Lookfantastic + Sephora UK listing title + Toni&Guy shop. Strong hold = LF + Wella UK (level 3) + Sephora UK title. "
     "Volume/body, damp hair roots to ends then blow-dry = Wella UK + LF. Heat protection = Wella UK + LF; protects from dehydration during blow-drying = Wella UK. Polyquaternium-11 + panthenol in INCI = Wella UK + LF. "
     "Natural Volume = light hold (Wella GR + LF). Contains methylparaben (Wella UK INCI) – no paraben-free claim. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 EIMI Natural Volume 500ml
item(HC, "8005610532264", "Wella Professionals EIMI Natural Volume Light Hold Mousse 500ml", W, "Women", "22.49", 1,
     "Hair Styling", "500", "ml", "hair-mousse", GPC["hair-care"], {},
     [W, "Women", HC, "Hair Mousse", "EIMI", "Natural Volume", "Light Hold", "Heat Protection", "Salon Size"],
     ("Wella Professionals EIMI Natural Volume Mousse 500ml – Light Hold",
      "Shop Wella Professionals EIMI Natural Volume Mousse 500ml, a light hold styling foam for soft, touchable body and heat protection when you blow-dry."),
     "A weightless, light-hold mousse for soft, touchable volume and natural movement – never stiff.",
     "Wella Professionals EIMI Natural Volume Light Hold Mousse 500ml is a women's styling foam for soft, natural-looking body. "
     "Its silky, weightless texture coats each strand to lift hair at the roots and add an airy bounce, while the light, flexible hold lets hair move freely rather than setting it firm. "
     "It also helps protect hair from heat and dryness during blow-drying. "
     "Suitable for all hair lengths, it comes in a generous 500ml salon-size can.",
     [keys(("Polyquaternium-11", "a light styling polymer for soft body and flexible hold."),
           ("Panthenol (pro-vitamin B5)", "helps keep hair soft and conditioned.")),
      how("Shake the can well.",
          "Apply to damp hair, distributing evenly from roots to ends.",
          "Blow-dry for light, natural-looking support.")],
     [("Brand", WP), ("Product Name", "EIMI Natural Volume"), ("Product Type", "Light-hold volumising mousse"),
      ("Hold", "Light, flexible"), ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"),
      ("Hair Type", "All hair lengths; hair that needs soft body"), ("Best For", "Everyday blow-dries with soft, bouncy volume")],
     [("Soft, touchable body", "adds lift and bounce without stiffness or stickiness."),
      ("Heat-ready", "helps protect hair from heat and dryness while you blow-dry."),
      ("Lightweight feel", "a silky foam that does not weigh hair down."),
      ("Salon-size can", "500ml goes a long way for everyday styling.")],
     [("Will it make my hair feel stiff or sticky?", "No. It has a light, flexible hold designed for soft, natural movement rather than a set finish."),
      ("Is it good for fine hair?", "It is lightweight and suitable for all hair lengths; applied to damp roots before blow-drying, it gives finer hair a soft lift."),
      ("Do I need a heat protector as well?", "It helps protect against heat during blow-drying, so for everyday blow-dries it doubles as your heat-protecting step.")],
     "needs-review",
     "NEEDS REVIEW (barcode): supplier EAN 8005610532264 not found online; Superdrug lists the 500ml as 4084500584518 – please check the pack. "
     "Product identity clear: EIMI Natural Volume 500ml = Lookfantastic (Light Hold Volumising Mousse 500ml) + Superdrug + Sally Beauty UK + Lyko + Galaxus. Light hold = LF + Wella GR; flexible = LF. "
     "Heat protection during blow-drying = LF + Wella GR. Weightless/silky texture = LF; soft natural volume, no stiffness = Wella GR + LF reviews. Damp hair roots to ends, blow-dry = LF + Wella GR. "
     "All hair lengths = LF; fine or limp hair = Superdrug only (kept general). Polyquaternium-11 + panthenol in INCI = LF + Wella GR. Supplier gender Women kept (brand markets it unisex).")

# ---------------------------------------------------------------- 5 Elements Renewing Leave-in Spray 150ml
item(HC, "4064666218090", "Wella Professionals Elements Renewing Leave-in Spray 150ml", W, "Unisex", "26.49", 5,
     "Hair Spray", "150", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Spray"], "conditioner-effect": ["Detangling"]},
     [W, "Unisex", HC, "Leave-in Conditioner", "Elements", "Detangling", "Anti-Frizz", "Silicone-Free", "Natural Origin"],
     ("Wella Professionals Elements Renewing Leave-in Spray 150ml – Detangler",
      "Shop Wella Professionals Elements Renewing Leave-in Spray 150ml, a silicone-free detangler with aloe vera and vitamin E that hydrates and softens hair."),
     "A lightweight, silicone-free leave-in that detangles, hydrates and calms frizz with aloe vera, vitamin E and olive-derived care.",
     "Wella Professionals Elements Renewing Leave-in Spray 150ml is a unisex, multi-benefit leave-in conditioner from the naturally inspired Elements range. "
     "Misted onto damp hair after washing, it detangles so the comb glides through, helping to reduce breakage from brushing and heat styling. "
     "It hydrates, softens and tames static and flyaways for a smooth, shiny finish, and helps protect hair from dulling pollutants. "
     "The formula is made with natural-origin ingredients, is free from silicones and animal-derived ingredients, and suits all hair types, including colour-treated hair.",
     [keys(("Aloe vera leaf juice", "hydrates and soothes the hair."),
           ("Vitamin E (tocopheryl acetate)", "an antioxidant that helps protect against environmental stress."),
           ("Olive-derived conditioners", "hydrogenated olive esters that soften and smooth.")),
      how("Shampoo hair and towel-dry until damp.",
          "Spray evenly through the lengths and ends.",
          "Do not rinse. Comb through and blow-dry or style as usual.")],
     [("Brand", WP), ("Product Name", "Elements Renewing Leave-in Spray"), ("Product Type", "Leave-in detangling conditioner spray"),
      ("Volume", "150ml / 5.1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including colour-treated and chemically treated hair"),
      ("Free From", "Silicones and animal-derived ingredients"), ("Best For", "Daily detangling, softness and frizz control")],
     [("Effortless detangling", "helps the brush glide through, reducing snapping and breakage."),
      ("Smooth, shiny finish", "tames static and flyaways without a heavy, coated feel."),
      ("Cleaner formula", "natural-origin ingredients, no silicones and nothing animal-derived."),
      ("Colour-friendly", "suitable for colour-treated and chemically treated hair.")],
     [("Do I rinse it out?", "No. It is a leave-in: spray onto damp, towel-dried hair after shampooing and style as usual."),
      ("Will it weigh down fine hair?", "It is a light spray and is suitable for all hair types; for fine hair, concentrate it on the mid-lengths and ends."),
      ("Is it safe on coloured hair?", "Yes. Wella states it is suitable for colour-treated, plant-colour-treated and keratin or chemically treated hair.")],
     "done",
     "EAN 4064666218090 not found online (Wella 4064666 prefix; supplier code kept). 150ml = Wella UK professional store + Lookfantastic + Sally Beauty UK + Gorgeous Shop. "
     "Detangles, hydrates, tames frizz/flyaways, protects against breakage = Wella store + LF. Aloe vera, vitamin E, olive-derived ingredients = Wella store INCI + LF. Protects against pollutants = LF. "
     "Natural-origin ingredients = Wella store (99%) + LF. Silicone-free = Wella store; LF INCI shows no silicones. Free of animal-derived ingredients = Wella store only (not called vegan). "
     "All hair types = LF; colour/chemically treated = Wella store. Apply to damp hair, do not rinse = Wella store + LF. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Fusion Conditioner 200ml
item(HC, "4064666315713", "Wella Professionals Fusion Intense Repair Conditioner 200ml", W, "Women", "25.99", 4,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "conditioner-effect": ["Strengthening", "Detangling"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Women", HC, "Conditioner", "Fusion", "Damaged Hair", "Repair", "Anti-Breakage", "Silk Amino Acids"],
     ("Wella Professionals Fusion Intense Repair Conditioner 200ml – Damaged",
      "Shop Wella Professionals Fusion Intense Repair Conditioner 200ml with silk amino acids, made to strengthen, smooth and detangle damaged hair."),
     "A strengthening conditioner for damaged hair, with silk amino acids and micronised lipids to smooth, detangle and help resist breakage.",
     "Wella Professionals Fusion Intense Repair Conditioner 200ml is a repairing conditioner for women with damaged, breakage-prone hair. "
     "Powered by Wella's Silk Steel Fusion technology, it pairs silk amino acids with micronised lipids to help refill the hair fibre, so lengths feel stronger, smoother and easier to manage. "
     "It detangles and softens after shampooing and includes a metal purifier that helps defend hair against metals found in tap water. "
     "Used with the Fusion shampoo and mask, the regimen is designed to make hair more resilient against breakage.",
     [keys(("Silk amino acids", "help strengthen the hair fibre and improve resilience."),
           ("Micronised lipids", "help replenish and smooth damaged lengths."),
           ("Metal purifier", "helps shield hair from metals in water.")),
      how("After shampooing, apply to damp hair, focusing on the lengths and ends.",
          "Leave on for around 30 seconds.",
          "Rinse thoroughly. For best results, use with Fusion Intense Repair Shampoo and Mask.")],
     [("Brand", WP), ("Product Name", "Fusion Intense Repair Conditioner"), ("Product Type", "Repairing conditioner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Hair Type", "Damaged, breakage-prone hair"),
      ("Key Technology", "Silk Steel Fusion: silk amino acids + micronised lipids"), ("Best For", "Strengthening and detangling damaged hair")],
     [("Stronger-feeling hair", "silk amino acids help damaged hair resist breakage from brushing and styling."),
      ("Smooth and manageable", "detangles and softens so hair is easier to comb and style."),
      ("Defends against hard water", "a metal purifier helps protect hair from metals in tap water."),
      ("Quick to use", "works in around 30 seconds before rinsing.")],
     [("Is it suitable for bleached or over-processed hair?", "It is designed for damaged hair, so it is a good fit for hair weakened by colouring, bleaching or heat styling."),
      ("Can fine hair use it?", "Yes, but apply it mainly to the mid-lengths and ends and rinse well, as rich conditioners can feel heavy at the roots of fine hair."),
      ("Which products pair with it?", "It is part of the Fusion regimen with the Fusion Intense Repair Shampoo and Fusion Intense Repair Mask, which together give the best anti-breakage results.")],
     "done",
     "EAN 4064666315713 = Superdrug marketplace listing (Wella Fusion Intense Repair Conditioner 200ml). 200ml = Superdrug + Lookfantastic + Toni&Guy + Sally Beauty. "
     "Silk amino acids = Superdrug + LF; micronised lipids + Silk Steel Fusion technology = LF + Wella UK (shampoo page, range tech). Strengthen/detangle damaged hair = Superdrug + LF. "
     "Defends against metals in water = LF + Wella UK (metal purifier). Up to 95% more resilient = Superdrug + Wella UK (regimen claim, kept general). 30 seconds then rinse = LF only. "
     "Contains parabens and parfum (LF INCI). Supplier gender Women kept (brand markets it unisex).")

# ---------------------------------------------------------------- shared Fusion shampoo facts
FUS_NOTE = ("Silk amino acids + micronised lipids + metal purifier + Silk Steel technology = Wella UK + LF; silk amino acids = Galaxus too. "
            "Damaged hair = Wella UK + LF. Up to 95% more resilience vs non-conditioning shampoo (full Fusion regimen) = Wella UK; resilience/breakage = Galaxus. "
            "How to use (wet hair, lather, rinse, repeat) = Wella UK + LF. Floral-woody fragrance = Wella UK only. Microplastic-free = Wella UK only. Contains amodimethicone (LF). Supplier gender Women kept (brand markets it unisex).")

# ---------------------------------------------------------------- 7 Fusion Shampoo 1000ml
item(HC, "4064666318233", "Wella Professionals Fusion Intense Repair Shampoo 1000ml", W, "Women", "32.49", 5,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Women", HC, "Shampoo", "Fusion", "Damaged Hair", "Repair", "Salon Size", "1 Litre"],
     ("Wella Professionals Fusion Intense Repair Shampoo 1000ml – Damaged",
      "Shop the salon-size Wella Professionals Fusion Intense Repair Shampoo 1000ml, a silk amino acid shampoo that cleanses and strengthens damaged hair."),
     "A one-litre salon size of Wella's repairing shampoo – silk amino acids and lipids cleanse gently while helping damaged hair resist breakage.",
     "Wella Professionals Fusion Intense Repair Shampoo 1000ml is a strengthening shampoo for women with damaged hair, in a large one-litre professional bottle. "
     "Its Silk Steel technology combines silk amino acids with micronised lipids that work into the hair as it cleanses, helping weakened strands become more resilient against brushing and styling. "
     "A metal purifier helps protect hair from metals in tap water, and hair is left smoother, softer and shinier. "
     "The 1000ml size is ideal for daily users, families or anyone who wants to stock up on a favourite.",
     [keys(("Silk amino acids", "help strengthen damaged hair from within."),
           ("Micronised lipids", "help smooth and replenish weakened strands."),
           ("Metal purifier", "helps shield hair from metals found in water."),
           ("Panthenol", "helps keep hair soft and hydrated.")),
      how("Apply to wet hair and spread evenly over the scalp.",
          "Massage to a lather, then rinse thoroughly.",
          "Repeat if needed and follow with Fusion Intense Repair Conditioner.")],
     [("Brand", WP), ("Product Name", "Fusion Intense Repair Shampoo"), ("Product Type", "Repairing shampoo"),
      ("Volume", "1000ml / 33.8 fl oz"), ("Gender", "Women"), ("Hair Type", "Damaged, breakage-prone hair"),
      ("Key Technology", "Silk Steel: silk amino acids + micronised lipids"), ("Best For", "Daily cleansing and strengthening, salon-size value")],
     [("Best value size", "a full litre of a salon favourite, so you rarely run out."),
      ("Repair as you wash", "silk amino acids and lipids work into the hair while it cleanses."),
      ("Smoother, shinier lengths", "hair feels softer and more manageable straight after washing."),
      ("Hard-water defence", "the metal purifier helps protect hair from metals in tap water.")],
     [("Does the 1L bottle have a pump?", "Pumps are sold separately for most salon-size bottles, so check the pack; a standard salon pump makes the 1000ml easier to use."),
      ("Can I use it every day?", "Yes. It cleanses gently and is designed for regular use on damaged hair."),
      ("Is it the same formula as the 250ml?", "Yes. It is the same Fusion Intense Repair Shampoo, simply in the larger 1000ml salon size.")],
     "done",
     "EAN 4064666318233 = Galaxus DE (Wella Fusion shampoo 1000ml, GTIN 4064666318233). 1000ml = Galaxus + Lookfantastic + Lyko + Promofarma + Adore Beauty. " + FUS_NOTE +
     " Pump not stated by any source – FAQ tells buyer to check the pack.")

# ---------------------------------------------------------------- 8 Fusion Shampoo 250ml
item(HC, "4064666582931", "Wella Professionals Fusion Intense Repair Shampoo 250ml", W, "Women", "22.49", 5,
     "Shampoo", "250", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Women", HC, "Shampoo", "Fusion", "Damaged Hair", "Anti-Breakage", "Silk Amino Acids", "Strengthening"],
     ("Wella Professionals Fusion Intense Repair Shampoo 250ml – Damaged Hair",
      "Shop Wella Professionals Fusion Intense Repair Shampoo 250ml. Silk amino acids and lipids gently cleanse and help damaged hair resist breakage."),
     "A gentle repairing shampoo inspired by the strength of spider silk, for damaged hair that snaps and tangles easily.",
     "Wella Professionals Fusion Intense Repair Shampoo 250ml is a women's shampoo that cleanses gently while strengthening damaged hair against breakage. "
     "Its Silk Steel technology, inspired by spider silk, uses silk amino acids and micronised lipids that penetrate the hair to reinforce weakened strands from within. "
     "A metal purifier with antioxidant action helps shield hair from metals in water, and after washing hair feels instantly smoother and shinier. "
     "It has a soft floral-woody fragrance and is the first step of Wella's Fusion repair routine.",
     [keys(("Silk amino acids", "reinforce weakened hair and improve resilience."),
           ("Micronised lipids", "penetrate the hair to help repair the look and feel of damage."),
           ("Metal purifier", "antioxidant care that helps protect hair from metals in water.")),
      how("Massage into wet hair and scalp until it lathers.",
          "Rinse thoroughly and repeat if needed.",
          "Follow with Fusion Intense Repair Conditioner or Mask.")],
     [("Brand", WP), ("Product Name", "Fusion Intense Repair Shampoo"), ("Product Type", "Repairing shampoo"),
      ("Volume", "250ml / 8.4 fl oz"), ("Gender", "Women"), ("Hair Type", "Damaged hair"),
      ("Fragrance", "Floral-woody"), ("Best For", "Strengthening damaged, breakage-prone hair")],
     [("Strength inspired by silk", "Silk Steel technology helps weakened hair resist breakage."),
      ("Instantly smoother", "hair feels smoother and looks shinier right after washing."),
      ("Gentle cleanse", "cleans without stripping already fragile hair."),
      ("Try-me size", "250ml is a great way to start the Fusion routine.")],
     [("What causes the damage this shampoo targets?", "It is designed for hair weakened by colouring, bleaching, heat styling and everyday brushing, which can leave strands prone to snapping."),
      ("Do I need the whole Fusion range?", "The shampoo works on its own, but Wella's strongest anti-breakage results come from using it with the Fusion conditioner and mask."),
      ("Does it help with hard water?", "It contains a metal purifier that helps shield hair from metals found in tap water.")],
     "done",
     "EAN 4064666582931 not found online (Wella 4064666 prefix; supplier code kept). 250ml = Wella UK + Lookfantastic + Sally Beauty + Toni&Guy + ASOS. Spider-silk inspiration + floral-woody = Wella UK only. " + FUS_NOTE)

# ---------------------------------------------------------------- 9 Invigo Nutri-Enrich Mask 150ml
item(HC, "4064666585598", "Wella Professionals Invigo Nutri-Enrich Deep Nourishing Mask 150ml", W, "Unisex", "22.49", 1,
     "Hair Mask", "150", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [W, "Unisex", HC, "Hair Mask", "Invigo", "Nutri-Enrich", "Dry Hair", "Nourishing", "Goji Berry"],
     ("Wella Invigo Nutri-Enrich Deep Nourishing Mask 150ml – Dry Hair",
      "Shop Wella Invigo Nutri-Enrich Deep Nourishing Mask 150ml with goji berry, oleic acid and vitamin E for soft, smooth dry hair in just 5 minutes."),
     "A five-minute deep nourishing mask with goji berry, oleic acid and vitamin E for dry, stressed and brittle hair.",
     "Wella Professionals Invigo Nutri-Enrich Deep Nourishing Mask 150ml is a unisex weekly treatment for hair that feels dry, stressed or brittle. "
     "Its creamy formula delivers intense nourishment in just five minutes, replenishing moisture so hair feels softer, looks glossier and frizz is visibly reduced. "
     "Goji berry extract brings antioxidants, while oleic acid and panthenol hydrate and vitamin E helps protect against further damage. "
     "It completes the Invigo Nutri-Enrich shampoo and conditioner routine.",
     [keys(("Goji berry extract", "rich in antioxidants to help protect hair."),
           ("Oleic acid (omega-9)", "a fatty acid that deeply hydrates."),
           ("Panthenol (pro-vitamin B5)", "adds moisture and softness."),
           ("Vitamin E", "helps protect against further damage.")),
      how("Use once a week after shampooing.",
          "Apply to clean, damp hair and massage through.",
          "Leave on for 5 minutes, then rinse thoroughly.")],
     [("Brand", WP), ("Product Name", "Invigo Nutri-Enrich Deep Nourishing Mask"), ("Product Type", "Deep nourishing hair mask"),
      ("Volume", "150ml / 5.1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, stressed or brittle hair"),
      ("Treatment Time", "5 minutes, once a week"), ("Best For", "Weekly deep moisture and softness")],
     [("Results in five minutes", "a quick weekly treatment that fits into any wash routine."),
      ("Softer, glossier hair", "deep nourishment leaves dry hair silky and visibly less frizzy."),
      ("Antioxidant goji berry", "helps protect hair from environmental stress."),
      ("Completes the routine", "pairs with Invigo Nutri-Enrich shampoo and conditioner.")],
     [("How often should I use it?", "Once a week is recommended; very dry hair may enjoy it a little more often in place of conditioner."),
      ("Does it replace my conditioner?", "On mask days you can use it instead of your usual conditioner, then return to the Nutri-Enrich conditioner for the rest of the week."),
      ("Is it suitable for curly or coloured hair?", "It is designed for dry, stressed hair of any type, so it suits curls and coloured hair that feel dry or brittle.")],
     "done",
     "EAN 4064666585598 not found online (Wella 4064666 prefix; supplier code kept). 150ml = Lookfantastic + Sally Beauty UK + Myer + Adore Beauty + Sephora UK. "
     "Goji berry, oleic acid, panthenol, vitamin E = LF + Sally. Dry/damaged/brittle (LF) + dry/stressed (Sally). 5 minutes then rinse = LF + Sally; once a week = LF (+ Myer review). "
     "Deep nourishment, frizz, gloss = LF; protects against further damage = Sally; cream = Myer. 'Mask in place of conditioner' and 'curls/coloured' FAQs are general advice for a dry-hair mask. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Nutricurls Curlixir Balm 150ml
item(HC, "4064666041568", "Wella Professionals Nutricurls Curlixir Balm 150ml", W, "Unisex", "24.99", 3,
     "Hair Balm", "150", "ml", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [W, "Unisex", HC, "Curl Cream", "Nutricurls", "Curly Hair", "Leave-in", "Curl Definition", "Anti-Frizz"],
     ("Wella Professionals Nutricurls Curlixir Balm 150ml – Curl Defining",
      "Shop Wella Professionals Nutricurls Curlixir Balm 150ml, a leave-in curl balm with jojoba oil and wheat bran for defined, bouncy, frizz-free curls."),
     "A nourishing leave-in balm for curls and waves – jojoba oil, wheat bran and panthenol for soft definition and bounce.",
     "Wella Professionals Nutricurls Curlixir Balm 150ml is a unisex leave-in defining balm made for curly and wavy hair. "
     "It veils curls in moisture to ease dryness and frizz, then gives a soft hold that enhances your natural curl pattern with bounce and definition. "
     "The Nourish-In complex combines wheat bran extract and jojoba oil, with panthenol for extra moisture. "
     "Use it on damp hair as a styling primer, or smooth a little over dry curls between washes to refresh them.",
     [keys(("Wheat bran extract", "part of the Nourish-In complex; helps hair look and feel stronger."),
           ("Jojoba oil", "hydrates and softens curls."),
           ("Panthenol (pro-vitamin B5)", "boosts moisture for a supple feel.")),
      how("Pump a small amount into your palms.",
          "Work through towel-dried hair from lengths to ends, then style as usual.",
          "Between washes, smooth a little over dry curls to refresh definition.",
          "Leave in – do not rinse.")],
     [("Brand", WP), ("Product Name", "Nutricurls Curlixir Balm"), ("Product Type", "Leave-in curl defining balm"),
      ("Hold", "Soft"), ("Volume", "150ml / 5.1 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "Curly and wavy hair"), ("Best For", "Defining curls, reducing frizz and refreshing between washes")],
     [("Defined, bouncy curls", "enhances your natural pattern with a soft, touchable hold."),
      ("Moisture where curls need it", "jojoba oil and panthenol ease dryness and frizz."),
      ("Wet or dry", "use as a styling primer on damp hair or a refresher on dry hair."),
      ("Easy pump bottle", "dispense just the amount you need.")],
     [("Is it a conditioner or a styler?", "Both: it is a leave-in balm that nourishes like a conditioner and gives curls a soft, defining hold like a styler."),
      ("Will it work on loose waves?", "Yes. It is made for curls and waves; use a smaller amount on fine waves so they keep their movement."),
      ("Is it silicone-free?", "No. It contains amodimethicone, a conditioning silicone, so it may not suit you if you follow a strict silicone-free curl routine.")],
     "done",
     "EAN 4064666041568 not found online (Wella 4064666 prefix; supplier code kept). 150ml = Wella US (150ml/5.1 fl oz) + Lookfantastic + Sally Beauty UK + Galaxus CH + Zalando. "
     "Leave-in, soft hold, definition, bounce = Wella US + LF. Curls and waves = Wella US + LF. Wheat bran + jojoba oil (Nourish-In complex) + panthenol = Wella US + LF. "
     "Damp or dry hair use = Wella US + LF; pumps/towel-dried lengths = LF. Frizz = Wella US; dryness = LF. Amodimethicone in INCI = Wella US. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
