import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c24"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
IS = "Isntree"
SK = GPC["skin-care"]

# ---------------------------------------------------------------- 1 Hyaluronic Acid Toner Plus 200ml
item("Skincare", "8809540517557", "Isntree Hyaluronic Acid Toner Plus 200ml", IS, "Unisex", "21.99", 5,
     "Face Toner", "200", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "Hyaluronic Acid", "Hydrating", "K-Beauty", "Dry Skin"],
     ("Isntree Hyaluronic Acid Toner Plus 200ml – Hydrating Toner",
      "Shop Isntree Hyaluronic Acid Toner Plus 200ml, a dense ampoule toner with 5 hyaluronic acids for dry, dehydrated skin. Free UK delivery over £40."),
     "A rich, ampoule-textured toner that floods thirsty skin with five types of hyaluronic acid, panthenol and soothing aloe.",
     "Isntree Hyaluronic Acid Toner Plus 200ml is a unisex Korean toner with a thicker, more viscous feel than a classic watery toner – almost a toner and ampoule in one. "
     "Five types of hyaluronic acid sit at the centre of the formula to draw moisture into the skin, while panthenol helps support the moisture barrier and aloe leaf extract gives a calming, soothing feel. "
     "Centella asiatica and birch sap round out the botanical side. It is aimed above all at dry and dehydrated skin that feels tight after cleansing, and is made without artificial fragrance.",
     [keys(("Five types of hyaluronic acid", "including sodium hyaluronate and hydrolysed hyaluronic acid, to hydrate and help skin hold on to moisture."),
           ("Panthenol", "helps replenish the skin's natural moisture barrier."),
           ("Aloe leaf extract", "brings a cool, soothing sensation."),
           ("Centella asiatica and birch sap", "botanical extracts that complement the hydration.")),
      how("After cleansing, pour a little onto a cotton pad and sweep it gently over the face.",
          "Or press a small amount into the skin with your palms and pat until absorbed.",
          "For an extra layer of moisture, repeat with a second, thinner layer.",
          "Follow with your serum and moisturiser, morning or evening.")],
     [("Brand", IS), ("Product Name", "Hyaluronic Acid Toner Plus"), ("Product Type", "Hydrating ampoule toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry and dehydrated skin"),
      ("Key Ingredients", "5 hyaluronic acids, panthenol, aloe, centella asiatica"), ("Best For", "Daily hydration morning and night")],
     [("Toner with an ampoule feel", "its denser texture gives a deeper hit of moisture than a thin, splash-style toner."),
      ("Plump, comfortable skin", "helps relieve that tight, parched feeling after washing."),
      ("Fragrance-free", "made without artificial fragrance, so it is easy to fit into a gentle routine."),
      ("Generous 200ml", "a large bottle that lasts, even when layered.")],
     [("How is the Toner Plus different from the regular Hyaluronic Acid Toner?", "The Plus version has a thicker, ampoule-like texture designed to give dry skin a richer layer of hydration, while the classic toner is lighter and more watery."),
      ("Can I layer it?", "Yes. Patting in two or three thin layers is a good way to give very dehydrated skin extra moisture before your serum."),
      ("Is it suitable for oily skin?", "It is made with dry and dehydrated skin in mind. Oilier skin can still use it, but one light layer is usually enough.")],
     "done",
     "No retailer page found showing EAN 8809540517557 (web search for the code gave no product match). Toner Plus 200ml = Soko Glam + W Cosmetics + Sukoshi. "
     "5 types of hyaluronic acid = Soko Glam + W Cosmetics + Sukoshi. Ampoule/viscous texture = Soko Glam + W Cosmetics ('2 in 1 dense ampoule toner'). Dry/dehydrated skin = W Cosmetics + Soko Glam. "
     "Panthenol + aloe = Sukoshi + W Cosmetics INCI; centella + birch sap = W Cosmetics INCI + Soko Glam/Sukoshi. Artificial fragrance-free = Soko Glam + Sukoshi. How to use = Soko Glam + Sukoshi + W Cosmetics. "
     "Not the regular Hyaluronic Acid Toner 200ml (already in Shopify, EAN 8809540517533). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Hyaluronic Acid Water Essence 50ml
item("Skincare", "8809626566431", "Isntree Hyaluronic Acid Water Essence 50ml", IS, "Unisex", "24.99", 5,
     "Face Toner", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Essence", "Serum", "Hyaluronic Acid", "Hydrating", "K-Beauty", "Sensitive Skin"],
     ("Isntree Hyaluronic Acid Water Essence 50ml – Hydrating Serum",
      "Shop Isntree Hyaluronic Acid Water Essence 50ml, a light essence with 8 hyaluronic acids and prickly pear seed oil. Free UK delivery over £40."),
     "A weightless, watery essence that layers eight hyaluronic acids with prickly pear seed oil for all-day, non-sticky hydration.",
     "Isntree Hyaluronic Acid Water Essence 50ml is a unisex Korean essence with a light, water-like texture that sinks in quickly and leaves no sticky film. "
     "Eight types of hyaluronic acid are blended to hydrate at different levels of the skin's surface, and prickly pear (Opuntia ficus-indica) seed oil helps seal that moisture in. "
     "Niacinamide, panthenol, betaine, beta-glucan and adenosine add support for dullness, comfort and a smoother look. "
     "It is described as hypoallergenic and is suited to most skin types, including sensitive skin.",
     [keys(("Eight types of hyaluronic acid", "draw in and hold moisture for lasting hydration."),
           ("Prickly pear seed oil", "a light plant oil that helps reduce moisture loss."),
           ("Niacinamide and adenosine", "help skin look brighter and smoother."),
           ("Panthenol, betaine and beta-glucan", "soothing, moisture-binding helpers.")),
      how("After cleansing and toning, dispense 2–3 drops into your palm.",
          "Press and pat gently over the face until absorbed.",
          "Follow with moisturiser. Suitable for morning and evening use.")],
     [("Brand", IS), ("Product Name", "Hyaluronic Acid Water Essence"), ("Product Type", "Hydrating water essence / serum"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including dry and sensitive"),
      ("Key Ingredients", "8 hyaluronic acids, prickly pear seed oil, niacinamide, panthenol"), ("Best For", "Lightweight daily hydration under moisturiser or make-up")],
     [("Feels like water", "a fluid texture that disappears into the skin without stickiness."),
      ("Moisture that stays", "the seed oil helps lock in the hydration from the hyaluronic acids."),
      ("Gentle on sensitive skin", "a hypoallergenic, cruelty-free formula."),
      ("Make-up friendly", "absorbs quickly, so it is easy to wear under base products.")],
     [("Is this an essence or a serum?", "It sits between the two: it has the watery feel of an essence but is used like a serum, after toner and before moisturiser."),
      ("Will it work for oily or acne-prone skin?", "Yes. Its light, non-sticky texture suits oilier and acne-prone skin as well as dry skin."),
      ("Can I use it with other actives?", "Its hydrating, soothing formula generally layers easily with other products; apply it before thicker creams and patch test if your skin is reactive.")],
     "done",
     "Essence 50ml = Lookfantastic (title, 12692973) + W Cosmetics + Yami + Vitacost/ASOS titles. EAN 8809626566431 not shown on fetched pages. "
     "8 hyaluronic acids = W Cosmetics + Yami. Prickly pear seed oil, niacinamide, panthenol, betaine, beta-glucan, adenosine = W Cosmetics + Yami. Hypoallergenic + cruelty-free = W Cosmetics + Yami. "
     "Lightweight non-sticky = Yami; sensitive skin = W Cosmetics + Yami. How to use (2–3 drops, pat) = W Cosmetics + Yami. Supplier form 'Face Toner' kept in sheet; Shopify category set to face serum (it is an essence/serum). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Mugwort Calming Clay Mask 100ml
item("Skincare", "8809800940200", "Isntree Mugwort Calming Clay Mask 100ml", IS, "Unisex", "21.99", 5,
     "Face Mask", "100", "ml", "face-mask", SK, {},
     [IS, "Unisex", "Skincare", "Face Mask", "Clay Mask", "Mugwort", "Oil Control", "K-Beauty", "Sensitive Skin"],
     ("Isntree Mugwort Calming Clay Mask 100ml – Wash-Off Face Mask",
      "Shop Isntree Mugwort Calming Clay Mask 100ml, a wash-off mask with six clays and mugwort that absorbs excess oil without drying. Free UK delivery over £40."),
     "A soothing wash-off clay mask that blends six clays with mugwort to lift away excess oil while keeping skin calm.",
     "Isntree Mugwort Calming Clay Mask 100ml is a unisex wash-off face mask that combines six types of clay, including kaolin and bentonite, with mugwort leaf powder and extract. "
     "The clays absorb excess sebum and draw out impurities, while the fine mugwort powder gives a gentle exfoliating touch and the extract helps calm irritation. "
     "Unlike many clay masks it is designed not to leave skin feeling stripped, with glycerin, panthenol, allantoin and beta-glucan added for comfort. "
     "It suits all skin types and is a good choice for oily, congested or sensitive, easily irritated skin.",
     [keys(("Six clays incl. kaolin and bentonite", "absorb excess oil and help clear impurities from pores."),
           ("Mugwort leaf powder and extract", "gently exfoliate and help soothe irritated skin."),
           ("Panthenol, allantoin and beta-glucan", "help keep skin comfortable and hydrated.")),
      how("Cleanse and pat the face dry.",
          "Spread an even layer over the face, avoiding the eye and lip areas.",
          "Leave for around 10 minutes – rinse before it dries out completely.",
          "Wash off with lukewarm water and follow with toner and moisturiser.")],
     [("Brand", IS), ("Product Name", "Mugwort Calming Clay Mask"), ("Product Type", "Wash-off clay face mask"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for oily, blemish-prone or sensitive skin"),
      ("Key Ingredients", "Kaolin, bentonite and four more clays, mugwort, panthenol"), ("Best For", "Weekly deep-clean and oil control")],
     [("Clean without the tightness", "clays absorb oil while soothing ingredients stop skin feeling parched afterwards."),
      ("Calming mugwort", "a much-loved Korean botanical for stressed, irritated-looking skin."),
      ("Smoother texture", "the fine mugwort powder gives a light polish as you rinse."),
      ("Weekly pamper step", "an easy way to reset congested skin in about ten minutes.")],
     [("Is it suitable for sensitive skin?", "Yes. It is designed to be gentle and non-drying, with mugwort and panthenol to help calm the skin. As with any new product, patch test first if you are very reactive."),
      ("How long should I leave it on?", "Around 10 minutes is ideal. Don't let it dry and crack on the skin; rinse while it is still slightly damp."),
      ("How often should I use a clay mask?", "Most people use a clay mask once or twice a week; oilier skin may enjoy it a little more often, drier skin less.")],
     "done",
     "EAN 8809800940200 = Skin Cupid UK (barcode shown) + Dodoskin (SKU 8809800940200). 100ml = Skin Cupid + Dodoskin + Vitacost + YesStyle titles. "
     "Six clays incl. kaolin/bentonite = Skin Cupid + Dodoskin. Sebum/oil absorbing = Skin Cupid + Dodoskin; mugwort soothing = Skin Cupid + Dodoskin; exfoliating mugwort powder = Dodoskin (Skin Cupid credits red bean/kaolin for exfoliation – red bean left out). "
     "Non-drying + sensitive skin = Dodoskin + Skin Cupid; all skin types = both. Leave-on time differs (Skin Cupid 5–10 min, Dodoskin 10–15 min) – '~10 minutes' used. Frequency in FAQ is general guidance, not a brand claim. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Onion Newpair Ampoule Plus 50ml
item("Skincare", "8809800942204", "Isntree Onion Newpair Ampoule Plus 50ml", IS, "Unisex", "23.99", 5,
     "Face Serum", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Serum", "Ampoule", "Onion Newpair", "Soothing", "K-Beauty", "Blemish-Prone Skin"],
     ("Isntree Onion Newpair Ampoule Plus 50ml – Soothing Face Ampoule",
      "Shop Isntree Onion Newpair Ampoule Plus 50ml, a light soothing ampoule with red onion extract, niacinamide and centella. Free UK delivery over £40."),
     "A lightweight soothing ampoule built on red onion extract, with niacinamide and centella to calm troubled skin and even its tone.",
     "Isntree Onion Newpair Ampoule Plus 50ml is a unisex face ampoule from Isntree's Onion Newpair range, made for sensitive, blemish-prone and uneven-looking skin. "
     "Red onion (Allium cepa) bulb extract leads the formula, supported by niacinamide for a brighter, more even look and centella asiatica with madecassoside, panthenol and allantoin to soothe. "
     "Sodium hyaluronate adds a layer of hydration. The texture is light and absorbs quickly, so it slips easily between toner and moisturiser.",
     [keys(("Red onion bulb extract", "the signature ingredient of the Onion Newpair range, used to care for troubled skin."),
           ("Niacinamide", "helps skin tone look brighter and more even."),
           ("Centella asiatica and madecassoside", "help calm and comfort sensitive skin."),
           ("Panthenol, allantoin and sodium hyaluronate", "soothe and hydrate.")),
      how("After cleansing and toning, dispense 2–3 drops into your palm.",
          "Gently press into the face and neck until absorbed.",
          "Follow with moisturiser.")],
     [("Brand", IS), ("Product Name", "Onion Newpair Ampoule Plus"), ("Product Type", "Soothing face ampoule"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Sensitive, combination, oily and blemish-prone skin"),
      ("Key Ingredients", "Red onion extract, niacinamide, centella, madecassoside, panthenol"), ("Best For", "Calming redness-prone skin and evening out tone")],
     [("Calm for troubled skin", "a soothing blend aimed at blemish-prone, easily irritated skin."),
      ("Tone-evening care", "niacinamide helps uneven-looking skin appear brighter over time."),
      ("Light and quick-absorbing", "no heavy or sticky layer, morning or night."),
      ("Part of a routine", "pairs naturally with the Onion Newpair cleansing foam and essence toner.")],
     [("What does onion extract do for skin?", "In the Onion Newpair range, red onion extract is used to care for blemishes and uneven-looking skin, alongside soothing ingredients that support the skin barrier."),
      ("Is it suitable for sensitive skin?", "Yes. It is aimed at sensitive and troubled skin, with centella, panthenol and allantoin to keep it calm. Patch test first if you are very reactive."),
      ("Can I use it with the Onion Newpair Essence Toner?", "Yes. Apply the essence toner first, then the ampoule, then your moisturiser.")],
     "needs-review",
     "NEEDS REVIEW: barcode 8809800942204 not found on any web page; one retailer (Ayzeze NL) lists GTIN 8809541181955 for 'Onion Newpair Ampoule Plus 50ml' – please check the barcode on the pack. Unclear whether 'Plus' is the renewed version of the Onion Newpair B5 Ampoule – not stated in listing. "
     "Ampoule Plus 50ml = Style Korean (ISNS18-AP) + HaniSeoul + Ayzeze. Red onion extract, niacinamide, centella/madecassoside, panthenol, allantoin, sodium hyaluronate = HaniSeoul INCI + Ayzeze. "
     "Sensitive/troubled/acne-prone skin = Style Korean + Ayzeze; lightweight fast-absorbing = Style Korean + Ayzeze. How to use = Style Korean + Ayzeze. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Onion Newpair Cleansing Foam 150ml
item("Skincare", "8809783322659", "Isntree Onion Newpair Cleansing Foam 150ml", IS, "Unisex", "20.99", 4,
     "Face Wash", "150", "ml", "face-cleanser", SK, {"age-group": ["Adults"]},
     [IS, "Unisex", "Skincare", "Cleanser", "Foam Cleanser", "Onion Newpair", "Blemish Care", "K-Beauty"],
     ("Isntree Onion Newpair Cleansing Foam 150ml – Blemish Care Cleanser",
      "Shop Isntree Onion Newpair Cleansing Foam 150ml, a rich foaming face wash with red onion extract for blemish-prone skin. Free UK delivery over £40."),
     "A rich, creamy foaming cleanser with red onion extract, tranexamic acid and vitamin C to wash away impurities while caring for blemishes.",
     "Isntree Onion Newpair Cleansing Foam 150ml is a unisex foaming face wash designed as a spot-care cleanser for blemish-prone skin. "
     "It whips into a dense, firm lather that lifts away make-up, dirt and impurities, while red onion extract helps care for blemishes and protect the skin barrier. "
     "Tranexamic acid and a vitamin C derivative (sodium ascorbyl phosphate) help with the look of pigmentation and uneven tone, and Isntree's NoSCalm complex – sodium heparin, allantoin, panthenol and heartleaf – keeps skin calm. "
     "It is suitable for all skin types and made without artificial fragrance, mineral oil or essential oils.",
     [keys(("Red onion extract", "helps care for blemishes and protect the skin barrier."),
           ("Tranexamic acid and sodium ascorbyl phosphate", "help reduce the look of pigmentation and uneven tone."),
           ("NoSCalm complex", "sodium heparin, allantoin, panthenol and heartleaf to soothe sensitive, irritated skin.")),
      how("Wet your face and hands.",
          "Work a pea-sized amount into a lather between your palms.",
          "Massage gently over the face, then rinse well with lukewarm water.",
          "Follow with the Onion Newpair Essence Toner or your usual toner.")],
     [("Brand", IS), ("Product Name", "Onion Newpair Cleansing Foam"), ("Product Type", "Foaming face cleanser"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for blemish-prone and uneven skin"),
      ("Key Ingredients", "Red onion extract, tranexamic acid, vitamin C derivative, NoSCalm complex"), ("Best For", "Morning and evening cleansing")],
     [("Cleanse and care in one", "a face wash that goes beyond cleaning, with blemish and tone-care ingredients."),
      ("Rich, firm foam", "a cushioned lather that rinses away impurities comfortably."),
      ("Kind to sensitive skin", "free of artificial fragrance, mineral oil and essential oils."),
      ("A little goes far", "only a pea-sized amount is needed, so 150ml goes a long way.")],
     [("Does it remove make-up?", "It lifts light make-up and daily impurities. For heavy or waterproof make-up, use an oil or balm cleanser first and follow with this foam."),
      ("Will it dry out my skin?", "It is formulated with soothing panthenol, allantoin and heartleaf to keep skin comfortable; follow with toner and moisturiser as usual."),
      ("Can I use it twice a day?", "Yes. It is gentle enough for morning and evening cleansing.")],
     "done",
     "EAN 8809783322659 = Superdrug marketplace (EAN shown) + Dodoskin (SKU 8809783322659). 150ml = Superdrug + Dodoskin + W Cosmetics. "
     "Spot/blemish care cleansing foam = Superdrug + Dodoskin. Red onion extract, tranexamic acid, sodium ascorbyl phosphate, panthenol = Superdrug + W Cosmetics + Dodoskin; NoSCalm (heparin, allantoin, panthenol, heartleaf) = Dodoskin + W Cosmetics. "
     "All skin types = Dodoskin + W Cosmetics; free of artificial fragrance/mineral oil/essential oil = W Cosmetics only (Superdrug silent). How to use = Dodoskin + W Cosmetics. Superdrug shows it no longer available. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Onion Newpair Clear Pads 60
item("Skincare", "8809800940460", "Isntree Onion Newpair Clear Pads 60 Pieces", IS, "Unisex", "25.49", 3,
     "Face Pads", "", "", "face-toner", SK, {},
     [IS, "Unisex", "Skincare", "Toner Pads", "Onion Newpair", "Niacinamide", "Blemish Care", "K-Beauty"],
     ("Isntree Onion Newpair Clear Pads 60 Pieces – Toner Pads",
      "Shop Isntree Onion Newpair Clear Pads, 60 soothing toner pads with onion extract, niacinamide and hyaluronic acid. Free UK delivery over £40."),
     "Sixty soaked toner pads with onion extract, niacinamide and three hyaluronic acids to sweep away dead skin and calm blemish-prone skin.",
     "Isntree Onion Newpair Clear Pads 60 Pieces is a unisex jar of pre-soaked toner pads from the Onion Newpair range, made for oily, combination, sensitive and acne-prone skin. "
     "Each pad is drenched in a toner rich in onion bulb extract, with niacinamide, tranexamic acid and a vitamin C derivative to help even out the look of dark spots, plus three types of hyaluronic acid for hydration. "
     "Wiped over the face they gently clear away dead skin cells and excess oil; left on a spot for a few minutes, they work as a mini soothing mask. "
     "The jar holds 60 pads (around 250ml of toner).",
     [keys(("Onion bulb extract", "high-concentration extract at the heart of the pads, used to soothe blemish-prone skin."),
           ("Niacinamide and tranexamic acid", "help even out the look of dark spots and tone."),
           ("Sodium ascorbyl phosphate", "a vitamin C derivative for a brighter look."),
           ("Three hyaluronic acids", "sodium hyaluronate, hydrolysed and acetylated forms for layered hydration.")),
      how("After cleansing, sweep one pad over the face, following the direction of the skin's texture.",
          "Pat in any remaining essence.",
          "For targeted care, place a pad on a blemish-prone area for 5–10 minutes as a mini mask.",
          "Close the lid tightly after use so the pads don't dry out.")],
     [("Brand", IS), ("Product Name", "Onion Newpair Clear Pad"), ("Product Type", "Soothing toner pads"),
      ("Contents", "60 pads (approx. 250ml)"), ("Gender", "Unisex"), ("Skin Type", "Oily, combination, sensitive and acne-prone skin"),
      ("Key Ingredients", "Onion bulb extract, niacinamide, tranexamic acid, 3 hyaluronic acids"), ("Best For", "Quick daily toning and spot-calming masks")],
     [("Toner in a swipe", "no cotton pads or spills – one pad tones, smooths and hydrates in seconds."),
      ("Double as a mask", "rest a pad on irritated areas for a focused, soothing treatment."),
      ("Brighter-looking tone", "niacinamide and vitamin C derivative help fade the look of post-blemish marks over time."),
      ("Handy jar of 60", "easy to keep by the sink or take on trips.")],
     [("Can I use the pads every day?", "Yes. They are gentle enough for daily toning after cleansing; if your skin is very sensitive, start every other day."),
      ("Do I need to rinse after using a pad?", "No. Simply pat the leftover essence into the skin and follow with serum and moisturiser."),
      ("How do I use them as a mask?", "Place a pad (or half a pad) on blemish-prone or red areas and leave for 5–10 minutes, then pat in what remains.")],
     "done",
     "No web page found showing EAN 8809800940460. 60 pads = Style Korean (Onion Newpair Clear Pad 60ea, ISNS18-TPAD) + Lyko + Nana SA/Sayweee titles; 250ml = Lyko + Sayweee title. "
     "Onion extract, niacinamide, three hyaluronic acids = Style Korean + Lyko; tranexamic acid, sodium ascorbyl phosphate = Style Korean (INCI list). Dead skin/oil removal + soothing = Style Korean; even tone, hydration = Lyko + Style Korean. "
     "Use as toner or mask = Style Korean + Lyko; close the lid = Lyko. Skin types = Style Korean. Lyko lists it as discontinued. Size/unit left blank per supplier. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Onion Newpair Essence Toner 200ml
item("Skincare", "8809783322642", "Isntree Onion Newpair Essence Toner 200ml", IS, "Unisex", "23.49", 5,
     "Face Toner", "200", "ml", "face-toner", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Toner", "Essence Toner", "Onion Newpair", "Soothing", "Brightening", "K-Beauty"],
     ("Isntree Onion Newpair Essence Toner 200ml – Soothing Brightening Toner",
      "Shop Isntree Onion Newpair Essence Toner 200ml, a watery toner with 75% red onion extract to calm and brighten skin. Free UK delivery over £40."),
     "A watery essence-toner made with around 75% red onion extract to soothe irritated skin, hydrate and brighten an uneven tone.",
     "Isntree Onion Newpair Essence Toner 200ml is a unisex essence-toner hybrid in which red onion (Allium cepa) bulb extract makes up around 75% of the formula. "
     "Its lightweight, watery texture gives a burst of hydration without greasiness, while the onion extract helps calm irritation and protect the skin barrier. "
     "Tranexamic acid and a vitamin C derivative work on the look of pigmentation and dullness, and the NoSCalm complex of sodium heparin, allantoin, panthenol and heartleaf adds extra comfort. "
     "It is suited to all skin types and especially sensitive, blemish-prone or uneven-looking skin, and has passed non-comedogenic testing.",
     [keys(("Red onion bulb extract (approx. 75%)", "soothes and helps protect the skin barrier."),
           ("Tranexamic acid and vitamin C derivative", "help brighten and even out skin tone."),
           ("NoSCalm complex", "sodium heparin, allantoin, panthenol and heartleaf to calm sensitive skin."),
           ("Betaine and hyaluronic acids", "for lightweight hydration.")),
      how("After cleansing, apply to a cotton pad and sweep over the face, or pour into your palms.",
          "Pat gently so it absorbs.",
          "Layer a second time on drier areas if needed, then follow with serum and moisturiser.")],
     [("Brand", IS), ("Product Name", "Onion Newpair Essence Toner"), ("Product Type", "Essence toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for sensitive and blemish-prone skin"),
      ("Key Ingredients", "Red onion extract, tranexamic acid, vitamin C derivative, NoSCalm complex"), ("Best For", "Daily soothing, hydration and brightening")],
     [("Onion-powered base", "the extract replaces much of the water, so every layer is packed with the hero ingredient."),
      ("Hydration without grease", "a watery texture that refreshes rather than coats."),
      ("Works on tone", "tranexamic acid and vitamin C derivative target the look of marks and dullness."),
      ("Sensitive-skin friendly", "free of artificial fragrance, alcohol, essential oil and mineral oil.")],
     [("Is it a toner or an essence?", "Both: it has the light, watery feel of a toner with the concentrated treatment ingredients of an essence, so it can replace both steps."),
      ("Will it break me out?", "It has been tested as non-comedogenic and is made with blemish-prone skin in mind."),
      ("Does it smell of onion?", "It is made without artificial fragrance; any scent comes only from the raw ingredients and is not like cooking onion.")],
     "done",
     "EAN 8809783322642 = Hikoco NZ (variant barcode shown). 200ml = Hikoco + Lyko + W Cosmetics + Style Korean. 75%/75.8% red onion extract = Lyko + W Cosmetics (Hikoco INCI 758,078 ppm). "
     "Tranexamic acid + vitamin C derivative = W Cosmetics + Hikoco INCI; NoSCalm (heparin, allantoin, panthenol, heartleaf) = W Cosmetics + Hikoco INCI. Calms, hydrates, brightens = Lyko + W Cosmetics + Hikoco. "
     "Watery/lightweight = Hikoco + W Cosmetics ('without being greasy'). Non-comedogenic tested = Hikoco only. Free of artificial fragrance/alcohol/EO/mineral oil = W Cosmetics. "
     "'Does it smell of onion' answer is cautious general wording – please confirm. Lyko shows it discontinued. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 TW-Real Bifida Ampoule 50ml
item("Skincare", "8806135245765", "Isntree TW-Real Bifida Ampoule 50ml", IS, "Unisex", "23.99", 4,
     "Face Serum", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Serum", "Ampoule", "Bifida", "Peptides", "Anti-Ageing", "K-Beauty"],
     ("Isntree TW-Real Bifida Ampoule 50ml – Peptide Barrier Serum",
      "Shop Isntree TW-Real Bifida Ampoule 50ml, a watery serum with bifida ferment, niacinamide and three peptides for tone. Free UK delivery over £40."),
     "A light, watery ampoule packed with bifida ferment lysate, niacinamide and a trio of peptides to strengthen the barrier and smooth fine lines.",
     "Isntree TW-Real Bifida Ampoule 50ml is a unisex face serum that targets two things at once: tone and wrinkles – the 'TW' in its name. "
     "Bifida ferment lysate forms the base of the formula to help reinforce the skin's protective barrier and reduce visible signs of ageing, while niacinamide helps brighten a dull, uneven complexion. "
     "Three peptides, including palmitoyl oligopeptide, copper tripeptide-1 and acetyl hexapeptide-8, support firmer, smoother-looking skin. "
     "The texture is lightweight and watery, absorbing without stickiness, and it is suitable for all skin types and free of added fragrance.",
     [keys(("Bifida ferment lysate", "a fermented ingredient that helps strengthen the skin barrier."),
           ("Niacinamide", "helps improve dullness and uneven tone."),
           ("Triple peptides", "palmitoyl oligopeptide, copper tripeptide-1 and acetyl hexapeptide-8 for a firmer, smoother look."),
           ("Fermented extracts", "lactobacillus and rice ferments that complement the bifida base.")),
      how("After toner, dispense a small amount with the dropper.",
          "Spread over the whole face and pat gently to help it absorb.",
          "Follow with moisturiser; patch test before first use.")],
     [("Brand", IS), ("Product Name", "TW-Real Bifida Ampoule"), ("Product Type", "Tone and wrinkle care ampoule"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Key Ingredients", "Bifida ferment lysate, niacinamide, three peptides"), ("Best For", "Barrier support, fine lines and dull tone")],
     [("Two jobs in one", "a single serum for both brightening and fine-line care."),
      ("Barrier-first formula", "bifida ferment helps tired, stressed skin feel stronger and more resilient."),
      ("Weightless wear", "a watery, non-sticky texture that layers easily."),
      ("Fragrance-free", "made without added fragrance or essential oils.")],
     [("What does 'TW' stand for?", "It refers to tone and wrinkle care – the ampoule is designed to brighten the complexion and soften the look of fine lines."),
      ("Can I use it with retinol or vitamin C?", "The product guidance advises against combining it with retinol or vitamin C products. Use those at a different time of day or on alternate days."),
      ("Is it suitable for younger skin?", "Yes. It suits all skin types; its barrier and brightening benefits are useful at any age, not just for wrinkles.")],
     "done",
     "EAN 8806135245765 = Superdrug marketplace (EAN shown) + Dodoskin (SKU 8806135245765). 50ml = Superdrug + Dodoskin + Stylevana + Vitacost titles. "
     "Bifida ferment lysate, niacinamide = Superdrug + Dodoskin; peptides (palmitoyl oligopeptide = both; copper tripeptide-1 + acetyl hexapeptide-8 = Superdrug); 'triple peptides' = Dodoskin. Fermented lactobacillus/rice extracts = Dodoskin. "
     "Tone + wrinkle / barrier claims = Superdrug + Dodoskin. Lightweight watery = Superdrug (+ Dodoskin review). All skin types = both. No added fragrance = Superdrug. Not with retinol/vitamin C = Superdrug caution. '88% bifida' (Dodoskin only) left out. "
     "'TW = tone & wrinkle' inferred from both sources' tone/wrinkle wording – please confirm. Supplier name 'Ampoule Serum'; title uses retail name 'Ampoule'. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Ultra-Low Molecular HA Mask x10
item("Skincare", "8809800940675", "Isntree Ultra-Low Molecular Hyaluronic Acid Mask 10 Pieces", IS, "Unisex", "26.49", 3,
     "Face Mask", "", "", "face-mask", SK, {},
     [IS, "Unisex", "Skincare", "Sheet Mask", "Face Mask", "Hyaluronic Acid", "Hydrating", "K-Beauty"],
     ("Isntree Ultra-Low Molecular Hyaluronic Acid Mask 10 Pieces – Sheet",
      "Shop Isntree Ultra-Low Molecular Hyaluronic Acid Mask, a pack of 10 hydrating 25g sheet masks with deep sea water. Free UK delivery over £40."),
     "A pack of ten essence-soaked sheet masks that drench dehydrated skin in ultra-low molecular hyaluronic acid and Ulleung Island deep sea water.",
     "Isntree Ultra-Low Molecular Hyaluronic Acid Mask 10 Pieces is a unisex pack of ten sheet masks, each holding 25g of hydrating essence. "
     "The essence is built on ultra-low molecular weight hyaluronic acid in a dozen forms, designed to reach deeper into the skin's surface layers than standard hyaluronic acid, together with deep sea water from Ulleung Island in Korea. "
     "Squalane, glycerin, trehalose and polyglutamic acid add softness and moisture, and allantoin keeps the treatment soothing. "
     "The wave-patterned sheet holds plenty of essence against the skin, leaving dry, dehydrated skin looking plumper and smoother after one use.",
     [keys(("Ultra-low molecular hyaluronic acid", "multiple forms of small-molecule HA for deep, layered hydration."),
           ("Ulleung Island deep sea water", "a mineral-rich base that supports hydration."),
           ("Squalane, trehalose and polyglutamic acid", "soften skin and help hold in moisture."),
           ("Allantoin", "a soothing ingredient for comfort.")),
      how("After cleansing and toner, unfold the sheet and smooth it over the face.",
          "Leave on for 10–20 minutes – don't let it dry out on the skin.",
          "Remove the sheet and pat the remaining essence in; no need to rinse.",
          "Follow with moisturiser. Use 1–3 times a week.")],
     [("Brand", IS), ("Product Name", "Ultra-Low Molecular Hyaluronic Acid Mask"), ("Product Type", "Hydrating sheet mask"),
      ("Contents", "10 sheet masks x 25g"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry and dehydrated skin"),
      ("Key Ingredients", "Ultra-low molecular hyaluronic acid, deep sea water, squalane, allantoin"), ("Best For", "Weekly hydration boosts and pre-event skin prep")],
     [("Instant plumpness", "skin looks dewier and smoother as soon as the sheet comes off."),
      ("Holds more essence", "the wave-textured sheet keeps a generous layer of essence against the skin."),
      ("Ten-mask value pack", "enough for weeks of regular masking or sharing."),
      ("Great before make-up", "hydrated, smooth skin makes a better base.")],
     [("How often should I use these masks?", "One to three times a week works well. Very dry skin can use them more often, especially in winter or after flights."),
      ("Should I rinse my face afterwards?", "No. Pat the leftover essence into your skin and seal it in with moisturiser."),
      ("Can I sleep in the mask?", "No. Remove it after 10–20 minutes; once a sheet dries out it can start drawing moisture back from the skin.")],
     "done",
     "No web page found showing EAN 8809800940675. 10 sheets x 25g = Mirai Skin + KBeauty.shop + Keauty World. Ultra-low molecular HA = all three; ~12 forms = KBeauty.shop + Keauty World. "
     "Ulleung Island deep sea water = KBeauty.shop + Keauty World; squalane = both; trehalose + polyglutamic acid = Keauty World INCI; allantoin = KBeauty.shop. Wave-patterned sheet = KBeauty.shop + Keauty World. "
     "10–20 min = KBeauty.shop + Keauty World (Mirai 15–20); pat in, no rinse = Mirai + Keauty World; 1–3x/week = KBeauty.shop (Mirai 1–2). Dry/dehydrated skin = all three. Sheet material not confirmed – left out. Size/unit left blank per supplier. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Ultra-Low Molecular HA Serum 50ml
item("Skincare", "8809800940644", "Isntree Ultra-Low Molecular Hyaluronic Acid Serum 50ml", IS, "Unisex", "22.99", 5,
     "Face Serum", "50", "ml", "face-serum", SK, {"product-form": ["Liquid"]},
     [IS, "Unisex", "Skincare", "Serum", "Hyaluronic Acid", "Hydrating", "Vegan", "K-Beauty"],
     ("Isntree Ultra-Low Molecular Hyaluronic Acid Serum 50ml – Hydrating",
      "Shop Isntree Ultra-Low Molecular Hyaluronic Acid Serum 50ml, a light vegan serum with 14 hyaluronic acids for dry skin. Free UK delivery over £40."),
     "A light, vegan hydrating serum that layers 14 types of hyaluronic acid with Ulleung Island deep sea water for plump, bouncy skin.",
     "Isntree Ultra-Low Molecular Hyaluronic Acid Serum 50ml is a unisex face serum made with 14 types of hyaluronic acid, including an ultra-low molecular weight form designed to reach deeper into the skin's surface. "
     "Deep sea water from Ulleung Island forms the base, while glyceryl glucoside, panthenol and allantoin boost moisture and comfort, and madecassoside and beta-glucan help soothe. "
     "The result is lasting hydration that helps skin look firmer and smoother, with less visible dryness lines. "
     "Its light, slightly watery texture absorbs fast without stickiness, and the formula is vegan and cruelty-free.",
     [keys(("14 types of hyaluronic acid", "different molecular sizes, including ultra-low molecular HA, for deep and surface hydration."),
           ("Ulleung Island deep sea water", "a mineral-rich, hydrating base."),
           ("Glyceryl glucoside", "helps boost the skin's own moisture levels."),
           ("Madecassoside, beta-glucan, panthenol and allantoin", "calm and comfort dry, sensitive skin.")),
      how("After cleansing and toning, take a moderate amount.",
          "Smooth over the face and pat gently to help it absorb.",
          "Follow with moisturiser, morning and evening.")],
     [("Brand", IS), ("Product Name", "Ultra-Low Molecular Hyaluronic Acid Serum"), ("Product Type", "Hydrating face serum"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including dry, sensitive and oily"),
      ("Key Ingredients", "14 hyaluronic acids, deep sea water, glyceryl glucoside, madecassoside"), ("Best For", "Everyday hydration and a plumper, smoother look")],
     [("Hydration at every level", "14 hyaluronic acids of different sizes work from the surface down."),
      ("Soothes as it hydrates", "madecassoside and beta-glucan help calm redness-prone skin."),
      ("Quick-absorbing", "a light texture that leaves no tacky finish – easy to layer under SPF and make-up."),
      ("Vegan and cruelty-free", "and made without artificial fragrance or essential oils.")],
     [("What does 'ultra-low molecular' mean?", "It refers to hyaluronic acid with very small molecules, which can sink further into the skin's upper layers than standard HA, so the hydration feels deeper and lasts longer."),
      ("Is it suitable for oily skin?", "Yes. It is light and non-greasy, so oily and combination skin can enjoy the hydration without heaviness."),
      ("How is it different from the Hyaluronic Acid Water Essence?", "This serum uses 14 hyaluronic acids with deep sea water and soothing madecassoside, while the Water Essence uses eight hyaluronic acids with prickly pear seed oil.")],
     "done",
     "No retailer page shows EAN 8809800940644 as a barcode; Dodoskin uses it as SKU for this serum. 50ml = Justmylook UK + Dodoskin + W Cosmetics + Style Korean. "
     "14 hyaluronic acids + Ulleung Island deep sea water = Justmylook + Dodoskin (+ W Cosmetics 14 HA). Glyceryl glucoside, beta-glucan = Justmylook + Dodoskin + W Cosmetics; madecassoside = Justmylook + W Cosmetics; panthenol, allantoin = Dodoskin + W Cosmetics. "
     "Vegan + cruelty-free = Justmylook + W Cosmetics (+ Dodoskin vegan). Light, fast-absorbing = Justmylook + W Cosmetics. Skin types differ (Justmylook dry/sensitive + all; W Cosmetics oily/combination; Dodoskin all) – 'all' used. "
     "Free of artificial fragrance/EO = W Cosmetics only. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
