import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
WIT = "Whatever It Takes"; WOW = "Woods of Windsor"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def scent(*pairs): return ("Scent", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
FLAM = "For external use only. Flammable – keep away from heat and flames."
MIST_MF = lambda of, fr: {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}
MHOW = how("Spray over the body from about 15–20cm, after showering or whenever you want a refresh.",
           "Re-apply through the day as you like – it is lighter than a perfume.",
           "Avoid the eyes and broken skin. " + FLAM)
HC_HOW = how("Smooth a small amount onto clean, dry hands.",
             "Massage in until absorbed, paying attention to knuckles, fingertips and cuticles.",
             "Use daily and after washing your hands.")

# ---------------------------------------------------------------- 1 WIT Serena Williams Breath of Passion Flower
item("0815940027143", "Whatever It Takes Serena Williams Breath of Passion Flower Body Mist 240ml", WIT, "Women", "14.49", 5,
     "Body Mist", "240", "ml", "body-mist", GPC["fragrance"], MIST_MF(["Floral"], ["Floral"]),
     [WIT, "Women", "Bath & Body", "Body Mist", "Serena Williams", "Floral", "Passion Flower"],
     ("Whatever It Takes Breath of Passion Flower Body Mist 240ml",
      "Shop Whatever It Takes Serena Williams Breath of Passion Flower Body Mist 240ml, an exotic floral mist for women." + FREE),
     "An exotic, sunny floral body mist that centres on the lush, heady bloom of passion flower.",
     "Whatever It Takes Serena Williams Breath of Passion Flower Body Mist 240ml is a women's body mist created in collaboration with tennis champion Serena Williams. "
     "It opens bright and lively, then blooms into its passion flower heart – an exotic, slightly sweet floral that gives the mist its name – "
     "before softening into a warm, comfortable trail on the skin. "
     "Light enough to spray freely, it is made for everyday wear, and the 240ml bottle keeps you topped up for weeks.",
     [notes(("Heart", "Passion Flower")), MHOW],
     [("Brand", WIT), ("Product Name", "Serena Williams Breath of Passion Flower Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "240ml"), ("Gender", "Women"), ("Fragrance Family", "Floral · Exotic"),
      ("Best For", "Everyday wear, warm days and holidays; spring and summer")],
     [("A Serena Williams collaboration", "part of the Whatever It Takes range created with the tennis legend."),
      ("Exotic and uplifting", "a sunny passion flower scent that feels like a mini escape."),
      ("Spray from head to toe", "a light mist for a refresh after the gym, the school run or the shower."),
      ("Big 240ml bottle", "great value for daily use and an easy gift for a fan of florals.")],
     [("What does Breath of Passion Flower smell like?", "A lush, exotic floral: bright at first, then the sweet, heady bloom of passion flower, finishing soft and warm."),
      ("Is it a perfume?", "No, it is a body mist – lighter and more relaxed than a perfume, so you can spray it generously and re-apply through the day."),
      ("Is it connected to Serena Williams?", "Yes. The mist belongs to the Whatever It Takes range created in collaboration with Serena Williams.")],
     "needs-review",
     "NEEDS REVIEW: only the passion-flower heart is confirmed (Superdrug + PriceSpy + ukpricecomparison); Superdrug's citrus top / warm creamy base is 1 source, so only the heart is listed. "
     "EAN 0815940027143 found on 1 source only (ukpricecomparison). Superdrug: 'created in collaboration with Serena Williams', 240ml, exotic floral. Supplier gender Women kept (all retailers women's). No charity named in sources, so none stated.")

# ---------------------------------------------------------------- 2 WIT Serena Williams Flame of the Forest
item("0815940027129", "Whatever It Takes Serena Williams Flame of the Forest Body Mist 240ml", WIT, "Women", "14.49", 5,
     "Body Mist", "240", "ml", "body-mist", GPC["fragrance"], MIST_MF(["Floral"], ["Floral"]),
     [WIT, "Women", "Bath & Body", "Body Mist", "Serena Williams", "Floral", "Flame of the Forest"],
     ("Whatever It Takes Flame of the Forest Body Mist 240ml",
      "Shop Whatever It Takes Serena Williams Flame of the Forest Body Mist 240ml, a forest-inspired floral body mist for women." + FREE),
     "A forest-inspired floral body mist with a warm, glowing character that sets it apart from lighter, fresher mists.",
     "Whatever It Takes Serena Williams Flame of the Forest Body Mist 240ml is a women's body mist from the Whatever It Takes range created with Serena Williams. "
     "Inspired by the forest, it pairs a floral heart with a warmer, glowing finish, giving a scent that feels a little richer than a typical fresh mist while staying light on the skin. "
     "Spray it freely after showering or before heading out; the generous 240ml bottle is made for everyday use.",
     [scent(("Character", "Floral, forest-inspired and warm"), ("Strength", "Light body mist – softer than a perfume")), MHOW],
     [("Brand", WIT), ("Product Name", "Serena Williams Flame of the Forest Body Mist"), ("Product Type", "Body mist"),
      ("Volume", "240ml"), ("Gender", "Women"), ("Fragrance Family", "Floral · Woody"),
      ("Best For", "Everyday wear and evenings out; autumn and winter as well as warm days")],
     [("Warmer than most mists", "a floral with a glowing, forest-inspired depth."),
      ("Made with Serena Williams", "part of the tennis legend's Whatever It Takes collection."),
      ("Wear it your way", "light enough to layer over lotion or re-spray through the day."),
      ("Easy to give", "a large 240ml bottle at a friendly price – a good stocking filler.")],
     [("What does Flame of the Forest smell like?", "A floral scent with a warmer, forest-inspired feel – softer and more relaxed than a perfume."),
      ("Is it a good gift?", "Yes – a generous 240ml mist from the Serena Williams collaboration makes an easy present for anyone who loves floral scents."),
      ("Can I wear it in the colder months?", "Yes. Its warmer character makes it a nice choice for autumn and winter, while it stays light enough for summer.")],
     "needs-review",
     "NEEDS REVIEW: no note pyramid agreed by 2 sources (Officially Gorgeous strawberry/peach/peony/musk looks generic; Superdrug woody-citrus smoky floral; Welzo green; Cosmetify fruity floral) – only 'floral' + 'forest-inspired' used. "
     "EAN 815940027129 confirmed (Welzo GTIN + 2 eBay UPC listings). 240ml (Superdrug, Welzo, Red Label). Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Woods of Windsor Lavender
item("5056179307766", "Woods of Windsor Lavender Nourishing Hand Cream 75ml", WOW, "Unisex", "15.49", 5,
     "Hand Cream", "75", "ml", "hand-cream", GPC["skin-care"], {},
     [WOW, "Unisex", "Bath & Body", "Hand Cream", "Lavender", "Shea Butter", "Dry Hands"],
     ("Woods of Windsor Lavender Nourishing Hand Cream 75ml",
      "Shop Woods of Windsor Lavender Nourishing Hand Cream 75ml, a calming lavender hand cream with shea butter for dry hands." + FREE),
     "A calming, nourishing hand cream with shea butter and the soothing scent of lavender.",
     "Woods of Windsor Lavender Nourishing Hand Cream 75ml is a unisex hand cream from the heritage British brand, first established in Windsor in 1770. "
     "Enriched with shea butter, it softens and comforts dry hands, and its non-greasy texture sinks in quickly so you can get straight on with your day. "
     "The classic lavender scent is calming and gentle, a small moment of calm every time you use it.",
     [keys(("Shea butter", "nourishes and softens dry hands")),
      scent(("Character", "Calming, herbal and floral"), ("Signature note", "Lavender")),
      HC_HOW],
     [("Brand", WOW), ("Product Name", "Lavender Nourishing Hand Cream"), ("Product Type", "Hand cream"),
      ("Volume", "75ml"), ("Gender", "Unisex"), ("Skin Type", "Dry hands"), ("Scent Family", "Floral · Herbal"),
      ("Best For", "Everyday use, winter and cold weather, after washing hands")],
     [("Soothing lavender", "a calm, classic scent that turns hand care into a little ritual."),
      ("Non-greasy finish", "absorbs quickly, so you can use your phone or keyboard straight away."),
      ("Handbag size", "the 75ml size is easy to keep at your desk, by the sink or in your bag."),
      ("A British classic", "from Woods of Windsor, a name dating back to 1770 – a lovely small gift.")],
     [("Is it good for very dry hands?", "Yes. It is made for dry hands, with shea butter to nourish and soften the skin."),
      ("Does it leave hands greasy?", "No. It is a fast-absorbing, non-greasy cream."),
      ("How strong is the lavender scent?", "It is a soft, soothing lavender that you notice as you apply it and that settles gently on the skin.")],
     "done",
     "EAN 5056179307766: Superdrug (EAN) + Welzo (GTIN) + Debenhams SKU. Shea butter: Superdrug + Cosmetify; non-greasy/fast-absorbing: Superdrug, Cosmetify, Welzo, Debenhams; dry hands: Superdrug + Debenhams. "
     "Vitamin E/B5, paraben-free, made in UK only on Cosmetify – left out. 1770 Windsor: Grace's Guide. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Woods of Windsor Lily of the Valley
item("5056179307810", "Woods of Windsor Lily of the Valley Hand Cream 75ml", WOW, "Unisex", "15.49", 5,
     "Hand Cream", "75", "ml", "hand-cream", GPC["skin-care"], {},
     [WOW, "Unisex", "Bath & Body", "Hand Cream", "Lily of the Valley", "Floral", "Dry Hands"],
     ("Woods of Windsor Lily of the Valley Hand Cream 75ml",
      "Shop Woods of Windsor Lily of the Valley Hand Cream 75ml, a non-greasy daily hand cream with a fresh, delicate floral scent." + FREE),
     "A light, non-greasy hand cream wrapped in the fresh, delicate floral scent of lily of the valley.",
     "Woods of Windsor Lily of the Valley Hand Cream 75ml is a unisex everyday hand cream from the British brand whose story began in Windsor in 1770. "
     "It gives dry hands non-greasy hydration, leaving them soft and comfortable without a sticky feel. "
     "The scent is the brand's lily of the valley – fresh, green and gently sweet, like the tiny white bell flowers of an English spring garden.",
     [scent(("Character", "Fresh, green and floral"), ("Signature note", "Lily of the valley")),
      HC_HOW],
     [("Brand", WOW), ("Product Name", "Lily of the Valley Hand Cream"), ("Product Type", "Hand cream"),
      ("Volume", "75ml"), ("Gender", "Unisex"), ("Skin Type", "Dry hands"), ("Scent Family", "Floral · Green"),
      ("Best For", "Daily use, spring days and after washing hands")],
     [("Spring in your hands", "a fresh lily of the valley scent that feels clean and uplifting."),
      ("Non-greasy hydration", "softens dry hands without leaving a film."),
      ("Everyday essential", "a 75ml size to keep by the sink, at work or in your bag."),
      ("Thoughtful little gift", "a pretty, classic floral from a heritage British brand.")],
     [("What does it smell like?", "Fresh and delicate – the green, softly sweet scent of lily of the valley flowers."),
      ("Is it suitable for dry hands?", "Yes. It is designed to give dry hands everyday, non-greasy hydration."),
      ("How often can I use it?", "As often as you like – it is made for daily use, especially after washing your hands.")],
     "needs-review",
     "NEEDS REVIEW: key ingredients not confirmed by 2 sources (vitamin E + shea butter on Debenhams only) – no ingredients listed; detailed scent notes differ (Superdrug green/floral/woody vs Debenhams green leaves/geranium/citrus) – only lily of the valley used. "
     "EAN 5056179307810: Superdrug (EAN) + Debenhams SKU. Retailers name it 'Lily of the Valley Hand Cream 75ml' (no 'Nourishing') – used that. Non-greasy daily use: Superdrug + Cosmetify; dry hands: Superdrug + Debenhams. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Woods of Windsor True Rose
item("5056179307773", "Woods of Windsor True Rose Hand Cream 75ml", WOW, "Unisex", "14.99", 5,
     "Hand Cream", "75", "ml", "hand-cream", GPC["skin-care"], {},
     [WOW, "Unisex", "Bath & Body", "Hand Cream", "True Rose", "Rose", "Shea Butter"],
     ("Woods of Windsor True Rose Hand Cream 75ml | Shea Butter",
      "Shop Woods of Windsor True Rose Hand Cream 75ml with shea butter, vitamins E and B5, a non-greasy cream with a rose scent." + FREE),
     "A romantic rose hand cream with shea butter and vitamins E and B5, lifted by fresh green violet leaves.",
     "Woods of Windsor True Rose Hand Cream 75ml is a unisex hand cream from the British brand founded in Windsor in 1770. "
     "Shea butter, vitamin E and vitamin B5 work together to soften and condition dry hands, in a non-greasy formula made with 97% naturally derived ingredients and no parabens. "
     "Its True Rose scent opens with a crisp touch of green violet leaves before the full, warm rose comes through – a classic English garden fragrance that lingers softly on the skin.",
     [keys(("Shea butter", "rich nourishment for dry skin"),
           ("Vitamin E", "a skin-conditioning antioxidant"),
           ("Vitamin B5 (panthenol)", "helps skin feel soft and smooth"),
           ("Formula", "97% naturally derived ingredients, paraben-free")),
      scent(("Character", "Romantic, green and floral"), ("Signature notes", "Green violet leaves and rose")),
      HC_HOW],
     [("Brand", WOW), ("Product Name", "True Rose Hand Cream"), ("Product Type", "Hand cream"),
      ("Volume", "75ml"), ("Gender", "Unisex"), ("Skin Type", "Dry hands"), ("Scent Family", "Floral · Rose"),
      ("Best For", "Everyday use, cold weather and gifting")],
     [("A true rose scent", "a classic English rose, freshened by green violet leaves."),
      ("Caring formula", "shea butter plus vitamins E and B5 for soft, comfortable hands."),
      ("Light and quick", "non-greasy, so it absorbs without slipping or sticking."),
      ("Perfect small present", "a heritage British brand in a handy 75ml size.")],
     [("What does True Rose smell like?", "A romantic, classic rose with a fresh green opening of violet leaves, finishing warm and soft."),
      ("Is it paraben-free?", "Yes. It is paraben-free and made with 97% naturally derived ingredients."),
      ("Will it help very dry hands?", "It is made for dry hands: shea butter and vitamins E and B5 nourish and soften without a greasy feel.")],
     "done",
     "EAN 5056179307773: Superdrug (EAN) + Welzo (GTIN) + Debenhams SKU. Shea butter, vitamin E, B5, 97% naturally derived, paraben-free, scent violet leaves + rose: MyHairandBeauty + Welzo. Non-greasy: Superdrug, Cosmetify, Welzo, Debenhams. "
     "Sources say 'rose otto' / 'damask rose' – kept as 'rose' (no origins, listing standard). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Yardley Imperial Jasmine Soap
item("4035773088746", "Yardley Imperial Jasmine Soap 100g", "Yardley", "Unisex", "12.49", 5,
     "Soap", "100", "g", "bar-soap", GPC["body-wash"], {"age-group": ["Adults"], "fragrance": ["Jasmine", "Floral"]},
     ["Yardley", "Unisex", "Bath & Body", "Soap", "Bar Soap", "Imperial Jasmine", "Jasmine", "Floral"],
     ("Yardley Imperial Jasmine Soap 100g | Floral Bar Soap",
      "Shop Yardley Imperial Jasmine Soap 100g, a classic jasmine-scented bar soap from Yardley London with a rich, creamy lather." + FREE),
     "A classic bar soap from Yardley London with a rich, creamy lather and the heady, romantic scent of jasmine.",
     "Yardley Imperial Jasmine Soap 100g is a unisex bar soap from Yardley London, the British perfumer and soap maker founded in 1770. "
     "It works into a rich, creamy lather that cleanses the skin for everyday use at the sink, in the bath or in the shower. "
     "The Imperial Jasmine fragrance is a warm white floral built around jasmine, filling the bathroom with its scent each time you wash.",
     [scent(("Character", "Warm, romantic white floral"), ("Signature note", "Jasmine")),
      how("Work the bar into a lather with water on wet hands or skin.", "Massage over the skin, then rinse well.",
          "Let the soap dry between uses to make it last longer. Avoid contact with the eyes.")],
     [("Brand", "Yardley"), ("Product Name", "Imperial Jasmine Soap"), ("Product Type", "Bar soap"),
      ("Weight", "100g (single bar)"), ("Gender", "Unisex"), ("Scent Family", "Floral · Jasmine"),
      ("Best For", "Everyday hand and body washing, guest bathrooms, all year round")],
     [("Heritage British soap", "from Yardley London, soap makers since 1770."),
      ("Creamy lather", "a rich, comforting wash for hands and body."),
      ("Fragrant bathroom", "the jasmine scent freshens a basin or guest bathroom."),
      ("A classic gift", "pop it in a stocking or a gift basket for lovers of florals.")],
     [("What does Imperial Jasmine smell like?", "A warm, heady white floral centred on jasmine – romantic and a little old-fashioned in the nicest way."),
      ("Is this a single bar?", "Yes, it is one 100g bar of soap."),
      ("Can I use it on my body as well as my hands?", "Yes. It is an everyday soap for hands and body; rinse well and avoid the eyes.")],
     "needs-review",
     "NEEDS REVIEW: no ingredient list found anywhere (no ingredient claims made; triple-milled 1 Indian source only – left out). EAN 4035773088746 on Superdrug only (marketplace seller). "
     "Name/100g single bar: Superdrug ('Imperial Jasmin Soap') + Cosmetify; jasmine scent: Superdrug, Cosmetify, Lulu; creamy lather: Superdrug + Lulu. Yardley 1770: Yardley UK + Wikipedia. Supplier gender Unisex kept.")

write_outputs()
