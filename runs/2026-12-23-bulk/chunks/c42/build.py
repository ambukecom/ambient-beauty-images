import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c42"

# runtime additions (see result.json)
MO["product-form"]["Foam"] = "186960413012"
MO["product-form"]["Lotion"] = "652383027540"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
GW, GG_, LO = "Goldwell", "Grow Gorgeous", "L'Oréal"
LP = "L'Oréal Professionnel"
H = "Haircare"

# ---------------------------------------------------------------- 1 Goldwell Rich Repair Shampoo 1000ml
item(H, "4021609028505", "Goldwell Dualsenses Rich Repair Restoring Shampoo 1000ml", GW, "Unisex", "28.99", 5,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"],
     {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [GW, "Unisex", "Haircare", "Shampoo", "Dualsenses", "Rich Repair", "Dry Hair", "Damaged Hair", "Salon Size"],
     ("Goldwell Dualsenses Rich Repair Restoring Shampoo 1000ml – Dry Hair",
      "Shop Goldwell Dualsenses Rich Repair Restoring Shampoo 1000ml, a salon-size repair shampoo for dry, damaged and coloured hair. Free UK delivery over £40."),
     "A nourishing repair shampoo for dry, damaged hair, built on Goldwell's IntraLipid complex with FadeStop colour care.",
     "Goldwell Dualsenses Rich Repair Restoring Shampoo 1000ml is a unisex, salon-size shampoo for dry, damaged and coloured hair, including thick or coarse textures. "
     "It cleanses gently while helping to rebuild the hair's surface, so lengths feel smoother and look healthier wash after wash. "
     "Its IntraLipid complex targets the damage, while the FadeStop formula helps reduce colour loss – making it the first step in Goldwell's Rich Repair routine.",
     [keys(("IntraLipid complex", "helps repair and restore the hair's surface."),
           ("FadeStop formula", "helps minimise colour fading with every wash."),
           ("Instant SmartCare", "delivers care to split ends and brittle areas."),
           ("Panthenol and hydrolysed rice protein", "conditioning ingredients in the formula.")),
      how("Apply to wet hair.",
          "Massage into a rich lather.",
          "Rinse thoroughly and follow with a Rich Repair conditioner or treatment.")],
     [("Brand", GW), ("Product Name", "Dualsenses Rich Repair Restoring Shampoo"), ("Product Type", "Repair shampoo"),
      ("Volume", "1000ml / 33.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, damaged, coloured, thick or coarse hair"),
      ("Best For", "Regular repair cleansing at home or in the salon")],
     [("Repair from the first wash", "the IntraLipid complex starts restoring dry, damaged lengths as you cleanse."),
      ("Kind to colour", "the FadeStop formula helps keep coloured hair looking vibrant for longer."),
      ("Litre-size value", "a 1000ml bottle that lasts for months – ideal for families, long hair or salon use."),
      ("Made for thick and coarse hair", "rich enough to care for hair that feels rough and brittle.")],
     [("Is it suitable for coloured hair?", "Yes. It is designed for dry, damaged and coloured hair, and its FadeStop formula helps reduce colour loss."),
      ("Is it sulphate-free?", "No. The ingredient list includes sodium laureth sulfate alongside gentler coco-glucoside and betaine cleansers."),
      ("Will it suit fine hair?", "It is formulated mainly for thick, coarse, dry or damaged hair; fine hair that gets weighed down easily may prefer a lighter shampoo.")],
     "done",
     "EAN 4021609028505 = Galaxus CH (GTIN meta, Rich Repair 1000ml). Lookfantastic UK 1000ml page = description, IntraLipid, FadeStop, Instant SmartCare, INCI (SLES – not called sulphate-free), how to use. "
     "IntraLipid + FadeStop + dry/damaged hair + how to use = both sources. Vegan/silicone-free (LF only) left out.")

# ---------------------------------------------------------------- 2 Goldwell Ultra Volume Conditioner 1000ml
item(H, "4021609061526", "Goldwell Dualsenses Ultra Volume Bodifying Conditioner 1000ml", GW, "Women", "34.99", 4,
     "Conditioner", "1000", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Fine"], "conditioner-effect": ["Detangling", "Color protection"]},
     [GW, "Women", "Haircare", "Conditioner", "Dualsenses", "Ultra Volume", "Fine Hair", "Volumising", "Salon Size"],
     ("Goldwell Dualsenses Ultra Volume Bodifying Conditioner 1000ml",
      "Shop Goldwell Dualsenses Ultra Volume Bodifying Conditioner 1000ml, a lightweight volume conditioner with rice protein for fine, flat or limp hair."),
     "A lightweight bodifying conditioner that detangles fine, flat hair and gives it lift, with rice protein and built-in colour care.",
     "Goldwell Dualsenses Ultra Volume Bodifying Conditioner 1000ml is a women's volumising conditioner for fine or limp hair, in a salon-size litre bottle. "
     "Instead of coating hair, it conditions lightly so strands detangle easily yet keep their bounce, for a fuller, more voluminous look. "
     "Hydrolysed rice protein helps strengthen and add body, and colour protection is built in, so it also suits fine hair that is coloured.",
     [keys(("Hydrolysed rice protein", "helps strengthen fine hair and add body."),
           ("Instant SmartCare", "Goldwell's care technology for quick, targeted conditioning."),
           ("Panthenol and glycerin", "help keep hair soft and moisturised.")),
      how("After shampooing, work through wet hair, massaging from the roots to the ends.",
          "Rinse thoroughly.",
          "For extra lift, pair with the Dualsenses Ultra Volume Bodifying Shampoo and styling spray.")],
     [("Brand", GW), ("Product Name", "Dualsenses Ultra Volume Bodifying Conditioner"), ("Product Type", "Volumising conditioner"),
      ("Volume", "1000ml / 33.8 fl oz"), ("Gender", "Women"), ("Hair Type", "Fine, flat or limp hair"),
      ("Best For", "Everyday conditioning when you want body and bounce")],
     [("Volume without weight", "light enough to leave fine hair full and airy rather than flat."),
      ("Easy detangling", "helps the comb glide through, cutting down on breakage-prone tugging."),
      ("Colour-friendly", "built-in colour protection helps tinted fine hair stay vibrant."),
      ("Big-bottle value", "a litre that keeps a volume routine going for months.")],
     [("Will it make my roots greasy?", "It is a lightweight conditioner made for fine hair, so it is designed to condition without weighing hair down; rinse it out thoroughly for the best lift."),
      ("Is it suitable for coloured hair?", "Yes. It includes colour protection to help prevent fading, so it works well on fine hair that is coloured."),
      ("Which products pair with it?", "Goldwell suggests using it with the Dualsenses Ultra Volume range, such as the Bodifying Shampoo and Bodifying Spray.")],
     "done",
     "EAN 4021609061526 = Galaxus AT (GTIN, Ultra Volume conditioner 1000ml). Lyko 1000ml (rice protein, colour protection, fine/limp hair, how to use). "
     "Lookfantastic UK (Ultra Volume conditioner, detangles, adds body, rice protein, INCI, fine/flat hair). Supplier gender Women kept – brand markets it for all fine hair.")

# ---------------------------------------------------------------- 3 Grow Gorgeous Hair Growth Serum Original 60ml
item(H, "5060102606970", "Grow Gorgeous Hair Growth Serum Original 60ml", GG_, "Unisex", "28.49", 5,
     "Hair Serum", "60", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Liquid"]},
     [GG_, "Unisex", "Haircare", "Hair Serum", "Scalp Serum", "Thicker-Looking Hair", "Leave-In", "Vegan"],
     ("Grow Gorgeous Hair Growth Serum Original 60ml – Scalp Serum",
      "Shop Grow Gorgeous Hair Growth Serum Original 60ml, a leave-in scalp serum with peptides and red clover for hair that looks thicker and fuller."),
     "A lightweight, leave-in scalp serum with peptides, red clover and hyaluronic acid for hair that looks thicker and fuller.",
     "Grow Gorgeous Hair Growth Serum Original 60ml is a unisex, concentrated scalp and hair serum for anyone who wants thicker, fuller-looking hair. "
     "Massaged into the scalp and hairline, it is left in to work, with any excess smoothed through the lengths. "
     "The formula pairs acetyl tetrapeptide-3 and red clover flower extract with hyaluronic acid and a sprout complex of pea, Chinese skullcap, soy and wheat. "
     "In some markets the same formula is sold as Hair Density Serum Original.",
     [keys(("Acetyl tetrapeptide-3 and red clover flower extract", "the serum's main active complex for fuller-looking hair."),
           ("Hyaluronic acid", "helps keep the scalp moisturised."),
           ("Pea sprout extract", "part of the brand's root-focused sprout complex."),
           ("Chinese skullcap, soy and wheat sprouts", "a botanical complex supporting healthy-looking hair.")),
      how("Apply to towel-dried or dry hair.",
          "Part hair into four sections and use about 20 drops in total on the scalp, massaging each section in.",
          "Smooth any excess through the lengths. Do not rinse.",
          "Keep away from eyes, eyebrows and eyelashes; stop use if irritation occurs.")],
     [("Brand", GG_), ("Product Name", "Hair Growth Serum Original"), ("Product Type", "Leave-in scalp and hair serum"),
      ("Volume", "60ml / 2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially fine or thinning-looking hair"),
      ("Best For", "A daily scalp-care routine for fuller-looking hair")],
     [("Targets the scalp", "a dropper serum massaged straight onto the roots, where thickness starts."),
      ("Light, leave-in texture", "no rinsing and no heavy residue, so it fits easily around styling."),
      ("Peptide-powered", "acetyl tetrapeptide-3 and red clover lead the formula."),
      ("Vegan and cruelty-free", "free from parabens, silicones and sulphates.")],
     [("How many drops should I use?", "Around 20 drops in total, divided across four sections of the scalp and massaged in."),
      ("Do I wash it out?", "No. It is a leave-in serum – apply to towel-dried or dry hair and style as usual."),
      ("Is it the same as Hair Density Serum Original?", "Yes. Grow Gorgeous sells the same formula as Hair Density Serum in some markets.")],
     "done",
     "No web EAN match for 5060102606970 (5060102 = Grow Gorgeous UK prefix). Lookfantastic UK (Hair Growth Serum 60ml: actives, 20 drops/4 sections, leave-in, same formula as Density Serum, vegan, free from parabens/silicones/sulphates, INCI) "
     "+ Dermstore (Original 60ml: pea sprout, skullcap/soy/wheat, 20 drops, leave-in, avoid eyes/lashes, INCI). Growth/results-time claims deliberately not repeated; caffeine (Dermstore INCI only) left out.")

# ---------------------------------------------------------------- 4 Absolut Repair Molecular Bi-Phase Oil 90ml
item(H, "3474637292447", "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Bi-Phase Oil 90ml", LO, "Unisex", "35.49", 5,
     "Hair Oil", "90", "ml", "hair-treatment", GPC["hair-care"], {"suitable-for-hair-type": ["Damaged"]},
     [LO, LP, "Unisex", "Haircare", "Hair Oil", "Absolut Repair Molecular", "Damaged Hair", "Anti-Frizz", "Shine"],
     ("L'Oréal Professionnel Absolut Repair Molecular Bi-Phase Oil 90ml",
      "Shop L'Oréal Professionnel Absolut Repair Molecular Bi-Phase Oil 90ml, a shake-to-mix water-oil hybrid that smooths, shines and tames damaged hair."),
     "A shake-to-activate water-oil hybrid that leaves damaged hair smoother, glossier and stronger-looking, with amino acids for care.",
     "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Bi-Phase Oil 90ml is a unisex leave-in hair oil for damaged hair, part of the Absolut Repair Molecular range. "
     "Its two phases – a watery layer and an oil layer – are shaken together just before use, so the finish is nourishing yet light rather than greasy. "
     "Smoothed over lengths and ends, it revives the look of brittle, split ends, controls flyaways and frizz for up to three days, and leaves a high-shine, healthier-looking result.",
     [keys(("Bi-phase water-oil technology", "combines lightweight hydration and nourishing oil in one shake."),
           ("Amino acids", "glycine, arginine, serine, glutamic acid and tyrosine help strong, glossy-looking hair."),
           ("Peptides", "short amino-acid chains for fuller-looking strands.")),
      how("Shake the bottle well to mix the two phases.",
          "Pump 1–2 times into your palms and apply to towel-dried or dry hair.",
          "Spread over the lengths and ends, avoiding the roots, then style as usual.")],
     [("Brand", LP), ("Product Name", "Serie Expert Absolut Repair Molecular Bi-Phase Oil"), ("Product Type", "Leave-in bi-phase hair oil"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Damaged, brittle hair with split ends"),
      ("Best For", "Daily finishing, frizz control and shine")],
     [("Up to three days of frizz control", "flyaways stay tamed between washes."),
      ("Glossy, never greasy", "the water phase keeps the oil light, so hair moves freely."),
      ("Revives tired ends", "brittle, split ends look smoother and healthier."),
      ("A full-size bottle", "90ml for regular daily use as the finishing step of your repair routine.")],
     [("Why do I need to shake it?", "It is a bi-phase formula: shaking mixes the water and oil layers so you get both benefits in every pump."),
      ("Can I use it on dry hair?", "Yes. Apply 1–2 pumps to towel-dried or dry hair, focusing on lengths and ends and avoiding the roots."),
      ("Does it work with other Absolut Repair Molecular products?", "Yes. It is designed to finish the Absolut Repair Molecular routine, after the shampoo, rinse-off serum or mask.")],
     "done",
     "No web EAN match for 3474637292447 (LP prefix; 90ml size + range = Lookfantastic UK + Galaxus DE). Lookfantastic UK (bi-phase, 5 amino acids, peptides, split ends, 3 days flyaway control, how to use, INCI) "
     "+ Galaxus DE (two-phase, shake, 3 days frizz control, damaged hair). Heat-protection 230°C and '100 hours shine' (Galaxus only) left out.")

# ---------------------------------------------------------------- 5 Vitamino Color Spectrum Deep Conditioner 750ml
item(H, "3474637268985", "L'Oréal Professionnel Vitamino Color Spectrum Deep Conditioner 750ml", LO, "Unisex", "31.99", 5,
     "Conditioner", "750", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Colored"], "conditioner-effect": ["Color protection", "Shine"]},
     [LO, LP, "Unisex", "Haircare", "Conditioner", "Vitamino Color Spectrum", "Coloured Hair", "Glass Shine", "Salon Size"],
     ("L'Oréal Professionnel Vitamino Color Spectrum Deep Conditioner 750ml",
      "Shop L'Oréal Professionnel Vitamino Color Spectrum Deep Conditioner 750ml, with ferulic and citric acid to lock in colour and glass-like shine."),
     "A salon-size deep conditioner that locks in colour and polishes coloured hair to a glass-like shine with ferulic and citric acid.",
     "L'Oréal Professionnel Vitamino Color Spectrum Deep Conditioner 750ml is a unisex conditioner for all coloured hair, from the brand's relaunched Vitamino Color Spectrum range. "
     "It is designed to lock pigments into the fibre from day one, keeping colour rich and true while leaving hair stronger, smoother and more disciplined. "
     "Ferulic acid and 2.5% citric acid do the colour-locking work, and the finish is a high, glass-like shine that brings out every tone.",
     [keys(("Ferulic acid", "helps lock dyes into the hair fibre."),
           ("Citric acid (2.5%)", "works with ferulic acid to keep colour vibrant."),
           ("Shea butter and glycerin", "conditioning ingredients for softness.")),
      how("After the Vitamino Color Spectrum Shampoo, divide wet hair into four sections.",
          "Apply from mid-lengths to ends and massage in for 1–2 minutes.",
          "Rinse thoroughly; finish with a Vitamino Color Spectrum leave-in if you like.")],
     [("Brand", LP), ("Product Name", "Vitamino Color Spectrum Deep Conditioner"), ("Product Type", "Colour-locking deep conditioner"),
      ("Volume", "750ml / 25.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All coloured hair"),
      ("Best For", "Keeping fresh colour vibrant between salon visits")],
     [("Colour that stays true", "helps hold on to day-one vibrancy, so tones fade more slowly."),
      ("Glass-like shine", "hair reflects light for a polished, salon finish."),
      ("Stronger, smoother lengths", "leaves coloured hair softer, more manageable and disciplined."),
      ("Salon size", "750ml keeps a full colour-care routine going for months.")],
     [("Is this the new version of Vitamino Color?", "Yes. Vitamino Color Spectrum is the relaunched Vitamino Color range, built around ferulic acid and citric acid."),
      ("How long should I leave it on?", "Massage it into sectioned, damp lengths for 1–2 minutes, then rinse."),
      ("Does it work on blonde or highlighted hair?", "It is made for all coloured hair; for brassy or yellow tones L'Oréal Professionnel also suggests a toning shampoo once a week.")],
     "needs-review",
     "NEEDS REVIEW: supplier name says 'Vitamino Color Conditioner 750ml' but EAN 3474637268985 = hairshop.lu 'Vitamino Color Spectrum Deep Conditioner 750ml' – listed as the Spectrum version; check the stock is the Spectrum (not older resveratrol) bottle. "
     "Facts: hairshop.lu (EAN, 750ml, ferulic acid + 2.5% citric acid, INCI incl. shea butter/glycerin, how to use) + lorealprofessionnel.com Spectrum Deep Conditioner page (same actives, all coloured hair, 4 sections, 1–2 min). "
     "Galaxus CH Spectrum 750ml confirms size. 200ml Spectrum Deep Conditioner already in store (other size, not a duplicate).")

# ---------------------------------------------------------------- 6 Hair Touch Up Black 75ml
item(H, "3474630698000", "L'Oréal Professionnel Hair Touch Up Root Concealer Spray 75ml – Black", LO, "Unisex", "17.49", 1,
     "Hair Colourant", "75", "ml", "hair-color", GPC["hair-care"], {"product-form": ["Spray"], "color-pattern": ["Black"]},
     [LO, LP, "Unisex", "Haircare", "Root Concealer", "Hair Touch Up", "Grey Coverage", "Temporary Colour", "Black"],
     ("L'Oréal Professionnel Hair Touch Up Root Concealer Spray 75ml – Black",
      "Shop L'Oréal Professionnel Hair Touch Up Root Concealer Spray 75ml in Black, a temporary spray that hides grey roots and washes out in one shampoo."),
     "A quick-dry, no-transfer root spray with make-up pigments that hides greys between colour appointments – in Black.",
     "L'Oréal Professionnel Hair Touch Up Root Concealer Spray 75ml in Black is a unisex, temporary touch-up for grey roots and stray greys on dark hair. "
     "Its make-up pigments blend into natural or coloured hair, and a fine nozzle puts the colour exactly where it is needed. "
     "It dries straight away with no wet finish and no transfer, then rinses out with a single shampoo – a stop-gap until your next colour, not a dye.",
     [("What's Inside", kd([("Make-up pigments", "temporary colour that sits on the hair and blends with natural or coloured hair."),
                            ("Quick-dry spray formula", "dries instantly with no wet feel and no transfer.")])),
      how("Shake well before use.",
          "Use on dry, styled hair.",
          "Spray onto visible grey roots or strands, then blend through with your fingers.",
          "Washes out with one shampoo.")],
     [("Brand", LP), ("Product Name", "Hair Touch Up Root Concealer Spray"), ("Product Type", "Temporary root concealer spray"),
      ("Shade", "Black"), ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types"),
      ("Best For", "Covering grey regrowth between colour appointments")],
     [("Instant grey coverage", "roots disappear in seconds, right before you head out."),
      ("No transfer, no wet finish", "dries quickly so it won't rub off onto hands or collars."),
      ("Precise nozzle", "targets just the parting and hairline for a mess-free touch-up."),
      ("Zero commitment", "washes out in one shampoo, so there is no long-term colour change.")],
     [("Is it permanent?", "No. It is a temporary concealer with make-up pigments and washes out with one shampoo."),
      ("Should I apply it to wet or dry hair?", "Use it on dry, styled hair, then blend the colour in with your fingers."),
      ("Which hair colour suits the Black shade?", "Black is for black and very dark hair; the range also comes in Brown, Light Brown and Dark Blonde.")],
     "done",
     "No web EAN match for 3474630698000 (LP prefix 3474630; L'Oréal Paris Magic Retouch Black has a different EAN 3600523192687, so this is the L'Oréal Professionnel Hair Touch Up). "
     "Sally Beauty UK (Hair Touch Up Black 75ml: make-up pigments, no transfer/no wet finish, washes out in one shampoo, 4 shades, shake/dry hair/blend) + Lookfantastic UK (Black 75ml: make-up pigments, instant dry no transfer, fine nozzle, rinses out with shampoo, same directions). "
     "No allergy/skin-test advice found for this temporary spray.")

# ---------------------------------------------------------------- 7 Absolut Repair Molecular Bi-Phase Oil 30ml
item(H, "3474637292423", "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Bi-Phase Oil 30ml", LO, "Unisex", "22.99", 5,
     "Hair Oil", "30", "ml", "hair-treatment", GPC["hair-care"], {"suitable-for-hair-type": ["Damaged"]},
     [LO, LP, "Unisex", "Haircare", "Hair Oil", "Absolut Repair Molecular", "Damaged Hair", "Travel Size", "Split Ends"],
     ("L'Oréal Professionnel Absolut Repair Molecular Bi-Phase Oil 30ml",
      "Shop L'Oréal Professionnel Absolut Repair Molecular Bi-Phase Oil 30ml, a pocket-size two-phase oil that smooths split ends and frizz in damaged hair."),
     "The handbag-size version of a two-phase repair oil – water and oil shaken together to smooth split ends and flyaways on the go.",
     "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Bi-Phase Oil 30ml is a unisex leave-in oil for damaged hair, in a compact size that is easy to carry or to try the formula. "
     "A quick shake combines the hydrating water phase with the nourishing oil phase; worked through the ends, it softens the look of breakage and split ends. "
     "Strands come out smoother, shinier and stronger-looking, with flyaways kept in check for up to three days.",
     [keys(("Two-phase formula", "a water layer and an oil layer that mix when shaken for light, nourishing care."),
           ("Five amino acids", "including arginine and serine, for glossy, strong-looking strands."),
           ("Sunflower seed oil", "part of the oil phase that adds softness.")),
      how("Shake well until the two layers combine.",
          "Use 1–2 pumps on towel-dried or dry hair.",
          "Work through the mid-lengths and ends only – keep it away from the roots – then style.")],
     [("Brand", LP), ("Product Name", "Serie Expert Absolut Repair Molecular Bi-Phase Oil"), ("Product Type", "Leave-in bi-phase hair oil"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Damaged hair, brittle or split ends"),
      ("Best For", "Travel, gym bags and touch-ups through the day")],
     [("Pocket-size repair", "30ml slips into a handbag or wash bag for smoothing on the move."),
      ("A low-commitment try", "test the Molecular oil before committing to the 90ml bottle."),
      ("Flyaways under control", "helps keep frizz down for up to three days."),
      ("Light, shiny finish", "the water phase stops the oil feeling heavy.")],
     [("How long will 30ml last?", "With 1–2 pumps per use on the lengths and ends, a little goes a long way, making it ideal for travel or as a trial size."),
      ("Can I reapply it during the day?", "Yes – a pump on dry ends is a quick way to smooth frizz and flyaways between washes."),
      ("Is it the same formula as the 90ml?", "Yes. It is the same Absolut Repair Molecular Bi-Phase Oil in a smaller bottle.")],
     "done",
     "No web EAN match for 3474637292423 (LP prefix, sibling of 90ml 3474637292447). 30ml size = Lookfantastic UK size selector (30ml £22.50 / 90ml) + supplier name. "
     "Formula facts = Lookfantastic UK (bi-phase, amino acids, INCI incl. sunflower seed oil, 3 days flyaway control, how to use) + Galaxus DE (two-phase shake oil, 3-day frizz control, damaged hair).")

# ---------------------------------------------------------------- 8 Vitamino Color Shampoo 300ml
item(H, "3474636975518", "L'Oréal Professionnel Serie Expert Vitamino Color Shampoo 300ml", LO, "Unisex", "20.49", 5,
     "Shampoo", "300", "ml", "shampoo", GPC["shampoo"],
     {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [LO, LP, "Unisex", "Haircare", "Shampoo", "Vitamino Color", "Coloured Hair", "Resveratrol", "Colour Protection"],
     ("L'Oréal Professionnel Serie Expert Vitamino Color Shampoo 300ml",
      "Shop L'Oréal Professionnel Serie Expert Vitamino Color Shampoo 300ml with resveratrol, a gentle shampoo that helps coloured hair stay vibrant."),
     "A gentle colour-care shampoo with antioxidant resveratrol and niacinamide that keeps coloured hair bright and shiny.",
     "L'Oréal Professionnel Serie Expert Vitamino Color Shampoo 300ml is a unisex shampoo for colour-treated hair, from the resveratrol edition of the Vitamino Color range. "
     "It cleans gently while helping to protect and nourish tinted hair, so shades look brighter and fade less between appointments. "
     "Antioxidant resveratrol helps fight colour oxidation, and with the matching conditioner the brand reports colour lasting up to 8 weeks and up to six times more shine.",
     [keys(("Resveratrol", "an antioxidant that helps prevent colour oxidation and fading."),
           ("Niacinamide", "a care ingredient included in the formula."),
           ("Guar hydroxypropyltrimonium chloride", "a conditioning agent that leaves hair easier to manage.")),
      how("Apply evenly to wet hair and massage from roots to ends.",
          "Lather, then rinse thoroughly.",
          "Follow with the Vitamino Color Conditioner for the full colour-care effect.")],
     [("Brand", LP), ("Product Name", "Serie Expert Vitamino Color Shampoo"), ("Product Type", "Colour-protecting shampoo"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Colour-treated hair"),
      ("Best For", "Everyday cleansing of coloured hair")],
     [("Helps colour last", "up to 8 weeks of colour hold when used with the matching conditioner (brand instrumental test)."),
      ("Brighter, shinier shades", "tinted hair looks more radiant after every wash."),
      ("Gentle cleanse", "cleans without being harsh on colour-treated lengths."),
      ("Antioxidant care", "resveratrol works to slow the oxidation that dulls colour.")],
     [("Is it sulphate-free?", "No. It contains sodium laureth sulfate, balanced with conditioning ingredients for coloured hair."),
      ("Is this the resveratrol or the Spectrum version?", "This is the Serie Expert Vitamino Color Shampoo with resveratrol, the edition before the Vitamino Color Spectrum relaunch."),
      ("Can I use it every day?", "Yes, it is a gentle shampoo for regular use on colour-treated hair; pair it with the Vitamino Color Conditioner.")],
     "done",
     "No web EAN match for 3474636975518 (LP prefix; Spectrum shampoo 300ml in store has 3474637268527, so this EAN is the older resveratrol edition). "
     "Sally Beauty UK (300ml, resveratrol, niacinamide, guar, 8 weeks / 6x shine with conditioner, how to use, INCI incl. SLES) + Caretobeauty (300ml 2021 edition, resveratrol antioxidant, coloured hair, up to 8 weeks with conditioner, how to use). "
     "Spectrum Shampoo 300ml already in store is a different formula, not a duplicate.")

# ---------------------------------------------------------------- 9 Curl Expression Rich Mask 250ml
item(H, "3474637069223", "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Rich Mask 250ml", LO, "Unisex", "24.49", 5,
     "Hair Mask", "250", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [LO, LP, "Unisex", "Haircare", "Hair Mask", "Curl Expression", "Curly Hair", "Coily Hair", "Hydrating"],
     ("L'Oréal Professionnel Curl Expression Rich Mask 250ml – Curls & Coils",
      "Shop L'Oréal Professionnel Curl Expression Intensive Moisturiser Rich Mask 250ml, a buttery mask with 3% glycerin for very dry curls and coils."),
     "A rich, buttery mask that drenches thirsty curls and coils in moisture with 3% glycerin, Urea H and hibiscus seed.",
     "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Rich Mask 250ml is a unisex treatment for curly and coily hair that needs serious moisture. "
     "Its soft, buttery texture melts over the hair to hydrate intensely, pre-detangle and tame frizz, leaving curls defined, shiny and luxuriously soft. "
     "It is the richer of the two Curl Expression masks, with 3% glycerin, and carries a floral scent of jasmine, orchid and freesia over cedarwood.",
     [keys(("Glycerin (3%)", "a plant-based humectant that holds water for long-lasting hydration."),
           ("Urea H", "helps retain hydration and reinforce the hair's hydrolipid barrier."),
           ("Hibiscus seed extract", "a natural source of amino acids and vitamins.")),
      how("After shampooing, apply to towel-dried hair.",
          "Leave on for 10 minutes.",
          "Rinse thoroughly.")],
     [("Brand", LP), ("Product Name", "Serie Expert Curl Expression Intensive Moisturiser Rich Mask"), ("Product Type", "Rich hydrating hair mask"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Curly and coily hair, especially very dry curls"),
      ("Scent", "Jasmine, orchid and freesia with cedarwood"), ("Best For", "A weekly deep-moisture treatment")],
     [("Deep moisture for dry curls", "the richest Curl Expression mask, made for the thirstiest textures."),
      ("Pre-detangles", "makes combing and finger-detangling easier after rinsing."),
      ("Frizz tamed, shine boosted", "curls look smoother, more even and glossy."),
      ("Ten-minute ritual", "a short leave-on time that fits easily into wash day.")],
     [("What is the difference between the Rich Mask and the regular Curl Expression mask?", "The Rich Mask has a thicker, buttery texture and 3% glycerin, while the regular Intensive Moisturiser Mask has 2.5% – so the Rich version suits very dry or coarse curls and coils."),
      ("How long do I leave it on?", "Apply to towel-dried hair after shampooing, leave for 10 minutes, then rinse thoroughly."),
      ("Can I use it on wavy hair?", "It is designed for curly and coily hair; fine waves may find a rich mask heavy and could prefer the lighter Curl Expression mask.")],
     "done",
     "EAN 3474637069223 = MyHairAndBeauty UK (Rich Mask; 3% glycerin, Urea H, hibiscus seed, 10 min, INCI) + Image Beauty (item no., Rich Mask, same actives, scent, 10 min). "
     "lorealprofessionnel.co.uk Rich Mask (3% glycerin, scent) and regular mask page (2.5% glycerin) used for the comparison FAQ. "
     "Store product 'Curl Expression Hair Mask for Curls & Coils 250ml' (no barcode, 2.5% glycerin) is the regular mask – not a duplicate. Alt stockfile barcode 3474637069247 not verified online.")

# ---------------------------------------------------------------- 10 Curl Expression Rich Mask 500ml
item(H, "3474637069100", "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Rich Mask 500ml", LO, "Unisex", "29.99", 5,
     "Hair Mask", "500", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [LO, LP, "Unisex", "Haircare", "Hair Mask", "Curl Expression", "Coily Hair", "Salon Size", "Moisture Mask"],
     ("L'Oréal Professionnel Curl Expression Rich Mask 500ml – Salon Size",
      "Shop L'Oréal Professionnel Curl Expression Intensive Moisturiser Rich Mask 500ml, a salon-size buttery mask for curls and coils. Free UK delivery over £40."),
     "A generous salon-size tub of buttery moisture for curls and coils, with glycerin, Urea H and hibiscus seed extract.",
     "L'Oréal Professionnel Serie Expert Curl Expression Intensive Moisturiser Rich Mask 500ml is a unisex, salon-size moisture mask for curly and coily hair that is dry, frizzy or stressed. "
     "The rich cream wraps each curl in hydration, helps loosen knots before you detangle and leaves a soft, glossy, frizz-controlled finish. "
     "Plant-based glycerin works with Urea H and hibiscus seed extract, wrapped in a floral jasmine, orchid and freesia scent with a cedarwood base – the larger 500ml size suits regular or long-hair use.",
     [keys(("Plant-based glycerin", "a humectant that draws in and holds moisture."),
           ("Urea H (hydroxyethyl urea)", "helps keep hydration locked into the fibre."),
           ("Hibiscus seed extract", "brings amino acids and vitamins to nourish curls.")),
      how("Shampoo first, then gently squeeze out excess water with a towel.",
          "Work the mask through the hair and leave for 10 minutes.",
          "Rinse out thoroughly before styling.")],
     [("Brand", LP), ("Product Name", "Serie Expert Curl Expression Intensive Moisturiser Rich Mask"), ("Product Type", "Rich hydrating hair mask"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Curly and coily hair; dry, frizzy or stressed curls"),
      ("Scent", "Floral jasmine, orchid and freesia over cedarwood"), ("Best For", "Regular masking for long or very thick curls")],
     [("Twice the size", "500ml for long, thick hair or anyone who masks every wash day."),
      ("Softer, easier curls", "helps pre-detangle so styling takes less time and less tugging."),
      ("Gloss and frizz control", "curls look polished and even rather than puffy."),
      ("A salon-fresh scent", "jasmine, orchid and freesia over cedarwood make the ten-minute wait a pleasure.")],
     [("How often should I use it?", "It is designed as a weekly intensive treatment – apply after shampoo to towel-dried hair, leave 10 minutes and rinse."),
      ("Is the 500ml the same formula as the 250ml?", "Yes. It is the same Curl Expression Intensive Moisturiser Rich Mask in a larger salon size."),
      ("Can I use it on coloured curls?", "Yes. It is suitable for coloured or stressed curly and coily hair.")],
     "done",
     "No web EAN match for 3474637069100 (LP prefix; supplier name + size identify the Rich Mask 500ml). Justmylook UK (Rich Mask 500ml: weekly mask, glycerin, Urea H, hibiscus, scent, 10 min) "
     "+ Galaxus CH (Intensive Moisturizer Rich Mask 500ml: rich buttery mask, curly/frizzy, coloured or stressed hair) + Sally Beauty UK (Rich Mask for Curls & Coils 500ml). Silicone-free claim (Justmylook) left out – INCI lists amodimethicone. Wording written separately from the 250ml.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
