import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
LO, LP, HC = "L'Oréal", "L'Oréal Professionnel", "Haircare"

def item(bc, title, gender, price, qty, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name=HC, bc=bc, title=title, vendor=LO, type=HC, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))

# ---------------------------------------------------------------- 1 Metal Detox Mask 500ml
item("0000030163478", "L'Oréal Professionnel Serie Expert Metal Detox Mask 500ml", "Unisex", "32.99", 1,
     "Hair Mask", "500", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"], "suitable-for-hair-type": ["Colored", "Damaged"]},
     [LO, "Unisex", HC, "Hair Mask", "Metal Detox", "Serie Expert", "Colour-Treated Hair", "Anti-Breakage", "Salon Size"],
     ("L'Oréal Professionnel Metal Detox Mask 500ml – Colour-Treated Hair",
      "Shop L'Oréal Professionnel Serie Expert Metal Detox Mask 500ml, an anti-metal mask with Glicoamine for coloured hair. Free UK delivery over £40."),
     "A creamy anti-metal mask that helps protect coloured and lightened hair from the metal particles in tap water.",
     "L'Oréal Professionnel Serie Expert Metal Detox Mask 500ml is a unisex professional hair mask made to follow colour, balayage and lightening services. "
     "Tap water can carry metal particles such as copper that build up inside the hair fibre, dulling colour results and making hair more prone to breakage. "
     "This mask is formulated with Glicoamine, L'Oréal Professionnel's patented anti-metal technology, which is small enough to penetrate the fibre and neutralise those metals, while the creamy conditioning formula softens the lengths and adds shine. "
     "Used as part of the Metal Detox routine, L'Oréal reports up to 87% less breakage in instrumental testing. The 500ml salon size is ideal for regular use at home.",
     [keys(("Glicoamine", "a patented molecule that penetrates the hair fibre to trap and neutralise metal particles from water."),
           ("Conditioning agents", "help soften, smooth and detangle hair after colouring or lightening.")),
      how("Shampoo with Metal Detox Anti-Metal Cleansing Cream Shampoo.",
          "Apply the mask evenly to clean, towel-dried hair, concentrating on the lengths.",
          "Leave on for 1 minute.",
          "Rinse thoroughly. Use daily or weekly, as your hair needs.")],
     [("Brand", LP), ("Product Name", "Serie Expert Metal Detox Mask"), ("Product Type", "Anti-metal hair mask (rinse-off)"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Colour-treated, lightened or balayage hair; also suitable for virgin hair"),
      ("Key Technology", "Glicoamine anti-metal technology"), ("Best For", "Protecting colour and reducing breakage between salon visits")],
     [("Protects your colour investment", "helps keep colour, balayage and highlights truer to tone by tackling the metals in tap water."),
      ("Stronger-feeling lengths", "part of a routine shown to give up to 87% less breakage in L'Oréal's instrumental tests."),
      ("One-minute treatment", "a quick rinse-off mask that fits easily into a normal wash routine."),
      ("Salon-size value", "the 500ml jar lasts for many washes.")],
     [("Why does metal in water matter for coloured hair?", "Metal particles such as copper from tap water can build up in the hair fibre and react during colouring and lightening, which can affect the final shade and make hair more fragile. Metal Detox is designed to neutralise them."),
      ("How long do I leave the mask on?", "Just one minute on clean, towel-dried hair, then rinse thoroughly."),
      ("Do I need the rest of the Metal Detox range?", "The mask can be used on its own, but L'Oréal recommends it after Metal Detox Shampoo for best results, with Metal Detox Oil as an optional finishing step.")],
     "needs-review",
     "NEEDS REVIEW: supplier barcode 0000030163478 is not a retail EAN – 30163478 is L'Oréal's SKU (Budget Hair & Beauty AU lists SKU 30163478 = Metal Detox Mask 500ml); please check the EAN on the pack. "
     "500ml = Sally Beauty UK + Budget HB + Oz Hair & Beauty + Apotea. Glicoamine = Sephora + Budget HB; copper in water / after colour, balayage, lightening = Sally UK + Budget HB + Sephora. "
     "87% less breakage (instrumental, with routine) = Sally UK + Budget HB + Sephora. 1 minute, then rinse; after Metal Detox shampoo = Sally UK + Sephora + Budget HB; daily or weekly = Sephora + Budget HB; Metal Detox Oil follow-up = Sephora + Budget HB. "
     "Colour-treated and virgin hair = Sephora. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Silver Shampoo 300ml
item("3474636974115", "L'Oréal Professionnel Serie Expert Silver Shampoo 300ml", "Women", "20.49", 5,
     "Shampoo", "300", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [LO, "Women", HC, "Shampoo", "Purple Shampoo", "Silver", "Serie Expert", "Grey Hair", "Anti-Yellow"],
     ("L'Oréal Professionnel Serie Expert Silver Shampoo 300ml – Grey Hair",
      "Shop L'Oréal Professionnel Silver Shampoo 300ml, a purple shampoo with magnesium that tones grey, white and light blonde hair. Free UK delivery over £40."),
     "A deep purple shampoo that neutralises yellow tones in grey, white and light blonde hair while adding softness and shine.",
     "L'Oréal Professionnel Serie Expert Silver Shampoo 300ml is a colour-correcting purple shampoo for women with grey, white or very light blonde hair, natural or colour-treated. "
     "Over time, these lighter shades can pick up unwanted yellow or brassy tones; this shampoo uses a violet anti-yellowing dye to counteract them, leaving a cooler, brighter silver or ice-blonde result. "
     "Its neutralising system is enriched with magnesium, which L'Oréal says helps strengthen the hair fibre, and the Gloss Protect System with amino acids helps nourish and protect the hair for a soft, glossy finish.",
     [keys(("Violet anti-yellowing dye", "counteracts yellow and brassy tones in light hair."),
           ("Magnesium", "part of the neutralising system, helps strengthen the hair fibre."),
           ("Amino acids (Gloss Protect System)", "help protect the hair and boost shine.")),
      how("Apply evenly to wet hair and massage into a lather.",
          "Leave on for up to 5 minutes – a shorter time gives a softer toning effect.",
          "Rinse thoroughly. Use once or twice a week, depending on how much neutralisation you want.",
          "Follow with a Serie Expert Silver conditioner or mask.")],
     [("Brand", LP), ("Product Name", "Serie Expert Silver Shampoo"), ("Product Type", "Purple (anti-yellow) shampoo"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Women"), ("Hair Type", "Grey, white or light blonde hair, natural or colour-treated"),
      ("Key Ingredients", "Violet anti-yellowing dye, magnesium, amino acids"), ("Best For", "Weekly toning of grey, white and icy blonde hair")],
     [("Cooler, brighter silver", "neutralises the yellow cast that can make grey and white hair look dull."),
      ("Strength and shine", "magnesium and amino acids care for the fibre while you tone."),
      ("You control the result", "adjust the leave-on time to suit how much toning your hair needs."),
      ("Salon brand at home", "the same professional range many colourists use in the salon.")],
     [("Will it turn my hair purple?", "It contains a strong violet dye, so on very light or porous hair it can leave a slight lilac tint if left on too long. Start with a shorter leave-on time and rinse thoroughly."),
      ("How often should I use it?", "Once or twice a week is usually enough; on other days use a gentle shampoo for your hair type."),
      ("Can I use it on blonde highlights?", "Yes. It is designed for grey and white hair but also works on light blonde hair that has turned brassy. Do an allergy alert test before use, as L'Oréal advises, and rinse eyes immediately if contact occurs.")],
     "done",
     "EAN 3474636974115 = Galaxus CH (Serie Expert Silver Shampoo 300ml). 300ml = Galaxus + Lookfantastic + Sephora UK + Apotea. Magnesium + anti-yellowing agents + Gloss Protect amino acids = lorealprofessionnel.com + US brand site; "
     "Acid Violet 43 + magnesium acetate in INCI = US brand site; Galaxus describes amino acids + colour pigments. Grey/white/light blonde = brand site + Galaxus + LF title. Leave 5 min, 1–2x a week = US brand site; 'lather, rinse' = brand site + Galaxus. "
     "Allergy alert test + eye warning = lorealprofessionnel.com. Supplier name 'Silver Magnesium Shampoo'; retail name is Silver Shampoo (LF US lists it as 'Magnesium Silver Shampoo'). Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Absolut Repair Golden Mask 500ml
item("3474636975174", "L'Oréal Professionnel Serie Expert Absolut Repair Golden Mask 500ml", "Unisex", "30.49", 5,
     "Hair Mask", "500", "hair-mask", GPC["hair-care"], {"product-form": ["Gel"], "suitable-for-hair-type": ["Damaged", "Fine"]},
     [LO, "Unisex", HC, "Hair Mask", "Absolut Repair", "Serie Expert", "Gold Quinoa", "Damaged Hair", "Lightweight", "Salon Size"],
     ("L'Oréal Professionnel Absolut Repair Golden Mask 500ml – Damaged Hair",
      "Shop L'Oréal Professionnel Absolut Repair Golden Mask 500ml, a lightweight gold quinoa and protein mask for dry, damaged hair. Free UK delivery over £40."),
     "A lightweight golden gel-cream mask with gold quinoa and protein that resurfaces dry, damaged hair for softness and shine.",
     "L'Oréal Professionnel Serie Expert Absolut Repair Golden Mask 500ml is a unisex resurfacing mask for dry and damaged hair, with a lighter golden gel-cream texture that nourishes without weighing hair down – a good choice for finer damaged hair. "
     "It is infused with gold quinoa and protein to help repair the surface of the hair fibre, so hair feels softer and smoother and looks glossier. "
     "Used with Absolut Repair shampoo, L'Oréal reports up to 77% less surface damage and up to 7x more shine in instrumental tests. "
     "The salon-size 500ml jar makes it easy to treat hair regularly.",
     [keys(("Gold quinoa (quinoa seed extract)", "helps resurface and repair damaged lengths."),
           ("Hydrolysed wheat protein", "helps reinforce and smooth the hair fibre.")),
      how("Shampoo with Absolut Repair shampoo.",
          "Apply the mask evenly to towel-dried hair, from mid-lengths to ends.",
          "Leave on for 3 to 5 minutes.",
          "Rinse thoroughly.")],
     [("Brand", LP), ("Product Name", "Serie Expert Absolut Repair Golden Mask (Gold Quinoa + Protein)"), ("Product Type", "Resurfacing hair mask (rinse-off), lightweight golden texture"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry and damaged hair; light enough for fine hair"),
      ("Key Ingredients", "Gold quinoa, hydrolysed wheat protein"), ("Best For", "Regular repair treatments for dry, damaged or coloured hair")],
     [("Repair without heaviness", "the lightweight golden texture nourishes damaged hair but leaves it light and full of movement."),
      ("Visible shine", "up to 7x more shine in L'Oréal's tests when used with the shampoo."),
      ("Quick treatment", "just 3 to 5 minutes after shampooing."),
      ("Generous salon size", "500ml for frequent use or shared households.")],
     [("What is the difference between the Golden Mask and the original Absolut Repair mask?", "Both contain gold quinoa and protein. The Golden Mask has a lighter gel-cream texture designed for damaged hair that is easily weighed down, while the richer original mask suits thicker, very dry hair."),
      ("How often should I use it?", "Use it in place of conditioner after shampooing as often as your hair needs – many people use it once or twice a week."),
      ("Is it suitable for coloured or bleached hair?", "Yes. It is made for dry and damaged hair, which includes hair damaged by colouring, lightening and heat styling.")],
     "done",
     "EAN 3474636975174 = Galaxus CH (Serie Expert Absolut Repair Gold 500ml mask, for fine/damaged hair); stockfile also lists 3474636975181 = Galaxus CH Absolute Repair Golden Mask 500ml (same product). "
     "500ml = Galaxus + Sally Beauty UK + Lookfantastic. Gold quinoa + protein = brand UK site + Sally UK + Galaxus + LF INCI. Lightweight / not weighing down = brand UK + Sally + LF; golden gel-cream = Galaxus (cream-in-gel). "
     "Dry & damaged hair = brand UK + Sally + LF. 77% less surface damage / 7x shine = brand UK (7x shine also Galaxus). 3–5 min, towel-dried, after Absolut Repair shampoo = Sally UK + LF. "
     "FAQ comparison with original mask is general (range structure). Supplier name 'Golden Protein Hair Mask'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Molecular shared
MOL_NOTE = ("Peptides Bonder + amino acids = US brand site + SalonCentric + Sally UK (5 amino acids glycine, arginine, serine, tyrosine, glutamic acid = Sally INCI + brand UK). "
            "All damaged hair incl. colour-treated, lightened, natural = Sally UK + brand UK + Coserty. Use after Molecular shampoo + rinse-off serum = SalonCentric + Sally + US brand. "
            "Rinse-off = SalonCentric + Sally UK + US brand + Coserty; leave-on time differs by source (1–2 min Sally/Coserty, 3–5 min SalonCentric) – written as 'a few minutes'. "
            "'2 years of damage in one use' claim = US brand + brand UK. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Molecular Mask 250ml
item("3474637217884", "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Mask 250ml", "Unisex", "26.49", 5,
     "Hair Mask", "250", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [LO, "Unisex", HC, "Hair Mask", "Absolut Repair Molecular", "Serie Expert", "Bond Repair", "Damaged Hair", "Peptides"],
     ("L'Oréal Professionnel Absolut Repair Molecular Mask 250ml – Repair",
      "Shop L'Oréal Professionnel Absolut Repair Molecular Mask 250ml, a peptide bonder mask for deep repair of damaged hair. Free UK delivery over £40."),
     "A deep-repair mask with a patented peptides bonder and amino acids that works inside the fibre to strengthen badly damaged hair.",
     "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Mask 250ml is a unisex professional mask for damaged hair of every kind – colour-treated, lightened or natural, fine to thick. "
     "Rather than simply coating the surface, it is designed to penetrate the hair fibre: a patented peptides bonder works with amino acids to help rebuild hair's molecular structure, restoring strength and elasticity. "
     "Its light, creamy texture absorbs quickly without weighing hair down, leaving it smoother, bouncier and easier to manage. "
     "It is the final step of the Absolut Repair Molecular routine, after the shampoo and rinse-off serum.",
     [keys(("Peptides bonder (patented)", "helps repair hair at a molecular level from within the fibre."),
           ("Five amino acids", "glycine, arginine, serine, tyrosine and glutamic acid, building blocks that help restore strength and elasticity.")),
      how("Shampoo with Absolut Repair Molecular shampoo, then use the Molecular rinse-off serum.",
          "Apply a generous amount of mask evenly to towel-dried hair, focusing on mid-lengths and ends.",
          "Leave on for a few minutes.",
          "Rinse thoroughly.")],
     [("Brand", LP), ("Product Name", "Serie Expert Absolut Repair Molecular Mask"), ("Product Type", "Deep-repair hair mask (rinse-off)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All damaged hair – colour-treated, lightened or natural, fine to thick"),
      ("Key Ingredients", "Peptides bonder, five amino acids"), ("Best For", "Restoring strength and elasticity to very damaged hair")],
     [("Repair from within", "the peptides bonder is designed to penetrate the fibre rather than just coat it."),
      ("Stronger, bouncier hair", "helps restore strength and elasticity so hair feels more resilient."),
      ("Light, creamy texture", "absorbs quickly and does not weigh hair down."),
      ("Completes the routine", "the finishing step of the Absolut Repair Molecular shampoo and serum system.")],
     [("Is this the leave-in or the rinse-off Molecular mask?", "This 250ml jar is the rinse-off Molecular Mask. The Absolut Repair Molecular Leave-In Mask is a separate product sold in a smaller pump bottle."),
      ("Do I need the shampoo and serum as well?", "The mask works on its own, but L'Oréal Professionnel designed it to be used after the Molecular shampoo and rinse-off serum for the strongest repair results."),
      ("Is it suitable for bleached hair?", "Yes. It is made for all types of damaged hair, including lightened, bleached and colour-treated hair.")],
     "needs-review",
     "NEEDS REVIEW: supplier calls it 'Molecular Leave-In Mask 250ml', but EAN 3474637217884 = SalonCentric US rinse-off Molecular Mask 8.5oz (EAN in URL/images); Cocoon Center UK lists the same EAN as 250ml 'Leave-In Mask' with no detail. "
     "The leave-in mask is sold in 100ml/50ml (Lookfantastic, brand UK), so 250ml listed as the rinse-off Molecular Mask (Sally Beauty UK sells it in 250/500ml) – please check the pack wording. Stockfile also lists 3474637217891. " + MOL_NOTE)

# ---------------------------------------------------------------- 5 Molecular Mask 500ml
item("3474637217914", "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Mask 500ml", "Unisex", "34.99", 5,
     "Hair Mask", "500", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [LO, "Unisex", HC, "Hair Mask", "Absolut Repair Molecular", "Serie Expert", "Peptide Bonder", "Salon Size", "Damaged Hair"],
     ("L'Oréal Professionnel Absolut Repair Molecular Mask 500ml – Salon",
      "Shop L'Oréal Professionnel Absolut Repair Molecular Mask 500ml, a salon-size peptide bonder mask for damaged hair. Free UK delivery over £40."),
     "The salon-size jar of L'Oréal Professionnel's molecular repair mask – a peptides bonder and amino acids for hair that needs serious rebuilding.",
     "L'Oréal Professionnel Serie Expert Absolut Repair Molecular Mask 500ml is the large professional format of the Molecular deep-repair mask, a unisex treatment for all damaged hair, including colour-treated, bleached and natural hair. "
     "Its patented peptides bonder is small enough to enter the hair fibre, where, with five amino acids, it helps rebuild the internal structure that chemical services, heat and everyday wear break down. "
     "L'Oréal Professionnel claims it visibly fights up to two years of damage in one use, with hair left stronger, more elastic and smoother, yet never heavy. "
     "The 500ml size suits frequent users, long hair or sharing.",
     [keys(("Patented peptides bonder", "penetrates the fibre to help repair damage at a molecular level."),
           ("Amino acids", "glycine, arginine, serine, tyrosine and glutamic acid help restore strength and bounce.")),
      how("After Absolut Repair Molecular shampoo and rinse-off serum, gently squeeze out excess water.",
          "Work the mask through mid-lengths and ends with fingers or a wide-tooth comb.",
          "Leave on for a few minutes.",
          "Rinse thoroughly and style as usual.")],
     [("Brand", LP), ("Product Name", "Serie Expert Absolut Repair Molecular Mask"), ("Product Type", "Deep-repair hair mask (rinse-off), salon size"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All damaged hair, including colour-treated, bleached and natural"),
      ("Key Ingredients", "Peptides bonder, amino acids"), ("Best For", "Frequent deep-repair treatments, long or very damaged hair")],
     [("Serious repair", "designed to fight up to two years of damage in a single use."),
      ("Better value per wash", "the 500ml salon jar lasts much longer than the standard size."),
      ("Elastic, resilient feel", "helps hair bend and bounce back instead of snapping."),
      ("Smooth, never heavy", "a creamy formula that absorbs fast and rinses clean.")],
     [("Why choose the 500ml size?", "It is the same mask as the 250ml, in a larger salon format – ideal if you use it every wash, have long hair, or share it."),
      ("Can it replace my conditioner?", "Yes. Use it after shampooing in place of conditioner; for the full routine, apply the Molecular rinse-off serum first."),
      ("Will it weigh down fine hair?", "It is formulated with a light, creamy texture for fine to thick damaged hair. On very fine hair, focus it on the mid-lengths and ends.")],
     "needs-review",
     "NEEDS REVIEW: EAN 3474637217914 not found on any retailer page – e-trena DE + Coserty list the 500ml rinse-off Molecular Mask as 3474637217907. Supplier calls it 'Molecular Leave-In Mask 500ml', but the leave-in is only sold in 100ml/50ml; "
     "500ml rinse-off Molecular Mask = Sally Beauty UK + e-trena + Coserty. Please check the barcode and pack wording. " + MOL_NOTE)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c43")
