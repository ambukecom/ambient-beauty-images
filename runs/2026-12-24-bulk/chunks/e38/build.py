import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e38"
MX = "Mixsoon"
SK = GPC["skin-care"]


def item(bc, title, price, qty, form, size, unit, cat, mf, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Skincare", bc=bc, title=title, vendor=MX, type="Skincare", gender="Unisex", cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=SK, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)


def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))


# ---------------------------------------------------------------- 1 Bean Toner 100ml
item("8809732912368", "Mixsoon Bean Toner 100ml", "17.99", 5, "Face Toner", "100", "ml", "face-toner", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Toner", "Korean Skincare", "Bean", "Hydrating", "Moisture Barrier"],
     ("Mixsoon Bean Toner 100ml – Hydrating Korean Face Toner",
      "Shop Mixsoon Bean Toner 100ml, a hydrating Korean toner with soybean extract, amino acids and fermented ginseng for all skin. Free UK delivery over £40."),
     "A light, non-sticky Korean toner that floods thirsty skin with bean-powered hydration and amino acids.",
     "Mixsoon Bean Toner 100ml is a unisex hydrating face toner built around a fermented bean formula. "
     "Soybean seed extract, a plant source of phytoestrogens, is combined with moisture-holding amino acids and a lactobacillus-fermented ginseng root filtrate to help support the skin's moisture barrier. "
     "The watery texture absorbs quickly without stickiness, so it can be patted in once or layered several times on days when skin feels especially dry. "
     "It is designed for dehydrated and easily irritated skin and slots in straight after cleansing.",
     [keys(("Soybean seed extract", "a bean extract that gives the toner its name and nourishing, plant-based character."),
           ("Amino acids", "help skin hold on to moisture."),
           ("Lactobacillus / Panax ginseng root ferment filtrate", "a fermented ginseng ingredient that adds conditioning care."),
           ("Centella asiatica extract", "a familiar soothing ingredient in Korean skincare.")),
      how("Use morning and evening after cleansing.",
          "Wipe over the face with a cotton pad soaked in toner, or press it into the skin with your palms.",
          "Pat gently until absorbed; layer a second or third time if your skin feels dry.",
          "Follow with your essence, serum and moisturiser.")],
     [("Brand", MX), ("Product Name", "Bean Toner"), ("Product Type", "Hydrating face toner"), ("Volume", "100ml / 3.4 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry, dehydrated or sensitive skin"),
      ("Key Ingredients", "Soybean extract, amino acids, fermented ginseng, centella"), ("Best For", "Daily hydration and barrier support, morning and night")],
     [("Weightless moisture", "a water-light texture that sinks in fast and never feels tacky."),
      ("Built for layering", "apply once on calm days or layer for a deeper drink of hydration."),
      ("Barrier-minded", "bean extract and amino acids help skin stay soft and comfortable."),
      ("Travel-friendly 100ml", "a smaller bottle that is easy to try or carry in a wash bag.")],
     [("What does the bean in Bean Toner do?", "Soybean seed extract is the hero ingredient. It is rich in plant compounds and, with amino acids, helps keep skin hydrated and supported."),
      ("Can I use it with a cotton pad?", "Yes. Soak a cotton pad to sweep it over the face, or skip the pad and press it in with your hands for a more hydrating, layered finish."),
      ("Is it suitable for sensitive skin?", "It is formulated with dehydrated and irritated skin in mind and is listed as suitable for sensitive skin. As with any new product, patch test first.")],
     "done",
     "Bean Toner 100ml = Masksheets + StyleKorean (+ YesStyle/Kiyoko titles 100ml mini). Soybean seed extract, amino acids, plant-based estrogen, ginseng root ferment filtrate = Masksheets + StyleKorean; centella in INCI = Masksheets. "
     "Dehydrated/sensitive skin = Masksheets + StyleKorean; non-sticky + layering = StyleKorean; cotton pad or hands, pat in, AM/PM = Masksheets + StyleKorean. "
     "EAN 8809732912368 not seen on any page opened (StyleKorean code MIXS01-T, no EAN; incidecoder page could not be opened) – identity by name/size only. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Bean Toner Pad 70 pads
item("8809732912658", "Mixsoon Bean Toner Pad 70 Pads", "24.99", 5, "Face Toner", "", "", "face-toner", {},
     [MX, "Unisex", "Skincare", "Toner Pads", "Korean Skincare", "Bean", "Exfoliating", "Hydrating"],
     ("Mixsoon Bean Toner Pad 70 Pads – Hydrating Exfoliating Toner Pads",
      "Shop Mixsoon Bean Toner Pad, 70 cotton pads soaked in a seven-bean essence with hyaluronic acid and allantoin for softer, smoother-feeling skin."),
     "Essence-soaked cotton pads that pair a seven-bean extract with gentle exfoliation for smoother, more supple-feeling skin.",
     "Mixsoon Bean Toner Pad is a unisex tub of 70 cotton toner pads, each soaked in a nourishing essence made with extracts from seven types of beans. "
     "Hyaluronic acid adds hydration and allantoin helps comfort the skin barrier, while fine cotton seed particles on the pad give a mild, physical polish as you wipe. "
     "Use a pad as a quick toning swipe in the morning, or leave it in place as a mini mask for 10–15 minutes when skin needs extra care. "
     "Each pad can be split in two for smaller areas, which stretches the tub to 140 pieces.",
     [keys(("Seven bean extracts", "a protein- and amino-acid-rich blend that nourishes and helps skin feel more elastic."),
           ("Hyaluronic acid (sodium hyaluronate)", "draws moisture into the skin."),
           ("Allantoin", "soothes and supports the skin barrier."),
           ("Cotton seed particles", "provide a gentle exfoliating texture.")),
      how("After cleansing, take one pad and wipe it across the face, focusing on areas that need attention.",
          "Pat any remaining essence in with your fingertips.",
          "For extra care, leave the pad on the skin for 10–15 minutes as a mini mask.",
          "Split the pad in half for smaller areas such as the chin or nose, then follow with serum and moisturiser.")],
     [("Brand", MX), ("Product Name", "Bean Toner Pad"), ("Product Type", "Hydrating and exfoliating toner pads"), ("Contents", "70 pads (140 when split)"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Seven bean extracts, hyaluronic acid, allantoin"), ("Best For", "Quick toning, gentle exfoliation and spot masking")],
     [("Tone and polish in one swipe", "the pad texture gently buffs while the essence hydrates."),
      ("Doubles as a mini mask", "leave a pad on dry patches for 10–15 minutes for an extra boost."),
      ("Splits in two", "thin layers peel apart, so one tub goes further."),
      ("No mess", "everything is pre-soaked – ideal for busy mornings or travel.")],
     [("Are the pads exfoliating?", "Yes, gently. Cotton seed particles give the pads a soft, polishing texture rather than a strong acid peel."),
      ("How many pads do I get?", "The tub holds 70 pads, and each one can be split into two thinner sheets, giving up to 140 uses."),
      ("Can I use the pads every day?", "They are designed as a daily toning step after cleansing. Patch test before first use, and ease off if your skin feels sensitised.")],
     "done",
     "EAN 8809732912658 = Superdrug mp-00137239 (Bean Toner Pad 70 each) + Boozt 229180033 (Bean Toner Pad 70 pcs). 70 pads = Superdrug + Boozt + John Lewis title. "
     "Seven bean extracts, hyaluronic acid, allantoin, cotton seed/seed particles for exfoliation, all skin types = Superdrug + Boozt. Split in half / 10–15 min = Superdrug + Boozt; 140 pieces = Boozt. "
     "Niacinamide/adenosine (Superdrug only) and Lactobacillus (Boozt only) left out. No ml given by sources – size left blank as supplier. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Bifida Face Mask 5 sheets
item("8809732910739", "Mixsoon Bifida Face Mask 5 Sheets", "16.49", 5, "Face Mask", "23", "g", "face-mask", {"age-group": ["Adults"]},
     [MX, "Unisex", "Skincare", "Sheet Mask", "Korean Skincare", "Bifida", "Fermented Skincare", "Hydrating"],
     ("Mixsoon Bifida Face Mask 5 Sheets – Fermented Hydrating Sheet Mask",
      "Shop Mixsoon Bifida Face Mask, a pack of 5 jelly-texture sheet masks with bifida ferment lysate, panthenol and hyaluronic acid for stressed skin."),
     "A fermented, jelly-textured sheet mask that drenches stressed skin in bifida ferment and hyaluronic acid.",
     "Mixsoon Bifida Face Mask is a unisex pack of five single-use sheet masks, each saturated in a fermented essence led by bifida ferment lysate. "
     "Lactobacillus ferment, sodium hyaluronate, panthenol and allantoin join it to rehydrate the skin and help strengthen a weakened moisture barrier. "
     "The jelly-like essence helps the sheet cling smoothly to the face, so the formula stays in close contact for the full 10–20 minutes. "
     "It is aimed at skin that feels stressed, dry or sensitised.",
     [keys(("Bifida ferment lysate", "the hero fermented ingredient, used to help strengthen and revitalise stressed skin."),
           ("Lactobacillus ferment", "a second ferment that complements the bifida."),
           ("Sodium hyaluronate", "a form of hyaluronic acid for hydration."),
           ("Panthenol and allantoin", "comforting, soothing ingredients for the skin barrier.")),
      how("Cleanse and tone your skin.",
          "Unfold the sheet and smooth it over the face, adjusting it around the eyes and mouth.",
          "Leave on for 10–20 minutes.",
          "Remove the sheet and gently pat the remaining essence into the skin.")],
     [("Brand", MX), ("Product Name", "Bifida Face Mask (Bifida Mask Pack)"), ("Product Type", "Fermented sheet mask"), ("Contents", "5 sheet masks"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for stressed, dry or sensitised skin"),
      ("Key Ingredients", "Bifida ferment lysate, lactobacillus ferment, hyaluronic acid, panthenol"), ("Best For", "A weekly hydration boost or pre-event skin prep")],
     [("Jelly essence that clings", "the sheet sits snugly so the essence doesn't drip away."),
      ("Ferment-powered care", "bifida and lactobacillus ferments give a K-beauty boost to tired skin."),
      ("Five-mask pack", "enough for a short, regular routine or to share."),
      ("Fuss-free pampering", "just unfold, apply and relax for 10–20 minutes.")],
     [("How often should I use a sheet mask?", "Use one whenever your skin needs a hydration boost – many people mask once or twice a week, or the night before a special occasion."),
      ("Do I rinse after removing the mask?", "No. Gently pat the leftover essence into your skin, then follow with moisturiser if you like."),
      ("Is it suitable for sensitive skin?", "It is designed for stressed and sensitised skin and includes soothing panthenol and allantoin, but always patch test a new product first.")],
     "needs-review",
     "NEEDS REVIEW: sheet size conflict – supplier says 5 x 23g; Superdrug lists 25ml x 5 sheets, Watsons SG 25g x 5. Title uses '5 Sheets' and specs give no weight; please check the pack. "
     "EAN 8809732910739 = Superdrug mp-00055723 (Bifida Mask Pack Set x5); 5 sheets = Superdrug + mixsoon.us + Watsons. Bifida ferment lysate, lactobacillus ferment, sodium hyaluronate, panthenol, allantoin = Superdrug + mixsoon.us + Watsons. "
     "Jelly texture = Superdrug; stressed/weak skin = mixsoon.us + Superdrug; 10–20 min then pat in = Superdrug + mixsoon.us. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Bifida Ferment Essence 100ml
item("8809268158445", "Mixsoon Bifida Ferment Essence 100ml", "27.49", 5, "Face Serum", "100", "ml", "face-serum",
     {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Essence", "Korean Skincare", "Bifida", "Fermented Skincare", "Barrier Repair"],
     ("Mixsoon Bifida Ferment Essence 100ml – Korean Fermented Face Essence",
      "Shop Mixsoon Bifida Ferment Essence 100ml, a minimalist Korean essence with bifida ferment extract to help strengthen a stressed skin barrier."),
     "A minimalist, water-light Korean essence built almost entirely around one hero ferment: bifida.",
     "Mixsoon Bifida Ferment Essence 100ml is a unisex face essence with a short, four-ingredient formula – water, butylene glycol, bifida ferment extract and glycerin. "
     "Bifida ferment extract, a fermented ingredient, is the star, used to help skin recover from everyday stressors and to support a weakened barrier. "
     "The texture feels almost like water, so it spreads easily and absorbs quickly between toner and moisturiser. "
     "It is designed for skin that feels weak, irritated or in need of extra hydration.",
     [keys(("Bifida ferment extract", "a fermented ingredient that helps strengthen and revitalise a stressed skin barrier."),
           ("Glycerin", "a classic humectant that helps keep skin hydrated."),
           ("Short ingredient list", "just four ingredients, for a no-frills routine step.")),
      how("Use after toner, morning and evening.",
          "Dispense a small amount into your palms.",
          "Smooth evenly over the face and neck.",
          "Pat gently until absorbed, then follow with serum or moisturiser.")],
     [("Brand", MX), ("Product Name", "Bifida Ferment Essence"), ("Product Type", "Fermented face essence"), ("Volume", "100ml / 3.4 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Weakened, irritated or dehydrated skin"),
      ("Key Ingredients", "Bifida ferment extract, glycerin"), ("Best For", "Daily barrier support between toner and moisturiser")],
     [("One ingredient, done well", "a focused formula that puts bifida ferment front and centre."),
      ("Water-light texture", "absorbs in seconds and layers under anything."),
      ("Minimal and simple", "only four ingredients on the list."),
      ("Fits any routine", "works morning and night without feeling heavy.")],
     [("What is bifida ferment extract?", "It is a fermented ingredient made with bifida bacteria. In skincare it is used to help strengthen a stressed skin barrier and keep skin looking healthy."),
      ("Is it really 100% bifida?", "Bifida ferment extract is the hero, but the full ingredient list is water, butylene glycol, bifida ferment extract and glycerin – so it is a bifida-focused essence rather than a single pure ingredient."),
      ("Where does an essence go in my routine?", "After cleansing and toning and before serums and moisturiser. Pat it in until absorbed, then carry on with your usual steps.")],
     "done",
     "EAN 8809268158445 = Superdrug mp-00035506 (Bifida Ferment Essence 100ml). 100ml = Superdrug + Soko Glam (+ Holland & Barrett, Lyko, ASOS titles). "
     "Bifida ferment extract key ingredient, barrier/stressed-skin claims = Superdrug + Soko Glam. INCI water, butylene glycol, bifida ferment extract, glycerin = Soko Glam; Superdrug's '100% Bifida Ferment Extract' marketing not repeated as fact. "
     "After toner, spread and pat = Superdrug + Soko Glam. Water-like feel = Soko Glam reviewer. Weak/irritated skin = Superdrug. Note different EAN prefix (8809268) from the other Mixsoon items – matches Superdrug. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Bifida Toner 150ml
item("8809732911576", "Mixsoon Bifida Toner 150ml", "18.99", 5, "Face Toner", "150", "ml", "face-toner", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Toner", "Korean Skincare", "Bifida", "Fermented Skincare", "Sensitive Skin"],
     ("Mixsoon Bifida Toner 150ml – Fermented Barrier-Repair Toner",
      "Shop Mixsoon Bifida Toner 150ml, a light Korean toner with bifida ferment extract to calm sensitive skin and help repair a damaged skin barrier."),
     "A light, fast-absorbing toner that brings the calming power of bifida ferment to the very first step after cleansing.",
     "Mixsoon Bifida Toner 150ml is a unisex face toner with a lightweight, highly absorbent texture and bifida ferment extract as its key ingredient. "
     "It is designed to help calm sensitivity, restore a damaged skin barrier and smooth a rough, uneven-looking skin tone, while giving a good dose of hydration. "
     "It works two ways: swipe it on with a cotton pad to refine the skin's surface, or pat it straight in with your hands so it absorbs like a first-layer essence. "
     "It suits sensitive, dull or rough-feeling skin and skin that has been irritated by everyday stress.",
     [keys(("Bifida ferment extract", "the key fermented ingredient, used to help calm sensitivity and repair the skin barrier."),
           ("Simple base", "water, butylene glycol and 1,2-hexanediol make up the rest of the main formula.")),
      how("Use morning and evening after cleansing and before essence and cream.",
          "To refine: soak a cotton pad and wipe gently along the skin's texture.",
          "To hydrate: pour a little into your palms and pat into the face until absorbed.",
          "Patch test on the wrist or behind the ear before first use.")],
     [("Brand", MX), ("Product Name", "Bifida Toner"), ("Product Type", "Fermented face toner"), ("Volume", "150ml / 5 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Sensitive, dull or rough-textured skin"),
      ("Key Ingredients", "Bifida ferment extract"), ("Best For", "Daily calming and barrier care, morning and night")],
     [("Two ways to use", "wipe for a smoother look or pat in for extra hydration."),
      ("Calms and comforts", "made for skin that is easily irritated or looking red."),
      ("Barely-there texture", "light, absorbent and never sticky."),
      ("Everyday 150ml", "a mid-size bottle for regular morning and evening use.")],
     [("How is the Bifida Toner different from the Bifida Ferment Essence?", "The toner is a lighter first step after cleansing that can also be wiped on with a pad; the essence follows the toner as a dedicated treatment layer. They can be used together."),
      ("Can I use it on irritated or red skin?", "It is designed for sensitive, irritated skin and to help restore the barrier. Patch test first and stop using it if irritation occurs."),
      ("Should I wipe it on or pat it in?", "Both work. Wiping with a cotton pad helps refine the skin's surface; patting with your hands is more hydrating. Choose whichever your skin prefers on the day.")],
     "done",
     "EAN 8809732911576 = Superdrug mp-00035644 (Bifida Toner 150ml). 150ml = Superdrug + Lyko (+ Vitacost, Pure Seoul, CareToBeauty titles). "
     "Bifida ferment extract, barrier repair, calming sensitivity = Superdrug + Lyko; light absorbent texture + rough skin tone + dull skin = Lyko; two-way wipe/pat, acne/redness, hydration = Superdrug. "
     "Superdrug's acne claim not used. AM/PM after cleansing = Lyko. Lyko marks it discontinued. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Bifida Toner Pad 120 pads
item("8809732912641", "Mixsoon Bifida Toner Pad 120 Pads", "24.99", 5, "Face Toner", "", "", "face-toner", {},
     [MX, "Unisex", "Skincare", "Toner Pads", "Korean Skincare", "Bifida", "Ceramides", "Hydrating"],
     ("Mixsoon Bifida Toner Pad 120 Pads – Hydrating Barrier Toner Pads",
      "Shop Mixsoon Bifida Toner Pad, 120 essence-soaked pads with bifida ferment, ceramide and hyaluronic acid for well-hydrated, balanced-feeling skin."),
     "Generously soaked toner pads that combine bifida ferment with ceramide and hyaluronic acid for a stronger, well-hydrated skin barrier.",
     "Mixsoon Bifida Toner Pad is a unisex tub of 120 toner pads, each filled with a hydrating essence built on bifida ferment extract. "
     "Ceramide NP, hyaluronic acid, panthenol and meadowfoam seed oil work alongside it to deliver longer-lasting moisture and help reinforce the skin's moisture barrier, while the bifida helps balance oil and hydration. "
     "Sweep a pad over the face as your toning step, or leave it on as a 10–15 minute mini mask on dry or sensitised areas. "
     "The pads split in two, so the tub can give up to 240 sheets.",
     [keys(("Bifida ferment extract", "helps repair a damaged barrier and balance oil and moisture."),
           ("Ceramide NP", "a skin-identical lipid that helps reinforce the moisture barrier."),
           ("Hyaluronic acid and panthenol", "hydrate and comfort the skin."),
           ("Meadowfoam seed oil", "adds a soft, nourishing feel.")),
      how("After cleansing, wipe a pad gently across the face.",
          "Pat the remaining essence in with your fingertips.",
          "For extra care, leave the pad on the skin for 10–15 minutes.",
          "Split the pad in half for the chin, nose or other small areas, then follow with essence, serum or cream.")],
     [("Brand", MX), ("Product Name", "Bifida Toner Pad"), ("Product Type", "Hydrating toner pads"), ("Contents", "120 pads (240 when split)"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Key Ingredients", "Bifida ferment extract, ceramide NP, hyaluronic acid, panthenol, meadowfoam seed oil"), ("Best For", "Daily toning and targeted hydration masking")],
     [("Barrier-loving formula", "ceramide and bifida ferment team up for stronger-feeling skin."),
      ("Big 120-pad tub", "plenty for twice-daily use, and they split in two."),
      ("Tone or mask", "swipe in seconds or leave on for a quick moisture boost."),
      ("Gentle enough for sensitive skin", "a soothing, hydrating formula designed to be kind to reactive skin.")],
     [("How is this different from the Bean Toner Pad?", "The Bifida Toner Pad focuses on barrier repair and long-lasting hydration with bifida ferment and ceramide, whereas the Bean Toner Pad is built around bean extracts with gentle exfoliation."),
      ("Can I leave a pad on my face?", "Yes. For extra care, place a pad on drier or more sensitised areas for 10–15 minutes, then pat in what remains."),
      ("Is it suitable for sensitive skin?", "It is described as gentle and suitable for sensitive skin. Patch test on the wrist or behind the ear before first use.")],
     "done",
     "EAN 8809732912641 = Superdrug mp-00137083 (Bifida Toner Pad 120 each) + Boozt 229180032 (Bifida Toner Pad 120 pcs, EAN shown). 120 pads / 240 split = Superdrug + Boozt. "
     "Bifida ferment extract, ceramide (NP), hyaluronic acid, panthenol, meadowfoam seed oil, barrier claims = Superdrug + Boozt. Oil-moisture balance + all skin types = Boozt; sensitive skin = Superdrug. "
     "Use (wipe, pat, 10–15 min, split) = Superdrug + Boozt. Galaxus/Weee list it as 280ml – not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Calming Boosting Mist 50ml
item("8809732911163", "Mixsoon Calming Boosting Mist 50ml", "19.49", 4, "Face Mist", "50", "ml", "face-toner", {"product-form": ["Spray"]},
     [MX, "Unisex", "Skincare", "Face Mist", "Korean Skincare", "Calming", "Hydrating", "Sensitive Skin"],
     ("Mixsoon Calming Boosting Mist 50ml – Soothing Hydrating Face Mist",
      "Shop Mixsoon Calming Boosting Mist 50ml, a portable Korean face mist that instantly hydrates and soothes dry, sensitive skin. Free UK delivery over £40."),
     "A handbag-sized calming mist that gives dry, stressed skin an instant hit of moisture wherever you are.",
     "Mixsoon Calming Boosting Mist 50ml is a unisex hydrating face mist designed to soothe and moisturise stressed skin in seconds. "
     "Its fine spray delivers calming botanical extracts in a hydrating base, helping skin feel refreshed and comfortable again when it turns tight or irritated. "
     "It is made to be used often: mist it over bare skin as part of your routine, or over make-up whenever your face needs a refresh during the day. "
     "It is recommended for dry and sensitive skin.",
     [("What's Inside", ul(["Calming botanical extracts to soothe stressed-feeling skin",
                             "A hydrating base for instant moisture"])),
      how("Close your eyes and hold the bottle about 20cm from your face.",
          "Spray evenly over the face.",
          "Pat gently with your fingertips to help it absorb.",
          "Use as often as needed, on bare skin or over make-up.")],
     [("Brand", MX), ("Product Name", "Calming Boosting Mist"), ("Product Type", "Soothing face mist"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Dry and sensitive skin"),
      ("Key Ingredients", "Calming botanical extracts in a hydrating base"), ("Best For", "On-the-go hydration, travel and refreshing make-up")],
     [("Instant relief", "a quick spritz calms and rehydrates when skin feels tight."),
      ("Pocket-sized", "the 50ml bottle slips easily into a bag or carry-on."),
      ("Works over make-up", "refresh your skin through the day without starting again."),
      ("Use as often as you like", "designed for frequent top-ups.")],
     [("Can I spray it over make-up?", "Yes. It can be misted over bare skin or make-up whenever your skin needs refreshing."),
      ("How often can I use it?", "As often as you need. It is designed for frequent use throughout the day."),
      ("Is it good for sensitive skin?", "It is recommended for dry and sensitive skin. Patch test on the wrist or behind the ear before first use.")],
     "needs-review",
     "NEEDS REVIEW: named ingredients only on one page – Superdrug lists centella asiatica, houttuynia cordata, daisy flower, tea tree leaf extracts and sodium hyaluronate (Lyko/Mirai give no INCI); listing kept general ('calming botanical extracts'). Please check the pack INCI and add if wanted. "
     "EAN 8809732911163 = Superdrug mp-00136833 (Calming Boosting Mist 50ml). 50ml = Superdrug + Lyko + Mirai (+ Vitacost, Argos titles). Dry and sensitive skin = Superdrug + Lyko + Mirai; hydrate + soothe stressed skin = all three. "
     "20cm, eyes closed, pat in = Lyko + Mirai; over make-up, as often as needed = Mirai + Superdrug ('any time'). Superdrug '100% natural' claim not used. Taxonomy: Toners (no dedicated face-mist category). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Centella Asiatica Toner 300ml
item("8809732910111", "Mixsoon Centella Asiatica Toner 300ml", "20.99", 5, "Face Toner", "300", "ml", "face-toner", {"product-form": ["Liquid"]},
     [MX, "Unisex", "Skincare", "Toner", "Korean Skincare", "Centella Asiatica", "Cica", "Soothing"],
     ("Mixsoon Centella Asiatica Toner 300ml – Soothing Cica Face Toner",
      "Shop Mixsoon Centella Asiatica Toner 300ml, a minimalist four-ingredient Korean cica toner that soothes and hydrates. Free UK delivery over £40."),
     "A pared-back cica toner with just four ingredients, made to soothe and hydrate easily irritated skin.",
     "Mixsoon Centella Asiatica Toner 300ml is a unisex face toner with a deliberately minimal formula: water, butylene glycol, 1,2-hexanediol and centella asiatica extract. "
     "Centella asiatica, often called cica, is a well-loved Korean skincare ingredient for calming the look of irritation, and here it does the work on its own. "
     "The toner is lightweight and absorbs quickly, leaving skin feeling fresh, comfortable and ready for serum or moisturiser. "
     "The large 300ml bottle makes it easy to use generously, morning and night.",
     [keys(("Centella asiatica extract", "the single active ingredient, used to soothe and calm irritated-feeling skin."),
           ("Minimal formula", "only four ingredients in total – useful for anyone who prefers a short ingredient list.")),
      how("Use after cleansing, morning and evening.",
          "Pat a little straight onto the face with your hands, or soak a cotton pad and wipe gently along the skin.",
          "Avoid the eye area.",
          "Follow with essence, serum and moisturiser.")],
     [("Brand", MX), ("Product Name", "Centella Asiatica Toner"), ("Product Type", "Soothing hydrating toner"), ("Volume", "300ml / 10.1 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "All skin types, especially sensitive or irritation-prone skin"),
      ("Key Ingredients", "Centella asiatica extract"), ("Best For", "Daily soothing hydration")],
     [("Four ingredients, nothing more", "a refreshingly short list built around one calming hero."),
      ("Cica comfort", "centella helps skin that feels hot, tight or reactive feel calmer."),
      ("Large 300ml bottle", "plenty to use generously or with cotton pads."),
      ("Light as water", "absorbs fast and layers neatly under the rest of your routine.")],
     [("What does centella asiatica do in a toner?", "Centella asiatica (cica) is used to soothe and comfort the skin. In this toner it is the only active ingredient, paired with a simple hydrating base."),
      ("Can I use it with toner pads or as a mask?", "Yes. Apply it with a cotton pad to wipe over the skin, or soak cotton pads and rest them on areas that feel irritated for a short soothing compress."),
      ("Is it suitable for oily or combination skin?", "Yes. It is lightweight and suitable for all skin types, and especially helpful when skin is sensitive. Patch test before first use.")],
     "done",
     "EAN 8809732910111 = Superdrug mp-00070957 (Centella Asiatica Toner 300ml) + MiiN Trade URL 8809732910111 (Centella Asiatica Toner 300ml). 300ml = Superdrug + MiiN (+ ASOS, Beauty Bay, Vitacost titles). "
     "INCI water, butylene glycol, 1,2-hexanediol, centella asiatica extract = Superdrug + MiiN. Soothing/hydrating + pat or cotton pad = Superdrug + MiiN; all skin types/sensitive = MiiN; irritation-prone = Superdrug. "
     "MiiN's vegan and '100% pure' claims not used (conflicts with 1% figure). The cotton-pad compress in FAQ 2 is general toner use, not a brand claim – edit if wanted. Supplier name 'Face Toner' – title uses brand name 'Centella Asiatica Toner'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Centella Asiatica Stick Balm 11.5g
item("8809732911132", "Mixsoon Centella Asiatica Stick Balm 11.5g", "26.49", 5, "Face Balm", "11.5", "g", "face-moisturizer", {"age-group": ["Adults"]},
     [MX, "Unisex", "Skincare", "Stick Balm", "Korean Skincare", "Centella Asiatica", "Cica", "Soothing", "On-the-Go"],
     ("Mixsoon Centella Asiatica Stick Balm 11.5g – Soothing Cica Balm Stick",
      "Shop Mixsoon Centella Asiatica Stick Balm 11.5g, a pocket cica balm with 10,000ppm centella, turmeric and jojoba to calm and hydrate on the go."),
     "A twist-up cica stick that glides on to calm and moisturise dry or irritated spots, wherever you are.",
     "Mixsoon Centella Asiatica Stick Balm 11.5g is a unisex, pocket-sized balm stick formulated with 10,000ppm of centella asiatica extract. "
     "Turmeric root and aloe flower extracts, nourishing jojoba seed oil, alpha-bisabolol and vitamin E join the cica to soothe and hydrate, with a light, buttery texture that glides on without tugging or stickiness. "
     "Simply twist it up and sweep it over areas that feel dry, hot or irritated – no fingers or mirror needed. "
     "It is designed with sensitive skin in mind.",
     [keys(("Centella asiatica extract (10,000ppm)", "the hero ingredient for calming and comforting the skin."),
           ("Turmeric root and aloe flower extracts", "botanical extracts that add soothing care."),
           ("Jojoba seed oil", "a nourishing plant oil that softens the skin."),
           ("Alpha-bisabolol and vitamin E", "help comfort the skin and protect its moisture.")),
      how("Twist the base to reveal the balm.",
          "Sweep over the skin with gentle pressure wherever it feels dry or irritated.",
          "Reapply as needed throughout the day.",
          "Patch test on the wrist or behind the ear before first use.")],
     [("Brand", MX), ("Product Name", "Centella Asiatica Stick Balm"), ("Product Type", "Soothing cica balm stick"), ("Size", "11.5g"),
      ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; also suits oily skin"),
      ("Key Ingredients", "Centella asiatica (10,000ppm), turmeric, aloe, jojoba oil, bisabolol, vitamin E"), ("Best For", "On-the-go soothing and hydration")],
     [("Mess-free application", "a twist-up stick means no fingers and no spills."),
      ("Light, buttery glide", "smooths on easily without a sticky or greasy feel."),
      ("Pocket-sized", "small enough for a bag, gym kit or desk drawer."),
      ("Cica-powered calm", "a generous 10,000ppm of centella for comfort when skin flares.")],
     [("Can I use it over make-up?", "It is designed for quick top-ups on the go. Sweep it lightly over areas that feel dry; on full make-up, test a small area first so it doesn't disturb your base."),
      ("Will it feel greasy?", "No. It has a light, buttery texture that glides on without stickiness, so it suits oily and sensitive skin."),
      ("Which areas can I use it on?", "Use it on any part of the face that feels dry, hot or irritated, such as the cheeks or around the nose, whenever you need relief.")],
     "done",
     "EAN 8809732911132 = Superdrug mp-00070941 (Centella Asiatica Stick Balm 11.5g). 11.5g = Superdrug (Pure Seoul/Vitacost/Dodoskin say 11.5ml – same pack). "
     "Centella 10,000ppm, turmeric root, aloe flower, jojoba, alpha-bisabolol, vitamin E = Superdrug + Pure Seoul. Light/non-sticky texture = Superdrug + Pure Seoul; sensitive skin = both; oily = Superdrug. "
     "Twist and sweep = Pure Seoul; apply when dry/irritated = Superdrug. Taxonomy Face Moisturizers; no product-form label for a balm stick. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Centella Cleansing Foam 150ml
item("8809732912214", "Mixsoon Centella Cleansing Foam 150ml", "20.99", 5, "Face Wash", "150", "ml", "face-cleanser",
     {"age-group": ["Adults"], "product-form": ["Foam"]},
     [MX, "Unisex", "Skincare", "Cleanser", "Foam Cleanser", "Korean Skincare", "Centella Asiatica", "Sensitive Skin"],
     ("Mixsoon Centella Cleansing Foam 150ml – Low-pH Cica Foam Cleanser",
      "Shop Mixsoon Centella Cleansing Foam 150ml, a gentle low-pH Korean foam cleanser with centella and salicylic acid, made for sensitive skin types."),
     "A gentle, slightly acidic cica foam that lifts away impurities without leaving sensitive skin tight.",
     "Mixsoon Centella Cleansing Foam 150ml is a unisex foaming face wash made especially for sensitive skin. "
     "Its creamy texture whips into a dense lather that clears away dirt, excess oil and traces of make-up, while a slightly acidic pH helps skin avoid that squeaky, stripped feeling after rinsing. "
     "Centella asiatica extract brings its well-known calming touch, and a mild dose of salicylic acid helps keep pores clear. "
     "Use it morning and evening, on its own or as the second step of a double cleanse.",
     [keys(("Centella asiatica extract", "a soothing ingredient to keep cleansing comfortable."),
           ("Salicylic acid", "a gentle BHA that helps clear pores."),
           ("Slightly acidic pH", "helps reduce tightness after cleansing.")),
      how("Wet your face and hands.",
          "Lather a small amount with water between your palms.",
          "Massage lightly over damp skin for about 60 seconds.",
          "Rinse thoroughly with lukewarm water. Use morning and evening, or as the second step of a double cleanse.")],
     [("Brand", MX), ("Product Name", "Centella Cleansing Foam"), ("Product Type", "Low-pH foaming cleanser"), ("Volume", "150ml / 5 fl oz"),
      ("Gender", "Unisex"), ("Skin Type", "Sensitive skin; also suits combination skin"),
      ("Key Ingredients", "Centella asiatica extract, salicylic acid"), ("Best For", "Daily morning and evening cleansing")],
     [("Dense, cushiony lather", "a creamy formula that turns into a rich foam with just a little water."),
      ("No tight feeling", "the slightly acidic pH keeps skin comfortable after rinsing."),
      ("Clear and calm", "salicylic acid for pores, centella for comfort."),
      ("Double-cleanse partner", "ideal after an oil cleanser in the evening.")],
     [("Is it suitable for acne-prone skin?", "It contains a mild amount of salicylic acid to help keep pores clear and is designed for sensitive skin. It is a cleanser, not an acne treatment, so patch test first if your skin is reactive."),
      ("Does it remove make-up?", "It lifts away light make-up and excess oil. For heavier or waterproof make-up, use it as the second step after an oil or balm cleanser."),
      ("Will it dry out my skin?", "Its slightly acidic pH is designed to limit tightness after cleansing. If your skin feels dry in cold weather, follow promptly with toner and moisturiser.")],
     "done",
     "EAN 8809732912214 = Superdrug mp-00055729 (Centella Cleansing Foam 150ml) + MiiN Trade URL 8809732912214 (Centella Cleansing Foam). 150ml = Superdrug (+ Pure Seoul, Vitacost, Beauty Bay titles). "
     "Sensitive skin, slightly acidic pH, centella + salicylic acid = Superdrug + MiiN. Creamy to dense foam, removes sebum/make-up, double cleanse, AM/PM = MiiN; lather on damp skin 60s, rinse lukewarm = Superdrug + MiiN. "
     "Alteromonas ferment (in both descriptions, not in MiiN INCI) left out. Supplier gender Unisex kept.")

for p in P:
    print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
