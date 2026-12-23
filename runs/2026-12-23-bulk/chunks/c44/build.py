import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"
MO["product-form"]["Lotion"] = "652383027540"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
HC, MB, OL, LQ = "Haircare", "Molton Brown", "Olaplex", "Lalique"

# ---------------------------------------------------------------- 1 Lalique Soleil Hair Mist 50ml
item(HC, "7640171196381", "Lalique Soleil Hair Mist 50ml", LQ, "Women", "30.99", 3,
     "Hair Mist", "50", "ml", "hair-perfume", GPC["hair-care"],
     {"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"], "fragrance": ["Jasmine", "Sandalwood", "Fruity"]},
     [LQ, "Women", HC, "Hair Mist", "Hair Perfume", "Soleil", "Gourmand", "Travel Size"],
     ("Lalique Soleil Hair Mist 50ml – Women's Gourmand Hair Perfume",
      "Shop Lalique Soleil Hair Mist 50ml for women: a sunny gourmand hair perfume with bitter almond, caffè latte, jasmine and pink praline for shiny hair."),
     "A sunny, gourmand hair perfume where bitter almond and cardamom glow over caffè latte, jasmine and a soft pink praline finish.",
     "Lalique Soleil Hair Mist 50ml is a women's perfumed hair mist that carries the radiant Soleil Lalique scent into your hair routine. "
     "It opens bright and lightly spiced with bitter almond, cardamom and mandarin, then turns warm and creamy as caffè latte, jasmine and pear granita come through. "
     "The drydown settles on musks, sandalwood and pink praline for a sweet, glowing trail that moves with your hair. "
     "Lalique presents it as both perfume and hair care: it is designed to scent the hair while adding bounce and shine and leaving it light and silky. "
     "The compact 50ml bottle slips easily into a handbag for a refresh whenever you like.",
     [("Fragrance Notes", kd([("Top", "Bitter Almond, Cardamom, Mandarin"), ("Heart", "Caffè Latte, Jasmine, Pear Granita"),
                              ("Base", "Musks, Pink Praline, Sandalwood")])),
      how("Spray lightly over the lengths of dry hair from a short distance.",
          "Avoid spraying directly onto the scalp.",
          "Reapply during the day whenever you want to refresh the scent.")],
     [("Brand", LQ), ("Product Name", "Soleil Hair Mist"), ("Product Type", "Perfumed hair mist"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Floral · Fruity"),
      ("Best For", "Everyday wear and on-the-go top-ups – especially lovely in spring and summer")],
     [("A softer way to wear Soleil", "hair carries scent beautifully, so this mist leaves a gentle, glowing trail as you move."),
      ("Shine and bounce", "designed to perfume the hair while leaving it light, silky and shiny."),
      ("Handbag-ready", "the 50ml size is easy to carry for refreshing after the gym, work or travel."),
      ("Pairs with the perfume", "layer it with Soleil Lalique Eau de Parfum for a more lasting, all-over scent.")],
     [("Is this the same scent as Soleil Lalique Eau de Parfum?", "It is the Soleil Lalique scent – bitter almond, caffè latte, jasmine and pink praline – in a lighter mist made for the hair."),
      ("Is it the same as Soleil Vibrant hair mist?", "No. Soleil Vibrant is a separate Lalique fragrance with its own hair mist; this is the original Soleil."),
      ("Will it dry out my hair?", "Lalique designs it as a caring hair perfume that adds shine and a silky feel. It does contain alcohol, so mist it lightly over the lengths rather than soaking the hair.")],
     "done",
     "EAN 7640171196381 = Glam4u GR (Soleil Lalique Perfumed Hair Mist 50ml). 50ml = Lalique UK (ref DD19200) + Harrods + Glam4u. "
     "Notes = Lalique UK + Harrods + Glam4u (identical: bitter almond, cardamom, mandarin / caffè latte, jasmine, pear granita / musks, pink praline, sandalwood). "
     "Bounce, shine, light and silky = Lalique UK + Glam4u ('perfume and hair care'). Alcohol denat. in INCI (Lalique UK). Not the Soleil Vibrant hair mist. "
     "How to use is general (no brand directions on either page). Category kept as Haircare per supplier; taxonomy hair perfume hb-3-2-8-6. Women = supplier + sources.")

# ---------------------------------------------------------------- 2 Molton Brown Indian Cress Shampoo 300ml
item(HC, "5030805010671", "Molton Brown Purifying Shampoo with Indian Cress 300ml", MB, "Unisex", "27.49", 5,
     "Shampoo", "300", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [MB, "Unisex", HC, "Shampoo", "Indian Cress", "Purifying", "Vegan", "All Hair Types"],
     ("Molton Brown Purifying Shampoo with Indian Cress 300ml – Unisex",
      "Shop Molton Brown Purifying Shampoo with Indian Cress 300ml, a vegan deep-cleansing shampoo for all hair types with honeysuckle and sandalwood notes."),
     "A refreshing, deep-cleansing shampoo with Indian cress extract, wrapped in a floral bouquet of honeysuckle, jasmine and sandalwood.",
     "Molton Brown Purifying Shampoo with Indian Cress 300ml is a unisex shampoo for all hair types, made to cleanse deeply while leaving hair lustrous and beautifully scented. "
     "Its detoxifying formula is built around Indian cress (Tropaeolum majus) extract, which helps refresh the scalp and hair, alongside panthenol and vitamin E. "
     "On wet hair it works into a rich lather that rinses clean, leaving a floral trail of honeysuckle and jasmine warmed by sandalwood. "
     "The formula is vegan, cruelty-free and made in England.",
     [keys(("Indian cress extract", "helps refresh and purify the scalp and hair."),
           ("Panthenol", "a pro-vitamin that helps hair feel soft and manageable."),
           ("Tocopherol (vitamin E)", "an antioxidant included in the formula.")),
      how("Apply to wet hair and massage into a lather.",
          "Rinse thoroughly.",
          "Follow with Molton Brown Purifying Conditioner with Indian Cress.")],
     [("Brand", MB), ("Product Name", "Purifying Shampoo with Indian Cress"), ("Product Type", "Purifying shampoo"),
      ("Volume", "300ml / 10 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types"),
      ("Scent", "Floral – honeysuckle, jasmine and sandalwood"), ("Best For", "Regular deep cleansing and a refreshed scalp")],
     [("A properly fresh scalp", "a detoxifying cleanse that leaves hair and scalp feeling refreshed."),
      ("Luxury scent on every wash", "Molton Brown's floral honeysuckle and sandalwood fragrance lingers softly on the hair."),
      ("A little goes a long way", "a rich lather from a small amount makes the 300ml bottle last."),
      ("Vegan and made in England", "a vegan, cruelty-free formula from the London fragrance house.")],
     [("Is it suitable for oily hair?", "Yes. It is made for all hair types and its purifying, deep-cleansing formula is a good fit for hair and scalps that get greasy quickly."),
      ("Is it sulphate-free?", "No. It contains sodium laureth sulfate for its rich lather, but it is free from parabens and silicones."),
      ("Can I use it every day?", "Yes, it can be used as often as you wash your hair. Pair it with the Indian Cress Purifying Conditioner to keep lengths soft.")],
     "done",
     "Barcode 5030805010671 (stockfile also 5030805010954) not found on a retailer page – identity from supplier name. 300ml = Lookfantastic + John Lewis (+ Cult Beauty, Galaxus). "
     "Retail name 'Purifying Shampoo with Indian Cress' = LF + JL (title uses it; supplier 'Indian Cress Purifying Shampoo'). Indian cress refreshes scalp/hair = LF + JL. Panthenol, tocopherol, SLES = LF INCI. "
     "All hair types = LF + JL. Floral honeysuckle/sandalwood/jasmine = LF + JL. Vegan + cruelty-free = LF + JL; made in England, paraben/silicone-free = JL. How to use = LF + JL. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Molton Brown Kumudu Conditioner Gift Set 3 x 30ml
item(HC, "5060334516511", "Molton Brown Volumising Conditioner with Kumudu Gift Set 3 x 30ml", MB, "Unisex", "15.99", 5,
     "Conditioner", "30", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Detangling", "Shine"]},
     [MB, "Unisex", HC, "Conditioner", "Kumudu", "Volumising", "Gift Set", "Travel Size", "Vegan"],
     ("Molton Brown Volumising Conditioner with Kumudu Gift Set 3 x 30ml",
      "Shop the Molton Brown Volumising Conditioner with Kumudu Gift Set, 3 x 30ml travel conditioners that add body and shine. Free UK delivery over £40."),
     "A trio of travel-size volumising conditioners with kumudu fruit extract, for soft, shiny hair with extra body wherever you go.",
     "The Molton Brown Volumising Conditioner with Kumudu Gift Set 3 x 30ml is a unisex set of three travel-size bottles of Molton Brown's lightweight volumising conditioner. "
     "The formula is enriched with kumudu (Morinda citrifolia) fruit extract and made to soften, smooth and detangle while adding body and bounce, so hair looks fuller rather than weighed down. "
     "It also boosts shine and leaves a fresh, citrus-aromatic scent of grapefruit, magnolia and cedar on the hair. "
     "Three 30ml bottles (90ml in total) are ideal for weekends away, the gym bag or as a small gift, and the formula is vegan.",
     [("What's Inside", ul(["3 x Molton Brown Volumising Conditioner with Kumudu, 30ml each (90ml in total)"])),
      keys(("Kumudu fruit extract", "the signature ingredient of the range, chosen to support hair's vitality and shine."),
           ("Honeysuckle flower extract", "part of the conditioning formula."),
           ("Conditioning agents", "help smooth and detangle for easy combing.")),
      how("After shampooing, smooth a small amount through damp hair, focusing on mid-lengths and ends.",
          "Leave for 1–2 minutes.",
          "Rinse thoroughly and style as usual. Avoid contact with eyes.")],
     [("Brand", MB), ("Product Name", "Volumising Conditioner with Kumudu Gift Set"), ("Product Type", "Volumising conditioner trio"),
      ("Volume", "3 x 30ml / 3 x 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; especially fine or flat hair"),
      ("Scent", "Grapefruit, magnolia and cedar"), ("Best For", "Travel, the gym and gifting")],
     [("Volume without heaviness", "a lightweight conditioner that softens while helping hair look fuller and bouncier."),
      ("Three handy bottles", "travel-size 30ml bottles for holidays, overnight bags and the gym."),
      ("Fresh, uplifting scent", "grapefruit, magnolia and cedar linger lightly on the hair."),
      ("An easy gift", "a neat stocking filler for anyone who loves Molton Brown.")],
     [("Is it suitable for fine hair?", "Yes. It is designed to add body and bounce without weighing hair down, which makes it a good choice for fine or flat hair."),
      ("Are the bottles allowed in hand luggage?", "Each bottle is 30ml, well under the usual 100ml limit for liquids in cabin bags, so they are easy to pack for flights."),
      ("Which shampoo goes with it?", "Use it after Molton Brown Volumising Shampoo with Kumudu for the full volumising routine.")],
     "done",
     "EAN 5060334516511 = Superdrug (Molton Brown Kumudu Gift Set 3 x 30ml Conditioner). 3 x 30ml volumising conditioner = Superdrug + Redlabel Outlet + Welzo/Cosmetify titles. "
     "Kumudu (Morinda citrifolia) extract = Cult Beauty + Lookfantastic (300ml) + Redlabel. Honeysuckle extract in INCI = Cult Beauty + LF. Softens/detangles/shine/volume = Cult Beauty + Superdrug + LF. "
     "Grapefruit, magnolia, cedar scent = Cult Beauty + LF. Vegan = LF. How to use = Superdrug (1–2 min) + Cult Beauty. Fine hair = LF; all hair types = Superdrug. "
     "Redlabel calls it a men's set; supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Olaplex No.0 155ml
item(HC, "0850018802215", "Olaplex No.0 Intensive Bond Building Hair Treatment 155ml", OL, "Unisex", "29.49", 5,
     "Hair Treatment", "155", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Liquid"]},
     [OL, "Unisex", HC, "Hair Treatment", "Bond Building", "Repair", "Damaged Hair", "Vegan", "Colour Safe"],
     ("Olaplex No.0 Intensive Bond Building Hair Treatment 155ml – Repair",
      "Shop Olaplex No.0 Intensive Bond Building Hair Treatment 155ml, a vegan pre-treatment that primes hair for No.3 to repair and strengthen damaged hair."),
     "A highly concentrated bond-building primer that prepares hair for deeper repair when paired with No.3.",
     "Olaplex No.0 Intensive Bond Building Hair Treatment 155ml is a unisex at-home pre-treatment for damaged hair, used as the first step before an Olaplex No.3 treatment. "
     "Its concentrated formula with patented Olaplex Bond Building Technology works to rebuild the disulfide bonds that give hair its strength, priming the hair so No.3 can work more deeply. "
     "Used together as a two-step system, it helps strengthen hair, reduce breakage and improve detangling. "
     "It suits all hair types, is colour safe and suitable for chemically treated hair, and is vegan and free from sulphates, silicones, parabens and phthalates.",
     [keys(("Olaplex Bond Building Technology", "the brand's patented technology, which works to rebuild broken disulfide bonds in the hair.")),
      how("On dry hair, apply evenly from root to tip.",
          "Leave on for 10 minutes – do not rinse.",
          "Apply No.3, comb through and leave on for 10 minutes, then rinse well.",
          "Shampoo and condition with No.4 and No.5. Use once a week, or 2–3 times a week for very damaged hair.")],
     [("Brand", OL), ("Product Name", "No.0 Intensive Bond Building Hair Treatment"), ("Product Type", "Bond-building pre-treatment"),
      ("Volume", "155ml / 5.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; ideal for damaged, coloured or chemically treated hair"),
      ("Used With", "No.3 (sold separately)"), ("Best For", "A weekly intensive repair treatment at home")],
     [("Salon-style repair at home", "a two-step bond treatment that brings the Olaplex salon approach into your bathroom."),
      ("Makes No.3 work harder", "priming the hair first intensifies the repair results of No.3."),
      ("For hair that's been through a lot", "ideal after bleaching, colouring or heat styling."),
      ("Clean formula", "vegan and free from sulphates, silicones, parabens and phthalates.")],
     [("Can I use No.0 on its own?", "No. It is a primer designed to be followed by No.3 – the two products work together as a system."),
      ("Do I rinse No.0 before applying No.3?", "No. Leave No.0 on for 10 minutes, then apply No.3 straight over it, comb through, wait another 10 minutes and rinse."),
      ("How often should I use it?", "Once a week is a good routine, or two to three times a week for very damaged hair.")],
     "done",
     "Barcode 0850018802215 (stockfile also 0850018802833) not found on a retailer page – identity from supplier name. 155ml = John Lewis + Selfridges/Liberty titles. "
     "Pre-treatment for No.3, rebuilds disulfide bonds, strengthens, reduces breakage = olaplex.com + JL. How to use (dry hair, 10 min no rinse, No.3 10 min, then No.4/No.5; weekly or 2–3x for very damaged) = olaplex.com + JL. "
     "All hair types = olaplex.com + JL. Vegan, colour safe, free-from sulphates/silicones/phthalates/parabens = olaplex.com only. Clinical % claims left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Olaplex No.3 Plus 100ml
item(HC, "0810177860273", "Olaplex No.3 Plus Complete Repair Treatment 100ml", OL, "Unisex", "28.99", 5,
     "Hair Treatment", "100", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Cream"]},
     [OL, "Unisex", HC, "Hair Treatment", "No.3 Plus", "Bond Repair", "Pre-Shampoo", "Damaged Hair", "Colour Safe"],
     ("Olaplex No.3 Plus Complete Repair Treatment 100ml – 3-Minute Repair",
      "Shop Olaplex No.3 Plus Complete Repair Treatment 100ml, the upgraded 3-minute pre-shampoo bond repair cream for stronger, softer, shinier hair."),
     "The upgraded No.3 – a 3-minute pre-shampoo repair cream that helps damaged hair look stronger, softer and glossier.",
     "Olaplex No.3 Plus Complete Repair Treatment 100ml is a unisex pre-shampoo treatment and the brand's new and improved version of its iconic No.3. "
     "Applied to wet hair in the shower and left for just three minutes, it combines patented Olaplex Bond Building Technology with a conditioning complex to repair the look of damage and strengthen hair. "
     "Nourishing oils and butters such as avocado, coconut and shea help replenish moisture, so hair feels softer and more manageable straight away. "
     "With continued use it helps reduce the appearance of breakage and split ends. It is designed for all hair types and textures, and is protein-free and colour safe.",
     [keys(("Olaplex Bond Building Technology", "patented technology that targets broken bonds to strengthen the hair."),
           ("Avocado oil", "a nourishing plant oil that helps soften hair."),
           ("Shea butter and coconut oil", "help replenish moisture and smooth the lengths.")),
      how("In the shower, wet hair and gently squeeze out excess water.",
          "Apply generously from roots or mid-lengths to ends.",
          "Leave on for 3 minutes, then rinse.",
          "Shampoo and condition as usual. Use every 1–3 washes.")],
     [("Brand", OL), ("Product Name", "No.3 Plus Complete Repair Treatment"), ("Product Type", "Pre-shampoo repair treatment (cream)"),
      ("Volume", "100ml / 3.3 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures; ideal for damaged hair and split ends"),
      ("Treatment Time", "3 minutes"), ("Best For", "Regular at-home repair every 1–3 washes")],
     [("Fast results", "just three minutes in the shower – no long waiting time like the original No.3."),
      ("Repair plus softness", "rebuilds strength and replenishes moisture in one step."),
      ("Fits any routine", "use before your usual shampoo and conditioner every one to three washes."),
      ("For every texture", "made for straight, wavy, curly and coily hair, and safe on coloured hair.")],
     [("How is No.3 Plus different from the original No.3 Hair Perfector?", "No.3 Plus is Olaplex's upgraded formula: it works in about three minutes instead of the original's longer leave-on time and adds extra conditioning for softer, more manageable hair."),
      ("Do I apply it before or after shampoo?", "Before. Apply it to wet hair, leave for three minutes, rinse, then shampoo and condition."),
      ("Can I use it on coloured or bleached hair?", "Yes. It is colour safe and designed for all types of damage, including bleached hair.")],
     "done",
     "Barcode 0810177860273 not found on a retailer page – identity from supplier name (explicitly 'No.3 Plus'). 100ml = Lookfantastic + Bluemercury (3.3 fl oz) + Liberty/Dermstore titles. "
     "New and improved No.3, pre-shampoo, 3 minutes, wet hair, every 1–3 washes = LF + Bluemercury. Bond Building Technology = Bluemercury; avocado, shea, coconut oil in INCI = LF (avocado also Bluemercury). "
     "Reduces appearance of breakage/split ends = LF + Bluemercury. All hair types/textures, protein-free, colour safe = Bluemercury. Clinical 3X claims left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Olaplex No.4 Fine 250ml
item(HC, "0850056933575", "Olaplex No.4 Fine Bond Maintenance Shampoo 250ml", OL, "Unisex", "29.99", 5,
     "Shampoo", "250", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Fine"]},
     [OL, "Unisex", HC, "Shampoo", "No.4 Fine", "Volumising", "Fine Hair", "Bond Maintenance", "Vegan"],
     ("Olaplex No.4 Fine Bond Maintenance Shampoo 250ml – Fine Hair Volume",
      "Shop Olaplex No.4 Fine Bond Maintenance Shampoo 250ml, a vegan volumising shampoo for fine hair that strengthens and lifts at the root without stripping."),
     "A weightless volumising shampoo for fine hair that strengthens, cleanses away build-up and lifts at the root.",
     "Olaplex No.4 Fine Bond Maintenance Shampoo 250ml is a unisex volumising shampoo made for fine to medium hair. "
     "Its concentrated, ultra-light formula gently cleanses without stripping and removes build-up, which helps lift hair at the roots for fuller, bouncier volume. "
     "At the same time it reinforces the hair's bonds to strengthen, repair everyday damage and help prevent future breakage. "
     "Hydrators such as glycerin, panthenol and sodium hyaluronate keep hair soft rather than dry. The formula is vegan, colour safe and free from sulphates, silicones and parabens.",
     [keys(("Olaplex bond technology", "helps strengthen and protect fine hair against damage."),
           ("Gentle cleansers", "coconut-derived cleansing agents remove build-up without stripping."),
           ("Glycerin, panthenol and sodium hyaluronate", "lightweight hydrators for soft, manageable hair.")),
      how("Emulsify a small amount between your hands.",
          "Apply to wet hair and lather thoroughly.",
          "Rinse well and follow with No.5 Fine Bond Maintenance Conditioner. Avoid contact with eyes.")],
     [("Brand", OL), ("Product Name", "No.4 Fine Bond Maintenance Shampoo"), ("Product Type", "Volumising, strengthening shampoo"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to medium hair"),
      ("Scent", "Sparkling citrus with grapefruit zest and sugared mint"), ("Best For", "Everyday volume and strength for fine hair")],
     [("Lift that lasts", "clears away build-up so fine hair looks fuller and bouncier at the root."),
      ("Strength for delicate hair", "bond-building care helps fine hair resist breakage."),
      ("Concentrated", "a small amount lathers well, so the 250ml bottle goes a long way."),
      ("Clean and colour safe", "vegan, sulphate-free and suitable for coloured and chemically treated hair.")],
     [("How is No.4 Fine different from the regular No.4 shampoo?", "No.4 Fine is a lighter, volumising version made for fine to medium hair, focusing on lift and body as well as strength."),
      ("Is it safe for coloured hair?", "Yes. It is colour safe and suitable for chemically treated hair, and it is sulphate-free."),
      ("Which conditioner should I use with it?", "Pair it with No.5 Fine Bond Maintenance Conditioner, its lightweight volumising partner.")],
     "done",
     "Barcode 0850056933575 not found on a retailer page – identity from supplier name. 250ml = Harrods + olaplex.com + Lookfantastic/Sephora UK titles. "
     "Fine hair, volumises/lifts at root, strengthens, cleanses without stripping = olaplex.com + Harrods. Removes build-up, ultra-light concentrated = Harrods; concentrated = olaplex.com. "
     "Glycerin, panthenol, sodium hyaluronate, coconut-derived cleansers = Harrods INCI. Vegan = olaplex.com + Harrods. Colour safe, sulphate/silicone/paraben-free, citrus scent, how to use = olaplex.com. "
     "Clinical % claims left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Olaplex No.4D 250ml
item(HC, "0850018802567", "Olaplex No.4D Clean Volume Detox Dry Shampoo 250ml", OL, "Unisex", "19.49", 5,
     "Dry Shampoo", "250", "ml", "shampoo", GPC["hair-care"], {"product-form": ["Spray"]},
     [OL, "Unisex", HC, "Dry Shampoo", "No.4D", "Volume", "Oil Absorbing", "Scalp Detox", "Vegan"],
     ("Olaplex No.4D Clean Volume Detox Dry Shampoo 250ml – Oil Absorbing",
      "Shop Olaplex No.4D Clean Volume Detox Dry Shampoo 250ml, a vegan dry shampoo that absorbs oil with rice starch and adds weightless body with no residue."),
     "A weightless detox dry shampoo that soaks up oil with fine rice starch and refreshes roots without a powdery residue.",
     "Olaplex No.4D Clean Volume Detox Dry Shampoo 250ml is a unisex dry shampoo for refreshing hair between washes and adding clean, weightless body. "
     "Its ultra-fine rice starch absorbs excess oil at the roots, while rambutan seed extract helps neutralise odours and pollutants and soothe the scalp. "
     "It leaves hair looking and feeling first-day fresh without build-up or the white, powdery cast many dry shampoos leave behind, and it features Olaplex Bond Building Technology. "
     "It suits all hair types and textures, is colour safe, and is vegan and cruelty-free.",
     [keys(("Rice starch", "an ultra-fine starch that absorbs oil for airy lift."),
           ("Rambutan seed extract", "helps neutralise odour-causing pollutants and soothe the scalp."),
           ("Zeolite and bentonite", "mineral ingredients in the oil-absorbing formula.")),
      how("Shake well and section the hair.",
          "Hold the can 15–25cm (6–10 inches) from the hair and spray onto the roots.",
          "Wait 30 seconds, then massage into the scalp and style as usual.")],
     [("Brand", OL), ("Product Name", "No.4D Clean Volume Detox Dry Shampoo"), ("Product Type", "Oil-absorbing dry shampoo (aerosol)"),
      ("Volume", "250ml"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures; ideal for oily roots"),
      ("Finish", "Clean, weightless volume with no white residue"), ("Best For", "Stretching time between washes")],
     [("No chalky cast", "designed not to leave a white, powdery residue, even on darker hair."),
      ("Fresher scalp", "rambutan seed extract helps neutralise odours and pollutants."),
      ("Instant body", "fine rice starch absorbs oil and gives roots airy lift."),
      ("Vegan and cruelty-free", "a vegan formula that is also colour safe.")],
     [("Will it leave white marks on dark hair?", "It is designed not to leave a white, powdery residue. Spray from 15–25cm away, wait 30 seconds and massage it in well for the best result."),
      ("Can I use it on coloured hair?", "Yes. It is colour safe."),
      ("How is it different from No.4 shampoo?", "No.4D is a dry shampoo for refreshing hair without water between washes; No.4 Bond Maintenance is a regular shampoo used on wet hair.")],
     "done",
     "EAN 0850018802567 = Superdrug (Olaplex No.4D Clean Volume Detox Dry Shampoo 250ml). 250ml = Superdrug + Sephora CA + Lookfantastic. Absorbs oil, adds volume, no residue = Superdrug + Sephora + LF. "
     "Rice/micro starch = LF + Sephora; rambutan seed extract neutralises pollutants/odour = Sephora + LF (INCI, 'repels odour and pollutants'). Zeolite, bentonite = Sephora + LF INCI. Bond Building Technology = Sephora + Superdrug. "
     "All hair types, colour safe, vegan, cruelty-free = Sephora only. How to use = LF only (6–10 in, 30 s). fl oz left out (sold by g in US). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Olaplex No.5 250ml
item(HC, "0850018802659", "Olaplex No.5 Bond Maintenance Conditioner 250ml", OL, "Unisex", "28.99", 5,
     "Conditioner", "250", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Cream"], "conditioner-effect": ["Strengthening", "Detangling", "Shine"]},
     [OL, "Unisex", HC, "Conditioner", "No.5", "Bond Maintenance", "Strengthening", "Repair", "Colour Safe"],
     ("Olaplex No.5 Bond Maintenance Conditioner 250ml – Strengthening",
      "Shop Olaplex No.5 Bond Maintenance Conditioner 250ml, a reparative conditioner that strengthens, hydrates and reduces breakage, frizz and split ends."),
     "A concentrated reparative conditioner that strengthens hair and hydrates without heaviness for shinier, more manageable lengths.",
     "Olaplex No.5 Bond Maintenance Conditioner 250ml is a unisex daily conditioner and the partner to No.4 Bond Maintenance Shampoo. "
     "Its highly concentrated formula with patented Olaplex Bond Building Technology helps strengthen hair and reduce breakage, while nourishing and hydrating without weighing it down. "
     "Panthenol, glycerin and hydrolysed hyaluronic acid help replenish moisture, and plant oils including avocado and grape seed add softness and shine. "
     "Used regularly, it helps reduce split ends, frizz and flyaways, leaving hair shinier, healthier-looking and easier to manage.",
     [keys(("Olaplex Bond Building Technology", "patented technology that helps strengthen hair and reduce breakage."),
           ("Panthenol and glycerin", "help hydrate and soften."),
           ("Hydrolysed hyaluronic acid", "helps hair hold on to moisture."),
           ("Avocado and grape seed oils", "nourishing plant oils for softness and shine.")),
      how("After shampooing, squeeze out excess water.",
          "Apply evenly and work through the hair, focusing on mid-lengths and ends.",
          "Leave on for 1–3 minutes, then rinse thoroughly.",
          "Use as often as you condition.")],
     [("Brand", OL), ("Product Name", "No.5 Bond Maintenance Conditioner"), ("Product Type", "Reparative, strengthening conditioner"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; ideal for medium to coarse and damaged hair"),
      ("Used With", "No.4 Bond Maintenance Shampoo"), ("Best For", "Daily strengthening and hydration")],
     [("Stronger every wash", "bond-building care helps reduce breakage over time."),
      ("Smooth and manageable", "helps tame frizz, flyaways and split ends."),
      ("Hydration without weight", "nourishes and detangles without leaving hair heavy."),
      ("A little goes a long way", "the concentrated formula makes the 250ml bottle last.")],
     [("Is No.5 suitable for fine hair?", "It works on all hair types, but if your hair is fine and goes flat easily, the lighter No.5 Fine Bond Maintenance Conditioner may suit you better."),
      ("Can I use it every day?", "Yes. It is a daily conditioner – use it as often as you condition your hair."),
      ("Do I need to use No.4 shampoo with it?", "It works best as part of the No.4 and No.5 routine, but you can use it after any shampoo.")],
     "done",
     "Barcode 0850018802659 (stockfile also 0850056933612, 0896364002763) not found on a retailer page – identity from supplier name. 250ml = Harrods + Bluemercury (8.5 fl oz) + Sephora UK/LF titles. "
     "Concentrated, Bond Building Technology, hydrates without heaviness = olaplex.com + Bluemercury. Strengthens/reduces breakage = Harrods + Bluemercury. Reduces split ends, frizz, flyaways = olaplex.com + Bluemercury. "
     "Panthenol, glycerin = Harrods INCI + Bluemercury; hyaluronic acid, avocado, grape seed = Harrods + Bluemercury. All hair types = Harrods + olaplex.com (Bluemercury: medium-coarse). "
     "How to use = olaplex.com (3 min) + Bluemercury (1–3 min). Vegan/colour safe only in Bluemercury image text – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Olaplex Weightless Nourishing Mask 200ml
item(HC, "0850056933889", "Olaplex Weightless Nourishing Mask 200ml", OL, "Unisex", "32.49", 5,
     "Hair Mask", "200", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"]},
     [OL, "Unisex", HC, "Hair Mask", "Weightless", "Volume", "Fine Hair", "Hydrating", "Vegan"],
     ("Olaplex Weightless Nourishing Mask 200ml – Fine to Medium Hair",
      "Shop Olaplex Weightless Nourishing Mask 200ml, a vegan cuticle-sealing hair mask that hydrates and volumises fine to medium hair and reduces breakage."),
     "A lightweight, cuticle-sealing mask that hydrates fine hair and boosts volume and shine without weighing it down.",
     "Olaplex Weightless Nourishing Mask 200ml is a unisex hair mask made for fine to medium hair that needs moisture without heaviness. "
     "Its Biomimetic Cuticle Technology helps seal the cuticle to lock in lightweight hydration that lasts through several washes, while a Volume Boost Complex gives instant, all-day body. "
     "Hydrators such as sodium hyaluronate, polyglutamic acid, glycerin and panthenol keep hair soft, and it helps reduce breakage and add shine. "
     "It is vegan, colour safe and suitable for chemically treated hair – a lighter alternative to Olaplex's Rich Hydration Mask.",
     [keys(("Biomimetic Cuticle Technology", "helps seal the cuticle to lock in lightweight hydration."),
           ("Volume Boost Complex", "gives fine hair instant body."),
           ("Sodium hyaluronate and polyglutamic acid", "humectants that help hair hold moisture."),
           ("Glycerin and panthenol", "help soften and condition.")),
      how("After shampooing, apply generously to wet hair, focusing on mid-lengths to ends.",
          "Leave on for 3–5 minutes.",
          "Rinse well. For best results use weekly in place of conditioner.")],
     [("Brand", OL), ("Product Name", "Weightless Nourishing Mask"), ("Product Type", "Lightweight hydrating hair mask"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to medium hair, including damaged hair"),
      ("Treatment Time", "3–5 minutes"), ("Best For", "A weekly hydration and volume boost")],
     [("Moisture without the flat look", "hydrates fine hair while adding body instead of weighing it down."),
      ("Lasting softness", "lightweight hydration designed to last through multiple washes."),
      ("Instant shine", "helps hair look glossier straight after rinsing."),
      ("Quick weekly ritual", "just 3–5 minutes once a week, in place of your conditioner.")],
     [("Is it suitable for thick or coarse hair?", "It is made for fine to medium hair. For medium to coarse hair, Olaplex's Rich Hydration Mask is the richer option."),
      ("Do I still need conditioner?", "No – on the days you use it, apply the mask after shampoo in place of your conditioner."),
      ("Is it safe for coloured hair?", "Yes. It is colour safe and suitable for chemically treated hair.")],
     "done",
     "Barcode 0850056933889 not found on a retailer page – identity from supplier name. 200ml = olaplex.com + Harrods (+ LF, Superdrug, Liberty titles). "
     "Fine to medium hair, Biomimetic Cuticle Technology, hydration through 5 washes, reduces breakage, instant volume = olaplex.com + Harrods. Volume Boost Complex = olaplex.com. "
     "Sodium hyaluronate, polyglutamic acid, glycerin, panthenol = Harrods INCI. Vegan = olaplex.com + Harrods; colour safe, chemically treated, how to use = olaplex.com. "
     "Contains silicones (Harrods INCI) – no silicone-free claim made. Clinical % claims left out. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c44")
