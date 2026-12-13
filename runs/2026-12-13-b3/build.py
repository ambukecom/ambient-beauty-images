import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
AAM, AN, BOJ, AC, BM, AG = "Ahmed Al Maghribi", "Anua", "Beauty of Joseon", "American Crew", "bareMinerals", "Ariana Grande"

# ---------------------------------------------------------------- 1 Ahmed Al Maghribi Musk & Roses EDP 75ml
FS("6290360616230", AAM, "Ahmed Al Maghribi Musk & Roses Eau de Parfum 75ml", "Unisex", "75", "32.99", 5,
   [("Top", "Raspberry"), ("Heart", "Rose"), ("Base", "Musk")],
   "Floral · Musky · Fruity", "Everyday wear, dates and gifting; spring and all year round",
   "A soft, romantic floral musk – a juicy touch of raspberry opening onto rose and settling into clean, warm musk.",
   "Ahmed Al Maghribi Musk & Roses Eau de Parfum 75ml is a unisex fragrance that does exactly what its name promises: it pairs the bloom of rose with the soft, skin-like warmth of musk. "
   "It opens with a bright, juicy hint of raspberry that adds a fruity sweetness to the first spray. "
   "Rose then takes centre stage, rounded and romantic rather than powdery, before the fragrance settles into a smooth musk base that keeps the roses close to the skin and leaves a gentle, comforting trail.",
   [("Simple and wearable", "a clear rose-and-musk character that is easy to love from the first spray."),
    ("A touch of fruit", "raspberry lifts the opening and keeps the rose fresh rather than heavy."),
    ("For anyone", "a unisex scent that sits beautifully on both men and women."),
    ("A thoughtful gift", "an elegant Arabian eau de parfum for someone who loves roses.")],
   [("What does Musk & Roses smell like?", "Like a fresh bouquet of roses with a few ripe raspberries tucked in, wrapped in soft, clean musk – sweet at first, then gently floral and warm."),
    ("Can men wear Musk & Roses?", "Yes. It is a unisex fragrance; the musk base keeps the rose smooth and modern, so it works on men and women alike."),
    ("How long does it last?", "As an eau de parfum it has a good concentration of fragrance oils, so you can expect it to last well through the day; musk notes tend to linger on skin and clothes.")],
   "EAN 6290360616230 matched Superdrug (Musk & Roses 75ml EDP) + Carrefour UAE (product ID). Notes: only the simple pyramid raspberry / rose / musk is used – agreed by Superdrug, Nahdi, AAR Fragrances, Carrefour (Superdrug adds agarwood/guaiac/oakmoss/amber in base, arabicparfums gives a different fuller pyramid – neither confirmed, not used). Family floral musky: Nahdi + Carrefour (floral). Unisex = supplier + Superdrug/Nahdi/AAR; Carrefour UAE and arabicparfums market it for women.",
   "Ahmed Al Maghribi Musk & Roses Eau de Parfum 75ml – Unisex Floral Musk",
   "Shop Ahmed Al Maghribi Musk & Roses 75ml Eau de Parfum, unisex. A soft floral musk with juicy raspberry, romantic rose and clean musk. Free UK delivery.",
   ["Floral", "Musky", "Fruity"], ["Rose", "Floral", "Fruity"], "Musk & Roses")

# ---------------------------------------------------------------- 2 Anua Heartleaf Quercetinol Pore Deep Cleansing Foam 150ml
item("Skincare", "8809640734427", "Anua Heartleaf Quercetinol Pore Deep Cleansing Foam 150ml", AN, "Unisex", "20.49", 3,
     "Cleansing Foam", "150", "ml", "face-cleanser", GPC["skin-care"], {},
     [AN, "Unisex", "Skincare", "Cleanser", "Foam Cleanser", "Heartleaf", "BHA", "Pore Care", "Korean Skincare"],
     ("Anua Heartleaf Quercetinol Pore Deep Cleansing Foam 150ml – Face Wash",
      "Shop Anua Heartleaf Quercetinol Pore Deep Cleansing Foam 150ml. A soft foaming face wash with heartleaf and BHA that clears pores without stripping."),
     "A soft, bouncy foam that deep-cleans pores – heartleaf to calm, BHA and heartleaf powder to gently exfoliate.",
     "Anua Heartleaf Quercetinol Pore Deep Cleansing Foam 150ml is a Korean daily foaming face cleanser for everyone, made especially for oily, combination and breakout-prone skin. "
     "It whips into a rich, soft-bubble lather that lifts away excess sebum, dead skin and impurities from the pores while leaving skin comfortable rather than tight. "
     "Heartleaf extract and quercetinol calm the skin as you cleanse, a low level of BHA and fine heartleaf powder gently exfoliate, and Anua's Anti-Sebum P plant blend helps keep oil and the look of pores in check, with hyaluronic acid for hydration.",
     [keys(("Heartleaf (Houttuynia cordata) extract", "soothes and calms the skin"),
           ("Quercetinol", "a calming heartleaf-derived complex"),
           ("0.5% BHA", "a gentle chemical exfoliant that helps clear pores"),
           ("Heartleaf powder", "removes dead skin for a gentle physical exfoliation"),
           ("Anti-Sebum P", "a patented blend of four plant extracts that helps reduce excess sebum and the look of pores"),
           ("Hyaluronic acid", "helps keep skin hydrated")),
      how("Lather a small amount with water in your hands.",
          "Massage gently over a wet face, avoiding the eye area.",
          "Rinse with lukewarm water. Use morning and evening, or as the second step after an oil cleanser.")],
     [("Brand", AN), ("Product Name", "Heartleaf Quercetinol Pore Deep Cleansing Foam"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination and breakout-prone skin"),
      ("Best For", "Daily pore care and double cleansing; morning and evening")],
     [("Clean, not stripped", "it lifts oil and impurities while leaving skin feeling soft and comfortable."),
      ("Gentle exfoliation every day", "low-level BHA and heartleaf powder smooth away dead skin without a harsh scrub."),
      ("Calm as you cleanse", "heartleaf and quercetinol help soothe skin that is prone to redness and breakouts."),
      ("Perfect second step", "pairs with an oil cleanser for a thorough Korean-style double cleanse.")],
     [("Is it suitable for acne-prone skin?", "Yes. It is made for oily, combination and breakout-prone skin, combining BHA and Anti-Sebum P to keep pores clear with heartleaf to calm."),
      ("Can I use it twice a day?", "Yes. It is a daily cleanser for morning and evening; if your skin is very sensitive, start once a day and see how it feels."),
      ("Does it work for double cleansing?", "Yes. Use it after an oil cleanser to wash away any remaining residue, sunscreen and sebum from the pores.")],
     "done",
     "EAN 8809640734427 matched Yesbee (K-brand wholesaler) + Pasteur Pharmacy (150ml). Facts: Ulta, Sephora UK, Beauty Bay, M&S, MyHairAndBeauty, kbeautyworld – heartleaf extract, quercetinol, 0.5% BHA, heartleaf powder exfoliation, Anti-Sebum P, hyaluronic acid, rich soft lather, oily/combination/acne-prone, AM+PM, double-cleanse step, how-to. Two INCI versions online (newer: betaine salicylate + capryloyl salicylic acid, no fragrance; older: salicylic acid + fragrance) – so BHA type and 'fragrance-free' NOT claimed; check the INCI on the pack. '33.4% heartleaf' and '99.5% pores' single-source, not used. Unisex = supplier (no gendered marketing).")

# ---------------------------------------------------------------- 3 Beauty of Joseon Light On Serum: Centella + Vita C 30ml
item("Skincare", "8809875906477", "Beauty of Joseon Light On Serum Centella + Vita C 30ml", BOJ, "Unisex", "21.99", 2,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Serum", "Vitamin C", "Centella", "Brightening", "Korean Skincare"],
     ("Beauty of Joseon Light On Serum Centella + Vita C 30ml – Vit C Serum",
      "Shop Beauty of Joseon Light On Serum Centella + Vita C 30ml. A light vitamin C serum with 68% centella to brighten dullness and even tone, fragrance-free."),
     "A lightweight brightening serum – a stable 10% vitamin C derivative to lift dullness, with 68% centella to keep skin calm.",
     "Beauty of Joseon Light On Serum: Centella + Vita C 30ml is a Korean brightening face serum for everyone, suitable for all skin types including sensitive skin. "
     "It pairs 10% ethyl ascorbic acid, a stable vitamin C derivative, with centella asiatica extract, which makes up 68% of the formula and is its very first ingredient. "
     "The vitamin C helps brighten a dull complexion and fade the look of dark spots and uneven tone, while centella soothes, so you get the glow of vitamin C without the sting. "
     "The texture is light, non-sticky and non-greasy, and the formula is free from added fragrance.",
     [keys(("Centella asiatica extract, 68%", "soothes and calms the skin"),
           ("3-O-ethyl ascorbic acid, 10%", "a stable vitamin C derivative that brightens, evens tone and gives antioxidant support")),
      how("Apply a few drops to clean skin.", "Pat gently until absorbed, then follow with moisturiser.",
          "Wear sunscreen during the day as part of any brightening routine.")],
     [("Brand", BOJ), ("Product Name", "Light On Serum: Centella + Vita C"), ("Product Type", "Brightening vitamin C face serum"),
      ("Volume", "30ml / 1.01 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive"),
      ("Best For", "Dullness, dark spots and uneven tone; daily routines all year round")],
     [("Glow without irritation", "a stable vitamin C derivative balanced by a centella-rich base."),
      ("Fades the look of dark spots", "helps even out pigmentation and post-blemish marks over time."),
      ("Feather-light", "a non-sticky, non-greasy texture that layers easily under moisturiser and SPF."),
      ("Fragrance-free", "no added fragrance, so it suits easily irritated skin.")],
     [("Is it suitable for sensitive skin?", "Yes. It uses ethyl ascorbic acid, a gentler and more stable form of vitamin C, in a base that is 68% soothing centella, and it contains no added fragrance."),
      ("Can I use it with sunscreen?", "Yes, and you should: vitamin C works well under a daily SPF, which also protects the brighter, more even tone you are working towards."),
      ("Will it help with dark spots?", "It is designed to brighten dullness and reduce the look of dark spots and uneven tone with regular use; results build gradually.")],
     "done",
     "Official name 'Light On Serum: Centella + Vita C' (brand site; colon dropped in title). EAN 8809875906477 matched Jomashop + beautydecoded (SKU). Facts: brand site, Beauty Bay, M&S, Niche Beauty – 68% centella (first INCI), 10% 3-O-ethyl ascorbic acid, brightening/dark spots/soothing, all skin types incl. sensitive (brand + Beauty Bay), lightweight non-sticky (Beauty Bay + M&S). Fragrance-free: no fragrance in INCI on Beauty Bay + Niche Beauty, beautydecoded states fragrance-free (Sephora US page says <1% fragrance but its INCI belongs to another product – ignored). How to use only partly confirmed (apply and pat in – Niche Beauty); vegan single-source, not used. Unisex = supplier + Jomashop. New brand collection 'Beauty of Joseon' created.")

# ---------------------------------------------------------------- 4 American Crew Classic Firm Hold Styling Gel 100ml
item("Haircare", "0669316076033", "American Crew Classic Firm Hold Styling Gel 100ml", AC, "Men", "15.99", 5,
     "Hair Gel", "100", "ml", "hair-gel", GPC["hair-care"], {"product-form": ["Gel"]},
     [AC, "Men", "Haircare", "Hair Gel", "Firm Hold", "High Shine", "Alcohol-Free", "Styling"],
     ("American Crew Classic Firm Hold Styling Gel 100ml – Men's Hair Gel",
      "Shop American Crew Classic Firm Hold Styling Gel 100ml for men. An alcohol-free, non-flaking hair gel with maximum hold and high shine. Free UK delivery."),
     "Maximum hold with a high-shine finish – a clear, alcohol-free gel that keeps your style locked in all day.",
     "American Crew Classic Firm Hold Styling Gel 100ml is a men's clear styling gel with very high hold and a glossy, high-shine finish, made for structured, polished looks that stay put. "
     "A dual polymer complex gives maximum holding power with minimal flaking, while panthenol (vitamin B5) helps hair look thicker. "
     "The formula is alcohol-free with a low pH, so it holds firm without drying out the scalp. This handy 100ml size is ideal for the gym bag or travel.",
     [keys(("Dual polymer complex", "delivers firm, long-lasting hold with minimal flaking"),
           ("Panthenol (vitamin B5)", "helps hair look thicker")),
      how("Apply to wet or towel-dried hair.", "Work evenly through from scalp to ends.",
          "Comb or shape into style and leave to set.")],
     [("Brand", AC), ("Product Name", "Firm Hold Styling Gel"), ("Product Type", "Hair styling gel"),
      ("Volume", "100ml / 3.3 fl oz"), ("Gender", "Men"), ("Hold / Shine", "Firm (maximum) hold / high shine"),
      ("Best For", "Slick-backs, side partings and structured styles; everyday and occasions")],
     [("Stays where you put it", "maximum hold keeps sharp styles in place through a long day."),
      ("Glossy finish", "a high shine for a classic, groomed look."),
      ("Kind to your scalp", "alcohol-free with a low pH to help prevent drying."),
      ("Travel-friendly size", "100ml slips into a wash bag or gym kit.")],
     [("Will it flake?", "It is designed not to: the dual polymer complex gives firm hold with minimal flaking, so it stays clear in your hair."),
      ("Is it a wet-look gel?", "It has a high-shine finish, so styles look glossy and polished; use less product for a softer shine."),
      ("Does it contain alcohol?", "No. The formula is alcohol-free with a low pH to help prevent the scalp from drying out.")],
     "done",
     "EAN 0669316076033 matched upcitemdb (Firm Hold Styling Gel 3.3oz/100ml) + eBay (UPC, 100ml); Jomashop 3.3oz for men. Official name 'Firm Hold Styling Gel' ('Classic' = range label, kept as supplier/store style). Facts: American Crew brand page + Great Clips – firm/maximum hold, dual polymer complex, panthenol thicker look, alcohol-free, low pH, non-flaking (eBay + Great Clips), high shine (brand + eBay), how-to (brand + Great Clips). Contains fragrance (brand INCI) – not claimed fragrance-free. Men = supplier + brand.")

# ---------------------------------------------------------------- 5 American Crew Classic Molding Clay 85g
item("Haircare", "0738678242025", "American Crew Classic Molding Clay 85g", AC, "Men", "23.49", 5,
     "Hair Clay", "85", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Hair Clay", "Strong Hold", "Texture", "Styling"],
     ("American Crew Classic Molding Clay 85g – Men's Strong Hold Hair Clay",
      "Shop American Crew Classic Molding Clay 85g for men. A pliable hair clay with kaolin and beeswax for strong hold, texture and a natural finish."),
     "Strong hold with a natural finish – a pliable clay with kaolin and beeswax for textured, touchable styles.",
     "American Crew Classic Molding Clay 85g is a men's hair clay with high hold and a natural shine, made for building texture and definition in short to medium-length hair. "
     "Beeswax provides the hold, kaolin (a white clay) adds body, and bentonite gives a smooth texture that spreads easily through the hair. "
     "Orange, peppermint, spearmint and lime oils give it a fresh, cooling scent. The result is a pliable, touchable style you can rework through the day.",
     [keys(("Beeswax", "gives strong, workable hold"),
           ("Kaolin", "a white clay that adds body and texture"),
           ("Bentonite", "helps the clay spread smoothly"),
           ("Orange, peppermint, spearmint and lime oils", "a fresh, cooling scent")),
      how("Take a small amount and rub between your palms to soften.",
          "Work evenly through towel-dried or dry hair.",
          "Style with your fingers for texture, or with a comb for more definition.")],
     [("Brand", AC), ("Product Name", "Molding Clay"), ("Product Type", "Hair styling clay"),
      ("Weight", "85g / 3 oz"), ("Gender", "Men"), ("Hold / Shine", "High (strong) hold / natural to medium shine"),
      ("Hair Type", "Short to medium-length hair"), ("Best For", "Textured, piecey and messy-defined styles; every day")],
     [("Strong but flexible", "high hold that stays pliable, so you can restyle with your fingers."),
      ("Texture you can see", "kaolin and bentonite build body and separation."),
      ("Natural-looking finish", "a soft shine that looks like healthy hair rather than product."),
      ("Fresh to use", "a cooling citrus and mint scent from orange, peppermint, spearmint and lime oils.")],
     [("What hair length is it for?", "It works best on short to medium-length hair, where it adds texture, body and definition."),
      ("Is it matte or shiny?", "It gives a natural to medium shine – not a wet look, and not completely flat matte."),
      ("How do I use hair clay?", "Warm a small amount between your palms, work it through dry or towel-dried hair and shape with your fingers or a comb. Start small and add more for extra hold.")],
     "done",
     "EAN 0738678242025 matched Qogita (GTIN, 85g) + hairmaker.gr + manandshaving.nl (EAN, 85g); Superdrug 'American Crew Classic Molding Clay 85g'. Facts: American Crew brand page + Superdrug + hairmaker + manandshaving – high/strong hold, beeswax, kaolin, bentonite, orange/peppermint/spearmint/lime oils, pliable, short–medium hair, how-to. Shine conflicts (brand copy 'medium' vs brand meta/Superdrug 'matte/low'/Qogita 'natural') – written as natural to medium shine. Contains parfum (INCI) – brand's 'no synthetic fragrance' not used. Men = supplier + brand.")

# ---------------------------------------------------------------- 6 bareMinerals Mineralist Lipstick – Charisma
LIP_KEYS = keys(("Cold-pressed sea buckthorn fruit oil", "nourishing hydration for softer-feeling lips"),
                ("Olive oil", "a smoother formula and richer-looking colour"),
                ("Pomegranate and jojoba", "help seal in moisture for smoother, softer lips"))
LIP_HOW = how("Apply directly to the lips – one swipe gives rich colour.",
              "For extra definition and longer wear, line the lips first with a lip liner.",
              "Build up a second layer for more intensity.")
def lip(bc, shade, desc_shade, hook, opening_end, love1, faqs, status, note, seo):
    item("Makeup", bc, f"bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g – {shade}", BM, "Unisex", "15.99", 5,
         "Lipstick", "3.6", "g", "lipstick", GPC["lipstick"], {},
         [BM, "Unisex", "Makeup", "Lipstick", "Mineralist", shade, "Satin Finish", "Vegan"],
         seo, hook,
         f"bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g in {shade} is a creamy satin lipstick for everyone, {desc_shade}. "
         "The lightweight formula glides on and gives rich colour in one swipe while caring for lips: it is proven to visibly reduce lip lines, texture and dryness in one week, even after it is removed. "
         "Cold-pressed sea buckthorn oil, olive oil, pomegranate and jojoba keep lips comfortable, and the formula is smudge- and transfer-resistant. " + opening_end,
         [LIP_KEYS, LIP_HOW],
         [("Brand", BM), ("Product Name", "Mineralist Hydra-Smoothing Lipstick"), ("Shade", shade), ("Finish", "Creamy satin"),
          ("Weight", "3.6g / 0.12 oz"), ("Gender", "Unisex"),
          ("Free From", "Parabens, gluten, synthetic fragrance, PEGs and talc; vegan and cruelty-free"),
          ("Best For", "Everyday wear and special occasions; all year round")],
         [love1,
          ("Care in every swipe", "visibly smoother lips in a week, with 91% agreeing lips felt smoother in a 32-person study."),
          ("Comfortable all day", "a lightweight, creamy feel that resists smudging and transfer."),
          ("Clean credentials", "vegan, cruelty-free and dermatologist-tested, with up to 76% naturally derived ingredients.")],
         faqs, status, note)

lip("0098132573561", "Charisma", "in a rich magenta shade",
    "A rich magenta in a creamy satin finish – bold colour that smooths and hydrates lips as you wear it.",
    "Charisma is a confident magenta that brings instant energy to a simple look.",
    ("Statement colour", "a rich magenta that lifts a natural make-up look or completes an evening one."),
    [("What colour is Charisma?", "Charisma is a rich magenta – a vivid berry-pink shade with a creamy satin finish."),
     ("Is this lipstick drying?", "No. It is a hydrating, creamy formula with sea buckthorn oil, olive oil, pomegranate and jojoba, and it is proven to reduce visible lip dryness and lines in one week."),
     ("Is it vegan?", "Yes. The Mineralist Hydra-Smoothing Lipstick is vegan and cruelty-free, and formulated without parabens, gluten, synthetic fragrance, PEGs and talc.")],
    "needs-review",
    "NEEDS REVIEW: shade description conflict – 'rich magenta' per ASOS + Lyko + Superdrug mp-00519006 (EAN page), but another Superdrug marketplace page (mp-00553986, also EAN match) and Tesco call Charisma a 'warm peachy nude' (likely confused with the older Pretty Amazing Lipcolor Charisma). Written as rich magenta – please check the bullet colour. EAN 0098132573561 matched 2 Superdrug marketplace pages (no brand-site EAN). 3.6g: Lyko, John Lewis, ASOS, Beauty Bridge, Lookfantastic. Formula facts: bareMinerals US + UK, John Lewis, Lookfantastic, Mecca, Lyko, ASOS – creamy satin, sea buckthorn/olive/pomegranate/jojoba, smudge/transfer-resistant, 1-week lip-line claim + 91%/32 people, vegan, cruelty-free, derm-tested, 76% natural, free-from list (brand). Lyko marks Charisma discontinued. Unisex = supplier.",
    ("bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g – Charisma",
     "Shop bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g in Charisma, a rich magenta. A creamy satin vegan lipstick that smooths and hydrates lips."))

lip("0098132573608", "Courage", "in a true, classic red",
    "A true, classic red in a creamy satin finish – timeless colour that smooths and hydrates lips as you wear it.",
    "Courage is the brand's take on a timeless red – not too orange and not too deep – so it flatters a wide range of skin tones.",
    ("The perfect red", "a classic true red that is neither too orange nor too deep."),
    [("What kind of red is Courage?", "Courage is a true, classic red – bareMinerals describes it as not too orange-y and not too deep – with a creamy satin finish."),
     ("Will it transfer onto cups?", "The formula is smudge- and transfer-resistant; for the longest wear, line your lips first and blot after the first layer."),
     ("Is it good for dry lips?", "Yes. It is a hydrating formula with sea buckthorn oil, olive oil, pomegranate and jojoba, proven to reduce visible lip dryness, texture and lines in one week.")],
    "done",
    "EAN 0098132573608 matched 2 Superdrug marketplace pages (Courage 3.6g; no brand-site EAN). Shade: true classic red – bareMinerals blog ('not too orange-y and not too deep') + Superdrug mp-00519016 + Zalando + Tesco; undertone not confirmed, not stated. 3.6g: Lyko, John Lewis, ASOS, Beauty Bridge, Lookfantastic. Formula facts: bareMinerals US + UK, John Lewis, Lookfantastic, Mecca, Lyko, ASOS (as Charisma). Zalando Courage out of stock – range may be discontinued in some markets. Unisex = supplier.",
    ("bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g – Courage",
     "Shop bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g in Courage, a true classic red. A creamy satin vegan lipstick that smooths and hydrates lips."))

# ---------------------------------------------------------------- 8 Ariana Grande Cloud Pink Body Mist 236ml
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
MIST_HOW = how("Spray generously all over the body from about 15–20cm away.",
               "Reapply through the day whenever you want a fresh burst of scent.",
               "For external use only; flammable – keep away from heat and flames.")

item("Bath & Body", "0810101508905", "Ariana Grande Cloud Pink Body Mist 236ml", AG, "Women", "22.99", 5,
     "Body Mist", "236", "ml", *MIST(["Fruity", "Gourmand"], ["Fruity", "Vanilla", "Floral"]),
     [AG, "Women", "Bath & Body", "Body Mist", "Cloud Pink", "Fruity", "Gourmand"],
     ("Ariana Grande Cloud Pink Body Mist 236ml – Women's Fruity Body Spray",
      "Shop Ariana Grande Cloud Pink Body Mist 236ml for women. A dreamy fruity mist with pink pineapple, dragon fruit, vanilla orchid and praline."),
     "Sweet, sunny and dreamy – pink pineapple and dragon fruit floating over vanilla orchid and creamy praline.",
     "Ariana Grande Cloud Pink Body Mist 236ml is a women's all-over body mist from the Cloud scent family, carrying the bright, playful Cloud Pink fragrance. "
     "It opens with a juicy burst of pink pineapple, dragon fruit and berries. "
     "The heart turns soft and airy with vanilla orchid, coconut water and blush ambrette, before it dries down to a cosy base of amber woods, musk, moss and sweet praline – light enough to spritz freely, with the same cloud-soft feel as the eau de parfum.",
     [notes(("Top", "Pink Pineapple, Dragon Fruit, Berries"), ("Heart", "Vanilla Orchid, Coconut Water, Blush Ambrette"),
            ("Base", "Amber Woods, Musk, Praline, Moss")), MIST_HOW],
     [("Brand", AG), ("Product Name", "Cloud Pink Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Gourmand · Floral"),
      ("Best For", "Everyday spritzing, holidays and gym bags; spring and summer")],
     [("Fun and uplifting", "tropical fruit and creamy praline give an instant feel-good lift."),
      ("Spritz it freely", "a light mist you can reapply all day without overpowering."),
      ("Big 236ml bottle", "plenty to share between handbag, gym bag and bathroom shelf."),
      ("Great for fans", "an easy, affordable way to wear Cloud Pink or layer it with the perfume.")],
     [("What does Cloud Pink smell like?", "Like a pink fruit cocktail with a creamy, sweet finish – pineapple, dragon fruit and berries first, then soft vanilla orchid and coconut water, settling into praline and warm musk."),
      ("Is it the same scent as Cloud Pink perfume?", "It carries the Cloud Pink notes – the same fruit, vanilla orchid and praline pyramid listed for the eau de parfum – in a lighter body mist strength."),
      ("Is it a good gift?", "Yes – it is a fun, affordable present for fans of Ariana Grande or of sweet, fruity scents, and pairs well with the matching perfume.")],
     "done",
     "EAN 0810101508905 matched Superdrug (Cloud Pink 236ml Body Mist) + Triple Traders (UPC). Notes by tier agreed by Triple Traders + Ulta (Cloud Pink mist); moss named 'Magenta Moss' (Ulta) / 'Moss Crystal' (Triple Traders) – written as 'Moss'. Mist notes match the EDP pyramid (Ulta EDP page + 2023 press release), but no source says outright the mist is identical – worded as 'carries the Cloud Pink notes'. Fragrance family descriptive from the notes (only Ulta gives a family: 'Warm & Spicy'). Women = supplier + Superdrug/Triple Traders/Ulta.")

# ---------------------------------------------------------------- 9 Ariana Grande Mod Vanilla Body Mist 236ml
item("Bath & Body", "0810101504990", "Ariana Grande Mod Vanilla Body Mist 236ml", AG, "Women", "22.99", 5,
     "Body Mist", "236", "ml", *MIST(["Gourmand", "Floral"], ["Vanilla", "Floral", "Jasmine"]),
     [AG, "Women", "Bath & Body", "Body Mist", "Mod Vanilla", "Vanilla", "Gourmand"],
     ("Ariana Grande Mod Vanilla Body Mist 236ml – Women's Gourmand Mist",
      "Shop Ariana Grande Mod Vanilla Body Mist 236ml for women. A creamy gourmand mist with juicy plum, orris butter, white praline and vanilla absolute."),
     "Creamy, soft and a little retro – juicy plum and freesia melting into white praline, orris and rich vanilla.",
     "Ariana Grande Mod Vanilla Body Mist 236ml is a women's all-over body mist of Mod Vanilla, part of the MOD collection inspired by the 1960s London Mod scene. "
     "It opens with pink freesia and juicy plum softened by creamy musks. "
     "Orris butter, white praline and jasmine petals give the heart a smooth, powdery sweetness, and the vanilla in the name comes through clearly in the dry-down, where vanilla absolute and cocoa butter leave a warm, edible-soft finish.",
     [notes(("Top", "Pink Freesia, Juicy Plum, Creamy Musks"), ("Heart", "Orris Butter, White Praline, Jasmine Petals"),
            ("Base", "Vanilla Absolute, Cocoa Butter")), MIST_HOW],
     [("Brand", AG), ("Product Name", "Mod Vanilla Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Gourmand · Floral · Musky"),
      ("Best For", "Cosy everyday wear and evenings; autumn and winter")],
     [("Vanilla lovers' dream", "a creamy, comforting vanilla softened with plum and praline."),
      ("Soft, not sugary", "orris and musk keep the sweetness smooth and grown-up."),
      ("Generous 236ml", "a big bottle for spritzing freely, morning to night."),
      ("Layer it up", "wear it alone or under the Mod Vanilla eau de parfum for a longer-lasting scent.")],
     [("What does Mod Vanilla smell like?", "Like warm vanilla cream with a fruity, floral twist – plum and freesia first, then orris, praline and jasmine, finishing with rich vanilla and cocoa butter."),
      ("Is it good for autumn and winter?", "Yes – its creamy vanilla and cocoa butter base feels especially cosy in cooler months, though it is light enough to wear all year."),
      ("What does 'Mod' mean?", "The MOD collection is a nod to the 1960s London Mod subculture and its fashion, reflected in the rounded, sculptural bottle design of the range.")],
     "done",
     "EAN 0810101504990 matched Superdrug (Mod Vanilla Mist 236ml) + Triple Traders (UPC). Notes by tier agreed by Superdrug + Triple Traders (mist); identical pyramid on The Perfume Shop EDP page, Notino EDP matches. Gourmand: Superdrug (gourmand musk) + Notino (aromatic gourmand) + press release. MOD = 1960s London Mod: MOD press release (single source, brand). Women = supplier + Superdrug/Triple Traders/Notino.")

write_outputs()
