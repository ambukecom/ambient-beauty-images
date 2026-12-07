import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))

STICK_HOW = ("How to Use", ul(["Twist up a little product and glide evenly over clean, dry underarms.",
                               "Let it settle for a moment before dressing; reapply as needed.",
                               "For external use only. Do not use on broken or irritated skin, and keep out of reach of children."]))
ROLL_HOW = ("How to Use", ul(["Apply to clean, dry underarms once a day, for example after your shower or bath.",
                              "Let it dry before dressing.",
                              "Do not apply to broken or irritated skin."]))
DEO = ("deodorant", GPC["personal-care"], {})
AP = ("antiperspirant", GPC["personal-care"], {})
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})

# 1 Calvin Klein Obsession for Men Deodorant Stick 75g
item("0088300606702", "Calvin Klein Obsession for Men Deodorant Stick 75g", "Calvin Klein", "Men", "16.49", 5,
     "Deodorant Stick", "75", "g", *DEO,
     ["Calvin Klein", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Obsession", "Alcohol-Free"],
     ("Calvin Klein Obsession for Men Deodorant Stick 75g – Men's Oriental",
      "Shop Calvin Klein Obsession for Men Deodorant Stick 75g. An alcohol-free stick in the warm oriental scent of mandarin, sage, amber and vanilla."),
     "The warm, spicy-sweet signature of Obsession for Men – bright mandarin, smoky myrrh and a rich amber-vanilla trail – in an easy, alcohol-free stick.",
     "Calvin Klein Obsession for Men Deodorant Stick 75g is a men's alcohol-free deodorant scented with Obsession for Men, the oriental classic Calvin Klein launched in 1986. "
     "The scent opens with a citrus brightness of bergamot and mandarin, moves into an aromatic heart of sage and resinous myrrh, and settles into a warm, sensual base of amber, patchouli, vetiver, sandalwood and vanilla. "
     "That deep, ambery dry-down is what gives Obsession its name: a scent that stays with you rather than fading politely. "
     "As a deodorant stick it keeps you feeling fresh while laying down a soft layer of the fragrance.",
     [notes(("Top", "Bergamot, Mandarin"), ("Heart", "Sage, Myrrh"), ("Base", "Amber, Patchouli, Vetiver, Sandalwood, Vanilla")), STICK_HOW],
     [("Brand", "Calvin Klein"), ("Product Name", "Obsession for Men Deodorant Stick"), ("Product Type", "Deodorant stick (alcohol-free)"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Oriental · Spicy"),
      ("Best For", "Everyday freshness; layering with Obsession for Men in autumn and winter")],
     [("A true classic", "the warm, spicy oriental scent that has defined Obsession for Men since the 1980s."),
      ("Alcohol-free formula", "a gentler way to stay fresh, without the sting of an alcohol-based spray."),
      ("Perfect for layering", "pair it with the Obsession for Men Eau de Toilette for a longer-lasting, consistent scent."),
      ("Neat and travel-friendly", "a compact stick that slips into a gym bag or washbag with no spills.")],
     [("What does Obsession for Men smell like?", "Warm and spicy-sweet: a flash of citrus at first, then herbal sage and smoky myrrh, settling into a cosy blend of amber, woods and vanilla that feels rich and grown-up."),
      ("Is it an antiperspirant?", "No. It is a deodorant: it helps keep you smelling fresh but does not contain antiperspirant ingredients to stop sweating."),
      ("Can I wear it with the Eau de Toilette?", "Yes – it carries the same Obsession for Men scent, so it layers naturally under the Eau de Toilette and helps the fragrance feel fuller through the day.")],
     "done",
     "EAN 0088300606702 matched on The Perfume Shop ('Obsession For Men Deodorant Stick', 75GRM in product info, headline says 75ML) + OnBuy ('Obsession Men Deodorant Stick 75G'); Superdrug lists 75g (marketplace). Title uses 'for Men' as retailers do (supplier: 'Obsession Deodorant Stick 75g'). Alcohol-free: The Perfume Shop + Superdrug. Deodorant, not antiperspirant. Notes (2+ sources per note): The Perfume Shop, OnBuy, Osmoz, ScentAdvice; lavender left out (tier disputed). Oriental (Osmoz oriental-woody; TPS + Perfume Shrine oriental-spicy). 1986 (Osmoz, TPS, ScentAdvice). Men. Taxonomy Deodorant hb-3-5-2.")

# 2 Carolina Herrera 212 Men Deodorant Stick 75g
item("8411061347508", "Carolina Herrera 212 Men Deodorant Stick 75g", "Carolina Herrera", "Men", "25.49", 5,
     "Deodorant Stick", "75", "g", *DEO,
     ["Carolina Herrera", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "212 Men", "212 NYC"],
     ("Carolina Herrera 212 Men Deodorant Stick 75g – Men's Fresh Woody",
      "Shop Carolina Herrera 212 Men Deodorant Stick 75g. The fresh, urban 212 Men scent of grapefruit, ginger, sandalwood and musk in a neat stick."),
     "Fresh, green and clean-cut – the city-inspired 212 Men scent of grapefruit, ginger and soft sandalwood, in a handy deodorant stick.",
     "Carolina Herrera 212 Men Deodorant Stick 75g is a men's deodorant carrying 212 Men, the fragrance named after the New York dialling code and first launched in 1999. "
     "It opens crisp and green with grapefruit, petitgrain, lavender and fresh green notes, then turns lightly spicy and floral through ginger, gardenia, violet and sage. "
     "The dry-down is smooth and modern – sandalwood, guaiac wood, vetiver and labdanum softened by musk and a wisp of incense – so the scent feels polished rather than sporty. "
     "The stick format keeps you fresh through the day with a light veil of the fragrance.",
     [notes(("Top", "Grapefruit, Petitgrain, Lavender, Green Notes"), ("Heart", "Ginger, Gardenia, Violet, Sage"),
            ("Base", "Labdanum, Sandalwood, Musk, Guaiac Wood, Vetiver, Incense")), STICK_HOW],
     [("Brand", "Carolina Herrera"), ("Product Name", "212 Men Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Size", "75g"), ("Gender", "Men"), ("Fragrance Family", "Fresh · Spicy · Woody"),
      ("Best For", "Office days and everyday wear; all year round")],
     [("Clean, modern freshness", "crisp citrus and green notes give an instant just-showered feel."),
      ("Signature 212 style", "the same urban, effortlessly smart scent as the 212 Men Eau de Toilette."),
      ("Layers with your fragrance", "use it under 212 Men for a consistent scent from morning to evening."),
      ("Smart gift", "an easy add-on present for anyone who already loves 212 Men.")],
     [("What does 212 Men smell like?", "Like a fresh, well-groomed city morning: zesty grapefruit and green notes, a gentle warmth of ginger, and a smooth, clean finish of woods and musk."),
      ("Is it alcohol-free?", "No. The ingredient list includes alcohol denat., so if you prefer an alcohol-free stick this one is not it."),
      ("Is it the same scent as 212 VIP Men?", "No. This is the original 212 Men – fresh, green and woody – while 212 VIP Men is a different, sweeter fragrance.")],
     "done",
     "EAN 8411061347508 matched on Galaxus DE ('212 by Deodorant Stick 75 ml', men) + Perfumes Club ('212 NYC MEN deodorant stick', 2.6 oz = 75g); Parfumdreams IE '212 Men Deodorant Stick 75 g'. Size: retailers mix 75g / 75ml – supplier 75g kept. Contains ALCOHOL DENAT (Parfumdreams, Perfumes Club INCI) – not alcohol-free. Deodorant only. Notes tiers agreed by Galaxus + PerfumesClub UK (ScentAdvice same groups untiered); bergamot, spices, green pepper (not on all) left out. Family NOT agreed by 2 sources (PerfumesClub 'woody floral' only) – written 'Fresh · Spicy · Woody' from the notes. 1999 (ScentAdvice, PerfumesClub). Men. Taxonomy Deodorant hb-3-5-2.")

# 3 Carolina Herrera 212 VIP Deodorant Spray 150ml (women)
item("8411061805916", "Carolina Herrera 212 VIP Deodorant Spray 150ml", "Carolina Herrera", "Women", "24.49", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     ["Carolina Herrera", "Women", "Bath & Body", "Deodorant", "Deodorant Spray", "212 VIP", "Oriental"],
     ("Carolina Herrera 212 VIP Deodorant Spray 150ml – Women's Oriental",
      "Shop Carolina Herrera 212 VIP Deodorant Spray 150ml for women. The party-ready oriental 212 VIP scent of passion fruit, rum, gardenia and vanilla."),
     "Sparkling and sweet, like the start of a big night out – passion fruit and rum over creamy gardenia and a soft vanilla glow.",
     "Carolina Herrera 212 VIP Deodorant Spray 150ml is a women's deodorant spray in the scent of 212 VIP, the 2010 fragrance inspired by New York's exclusive party scene. "
     "It opens with a playful, cocktail-like mix of juicy passion fruit and rum, softens into a creamy white-floral heart of gardenia, "
     "and dries down to a warm, skin-close base of vanilla, tonka bean and musk. "
     "The 'VIP' in the name comes through as that glamorous, slightly decadent sweetness – a scent made for getting ready to go out. "
     "As a body spray it freshens and lightly scents the skin all over.",
     [notes(("Top", "Passion Fruit, Rum"), ("Heart", "Gardenia"), ("Base", "Vanilla, Tonka Bean, Musk")),
      ("How to Use", ul(["Hold about 15cm from the body and spray onto clean, dry skin.",
                         "Avoid the eyes and do not use on broken or irritated skin.",
                         "Read and follow the safety warnings on the can before use."]))],
     [("Brand", "Carolina Herrera"), ("Product Name", "212 VIP Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Oriental · Gourmand · Floral"),
      ("Best For", "Evenings out, parties and celebrations; autumn and winter")],
     [("Party in a can", "the fun, flirty 212 VIP scent that sets the mood while you get ready."),
      ("All-over freshness", "a light body spray that scents the skin from head to toe."),
      ("Layer it up", "use with the 212 VIP Eau de Parfum for a fuller, longer-feeling fragrance."),
      ("Affordable treat", "a way to enjoy a designer favourite every day, or a fun stocking filler.")],
     [("What does 212 VIP smell like?", "Sweet, fizzy and glamorous: tropical passion fruit and a splash of rum, a creamy gardenia middle and a cosy vanilla-tonka finish."),
      ("Is this the women's or the men's 212 VIP?", "It is the women's 212 VIP. The men's version is a different, cooler scent and has its own deodorant spray."),
      ("When is it best to wear?", "It shines on evenings out and at celebrations, and its warm, sweet character feels especially good in the cooler months.")],
     "done",
     "EAN 8411061805916 = 212 VIP WOMEN deo spray 150ml: Galaxus DE (GTIN, women's notes), Shop-Apotheke AT + ePrice IT (EAN, 150ml), eBay UPC (women). Men's 212 VIP deo is a different EAN (8411061805794). Aerosol per Shop-Apotheke INCI (butane/propane) + 'Sprühdose' – one source only, so no aerosol-specific warning text written; listing tells buyers to follow the can's warnings. Contains alcohol denat. (1 source, not claimed). Notes agreed: Osmoz, Galaxus, Fridaycharm. Oriental (Osmoz oriental-woody, Promofarma oriental vanilla). 2010 (Osmoz, Galaxus). Women. Taxonomy Deodorant hb-3-5-2.")

# 4 CeraVe Moisturising Lotion 236ml
item("3337875597210", "CeraVe Moisturising Lotion 236ml", "CeraVe", "Unisex", "18.99", 2,
     "Body Lotion", "236", "ml", *LOTION,
     ["CeraVe", "Unisex", "Bath & Body", "Body Lotion", "Face and Body", "Ceramides", "Hyaluronic Acid", "Dry Skin", "Fragrance-Free"],
     ("CeraVe Moisturising Lotion 236ml – Face & Body Lotion for Dry Skin",
      "Shop CeraVe Moisturising Lotion 236ml. A lightweight, fragrance-free face and body lotion with 3 ceramides and hyaluronic acid for normal to dry skin."),
     "A light, fragrance-free daily lotion for face and body that hydrates for up to 24 hours and helps protect the skin barrier.",
     "CeraVe Moisturising Lotion 236ml is a unisex face and body moisturiser for normal to dry skin, developed with dermatologists. "
     "Its lightweight, oil-free texture spreads easily and absorbs fast without a greasy feel, so it works morning and night on both face and body. "
     "It combines three essential ceramides with hyaluronic acid and cholesterol to hydrate and help protect the skin's natural barrier, "
     "and CeraVe's MVE controlled-release technology releases the moisturising ingredients gradually for up to 24 hours of hydration. "
     "It is fragrance-free, non-comedogenic and suitable for eczema-prone skin.",
     [("Key Ingredients", ul(["<strong>3 essential ceramides (1, 3, 6-II):</strong> help restore and protect the skin's natural barrier.",
                              "<strong>Hyaluronic acid:</strong> attracts water to keep skin hydrated.",
                              "<strong>Cholesterol:</strong> works with the ceramides to support the skin barrier.",
                              "<strong>MVE technology:</strong> releases moisturising ingredients gradually through the day."])),
      ("Suits", ul(["Normal to dry skin on the face and body.", "Eczema-prone skin.", "Anyone who prefers fragrance-free skincare."])),
      ("How to Use", ul(["Use morning and/or evening on the face and body, as often as needed.",
                         "Avoid the eyes; if contact occurs, rinse thoroughly with water."]))],
     [("Brand", "CeraVe"), ("Product Name", "Moisturising Lotion"), ("Product Type", "Face and body lotion"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Normal to dry, including eczema-prone"),
      ("Best For", "Daily face and body hydration; all year round")],
     [("One lotion, face and body", "a single lightweight moisturiser for your whole routine."),
      ("Barrier support", "ceramides, cholesterol and hyaluronic acid work together to help keep skin comfortable."),
      ("Light and non-greasy", "absorbs quickly and is non-comedogenic, so it will not feel heavy."),
      ("Fragrance-free", "a calm, no-fuss choice for dry and eczema-prone skin.")],
     [("Can I use it on my face?", "Yes. It is made for both face and body, morning or evening, and is oil-free and non-comedogenic, so it will not clog pores."),
      ("Is it suitable for eczema-prone skin?", "Yes. It is fragrance-free, developed with dermatologists and described as suitable for eczema-prone skin. If you have a skin condition, check with your GP or pharmacist first."),
      ("How is it different from CeraVe Moisturising Cream?", "The lotion is lighter and more fluid, ideal for normal to dry skin and all-over use; the cream is richer for very dry areas.")],
     "done",
     "EAN 3337875597210 matched on Superdrug ('CeraVe Moisturising Lotion with Hyaluronic Acid & Ceramides 236ml'), Open Beauty Facts, upcitemdb, EU pharmacies. Title uses UK pack name 'Moisturising Lotion' (supplier: 'Moisturising Body And Face Lotion'). Claims/ingredients/how to use agreed by Boots, Superdrug, Well: lightweight, oil-free, non-comedogenic, 24h hydration (Superdrug summary says 48h – not used), 3 ceramides, HA, cholesterol, MVE, fragrance-free, dermatologist-developed, normal to dry + eczema-prone. 'Cream is richer' FAQ = general CeraVe range knowledge. Brand site not reachable. Unisex. Taxonomy Lotions & Moisturizers hb-3-2-9-10.")

# 5 Cerruti 1881 Pour Homme Deodorant Stick 75ml
item("5050456522828", "Cerruti 1881 Pour Homme Deodorant Stick 75ml", "Cerruti", "Men", "21.99", 5,
     "Deodorant Stick", "75", "ml", *DEO,
     ["Cerruti", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "1881 Pour Homme", "Aromatic"],
     ("Cerruti 1881 Pour Homme Deodorant Stick 75ml – Men's Woody Aromatic",
      "Shop Cerruti 1881 Pour Homme Deodorant Stick 75ml. The refined, woody aromatic 1881 scent of bergamot, juniper, vetiver and oakmoss for men."),
     "Classic Italian elegance in a stick – crisp bergamot and juniper, an aromatic heart and a mossy, woody finish.",
     "Cerruti 1881 Pour Homme Deodorant Stick 75ml is a men's deodorant scented with 1881 Pour Homme, the 1990 fragrance named after the year the Cerruti textile house was founded. "
     "It opens fresh and aromatic with bergamot, blackcurrant, juniper and cypress, moves into a heart of vetiver with soft floral touches of ylang-ylang and lily of the valley, "
     "and settles into a dry, sophisticated base of oakmoss, cedar, patchouli, sandalwood and pine. "
     "The result is quietly confident and well-tailored – much like the menswear the house is known for. "
     "The 75ml stick (70g net weight) keeps you fresh with a light trace of the fragrance.",
     [notes(("Top", "Bergamot, Blackcurrant, Juniper, Cypress"), ("Heart", "Vetiver, Ylang-Ylang, Lily of the Valley, Cassia"),
            ("Base", "Oakmoss, Cedar, Patchouli, Sandalwood, Pine")), STICK_HOW],
     [("Brand", "Cerruti"), ("Product Name", "1881 Pour Homme Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Size", "75ml (70g)"), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic"),
      ("Best For", "Work and everyday wear; spring, autumn and all year round")],
     [("Timeless and refined", "a classic aromatic scent that never feels loud or showy."),
      ("Fresh start to the day", "bright bergamot and juniper give a crisp, clean lift."),
      ("Matches your fragrance", "layer it with 1881 Pour Homme Eau de Toilette for a consistent signature."),
      ("Easy everyday essential", "a compact stick that is simple to use at home, the gym or when travelling.")],
     [("What does 1881 Pour Homme smell like?", "Fresh and polished: citrus and juniper like a crisp morning, a herbal-woody middle, and a dry, mossy finish that feels classic and grown-up."),
      ("Is it 75ml or 70g?", "Both – the pack is 75ml in volume, which is 70g net weight."),
      ("Who is it best suited to?", "Men who like understated, traditional-style fragrances – it is a smart choice for the office and everyday wear rather than a sweet, attention-grabbing scent.")],
     "done",
     "EAN 5050456522828 matched on Shop-Apotheke DE ('1881 Homme Deo Stick', 75ml; pack image NET WT 2.4 OZ – 70 g) + Carrefour UAE (EAN in URL, '1881 Deodorant Stick For Men 70g'); Tesco UK lists 75ml. Title adds 'Pour Homme' (supplier: 'Cerruti 1881 Deodorant Stick 75ml'). Alcohol-free NOT claimed (INCI on 1 source shows no ethanol). Notes vary a lot between sources – only notes 2 sources agree on per tier (Osmoz, The Perfume Shop, Carrefour, ScentAdvice); lavender left out (tier disputed). Family: Osmoz woody-aromatic, Carrefour fougère – written 'Woody · Aromatic'. 1990 (Osmoz, TPS, ScentAdvice). 'Named after the founding year' = brand history, widely known. Men. Taxonomy Deodorant hb-3-5-2.")

# 6 Clarins Body-Smoothing Moisture Milk 400ml
item("3666057220852", "Clarins Body-Smoothing Moisture Milk 400ml", "Clarins", "Unisex", "27.49", 5,
     "Body Milk", "400", "ml", *LOTION,
     ["Clarins", "Unisex", "Bath & Body", "Body Lotion", "Body Milk", "Aloe Vera", "Shea Butter", "All Skin Types"],
     ("Clarins Body-Smoothing Moisture Milk 400ml – Aloe Vera Body Lotion",
      "Shop Clarins Body-Smoothing Moisture Milk 400ml with aloe vera and shea butter. A light, fast-absorbing body milk for up to 48 hours of moisture."),
     "A silky, melt-in body milk with aloe vera and shea butter that leaves skin smooth and velvety, with a delicate neroli scent.",
     "Clarins Body-Smoothing Moisture Milk 400ml is a unisex daily body milk suitable for all skin types. "
     "Its light, fluid texture melts into the skin and absorbs quickly, so there is no waiting around before you get dressed. "
     "Aloe vera hydrates and soothes while shea butter nourishes, helping skin feel moisturised for up to 48 hours and look smoother, more supple and velvety. "
     "It carries a delicate, fresh scent of neroli with soft floral and citrus touches, making it a pleasure to use every day.",
     [("Key Ingredients", ul(["<strong>Aloe vera:</strong> hydrates, softens and soothes.",
                              "<strong>Shea butter:</strong> nourishes and helps keep skin comfortable."])),
      ("Suits", ul(["All skin types, from normal to dry.", "Anyone who wants daily moisture without a heavy feel."])),
      ("How to Use", ul(["Apply morning and/or evening all over the body.",
                         "Smooth in with gentle sweeping movements until absorbed."]))],
     [("Brand", "Clarins"), ("Product Name", "Body-Smoothing Moisture Milk"), ("Product Type", "Body milk / lotion"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Best For", "Daily after-shower moisturising; all year round")],
     [("Dress straight away", "a light milk that melts in fast with no sticky finish."),
      ("Lasting comfort", "up to 48 hours of moisture for skin that feels soft and smooth."),
      ("Delicate neroli scent", "a fresh, softly floral fragrance that makes the daily routine feel special."),
      ("Generous 400ml", "a large bottle for all-over, everyday use – a lovely gift for a Clarins fan.")],
     [("Is it suitable for dry skin?", "Yes. It suits all skin types, including dry skin, giving up to 48 hours of moisture with a light texture that does not feel heavy."),
      ("Is it scented?", "Yes, lightly. It has a delicate neroli fragrance with floral and citrus notes, so it is not suitable if you need a fragrance-free lotion."),
      ("How is it different from Clarins Moisture-Rich Body Lotion?", "Moisture Milk is lighter and quick to absorb, ideal for everyday use on most skin types; Moisture-Rich is a more nourishing lotion aimed at dry skin.")],
     "done",
     "EAN 3666057220852 matched on VIDAL.fr ('Lait corps hydratant velours, Fl airless/400 ml' = Body-Smoothing Moisture Milk) + Pharmabest ('... à l'Aloe Vera 400ml'); parfumswinkel EAN in URL. Other EANs exist for the 400ml (Argos 3666057011092, old 3380810199802) – supplier's looks like the newer airless pack. Claims: up to 48h (Clarins UK, Clarins AE), light melt-in, smoother/velvety, aloe vera + shea butter (Clarins UK, Boots, Notino), all skin types (Boots, Notino), neroli scent (Clarins UK, Boots, Pharmabest). Some retailers mark it discontinued; Clarins UK still sells it. Title uses UK name (supplier: '... With Aloe Vera 400ml'). Unisex. Taxonomy Lotions & Moisturizers hb-3-2-9-10.")

# 7 Clarins Moisture-Rich Body Lotion 400ml  (needs-review: older EAN / formula)
item("3380810458169", "Clarins Moisture-Rich Body Lotion 400ml", "Clarins", "Unisex", "29.99", 2,
     "Body Lotion", "400", "ml", *LOTION,
     ["Clarins", "Unisex", "Bath & Body", "Body Lotion", "Moisture-Rich", "Shea Butter", "Dry Skin"],
     ("Clarins Moisture-Rich Body Lotion 400ml – Shea Butter for Dry Skin",
      "Shop Clarins Moisture-Rich Body Lotion 400ml with shea butter. A nourishing body lotion that softens and comforts dry skin. Free UK delivery over £40."),
     "A nourishing, softly floral body lotion with shea butter that wraps dry skin in comfort and leaves it soft and smooth.",
     "Clarins Moisture-Rich Body Lotion 400ml is a unisex nourishing body lotion made for dry skin. "
     "Rich in shea butter, it deeply nourishes and softens, helping skin feel more comfortable and supple, yet it absorbs quickly so you can carry on with your day. "
     "Warmed between the hands and massaged in, it leaves a soft, subtle floral scent and skin that looks smoother. "
     "The generous 400ml size makes it easy to use generously all over, every day.",
     [("Key Ingredients", ul(["<strong>Shea butter:</strong> rich in nourishing lipids that soften and comfort dry skin."])),
      ("Suits", ul(["Dry skin on the body.", "Anyone who wants a richer lotion than a light body milk."])),
      ("How to Use", ul(["Apply morning and/or evening to clean, dry skin.",
                         "Warm a little in your hands and massage in, working up from the ankles and wrists."]))],
     [("Brand", "Clarins"), ("Product Name", "Moisture-Rich Body Lotion"), ("Product Type", "Body lotion"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry skin"),
      ("Best For", "Daily nourishing care; autumn and winter, when skin feels dry")],
     [("Comfort for dry skin", "shea butter nourishes and softens skin that feels tight or rough."),
      ("Absorbs quickly", "rich in care but not heavy, so there is no long wait before dressing."),
      ("Soft floral scent", "a subtle fragrance that feels like a little luxury after a shower."),
      ("Big 400ml size", "plenty for all-over use, and a generous gift for a Clarins lover.")],
     [("Is it good for very dry skin?", "It is designed for dry skin: shea butter nourishes and softens, helping skin feel comfortable and supple."),
      ("Does it feel greasy?", "It is a nourishing lotion, richer than a body milk, but it absorbs quickly and does not leave a heavy film."),
      ("When is the best time to apply it?", "Morning and/or evening, ideally just after a shower or bath when skin is clean – especially through the colder months when skin tends to be drier.")],
     "needs-review",
     "needs-review: EAN 3380810458169 (older 33808 Clarins prefix) matched only on eBay UK ('Moisture Rich Body Lotion with Shea Butter 400ml sealed') + eBay ('CLA80076240' = clarins.co.uk product id), Elryan, Rings.dk ('400 ml Limited Edition'). Likely pre-relaunch formula or limited edition – CHECK THE PACK. Clarins UK relaunched (88% natural, raspberry water, tamarind etc. – NOT used since stock may be old formula); old formula listed peach milk, candlenut oil. Only shea butter written (both formulas). Dry skin (Escentual, Lyko, Elryan); subtle floral scent (Lyko, Escentual). Title uses UK name (supplier: 'Moisture-Rich Shea Butter Body Lotion'). Unisex. Taxonomy Lotions & Moisturizers hb-3-2-9-10.")

# 8 Clinique Antiperspirant-Deodorant Roll-On 75ml
item("0020714007058", "Clinique Antiperspirant-Deodorant Roll-On 75ml", "Clinique", "Women", "20.49", 5,
     "Deodorant Roll On", "75", "ml", *AP,
     ["Clinique", "Women", "Bath & Body", "Antiperspirant", "Roll-On", "Fragrance-Free", "Non-Staining"],
     ("Clinique Antiperspirant-Deodorant Roll-On 75ml – Fragrance-Free",
      "Shop Clinique Antiperspirant-Deodorant Roll-On 75ml. A fragrance-free, quick-drying roll-on for long-lasting protection that won't stain clothes."),
     "A simple, fragrance-free roll-on that dries quickly and gives long-lasting protection against wetness and odour.",
     "Clinique Antiperspirant-Deodorant Roll-On 75ml is a women's fragrance-free antiperspirant from Clinique's body care range. "
     "Its patented formula helps protect against wetness and odour all day, goes on smoothly, dries quickly and does not feel sticky. "
     "It is non-staining, so it will not mark your clothes, and with no fragrance it sits happily alongside whatever perfume you choose to wear.",
     [("Key Benefits", ul(["<strong>Long-lasting protection:</strong> helps keep underarms dry and odour-free all day.",
                           "<strong>Quick-drying and non-sticky:</strong> comfortable to dress in straight away.",
                           "<strong>Non-staining:</strong> helps avoid marks on clothes.",
                           "<strong>Fragrance-free:</strong> no scent to clash with your perfume."])),
      ROLL_HOW],
     [("Brand", "Clinique"), ("Product Name", "Antiperspirant-Deodorant Roll-On"), ("Product Type", "Roll-on antiperspirant deodorant"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Scent", "Fragrance-free"),
      ("Best For", "Everyday protection; all year round")],
     [("Lets your perfume shine", "fragrance-free, so it never competes with your favourite scent."),
      ("Fuss-free mornings", "dries quickly with no sticky feel, so you can get dressed straight away."),
      ("Kind to your wardrobe", "non-staining formula helps keep clothes free of marks."),
      ("A trusted name", "Clinique's no-nonsense approach to everyday essentials.")],
     [("Is it an antiperspirant or a deodorant?", "Both. It helps reduce wetness as an antiperspirant and also protects against odour."),
      ("Does it have a scent?", "No. It is fragrance-free, which makes it a good match for any perfume and a sensible choice if you prefer unscented products."),
      ("Will it leave marks on my clothes?", "It is designed to be non-staining. For best results let it dry fully before getting dressed.")],
     "done",
     "EAN 0020714007058 matched on Argos ('Clinique Anti-Perspirant Roll-on Deodorant 75ml') + Apotea.se ('Clinique Antiperspirant Deodorant Roll-On 75 ml'). Claims: long-lasting protection, quick-drying, non-staining (Lookfantastic, John Lewis, Argos, Apotea); non-sticky (John Lewis); fragrance-free (Lookfantastic, John Lewis). Paraben-free (1 source) and skin-type claims NOT used. 'Patented formula' (John Lewis, Apotea). GENDER: supplier Women kept; retailers sell it as the core (non-men's) roll-on, effectively unisex. Brand site not reachable. Taxonomy Anti-Perspirant hb-3-5-1.")

# 9 Clinique For Men Antiperspirant-Deodorant Roll-On 75ml
item("0020714131173", "Clinique For Men Antiperspirant-Deodorant Roll-On 75ml", "Clinique", "Men", "26.99", 3,
     "Deodorant Roll On", "75", "ml", *AP,
     ["Clinique", "Men", "Bath & Body", "Antiperspirant", "Roll-On", "Clinique For Men", "Fragrance-Free", "Allergy Tested"],
     ("Clinique For Men Antiperspirant-Deodorant Roll-On 75ml – Men's",
      "Shop Clinique For Men Antiperspirant-Deodorant Roll-On 75ml. A fragrance-free, allergy-tested men's roll-on that dries fast and protects all day."),
     "No-nonsense, fragrance-free protection for men – a fast-drying roll-on that keeps wetness and odour in check without marking clothes.",
     "Clinique For Men Antiperspirant-Deodorant Roll-On 75ml is a men's fragrance-free antiperspirant from the Clinique For Men range (previously known as Skin Supplies For Men). "
     "It gives long-lasting protection against wetness and odour, dries quickly and does not feel sticky, so it suits busy mornings and active days. "
     "The formula is allergy tested, suitable for all skin types and non-staining, and because it is fragrance-free it will not clash with your aftershave or cologne.",
     [("Key Benefits", ul(["<strong>Long-lasting protection:</strong> helps control wetness and odour through the day.",
                           "<strong>Fast-drying and non-sticky:</strong> no waiting around before you get dressed.",
                           "<strong>Non-staining:</strong> helps keep shirts free of marks.",
                           "<strong>Fragrance-free and allergy tested:</strong> suitable for all skin types."])),
      ROLL_HOW],
     [("Brand", "Clinique"), ("Product Name", "Clinique For Men Antiperspirant-Deodorant Roll-On"), ("Product Type", "Roll-on antiperspirant deodorant"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Skin Type", "All skin types"),
      ("Best For", "Everyday, work and active days; all year round")],
     [("Works with your aftershave", "fragrance-free, so your cologne stays the star."),
      ("Ready when you are", "dries fast with no sticky feel."),
      ("Shirt-friendly", "non-staining formula helps avoid marks on clothes."),
      ("Considerate formula", "allergy tested and suitable for all skin types.")],
     [("Is it suitable for sensitive skin?", "It is allergy tested, fragrance-free and suitable for all skin types. As with any antiperspirant, do not apply to broken or freshly irritated skin."),
      ("Is this the same as Clinique Skin Supplies For Men roll-on?", "Yes – Skin Supplies For Men was the earlier name of the Clinique For Men range, so you may see either name on the pack."),
      ("When should I apply it?", "Once a day to clean, dry underarms – after your shower is ideal – and let it dry before dressing.")],
     "done",
     "EAN 0020714131173 matched on Argos ('Clinique For Men Antiperspirant-Deodorant Roll-On, 75ml') – only strong EAN source; eBay AU catalogue 'Skin Supplies for Men Roll on Deodorant 75ml' (not verified). Name changed from 'Skin Supplies For Men' (supplier name) to 'Clinique For Men' (Argos, Printemps) – title uses current name. Claims: long-lasting, fast-drying, non-staining (Lookfantastic, John Lewis, Argos, Walmart); non-sticky (Argos, Walmart); fragrance-free (Argos, John Lewis, Walmart); allergy tested (Argos, Printemps); all skin types (Argos, Lookfantastic). Men. Taxonomy Anti-Perspirant hb-3-5-1.")

# 10 Davidoff Cool Water Deodorant Stick 70g  (needs-review: old EAN, alcohol status)
item("3414202000329", "Davidoff Cool Water Deodorant Stick 70g", "Davidoff", "Men", "17.49", 5,
     "Deodorant Stick", "70", "g", *DEO,
     ["Davidoff", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Cool Water", "Aquatic"],
     ("Davidoff Cool Water Deodorant Stick 70g – Men's Fresh Aquatic",
      "Shop Davidoff Cool Water Deodorant Stick 70g for men. The fresh aquatic Cool Water scent of mint, lavender, jasmine and amber in a handy stick."),
     "The cool, sea-fresh signature of Cool Water – mint and lavender over a clean, ambery finish – in an easy everyday deodorant stick.",
     "Davidoff Cool Water Deodorant Stick 70g is a men's deodorant scented with Cool Water, the fresh aquatic fragrance Davidoff introduced in 1988. "
     "It opens with a brisk, cooling burst of mint, lavender, coriander and rosemary, flows into a heart of jasmine, geranium, neroli and sandalwood, "
     "and settles into a warm, clean base of amber and musk. "
     "The 'cool water' feeling comes from that contrast of icy-fresh herbs with a soft, sun-warmed skin finish – like stepping out of the sea. "
     "The stick keeps you fresh through the day with a light trace of the fragrance.",
     [notes(("Top", "Mint, Lavender, Coriander, Rosemary"), ("Heart", "Jasmine, Geranium, Neroli, Sandalwood"), ("Base", "Amber, Musk")), STICK_HOW],
     [("Brand", "Davidoff"), ("Product Name", "Cool Water Deodorant Stick"), ("Product Type", "Deodorant stick"),
      ("Size", "70g"), ("Gender", "Men"), ("Fragrance Family", "Aquatic · Aromatic · Fresh"),
      ("Best For", "Everyday wear, gym and warm weather; spring and summer")],
     [("An icon of freshness", "the aquatic scent that set the standard for fresh men's fragrances."),
      ("Instant cool-down", "minty, herbal freshness that feels great after a shower or workout."),
      ("Layers with Cool Water", "pair it with the Eau de Toilette for a consistent, longer-feeling scent."),
      ("Easy gift add-on", "a practical extra for anyone who already loves Cool Water.")],
     [("What does Cool Water smell like?", "Clean and invigorating – cool mint and lavender like a sea breeze, a gentle floral-woody middle, and a soft, warm finish of amber and musk."),
      ("Is it good for summer?", "Yes. Its fresh, aquatic character is at its best in warm weather, after the gym or whenever you want to feel cooled down."),
      ("Is it an antiperspirant?", "No. It is a deodorant: it keeps you smelling fresh but is not designed to stop sweating.")],
     "needs-review",
     "needs-review: EAN 3414202000329 found only on weak sources (Fragrances4ever 'Cool Water Deodorant Stick 2.4 oz / 70 g For Men', ended eBay listing) – looks like an older Lancaster-era code; Superdrug UK 70g stick uses EAN 3607342727120, current EU stick is 75ml. Alcohol-free UNCONFIRMED (eBay only; current 75ml contains alcohol) – not claimed. CHECK THE PACK: net weight and whether 'alcohol free'. Notes agreed by Parfumo + Tendance Parfums (EDT); oakmoss left out (tier disputed). Aquatic (Parfumo fresh-aquatic, Superdrug fresh aquatic, Tendance aquatic/fougère). 1988 (Parfumo, Tendance, Walmart). Men. Taxonomy Deodorant hb-3-5-2.")

write_outputs(".")
