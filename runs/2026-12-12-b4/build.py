import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*x): return ("Key Ingredients", ul(list(x)))
def how(*steps): return ("How to Use", ul(list(steps)))
def feats(*x): return ("Key Features", ul(list(x)))
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
YL, VS = "Yardley", "Victoria's Secret"
LAV = (("Top", "Bergamot, Clary Sage"),
       ("Heart", "English Lavender, Eucalyptus, Geranium, Jasmine, Chamomile, Violet"),
       ("Base", "Wood, Vanilla, Patchouli"))
ROSE = (("Top", "Sparkling Citrus, Rose, Tea Accord"), ("Heart", "Rose Bud, Magnolia, Violet, Cassis"),
        ("Base", "Warm Woods, Patchouli, Musk"))
SPRAY_HOW = ["Shake the can well.", "Spray at least 15cm away from the body, over skin or clothing.",
             "Flammable: keep away from heat and flames. For external use only; do not spray near the eyes or on broken skin."]
HERITAGE = "Yardley London has been capturing the fragrance of English flowers since 1770"

# ---------------------------------------------------------------- 1 VS Pure Seduction Body Lotion
item("0197575027416", "Victoria's Secret Pure Seduction Body Lotion 236ml", VS, "Women", "21.99", 5, "Body Lotion", "236", "ml",
     *CREAM, [VS, "Women", "Bath & Body", "Body Lotion", "Pure Seduction", "Fruity Floral"],
     ("Victoria's Secret Pure Seduction Body Lotion 236ml – Women's Lotion",
      "Victoria's Secret Pure Seduction Body Lotion 236ml for women: a moisturising fragrance lotion with juicy red plum and freesia. Free UK delivery over £40."),
     "Bold, juicy and playful – red plum and crushed freesia in a softening fragrance lotion.",
     "Victoria's Secret Pure Seduction Body Lotion 236ml is a women's fragrance lotion from one of the brand's best-loved scent collections. "
     "Ripe red plum and a touch of casaba melon give it a sweet, juicy opening, while freesia brings a fresh floral heart that keeps the fruit from feeling heavy. "
     "As the lotion sinks in, skin is left soft and moisturised with a sweet fruity-floral scent that lingers close to the body – the seductive side of Pure Seduction is all in that ripe, mouth-watering plum.",
     [("Fragrance Notes", ul(["<strong>Key notes:</strong> Red Plum, Casaba Melon, Freesia"])),
      how("Smooth over clean skin after a bath or shower and massage in until absorbed.",
          "For a longer-lasting scent, layer under the matching Pure Seduction Fragrance Mist.",
          "For external use only; avoid contact with the eyes.")],
     [("Brand", VS), ("Product Name", "Pure Seduction Body Lotion"), ("Product Type", "Fragrance body lotion"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Scent Family", "Fruity · Floral"),
      ("Best For", "Daily after-shower care; spring and summer")],
     [("Moisture with a scent", "softens skin while leaving a sweet, fruity-floral fragrance behind."),
      ("Made to layer", "smooth it on before the Pure Seduction mist and the scent lasts longer."),
      ("Juicy, not sugary", "the freesia keeps the ripe plum fresh and easy to wear."),
      ("A sweet little gift", "a recognisable Victoria's Secret scent that makes an easy present.")],
     [("What does Pure Seduction smell like?", "Like a bowl of ripe, juicy plums with fresh flowers beside it – sweet and fruity, softened by a clean freesia note."),
      ("Is it the same scent as the Pure Seduction mist?", "Yes – it carries the same Pure Seduction fragrance, so the lotion and mist are designed to be worn together."),
      ("Is this the Candied or Whipped version?", "No – this is the classic Pure Seduction Body Lotion. Candied and Whipped are separate variations with different notes.")],
     "done",
     "EAN 0197575027416 matched Superdrug UK (marketplace listing). Also Next UK ('Pure Seduction 236ml Body Lotion') + VS US ('Classic Fragrance Lotion'). Notes red plum + freesia: VS US + Superdrug + Parfumo; casaba melon VS US + Parfumo. Cyclamen/musk/rosewood single source – not used. Moisturising: VS US + Superdrug; '24-hour' single source – not used. Layer with mist: Next + Superdrug. How-to (apply after shower) is standard lotion wording – no retailer directions. Aloe/vitamin E only in INCI – not claimed. Women = supplier + VS women's line.")

# ---------------------------------------------------------------- 2 Yardley April Violets Body Spray
item("5060322952505", "Yardley April Violets Body Spray 75ml", YL, "Women", "12.49", 2, "Body Spray", "75", "ml",
     *MIST(["Floral", "Powdery"], ["Floral", "Vanilla"]),
     [YL, "Women", "Bath & Body", "Body Spray", "April Violets", "Floral", "Vegan"],
     ("Yardley April Violets Body Spray 75ml – Women's Powdery Floral",
      "Shop Yardley April Violets Body Spray 75ml for women: a vegan body spray of violet leaves, mimosa and soft vanilla, with the April Violets EDT scent."),
     "A gentle, powdery violet in a handbag-sized spray – green violet leaves, mimosa and a soft vanilla finish.",
     "Yardley April Violets Body Spray 75ml is a women's deodorising body fragrance carrying the same scent as the April Violets eau de toilette, blended with natural extracts. "
     "It opens with fresh, green violet leaves and a hint of citrus, then softens into a delicate floral heart of mimosa and white peach. "
     "Sandalwood and vanilla give it a warm, powdery dry-down, so the violet feels nostalgic and comforting rather than sharp – a light, refreshing scent to spray all over and top up through the day.",
     [notes(("Top", "Violet Leaves, Citrus"), ("Heart", "Mimosa, White Peach"), ("Base", "Sandalwood, Vanilla")),
      ("Key Features", ul(["Same fragrance as April Violets Eau de Toilette, with natural extracts",
                           "Contains violet leaf extract", "95% naturally derived ingredients; vegan and cruelty-free",
                           "Handbag-sized 75ml aerosol"])),
      how(*SPRAY_HOW)],
     [("Brand", YL), ("Product Name", "April Violets Body Spray"), ("Product Type", "Deodorising body fragrance (aerosol)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Powdery"),
      ("Best For", "Everyday wear and spring days; all year round")],
     [("A classic, made easy", "the April Violets scent in a light spray you can use from head to toe."),
      ("Fits any bag", "the 75ml can is made for quick freshen-ups on the go."),
      ("Kinder formula", "vegan, cruelty-free and 95% naturally derived."),
      ("Lovely for gifting", "a pretty stocking filler for anyone who loves old-fashioned florals.")],
     [("What does April Violets smell like?", "Soft and powdery, like a posy of fresh violets – green and slightly citrusy at first, then gently floral over a creamy, vanilla-warm base."),
      ("Is it the same scent as April Violets Eau de Toilette?", "Yes – Yardley makes the body spray with the same fragrance as the eau de toilette, in a lighter, all-over format."),
      ("Can I spray it on clothes?", "Yes, it can be worn on skin and clothing. Hold it at least 15cm away and test on a hidden area of delicate fabrics first.")],
     "done",
     "EAN 5060322952505 matched Superdrug UK + eBay UK + Welzo. Pyramid: Yardley site (spray + EDT pages) + vivir.com agree on tiers used; iris/orris and rose left out (tier disagrees). Superdrug description wrongly shows lavender copy – ignored. Same scent as EDT, 95% natural, vegan, cruelty-free: Yardley; violet leaf extract: Superdrug INCI + Welzo. Aerosol (butane/propane in INCI). Flammable/15cm: Superdrug. Launch year 1913 only in fragrance databases – not used. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 3 Yardley English Lavender Body Lotion
item("5060322952260", "Yardley English Lavender Body Lotion 250ml", YL, "Women", "15.99", 3, "Body Lotion", "250", "ml",
     *CREAM, [YL, "Women", "Bath & Body", "Body Lotion", "English Lavender", "Moisturising"],
     ("Yardley English Lavender Body Lotion 250ml – Women's Moisturiser",
      "Shop Yardley English Lavender Body Lotion 250ml: a quick-absorbing moisturiser with shea butter, sweet almond oil and lavender extract for all skin types."),
     "A calming English Lavender lotion that sinks in fast and leaves skin soft, never greasy.",
     "Yardley English Lavender Body Lotion 250ml is a moisturising body lotion for all skin types, scented with Yardley's signature English Lavender. "
     "A nourishing blend of shea butter, sweet almond oil and plant oils softens the skin, while glycerin helps it hold on to moisture. "
     "It absorbs quickly with no greasy or sticky feel, leaving a soft, herbal lavender scent that makes it a relaxing finish to a bath or an evening shower – a nod to the English Lavender heritage Yardley is known for.",
     [keys("<strong>Shea butter and sweet almond oil:</strong> nourish and soften dry skin",
           "<strong>Sunflower, rosehip and borage seed oils:</strong> a blend of plant oils for comfort and suppleness",
           "<strong>Glycerin and panthenol:</strong> help skin attract and hold moisture",
           "<strong>Vitamin E and lavender flower extract</strong>"),
      how("Pump a little lotion into your palm and warm it between your hands.",
          "Massage into clean skin after a bath or shower until absorbed.",
          "For external use only.")],
     [("Brand", YL), ("Product Name", "English Lavender Body Lotion"), ("Product Type", "Moisturising body lotion"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"), ("Scent", "English Lavender"),
      ("Best For", "Daily moisturising and evening wind-down routines")],
     [("Soft without the shine", "absorbs quickly with no greasy or sticky residue."),
      ("Caring oils", "shea butter, almond, rosehip and borage oils in one lotion."),
      ("A calmer evening", "the gentle lavender scent turns moisturising into a moment to unwind."),
      ("Handy pump bottle", "250ml with a pump for easy everyday use.")],
     [("Is it suitable for dry skin?", "Yes – it is made for all skin types, and the shea butter and plant oils make it a good everyday choice for skin that feels dry."),
      ("Does it leave a strong scent?", "It leaves a soft English Lavender fragrance that is noticeable but gentle, so it sits nicely under a perfume or alongside the matching body spray."),
      ("When is the best time to use it?", "Straight after a bath or shower, while skin is clean – many people enjoy it in the evening as part of a relaxing routine.")],
     "done",
     "EAN 5060322952260 matched Superdrug UK ('Yardley Lavender Body Lotion 250ml'); Notino image file shows same EAN. Name: Cosmetify. All skin types: Superdrug + Notino. Quick-absorbing, non-greasy: Superdrug + Cosmetify. INCI (glycerin, sweet almond, shea, sunflower, rosehip, borage, panthenol, tocopherol, lavender flower extract): Superdrug + Notino agree. How-to: Superdrug + Notino. No pyramid for the lotion – scent described generally. Vegan/% natural single source (Notino) – not used. Women = supplier (pages not gendered).")

# ---------------------------------------------------------------- 4 Yardley English Lavender Body Spray
item("5060322952291", "Yardley English Lavender Body Spray 75ml", YL, "Women", "12.99", 5, "Body Spray", "75", "ml",
     *MIST(["Aromatic", "Floral"], ["Lavender", "Floral"]),
     [YL, "Women", "Bath & Body", "Body Spray", "English Lavender", "Aromatic", "Vegan"],
     ("Yardley English Lavender Body Spray 75ml – Women's Aromatic Floral",
      "Shop Yardley English Lavender Body Spray 75ml for women: a vegan deodorising body spray with bergamot, clary sage and lavender. Free UK delivery over £40."),
     "Fresh, herbal and soothing – bergamot and clary sage over Yardley's classic English Lavender.",
     f"Yardley English Lavender Body Spray 75ml is a women's deodorising body spray with the same fragrance as the English Lavender eau de toilette, blended with natural extracts. "
     "Bright bergamot and herbal clary sage open it with a clean, uplifting lift, before the lavender heart unfolds with eucalyptus, geranium, jasmine and chamomile. "
     f"Soft woods, vanilla and patchouli round it off, giving the lavender a gentle warmth instead of a sharp, medicinal edge. {HERITAGE}, and this light, all-over spray is the easiest way to wear its most famous scent.",
     [notes(*LAV),
      ("Key Features", ul(["Same fragrance as English Lavender Eau de Toilette, with natural extracts",
                           "Contains lavender flower extract", "Vegan; 95% naturally derived and cruelty-free (Yardley)",
                           "Handbag-sized 75ml aerosol"])),
      how(*SPRAY_HOW)],
     [("Brand", YL), ("Product Name", "English Lavender Body Spray"), ("Product Type", "Deodorising body spray (aerosol)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Floral"),
      ("Best For", "Everyday freshness, travel and the gym bag; all year round")],
     [("Instantly refreshing", "a light, herbal spritz that feels clean and calming."),
      ("A British classic", "Yardley's signature English Lavender in a quick, all-over spray."),
      ("On-the-go size", "the 75ml can slips into a handbag or gym bag."),
      ("Easy stocking filler", "an affordable treat for lavender lovers of every age.")],
     [("What does English Lavender smell like?", "Like a fresh sprig of lavender with a herbal, slightly minty edge from clary sage and eucalyptus, softened by warm woods and a touch of vanilla."),
      ("Is it a deodorant?", "It is a deodorising body fragrance – it freshens and scents the body. It is not sold as an anti-perspirant."),
      ("Is it vegan?", "Yes – Yardley and Boots both describe the English Lavender Body Spray as vegan.")],
     "done",
     "EAN 5060322952291 matched Superdrug UK + eBay UK; Boots + Yardley site same item. Pyramid: Yardley + Boots + myhairandbeauty (identical). Deodorising body spray, same scent as EDT: Yardley + Boots + Superdrug. Vegan: Yardley + Boots; 95% natural/cruelty-free: Yardley only. Aerosol (butane/propane in Boots INCI). Flammable, 15cm: Boots + Superdrug. eBay '24h protection' not used. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 5 Yardley English Lavender Cologne Stick
item("5060322952307", "Yardley English Lavender Cologne Stick 20ml", YL, "Women", "13.99", 5, "Cologne Stick", "20", "ml",
     "perfume", GPC["fragrance"], {"age-group": ["Adults"], "olfactory-family": ["Aromatic", "Floral"], "fragrance": ["Lavender", "Floral"]},
     [YL, "Women", "Bath & Body", "Cologne Stick", "Solid Perfume", "English Lavender", "Vegan"],
     ("Yardley English Lavender Cologne Stick 20ml – Women's Solid Fragrance",
      "Shop Yardley English Lavender Cologne Stick 20ml for women: a cooling solid cologne for pulse points with soothing lavender, bergamot and clary sage."),
     "A cooling solid cologne that brings the soothing freshness of English Lavender to your wrists in seconds.",
     "Yardley English Lavender Cologne Stick 20ml is a women's solid cologne – a stick of fragrance, not a deodorant – made to be swept over pulse points whenever you want a lift. "
     "It feels cool on the skin, releasing a fresh burst of bergamot and clary sage before the lavender heart, with eucalyptus, geranium, jasmine and chamomile, comes through. "
     "A soft base of wood, vanilla and patchouli keeps the scent gentle and comforting, so it is as calming as it is refreshing – the refreshing, soothing character English Lavender has been loved for.",
     [notes(*LAV),
      how("Glide the stick over pulse points such as the wrists and neck.",
          "Reapply through the day whenever you want a cool, fresh lift.",
          "Contains alcohol: for external use only; avoid the eyes and broken skin.")],
     [("Brand", YL), ("Product Name", "English Lavender Cologne Stick"), ("Product Type", "Solid cologne stick"),
      ("Volume", "20ml"), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Floral"),
      ("Best For", "Handbag top-ups, travel and warm days")],
     [("Cool and calming", "a refreshing, cooling feel with the soothing scent of lavender."),
      ("Spill-proof", "a solid stick that is easy to carry and mess-free in a bag."),
      ("Made for pulse points", "a quick sweep on wrists or neck refreshes you in seconds."),
      ("A charming little gift", "a nostalgic Yardley classic that makes a thoughtful extra.")],
     [("Is the cologne stick a deodorant?", "No – it is a solid cologne (fragrance) stick for pulse points. It is not designed for underarm use or sweat protection."),
      ("How do I use a cologne stick?", "Glide the stick lightly over your wrists and neck. It feels cool on application and leaves a light lavender scent."),
      ("Is it good for travel?", "Yes – at 20ml and solid, it is compact and less likely to leak than a liquid, which makes it handy for handbags and weekends away.")],
     "done",
     "EAN 5060322952307 matched Superdrug UK ('Lavender Cologne Stick Solid Perfume Stick for Women 20ml'). Yardley site + Boots: 'cooling cologne stick with the refreshing and soothing properties of English Lavender', pulse points. It is a SOLID COLOGNE, not a deodorant (supplier form 'Deodorant Stick' – listed as Cologne Stick, perfume taxonomy). Pyramid Yardley + Boots + Superdrug. Contains alcohol (Boots + Superdrug INCI). Shea butter only on Superdrug INCI – not claimed. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 6 Yardley English Lavender Fragrance Mist
item("5060322953915", "Yardley English Lavender Fragrance Mist 200ml", YL, "Women", "15.49", 4, "Body Mist", "200", "ml",
     *MIST(["Aromatic", "Floral"], ["Lavender", "Floral"]),
     [YL, "Women", "Bath & Body", "Body Mist", "English Lavender", "Moisturising", "Vegan"],
     ("Yardley English Lavender Fragrance Mist 200ml – Women's Aromatic Mist",
      "Shop Yardley English Lavender Fragrance Mist 200ml for women: a quick-drying, moisturising body mist with lavender, bergamot, sweet almond and vitamin E."),
     "A soft, moisturising veil of English Lavender – herbal, calming and quick to dry.",
     "Yardley English Lavender Fragrance Mist 200ml is a women's body mist that scents and cares for the skin at the same time. "
     "Its fine spray opens with bergamot and clary sage, then reveals the familiar English Lavender heart with soft touches of geranium, jasmine and chamomile, before settling on wood, vanilla and patchouli. "
     "Sweet almond, glycerin and vitamin E give the formula a moisturising touch, and it dries quickly without staining – a lighter, more generous way to enjoy the scent than an eau de toilette.",
     [notes(*LAV),
      keys("<strong>Sweet almond:</strong> a caring plant extract",
           "<strong>Glycerin:</strong> helps skin feel soft and moisturised",
           "<strong>Vitamin E</strong>"),
      how("Spritz over the body after a bath or shower, or whenever you want a refresh.",
          "Flammable (contains alcohol): keep away from heat and flames. For external use only; avoid the eyes.")],
     [("Brand", YL), ("Product Name", "English Lavender Fragrance Mist"), ("Product Type", "Moisturising fragrance body mist"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Floral"),
      ("Best For", "After-shower freshness and relaxing evenings; all year round")],
     [("Scent plus care", "moisturising ingredients in a quick-drying, non-staining mist."),
      ("Generous 200ml", "plenty to spritz freely, morning and night."),
      ("Thoughtful formula", "vegan and cruelty-free, in a bottle made with 50% recycled plastic (Yardley)."),
      ("A calming ritual", "a light lavender veil that helps you slow down at the end of the day.")],
     [("How is the fragrance mist different from the body spray?", "The mist is a larger 200ml bottle with moisturising ingredients such as sweet almond and vitamin E; the 75ml body spray is a handbag-sized deodorising aerosol."),
      ("Will it stain my clothes?", "It is described as quick-drying and non-staining. As with any fragrance, test it on a hidden area of delicate fabrics first."),
      ("How long does a body mist last?", "A mist is lighter than an eau de toilette, so it gives a softer scent that is made to be reapplied through the day.")],
     "done",
     "EAN 5060322953915 matched Superdrug UK ('Body Mist for Women 200ml'); Yardley site 'English Lavender Mist 200ml', Fragrance Direct 'Fragrance Mist 200ml'. Long-lasting, quick-drying, non-staining: Yardley + Fragrance Direct. Moisturising: Yardley + Superdrug. Sweet almond, glycerin, vitamin E: Yardley + Superdrug/FD. Pyramid stated by Yardley (same English Lavender scent as the spray/stick – also confirmed by Boots for the range). Vegan/cruelty-free/50% recycled: Yardley only. Flammable/external use: Superdrug. Pump vs aerosol not stated – not described. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 7 Yardley English Lavender Soap 3 x 100g
add(cat_name="Bath & Body", bc="5017101031654", title="Yardley English Lavender Soap 3 x 100g", vendor=YL,
    type="Bath & Body", gender="Women", cat=TAXON["bar-soap"], price="17.99", cmp=None, qty=5,
    form="Soap", size="100", unit="g", gpc=GPC["body-wash"],
    tags=[YL, "Women", "Bath & Body", "Soap", "Bar Soap", "English Lavender", "Multipack"],
    seo=("Yardley English Lavender Soap 3 x 100g – Women's Luxury Bar Soap",
         "Shop Yardley English Lavender Soap 3 x 100g: finely milled bars with shea butter and lavender extract for a rich, soft lather. Free UK delivery over £40."),
    mf={"age-group": ["Adults"], "fragrance": ["Lavender", "Floral"]},
    status="needs-review",
    desc=std_body(
        "Three finely milled lavender soaps with shea butter – a rich, soft lather and a calming English Lavender scent.",
        "Yardley English Lavender Soap 3 x 100g is a pack of three individually wrapped luxury bar soaps scented with Yardley's classic English Lavender. "
        "Each vegetable-based bar is finely milled for a rich, creamy lather, with shea butter and lavender extract to leave skin feeling soft and cared for. "
        "The fragrance opens with bergamot and clary sage, softens into lavender, geranium and chamomile and settles on warm wood and vanilla, "
        f"so the bathroom keeps a gentle lavender scent long after you have washed. {HERITAGE}.",
        [notes(*LAV),
         keys("<strong>Shea butter:</strong> helps leave skin feeling soft",
              "<strong>Lavender flower extract</strong>",
              "<strong>Glycerin</strong>",
              "Vegetable-based soap; 97% naturally derived ingredients"),
         how("Wet the bar and work it into a lather between your hands.",
             "Apply to the skin and rinse well.",
             "Let the bar dry between uses on a draining soap dish. For external use only; avoid the eyes.")],
        [("Brand", YL), ("Product Name", "English Lavender Soap"), ("Product Type", "Luxury bar soap, pack of 3"),
         ("Weight", "3 x 100g (300g)"), ("Gender", "Women"), ("Skin Type", "All skin types"),
         ("Best For", "Everyday hand and body washing; guest bathrooms")],
        [("Rich, soft lather", "finely milled bars that lather beautifully and feel gentle on skin."),
         ("Three in one pack", "keep one in use and two in the cupboard – or by the guest basin."),
         ("Scents the room too", "a wrapped bar tucked into a drawer gives a light lavender fragrance."),
         ("Classic, giftable", "a timeless Yardley present for anyone who loves lavender.")],
        [("Is the soap suitable for all skin types?", "Yes – it is described as suitable for all skin types, and shea butter helps keep skin feeling soft after washing."),
         ("Are the bars individually wrapped?", "Yes – the three 100g bars are separately wrapped, so the spare bars stay fresh until you need them."),
         ("Can I use it on my face?", "It is made as a hand and body soap. If your facial skin is sensitive, a dedicated facial cleanser is a better choice.")]),
    note="NEEDS REVIEW: supplier EAN 5017101031654 not found anywhere online – Superdrug + OnBuy show the current 3x100g pack as EAN 5060322952284 (older barcode? check the pack before activating). "
         "3 x 100g confirmed Yardley site + Boots + Superdrug + OnBuy; individually wrapped mcgrocer. Finely milled, vegetable-based, shea + lavender extract, rich lather, 97% natural: Yardley + Boots. INCI Boots + Superdrug agree. All skin types: Superdrug + OnBuy. Pyramid Yardley + Boots. How-to Superdrug only. Women = supplier + Superdrug." + AW)

# ---------------------------------------------------------------- 8 Yardley English Rose Body Spray
item("5060322952192", "Yardley English Rose Body Spray 75ml", YL, "Women", "12.99", 5, "Body Spray", "75", "ml",
     *MIST(["Floral"], ["Rose", "Floral"]),
     [YL, "Women", "Bath & Body", "Body Spray", "English Rose", "Floral", "Vegan"],
     ("Yardley English Rose Body Spray 75ml – Women's Floral Body Spray",
      "Shop Yardley English Rose Body Spray 75ml for women: a vegan body spray of sparkling rose, magnolia and cassis over warm woods. Free UK delivery over £40."),
     "A bright English rose with a sparkle of citrus and tea – romantic, fresh and easy to wear every day.",
     "Yardley English Rose Body Spray 75ml is a women's body spray with the same fragrance as the English Rose eau de toilette, blended with natural extracts. "
     "Sparkling citrus and fresh rose, lifted by a delicate tea accord, give it a bright, dewy opening. "
     "The heart blooms with rose bud, magnolia, violet and a fruity touch of cassis, before warm woods, patchouli and musk add depth – a modern, light-hearted take on the classic English garden rose.",
     [notes(*ROSE),
      ("Key Features", ul(["Same fragrance as English Rose Eau de Toilette, with natural extracts",
                           "Contains rose (Rosa centifolia) extract", "95% naturally derived; vegan and cruelty-free (Yardley)",
                           "Handbag-sized 75ml aerosol"])),
      how("Shake the can well.", "Spray at least 15cm away from the body, over skin or clothing.",
          "Extremely flammable aerosol: pressurised container, may burst if heated – keep away from heat, sparks and flames and do not expose to temperatures above 50°C. Keep out of reach of children.")],
     [("Brand", YL), ("Product Name", "English Rose Body Spray"), ("Product Type", "Body spray (aerosol)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Everyday wear, spring and summer days")],
     [("Fresh, not old-fashioned", "citrus and tea keep this rose bright and modern."),
      ("All-over fragrance", "a light, refreshing spray for skin and clothing."),
      ("Small enough to carry", "a 75ml can for quick refreshes on the go."),
      ("A pretty little present", "perfect as a stocking filler or a gift for rose lovers.")],
     [("What does English Rose smell like?", "Like a freshly picked garden rose with a sparkle of citrus and a hint of tea, softened by magnolia and blackcurrant and finished with warm woods."),
      ("Is it the same as English Rose Eau de Toilette?", "It has the same English Rose fragrance as the eau de toilette, made lighter for all-over use."),
      ("Is this rose scent very sweet?", "Not really – the citrus and tea notes keep it fresh and airy, while woods and musk give it a soft, grown-up finish.")],
     "done",
     "EAN 5060322952192 matched Superdrug UK (marketplace, 'no longer available'); Yardley site, Tesco, Sainsbury's same item. Pyramid: Yardley + Superdrug agree in full. Same scent as EDT, 95% natural, vegan, cruelty-free: Yardley. Rosa centifolia extract: Superdrug + Sainsbury's INCI. Aerosol warnings: Sainsbury's (+ Superdrug 'Flammable'). How-to Sainsbury's + Superdrug. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 9 Yardley English Rose Body Wash
item("5060322954769", "Yardley English Rose Body Wash 250ml", YL, "Women", "14.49", 5, "Body Wash", "250", "ml",
     *GEL, [YL, "Women", "Bath & Body", "Body Wash", "Shower Gel", "English Rose", "Vegan"],
     ("Yardley English Rose Body Wash 250ml – Women's Moisturising Wash",
      "Shop Yardley English Rose Body Wash 250ml: a creamy, moisturising wash with rose water, shea butter and monoi oil, scented with English Rose."),
     "A creamy rose body wash with shea butter and rose water – it cleanses without stripping and leaves a light rose scent.",
     "Yardley English Rose Body Wash 250ml is a women's luxury body wash that turns a daily shower into something a little more indulgent. "
     "Its creamy, moisturising formula is made with rose water, shea butter, evening primrose oil, monoi oil and vitamin E, cleansing gently while helping the skin keep its natural moisture. "
     "The fragrance is a light English Rose with rose bud, magnolia and cassis, so skin is left soft, clean and delicately scented.",
     [keys("<strong>Rose water</strong>",
           "<strong>Shea butter:</strong> creamy, moisturising care",
           "<strong>Evening primrose oil and monoi oil:</strong> nourishing plant oils",
           "<strong>Vitamin E</strong>"),
      ("Scent", ul(["Light rose with rose bud, magnolia and cassis"])),
      how("Lather onto wet skin with your hands, a sponge or a washcloth.",
          "Rinse well and pat dry.",
          "For external use only; avoid contact with the eyes.")],
     [("Brand", YL), ("Product Name", "English Rose Body Wash"), ("Product Type", "Luxury body wash"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Best For", "Everyday showering; spring and summer")],
     [("Gentle on skin", "cleanses without stripping the skin's natural oils."),
      ("Creamy and caring", "shea butter and plant oils give it a soft, moisturising feel."),
      ("Better bottle", "vegan, cruelty-free and made with 50% recycled plastic (Yardley)."),
      ("Pairs with the range", "layer with the English Rose body spray or mist for a fuller scent.")],
     [("Is it suitable for dry or sensitive skin?", "It is described as gentle and moisturising for all skin types. If your skin is very sensitive, try it on a small area first, as it is fragranced."),
      ("Can I use it in the bath?", "It is made as a shower and body wash; you can lather it on a sponge in the bath, but it is not sold as a bubble bath."),
      ("Is the scent strong?", "No – it is a light rose that leaves skin delicately scented rather than heavily perfumed.")],
     "done",
     "EAN 5060322954769 matched Superdrug UK ('Body Wash Floral Shower Gel for Women 250ml'); Yardley site same item. Creamy, moisturising, maintains natural moisture: Yardley; gentle, cleanses without stripping, all skin types: Superdrug. Key ingredients rose water, shea, evening primrose, monoi, vitamin E: Yardley + Superdrug. Scent rose bud/magnolia/cassis: Yardley + Superdrug (no tiers). Vegan, cruelty-free, 50% recycled bottle: Yardley. How-to Superdrug only (standard). Full INCI not found. Women = supplier + Superdrug.")

# ---------------------------------------------------------------- 10 Yardley English Rose Fragrance Mist
item("5060322953908", "Yardley English Rose Fragrance Mist 200ml", YL, "Women", "15.49", 2, "Body Mist", "200", "ml",
     *MIST(["Floral"], ["Rose", "Floral"]),
     [YL, "Women", "Bath & Body", "Body Mist", "English Rose", "Moisturising", "Vegan"],
     ("Yardley English Rose Fragrance Mist 200ml – Women's Floral Body Mist",
      "Shop Yardley English Rose Fragrance Mist 200ml for women: a moisturising, quick-drying mist of rose, magnolia and cassis with sweet almond and vitamin E."),
     "A generous rose body mist – sparkling, softly fruity and moisturising, with a quick-drying, non-staining finish.",
     "Yardley English Rose Fragrance Mist 200ml is a women's moisturising body mist carrying Yardley's English Rose fragrance. "
     "Citrus, fresh rose and a delicate tea accord give it a sparkling start, then rose bud, magnolia, violet and cassis bloom at the heart. "
     "Warm woods, patchouli and soft musk settle it on the skin, while sweet almond, glycerin and vitamin E add a touch of care – a light, long-lasting rose you can spritz freely through the day.",
     [notes(*ROSE),
      keys("<strong>Sweet almond:</strong> a caring plant extract",
           "<strong>Glycerin:</strong> helps skin feel moisturised",
           "<strong>Vitamin E</strong>"),
      how("Spritz over the body after a bath or shower, or whenever you want a refresh.",
          "Contains alcohol: keep away from heat and flames. For external use only; avoid the eyes.")],
     [("Brand", YL), ("Product Name", "English Rose Fragrance Mist"), ("Product Type", "Moisturising fragrance body mist"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral"),
      ("Best For", "Daytime, spring and summer; after-shower refreshes")],
     [("Rose with a sparkle", "citrus and tea keep the rose fresh and uplifting."),
      ("Quick-drying, non-staining", "spritz and get on with your day."),
      ("Kinder choices", "vegan, cruelty-free and 97% naturally derived, in a 50% recycled-plastic bottle (Yardley)."),
      ("Big enough to share", "a 200ml bottle that makes a generous gift.")],
     [("What does the English Rose mist smell like?", "A fresh-cut rose with a sparkle of citrus and tea, a fruity blackcurrant touch and a soft, woody-musky finish."),
      ("Can I wear it with the English Rose body wash?", "Yes – washing with the English Rose body wash first and finishing with the mist builds the same scent in layers so it lasts longer."),
      ("Is a fragrance mist suitable for everyday wear?", "Yes – it is lighter than an eau de toilette, which makes it ideal for daytime and for reapplying whenever you like.")],
     "done",
     "EAN 5060322953908 matched Superdrug UK; Yardley site 'English Rose Mist 200ml' + Fragrance Direct 'Fragrance Mist 200ml'. Pyramid Yardley + Fragrance Direct agree. Long-lasting, quick-drying, non-staining, moisturising: Yardley + Superdrug. Sweet almond + glycerin: Superdrug INCI + Yardley; vitamin E Yardley only. 97% natural, vegan, cruelty-free, 50% recycled: Yardley. Alcohol denat. first in INCI (Superdrug) – generic flame caution added; no published warning text. Pump vs aerosol not stated. Women = supplier + Superdrug.")

write_outputs()
