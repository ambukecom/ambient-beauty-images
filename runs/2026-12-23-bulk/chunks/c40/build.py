import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
CW = "Color Wow"
U = "Unisex"

def item(bc, title, price, qty, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=CW, type="Haircare", gender=U, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SUP = " Supplier gender Unisex kept."

# ---------------------------------------------------------------- 1 Dream Cocktail Kale-Infused 200ml
item("5060150185168", "Color Wow Dream Cocktail Kale-Infused Leave-In Treatment 200ml", "27.49", 3,
     "Hair Treatment", "200", "hair-treatment", GPC["hair-care"], {"suitable-for-hair-type": ["Damaged", "Colored"]},
     [CW, U, "Haircare", "Leave-In Treatment", "Dream Cocktail", "Heat Protection", "Anti-Breakage", "Damaged Hair"],
     ("Color Wow Dream Cocktail Kale-Infused Leave-In Treatment 200ml",
      "Shop Color Wow Dream Cocktail Kale-Infused 200ml, a heat-activated leave-in treatment with sea kale that helps strengthen brittle, breakage-prone hair."),
     "A heat-activated leave-in that turns every blow-dry into a strengthening treatment, powered by sulphur-rich sea kale.",
     "Color Wow Dream Cocktail Kale-Infused Leave-In Treatment 200ml is a unisex leave-in for brittle, fragile and damaged hair that snaps easily or splits at the ends. "
     "It is smoothed through towel-dried hair and then activated with heat, so your usual blow-dry does the work: the brand says it helps strengthen the hair's internal bonds and reduce breakage. "
     "The formula is built around blue sea kale (Crambe maritima) with a seaweed extract and conditioning agents, and it also acts as a heat protectant. "
     "It is especially suited to colour-treated and over-processed hair.",
     [keys(("Sea kale (Crambe maritima leaf extract)", "a sulphur-rich plant extract at the heart of the strengthening formula."),
           ("Seaweed (Ascophyllum nodosum extract)", "a marine extract included in the conditioning blend."),
           ("Conditioning agents", "behentrimonium methosulfate and polyquaternium-37 help soften and smooth.")),
      how("After shampooing and conditioning, lightly towel-dry hair.",
          "Shake, then dispense two to three pumps into your palm.",
          "Smooth through hair from just below the parting to the ends, adding more if needed.",
          "Do not rinse – blow-dry or heat style to activate.")],
     [("Brand", CW), ("Product Name", "Dream Cocktail Kale-Infused Leave-In Treatment"), ("Product Type", "Heat-activated leave-in treatment"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", U), ("Hair Type", "Brittle, fragile, damaged, colour-treated or chemically treated hair"),
      ("Best For", "Strengthening and heat protection during blow-drying")],
     [("Treatment while you style", "it works with the heat of your blow-dry, so strengthening fits into your usual routine."),
      ("Built-in heat protection", "one step that both treats and protects hair before hot tools."),
      ("Made for fragile hair", "a go-to for over-processed, coloured hair that breaks easily."),
      ("Weightless leave-in", "no rinsing and no heavy residue – just smoother, stronger-feeling lengths.")],
     [("Do I need to use heat for it to work?", "Yes. Color Wow designs it to be heat-activated, so apply it to towel-dried hair and then blow-dry or heat style."),
      ("Can I use it on coloured or bleached hair?", "Yes. It is aimed at brittle hair, including colour-treated and chemically treated hair that has become fragile."),
      ("Is it a heat protectant too?", "Yes. As well as treating the hair, it acts as a heat protectant, so you can skip a separate heat-protection spray.")],
     "done",
     "Identity/200ml/sea kale + Ascophyllum + behentrimonium methosulfate + polyquaternium-37 + heat-activated leave-in + heat protectant = Color Wow UK site (uk.colorwowhair.com/products/dream-cocktail-kale) + Harrods UK. "
     "Brittle/fragile/damaged, colour/chemically treated = Color Wow UK; colour-damaged hair = Harrods. How to use (2-3 pumps, below part to ends, heat to activate) = Color Wow UK + Harrods (apply to towel-dried lengths, activate with heat). "
     "Breakage % claim and vegan/sulphate-free badges left out (single source / unclear icons). EAN not found online (Shopify dup check clean)." + SUP)

# ---------------------------------------------------------------- 2 Dream Filter 200ml
item("5060150185489", "Color Wow Dream Filter Pre-Shampoo Mineral Remover 200ml", "27.49", 2,
     "Hair Treatment", "200", "hair-treatment", GPC["hair-care"], {"suitable-for-hair-type": ["Colored"]},
     [CW, U, "Haircare", "Pre-Shampoo Treatment", "Dream Filter", "Hard Water", "Mineral Remover", "Vegan"],
     ("Color Wow Dream Filter Pre-Shampoo Mineral Remover 200ml – Hard Water",
      "Shop Color Wow Dream Filter 200ml, a vegan pre-shampoo spray that lifts hard-water minerals and buildup in minutes for brighter, shinier, softer hair."),
     "A three-minute pre-shampoo detox that lifts hard-water minerals and buildup to bring back shine and true colour.",
     "Color Wow Dream Filter Pre-Shampoo Mineral Remover 200ml is a unisex spray treatment used on dry hair before shampooing. "
     "It is designed to remove the minerals and metals in tap water – such as copper, iron, calcium and magnesium – that can leave hair dull, brassy, greenish or rough. "
     "Spritzed on and left for one to three minutes, it helps hair look brighter and feel silkier and softer once shampooed. "
     "It suits all hair types and is especially useful in hard-water areas and for colour-treated, blonde, white or grey hair.",
     [keys(("Mineral-binding polymers", "help lift mineral and metal deposits from the hair."),
           ("Tetrasodium glutamate diacetate and sodium phytate", "chelating ingredients that bind to hard-water minerals."),
           ("Glycerin", "helps keep hair feeling soft rather than stripped.")),
      how("Apply to dry hair before shampooing.",
          "Spray evenly until the hair is saturated.",
          "Leave on for one to three minutes.",
          "Shampoo as usual. After colouring, wait at least five to seven shampoos before using it.")],
     [("Brand", CW), ("Product Name", "Dream Filter Pre-Shampoo Mineral Remover"), ("Product Type", "Pre-shampoo mineral-removing spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", U), ("Hair Type", "All hair types; ideal for hard-water areas and colour-treated, blonde, white or grey hair"),
      ("Best For", "Removing hard-water buildup and reviving dull, brassy-looking hair")],
     [("A fix for hard water", "tackles the mineral film that tap water can leave behind on hair."),
      ("Brighter colour", "helps keep blondes, greys and coloured hair from looking dull, brassy or green."),
      ("Fast and easy", "just spray onto dry hair, wait a few minutes and shampoo."),
      ("Vegan formula", "a vegan, sulphate-free pre-wash step.")],
     [("How often should I use Dream Filter?", "Use it whenever hair feels coated or looks dull from hard water – Color Wow says it can even be used daily if needed."),
      ("Can I use it straight after colouring my hair?", "Not straight away. Wait at least five to seven shampoos after a colour service before using it."),
      ("Do I apply it to wet or dry hair?", "To dry hair. Spray until saturated, leave for one to three minutes, then shampoo.")],
     "done",
     "EAN 5060150185489 = Space NK (Dream Filter Pre-Shampoo Mineral Remover 200ml). 200ml + pre-shampoo mineral remover + dry hair, 1-3 min, then shampoo = Space NK + Sally Beauty UK + Sephora UK. "
     "Copper/iron/magnesium/calcium = Space NK; dull/brassy = Space NK + Sally. Hard-water areas = Space NK + Sally. All hair types, colour-treated/blonde/white/grey = Sally (+ Space NK reviews). "
     "Vegan = Space NK + Sally; sulphate-free = Space NK (free of sulphates) + Sally. Chelating INCI = Space NK + Sephora UK. Wait 5-7 shampoos after colouring = Sally only (brand direction, kept as safety advice); daily use = Sephora UK only." + SUP)

# ---------------------------------------------------------------- 3 Extra Mist-ical Shine Spray 150ml
item("5060150185083", "Color Wow Extra Mist-ical Shine Spray 150ml", "33.49", 5,
     "Hair Spray", "150", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, U, "Haircare", "Shine Spray", "Extra Mist-ical", "Finishing Spray", "High Gloss", "Vegan"],
     ("Color Wow Extra Mist-ical Shine Spray 150ml – Glossy Finishing Mist",
      "Shop Color Wow Extra Mist-ical Shine Spray 150ml, a fine, non-greasy finishing mist with mullein flower for mirror-like gloss. Free UK delivery over £40."),
     "An ultra-fine, flower-powered finishing mist that gives hair a glassy, light-catching shine without grease.",
     "Color Wow Extra Mist-ical Shine Spray 150ml is a unisex finishing spray that adds high gloss and a smooth, mirror-like finish to styled hair. "
     "Its headline ingredient is mullein flower, inspired by the plant's light-reflecting qualities, so hair looks luminous rather than coated. "
     "The mist is super-fine, non-greasy and non-sticky, and revives dull hair in seconds. "
     "For an even deeper glow, it can be followed with a blow-dry or straighteners.",
     [keys(("Mullein flower (hydrolyzed Verbascum thapsus flower)", "the light-reflecting, flower-powered star of the formula."),
           ("Lightweight silicones", "cyclopentasiloxane and phenyl trimethicone for slip and gloss."),
           ("Glycerin and phytantriol", "help hair feel smooth and supple.")),
      how("After styling, mist lightly all over the hair for instant gloss.",
          "For deeper shine, follow with a blow-dry or a pass of straighteners.")],
     [("Brand", CW), ("Product Name", "Extra Mist-ical Shine Spray"), ("Product Type", "Shine and finishing spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", U), ("Hair Type", "All hair, especially dull or colour-treated hair"),
      ("Best For", "Finishing styles with glossy, mirror-like shine")],
     [("Glass-like gloss", "a super-fine mist that makes hair reflect the light."),
      ("Never greasy", "non-sticky and lightweight, so hair stays soft and swingy."),
      ("Instant refresh", "brings tired, dull hair back to life between washes."),
      ("Vegan and cruelty-free", "shine with a clean conscience.")],
     [("Will it make my hair look oily?", "No. It is an ultra-fine, non-greasy mist designed to add shine without weight or stickiness."),
      ("When should I use it?", "Use it as the last step on finished styles; for a deeper glow, blow-dry or straighten after misting."),
      ("Is it good for coloured hair?", "Yes. Color Wow aims it at colour-treated hair, which can look dull – the mist adds back gloss and radiance.")],
     "needs-review",
     "NEEDS REVIEW – size: UK retailers (Cult Beauty, Selfridges, Lookfantastic, M&S) now list 162ml; 150ml seen only on Nahdi (UAE) search result – supplier 150ml kept; check pack. EAN 5060150185083 not found online. "
     "Mullein flower + fine non-greasy mist + mist after styling, blow-dry for deeper shine = Cult Beauty + Selfridges. Vegan/cruelty-free = Selfridges. Colour-treated = Cult Beauty. "
     "Heat protection claim only on Cult Beauty – left out." + SUP)

# ---------------------------------------------------------------- 4 Get In Shape 150ml
item("5060150185243", "Color Wow Get In Shape 2-in-1 Working Hairspray 150ml", "28.99", 5,
     "Hair Spray", "150", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, U, "Haircare", "Hairspray", "Get In Shape", "Working Spray", "Non-Aerosol", "Heat Protection"],
     ("Color Wow Get In Shape 2-in-1 Working Hairspray 150ml – Flexible Hold",
      "Shop Color Wow Get In Shape 150ml, a non-aerosol working hairspray with firm, brushable hold, high gloss and heat protection. Free UK delivery over £40."),
     "A non-aerosol working spray that shapes and holds firmly yet stays brushable, with a glossy, non-sticky finish.",
     "Color Wow Get In Shape 2-in-1 Working Hairspray 150ml is a unisex, non-aerosol spray that works both while you style and once you have finished. "
     "It makes hair mouldable and brushable, so you can shape, restyle and control flyaways without stiffness or stickiness, while giving firm, long-lasting hold. "
     "The finish is high-gloss and won't yellow or darken colour, and it helps protect hair from hot tools. "
     "Panthenol and hydrolysed keratin sit alongside the hold-forming polymers to keep hair feeling cared for.",
     [keys(("Flexible hold polymers", "give firm, buildable hold that stays brushable."),
           ("Panthenol", "helps hydrate and condition."),
           ("Hydrolysed keratin", "a protein that helps hair feel stronger.")),
      how("Hold 20–25cm from dry hair and spray.",
          "Mist over finished styles to set them, or lift sections and spray underneath for extra volume and lift.",
          "Reapply through the day to reshape or tame flyaways.")],
     [("Brand", CW), ("Product Name", "Get In Shape 2-in-1 Working Hairspray"), ("Product Type", "Non-aerosol working hairspray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", U), ("Hair Type", "All hair types"),
      ("Best For", "Shaping, restyling, volume and spot control")],
     [("Hold that moves", "firm control that you can still brush through and reshape."),
      ("Prep and finish in one", "use it before hot tools or to set the finished look."),
      ("Colour-friendly gloss", "a high-shine finish that won't yellow or darken colour."),
      ("Non-aerosol", "a pump spray that is easy to target exactly where you need it.")],
     [("Is it an aerosol?", "No. Get In Shape is a non-aerosol spray, which makes it easy to direct onto specific sections or flyaways."),
      ("Will it leave my hair stiff?", "No. It gives firm hold but keeps hair brushable and mouldable, without a crunchy or sticky feel."),
      ("Can I use it before curling or straightening?", "Yes. It helps prep hair for hot tools and offers heat protection, then can be reapplied to set the style.")],
     "done",
     "EAN 5060150185243 = Space NK (Get In Shape 2 In 1 Working Hairspray 150ml, UK200061736 listing shows EAN in search). 150ml = Sephora UK + Space NK + Harrods + Cult Beauty. "
     "Non-aerosol, brushable/mouldable firm hold, not stiff/sticky, high gloss, won't yellow or darken colour, heat protection = Sephora UK + Space NK (+ Harrods). "
     "Panthenol + hydrolyzed keratin INCI = Sephora UK + Space NK + Harrods. How to use (20-25cm, set or spray underneath for lift) = Sephora UK + Space NK. All hair types = Harrods only." + SUP)

# ---------------------------------------------------------------- 5 Insta-Wow 200ml
item("5060150185915", "Color Wow Insta-Wow Advanced Dry Shampoo 200ml", "30.49", 5,
     "Dry Shampoo", "200", "shampoo", GPC["shampoo"], {"product-form": ["Spray"]},
     [CW, U, "Haircare", "Dry Shampoo", "Insta-Wow", "Residue-Free", "Oil Absorbing", "Talc-Free"],
     ("Color Wow Insta-Wow Advanced Dry Shampoo 200ml – Residue-Free",
      "Shop Color Wow Insta-Wow Advanced Dry Shampoo 200ml. A residue-free, talc-free spray with rice starch and olive leaf that absorbs oil and refreshes hair."),
     "A next-generation dry shampoo that soaks up oil and leaves hair feeling freshly washed – without the white cast.",
     "Color Wow Insta-Wow Advanced Dry Shampoo 200ml is a unisex dry shampoo developed to avoid the usual downsides of the format: no visible residue, no chalky clumps and no talc. "
     "Sprayed at the roots, rice starch absorbs excess oil while botanicals such as olive leaf, witch hazel, moringa and lotus flower help the scalp feel clean and fresh. "
     "Hair is left soft, smooth and with a little extra body, looking as if it has just been washed. "
     "It is suitable for all hair types.",
     [keys(("Rice starch", "absorbs excess oil at the roots."),
           ("Olive leaf extract", "a botanical the brand includes to help keep the scalp free of flakes."),
           ("Witch hazel, moringa and lotus flower", "plant extracts that help hair and scalp feel refreshed.")),
      how("Use on dry hair and shake the can well.",
          "Hold about 20cm away, section the hair and spray towards the roots in oily areas, lifting sections to reach underneath.",
          "Leave for a few seconds, then work through with fingers or a brush.")],
     [("Brand", CW), ("Product Name", "Insta-Wow Advanced Dry Shampoo"), ("Product Type", "Dry shampoo spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", U), ("Hair Type", "All hair types"),
      ("Best For", "Refreshing oily roots between washes")],
     [("No white cast", "a virtually residue-free finish that works on every hair colour."),
      ("Fresh-washed feel", "soaks up oil and leaves hair soft, smooth and touchable."),
      ("Talc-free", "a modern formula built on rice starch and botanicals."),
      ("Extra day between washes", "ideal for busy mornings, after the gym or on travel days.")],
     [("Will it leave a white residue on dark hair?", "It is designed to be virtually residue-free, so it should not leave a visible white cast when worked through."),
      ("Does it contain talc?", "No. Insta-Wow is talc-free and uses rice starch to absorb oil."),
      ("How far away should I spray it?", "Hold the can about 20cm from the hair and spray towards the roots, then wait a few seconds before brushing through.")],
     "done",
     "EAN 5060150185915 = Space NK UK (Insta-WOW Advanced Dry Shampoo 200ml). 200ml = Space NK + Sephora UK + Harrods/M&S/Lookfantastic listings. "
     "Absorbs oil, residue-free, freshly washed = Space NK + Sephora UK. Rice starch, witch hazel, moringa, lotus, olive leaf = Space NK + Sephora UK INCI. Talc-free + all hair types + anti-flake (olive leaf) = Space NK only. "
     "How to use (20cm, section, roots, wait, brush) = Space NK + Sephora UK. Taxonomy: Shopify has no dry-shampoo category – used Shampoo hb-3-10-13-3." + SUP)

# ---------------------------------------------------------------- 6 Money Mist 150ml
item("5060150185731", "Color Wow Money Mist Leave-In Conditioner 150ml", "29.49", 2,
     "Hair Treatment", "150", "conditioner", GPC["conditioner"], {"product-form": ["Spray"], "conditioner-effect": ["Detangling", "Shine", "Strengthening"]},
     [CW, U, "Haircare", "Leave-In Conditioner", "Money Mist", "Detangling", "Anti-Frizz", "Heat Protection"],
     ("Color Wow Money Mist Leave-In Conditioner 150ml – All Hair Types",
      "Shop Color Wow Money Mist 150ml, a leave-in conditioner spray with seaweed extracts that detangles, smooths frizz, adds shine and helps protect from heat."),
     "A featherlight leave-in mist that detangles, tames frizz and boosts shine, with a blend of seaweed extracts.",
     "Color Wow Money Mist Leave-In Conditioner 150ml is a unisex spray conditioner for all hair types and textures, from fine to coarse, dry or damaged. "
     "Misted through clean, damp hair, it moisturises and detangles so the comb glides through, while helping to reduce breakage and frizz. "
     "Its formula features a blend of seaweed and algae extracts – chlorella, carrageenan, wakame and kelp – with hydrolysed rice protein. "
     "It also helps protect hair from heat styling, leaving it soft, flexible and glossy.",
     [keys(("Seaweed and algae extracts", "chlorella, carrageenan (Irish moss), wakame and kelp extracts in a nourishing blend."),
           ("Hydrolysed rice protein", "helps hair feel stronger and more flexible."),
           ("Conditioning agents", "help detangle and smooth the hair.")),
      how("Shampoo, and condition if desired.",
          "Mist evenly through clean, damp hair.",
          "Comb through to distribute – do not rinse.",
          "Style as usual.")],
     [("Brand", CW), ("Product Name", "Money Mist Leave-In Conditioner"), ("Product Type", "Leave-in conditioner spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", U), ("Hair Type", "All hair types and textures – fine, frizzy, coarse, dry or damaged"),
      ("Best For", "Detangling, frizz control and shine after washing")],
     [("Effortless detangling", "a quick spritz helps the comb slip through damp hair."),
      ("Smoother, shinier finish", "helps calm frizz and leaves hair glossy."),
      ("Protects as you style", "heat protection built into your leave-in step."),
      ("Light enough for fine hair", "a mist, not a cream, so it conditions without weighing hair down.")],
     [("Is Money Mist suitable for fine hair?", "Yes. It is suitable for all hair types and textures, including fine hair, and its mist format keeps it light."),
      ("Do I rinse it out?", "No. It is a leave-in: mist through clean, damp hair, comb through and style as usual."),
      ("Does it protect against heat styling?", "Yes. As well as conditioning, it helps protect hair from heat when you blow-dry or use hot tools.")],
     "done",
     "Identity/150ml/leave-in conditioner spray = Sephora UK + Beauty Bay (+ Lookfantastic/Cult Beauty/M&S listings). Detangle/frizz/breakage/heat protection = Sephora UK + Beauty Bay; shine = Sephora UK. "
     "Seaweed extracts (chlorella/pyrenoidosa, carrageenan, Undaria, Laminaria) = Sephora UK + Beauty Bay; hydrolyzed rice protein = Beauty Bay INCI. All hair types = Sephora UK + Beauty Bay; fine/frizzy/coarse/dry/damaged = Beauty Bay. "
     "How to use = Sephora UK + Beauty Bay. Clinical % claims, UV protection and hair-growth claim left out. Title drops supplier word 'Spray' per standard. EAN not found online." + SUP)

# ---------------------------------------------------------------- 7 Raise the Root 150ml
item("5060150185250", "Color Wow Raise the Root Thicken & Lift Spray 150ml", "27.99", 5,
     "Hair Styling", "150", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"], "suitable-for-hair-type": ["Fine"]},
     [CW, U, "Haircare", "Root Lift Spray", "Raise the Root", "Volume", "Fine Hair", "Thickening"],
     ("Color Wow Raise the Root Thicken & Lift Spray 150ml – Root Volume",
      "Shop Color Wow Raise the Root Thicken & Lift Spray 150ml for all-day root lift and fuller-looking hair. Non-yellowing, ideal for fine, flat hair."),
     "A thickening root spray that gives flat hair lasting lift and bounce – without stiffness or grease.",
     "Color Wow Raise the Root Thicken & Lift Spray 150ml is a unisex volumising spray targeted at the roots, where flat hair needs it most. "
     "It works on damp or dry hair: spray at the root, style, and the heat of your dryer locks in all-day lift. "
     "Proprietary elastomers create bounce and fullness, with panthenol and hydrolysed keratin in the formula, and the finish is non-yellowing and non-greasy. "
     "It is suitable for all hair types and especially good for fine, flat or thin hair.",
     [keys(("Proprietary elastomers", "the brand's lifting technology for root bounce."),
           ("VP/VA copolymer", "a styling polymer that helps hold the lift."),
           ("Panthenol and hydrolysed keratin", "help hair feel conditioned and fuller.")),
      how("Spray onto damp or dry hair, concentrating at the roots.",
          "Style as desired.",
          "Blow-dry with heat for the longest-lasting lift.")],
     [("Brand", CW), ("Product Name", "Raise the Root Thicken & Lift Spray"), ("Product Type", "Root lift and thickening spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", U), ("Hair Type", "All hair types; ideal for fine, flat or thin hair"),
      ("Best For", "Root lift and volume for everyday styles")],
     [("Lift where it counts", "targets the roots for visible height and bounce."),
      ("Wet or dry", "use it before blow-drying or to revive second-day hair."),
      ("No crunch, no grease", "volume that stays soft without a sticky or stiff feel."),
      ("Colour-friendly", "a non-yellowing formula that suits light and coloured hair.")],
     [("Can I use it on dry hair?", "Yes. Raise the Root works on both damp and dry hair, so you can use it to style after washing or to boost flat roots on second-day hair."),
      ("Will it make fine hair feel sticky?", "It is designed to give lift without stickiness or stiffness, which is why it suits fine and thin hair."),
      ("How do I make the lift last longest?", "Spray at the roots and then blow-dry – heat helps lock in the lift for the whole day.")],
     "done",
     "Identity/150ml/root lift spray = Beauty Bay + Harrods (+ Lookfantastic/Sephora US/Myer listings). Wet or dry hair = Beauty Bay + Harrods. Proprietary elastomers, panthenol, hydrolyzed keratin, PEG-75 lanolin, VP/VA copolymer = Beauty Bay + Harrods INCI. "
     "Non-yellowing = Beauty Bay + Harrods; grease-free = Harrods; no stickiness/stiffness = Beauty Bay. All hair types, fine/flat/thin + how to use (roots, blow-dry heat) = Beauty Bay only (brand copy). "
     "Built-in heat protection claim (Beauty Bay only) left out. EAN not found online." + SUP)

# ---------------------------------------------------------------- 8 Snag-Free 295ml
item("5060150185700", "Color Wow Curl Wow Snag-Free Pre-Shampoo Detangler 295ml", "26.49", 2,
     "Hair Treatment", "295", "hair-treatment", GPC["hair-care"], {},
     [CW, U, "Haircare", "Detangler", "Curl Wow", "Curly Hair", "Pre-Shampoo Treatment", "Sulphate-Free"],
     ("Color Wow Curl Wow Snag-Free Pre-Shampoo Detangler 295ml – Curly Hair",
      "Shop Color Wow Curl Wow Snag-Free Pre-Shampoo Detangler 295ml with pracaxi and coconut oils for faster, easier, knot-free wash days on curls and coils."),
     "A pre-wash detangler for curls and coils that adds serious slip with pracaxi and coconut oils, so knots melt away before you shampoo.",
     "Color Wow Curl Wow Snag-Free Pre-Shampoo Detangler 295ml is a unisex pre-shampoo treatment for curly hair, from loose curls to tight coils. "
     "Applied to wet hair before shampooing, it gives strands slip so you can rake and comb through quickly, with less breakage and shedding than detangling dry or mid-wash. "
     "Pracaxi oil and coconut oil lead the formula, helping hair glide and calming frizz, while glycerin and panthenol add moisture. "
     "The result is a faster, easier and more comfortable wash day.",
     [keys(("Pracaxi oil", "a vitamin-rich oil that helps add slip and fight frizz."),
           ("Coconut oil", "helps maximise slip and minimise breakage."),
           ("Glycerin and panthenol", "help keep curls moisturised.")),
      how("Before shampooing, wet the hair and divide it into large sections.",
          "Smooth the detangler through each section from root to end.",
          "Rake through with your fingers or a wide-tooth comb.",
          "Rinse lightly, then shampoo as usual.")],
     [("Brand", CW), ("Product Name", "Curl Wow Snag-Free Pre-Shampoo Detangler"), ("Product Type", "Pre-shampoo detangler"),
      ("Volume", "295ml / 10 fl oz"), ("Gender", U), ("Hair Type", "Curly, coily and dry hair"),
      ("Best For", "Detangling curls quickly and gently on wash day")],
     [("Wash day, made quicker", "detangle before you shampoo instead of battling knots in the shower."),
      ("Less breakage", "plenty of slip means fewer snapped strands and less shedding."),
      ("Curl-loving oils", "pracaxi and coconut oils for softness and frizz control."),
      ("Generous 295ml", "a large bottle for thick, long or voluminous curls.")],
     [("Why detangle before shampooing?", "Shampoo can make curls knot and tangle further. Detangling first with lots of slip means you shampoo hair that is already smooth, so wash day is quicker and gentler."),
      ("Is it suitable for type 4 coils?", "Yes. It is designed for curly hair across the spectrum, from curls to coils, and is especially helpful for dry hair."),
      ("Does it contain sulphates?", "No. It is a sulphate-free formula.")],
     "done",
     "Identity/295ml/pre-shampoo detangler for curly hair (Curl Wow range) = Harrods UK + Sephora UK (+ Lookfantastic, Cult Beauty, Superdrug titles). Pracaxi + coconut oils = Harrods + Sephora UK; glycerin = both INCI; panthenol = Sephora UK. "
     "Curls to coils, dry hair, sulphate-free = Harrods; how to use (wet hair, sections, root to end, fingers/wide-tooth comb, rinse lightly) = Sephora UK; less breakage = Harrods + Sephora UK. "
     "Supplier form 'Shampoo' changed to Hair Treatment (it is a pre-shampoo detangler, not a shampoo). 20->5 min claim left out. EAN not found online." + SUP)

# ---------------------------------------------------------------- 9 Speed Dry 150ml
item("5060150185236", "Color Wow Speed Dry Blow-Dry Spray 150ml", "25.99", 2,
     "Hair Styling", "150", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, U, "Haircare", "Blow-Dry Spray", "Speed Dry", "Heat Protection", "Alcohol-Free", "Sulphate-Free"],
     ("Color Wow Speed Dry Blow-Dry Spray 150ml – Faster Drying",
      "Shop Color Wow Speed Dry Blow-Dry Spray 150ml, an alcohol-free primer with keratin and panthenol that cuts drying time and protects from heat."),
     "A blow-dry primer that helps water leave hair faster – so you spend less time under the dryer, with heat protection built in.",
     "Color Wow Speed Dry Blow-Dry Spray 150ml is a unisex pre-styling spray that helps cut blow-drying and air-drying time – by 30% or more, according to the brand. "
     "It pushes water out of the hair while keeping moisture in, so hair dries faster without feeling parched. "
     "Hydrolysed keratin, panthenol and polyquaternium-59 condition and shield the strands, and the formula offers heat protection and is alcohol- and sulphate-free. "
     "It suits all hair types and is a particular time-saver for long, thick or frizz-prone hair.",
     [keys(("Hydrolysed keratin", "a protein that helps hair feel stronger and smoother."),
           ("Panthenol", "provitamin B5 that helps keep moisture in."),
           ("Polyquaternium-59 and PVP", "conditioning and film-forming ingredients that help shield the strands.")),
      how("Shampoo and condition, then towel-dry.",
          "Spray generously through the hair and comb through.",
          "Add any other styling products, then blow-dry as usual.")],
     [("Brand", CW), ("Product Name", "Speed Dry Blow-Dry Spray"), ("Product Type", "Blow-dry primer and heat protection spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", U), ("Hair Type", "All hair types; ideal for long, thick or frizzy hair"),
      ("Best For", "Faster blow-drying and air-drying")],
     [("Time back in your morning", "helps hair dry noticeably faster, whether you blow-dry or air-dry."),
      ("Less heat exposure", "shorter drying time plus built-in heat protection."),
      ("Moisture stays in", "speeds drying without leaving hair dry or rough."),
      ("Alcohol-free formula", "also free of sulphates – gentle on coloured hair.")],
     [("How much faster will my hair dry?", "Color Wow says it can cut blow-drying or air-drying time by 30% or more – the effect is most noticeable on long or thick hair."),
      ("Can I use it with other styling products?", "Yes. Spray it on towel-dried hair first, comb through, then layer your usual styling products before blow-drying."),
      ("Does it protect from heat?", "Yes. It has heat protection built in, so it doubles as your pre-blow-dry protector.")],
     "done",
     "Identity/150ml = Harrods UK + Beauty Bay (+ Lookfantastic, Cult Beauty, Sephora UK listings). Cuts drying time 30%+ (brand claim, worded as brand's) + removes water/keeps moisture + heat protection + alcohol- and sulphate-free = Harrods + Beauty Bay. "
     "Keratin, panthenol, polyquaternium-59, PVP = Harrods + Beauty Bay INCI. All hair types = both; frizzy = Harrods; long/thick = Beauty Bay. How to use = Beauty Bay only (brand directions). EAN not found online." + SUP)

# ---------------------------------------------------------------- 10 Texas Hold'em 290ml
item("5060150185830", "Color Wow Texas Hold 'Em Big Hold Hairspray 290ml", "29.99", 3,
     "Hair Spray", "290", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, U, "Haircare", "Hairspray", "Texas Hold 'Em", "Strong Hold", "Humidity Resistant", "Vegan"],
     ("Color Wow Texas Hold 'Em Big Hold Hairspray 290ml – Strong Hold",
      "Shop Color Wow Texas Hold 'Em Big Hold Hairspray, a fast-drying, flake-free, humidity-resistant spray that keeps big styles from falling or frizzing."),
     "A super-strong, humidity-resistant finishing spray made to keep big, voluminous styles up and frizz-free all day.",
     "Color Wow Texas Hold 'Em Big Hold Hairspray 290ml is a unisex finishing spray for big hair that needs to stay big. "
     "Sprayed over finished styles, it locks in volume and shape so they don't fall, flop or frizz, even in humid weather. "
     "It is fast-drying and flake-free, with a less wet spray that the brand says deposits up to 50% less alcohol than leading hairsprays, and emollients keep hair supple and mouldable. "
     "It also offers heat and UV protection to help guard colour.",
     [keys(("Hold polymers", "octylacrylamide/acrylates and VA/crotonates copolymers for strong, lasting hold."),
           ("Dimethicone and triethyl citrate", "help keep hair soft, supple and mouldable."),
           ("UV filter (ethylhexyl salicylate)", "helps protect colour from fading.")),
      how("Shake the can well.",
          "Spray onto finished, styled hair from about 25cm away.",
          "For precise control of flyaways, spray onto a brush first and smooth over.")],
     [("Brand", CW), ("Product Name", "Texas Hold 'Em Big Hold Hairspray"), ("Product Type", "Strong-hold finishing hairspray"),
      ("Volume", "290ml"), ("Gender", U), ("Hair Type", "All hair types"),
      ("Best For", "Big, voluminous styles and humid days")],
     [("Big hair, held", "strong hold that keeps volume from dropping through the day."),
      ("Humidity-proof", "helps styles resist frizz and collapse in damp weather."),
      ("Dries fast, no flakes", "a less wet spray that brushes out cleanly."),
      ("Protects colour", "heat and UV protection to help keep colour looking fresh.")],
     [("How strong is the hold?", "It is Color Wow's big-hold spray – a super-strong finish designed to keep voluminous styles in place, while emollients stop hair feeling brittle."),
      ("Will it make my hair crunchy or flaky?", "It is designed to be fast-drying and flake-free, with a less wet spray, so hair stays mouldable rather than crispy."),
      ("Does it work in humid weather?", "Yes. It is formulated to resist humidity, so big styles hold their shape without frizzing.")],
     "needs-review",
     "NEEDS REVIEW – size: Color Wow US site lists one size (8.8 oz; image file says 291ml) and Myer/Stefan/Price Attack (AU) sell 291ml; UK retailers (Lookfantastic, M&S, Harrods) sell 234ml. Supplier 290ml kept – check the can (could be the 291ml can). EAN 5060150185830 not found online. "
     "Strong hold, humidity resistance (82% retention), keeps big styles from falling/frizzing, fast-drying, flake-free, up to 50% less alcohol, heat + UV protection, vegan = colorwowhair.com + Myer. "
     "Emollients for suppleness, less wet = Sephora UK. INCI polymers/dimethicone/triethyl citrate = colorwowhair.com + Sephora UK; ethylhexyl salicylate = colorwowhair.com. How to use (shake, ~25cm/10in) = colorwowhair.com + Myer + Sephora UK; brush tip = colorwowhair.com. "
     "Note: US formula lists HFC-152a propellant, UK/AU list butane/propane." + SUP)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c40")
