import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e37"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MC, MX, SK = "Medicube", "Mixsoon", GPC["skin-care"]
BEAN_FERMENTS = "Lactobacillus/soybean ferment extract, with pomegranate, barley seed and pear juice ferments"

# ---------------------------------------------------------------- 1 Medicube Triple Collagen Cream 4.0 50ml
item("Skincare", "8800256114313", "Medicube Triple Collagen Cream 4.0 50ml", MC, "Unisex", "24.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [MC, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Collagen", "Niacinamide", "Firming", "Korean Skincare"],
     ("Medicube Triple Collagen Cream 4.0 50ml – Firming Face Cream",
      "Shop Medicube Triple Collagen Cream 4.0 50ml, a firming moisturiser with collagen and niacinamide for plump, hydrated skin. Free UK delivery over £40."),
     "A rich Korean collagen cream that hydrates, plumps and helps skin feel firmer and more resilient.",
     "Medicube Triple Collagen Cream 4.0 50ml is a unisex face moisturiser from the Korean brand's Triple Collagen line, made to support elasticity and firmness. "
     "Collagen and niacinamide sit at the heart of the formula, cushioned by nourishing emollients, so skin feels hydrated, plumper and smoother. "
     "Used as the final step of your routine, it seals in the layers beneath and leaves a soft, healthy-looking radiance. "
     "It suits all skin types and is particularly appreciated by those with maturing skin.",
     [keys(("Collagen", "the signature ingredient of the Triple Collagen range, for skin that feels plumper and more supple."),
           ("Niacinamide", "helps even the look of skin tone and supports a radiant, refined-looking complexion."),
           ("Nourishing emollients", "including squalane and shea butter, which soften and help lock in moisture.")),
      how("Use as the last step of your skincare routine.",
          "Scoop out a small amount and apply evenly to the face.",
          "Spread gently from the centre of the face outwards until absorbed.")],
     [("Brand", MC), ("Product Name", "Triple Collagen Cream 4.0"), ("Product Type", "Firming face cream / moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially maturing skin"),
      ("Key Ingredients", "Collagen, niacinamide, squalane, shea butter"), ("Best For", "Daily hydration and firmer-feeling skin")],
     [("Firmness-focused", "made to support elasticity so skin feels bouncier and more resilient."),
      ("Hydration that lasts", "a rich cream finish that keeps skin comfortable through the day or night."),
      ("Simple final step", "one cream to seal your routine – no extra steps needed."),
      ("K-beauty favourite", "from Medicube's popular collagen line, a smart pick for anyone building a Korean routine.")],
     [("Is the Triple Collagen Cream suitable for sensitive skin?", "It is designed for all skin types and is described as gentle, but as with any new skincare, patch test first if your skin is reactive."),
      ("Where does it go in my routine?", "Apply it as the final step after toner and serum – for example the Triple Collagen Toner and Serum from the same range – to seal in moisture."),
      ("Can I use it under make-up?", "Yes. Let it absorb for a minute or two before applying base make-up; some users also mix a little into foundation for a smoother finish.")],
     "done",
     "No retailer page found showing EAN 8800256114313 (web search gives no hits); identified by name/size match with supplier. 50ml + Triple Collagen Cream 4.0 = Beauty Bay + M&S + Lookfantastic + Cult Beauty titles. "
     "Collagen + niacinamide + nourishing oils/emollients = M&S + Beauty Bay (BB INCI: hyaluronic acid, hydrolysed elastin, adenosine, squalane, shea butter). Firmness/elasticity/hydration = M&S + BB. "
     "All skin types, esp. mature = M&S; gentle for sensitive = BB. How to use (last step, spread centre outwards, mix with base make-up) = BB only; M&S gives no directions. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Medicube Zero Pore Peel Pad 8 Pads
item("Skincare", "8800289475405", "Medicube Zero Pore Peel Pad 8 Pads", MC, "Unisex", "23.99", 5,
     "Face Pads", "", "", "face-mask", SK, {},
     [MC, "Unisex", "Skincare", "Exfoliating Pads", "Peel Pad", "Zero Pore", "AHA", "Pore Care", "Korean Skincare"],
     ("Medicube Zero Pore Peel Pad 8 Pads – AHA Exfoliating Pads",
      "Shop Medicube Zero Pore Peel Pad, 8 double-sided AHA exfoliating pads with centella that buff away dead skin and excess oil. Free UK delivery over £40."),
     "Double-sided AHA peel pads that buff away dead skin cells and excess oil for smoother, clearer-looking pores.",
     "Medicube Zero Pore Peel Pad is a unisex pack of 8 pre-soaked exfoliating pads from the brand's Zero Pore range, designed for oily, combination and congestion-prone skin. "
     "Each pad pairs a soft cotton side for gently lifting away dead skin and impurities with an ultra-fine textured side for polishing curved areas such as the nose and chin. "
     "A naturally derived AHA does the exfoliating work, while centella asiatica and panthenol help keep skin comfortable. "
     "There is no rinsing: simply buff, let the essence absorb, and carry on with your routine.",
     [keys(("Naturally derived AHA", "a gentle acid exfoliant that helps loosen dead skin cells and smooth texture."),
           ("Centella asiatica extract", "a well-known soothing botanical in Korean skincare."),
           ("Panthenol", "helps support moisture and the skin barrier after exfoliation.")),
      how("Use 1–2 times a week on cleansed, dry skin, ideally in the evening.",
          "Buff gently over the face with the cotton side, then use the textured side on areas such as the nose and chin. It can also be used on elbows and heels.",
          "Use light pressure and do not scrub. Do not rinse – let it absorb, then follow with moisturiser.",
          "Wear sunscreen the next day.")],
     [("Brand", MC), ("Product Name", "Zero Pore Peel Pad"), ("Product Type", "Double-sided AHA exfoliating pads"),
      ("Contents", "8 pads"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and congestion-prone skin"),
      ("Key Ingredients", "Naturally derived AHA, centella asiatica, panthenol"), ("Best For", "Weekly exfoliation and pore care")],
     [("Two textures, one pad", "a cotton side for overall exfoliation and a fine side for stubborn areas around the nose and chin."),
      ("No-rinse ease", "buff, absorb and move on – ideal for a quick weekly reset."),
      ("Face and body", "also handy for rough spots such as elbows and heels."),
      ("Try-size pack", "8 pads is a convenient way to try Zero Pore exfoliation or take it on holiday.")],
     [("How often should I use the Zero Pore Peel Pad?", "Start with once or twice a week and only increase if your skin tolerates it well. Avoid using it on the same night as other strong exfoliants."),
      ("Is it suitable for sensitive skin?", "It is mainly designed for oily and combination skin. If your skin is sensitive, patch test first, use light pressure and never scrub."),
      ("Do I need to rinse after using the pad?", "No. Let the essence absorb into the skin, then apply your moisturiser – and use sunscreen the following morning.")],
     "done",
     "No retailer page found showing EAN 8800289475405; identified by name/pack match with supplier. 8 pads = medicube.us (Zero Pore Peeling Pads 8ea) + Saranghae CH + Kiokii titles. "
     "Naturally derived AHA + centella + panthenol (INCI) = medicube.us + Saranghae. Double-sided cotton/microfibre = medicube.us; oily/combination/problem skin = both. "
     "1-2x a week, cheeks/nose/elbows/heels, no rinse = medicube.us + Saranghae; evening use + SPF next day = Saranghae; patch test/light pressure = medicube.us. "
     "INCI contains citrus peel oils, lavender oil and alcohol denat. (Saranghae + medicube.us) – not called fragrance-free. Taxonomy Skin Care Masks & Peels (no pad category). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Mixsoon Bean Balancing Ampoule Mist 100ml
item("Skincare", "8809732914560", "Mixsoon Bean Balancing Ampoule Mist 100ml", MX, "Unisex", "26.49", 5,
     "Face Mist", "100", "ml", "face-toner", SK, {"product-form": ["Spray"]},
     [MX, "Unisex", "Skincare", "Face Mist", "Bean", "Fermented", "Niacinamide", "Hydrating", "Korean Skincare"],
     ("Mixsoon Bean Balancing Ampoule Mist 100ml – Hydrating Face Mist",
      "Shop Mixsoon Bean Balancing Ampoule Mist 100ml, a two-phase face mist with soybean ferment, oils and niacinamide for dewy skin. Free UK delivery over £40."),
     "A dewy two-phase face mist where fermented soybean meets light plant oils for instant moisture and glow.",
     "Mixsoon Bean Balancing Ampoule Mist 100ml is a unisex hydrating mist from the Korean brand's fermented Bean range, suitable for all skin types. "
     "It combines a serum layer and an oil layer in one bottle: shaken together, the serum delivers hydration while the soybean, jojoba and sunflower seed oils help hold moisture in. "
     "Soybean ferment extract leads the formula alongside niacinamide, hyaluronic acid and centella asiatica, reviving dull, dehydrated skin with a fresh, balanced radiance. "
     "Mist it on after toning, or whenever skin feels tight during the day.",
     [keys(("Soybean ferment extract", "the star of Mixsoon's Bean range, for nourished, balanced-feeling skin."),
           ("Soybean, jojoba and sunflower seed oils", "form a light oil layer that helps seal in moisture."),
           ("Niacinamide and hyaluronic acid", "hydrate and help skin look brighter and more even."),
           ("Centella asiatica extract", "a calming botanical favourite in Korean skincare.")),
      how("Shake well to mix the two layers.",
          "Hold about 20cm from the face and mist evenly after cleansing and toning.",
          "Gently pat into the skin with your fingertips. Reapply through the day as needed.")],
     [("Brand", MX), ("Product Name", "Bean Balancing Ampoule Mist"), ("Product Type", "Two-phase hydrating face mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, dehydrated skin"),
      ("Key Ingredients", "Soybean ferment, plant oils, niacinamide, hyaluronic acid, centella"), ("Best For", "Daily hydration and a dewy top-up on the go")],
     [("Oil plus serum", "the two-phase formula hydrates and helps lock moisture in, all in one spritz."),
      ("Instant glow", "leaves a fresh, dewy finish on dull or tired skin."),
      ("Bag-friendly", "a 100ml bottle that is easy to carry for midday top-ups."),
      ("Part of the Bean family", "pairs naturally with Mixsoon Bean Essence and Bean Cream.")],
     [("Why do I need to shake the Bean Balancing Ampoule Mist?", "It is a two-phase formula with an oil layer and a serum layer. Shaking blends them so every spray delivers both hydration and moisture-sealing oils."),
      ("Can I spray it over make-up?", "Yes, many people use it for a dewy refresh during the day. Hold it at arm's length for a fine, even mist and let it settle rather than rubbing."),
      ("Is it suitable for oily skin?", "It is designed for all skin types. The oil layer is light, but if your skin is very oily you may prefer to use it mainly as a hydrating step after toner.")],
     "done",
     "No retailer page found showing EAN 8809732914560 (barcode search no hits); identified by name/size. 100ml = mixsoon.us + Pure Seoul UK (+ Lila Beauty, Mirai titles). "
     "Two-phase 2:8 oil/serum = mixsoon.us; oil layer of soybean/jojoba/sunflower seed oils = mixsoon.us + Pure Seoul. Soybean ferment, niacinamide, hyaluronic acid, centella = both. All skin types = both. "
     "Shake, mist, pat = both; 20cm distance = mixsoon.us. Over make-up answer is general guidance. Taxonomy Toners (no mist category). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Mixsoon Bean Cleansing Oil 100ml
item("Skincare", "8809732914812", "Mixsoon Bean Cleansing Oil 100ml", MX, "Unisex", "19.49", 5,
     "Cleansing Oil", "100", "ml", "face-cleanser", SK, {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Cleansing Oil", "Cleanser", "Bean", "Fermented", "Double Cleanse", "Korean Skincare"],
     ("Mixsoon Bean Cleansing Oil 100ml – Fermented Oil Cleanser",
      "Shop Mixsoon Bean Cleansing Oil 100ml, a Korean oil cleanser with fermented soybean that melts away make-up, even waterproof. Free UK delivery over £40."),
     "A lightweight fermented oil cleanser that melts away make-up and sunscreen without leaving a greasy film.",
     "Mixsoon Bean Cleansing Oil 100ml is a unisex first-step cleanser from the Korean brand's Bean range, made to dissolve make-up, sunscreen and impurities. "
     "A blend of soybean, jojoba and sunflower seed oils lifts away even waterproof make-up, then emulsifies with water to rinse off cleanly with no residue. "
     "The same ferments found across the Bean range – soybean, pomegranate, barley seed and pear juice – are added so skin feels soft and comfortable rather than stripped. "
     "It is the ideal start to a double cleanse.",
     [keys(("Soybean, jojoba and sunflower seed oils", "dissolve make-up, sunscreen and excess sebum."),
           ("Fermented complex", BEAN_FERMENTS + ", leaving skin feeling refreshed and hydrated."),
           ("Vitamin E (tocopherol)", "an antioxidant that supports the oil blend.")),
      how("Dispense 2–3 pumps into dry hands.",
          "Massage over a dry face, focusing on the nose, chin and forehead.",
          "Add a little water and keep massaging until the oil turns milky.",
          "Rinse with lukewarm water and follow with a foam or gel cleanser.")],
     [("Brand", MX), ("Product Name", "Bean Cleansing Oil"), ("Product Type", "Oil cleanser / make-up remover"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Soybean, jojoba and sunflower seed oils; bean ferments; vitamin E"), ("Best For", "Evening make-up and sunscreen removal, first step of a double cleanse")],
     [("Melts waterproof make-up", "dissolves long-wear make-up and sunscreen with a gentle massage."),
      ("Rinses clean", "emulsifies with water so it leaves no greasy residue behind."),
      ("Comfortable cleanse", "skin is left soft and hydrated, not tight."),
      ("Handy 100ml size", "a compact bottle that is easy to travel with or to try before the larger size.")],
     [("Do I use the Bean Cleansing Oil on wet or dry skin?", "On dry skin with dry hands. Massage it in first, then add a little water to emulsify before rinsing."),
      ("Does it remove eye make-up?", "It is designed to dissolve even waterproof make-up. Keep your eyes closed while massaging and rinse thoroughly."),
      ("Do I need a second cleanser afterwards?", "Mixsoon recommends following with a foam cleanser for a complete double cleanse, especially after wearing make-up or sunscreen.")],
     "done",
     "No retailer page found showing EAN 8809732914812; identified by name/size. 100ml = mixsoon.us (SKU KR1AA0109A) + Lila Beauty AU; UK retailers (LF, Sephora UK) mainly sell 195ml. "
     "Oils (soybean, jojoba, sunflower) + ferments (soybean, pomegranate, barley, pear) + tocopherol = mixsoon.us + Lila Beauty INCI. Waterproof make-up removal, no residue, refreshed/hydrated = both. "
     "How to use (2-3 pumps, dry face, emulsify, rinse) = both; foam cleanser follow-up = mixsoon.us. All skin types = mixsoon.us only (Lila not stated). "
     "mixsoon.us calls it fragrance-free but INCI lists fragrance (both) – no fragrance claim made. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Mixsoon Bean Collagen Hydrogel Mask 5 x 35g
HM_NOTE = ("Hydrolysed collagen, niacinamide, adenosine + soybean/barley/pomegranate/pear ferments = mixsoon.us INCI; soybean, pomegranate, barley ferments + niacinamide = Justmylook. "
           "Hydration/elasticity/radiance = both. Leave on 1-3 hours (until transparent) = mixsoon.us + Justmylook. Two-piece upper/lower = mixsoon.us; avoid eyes/lips = Justmylook. "
           "Vegan/alcohol-free (mixsoon.us only) not claimed. Supplier gender Unisex kept.")
item("Skincare", "8809732914522", "Mixsoon Bean Collagen Hydrogel Mask 5 x 35g", MX, "Unisex", "21.99", 5,
     "Face Mask", "35", "g", "face-mask", SK, {"product-form": ["Gel"]},
     [MX, "Unisex", "Skincare", "Face Mask", "Hydrogel Mask", "Collagen", "Bean", "Fermented", "Korean Skincare"],
     ("Mixsoon Bean Collagen Hydrogel Mask 5 x 35g – Hydrating Face Mask",
      "Shop Mixsoon Bean Collagen Hydrogel Mask, a pack of five 35g hydrogel masks with collagen and fermented soybean for dewy skin. Free UK delivery over £40."),
     "Cooling, skin-hugging hydrogel masks with collagen and fermented soybean for plump, glassy-looking skin.",
     "Mixsoon Bean Collagen Hydrogel Mask 5 x 35g is a unisex pack of five two-piece hydrogel face masks from the Korean brand's Bean range. "
     "The thick, high-adhesion gel clings closely to the skin and slowly releases its essence, so you can leave it on for an hour or more while it turns transparent. "
     "Low-molecular hydrolysed collagen and niacinamide work with soybean, pomegranate, barley seed and pear ferments to restore hydration, support elasticity and bring back radiance. "
     "Skin is left bouncy, soft and dewy – a treat before an event or after a long week.",
     [keys(("Hydrolysed collagen", "low-molecular collagen for skin that feels plumper and more elastic."),
           ("Niacinamide", "helps skin look brighter and more even."),
           ("Fermented complex", BEAN_FERMENTS + ", to nourish and revitalise.")),
      how("Cleanse and tone, then peel the film from the lower mask and apply it to the lower face.",
          "Peel the film from the upper mask and apply it to the upper face, avoiding the eyes and lips directly.",
          "Leave on for 1–3 hours, until the gel turns transparent.",
          "Remove, pat any remaining essence into the skin and follow with serum or cream.")],
     [("Brand", MX), ("Product Name", "Bean Collagen Hydrogel Mask"), ("Product Type", "Two-piece hydrogel face mask"),
      ("Contents", "5 masks x 35g"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry, dull skin"),
      ("Key Ingredients", "Hydrolysed collagen, niacinamide, soybean ferment"), ("Best For", "Weekly hydration boost and pre-event glow")],
     [("Stays put", "the adhesive hydrogel hugs the contours of the face so you can relax or get on with your day."),
      ("Long-wear treatment", "designed to be left on until it turns clear, giving the essence time to work."),
      ("Glass-skin finish", "leaves a bouncy, dewy look that sits beautifully under make-up."),
      ("Five-mask pack", "enough for a weekly routine over a month or to share.")],
     [("How long should I leave the Bean Collagen Hydrogel Mask on?", "Between one and three hours. The mask is ready to remove once the gel turns transparent."),
      ("Why is the mask in two pieces?", "The upper and lower pieces let the hydrogel fit closely around the contours of the face for better contact."),
      ("How often can I use it?", "It is a gentle hydrating mask, so you can use it whenever your skin needs a boost – use it as an occasional treat or before a special occasion.")],
     "done",
     "No retailer page found showing EAN 8809732914522 directly; Life Pharmacy SA URL 'mixsoon-bean-collagen-hydrogel-mask-pack-35g-5s-4522' ends in the same digits (strong hint). 5 x 35g = Justmylook UK + mixsoon.us (1 pack 5ea, 35g) + Mirai/Selfridges titles. " + HM_NOTE)

# ---------------------------------------------------------------- 6 Mixsoon Bean Collagen Hydrogel Mask 3 x 35g
item("Skincare", "8809732915277", "Mixsoon Bean Collagen Hydrogel Mask 3 x 35g", MX, "Unisex", "17.99", 5,
     "Face Mask", "35", "g", "face-mask", SK, {"product-form": ["Gel"]},
     [MX, "Unisex", "Skincare", "Face Mask", "Hydrogel Mask", "Collagen", "Bean", "Niacinamide", "Korean Skincare"],
     ("Mixsoon Bean Collagen Hydrogel Mask 3 x 35g – Collagen Face Mask",
      "Shop Mixsoon Bean Collagen Hydrogel Mask 3 x 35g: three hydrogel masks with collagen and niacinamide for glowing skin. Free UK delivery over £40."),
     "A trio of jelly-like hydrogel masks that drench skin in collagen and fermented soybean for a bouncy, radiant finish.",
     "Mixsoon Bean Collagen Hydrogel Mask 3 x 35g is a unisex three-mask pack of the Korean brand's collagen hydrogel treatment from the Bean range. "
     "Each 35g mask comes in an upper and a lower piece that mould to the face, and the gel becomes clear as its essence is absorbed over one to three hours. "
     "Inside is a hydrating blend of low-molecular hydrolysed collagen and niacinamide, supported by fermented soybean, pomegranate, barley seed and pear. "
     "The result is skin that feels softer and more supple, with a fresh, glassy glow.",
     [keys(("Low-molecular hydrolysed collagen", "helps skin feel bouncy and supple."),
           ("Niacinamide", "for a brighter, more radiant-looking complexion."),
           ("Soybean ferment and fruit ferments", "pomegranate, barley seed and pear ferments that nourish and refresh.")),
      how("After cleansing and toning, remove the film and apply the lower piece, then the upper piece, smoothing out air bubbles.",
          "Keep the gel away from direct contact with the eyes and lips.",
          "Leave on for 1–3 hours until transparent, then peel away.",
          "Pat in any leftover essence and finish with your serum or cream.")],
     [("Brand", MX), ("Product Name", "Bean Collagen Hydrogel Mask"), ("Product Type", "Two-piece hydrogel face mask"),
      ("Contents", "3 masks x 35g"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry, dull skin"),
      ("Key Ingredients", "Hydrolysed collagen, niacinamide, bean and fruit ferments"), ("Best For", "Self-care evenings and skin prep before a big day")],
     [("Try-me trio", "three masks are a great way to discover the Bean Collagen mask before committing to a bigger pack."),
      ("Cooling comfort", "the dense gel feels soothing and refreshing on tired skin."),
      ("Visible glow", "skin looks plumper and dewier straight after use."),
      ("Gift-friendly", "a neat stocking filler for K-beauty fans.")],
     [("What is the difference between this and the 5-mask pack?", "The masks are the same – this pack simply contains three 35g masks instead of five."),
      ("Can I reuse a hydrogel mask?", "No. Each mask is single-use; once the gel turns clear, its essence has been absorbed and it should be thrown away."),
      ("Can I sleep in it?", "It is designed for a 1–3 hour wear. Remove it once transparent rather than leaving it on overnight.")],
     "done",
     "No retailer page found showing EAN 8809732915277; identified by name/pack. 3 x 35g pack = Stylevana AU ('35g*3ea') + Canadian Glow ('35g 3ea') titles; same mask as the 5-pack (mixsoon.us). "
     "Single-use + don't sleep in it are general (1-3 h wear per both sources). " + HM_NOTE)

# ---------------------------------------------------------------- 7 Mixsoon Bean Cream 50ml
item("Skincare", "8809732910661", "Mixsoon Bean Cream 50ml", MX, "Unisex", "28.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", SK, {"product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Bean", "Fermented", "Soybean", "Korean Skincare"],
     ("Mixsoon Bean Cream 50ml – Fermented Soybean Moisturiser",
      "Shop Mixsoon Bean Cream 50ml, a moisturiser with four ferments incl. soybean that balances moisture and oil for soft skin. Free UK delivery over £40."),
     "A balancing fermented moisturiser that hydrates without stickiness, powered by soybean, pomegranate, barley and pear.",
     "Mixsoon Bean Cream 50ml is a unisex face cream from the Korean brand's Bean range, suitable for all skin types and for use morning and night. "
     "Its core ingredient, fermented soybean, helps balance moisture and oil, while pomegranate ferment smooths the look of rough texture, barley seed ferment revitalises and pear juice ferment adds antioxidant care. "
     "The cream locks in hydration without a sticky or greasy finish, leaving skin soft, smooth and comfortable. "
     "Use it as the final step to seal in Bean Essence or your favourite serum.",
     [keys(("Lactobacillus/soybean ferment extract", "the heart of the formula, helping balance moisture and oil."),
           ("Pomegranate fruit ferment", "helps skin look smoother and more refined."),
           ("Barley seed ferment filtrate", "revitalises tired-looking skin."),
           ("Pear juice ferment filtrate", "adds antioxidant care.")),
      how("Use morning and evening as the last step after cleansing, toning and serum.",
          "Take a moderate amount and spread evenly over the face.",
          "Massage or tap gently until absorbed.")],
     [("Brand", MX), ("Product Name", "Bean Cream"), ("Product Type", "Face moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; skin irritation tested"),
      ("Key Ingredients", "Soybean, pomegranate, barley seed and pear ferments"), ("Best For", "Day and night moisture balance")],
     [("Balanced, not greasy", "hydrates thoroughly while helping keep shine in check."),
      ("Four ferments", "a fermented blend that is the signature of Mixsoon's Bean range."),
      ("Smoother texture", "helps rough patches look and feel softer."),
      ("Completes the routine", "the natural partner to Mixsoon Bean Essence for a full Bean ritual.")],
     [("Is the Bean Cream suitable for combination or oily skin?", "Yes. It is made for all skin types and is designed to balance moisture and oil, so it hydrates without leaving a greasy film."),
      ("Can I use it in the morning under sunscreen?", "Yes. Use it as your last skincare step, let it settle, then apply sunscreen."),
      ("Which Mixsoon products pair well with it?", "It is designed to finish a routine with Bean Essence – apply the essence first, then seal it in with the cream.")],
     "done",
     "EAN 8809732910661 = Miintrade (Bean Cream, URL ends 8809732910661) + Beautetrade (mixsoon-bean-cream-50ml-8809732910661). 50ml = Soko Glam + TJ Hughes UK (+ Adore Beauty, Lyko titles). "
     "Soybean ferment core + pomegranate/barley/pear ferments = TJ Hughes + Soko Glam INCI. Moisture/oil balance = both; not sticky/greasy = both (texture otherwise described differently: 'featherlight' Soko vs 'dense and firm' TJH – not described). "
     "Last step + morning/night = both; all skin types + irritation tested = TJ Hughes. Vegan (Soko only) not claimed. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8/9 Mixsoon Bean Essence 30ml + 50ml
ESS_NOTE = ("Soybean ferment + pomegranate, barley seed, pear juice ferments = Sukoshi + Kiyoko (+ Superdrug, LF). Moisture/oil balance + smoothing/exfoliating = Sukoshi + Kiyoko + LF. "
            "Daily use after toner + optional exfoliating massage then rinse/wipe (2-3x a week) = Sukoshi + Kiyoko. Sticky/tacky texture = Kiyoko + Superdrug reviews. "
            "Kiyoko says fragrance/alcohol-free and all skin types incl. sensitive; Superdrug notes it can break some people out – patch test advised, no free-from claims made. Supplier gender Unisex kept.")
item("Skincare", "8809732911880", "Mixsoon Bean Essence 30ml", MX, "Unisex", "24.49", 5,
     "Face Serum", "30", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Essence", "Serum", "Bean", "Fermented", "Exfoliating", "Korean Skincare"],
     ("Mixsoon Bean Essence 30ml – Fermented Soybean Essence",
      "Shop Mixsoon Bean Essence 30ml, the cult Korean fermented soybean essence that hydrates, smooths texture and gently exfoliates. Free UK delivery over £40."),
     "The cult fermented soybean essence from Korea – hydrating every day, gently exfoliating when you massage it in.",
     "Mixsoon Bean Essence 30ml is a unisex fermented essence and the signature product of the Korean brand's Bean range. "
     "Its slightly sticky, natto-like texture comes from Lactobacillus/soybean ferment extract, which nourishes skin and helps keep oil and moisture in balance. "
     "Pomegranate ferment helps smooth rough texture, barley seed ferment revitalises and pear juice ferment brings antioxidant care, leaving skin plump and glowing. "
     "Pat it in daily after toner, or massage it in a few times a week as a gentle exfoliating treatment for clogged-looking pores.",
     [keys(("Lactobacillus/soybean ferment extract", "nourishes and helps balance oil and moisture."),
           ("Pomegranate fruit ferment", "helps refine the look of rough texture."),
           ("Barley seed ferment filtrate", "revitalises dull-looking skin."),
           ("Pear juice ferment filtrate", "an antioxidant-rich ferment for a fresh glow.")),
      how("Daily: after cleansing and toning, apply 2–3 pumps and pat gently until absorbed, then moisturise.",
          "As a gentle exfoliant (2–3 times a week): massage a small amount onto clean, dry skin in circular motions, then rinse with water or wipe away with a toner pad.",
          "Patch test first and stop if discomfort occurs.")],
     [("Brand", MX), ("Product Name", "Bean Essence"), ("Product Type", "Fermented essence / serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, combination and congested skin"),
      ("Key Ingredients", "Soybean, pomegranate, barley seed and pear ferments"), ("Best For", "Daily hydration and weekly texture care")],
     [("Two uses in one", "a hydrating daily essence that doubles as a gentle exfoliating massage."),
      ("Smoother skin", "helps rough, uneven texture feel softer and look more refined."),
      ("Dewy glow", "leaves a healthy, glassy finish once absorbed."),
      ("Travel-ready 30ml", "a compact size to try the viral essence or keep in your wash bag.")],
     [("Why is the Bean Essence sticky?", "The fermented soybean extract gives it a naturally stringy, slightly tacky texture. Pat it in gently and it settles into a dewy finish."),
      ("How do I use Bean Essence as an exfoliator?", "Massage a small amount onto clean, dry skin in circles; once you feel it start to pill, rinse or wipe it away with a toner pad. Do this 2–3 times a week."),
      ("Can I use it with other actives?", "Yes, but if you already use strong acids or retinoids, keep the exfoliating massage to the nights you are not using them and patch test first.")],
     "done",
     "EAN 8809732911880 = Superdrug UK marketplace (Bean Essence 30ml, EAN shown). 30ml = Superdrug + Sukoshi + Apotea titles. " + ESS_NOTE)

item("Skincare", "8809732910159", "Mixsoon Bean Essence 50ml", MX, "Unisex", "28.49", 4,
     "Face Serum", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Essence", "Face Serum", "Bean", "Fermented", "Soybean", "Korean Skincare"],
     ("Mixsoon Bean Essence 50ml – Korean Fermented Essence",
      "Shop Mixsoon Bean Essence 50ml, a soybean essence with pomegranate, barley and pear ferments to hydrate and refine skin. Free UK delivery over £40."),
     "A full-size bottle of Mixsoon's best-selling ferment essence for softer, smoother, more radiant skin.",
     "Mixsoon Bean Essence 50ml is the unisex full-size version of the brand's much-talked-about fermented essence, a multi-tasker that hydrates, refines and gently exfoliates. "
     "Lactobacillus/soybean ferment extract leads the formula, nourishing skin and helping balance oil and moisture, while ferments of pomegranate, barley seed and pear support smoother, brighter-looking skin. "
     "Used as a daily essence, it gives a plump, glowing finish; massaged in on dry skin, it lifts away dull surface cells for a polished feel. "
     "The 50ml bottle is ideal once Bean Essence has earned a permanent place in your routine.",
     [keys(("Lactobacillus/soybean ferment extract", "the star ferment, for nourished, balanced-feeling skin."),
           ("Pomegranate fruit ferment", "supports a smoother-looking surface."),
           ("Barley seed ferment filtrate", "helps even and revive the look of skin tone."),
           ("Pear juice ferment filtrate", "provides antioxidant support.")),
      how("Morning or evening, after cleansing and toning, press 2–3 pumps into the skin and pat until absorbed.",
          "Follow with moisturiser – Mixsoon Bean Cream is the natural partner.",
          "For gentle exfoliation 2–3 times a week, massage onto clean, dry skin in circles, then rinse or wipe off with a toner pad.")],
     [("Brand", MX), ("Product Name", "Bean Essence"), ("Product Type", "Fermented essence / serum"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal, dry, combination and dull skin"),
      ("Key Ingredients", "Soybean ferment, pomegranate, barley seed and pear ferments"), ("Best For", "Everyday glow and refining skin texture")],
     [("Full-size favourite", "50ml for regular users who reach for it every day."),
      ("Refine and hydrate", "softens rough texture while keeping skin comfortably moist."),
      ("Flexible routine", "use morning or evening, as an essence or a gentle exfoliating massage."),
      ("Pairs with Bean Cream", "layer the two for the complete fermented Bean routine.")],
     [("Is the 50ml the same formula as the 30ml?", "Yes, it is the same Bean Essence – the 50ml bottle simply lasts longer and works out better value for daily users."),
      ("Will Bean Essence suit acne-prone skin?", "Many people with congested skin like its smoothing effect, but reactions vary, so introduce it slowly and patch test first."),
      ("Should I apply it before or after serum?", "Use it straight after toner as your essence step, then apply any serum and moisturiser on top.")],
     "done",
     "No retailer page found showing EAN 8809732910159; identified by name/size. 50ml = Lookfantastic UK (Bean Essence 50ml) + Sukoshi (30/50ml) + Kiyoko. LF also lists hyaluronic acid, ceramides, panthenol in INCI (not used as key claims). " + ESS_NOTE)

# ---------------------------------------------------------------- 10 Mixsoon Bean Eye Cream 20ml
item("Skincare", "8809732912320", "Mixsoon Bean Eye Cream 20ml", MX, "Unisex", "26.49", 5,
     "Eye Contour Cream", "20", "ml", "eye-cream", SK, {"product-form": ["Cream"]},
     [MX, "Unisex", "Skincare", "Eye Cream", "Bean", "Fermented", "Niacinamide", "Fine Lines", "Korean Skincare"],
     ("Mixsoon Bean Eye Cream 20ml – Fermented Soybean Eye Cream",
      "Shop Mixsoon Bean Eye Cream 20ml, a light eye cream with soybean and rice ferments and niacinamide for fine lines and dullness. Free UK delivery over £40."),
     "A silky, fast-absorbing eye cream with fermented soybean and rice to smooth fine lines and brighten tired eyes.",
     "Mixsoon Bean Eye Cream 20ml is a unisex eye cream from the Korean brand's Bean range, made for the delicate under-eye area and suitable for all skin types. "
     "Its lightweight, velvety texture sinks in quickly without stickiness or heaviness, so it sits comfortably under concealer. "
     "Fermented soybean extract and amino acids nourish and hydrate, rice ferment helps brighten the look of dark, tired eyes, and niacinamide, adenosine and panthenol target the appearance of fine lines. "
     "Use it morning and evening, and on expression lines elsewhere on the face.",
     [keys(("Soybean ferment extract", "nourishes and hydrates the delicate eye area."),
           ("Rice ferment extract", "helps brighten the look of dull, tired under-eyes."),
           ("Niacinamide and adenosine", "help smooth the appearance of fine lines and wrinkles."),
           ("Panthenol", "keeps the skin feeling soft and comfortable.")),
      how("Use morning and evening after essence or serum.",
          "Gently pat a small amount around the eye area.",
          "Smooth any excess onto smile lines, the forehead or around the mouth, then tap until absorbed.")],
     [("Brand", MX), ("Product Name", "Bean Eye Cream"), ("Product Type", "Eye cream"),
      ("Volume", "20ml / 0.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Soybean ferment, rice ferment, niacinamide, adenosine, panthenol"), ("Best For", "Daily care for fine lines and tired-looking eyes")],
     [("Light as air", "a velvety texture that absorbs fast and never feels heavy."),
      ("Concealer-friendly", "leaves a smooth, non-sticky base for under-eye make-up."),
      ("Brighter-looking eyes", "rice ferment helps the eye area look fresher."),
      ("Beyond the eyes", "use the excess on smile lines and other expression lines.")],
     [("Can I use the Bean Eye Cream on other areas?", "Yes. Mixsoon suggests patting any excess onto smile lines, the forehead or around the mouth."),
      ("Is it heavy enough for night?", "It is lightweight, but it is designed for both morning and evening use. If you have very dry skin, you can layer your night cream around it."),
      ("Will it sting sensitive eyes?", "It is designed for all skin types, but keep it away from the eyes themselves and patch test first if the area is sensitive.")],
     "done",
     "No retailer page found showing EAN 8809732912320; identified by name/size. 20ml = Pure Seoul UK + Beauty Bay (+ Superdrug, ASOS, Apotea titles). "
     "Soybean ferment, rice ferment, amino acids, niacinamide, adenosine, panthenol = Pure Seoul + Beauty Bay INCI. Lightweight, quick-absorbing, not sticky = both. Fine lines + brightening = both. "
     "AM/PM after essence/serum = Beauty Bay; pat under eyes + excess on smile lines/mouth = Pure Seoul; forehead = Beauty Bay. All skin types = Pure Seoul. Phytoestrogen claim (BB only) left out. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
