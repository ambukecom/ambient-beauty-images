import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c23"
IS = "Isntree"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SC = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Aloe Soothing Gel Moisture 150ml
item("Skincare", "8809236798093", "Isntree Aloe Soothing Gel Moisture 150ml", IS, "Unisex", "17.49", 3,
     "Face Gel", "150", "ml", "face-moisturizer", SC, {"product-form": ["Gel"]},
     [IS, "Unisex", "Skincare", "Soothing Gel", "Aloe Vera", "Hydrating", "Korean Skincare"],
     ("Isntree Aloe Soothing Gel Moisture 150ml – 80% Aloe Soothing Gel",
      "Shop Isntree Aloe Soothing Gel Moisture 150ml, an 80% aloe vera gel with centella and hyaluronic acid to calm and hydrate. Free UK delivery over £40."),
     "A cooling, quick-absorbing aloe gel that calms hot, tight skin and floods it with moisture – made with 80% aloe vera leaf juice, centella and hyaluronic acid.",
     "Isntree Aloe Soothing Gel Moisture 150ml is a unisex soothing gel for the face and body, suitable for all skin types and gentle enough for the whole family. "
     "The Moisture version is made for skin that feels tight or dehydrated: aloe vera leaf juice makes up 80% of the formula and is the very first ingredient, "
     "backed by hyaluronic acid and polyglutamic acid to hold water in the skin. Centella asiatica, liquorice root, panthenol and allantoin help calm redness and discomfort. "
     "The gel sinks in quickly with a refreshing, cooling feel rather than leaving a sticky layer.",
     [keys(("Aloe vera leaf juice (80%)", "the base of the gel, soothing and hydrating skin that feels hot or tight."),
           ("Sodium hyaluronate and polyglutamic acid", "humectants that attract and hold moisture."),
           ("Centella asiatica and liquorice root extracts", "plant extracts that help calm the look of redness."),
           ("Panthenol and allantoin", "comforting, skin-softening helpers.")),
      how("After cleansing (and toning), smooth a suitable amount over the face and pat in until absorbed.",
          "Use morning and evening.",
          "For an extra-soothing moment, apply a thicker layer as a short mask, or use it on the body after sun or shaving.",
          "Keep it in the fridge for an even more cooling feel.")],
     [("Brand", IS), ("Product Name", "Aloe Soothing Gel Moisture"), ("Product Type", "Soothing face and body gel"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for tight, dry or irritated skin"),
      ("Key Ingredients", "80% aloe vera leaf juice, hyaluronic acid, polyglutamic acid, centella, panthenol"), ("Best For", "Daily soothing hydration – especially in summer or after sun")],
     [("Instant cool-down", "a fresh, cooling gel that brings comfort to warm, stressed skin."),
      ("More moisture than a plain aloe gel", "hyaluronic and polyglutamic acids give the Moisture type extra hydrating power."),
      ("One tube, many uses", "works as a light moisturiser, a quick soothing mask or an after-sun body gel."),
      ("Family friendly", "a gentle formula that everyone in the household can share.")],
     [("What is the difference between the Moisture and Fresh types?", "The Moisture type is designed for skin that needs more hydration and feels tight, while the Fresh type is aimed at a lighter, more refreshing finish."),
      ("Can I use it on my body as well as my face?", "Yes. It works well as a body gel, for example on shoulders and arms after time in the sun."),
      ("Can I use it instead of my moisturiser?", "On oily or combination skin it can be enough on its own. Drier skin types may prefer to layer a cream on top, especially in winter.")],
     "done",
     "No retailer page shows EAN 8809236798093 (not found online); name/size match supplier. 150ml + Moisture type = Hello Seoul UK + Little Wonderland DE. "
     "80% aloe vera leaf juice = Hello Seoul + Little Wonderland; aloe juice first in INCI = Hello Seoul + INCIDecoder. Sodium hyaluronate, polyglutamic acid, centella, licorice root, panthenol, allantoin = Hello Seoul + Little Wonderland INCI. "
     "All skin types = Little Wonderland; whole family / tight skin / quickly absorbed / cooling = Hello Seoul. Mask, body gel, fridge use = Hello Seoul; morning and evening pat-in = Little Wonderland. "
     "Moisture vs Fresh FAQ kept general. Origin (California, Hello Seoul only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 C-Niacin Toning Ampoule 50ml
item("Skincare", "8809187049350", "Isntree C-Niacin Toning Ampoule 50ml", IS, "Unisex", "21.99", 5,
     "Face Serum", "50", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Serum", "Ampoule", "Vitamin C", "Niacinamide", "Brightening", "Korean Skincare"],
     ("Isntree C-Niacin Toning Ampoule 50ml – Vitamin C & Niacinamide Serum",
      "Shop Isntree C-Niacin Toning Ampoule 50ml, a light brightening serum with vitamin C, niacinamide and sea buckthorn for dull, uneven skin tone."),
     "A lightweight brightening ampoule that pairs a stable vitamin C with niacinamide and sea buckthorn to bring dull, uneven skin back to a clearer, more even tone.",
     "Isntree C-Niacin Toning Ampoule 50ml is a unisex brightening serum for dull, uneven or dehydrated skin. "
     "The 'C' and 'Niacin' in its name come from its two hero actives: 3-O-ethyl ascorbic acid, a stable form of vitamin C, and niacinamide, together targeting the look of dark spots and a lacklustre tone. "
     "Sea buckthorn fruit extract adds a vitamin-rich boost, while panthenol and hyaluronic acid keep skin hydrated and support the moisture barrier. "
     "The texture is light and fast-absorbing, sinking in without stickiness so it layers easily under moisturiser.",
     [keys(("3-O-ethyl ascorbic acid", "a stable vitamin C derivative that helps skin look brighter."),
           ("Niacinamide", "helps even out the look of skin tone and dark spots."),
           ("Sea buckthorn fruit extract", "a vitamin-rich fruit extract at the heart of the ampoule."),
           ("Panthenol and hyaluronic acid", "hydrate and help support the skin's moisture barrier.")),
      how("After cleansing and toning, take 2–3 drops in your palm.",
          "Apply over the whole face or on areas of concern and pat gently until absorbed.",
          "Follow with moisturiser, and use sunscreen during the day.")],
     [("Brand", IS), ("Product Name", "C-Niacin Toning Ampoule"), ("Product Type", "Brightening ampoule (serum)"),
      ("Volume", "50ml / 1.69 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dull, uneven or dehydrated skin"),
      ("Key Ingredients", "Vitamin C derivative, niacinamide, sea buckthorn, panthenol, hyaluronic acid"), ("Best For", "Morning or evening brightening care")],
     [("Two brighteners in one", "vitamin C and niacinamide work side by side for a more even-looking complexion."),
      ("Weightless feel", "a fast-absorbing ampoule that never feels tacky."),
      ("Brightening plus hydration", "panthenol and hyaluronic acid stop the routine from feeling drying."),
      ("Easy to slot in", "just a few drops between toner and moisturiser.")],
     [("Can I use it with other vitamin C products?", "It already contains a vitamin C derivative, so you generally won't need a second vitamin C serum. If you do layer actives, introduce them gradually."),
      ("Is it suitable for sensitive skin?", "It is designed as a gentle daily ampoule, but sensitivity varies, so patch test first. Do not apply to broken or wounded skin."),
      ("Can I use it in the morning?", "Yes. It can be used morning and evening – in the morning, always finish with sunscreen.")],
     "done",
     "EAN 8809187049350 = Vitacost (UPC) + Dodoskin (SKU). 50ml = Vitacost + Dodoskin + StyleKorean. Sea buckthorn + niacinamide = Dodoskin + StyleKorean + Vitacost; 3-O-ethyl ascorbic acid = StyleKorean + Vitacost; "
     "panthenol = Dodoskin + StyleKorean + Vitacost; hyaluronic acid = StyleKorean + Vitacost (sodium hyaluronate). Brightening, dark spots, moisture barrier = StyleKorean + Dodoskin. Light, non-sticky = Dodoskin + StyleKorean. "
     "2–3 drops, pat in = StyleKorean + Vitacost; don't apply on wounds = Vitacost. All skin types = Dodoskin (StyleKorean lists normal/combination/oily/dry). Nahdi lists a 'renewed' version – check pack. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Chestnut BHA 0.9% Clear Toner 200ml
item("Skincare", "8809800940156", "Isntree Chestnut BHA 0.9% Clear Toner 200ml", IS, "Unisex", "20.49", 5,
     "Face Toner", "200", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "BHA", "Exfoliating", "Pore Care", "Korean Skincare"],
     ("Isntree Chestnut BHA 0.9% Clear Toner 200ml – Exfoliating Pore Toner",
      "Shop Isntree Chestnut BHA 0.9% Clear Toner 200ml, a gentle exfoliating toner with BHA and chestnut shell for clogged pores. Free UK delivery over £40."),
     "A clear, watery exfoliating toner that gently dissolves dead skin and blackheads with 0.9% BHA and chestnut shell extract.",
     "Isntree Chestnut BHA 0.9% Clear Toner 200ml is a unisex daily exfoliating toner for oily, combination and acne-prone skin, gentle enough for many sensitive skins. "
     "Its BHA is 0.9% betaine salicylate, a gentle salicylic acid alternative that helps loosen dead skin cells and the build-up that clogs pores. "
     "The 'Chestnut' in the name is chestnut shell extract, valued for its antioxidant properties, joined by purslane and willow bark to help calm the look of redness. "
     "The result is a light, non-sticky toner that leaves skin feeling clearer and smoother.",
     [keys(("Betaine salicylate (0.9%)", "a gentle BHA that helps clear dead skin and congestion from pores."),
           ("Chestnut shell extract", "an antioxidant-rich extract that gives the toner its name."),
           ("Purslane and willow bark extracts", "help soothe and calm the look of redness."),
           ("Panthenol and sodium hyaluronate", "keep skin hydrated while it exfoliates.")),
      how("After cleansing, apply to a cotton pad or into your hands.",
          "Gently swipe or pat over the face, avoiding the eye area.",
          "Follow with serum and moisturiser.",
          "If you are new to exfoliating toners, start with a few evenings a week, and use sunscreen during the day.")],
     [("Brand", IS), ("Product Name", "Chestnut BHA 0.9% Clear Toner"), ("Product Type", "Exfoliating BHA toner"),
      ("Volume", "200ml / 6.76 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination, congested and acne-prone skin"),
      ("Key Ingredients", "0.9% betaine salicylate, chestnut shell extract, purslane, willow bark, panthenol"), ("Best For", "Daily pore care and smoother-looking texture")],
     [("Gentle everyday exfoliation", "a mild BHA that is easy to work into a daily routine."),
      ("Clearer-looking pores", "helps lift away the dead skin and oil that lead to blackheads."),
      ("Calm while it clears", "soothing botanicals and hydrators balance the exfoliating action."),
      ("Big 200ml bottle", "plenty for daily cotton-pad use.")],
     [("Is betaine salicylate the same as salicylic acid?", "It is a gentler salicylic acid alternative. It exfoliates more mildly, which makes the toner easier for regular use on reactive skin."),
      ("Can I use it every day?", "Many people use it daily. If your skin is new to BHA, start with a few evenings a week and build up as your skin allows."),
      ("Do I need sunscreen with it?", "Yes. As with any exfoliating product, use a broad-spectrum sunscreen during the day.")],
     "done",
     "No retailer page shows EAN 8809800940156 (Nahdi/StyleKorean/Mirai show no barcode); name/size match supplier. 200ml = StyleKorean + Mirai + McGrocer + Vitacost. "
     "BHA = betaine salicylate 0.9% per Skinsort INCI + StyleKorean (Mirai calls it salicylic acid – INCI used). Chestnut shell extract = StyleKorean + Skinsort INCI. Purslane = StyleKorean + McGrocer + INCI; willow bark = McGrocer + INCI; panthenol + sodium hyaluronate = INCI. "
     "Oily/combination/acne-prone + sensitive = StyleKorean + McGrocer (+ Mirai). Cotton pad or hands after cleansing = all three; sunscreen = StyleKorean + Mirai. Clinical/timeline claims (Mirai only) left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Green Tea Fresh Cleanser 120ml
item("Skincare", "8809738592236", "Isntree Green Tea Fresh Cleanser 120ml", IS, "Unisex", "19.99", 1,
     "Cleansing Gel", "120", "ml", "face-cleanser", SC, {},
     [IS, "Unisex", "Skincare", "Cleanser", "Green Tea", "Oil Control", "Face Wash", "Korean Skincare"],
     ("Isntree Green Tea Fresh Cleanser 120ml – Oil Control Face Wash",
      "Shop Isntree Green Tea Fresh Cleanser 120ml, a green tea face wash with four hyaluronic acids that clears excess oil and keeps skin soft and fresh."),
     "A refreshing green tea face wash that whips into a dense foam, lifting away excess oil while four types of hyaluronic acid keep skin soft.",
     "Isntree Green Tea Fresh Cleanser 120ml is a unisex daily face wash from the Green Tea Fresh range, especially suited to combination and oily skin. "
     "It lathers into a rich, dense foam packed with green tea, helping clear away impurities and the shine that builds up through the day. "
     "Anti Sebum P, a botanical complex, targets greasiness, while four forms of hyaluronic acid stop the cleanse from leaving skin tight. "
     "Skin is left feeling clean, fresh and balanced rather than stripped.",
     [keys(("Green tea", "the signature ingredient of the range, used in several forms for a fresh, clarifying cleanse."),
           ("Anti Sebum P", "a botanical complex that helps reduce excess oil and greasiness."),
           ("Four types of hyaluronic acid", "help keep skin soft and moist after cleansing.")),
      how("Dispense a small amount onto damp hands and lather with water.",
          "Massage gently over the whole face.",
          "Rinse thoroughly with lukewarm water. Use morning and evening.")],
     [("Brand", IS), ("Product Name", "Green Tea Fresh Cleanser"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "120ml / 4.05 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for combination to oily skin"),
      ("Key Ingredients", "Green tea, Anti Sebum P, four hyaluronic acids"), ("Best For", "Twice-daily cleansing for shine-prone skin")],
     [("Fresh, not stripped", "cuts through oil while hyaluronic acid keeps skin comfortable."),
      ("Dense, cushiony lather", "a little goes a long way."),
      ("Shine control from step one", "starts an oil-balancing routine right at the cleanse."),
      ("Pairs with the range", "follow with the Green Tea Fresh Toner, Serum and Emulsion.")],
     [("Is it suitable for dry skin?", "It is designed for all skin types and is especially good for combination and oily skin. The hyaluronic acids help prevent tightness, but very dry skin may prefer a creamier cleanser."),
      ("Does it remove make-up?", "It is a daily foaming cleanser for impurities and oil. For heavy or long-wear make-up, use an oil or balm cleanser first."),
      ("Is it a gel or a foam?", "It lathers into a dense foam when worked with water on damp hands.")],
     "done",
     "EAN 8809738592236 = Dodoskin (SKU). 120ml = Dodoskin + Lyko + Stylevana UK + Vitacost. Dense foam, green tea, Anti Sebum P, 4 hyaluronic acids = Dodoskin + Lyko. Combination-to-oily = Lyko; all skin types = Dodoskin. "
     "Lather, massage, rinse lukewarm = Dodoskin + Lyko. Supplier form 'Cleansing Gel' kept in sheet, but retailers describe a foaming cleanser – described as foam. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Green Tea Fresh Emulsion 120ml
item("Skincare", "8809541190254", "Isntree Green Tea Fresh Emulsion 120ml", IS, "Unisex", "19.49", 5,
     "Face Serum", "120", "ml", "face-moisturizer", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Emulsion", "Moisturiser", "Green Tea", "Oil Control", "Korean Skincare"],
     ("Isntree Green Tea Fresh Emulsion 120ml – Lightweight Moisturiser",
      "Shop Isntree Green Tea Fresh Emulsion 120ml, a light green tea moisturiser with centella that balances oil for oily skin. Free UK delivery over £40."),
     "A light, non-greasy green tea emulsion that balances oil and moisture, with centella and ginkgo to keep skin calm.",
     "Isntree Green Tea Fresh Emulsion 120ml is a unisex lightweight moisturiser for all skin types, especially oily and acne-prone skin that dislikes heavy creams. "
     "Green tea leaf extract sits right at the top of the ingredient list, helping keep shine in check while topping up hydration. "
     "Centella asiatica brings a soothing touch suited to sensitive skin, and ginkgo leaf and blueberry extracts round out the plant-rich formula. "
     "The soft lotion texture absorbs quickly, leaving skin comfortable and matte-fresh rather than greasy.",
     [keys(("Green tea leaf extract", "the second ingredient after water, helping balance oil and moisture."),
           ("Centella asiatica extract", "a soothing extract for stressed or sensitive skin."),
           ("Ginkgo leaf and blueberry extracts", "plant extracts that complete the fresh, revitalising formula.")),
      how("After toner, take a moderate amount.",
          "Spread gently over the face from the centre outwards.",
          "Pat lightly until absorbed. Use morning and evening.")],
     [("Brand", IS), ("Product Name", "Green Tea Fresh Emulsion"), ("Product Type", "Lightweight emulsion (lotion moisturiser)"),
      ("Volume", "120ml / 4.05 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially oily, acne-prone and sensitive skin"),
      ("Key Ingredients", "Green tea leaf extract, centella asiatica, ginkgo, blueberry"), ("Best For", "Light daily moisture – great in warm weather")],
     [("Moisture without the shine", "hydrates while helping keep oily areas balanced."),
      ("Feather-light texture", "absorbs quickly and sits well under sunscreen and make-up."),
      ("Soothing botanicals", "centella helps calm skin that is easily upset."),
      ("Completes the Green Tea routine", "the moisturising step after the Green Tea Fresh Toner.")],
     [("What is an emulsion?", "An emulsion is a lighter, more fluid alternative to a cream – it moisturises without a heavy feel, which suits oily skin and humid weather."),
      ("Is it enough as my only moisturiser?", "For oily and combination skin it usually is. Drier skin may like to add a richer cream on top, especially at night."),
      ("Will it clog pores?", "It is a lightweight, non-greasy formula made with oily and acne-prone skin in mind.")],
     "done",
     "EAN 8809541190254 = Superdrug Marketplace (120g) + Dodoskin (SKU, 120ml). Size 120ml per Dodoskin/Stylevana/Vitacost (Superdrug says 120g). "
     "Green tea leaf extract + centella + ginkgo + blueberry = Superdrug + Dodoskin INCI; green tea 2nd ingredient = Dodoskin INCI. Oil/moisture balance = Superdrug + Dodoskin. Lightweight non-greasy = Superdrug + Dodoskin review. "
     "All skin types = Superdrug + Dodoskin; oily/acne-prone = Superdrug; sensitive = Dodoskin. How to use = Dodoskin only. Jeju origin left out. Supplier form 'Face Serum' kept in sheet; listed as emulsion moisturiser (face-moisturizer taxonomy). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Green Tea Fresh Serum 50ml
item("Skincare", "8809738322154", "Isntree Green Tea Fresh Serum 50ml", IS, "Unisex", "24.99", 4,
     "Face Serum", "50", "ml", "face-serum", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Serum", "Green Tea", "Oil Control", "Niacinamide", "Korean Skincare"],
     ("Isntree Green Tea Fresh Serum 50ml – 77% Green Tea Oil Control Serum",
      "Shop Isntree Green Tea Fresh Serum 50ml, a light serum with 77% green tea extract and niacinamide to control oil and hydrate. Free UK delivery over £40."),
     "A lightweight, oil-balancing serum built on 77% green tea extract, with niacinamide and panthenol for fresh, hydrated skin.",
     "Isntree Green Tea Fresh Serum 50ml is a unisex lightweight serum for combination, oily and dehydrated skin – skin that is shiny on the surface but still thirsty underneath. "
     "Green tea extract makes up 77% of the formula, helping keep excess sebum in check while adding moisture, and Anti Sebum P supports clearer-looking pores. "
     "Niacinamide helps brighten the look of skin tone, panthenol and allantoin soothe, and adenosine targets the appearance of fine lines. "
     "Its fluid texture absorbs quickly, so it also works as a smooth base before make-up.",
     [keys(("Green tea extract (77%)", "the core of the serum, balancing oil and moisture."),
           ("Anti Sebum P", "helps control sebum and the look of clogged pores."),
           ("Niacinamide", "helps brighten and even out skin tone."),
           ("Panthenol, allantoin and adenosine", "soothe skin and help smooth the look of fine lines.")),
      how("After toner, apply 2–3 drops to the whole face.",
          "Tap lightly with your palms to help it absorb.",
          "Follow with a moisturiser, such as the Green Tea Fresh Emulsion.")],
     [("Brand", IS), ("Product Name", "Green Tea Fresh Serum"), ("Product Type", "Lightweight oil-control serum"),
      ("Volume", "50ml / 1.69 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for combination, oily and dehydrated skin"),
      ("Key Ingredients", "77% green tea extract, niacinamide, panthenol, adenosine"), ("Best For", "Daily shine control and hydration, morning and evening")],
     [("Hydrates oily skin properly", "adds moisture without the heaviness oily skin hates."),
      ("Less midday shine", "green tea and Anti Sebum P help keep sebum under control."),
      ("Brighter and smoother", "niacinamide and adenosine add tone-evening and fine-line care."),
      ("A make-up-friendly base", "absorbs fast and leaves a smooth finish for foundation.")],
     [("Is it suitable for dehydrated but oily skin?", "Yes – that is exactly who it is designed for. It adds lightweight hydration while helping keep shine under control."),
      ("Can I use it under make-up?", "Yes. It absorbs quickly and works as a smooth base before foundation."),
      ("How does it differ from the Green Tea Fresh Toner?", "The toner is a watery first step after cleansing, while the serum is a more concentrated treatment with added niacinamide and adenosine, applied after toner.")],
     "done",
     "EAN 8809738322154 = Superdrug Marketplace + Dodoskin (SKU). 50ml = Superdrug title + Dodoskin + Vitacost (Superdrug description also says 50g). 77% green tea extract = Superdrug + Dodoskin (+ Yami title). "
     "Oil control, moisture, brightening, fine lines, make-up base = Superdrug + Dodoskin. Anti Sebum P, niacinamide, panthenol, adenosine, allantoin = Dodoskin; niacinamide + panthenol also Yami title. "
     "Combination/oily/dehydrated = Superdrug; all skin types = Dodoskin. 2–3 drops, tap in = Dodoskin. Jeju origin left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Green Tea Fresh Toner 200ml
item("Skincare", "8809541190421", "Isntree Green Tea Fresh Toner 200ml", IS, "Unisex", "19.99", 5,
     "Face Toner", "200", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "Green Tea", "Oil Control", "Hydrating", "Korean Skincare"],
     ("Isntree Green Tea Fresh Toner 200ml – 80% Green Tea Oil Control Toner",
      "Shop Isntree Green Tea Fresh Toner 200ml, a refreshing 80% green tea toner with centella and hyaluronic acid for oily and combination skin types."),
     "A refreshing, watery toner made with 80% green tea leaf extract that helps tame oil and wakes up tired-looking skin.",
     "Isntree Green Tea Fresh Toner 200ml is a unisex hydrating toner for oily and combination skin. "
     "Green tea leaf extract makes up 80% of the formula, helping control excess oil, refine the look of skin texture and leave a calm, revitalised feel. "
     "Hydrolysed hyaluronic acid adds lightweight hydration, while centella asiatica, allantoin and blueberry extract bring soothing and antioxidant care. "
     "It feels light and refreshing on the skin and preps it for the serum and moisturiser that follow.",
     [keys(("Green tea leaf extract (80%)", "helps balance oil and revitalise tired-looking skin."),
           ("Hydrolysed hyaluronic acid", "adds a light layer of hydration."),
           ("Centella asiatica and allantoin", "soothing ingredients for skin that is easily irritated."),
           ("Blueberry fruit extract", "an antioxidant-rich fruit extract.")),
      how("After cleansing, soak a cotton pad and sweep gently over the face.",
          "Or pour a little into your palms and pat into the skin.",
          "Follow with serum and moisturiser.")],
     [("Brand", IS), ("Product Name", "Green Tea Fresh Toner"), ("Product Type", "Hydrating oil-control toner"),
      ("Volume", "200ml / 6.76 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily and combination skin"),
      ("Key Ingredients", "80% green tea leaf extract, hydrolysed hyaluronic acid, centella, blueberry"), ("Best For", "Morning and evening toning – a fresh start in warm weather")],
     [("A fresh wake-up for skin", "a cool, light toner that revives dull, tired-looking skin."),
      ("Helps keep shine down", "green tea-rich formula made for oily and combination types."),
      ("Hydration without heaviness", "hyaluronic acid adds moisture with nothing sticky left behind."),
      ("Cotton pad or hands", "use it to sweep away the last traces after cleansing, or pat it in.")],
     [("Is it an exfoliating toner?", "No. It is a hydrating, oil-balancing toner without exfoliating acids, so it can be used every morning and evening."),
      ("Why is the toner slightly tinted?", "The high level of green tea extract can give the liquid a light natural tea tint."),
      ("Which products go with it?", "It is the toner step of the Green Tea Fresh range, which also includes a cleanser, serum and emulsion.")],
     "done",
     "EAN 8809541190421 = Superdrug Marketplace (200ml). 200ml = Superdrug + Soko Glam + Vitacost. 80% green tea leaf extract = Soko Glam + Yami title. Centella, hydrolysed HA, allantoin, blueberry = Soko Glam + Superdrug INCI. "
     "Oil control, refine texture, revitalise tired skin = Superdrug + Soko Glam. Oily/combination = Soko Glam + Yami. Cotton pad or pat-in = Soko Glam. Tea tint = Soko Glam reviewer (general wording). "
     "'No exfoliating acids' based on Superdrug/Soko INCI (no AHA/BHA listed). Jeju/organic origin left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Hyaluronic Acid Low pH Cleansing Foam 150ml
item("Skincare", "8809686389391", "Isntree Hyaluronic Acid Low pH Cleansing Foam 150ml", IS, "Women", "20.99", 1,
     "Face Wash", "150", "ml", "face-cleanser", SC, {},
     [IS, "Women", "Skincare", "Cleanser", "Cleansing Foam", "Hyaluronic Acid", "Low pH", "Korean Skincare"],
     ("Isntree Hyaluronic Acid Low pH Cleansing Foam 150ml – Gentle Cleanser",
      "Shop Isntree Hyaluronic Acid Low pH Cleansing Foam 150ml, a soft, creamy low-pH face wash with hyaluronic acid that cleans without stripping skin."),
     "A soft, creamy low-pH cleansing foam that washes away impurities while hyaluronic acid keeps skin feeling moist and supple.",
     "Isntree Hyaluronic Acid Low pH Cleansing Foam 150ml is a gentle daily face wash for women, kind to dry and sensitive skin. "
     "As the name says, it is formulated with a low pH to cleanse without upsetting the skin's natural balance, so faces feel fresh rather than tight or squeaky. "
     "Eight types of hyaluronic acid help keep moisture in, supported by centella asiatica, panthenol, ceramide NP and beta-glucan. "
     "It lathers into a cushiony, creamy foam that rinses away excess oil and impurities easily.",
     [keys(("Eight types of hyaluronic acid", "help skin stay moist and supple through the cleanse."),
           ("Centella asiatica and panthenol", "soothing, comforting ingredients."),
           ("Ceramide NP and beta-glucan", "support a soft, healthy-feeling skin barrier."),
           ("Amino-acid-type cleansers", "mild cleansing agents for a gentle lather.")),
      how("Moisten your face with lukewarm water.",
          "Work an appropriate amount into a lather and massage over the face in light circular motions.",
          "Rinse thoroughly with lukewarm water and pat dry. Suitable for morning and evening use.")],
     [("Brand", IS), ("Product Name", "Hyaluronic Acid Low pH Cleansing Foam"), ("Product Type", "Low-pH foaming face cleanser"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types; kind to dry and sensitive skin"),
      ("Key Ingredients", "Eight hyaluronic acids, centella, panthenol, ceramide NP"), ("Best For", "Gentle twice-daily cleansing")],
     [("Clean without the tightness", "a low-pH formula that leaves skin soft, not stripped."),
      ("Creamy, cushiony lather", "a rich foam that feels gentle on the face."),
      ("Hydrating cleanse", "hyaluronic acid and ceramide help skin feel moist after rinsing."),
      ("An everyday essential", "mild enough for morning and evening use.")],
     [("Why does a low pH matter in a cleanser?", "Skin is naturally slightly acidic. A low-pH cleanser is designed to clean without disturbing that balance as much as many traditional foaming washes, which helps skin feel comfortable afterwards."),
      ("Is it good for dry skin?", "Yes. The hyaluronic acids and ceramide help it cleanse without leaving dry skin feeling tight."),
      ("Can men use it too?", "It is listed for women, but its gentle formula suits anyone looking for a mild daily face wash.")],
     "done",
     "No retailer page shows EAN 8809686389391 (Lookfantastic/Lyko show none); name/size match supplier. 150ml = Lookfantastic + Lyko + Vitacost. Low pH = Lookfantastic + Lyko. Hyaluronic acid = LF + Lyko; eight types = LF + Lyko reviewer. "
     "Centella, panthenol, ceramide NP, beta-glucan, amino acids = LF. Soft creamy foam = LF + Lyko reviewer. How to use = LF + Lyko. Dry/sensitive suitability = Lyko reviews (general wording). Numeric pH not stated anywhere – left out. "
     "Supplier gender Women kept (product is marketed as unisex by retailers).")

# ---------------------------------------------------------------- 9 Hyaluronic Acid Moist Cream 100ml
item("Skincare", "8809686383559", "Isntree Hyaluronic Acid Moist Cream 100ml", IS, "Unisex", "23.49", 1,
     "Face Cream", "100", "ml", "face-moisturizer", SC, {"product-form": ["Cream"]},
     [IS, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Hyaluronic Acid", "Hydrating", "Korean Skincare"],
     ("Isntree Hyaluronic Acid Moist Cream 100ml – Hydrating Face Cream",
      "Shop Isntree Hyaluronic Acid Moist Cream 100ml, a rich, non-greasy moisturiser with five hyaluronic acids and shea butter for plump, hydrated skin."),
     "A rich yet non-greasy moisture cream that uses five molecular weights of hyaluronic acid and shea butter to leave skin plump and supple.",
     "Isntree Hyaluronic Acid Moist Cream 100ml is a unisex hydrating face cream for all skin types, and a comforting choice for dry and normal skin. "
     "Five molecular weights of hyaluronic acid deliver moisture to different layers of the skin, so it looks plumper and smoother. "
     "Shea butter, ceramide NP and cholesterol help support the moisture barrier, while panthenol, betaine and glycerin keep skin soft and comfortable. "
     "The cushiony texture melts in without greasiness, leaving a fresh, dewy finish.",
     [keys(("Five types of hyaluronic acid", "different molecular sizes hydrate skin at several levels."),
           ("Shea butter", "nourishes and helps lock in moisture."),
           ("Ceramide NP and cholesterol", "support a healthy-feeling skin barrier."),
           ("Panthenol, betaine and glycerin", "soothe and draw moisture into the skin.")),
      how("Use morning and night as the last step of your skincare routine.",
          "Take a pea-sized amount and spread it over the whole face.",
          "Pat gently to help it absorb.")],
     [("Brand", IS), ("Product Name", "Hyaluronic Acid Moist Cream"), ("Product Type", "Hydrating face cream"),
      ("Volume", "100ml / 3.38 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry, normal and combination skin"),
      ("Key Ingredients", "Five hyaluronic acids, shea butter, ceramide NP, panthenol"), ("Best For", "Daily hydration morning and night – a winter staple")],
     [("Deep, layered hydration", "five hyaluronic acid sizes work at different depths."),
      ("Rich but never greasy", "a cushiony cream that sinks in and leaves a soft glow."),
      ("Barrier support", "shea butter and ceramide help keep moisture where it belongs."),
      ("Generous 100ml jar", "plenty for twice-daily use.")],
     [("Is it heavy enough for very dry skin?", "It is a rich moisture cream designed for dry skin, yet it absorbs without greasiness, so it works for normal and combination skin too."),
      ("Can I wear it under make-up?", "Yes. Once it has absorbed it leaves a smooth, dewy base for foundation."),
      ("Why five types of hyaluronic acid?", "Different molecular sizes hydrate different layers of the skin, giving more even, longer-feeling hydration than a single type.")],
     "done",
     "No retailer page shows EAN 8809686383559 (Lookfantastic/StyleKorean show none); name/size match supplier. 100ml = Lookfantastic + StyleKorean + Vitacost. Five molecular weights of HA = Lookfantastic + StyleKorean. Shea butter = LF + StyleKorean. "
     "Ceramide NP, panthenol, cholesterol, beta-glucan = LF; betaine + glycerin = StyleKorean (+ glycerin LF). Rich/cushiony, non-greasy = LF + StyleKorean. Last step, pat in = LF + StyleKorean. "
     "All skin types = LF; dry/normal/combination = StyleKorean. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Hyaluronic Acid Toner 200ml
item("Skincare", "8809540517533", "Isntree Hyaluronic Acid Toner 200ml", IS, "Unisex", "19.99", 5,
     "Face Toner", "200", "ml", "face-toner", SC, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "Hyaluronic Acid", "Hydrating", "Dry Skin", "Korean Skincare"],
     ("Isntree Hyaluronic Acid Toner 200ml – Hydrating Toner for Dry Skin",
      "Shop Isntree Hyaluronic Acid Toner 200ml, a hydrating toner with hyaluronic acid, birch sap and trehalose for dewy, plump skin. Free UK delivery over £40."),
     "A slightly silky hydrating toner that drenches skin in hyaluronic acid, with birch sap and trehalose for a dewy, plumped look.",
     "Isntree Hyaluronic Acid Toner 200ml is a unisex hydrating toner for all skin types, especially dry and sensitive skin. "
     "It is built around a concentrated hyaluronic acid solution with three types of hyaluronic acid to help hold moisture in and support the moisture barrier. "
     "Trehalose, birch sap and phyto-oligo add further moisture-locking care, and panthenol, aloe and beta-glucan help soothe. "
     "The clear, slightly gel-like liquid absorbs quickly without stickiness, leaving skin dewy and ready for the next step.",
     [keys(("Hyaluronic acid (three types)", "a concentrated hyaluronic acid solution for lasting hydration."),
           ("Trehalose and phyto-oligo", "help limit moisture loss."),
           ("Birch sap", "a hydrating plant sap."),
           ("Panthenol, aloe and beta-glucan", "comforting, soothing ingredients.")),
      how("After cleansing, soak a cotton pad and sweep across the face, or pat in with your hands.",
          "For an extra hydration boost, leave soaked cotton pads on drier areas for a few minutes.",
          "Follow with serum and moisturiser.")],
     [("Brand", IS), ("Product Name", "Hyaluronic Acid Toner"), ("Product Type", "Hydrating toner"),
      ("Volume", "200ml / 6.76 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry and sensitive skin"),
      ("Key Ingredients", "Hyaluronic acid, trehalose, birch sap, phyto-oligo, panthenol"), ("Best For", "Daily hydrating prep, morning and night")],
     [("A big drink for thirsty skin", "a hyaluronic-acid-rich toner that leaves skin dewy and plump."),
      ("Non-sticky finish", "the gel-like liquid sinks in fast with no tacky feel."),
      ("DIY toner mask", "soak cotton pads for a quick hydrating mask."),
      ("Gentle on sensitive skin", "a calm, hydrating step without exfoliating acids.")],
     [("Is it a watery or a thick toner?", "It is a clear, slightly gel-like liquid – a little more substantial than water, but it absorbs quickly without stickiness."),
      ("Can I use it as a mask?", "Yes. Soak cotton pads and leave them on the skin for a few minutes for extra hydration."),
      ("Can I use it alongside exfoliating products?", "Yes. As a gentle hydrating toner without exfoliating acids, it is a good way to replenish moisture on days you use an exfoliant or retinoid.")],
     "done",
     "EAN 8809540517533 = McGrocer (EAN) + Dodoskin (SKU). 200ml = McGrocer + Dodoskin + Vitacost. Hyaluronic acid (3 types, 50% aqueous solution) + phyto-oligo = Dodoskin; concentrated HA, trehalose, birch sap, phyto oligo = McGrocer. "
     "Panthenol, aloe, beta-glucan = McGrocer INCI. Non-sticky = Dodoskin + McGrocer; gel-type liquid = McGrocer + Dodoskin reviewer. All skin types + dry = Dodoskin + McGrocer; sensitive = McGrocer. "
     "Cotton pad + soaked-pad mask = Dodoskin. A 'Toner Plus' version exists (Shopee/Oz Hair) – unclear if supplier stock is original or Plus; not mentioned in listing, check pack. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
