import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e35"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))

# ---------------------------------------------------------------- 1 AXIS-Y Dark Spot Correcting Glow Serum 50ml
item("Skincare", "8809634610034", "AXIS-Y Dark Spot Correcting Glow Serum 50ml", "AXIS-Y", "Unisex", "20.49", 5,
     "Face Serum", "50", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     ["AXIS-Y", "Unisex", "Skincare", "Serum", "Niacinamide", "Dark Spots", "Brightening", "Korean Skincare", "Vegan"],
     ("AXIS-Y Dark Spot Correcting Glow Serum 50ml – Niacinamide Serum",
      "Shop AXIS-Y Dark Spot Correcting Glow Serum 50ml, a vegan 5% niacinamide serum with squalane that targets dark spots and uneven tone for a brighter glow."),
     "A lightweight Korean glow serum that fades the look of dark spots with a 5% niacinamide blend and plant-derived squalane.",
     "AXIS-Y Dark Spot Correcting Glow Serum 50ml is a unisex brightening serum built around a 5% niacinamide blend to target the look of dark spots and uneven skin tone. "
     "Plant-derived squalane keeps skin hydrated and comfortable, so the serum brightens without leaving it feeling tight, while glutathione supports a more even, radiant-looking complexion. "
     "It can be smoothed over the whole face or pressed onto areas of pigmentation that need extra attention. "
     "The formula is vegan.",
     [keys(("Niacinamide (5% blend)", "helps reduce the look of dark spots and evens out skin tone."),
           ("Plant-derived squalane", "a lightweight hydrator that helps keep skin soft and supple."),
           ("Glutathione", "supports a brighter, more radiant-looking complexion.")),
      how("Cleanse and tone as usual.",
          "Apply a small amount to the face, focusing on areas with dark spots or uneven tone.",
          "Gently pat or press until fully absorbed.",
          "Follow with your moisturiser.")],
     [("Brand", "AXIS-Y"), ("Product Name", "Dark Spot Correcting Glow Serum"), ("Product Type", "Brightening face serum"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Concern", "Dark spots, uneven tone and dullness"),
      ("Key Ingredients", "5% niacinamide blend, squalane, glutathione"), ("Best For", "Daily brightening, morning or evening")],
     [("Targets dark spots", "a 5% niacinamide blend works on the look of pigmentation and uneven tone."),
      ("Glow without heaviness", "a lightweight serum that layers easily under moisturiser."),
      ("Spot or all-over use", "press it onto marks that need extra care or apply across the face."),
      ("Vegan K-beauty", "a vegan formula from the Korean brand AXIS-Y, in a generous 50ml bottle.")],
     [("Can I use it with other actives?", "Niacinamide pairs well with most routines. Apply it after toner and before moisturiser; if you also use strong exfoliating acids or retinoids, introduce it gradually and watch how your skin responds."),
      ("Can it be used on post-blemish marks?", "Yes. You can press a little directly onto dark marks left by blemishes, as well as using it over the whole face for a more even tone."),
      ("Do I still need sunscreen?", "Yes. The serum has no SPF, and daily sun protection helps stop dark spots from getting darker, so finish your morning routine with a sunscreen.")],
     "done",
     "EAN 8809634610034 not found on any indexed retailer page (searched) – product identity clear from name and 50ml size. 50ml = Beauty Bay + Soko Glam (+ Lookfantastic title). "
     "5% niacinamide blend, plant-derived squalane = Beauty Bay + Soko Glam; glutathione = Beauty Bay key list + Soko Glam INCI. Dark spots/uneven tone = Beauty Bay + Soko Glam. Vegan = Beauty Bay + Soko Glam badge. "
     "How to use (after toner, pat/press, focus on problem areas, follow with moisturiser) = Beauty Bay + Soko Glam. Left out single-source claims (fragrance-free, cruelty-free = Beauty Bay only; sea buckthorn = Soko Glam only; skin types = Beauty Bay only). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Baldessarini Signature After Shave Lotion 90ml
item("Skincare", "4011700908226", "Baldessarini Signature After Shave Lotion 90ml", "Baldessarini", "Men", "29.49", 4,
     "Aftershave Lotion (Splash)", "90", "ml", "aftershave", GPC["skin-care"], {"product-form": ["Lotion"]},
     ["Baldessarini", "Men", "Skincare", "Aftershave", "After Shave Lotion", "Signature", "Shaving", "Men's Grooming"],
     ("Baldessarini Signature After Shave Lotion 90ml – Men's Aftershave",
      "Shop Baldessarini Signature After Shave Lotion 90ml for men: an aromatic leather scent of cypress, apple, patchouli and amber. Free UK delivery over £40."),
     "The Signature scent in an after-shave lotion – crisp cypress and apple warming into patchouli, leather and amber.",
     "Baldessarini Signature After Shave Lotion 90ml is a men's aftershave that carries the aromatic, leathery character of the Signature fragrance into the post-shave routine. "
     "It opens fresh and lively with cypress, bergamot, apple and a peppery spark. "
     "The heart turns woody and herbaceous with patchouli and a fern accord, giving it a classic fougère backbone. "
     "It dries down on amber, leather and labdanum for a warm, self-assured finish that pairs naturally with the Signature eau de toilette.",
     [("Fragrance Notes", kd([("Top", "Cypress, Pepper, Apple, Bergamot"), ("Heart", "Woody Notes, Patchouli, Fern"),
                              ("Base", "Amber, Leather, Labdanum")])),
      how("Shave as usual, then rinse and pat the skin dry.",
          "Pour or apply a small amount into your palms.",
          "Smooth over the shaved areas of the face and neck.")],
     [("Brand", "Baldessarini"), ("Product Name", "Signature After Shave Lotion"), ("Product Type", "After-shave lotion"),
      ("Volume", "90ml / 3 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Leather · Woody"),
      ("Best For", "Daily post-shave care and layering with Signature eau de toilette")],
     [("Signature in your shave routine", "the same aromatic leather character as the Signature eau de toilette, made for after shaving."),
      ("Fresh to warm", "a crisp cypress and apple opening gives way to a smooth leather and amber finish."),
      ("Layering partner", "wear it with the matching eau de toilette for a more lasting Signature trail."),
      ("Easy gift for him", "a smart grooming present for anyone who already wears Baldessarini Signature.")],
     [("Does it smell the same as Baldessarini Signature eau de toilette?", "It shares the Signature scent profile – cypress, apple and pepper over patchouli, leather and amber – in a lighter after-shave lotion format, so it works well on its own or layered with the eau de toilette."),
      ("Is it a balm or a lotion?", "It is an after-shave lotion, a fluid, fragranced format rather than a thick balm."),
      ("Will it sting after shaving?", "After-shave lotions contain alcohol and fragrance, so you may feel a brief tingle on freshly shaved skin. If your skin is very sensitive, try a small amount first.")],
     "done",
     "EAN 4011700908226 = Qogita (Baldessarini Signature After Shave Lotion). Galaxus lists the same 90ml product under 4011700908165 (possibly an older/other-market code). 90ml = Galaxus + Parfumdreams + Cosmetify. "
     "Notes = Galaxus + Cosmetify agree (top pink pepper/pepper, cypress, bergamot, apple; heart Akigalawood/woody notes, patchouli, fougère/fern; base amber, leather, labdanum); Parfumdreams lists the same notes unsorted. Cypriol (Galaxus only) left out. "
     "Aromatic leather character = Parfumdreams; aftershave version of Signature = Cosmetify. Alcohol in INCI = Parfumdreams. Supplier says Splash but Galaxus CH page says spray pump – application format left out, please check the pack. Men = supplier + all sources.")

# ---------------------------------------------------------------- 3 Biodance Collagen Gel Toner Pads 60 Pieces
item("Skincare", "8809937361190", "Biodance Collagen Gel Toner Pads 60 Pieces", "Biodance", "Unisex", "26.99", 5,
     "Face Pads", "", "", "face-toner", GPC["skin-care"], {"product-form": ["Gel"]},
     ["Biodance", "Unisex", "Skincare", "Toner Pads", "Collagen", "Firming", "Hydrating", "Korean Skincare"],
     ("Biodance Collagen Gel Toner Pads 60 Pieces – Firming Toner Pads",
      "Shop Biodance Collagen Gel Toner Pads, 60 essence-soaked gel pads with collagen, elastin and hyaluronic acid to hydrate, firm and refine the look of pores."),
     "Essence-soaked gel toner pads with collagen water, elastin and hyaluronic acid for skin that feels bouncy, smooth and hydrated.",
     "Biodance Collagen Gel Toner Pads 60 Pieces are unisex daily toner pads with a transparent gel embossing soaked in a collagen-water essence. "
     "Each pad delivers instant hydration while collagen, hydrolysed elastin and the peptide Syn-Coll help skin look firmer and more elastic, and pores appear more refined. "
     "The soft gel texture glides over the face for a gentle swipe, and the pads can also be left on drier areas as a quick mask. "
     "The result is a smooth, radiant-looking complexion ready for the rest of your routine.",
     [keys(("Collagen water and collagen extract", "hydrate and help skin look plumper and bouncier."),
           ("Hydrolysed elastin", "supports the look of firm, elastic skin."),
           ("Hyaluronic acid", "draws moisture into the skin for instant hydration."),
           ("Syn-Coll (palmitoyl tripeptide-5)", "a peptide included for a firmer, smoother appearance.")),
      how("Cleanse your face.",
          "Swipe a pad gently across the face from the centre outwards, avoiding the eye area.",
          "For extra hydration, leave a pad on drier areas for a few minutes like a mini mask.",
          "Close the lid tightly after use so the pads stay moist.")],
     [("Brand", "Biodance"), ("Product Name", "Collagen Gel Toner Pads"), ("Product Type", "Gel toner pads"),
      ("Contents", "60 pads"), ("Gender", "Unisex"), ("Skin Concern", "Dehydration, loss of firmness, visible pores"),
      ("Key Ingredients", "Collagen water, hydrolysed elastin, hyaluronic acid, Syn-Coll"), ("Best For", "Daily toning, morning or evening")],
     [("Toner and mask in one", "swipe it on for a quick toning step or leave it on where skin needs extra moisture."),
      ("Firming focus", "collagen, elastin and peptides help skin look smoother and more elastic."),
      ("Gentle gel texture", "the essence-infused gel embossing is designed to minimise friction on the skin."),
      ("60 pads per pack", "enough for a daily routine, from the brand behind the Bio-Collagen Real Deep Mask.")],
     [("How are these different from a regular liquid toner?", "Each pad is pre-soaked in essence and has a gel embossed surface, so you get an even swipe of toner plus the option to leave the pad on as a short mask – no cotton pads needed."),
      ("Can I use them every day?", "Yes. They are designed as a daily moisturising gel pad, used after cleansing and before serum and moisturiser."),
      ("Will they help with large-looking pores?", "They are described as pore-perfecting: the hydrating, firming ingredients help skin look smoother and pores appear more refined over time.")],
     "done",
     "EAN 8809937361190 not found online, but uses Biodance's 8809937 prefix like our live Biodance listings (Cera-Nol pads 8809937361206, Bio-Collagen mask 8809937361060). 60 pads = M&S + Sephora UK (+ Lookfantastic/Cult Beauty titles). "
     "Collagen water, collagen, elastin, hyaluronic acid, Syn-Coll = M&S + Sephora UK. Pore-perfecting, elasticity, firming, hydration, soothing, essence-infused gel embossing minimises irritation = M&S + Sephora UK. "
     "How to use (swipe from centre outwards avoiding eyes, leave on as mask, close lid) = Sephora UK only; M&S page had no directions – kept general. No size in ml found. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Biodance Radiant Vita Niacinamide Real Deep Mask 4 x 34g
item("Skincare", "8809937361466", "Biodance Radiant Vita Niacinamide Real Deep Mask 4 x 34g", "Biodance", "Unisex", "21.99", 5,
     "Face Mask", "34", "g", "face-mask", GPC["skin-care"], {"product-form": ["Gel"]},
     ["Biodance", "Unisex", "Skincare", "Face Mask", "Hydrogel Mask", "Niacinamide", "Brightening", "Korean Skincare"],
     ("Biodance Radiant Vita Niacinamide Real Deep Mask 4 x 34g – Brightening",
      "Shop Biodance Radiant Vita Niacinamide Real Deep Mask 4 x 34g, a hydrogel mask with niacinamide and glutathione for dull skin, dark spots and even tone."),
     "A brightening vitamin hydrogel mask with niacinamide, glutathione and pineapple that turns transparent as skin drinks it in.",
     "Biodance Radiant Vita Niacinamide Real Deep Mask 4 x 34g is a unisex pack of four hydrogel face masks made to tackle dullness and the look of dark spots for a more even, glowing complexion. "
     "Each mask is a concentrated essence set into a gel sheet that clings closely to the face, releasing its ingredients gradually. "
     "Niacinamide and glutathione work on uneven tone, while pineapple adds a fresh, vitamin-rich boost. "
     "As the mask is absorbed it turns transparent – a simple sign it has done its work.",
     [keys(("Niacinamide", "helps even out skin tone and reduce the look of dark spots."),
           ("Glutathione", "supports a brighter, more radiant-looking complexion."),
           ("Pineapple", "part of the mask's multi-vitamin mix for fresh, healthy-looking skin.")),
      how("Cleanse your face and apply your usual toner.",
          "Open the pouch and smooth the two mask pieces onto the lower and upper face.",
          "Leave on for at least 3–4 hours, or until it turns transparent.",
          "Carefully remove the mask.")],
     [("Brand", "Biodance"), ("Product Name", "Radiant Vita Niacinamide Real Deep Mask"), ("Product Type", "Hydrogel sheet mask"),
      ("Contents", "4 masks x 34g"), ("Gender", "Unisex"), ("Skin Concern", "Dullness, dark spots and uneven tone"),
      ("Key Ingredients", "Niacinamide, glutathione, pineapple"), ("Best For", "An evening or overnight brightening treatment")],
     [("Watch it work", "the gel turns transparent as it is absorbed, so you know when it is ready to remove."),
      ("Glow-focused", "a vitamin-rich formula aimed at dullness and uneven tone rather than hydration alone."),
      ("Close, comfortable fit", "the hydrogel hugs the contours of the face for even contact."),
      ("Four treatments per pack", "ideal for a weekly brightening ritual or a pre-event glow.")],
     [("How long should I leave it on?", "At least 3–4 hours, or until the mask turns transparent, which is why many people apply it in the evening."),
      ("How is it different from the Bio-Collagen Real Deep Mask?", "The Bio-Collagen mask focuses on hydration and firmness, while Radiant Vita is built around niacinamide and glutathione to target dullness, dark spots and uneven tone."),
      ("What if my skin reacts?", "Stop using it if you notice redness, swelling or itching, and do not apply it to broken skin or wounds.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 8809937361466 not found online; Superdrug lists this mask under 8809891184590 (other market code?). 8809937 prefix matches our live Biodance listings, so likely fine – please check the pack barcode. "
     "4 x 34g = Superdrug + Lookfantastic/Cult Beauty titles. Hydrogel mask that turns transparent = M&S + Superdrug. Niacinamide, glutathione, pineapple = Superdrug + M&S. Dullness, dark spots, even tone = Superdrug + M&S (+ Sephora US title). "
     "Leave 3–4 hours or until transparent = Superdrug + M&S. Warnings = Superdrug + M&S. Supplier name says 'Sheet Mask'; retail name is 'Real Deep Mask' (Superdrug, M&S, LF) – used that, matching our Bio-Collagen listing. Vegetarian (M&S only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Bioderma Sensibio H2O Micellar Water 500ml
item("Skincare", "3401345935571", "Bioderma Sensibio H2O Micellar Water 500ml", "Bioderma", "Women", "22.49", 5,
     "Makeup Remover", "500", "ml", "makeup-remover", GPC["skin-care"], {"product-form": ["Liquid"]},
     ["Bioderma", "Women", "Skincare", "Micellar Water", "Makeup Remover", "Cleanser", "Sensitive Skin", "Sensibio"],
     ("Bioderma Sensibio H2O Micellar Water 500ml – Sensitive Skin Cleanser",
      "Shop Bioderma Sensibio H2O Micellar Water 500ml, a no-rinse soothing cleanser that removes make-up from face and eyes. Free UK delivery over £40."),
     "The original no-rinse micellar water that lifts make-up and impurities from face and eyes while soothing with cucumber extract.",
     "Bioderma Sensibio H2O Micellar Water 500ml is a gentle, no-rinse cleanser and make-up remover for sensitive skin, here in a large 500ml bottle for women who use it every day. "
     "Micelles capture make-up, impurities and pollution so they can be wiped away with a cotton pad, with no need for water. "
     "Cucumber fruit extract helps soothe and calm the skin, while humectants such as mannitol, xylitol and rhamnose help it stay comfortable and moisturised after cleansing. "
     "It works on both face and eyes, morning and evening.",
     [keys(("Micelles", "trap make-up and impurities so they lift away on a cotton pad."),
           ("Cucumber fruit extract", "helps soothe and calm the skin."),
           ("Mannitol, xylitol, rhamnose and fructooligosaccharides", "humectants that help skin retain moisture.")),
      how("Soak a cotton pad with micellar water.",
          "Gently sweep it over the face and eyes to cleanse and remove make-up.",
          "Repeat with a fresh pad until it comes away clean.",
          "No need to rinse. Use once or twice a day, morning and/or evening.")],
     [("Brand", "Bioderma"), ("Product Name", "Sensibio H2O Micellar Water"), ("Product Type", "Micellar water cleanser and make-up remover"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Women"), ("Skin Type", "Sensitive skin"),
      ("Key Ingredients", "Cucumber fruit extract, humectants (mannitol, xylitol, rhamnose)"), ("Best For", "Daily cleansing and make-up removal, face and eyes")],
     [("Cleanse without rinsing", "removes make-up and impurities in one step, ideal for evenings or travel."),
      ("Gentle on sensitive skin", "a soothing, comfortable formula from Bioderma's Sensibio range."),
      ("Face and eyes", "one product for the whole face, including eye make-up."),
      ("Big 500ml bottle", "a long-lasting size for anyone who uses micellar water every day.")],
     [("Do I need to rinse after using it?", "No. Sensibio H2O is a no-rinse formula, so you can simply wipe and continue with your routine; some people still like to splash with water afterwards, which is fine too."),
      ("Can it remove eye make-up?", "Yes. It is designed for both the face and eyes – hold a soaked pad over the eye for a few seconds before wiping to lift mascara more easily."),
      ("How often can I use it?", "Once or twice a day, in the morning to refresh and in the evening to remove make-up and the day's impurities.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 3401345935571 not found online; Superdrug's 500ml Sensibio lists 3701129812105 (Bioderma's newer code range – 3401… may be an older pack). Please check the pack barcode. "
     "500ml = Superdrug + Lookfantastic + Boots KW title. No-rinse, removes make-up and impurities from face and eyes = Superdrug + Lookfantastic. Cucumber extract soothing = Superdrug + Lookfantastic. "
     "Humectants (fructooligosaccharides, mannitol, xylitol, rhamnose) = Superdrug INCI + Lookfantastic. Cotton pad, once or twice a day = Superdrug + Lookfantastic. Sensitive skin = Lookfantastic + Boots title. "
     "Supplier gender Women kept (product is generally marketed unisex/all skin). Fragrance-free claim not found on either page – left out.")

# ---------------------------------------------------------------- 6 Elemis Pro-Collagen Marine Mask 50ml
item("Skincare", "0641628002306", "Elemis Pro-Collagen Marine Mask 50ml", "Elemis", "Women", "51.49", 5,
     "Face Mask", "50", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     ["Elemis", "Women", "Skincare", "Face Mask", "Cream Mask", "Pro-Collagen", "Anti-Ageing", "Firming"],
     ("Elemis Pro-Collagen Marine Mask 50ml – Firming Cream Face Mask",
      "Shop Elemis Pro-Collagen Marine Mask 50ml, a cream mask with Padina Pavonica, noni and moringa to firm, hydrate and smooth the look of wrinkles."),
     "A rich, firming cream mask powered by Padina Pavonica algae, noni and moringa for skin that looks smoother and more toned.",
     "Elemis Pro-Collagen Marine Mask 50ml is a women's cream face mask from the brand's Pro-Collagen range, designed to hydrate and visibly firm the skin. "
     "Its hero ingredient, the marine algae Padina Pavonica, is included to help skin feel instantly firmer and more toned. "
     "Noni fruit, moringa seed and argan kernel extracts support the look of elasticity, while sodium hyaluronate, shea butter and cocoa seed butter cushion the skin with moisture. "
     "Used regularly, it helps reduce the appearance of fine lines and wrinkles for a smoother, more youthful-looking complexion.",
     [keys(("Padina Pavonica", "a marine algae that helps skin look firmer and more toned."),
           ("Noni, moringa and argan extracts", "support the look of elasticity and a more youthful appearance."),
           ("Sodium hyaluronate", "a form of hyaluronic acid that boosts hydration."),
           ("Shea butter and cocoa seed butter", "rich butters that soften and nourish.")),
      how("Apply to thoroughly cleansed, dry skin on the face and neck, avoiding the eye area.",
          "Leave on as a treatment mask, following the timing on the pack.",
          "Remove with warm water and a damp cloth.",
          "Follow with your usual toner and moisturiser.")],
     [("Brand", "Elemis"), ("Product Name", "Pro-Collagen Marine Mask"), ("Product Type", "Firming cream face mask"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Concern", "Fine lines, loss of firmness and dryness"),
      ("Key Ingredients", "Padina Pavonica, noni, moringa, argan, sodium hyaluronate, shea and cocoa butters"), ("Best For", "A weekly firming and hydrating treatment")],
     [("Pro-Collagen in mask form", "the marine focus of the Elemis Pro-Collagen range in a rich treatment mask."),
      ("Firmer-looking skin", "Padina Pavonica and botanical extracts help skin look toned and more elastic."),
      ("Deep comfort", "hyaluronate and nourishing butters leave dry skin soft and cushioned."),
      ("A spa-style ritual at home", "a rich, creamy mask that turns a quiet evening into a treatment – and a lovely gift for skincare lovers.")],
     [("Does it actually contain collagen?", "The 'Pro-Collagen' name refers to the range's focus on firmer, more elastic-looking skin. The key active is the marine algae Padina Pavonica, alongside noni, moringa and argan extracts."),
      ("Is it suitable for dry or mature skin?", "Yes. It is a rich cream mask that hydrates and nourishes, which makes it a good match for dry skin and anyone concerned about fine lines and firmness."),
      ("Does it have a scent?", "Yes, it contains fragrance. If your skin is very sensitive, patch test first.")],
     "done",
     "EAN 0641628002306 = Superdrug (Elemis Pro-Collagen Marine Mask 50ml); stockfile also lists 0641628601318. 50ml = John Lewis + Superdrug + Escentual. Cream mask = John Lewis + Escentual. "
     "Padina Pavonica, noni, moringa, argan, sodium hyaluronate, shea, cocoa seed butter = John Lewis + Superdrug. Firming/elasticity/hydration/wrinkle appearance = John Lewis + Superdrug + Escentual. Contains fragrance = Superdrug INCI. "
     "Sunday Times Style Beauty Award 2020 (John Lewis badge only) left out. How to use: only Escentual gives directions (twice a week, coin-sized amount, 8–10 min, remove with warm damp cloth) – kept general and pointed to pack timing. "
     "Vegan (John Lewis only) and chlorella (Escentual only) left out. Supplier gender Women kept (retailers market it unisex/women).")

write_outputs(OUT)
