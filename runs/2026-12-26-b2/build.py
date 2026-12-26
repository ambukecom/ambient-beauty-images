import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SK, RX, LQ = "Sunkissed", "Revox", "Lalique"

# ---------------------------------------------------------------- 1 Sunkissed PDRN Rose & Peptide Serum 30ml (needs-review)
item("Skincare", "5055193553746", "Sunkissed Collagen Boosting PDRN Rose & Peptide Serum 30ml", SK, "Unisex", "13.49", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Face Serum", "PDRN", "Peptides", "Firming", "Vegan"],
     ("Sunkissed PDRN Rose & Peptide Serum 30ml – Collagen Boosting Serum",
      "Shop Sunkissed Collagen Boosting PDRN Rose & Peptide Serum 30ml, a vegan face serum with PDRN and peptides for smoother, firmer, radiant-looking skin."),
     "A nourishing, collagen-boosting serum that pairs on-trend PDRN with peptides for skin that looks smoother, firmer and more radiant.",
     "Sunkissed Collagen Boosting PDRN Rose & Peptide Serum 30ml is a unisex face serum that brings one of K-beauty's most talked-about ingredients into an affordable everyday step. "
     "PDRN is used to help revitalise tired, stressed-looking skin, while peptides support the skin's own collagen, the protein behind a firm, bouncy complexion. "
     "Pressed in after cleansing, it is designed to nourish and rejuvenate, so with regular use skin looks smoother, plumper and more luminous. "
     "The formula is vegan and PETA-approved.",
     [keys(("PDRN (rose)", "the headline ingredient, used to help repair and revitalise the look of tired skin."),
           ("Peptides", "help support the skin's natural collagen for a firmer, smoother look."),
           ("Collagen", "listed among the ingredient highlights to help skin feel firm and supple.")),
      how("After cleansing and toning, apply a few drops to the face and neck.",
          "Press gently into the skin until absorbed, then follow with moisturiser.",
          "Use morning and/or evening; finish with SPF in the daytime.")],
     [("Brand", SK), ("Product Name", "Collagen Boosting PDRN Rose & Peptide Serum"), ("Product Type", "Firming face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Skin that looks dull, tired or less firm"),
      ("Formula", "Vegan, cruelty-free (PETA-approved)"), ("Best For", "Daily routines, all year round")],
     [("A K-beauty favourite", "PDRN serums are a skincare trend, and this one makes it easy to try."),
      ("Firmer, smoother look", "peptides help support collagen for bounce and smoothness."),
      ("Radiant finish", "made to leave skin looking fresh and luminous."),
      ("Kind formula", "vegan and PETA-approved, at an everyday price.")],
     [("What is PDRN?", "PDRN (polydeoxyribonucleotide) is a skincare ingredient popular in Korean beauty, used to help revitalise and support skin that looks tired or stressed."),
      ("Is it vegan?", "Yes. Sunkissed describes the serum as vegan and PETA-approved."),
      ("Can I use it with other serums?", "Yes. Apply the thinnest products first and layer it before your moisturiser; patch test if your skin is sensitive.")],
     "needs-review",
     "EAN 5055193553746 + 30ml + PDRN rose and peptides, peptides stimulate collagen, smoother/firmer/radiant, vegan & PETA-approved = Rainbow Cosmetics. "
     "30ml + contains collagen and PDRN, vegan, cruelty-free = Cosmetify. NEEDS REVIEW: no INCI or official how-to found (Superdrug page blocked); "
     "how to use is general serum advice; PDRN source (rose) taken from the product name. Check the pack.")

# ---------------------------------------------------------------- 2 Sunkissed Hyaluronic Acid Face Serum 30ml
item("Skincare", "5055193542184", "Sunkissed Hyaluronic Acid Face Serum 30ml", SK, "Unisex", "13.99", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Face Serum", "Hyaluronic Acid", "Hydrating", "Dry Skin", "Vegan"],
     ("Sunkissed Hyaluronic Acid Face Serum 30ml – Hydrating Face Serum",
      "Shop Sunkissed Hyaluronic Acid Face Serum 30ml, a lightweight, fast-absorbing hydrating serum that leaves skin softer, plumper and smoother."),
     "A lightweight, fast-absorbing hydrating serum that drenches thirsty skin and leaves it soft, plump and smooth.",
     "Sunkissed Hyaluronic Acid Face Serum 30ml is a unisex hydrating serum made for skin that feels dry or tight. "
     "A few drops pressed into the face sink in quickly without stickiness, as sodium hyaluronate, the skin-friendly form of hyaluronic acid, helps draw in and hold on to moisture. "
     "Glycerin and trehalose add to the hydration, and Myrothamnus flabellifolia, the so-called resurrection plant, joins tamarind seed extract in the botanical blend. "
     "Used morning and evening before your moisturiser, it leaves skin feeling softer and looking plumper and smoother.",
     [keys(("Sodium hyaluronate (hyaluronic acid)", "helps skin attract and retain moisture for a plumper look."),
           ("Myrothamnus flabellifolia leaf extract", "a botanical from the resurrection plant."),
           ("Glycerin and trehalose", "humectants that support lasting hydration."),
           ("Tamarind seed extract", "part of the hydrating botanical blend.")),
      how("Shake well. After cleansing, warm two to four drops between your hands.",
          "Press into the face and neck and let it absorb fully, avoiding the eye area.",
          "Follow with moisturiser. Use morning and evening.")],
     [("Brand", SK), ("Product Name", "Hyaluronic Acid Face Serum"), ("Product Type", "Hydrating face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry skin; suits most skin types, especially normal to combination"),
      ("Formula", "Lightly fragranced"), ("Best For", "Morning and evening hydration, all year round")],
     [("Instant hydration", "hyaluronic acid helps skin hold on to moisture."),
      ("Plumper, smoother look", "softens dry, tight-feeling skin."),
      ("Light as water", "fast-absorbing with no sticky finish, so it layers easily."),
      ("Everyday essential", "a simple step that suits most routines.")],
     [("Is it good for dry skin?", "Yes. It is made for skin that needs moisture and leaves it softer and plumper."),
      ("Does it contain fragrance?", "Yes, it is lightly fragranced (contains parfum, linalool and citronellol), so patch test if your skin reacts to scent."),
      ("When should I apply it?", "After cleansing and before moisturiser, morning and evening.")],
     "done",
     "EAN 5055193542184 + 30ml + INCI (water, glycerin, dipropylene glycol, sodium hyaluronate, parfum, trehalose, tamarind seed extract, myrothamnus leaf extract, linalool, citronellol) + hydrates/softens/plumper + dry skin, normal–combination + 3–4 drops AM/PM = Superdrug (no longer available online). "
     "Same EAN + INCI, 0.4% HA, 1% myrothamnus, shake, 2–3 drops, avoid eyes, vegan/cruelty-free = Haarspullen. Vegan, cruelty-free = Cosmetify + McGrocer.")

# ---------------------------------------------------------------- 3 Sunkissed Hydrating Cerapeptide Toning Milk 250ml (needs-review)
item("Skincare", "5055193553753", "Sunkissed Hydrating Cerapeptide Toning Milk 250ml", SK, "Unisex", "13.99", 5,
     "Toning Milk", "250", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Lotion"]},
     [SK, "Unisex", "Skincare", "Toner", "Toning Milk", "Peptides", "Hydrating", "Vegan"],
     ("Sunkissed Hydrating Cerapeptide Toning Milk 250ml – Hydrating Toner",
      "Shop Sunkissed Hydrating Cerapeptide Toning Milk 250ml, a vegan milky toner with cerapeptide and peptides that hydrates and supports the skin barrier."),
     "A soft, milky toner with cerapeptide and peptides that wraps freshly cleansed skin in lasting comfort.",
     "Sunkissed Hydrating Cerapeptide Toning Milk 250ml is a unisex toner inspired by Korean skincare, made to hydrate, rebalance and strengthen the skin after cleansing. "
     "Unlike a watery toner, its milky texture smooths on like a light lotion, giving thirsty skin a first layer of moisture and comfort. "
     "Cerapeptide and peptides help support the skin barrier, so skin feels softer and more resilient and is prepped for the rest of your routine, with a calm, healthy-looking glow. "
     "It is vegan and PETA-approved.",
     [keys(("Cerapeptide", "named in the formula to help support the skin barrier."),
           ("Peptides", "help improve softness and resilience.")),
      how("After cleansing, pour a little onto a cotton pad or into your palms.",
          "Sweep or pat over the face and neck, avoiding the eyes.",
          "Follow with serum and moisturiser.")],
     [("Brand", SK), ("Product Name", "Hydrating Cerapeptide Toning Milk"), ("Product Type", "Milky hydrating toner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, dehydrated and tight-feeling skin"),
      ("Formula", "Vegan, cruelty-free (PETA-approved)"), ("Best For", "Daily toning after cleansing, especially in colder months")],
     [("Comfort after cleansing", "a milky texture that soothes that tight, just-washed feeling."),
      ("Barrier support", "cerapeptide and peptides help skin feel stronger and more resilient."),
      ("K-beauty inspired", "a hydrating toning step in the Korean skincare style."),
      ("Generous 250ml", "plenty for twice-daily use.")],
     [("What is a toning milk?", "It is a hydrating toner with a light, milky texture. It rebalances skin after cleansing like a toner, but adds more comfort and moisture."),
      ("Is it an exfoliating toner?", "No. It is designed to hydrate, rebalance and strengthen rather than exfoliate."),
      ("Is it vegan?", "Yes. Sunkissed describes it as vegan and PETA-approved.")],
     "needs-review",
     "EAN 5055193553753 + 250ml + Korean-inspired toning milk, hydrate/rebalance/strengthen after cleansing, cerapeptide + peptides support barrier, softness/resilience, vegan & PETA-approved = Rainbow Cosmetics. "
     "250ml, hydrating, vegan, cruelty-free, no alcohol/parabens/sulphates = Cosmetify. NEEDS REVIEW: no INCI or official how-to found (Superdrug blocked); "
     "how to use and skin type are general toner advice. Check the pack.")

# ---------------------------------------------------------------- 4 Revox B77 Plex Step 5 Bond Care Conditioner 260ml
item("Haircare", "5060565104938", "Revox B77 Plex Step 5 Bond Care Conditioner 260ml", RX, "Unisex", "18.49", 5,
     "Conditioner", "260", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged", "Colored"], "conditioner-effect": ["Strengthening", "Shine"]},
     [RX, "Unisex", "Haircare", "Conditioner", "B77 Plex", "Bond Repair", "Damaged Hair", "Keratin"],
     ("Revox B77 Plex Step 5 Bond Care Conditioner 260ml – Repair Conditioner",
      "Shop Revox B77 Plex Step 5 Bond Care Conditioner 260ml, a keratin conditioner that hydrates, strengthens and adds shine to damaged, colour-treated hair."),
     "A rich, nourishing bond-care conditioner with keratin, coconut and castor oils that leaves damaged hair stronger, sleeker and shinier.",
     "Revox B77 Plex Step 5 Bond Care Conditioner 260ml is a unisex conditioner and the fifth step of the B77 Plex hair rebuilding system. "
     "Its creamy formula deeply hydrates and nourishes the hair fibre, replenishing dry, damaged and colour-treated lengths, while hydrolysed keratin helps strengthen strands against breakage. "
     "Coconut oil and castor oil add softness and help tame frizz and split ends, leaving a sleek, weightless finish with more shine and body. "
     "Use it after the Step 4 Bond Care Shampoo, or as your regular conditioner on any wash day.",
     [keys(("Hydrolysed keratin", "a protein that helps strengthen and fortify damaged hair."),
           ("Coconut oil", "nourishes and softens dry lengths."),
           ("Castor seed oil", "helps smooth and condition the hair."),
           ("Citric acid", "part of the formula, listed among its acid ingredients.")),
      how("After shampooing, apply evenly along the lengths of clean, damp hair.",
          "Leave on for 3–4 minutes.",
          "Rinse thoroughly with lukewarm water. Follow with Step 6 Bond Smoothing Crème if you like.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 5 Bond Care Conditioner"), ("Product Type", "Rinse-off repairing conditioner"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially dry, damaged and colour-treated hair"),
      ("Part Of", "B77 Plex Hair Rebuilding System, step 5"), ("Best For", "Every wash, after Step 4 Bond Care Shampoo")],
     [("Stronger-feeling hair", "keratin helps fortify brittle, damaged strands."),
      ("Deep hydration", "replenishes dry, colour-treated lengths."),
      ("Sleek, shiny finish", "smooths frizz and split ends without weighing hair down."),
      ("Quick and easy", "just 3–4 minutes on damp hair after shampooing.")],
     [("Do I need the B77 Plex shampoo too?", "No. It works as a regular conditioner, but pairs best with the Step 4 Bond Care Shampoo for the full system."),
      ("Is it a leave-in conditioner?", "No. Leave it on for 3–4 minutes, then rinse thoroughly with lukewarm water."),
      ("Is it suitable for colour-treated hair?", "Yes. It is made for all hair types, including colour-treated and damaged hair.")],
     "done",
     "GTIN 5060565104938 + 260ml + hydrates/strengthens, shine and body, repairs/prevents damage, all hair types incl. colour-treated, 3–4 min = Care to Beauty. "
     "Full INCI (keratin, coconut oil, castor oil, citric acid...), damaged/colour-treated, sleek weightless finish, frizz/split ends, 3–4 min, vegan, gluten/alcohol-free = Notino. "
     "Deep hydration, 3–4 min = Lyko. Vegan claim single-source – not made. Notino INCI contains cetearyl alcohol (fatty alcohol) – no alcohol-free claim made.")

# ---------------------------------------------------------------- Lalique candles (supplier gender Women kept)
def candle(bc, place, title, price, seo, hook, opening, scent, family, best, love, faqs, status, note):
    item("Bath & Body", bc, title, LQ, "Women", price, 5, "Candle", "190", "g", "candle", GPC["candle"], {},
         [LQ, "Women", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Voyage de Parfumeur"],
         seo, hook, opening, [("Scent", kd(scent))],
         [("Brand", LQ), ("Product Name", place + " Scented Candle"), ("Product Type", "Scented candle"),
          ("Weight", "190g / 6.7 oz"), ("Gender", "Women"), ("Scent Family", family),
          ("Collection", "Voyage de Parfumeur"), ("Best For", best)],
         love, faqs, status, note)

# 5 Osmanthus, Himalaya
candle("7640163971729", "Osmanthus, Himalaya", "Lalique Osmanthus Himalaya Scented Candle 190g", "42.49",
       ("Lalique Osmanthus Himalaya Scented Candle 190g – Floral Tea Candle",
        "Shop Lalique Osmanthus Himalaya Scented Candle 190g, a floral, fruity candle of osmanthus and tea on patchouli, sandalwood and musk, inspired by Nepal."),
       "A delicate floral-fruity candle where apricot-like osmanthus blossom meets tea, warmed by sandalwood and musk.",
       "Lalique Osmanthus Himalaya Scented Candle 190g is a home fragrance from the Voyage de Parfumeur collection, inspired by the osmanthus shrub whose small white flowers grow on the Himalayan slopes of Nepal. "
       "Once lit, the blossom unfolds with its softly fruity, floral character alongside a calm, refined note of tea. "
       "As the candle burns, the scent deepens into a warm base of patchouli, sandalwood and musk, giving the room a serene, gently oriental glow. "
       "It is poured into a black lacquered glass vessel that makes an elegant keepsake once the candle is finished.",
       [("Character", "Floral · Fruity · Oriental"), ("Notes", "Osmanthus blossom and tea, with patchouli, sandalwood and musk"),
        ("Inspiration", "Osmanthus on the Himalayan slopes, Nepal")],
       "Floral · Fruity · Woody", "Calm evenings and bedrooms all year round; gifting",
       [("A journey in a candle", "inspired by the osmanthus flowers of the Himalayas."),
        ("Soft and serene", "floral tea notes on a warm woody base create a calm mood."),
        ("Collectable vessel", "black lacquered glass that looks beautiful long after the last burn."),
        ("Refined gift", "a luxurious present for lovers of delicate florals.")],
       [("What does osmanthus smell like?", "Osmanthus is a blossom with a soft, fruity floral scent often compared to apricot. Here it is paired with tea and a warm base of patchouli, sandalwood and musk."),
        ("Is it a strong candle?", "It is a refined, gentle floral rather than a heavy scent, so it suits bedrooms and quiet evenings."),
        ("What can I do with the jar afterwards?", "Once the wax is finished, clean out the black lacquered glass and reuse it as a decorative pot.")],
       "done",
       "EAN 7640163971729 + 190g + notes incl. osmanthus, bergamot, black tea / tea leaves, cedarwood / patchouli, sandalwood, cedar, amber, musk = Superdrug. "
       "EAN + 190g + notes (davana, cistus, spices, osmanthus, patchouli, tea, labdanum, musk, sandalwood), Himalayan slopes, black lacquered glass, 40–50h = Newpop. "
       "'Floral, fruity, oriental', Himalayan slopes = L'Etoile Qatar. Tiers differ – only agreed notes shown, no top/heart/base. Apricot comparison = general description of osmanthus. Supplier gender Women kept.")

# 6 Peuplier, Aspen (needs-review)
candle("7640111505938", "Peuplier, Aspen", "Lalique Peuplier Aspen Scented Candle 190g", "38.49",
       ("Lalique Peuplier Aspen Scented Candle 190g – Fresh Woody Candle",
        "Shop Lalique Peuplier Aspen Scented Candle 190g, a fresh, woody candle inspired by the aspen forests of the United States. Free UK delivery over £40."),
       "A fresh, woody candle that brings the crisp mountain air of the Aspen forests indoors.",
       "Lalique Peuplier Aspen Scented Candle 190g (Poplar, Aspen) is a home fragrance from the Voyage de Parfumeur collection, inspired by the majestic aspen and poplar forests of the United States. "
       "Lit, it opens with a fresh, airy feel that recalls mountain air and leafy branches, before a resinous heart gives way to a soft, earthy woody base. "
       "The result is a clean, invigorating scent that makes a living room feel like a retreat in the Colorado mountains. "
       "Made in France, it makes a stylish gift for anyone who loves woody, outdoorsy scents.",
       [("Character", "Fresh · Woody · Earthy"), ("Inspiration", "The aspen and poplar forests of the United States")],
       "Woody · Fresh · Aromatic", "Living rooms and studies, especially autumn and winter; gifting",
       [("Forest escape", "evokes mountain air, leafy branches and soft woods."),
        ("Clean and invigorating", "a fresh woody scent rather than a sweet one."),
        ("Lalique craftsmanship", "a Lalique candle made in France."),
        ("Great for him or her", "an easy gift for anyone who loves outdoorsy scents.")],
       [("What does Peuplier Aspen smell like?", "Fresh and woody: an airy, green opening like mountain air, a resinous heart and a soft, earthy wood base."),
        ("What does 'Peuplier' mean?", "Peuplier is French for poplar. The candle is inspired by the aspen and poplar forests around Aspen in the United States."),
        ("Is it a cosy winter candle?", "Yes. Its woody, resinous character feels especially at home in autumn and winter, while staying fresh enough for any season.")],
       "needs-review",
       "EAN 7640111505938 + 190g + aspen forests, fresh mountain-air/leafy opening, resinous heart, soft woody base = Glow Empire (says frosted glass – conflicts). "
       "190g + fresh, woody, earthy, citrus, US aspen forests, made in France = Cosmetify. Named notes (cardamom, eucalyptus, juniper / cashmere wood, cypress / cedar, fir balsam) + black lacquered pot = Maison Lipari only. "
       "NEEDS REVIEW: notes single-source – described generally; vessel colour conflicts – not stated. Supplier gender Women kept.")

# 7 Safran, Mashhad
candle("7640163971071", "Safran, Mashhad", "Lalique Safran Mashhad Scented Candle 190g", "39.99",
       ("Lalique Safran Mashhad Scented Candle 190g – Saffron Oriental Candle",
        "Shop Lalique Safran Mashhad Scented Candle 190g, a rich saffron oriental candle with warm woods and amber, inspired by Iran. Free UK delivery over £40."),
       "A rich, glowing oriental candle led by precious saffron and wrapped in warm woods and amber.",
       "Lalique Safran Mashhad Scented Candle 190g is a home fragrance from the Voyage de Parfumeur collection, inspired by the saffron of Mashhad in Iran, the spice known as red gold. "
       "Lit, saffron leads with its warm, slightly leathery, honeyed spice, giving the room an immediate sense of luxury. "
       "It then settles into a deep, enveloping base of woods and amber that lingers softly in the air. "
       "Poured into a black lacquered glass vessel with an estimated 40–50 hours of burn time, it makes a striking piece for a living room or dining table.",
       [("Character", "Oriental · Spicy · Woody"), ("Notes", "Saffron, with woods and amber"),
        ("Inspiration", "Saffron, the 'red gold' of Mashhad, Iran")],
       "Oriental · Spicy · Woody", "Cosy autumn and winter evenings, dinner parties; gifting",
       [("Luxurious saffron", "the precious spice gives a warm, opulent glow."),
        ("Deep and enveloping", "woods and amber make it perfect for colder evenings."),
        ("Long burn", "an estimated 40–50 hours from one candle."),
        ("Statement gift", "a black lacquered glass vessel that stays as a decorative pot.")],
       [("What does Safran Mashhad smell like?", "Warm and opulent: saffron's spicy, slightly leathery richness over a base of woods and amber."),
        ("How long does it burn?", "Around 40–50 hours in total. Burn for no more than 3–4 hours at a time and trim the wick before relighting."),
        ("Is it good for winter?", "Yes. Its rich, spicy oriental character is especially cosy in autumn and winter.")],
       "done",
       "EAN 7640163971071 + 190g + saffron-led oriental with hay, leather, woods, amber, musk + black lacquered glass, reusable + 40–50h = Superdrug. "
       "190g + notes (bergamot, lemon / rose, cyperus, saffron / cedar, amber, labdanum, patchouli, vetiver) + 'red gold' + black lacquered glass + 40–50h = Tendance Parfums. "
       "Only agreed notes shown (saffron, woods/cedar, amber). Lalique page returned collection page. Supplier gender Women kept.")

# 8 Santal, Goa
candle("7640111497455", "Santal, Goa", "Lalique Santal Goa Scented Candle 190g", "42.49",
       ("Lalique Santal Goa Scented Candle 190g – Sandalwood Candle",
        "Shop Lalique Santal Goa Scented Candle 190g, a creamy sandalwood candle spiced with cardamom and deepened with patchouli, inspired by Goa, India."),
       "A creamy, milky sandalwood candle with a spicy edge of cardamom and an earthy touch of patchouli.",
       "Lalique Santal Goa Scented Candle 190g is a home fragrance from the Voyage de Parfumeur collection, a tribute to Goa and to India's most treasured wood. "
       "Lit, it reveals sandalwood at its softest – sweet, slightly milky and smooth – lifted by the aromatic spice of cardamom. "
       "Patchouli adds an earthy depth as the woody accord deepens, filling the room with a warm, grounding calm. "
       "It is a beautiful candle for unwinding and an easy gift for anyone who loves woody scents.",
       [("Character", "Woody · Spicy · Creamy"), ("Notes", "Sandalwood, cardamom and patchouli"),
        ("Inspiration", "Goa, India and its sandalwood")],
       "Woody · Spicy", "Relaxing evenings, bedrooms and living rooms all year round; gifting",
       [("Creamy sandalwood", "a smooth, milky woody scent that feels instantly calming."),
        ("Warm spice", "cardamom adds an aromatic lift without overpowering."),
        ("Grounding atmosphere", "ideal for winding down, reading or a long bath."),
        ("Gift for wood lovers", "a Lalique candle that suits almost any taste.")],
       [("What does Santal Goa smell like?", "Creamy and woody: smooth, slightly milky sandalwood spiced with cardamom and deepened by patchouli."),
        ("Is it a unisex scent?", "Yes. The supplier files it under women's, but its warm woody character appeals to everyone."),
        ("Is it a good gift?", "Yes. Sandalwood is a crowd-pleaser and the Lalique name makes it feel special.")],
       "done",
       "EAN 7640111497455 + 190g + notes (sandalwood / cardamom, cedarwood / musk), coastal India inspiration = Glow Empire (says frosted jar – not stated). "
       "190g + woody notes with patchouli, cardamom and caraway, sandalwood 'sweet, slightly milky', Goa = L'Etoile Qatar. 190g + woody accord, patchouli, cardamom, cumin, tribute to Goa/India = Tendance Parfums. "
       "Only agreed notes shown (sandalwood, cardamom, patchouli). Supplier gender Women kept.")

# 9 Vetiver, Bali
candle("7640111497400", "Vetiver, Bali", "Lalique Vetiver Bali Scented Candle 190g", "39.99",
       ("Lalique Vetiver Bali Scented Candle 190g – Smoky Woody Candle",
        "Shop Lalique Vetiver Bali Scented Candle 190g, a fresh, smoky woody candle of vetiver, pine needles, cedar and incense inspired by Bali, Indonesia."),
       "A fresh yet smoky woody candle of vetiver, pine needles and incense that evokes Bali's temples.",
       "Lalique Vetiver Bali Scented Candle 190g is a home fragrance from the Voyage de Parfumeur collection, inspired by the legendary temples and wild beaches of Bali, Indonesia. "
       "Once lit, the fresh, green facet of vetiver comes through with a crisp touch of pine needles. "
       "It then turns drier and smokier as cedar and incense rise, recalling temple offerings and warm wood. "
       "Poured into a black lacquered glass vessel, it brings a calm, contemplative atmosphere to any room.",
       [("Character", "Woody · Smoky · Green"), ("Notes", "Vetiver, pine needles, cedar and incense"),
        ("Inspiration", "The temples and beaches of Bali, Indonesia")],
       "Woody · Smoky · Aromatic", "Studies, living rooms and evenings, especially autumn and winter; gifting",
       [("Fresh meets smoky", "green vetiver and pine soften into cedar and incense."),
        ("Calm and contemplative", "a temple-inspired mood for reading or relaxing."),
        ("Elegant vessel", "black lacquered glass with the Lalique name."),
        ("Sophisticated gift", "ideal for anyone who prefers woody scents to sweet ones.")],
       [("What does Vetiver Bali smell like?", "Fresh, green vetiver with pine needles at first, then drier and smokier as cedar and incense come through."),
        ("Is it a smoky candle?", "It has a gentle smoky character from incense and dry vetiver, balanced by fresh pine, so it is not heavy."),
        ("Is it a good gift for men?", "Yes. Although filed under women's, its woody, smoky profile is popular with everyone.")],
       "done",
       "EAN 7640111497400 + 190g + fresh vetiver + pine needle, smoky vetiver, cedar, frankincense, mossy sandalwood/amber base = Superdrug. "
       "190g + vetiver, pine needles, cedar, incense, Bali temples and beaches = Tendance Parfums. EAN + 190g + notes incl. pine needles, cedarwood, incense wood, vetiver + black lacquered glass = Newpop. "
       "Only agreed notes shown. Supplier gender Women kept.")

# 10 Yuzu, Shikoku
candle("7640163970302", "Yuzu, Shikoku", "Lalique Yuzu Shikoku Scented Candle 190g", "39.99",
       ("Lalique Yuzu Shikoku Scented Candle 190g – Citrus Candle",
        "Shop Lalique Yuzu Shikoku Scented Candle 190g, a vibrant citrus candle of yuzu, grapefruit and bergamot softened by almond and musk, inspired by Japan."),
       "A vibrant, sparkling citrus candle of yuzu, grapefruit and bergamot, softened by almond and musk.",
       "Lalique Yuzu Shikoku Scented Candle 190g is a home fragrance from the Voyage de Parfumeur collection, inspired by the yuzu of Shikoku in Japan, a winter fruit prized in the Japanese tradition of the yuzu bath. "
       "It opens bright and tangy with yuzu, grapefruit and bergamot, warmed by a hint of ginger. "
       "The heart turns softer and more aromatic with star anise, verbena and almond, before settling on a smooth base of musk and blond wood. "
       "It is an uplifting scent that freshens a kitchen or living room in any season.",
       [("Top", "Yuzu, grapefruit, bergamot and ginger"), ("Heart", "Star anise, verbena and almond"), ("Base", "Musk and blond wood")],
       "Citrus · Aromatic · Musky", "Kitchens and living rooms all year round; gifting",
       [("Instant lift", "sparkling yuzu and grapefruit brighten any room."),
        ("Softly rounded", "almond and musk keep the citrus smooth rather than sharp."),
        ("Year-round freshness", "sunny in summer and a bright pick-me-up in winter."),
        ("Stylish gift", "an elegant Lalique candle for citrus lovers.")],
       [("What does Yuzu Shikoku smell like?", "Bright and zesty at first with yuzu, grapefruit and bergamot, then softer with star anise, verbena and almond on musk and blond wood."),
        ("What is yuzu?", "Yuzu is a Japanese citrus fruit with a tangy scent somewhere between lemon, grapefruit and mandarin. Although it smells summery, it is a winter fruit."),
        ("How should I burn it?", "Burn for 2–4 hours at a time on a level, heat-safe surface away from draughts, and trim the wick before relighting.")],
       "done",
       "EAN 7640163970302 + 190g + yuzu, grapefruit, bergamot, ginger / star anise, verbena, almond / musks, blond wood + burn 2–4h per use = Superdrug (supplier spells 'Shikokou'). "
       "Top yuzu, grapefruit, bergamot, ginger / heart star anise, verbena, almonds / base musk, blond wood = Notino. Yuzu winter fruit, Yuzu-Yu bath = Tendance Parfums. "
       "Title uses Lalique spelling 'Shikoku'. Supplier gender Women kept.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-26-b2")
