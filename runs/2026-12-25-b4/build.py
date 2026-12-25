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
SI, SK, RX = "St. Ives", "Sunkissed", "Revox"

# ---------------------------------------------------------------- 1 St. Ives Soothing Chamomile Face Wash 200ml
item("Skincare", "8801619051825", "St. Ives Soothing Chamomile Face Wash 200ml", SI, "Unisex", "14.99", 5,
     "Face Wash", "200", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Gel"]},
     [SI, "Unisex", "Skincare", "Face Wash", "Chamomile", "Sensitive Skin", "Fragrance Free", "Oil Free"],
     ("St. Ives Soothing Chamomile Face Wash 200ml – Gentle Face Cleanser",
      "Shop St. Ives Soothing Chamomile Face Wash 200ml, a gentle, fragrance-free daily face wash with chamomile extract, made for sensitive skin types."),
     "A gentle, fragrance-free daily face wash with chamomile extract that clears away dirt and oil without upsetting sensitive skin.",
     "St. Ives Soothing Chamomile Face Wash 200ml is a unisex daily cleanser made with chamomile extract, created with sensitive skin in mind. "
     "A coin-sized amount massaged over damp skin lifts away dirt, oil and impurities, then rinses off cleanly to leave the face feeling fresh and comfortable rather than tight. "
     "The formula is oil-free, fragrance-free, paraben-free and non-comedogenic, with panthenol and vitamin E alongside the chamomile, so it is an easy everyday step morning and night.",
     [keys(("Chamomile (Anthemis nobilis) flower extract", "the calming botanical at the heart of the wash."),
           ("Panthenol", "provitamin B5, a skin-conditioning ingredient."),
           ("Vitamin E (tocopheryl acetate)", "also part of the formula."),
           ("Cocamidopropyl betaine", "a mild cleansing agent that lifts away dirt and oil.")),
      how("Squeeze a coin-sized amount onto your fingertips.",
          "Gently massage over the face in small, circular motions, working up to the hairline and around the sides of the nose.",
          "Rinse well and pat dry with a clean towel. Use morning and evening.")],
     [("Brand", SI), ("Product Name", "Soothing Chamomile Face Wash"), ("Product Type", "Daily face wash"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; suits all skin types"),
      ("Free From", "Oil, fragrance and parabens; non-comedogenic"), ("Best For", "Gentle everyday cleansing, morning and night")],
     [("Kind to sensitive skin", "a fragrance-free, dermatologist-tested formula made with sensitive skin in mind."),
      ("Clean without tightness", "removes dirt, oil and impurities and rinses away easily."),
      ("Won't clog pores", "oil-free and non-comedogenic, so it suits breakout-prone skin too."),
      ("Big 200ml tube", "plenty for twice-daily cleansing.")],
     [("Is it fragrance-free?", "Yes. It is made without added fragrance, which is why it suits sensitive skin."),
      ("Can I use it twice a day?", "Yes. It is a gentle daily cleanser for morning and evening use."),
      ("Will it remove make-up?", "It washes away dirt, oil and impurities; for heavy or waterproof make-up, use a make-up remover first.")],
     "done",
     "Name/200ml, chamomile, oil-free, dermatologist tested, paraben-free, non-comedogenic, fragrance-free, sensitive skin, how to use = St. Ives ME site + Medino. INCI (panthenol, tocopheryl acetate, cocamidopropyl betaine, Anthemis nobilis) = St. Ives site. "
     "All skin types = Medino only. No vegan/cruelty-free claim found – none made. EAN 8801619051825 (Korean prefix) not found online – check pack matches.")

# ---------------------------------------------------------------- 2 Sunkissed Flawless Grip Face Primer 24ml
item("Skincare", "5055193549282", "Sunkissed Flawless Grip Face Primer 24ml", SK, "Unisex", "13.49", 5,
     "Face Primer", "24", "ml", "face-primer", GPC["makeup"], {"product-form": ["Gel"]},
     [SK, "Unisex", "Skincare", "Face Primer", "Gripping Primer", "Niacinamide", "Vegan", "Make-Up Prep"],
     ("Sunkissed Flawless Grip Face Primer 24ml – Gripping Gel Primer",
      "Shop Sunkissed Flawless Grip Face Primer 24ml, a vegan, oil-free gel primer with niacinamide that grips make-up in place with a dewy finish."),
     "A clear, oil-free gripping gel primer with niacinamide that holds make-up in place and leaves a fresh, dewy glow.",
     "Sunkissed Flawless Grip Face Primer 24ml is a unisex translucent gel primer that preps skin before foundation and keeps make-up where you put it. "
     "Its lightweight gel spreads easily with your fingertips; give it around 30 seconds to set and it becomes the tacky, gripping base that helps foundation and concealer stay put for longer. "
     "Niacinamide sits at the heart of the formula, which hydrates skin and leaves a luminous, dewy finish rather than a flat matte one, and it is vegan, cruelty-free and made without alcohol, silicones or parabens.",
     [keys(("Niacinamide", "vitamin B3, included at 4%."),
           ("Saccharide isomerate and betaine", "hydrating ingredients that help skin feel comfortable under make-up."),
           ("Rosehip (Rosa canina) fruit extract", "a botanical extract in the formula."),
           ("PVP and film formers", "give the primer its gripping, make-up-holding feel.")),
      how("After skincare, apply a small amount evenly over the face with your fingertips.",
          "Let it set for about 30 seconds until it feels tacky.",
          "Apply foundation and make-up as usual; build or layer the primer where you need more hold.")],
     [("Brand", SK), ("Product Name", "Flawless Grip Face Primer"), ("Product Type", "Gripping gel face primer"),
      ("Volume", "24ml / 0.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Texture", "Oil-free translucent gel, dewy finish"), ("Best For", "Long days, nights out and events, all year round")],
     [("Make-up that stays put", "a gripping base that helps foundation hold for longer."),
      ("Glow, not shine", "a fresh, dewy finish that keeps skin looking alive."),
      ("Skin-friendly prep", "4% niacinamide and hydrating ingredients in an oil-free gel."),
      ("Vegan and cruelty-free", "made without alcohol, silicones, parabens or animal-derived ingredients.")],
     [("Is it silicone-free?", "Yes. It is a water-based gel formulated without silicones, alcohol, parabens, phthalates or sulphates."),
      ("Will it make my skin look shiny?", "It gives a dewy, luminous finish. If you prefer a matte look, apply a thin layer and set with powder."),
      ("Do I wait before applying foundation?", "Yes, let it set for about 30 seconds so it turns tacky and can grip your make-up.")],
     "done",
     "EAN 5055193549282 + 24ml + INCI (niacinamide, saccharide isomerate, betaine, Rosa canina, PVP, CI 16255) + vegan = Superdrug. Vegan, cruelty-free, gripping technology, lightweight, glow, without alcohol/parabens/phthalates/silicone/sulphates = Cosmetify. "
     "Oil-free translucent gel, 4% niacinamide, dewy finish, all skin types, 30-second set = The Range. Supplier lists it as Skincare / Face Serum; filed under Skincare with the Face Primers taxonomy. Superdrug: no longer available online.")

# ---------------------------------------------------------------- 3 Sunkissed Hydrating Face Mist 100ml
item("Skincare", "5055193544362", "Sunkissed Hydrating Face Mist 100ml", SK, "Unisex", "12.99", 5,
     "Face Mist", "100", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Spray"]},
     [SK, "Unisex", "Skincare", "Face Mist", "Hydrating", "Hyaluronic Acid", "Vitamin E", "Vegan"],
     ("Sunkissed Hydrating Face Mist 100ml – Hydrating Facial Spray",
      "Shop Sunkissed Hydrating Face Mist 100ml, a vegan facial spray with hyaluronic acid and vitamin E for an instant burst of moisture and soft glow."),
     "A light, refreshing facial spray with hyaluronic acid and vitamin E that gives skin an instant drink of moisture and a soft glow.",
     "Sunkissed Hydrating Face Mist 100ml is a unisex hydrating facial spray from the British self-tan and beauty brand, made to refresh skin in seconds. "
     "A few spritzes over the face settle into a fine veil of moisture that absorbs within about 30 seconds, leaving skin feeling comfortable and looking softly luminous. "
     "Use it before moisturiser as a hydrating prep step, or mist it over make-up through the day to refresh your look; the vegan formula is enriched with hyaluronic acid and vitamin E and is over 95% naturally derived.",
     [keys(("Hyaluronic acid", "helps skin draw in and hold on to moisture."),
           ("Vitamin E", "a skin-conditioning antioxidant."),
           ("95% naturally derived formula", "a vegan mist made without alcohol, parabens, silicones or sulphates.")),
      how("Close your eyes and hold the bottle 20–25cm from your face.",
          "Spritz 2–3 times and allow about 30 seconds to absorb.",
          "Use before moisturiser, or throughout the day over make-up whenever skin needs a refresh.")],
     [("Brand", SK), ("Product Name", "Hydrating Face Mist"), ("Product Type", "Hydrating facial spray"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Texture", "Fine mist"), ("Best For", "Quick hydration at home, at work and on the go, all year round")],
     [("Instant moisture boost", "hyaluronic acid gives thirsty skin a quick drink."),
      ("Refreshes make-up", "mist over your base to revive it through the day."),
      ("Travel-friendly", "a 100ml bottle that slips into a handbag or gym bag."),
      ("Vegan and cruelty-free", "over 95% naturally derived and free from alcohol and parabens.")],
     [("Can I use it over make-up?", "Yes. Spritz it over make-up with your eyes closed to refresh skin and your look through the day."),
      ("Is it suitable for sensitive skin?", "It is described as suitable for all skin types, including sensitive, and is alcohol-free. Patch test first if you are unsure."),
      ("Should I use it before or after moisturiser?", "Use it before moisturiser as a hydrating first layer, then reapply whenever you like during the day.")],
     "done",
     "EAN 5055193544362 + 100ml + lightweight hydrating spray, glow, all skin types incl. sensitive, how to use, over 95% naturally derived, vegan, sets/refreshes make-up = Superdrug. "
     "Vegan, cruelty-free, without alcohol/parabens/phthalates/silicone/sulphates = Cosmetify. Hyaluronic acid + vitamin E, 95% natural vegan = The Range. No INCI found. Superdrug: no longer available online.")

# ---------------------------------------------------------------- 4 Revox B77 Plex Step 1 Bond Multiply Formula 260ml
item("Haircare", "5060565105904", "Revox B77 Plex Step 1 Bond Multiply Formula 260ml", RX, "Unisex", "32.99", 5,
     "Hair Treatment", "260", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [RX, "Unisex", "Haircare", "Hair Treatment", "B77 Plex", "Bond Repair", "Colour Treated Hair", "Vegan"],
     ("Revox B77 Plex Step 1 Bond Multiply Formula 260ml – Bond Treatment",
      "Shop Revox B77 Plex Step 1 Bond Multiply Formula 260ml, a vegan bond treatment added to colour, lightener or relaxer to protect hair during service."),
     "A concentrated bond-protecting additive that mixes into colour, lightener or relaxer to help hair come through chemical services stronger.",
     "Revox B77 Plex Step 1 Bond Multiply Formula 260ml is a unisex, professional-style hair treatment and the first step of the B77 Plex bond system. "
     "Rather than being used on its own, it is mixed straight into hair colour, lightener, relaxer or straightener, where it works during processing to diminish the damage these chemical services can cause. "
     "After rinsing, strands are left feeling notably stronger, ready for Step 2 Bond Perfect Formula. The lightweight, water-based formula is colour-safe and suitable for all hair types, and it is vegan, cruelty-free and free from oils, alcohol, silicones and gluten.",
     [keys(("Hydroxypropylgluconamide", "a bond-supporting active at the core of the Plex system."),
           ("Hydroxypropylammonium gluconate", "works alongside it to help protect hair during chemical treatments."),
           ("Water-based formula", "oil-, alcohol-, silicone- and gluten-free, with a pH of 4.5–5.")),
      how("Mix 5–6ml into 30–60ml of hair colour or relaxer, or into 30–60g of lightener; use 10–12ml with 120ml of straightener. Never add more than 15ml to one mixture.",
          "Apply and process the colour, lightener or relaxer as normal.",
          "Rinse thoroughly (shampoo if using lightener) and towel-dry.",
          "Follow with a generous amount of Revox B77 Plex Step 2 Bond Perfect Formula.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 1 Bond Multiply Formula"), ("Product Type", "Bond-protecting additive for chemical services"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; colour-treated, lightened and chemically treated hair"),
      ("When to Use", "During every colour, lightening, relaxing or straightening service"), ("Best For", "Protecting hair during at-home or salon colour")],
     [("Protection where it matters", "works inside the colour or lightener, right when hair is most at risk."),
      ("Stronger-feeling strands", "hair feels notably stronger after the service."),
      ("Colour-safe", "designed to sit alongside colour, lightener, relaxer and straightener."),
      ("Big 260ml bottle", "enough for many services; vegan and cruelty-free.")],
     [("Can I use Step 1 on its own?", "No. It is designed to be mixed into a chemical service such as colour or lightener, and then followed by Step 2 Bond Perfect Formula."),
      ("How much should I add to my colour?", "Usually 5–6ml to 30–60ml of colour or relaxer (or 30–60g of lightener), and never more than 15ml in any one mixture."),
      ("Is it suitable for blonde or bleached hair?", "Yes. It can be added to lightener, which is where hair is most prone to damage.")],
     "done",
     "Name/260ml, mixing ratios, max 15ml, rinse + Step 2, INCI (hydroxypropylgluconamide, hydroxypropylammonium gluconate), colour-safe/all hair types, vegan/cruelty-free/oil/alcohol/silicone/gluten free, pH 4.5–5 = revoxb77.com. "
     "Reduces damage during chemical treatments, lightweight water-based, rinse-off, vegan = Notino; strands notably stronger = Cosmetify. Formula contains colourants CI 16255/19140 (not mentioned). EAN only seen in a Notino image URL.")

# ---------------------------------------------------------------- 5 Revox B77 Plex Step 2 Bond Perfect Formula 260ml
item("Haircare", "5060565105911", "Revox B77 Plex Step 2 Bond Perfect Formula 260ml", RX, "Unisex", "18.49", 5,
     "Hair Treatment", "260", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [RX, "Unisex", "Haircare", "Hair Treatment", "B77 Plex", "Bond Repair", "Jojoba Oil", "Vegan"],
     ("Revox B77 Plex Step 2 Bond Perfect Formula 260ml – Bond Treatment",
      "Shop Revox B77 Plex Step 2 Bond Perfect Formula 260ml, a vegan after-colour treatment with jojoba oil and panthenol to restore weakened hair."),
     "An intensively restoring after-colour treatment with jojoba oil and panthenol that helps weakened hair recover from chemical services.",
     "Revox B77 Plex Step 2 Bond Perfect Formula 260ml is a unisex hair treatment and the second step of the B77 Plex bond system, used straight after a colour, lightening, relaxing or straightening service. "
     "Applied generously to towel-dried hair from roots to ends and left for ten minutes, it works to repair weakened hair from within, protect it from further damage and prepare it for styling. "
     "The same bond-supporting actives as Step 1 are joined by jojoba oil and panthenol for a softer, more manageable feel, and the formula is vegan, cruelty-free and free from alcohol, silicones and gluten.",
     [keys(("Hydroxypropylgluconamide and hydroxypropylammonium gluconate", "the bond-supporting actives of the Plex system."),
           ("Jojoba seed oil", "a nourishing oil for softness."),
           ("Panthenol (provitamin B5)", "a conditioning ingredient for more manageable hair.")),
      how("After the chemical service mixed with Step 1, rinse it out (shampoo if you used lightener).",
          "Apply a generous amount to towel-dried hair, from roots to ends.",
          "Leave for 10 minutes, then shampoo and condition – ideally with Revox B77 Plex Bond Care Shampoo and Conditioner.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 2 Bond Perfect Formula"), ("Product Type", "Rinse-off bond treatment, after chemical service"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types; colour-treated and chemically treated hair"),
      ("When to Use", "Straight after colouring, lightening, relaxing or straightening"), ("Best For", "Restoring hair after at-home or salon colour")],
     [("Completes the Plex service", "the natural partner to Step 1 for bond care after colour."),
      ("Repairs from within", "helps weakened hair recover and protects it from further damage."),
      ("Softer, easier styling", "jojoba oil and panthenol leave hair ready to style."),
      ("Vegan and cruelty-free", "a generous 260ml bottle, free from alcohol and silicones.")],
     [("Do I need Step 1 to use Step 2?", "It is designed as the follow-up to Step 1 Bond Multiply Formula after a chemical service, so the two work best together."),
      ("How long do I leave it on?", "Leave it on towel-dried hair for 10 minutes, then shampoo and condition."),
      ("Is it a leave-in?", "No. It is rinsed out: after 10 minutes, shampoo and condition as usual.")],
     "done",
     "Name/260ml, after chemical service, how to use (generous, roots to ends, 10 min, then shampoo + condition), key ingredients + INCI (jojoba, panthenol, hydroxypropylgluconamide), all hair types, vegan/cruelty-free/alcohol/silicone/gluten free = revoxb77.com. "
     "'Repair weakened hair from within', same how-to, professional product = Lyko; bond rebuilding + styling prep + cruelty-free = Cosmetify. EAN 5060565105911 not found online. Formula contains fragrance.")

# ---------------------------------------------------------------- 6 Revox B77 Plex Step 3 Hair Perfecting Treatment 260ml
item("Haircare", "5060565104914", "Revox B77 Plex Step 3 Hair Perfecting Treatment 260ml", RX, "Unisex", "19.99", 5,
     "Hair Treatment", "260", "ml", "hair-mask", GPC["hair-care"], {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged", "Colored"]},
     [RX, "Unisex", "Haircare", "Hair Treatment", "Pre-Shampoo Treatment", "B77 Plex", "Keratin", "Damaged Hair"],
     ("Revox B77 Plex Step 3 Hair Perfecting Treatment 260ml – Hair Treatment",
      "Shop Revox B77 Plex Step 3 Hair Perfecting Treatment 260ml, an at-home pre-wash treatment with keratin, collagen and coconut oil for damaged hair."),
     "A rich pre-shampoo treatment with keratin, collagen and nourishing oils that helps replenish damaged, colour-treated hair from the inside out.",
     "Revox B77 Plex Step 3 Hair Perfecting Treatment 260ml is a unisex, concentrated at-home treatment and the third step of the B77 Plex system, made to keep colour-treated and damaged hair in good condition between services. "
     "It goes on before shampoo: smoothed generously through damp, towel-dried hair and left for 15–20 minutes, it saturates each strand before being rinsed away. "
     "Hydrolysed keratin and collagen amino acids work alongside castor and coconut oils to leave dry, damaged hair feeling smoother and more resilient, with more of its natural shine.",
     [keys(("Hydrolysed keratin", "a protein that helps reinforce damaged lengths."),
           ("Collagen amino acids", "a conditioning complex in the formula."),
           ("Castor and coconut oils", "nourishing oils for smoother, shinier-looking hair.")),
      how("Use before shampoo, 1–3 times a week.",
          "Apply a generous amount to damp, towel-dried hair from roots to ends, combing or finger-working it through until evenly saturated.",
          "Leave for 15–20 minutes, rinse thoroughly, then shampoo and condition as usual – ideally with Revox B77 Plex Bond Care Shampoo and Conditioner.")],
     [("Brand", "Revox B77"), ("Product Name", "Plex Step 3 Hair Perfecting Treatment"), ("Product Type", "Pre-shampoo hair treatment"),
      ("Volume", "260ml / 8.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, damaged and colour-treated hair"),
      ("When to Use", "At home, before shampoo, 1–3 times a week"), ("Best For", "Keeping coloured hair in shape between salon visits")],
     [("Salon-style care at home", "the at-home step of the B77 Plex system."),
      ("Smoother, stronger-feeling hair", "keratin and collagen amino acids for damaged lengths."),
      ("Natural shine", "castor and coconut oils help bring back softness and gloss."),
      ("Lasts for weeks", "a generous 260ml size, used 1–3 times a week.")],
     [("Do I need Steps 1 and 2 to use it?", "No. Step 3 is the at-home treatment and can be used on its own between colour services, before your usual shampoo."),
      ("How often should I use it?", "Use it 1–3 times a week, depending on how damaged your hair feels."),
      ("Do I apply it to wet or dry hair?", "Apply it to damp, towel-dried hair before shampooing, leave it for 15–20 minutes, then rinse.")],
     "done",
     "Name/260ml, at-home concentrated product, replenish damaged/colour-treated hair from inside out, how to use (pre-shampoo, 1–3x week, damp towel-dried, 15–20 min) = Lyko + Apotea (+ EAN in Apotea). Keratin, collagen, castor + coconut oil = Cosmetify + Apotea INCI; smooth/resilient/shine = Cosmetify. "
     "Cosmetify says apply to dry hair 1–2x week – manufacturer wording used. Cosmetify hair-growth/thinning claim left out. Cruelty-free only on Cosmetify and no vegan claim – none made. Can be used alone (no source says it needs Steps 1–2).")

# ---------------------------------------------------------------- 7 Hackett London Essential Body Spray 150ml
item("Bath & Body", "8436581948004", "Hackett London Essential Body Spray 150ml", "Hackett London", "Men", "14.99", 5,
     "Body Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [ "Hackett London", "Men", "Bath & Body", "Body Spray", "Essential", "Men's Body Spray", "Woody Aromatic"],
     ("Hackett London Essential Body Spray 150ml – Men's Woody Aromatic",
      "Shop Hackett London Essential Body Spray 150ml for men. A light, woody aromatic body spray with fresh citrus and warm woods. Free UK delivery over £40."),
     "A fresh, woody aromatic body spray for men that pairs bright citrus with an aromatic heart and warm woods.",
     "Hackett London Essential Body Spray 150ml is a men's body spray carrying the character of Hackett's Essential scent, made for a light, all-over refresh. "
     "It opens with a clean burst of citrus, moves into an aromatic heart, then settles into a warm, woody finish – a subtle, easy-going scent that suits the brand's relaxed British tailoring. "
     "Spray it over the chest and neck after a shower or whenever you need a lift, or wear it as a lighter companion to Hackett London Essential Eau de Parfum.",
     [("Scent", kd([("Opening", "Fresh citrus"), ("Heart", "Aromatic"), ("Finish", "Warm woods")])),
      how("Shake well and hold the can about 15cm from the body.",
          "Spray over the chest, neck and underarms after showering or whenever you want to freshen up.",
          "Avoid the eyes and broken or irritated skin; use in a well-ventilated area and keep away from heat and flames.")],
     [("Brand", "Hackett London"), ("Product Name", "Essential Body Spray"), ("Product Type", "Men's body spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Fresh"),
      ("Best For", "Everyday freshness, the office and the gym bag, all year round")],
     [("Light and wearable", "a subtle scent that never overpowers."),
      ("Quick refresh", "an all-over spritz after the shower or the gym."),
      ("Pairs with the fragrance", "a lighter way to wear Essential alongside the Eau de Parfum."),
      ("Easy gift", "an affordable present from a classic British menswear brand.")],
     [("What does Hackett Essential Body Spray smell like?", "Fresh and clean at first, with citrus, then aromatic, drying down to warm woods – polished but relaxed."),
      ("Is it an antiperspirant?", "No. It is a body spray that fragrances and freshens; no antiperspirant claim is made."),
      ("Can I wear it with the Eau de Parfum?", "Yes. Spray it after the shower, then add Hackett London Essential Eau de Parfum for a fuller, longer-lasting scent.")],
     "done",
     "EAN 8436581948004 + 150ml + men + citrus top / aromatic heart / woody base, woody-aromatic, lightweight/subtle, how to use = Superdrug. Cosmetify: citrus, woody, fresh, musk; men. "
     "Tata CLiQ full pyramid (pink pepper, coriander, cypress, bergamot / lavender, geranium, nutmeg, pineapple / amber, tonka, oak, patchouli, leather) not confirmed by a 2nd source – left out; only agreed accords (citrus, aromatic, woods) shown. Filed under deodorant category like earlier body sprays.")

# ---------------------------------------------------------------- 8 Hollister Wave 2 For Him Hair & Body Wash 100ml (needs-review)
item("Bath & Body", "0085715262066", "Hollister Wave 2 For Him Hair & Body Wash 100ml", "Hollister", "Men", "13.99", 4,
     "Body Wash", "100", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     ["Hollister", "Men", "Bath & Body", "Hair & Body Wash", "Wave 2", "2-in-1", "Shower Gel"],
     ("Hollister Wave 2 For Him Hair & Body Wash 100ml – Men's 2-in-1",
      "Shop Hollister Wave 2 For Him Hair & Body Wash 100ml, a 2-in-1 men's cleanser for hair and body, scented with Hollister's Wave 2 For Him fragrance."),
     "A handy 2-in-1 hair and body wash for men, scented with Hollister's Wave 2 For Him and made for quick, everyday showers.",
     "Hollister Wave 2 For Him Hair & Body Wash 100ml is a men's 2-in-1 cleanser that takes care of hair and body in one easy step. "
     "Worked into a lather on wet hair and skin, it cleanses and rinses away cleanly, leaving behind the masculine scent of Wave 2 For Him, which lingers after you step out of the shower. "
     "The compact 100ml size makes it ideal for travel, the gym bag, or layering with the matching Wave 2 For Him fragrance.",
     [how("Wet hair and body.",
          "Apply a small amount and work up a lather, massaging into the scalp and skin.",
          "Rinse thoroughly.")],
     [("Brand", "Hollister"), ("Product Name", "Wave 2 For Him Hair & Body Wash"), ("Product Type", "2-in-1 hair and body wash"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Men"), ("Scent", "Wave 2 For Him"),
      ("Best For", "Everyday showers, travel and the gym bag")],
     [("Two jobs, one bottle", "washes hair and body in a single step."),
      ("Scent that stays", "the Wave 2 For Him fragrance lingers after rinsing."),
      ("Travel-ready size", "100ml fits a wash bag or carry-on."),
      ("Great for layering", "pairs with Wave 2 For Him fragrance.")],
     [("Can I use it on my hair as well as my body?", "Yes. It is a 2-in-1 wash for both hair and body."),
      ("Is it travel friendly?", "Yes. The 100ml bottle is a handy size for travel and the gym."),
      ("Is it a good gift?", "Yes, it is an easy add-on present for anyone who wears Hollister Wave 2 For Him.")],
     "needs-review",
     "Only one source found for the wash: Cosmetify (name, 100ml, 2-in-1 hair + body, masculine scent lasts after rinsing, how to use). Notino + FragranceNet only list Wave 2 EDT/EDP, not the wash. "
     "EAN 0085715262066 not found online. No notes, ingredients or vegan claim – description kept general. Check pack.")

# ---------------------------------------------------------------- 9 Iceberg Since 1974 Body Lotion 200ml
item("Bath & Body", "8002135151772", "Iceberg Since 1974 Body Lotion 200ml", "Iceberg", "Women", "13.49", 5,
     "Body Lotion", "200", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Lotion"]},
     ["Iceberg", "Women", "Bath & Body", "Body Lotion", "Since 1974", "Scented Body Lotion", "Moisturiser"],
     ("Iceberg Since 1974 Body Lotion 200ml – Women's Perfumed Body Lotion",
      "Shop Iceberg Since 1974 Body Lotion 200ml for her, a lightweight, fast-absorbing perfumed body lotion for women in the scent of Since 1974 for Her."),
     "A lightweight, fast-absorbing perfumed body lotion that leaves skin soft and softly scented with Iceberg Since 1974 for Her.",
     "Iceberg Since 1974 Body Lotion 200ml is a women's perfumed body lotion that matches the Since 1974 for Her fragrance. "
     "Massaged into clean, slightly damp skin after a shower, its light texture absorbs quickly without a greasy finish, easing that post-shower tight feeling and helping skin stay moisturised. "
     "It leaves a soft veil of the fragrance on the skin, so it works beautifully on its own or layered under the Eau de Parfum for a longer-lasting scent.",
     [how("Apply to clean, slightly damp skin, morning and/or evening.",
          "Massage in circular motions over arms, legs, body and hands, paying extra attention to elbows, knees and heels.",
          "Let it absorb before dressing. For external use only.")],
     [("Brand", "Iceberg"), ("Product Name", "Since 1974 Body Lotion (for Her)"), ("Product Type", "Perfumed body lotion"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Scent", "Since 1974 for Her"),
      ("Texture", "Lightweight, fast-absorbing, non-greasy"), ("Best For", "Daily body care and fragrance layering, all year round")],
     [("Soft, comfortable skin", "relieves post-shower tightness and helps keep skin moisturised."),
      ("No greasy feel", "absorbs quickly, so you can dress straight away."),
      ("Fragrance layering", "builds the Since 1974 for Her scent under the perfume."),
      ("Lovely gift", "an affordable treat for fans of Iceberg.")],
     [("Does it smell like the perfume?", "Yes. It is scented to match Iceberg Since 1974 for Her, so it is ideal for layering."),
      ("Is it greasy?", "No. It has a lightweight texture that absorbs quickly with a non-greasy finish."),
      ("When is the best time to apply it?", "Straight after a shower on slightly damp skin, morning or evening, when skin absorbs moisture best.")],
     "done",
     "EAN 8002135151772 + 200ml + matches Since 1974 for Her + lightweight, fast-absorbing, non-greasy, moisture barrier/post-shower tightness, how to use = Superdrug. 'For Her', modern woman, lightweight, quick absorbing, no greasy residue = Cosmetify; Women + 6.7oz = Sensa Beauty. "
     "Scent descriptor 'floral woody musk' only on Superdrug – left out. No ingredients found.")

# ---------------------------------------------------------------- 10 Isntree Hyaluronic Acid Aqua Gel Cream 100ml
item("Skincare", "8809686383566", "Isntree Hyaluronic Acid Aqua Gel Cream 100ml", "Isntree", "Unisex", "21.99", 4,
     "Face Cream", "100", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     ["Isntree", "Unisex", "Skincare", "Moisturiser", "Gel Cream", "Hyaluronic Acid", "Korean Skincare", "Oily Skin"],
     ("Isntree Hyaluronic Acid Aqua Gel Cream 100ml – Gel Moisturiser",
      "Shop Isntree Hyaluronic Acid Aqua Gel Cream 100ml, a lightweight Korean gel moisturiser with five hyaluronic acids for oily and combination skin."),
     "A lightweight, watery gel cream that floods skin with moisture using five types of hyaluronic acid.",
     "Isntree Hyaluronic Acid Aqua Gel Cream 100ml is a unisex Korean gel moisturiser, especially suited to oily and combination skin that wants hydration without heaviness. "
     "The watery gel texture melts in quickly and leaves a fresh, non-greasy finish, so skin feels plump and soft rather than coated. "
     "Five concentrated hyaluronic acids of different molecule sizes deliver layered hydration, while olive-derived squalene, sodium PCA and centella asiatica help keep dryness away and skin feeling calm; it is dermatologically tested.",
     [keys(("Five hyaluronic acids", "different molecule sizes for multi-level hydration."),
           ("Squalene from olive oil", "helps refine the feel of skin texture."),
           ("Sodium PCA", "a humectant that helps prevent dryness."),
           ("Centella asiatica extract", "a soothing Korean-skincare favourite.")),
      how("Use as the last step of your routine, after toner and serum.",
          "Take a moderate amount and spread it over the whole face.",
          "Pat gently until absorbed; use morning and evening.")],
     [("Brand", "Isntree"), ("Product Name", "Hyaluronic Acid Aqua Gel Cream"), ("Product Type", "Gel face moisturiser"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily and combination skin; suits all skin types"),
      ("Texture", "Lightweight, non-greasy gel cream"), ("Best For", "Daily hydration, especially in warm weather and for oily skin")],
     [("Hydration without heaviness", "a water-light gel that never feels greasy."),
      ("Layered moisture", "five hyaluronic acids hydrate at different levels."),
      ("Calm, comfortable skin", "centella asiatica and sodium PCA help keep skin soothed and supple."),
      ("Generous 100ml size", "plenty for morning and evening use.")],
     [("Is it good for oily skin?", "Yes. Its light, non-greasy gel texture is made especially for oily and combination skin."),
      ("Can I use it under make-up?", "Yes. It absorbs quickly, so you can follow with SPF and make-up in the morning."),
      ("Will it be enough for dry skin?", "It gives plenty of hydration, but very dry skin may want a richer cream on top, especially in winter.")],
     "done",
     "Name/100ml, five hyaluronic acids, squalene from olive oil, sodium PCA, dermatologically tested, gel texture, oily/combination (spec: all skin types), how to use = DODO Skin (SKU 8809686383566). "
     "Five HAs, centella, sodium PCA, lightweight non-greasy, oily/combination/normal/sensitive, last-step how-to = StyleKorean; LookFantastic (summary) agrees on 5 HAs, olive squalene, centella. "
     "Supplier files it in the Bath and Body tab; listed as Skincare (face moisturiser). No vegan/cruelty-free claim – none made.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-25-b4")
