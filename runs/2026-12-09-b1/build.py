import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))

SPRAY_HOW = ("How to Use", ul(["Shake well and hold the can about 15cm from clean, dry skin; spray underarms and body lightly.",
                               "Use after showering or whenever you want a refresh during the day.",
                               "Avoid the eyes and broken or irritated skin. Use in a well-ventilated area and keep away from flames and heat."]))
DEO = ("deodorant", GPC["personal-care"], {})
AP = ("antiperspirant", GPC["personal-care"], {})
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
V200 = "200ml / 6.8 fl oz"
LC_NOTE = "Louis Cardin 200ml perfumed deodorant body spray (aerosol); deodorant, no antiperspirant claim. "

# 1 Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml
item("8005610472515", "Lacoste Eau de Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml", "Lacoste", "Women", "19.49", 5,
     "Body Lotion", "150", "ml", *LOTION,
     ["Lacoste", "Women", "Bath & Body", "Body Lotion", "L.12.12 Pour Elle Sparkling", "Fruity Floral", "Scented Body Lotion"],
     ("Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml – Women's",
      "Shop Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml. A fruity floral scented lotion with red apple, candyfloss and musk. Free UK delivery over £40."),
     "A playful, sweet-fruity body lotion – crisp red apple, sugary candyfloss and a soft musky finish.",
     "Lacoste Eau de Lacoste L.12.12 Pour Elle Sparkling Body Lotion 150ml is a women's scented body lotion in the fragrance of L.12.12 Pour Elle Sparkling, the bubbly fruity floral Lacoste introduced in 2015. "
     "The scent opens with juicy red apple and blackberry alongside a sweet French macaron accord, "
     "then softens into a heart of candyfloss and fresh lily of the valley, before drying down to a gentle base of patchouli and musk. "
     "Smoothed over the skin after a shower, it hydrates and softens while leaving a light trace of that cheerful, light-hearted scent.",
     [notes(("Top", "Red Apple, Blackberry"), ("Heart", "Candyfloss, Lily of the Valley"), ("Base", "Patchouli, Musk")),
      ("How to Use", ul(["Massage onto clean, dry skin until absorbed, paying attention to drier areas.",
                         "Reapply whenever skin feels dry.",
                         "Wear on its own or before the matching Eau de Toilette."]))],
     [("Brand", "Lacoste"), ("Product Name", "Eau de Lacoste L.12.12 Pour Elle Sparkling Body Lotion"), ("Product Type", "Scented body lotion"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Sweet"),
      ("Best For", "Everyday wear, especially spring and summer")],
     [("Sweet and sparkling", "a fun, youthful scent that feels light rather than heavy – easy to wear every day."),
      ("Soft, comfortable skin", "a body lotion first, it leaves skin smooth and lightly scented after your shower."),
      ("Layer for longer wear", "use it under the L.12.12 Pour Elle Sparkling Eau de Toilette to build the scent."),
      ("Gift-friendly", "an affordable treat for anyone who loves the Lacoste L.12.12 polo-bottle fragrances.")],
     [("What does L.12.12 Pour Elle Sparkling smell like?", "Bright and playful: crunchy red apple and berries first, then a sugary candyfloss and lily of the valley heart, finishing on soft musk."),
      ("Is the scent strong on a body lotion?", "No – a lotion carries the fragrance more softly than the Eau de Toilette, so it suits daytime and the office."),
      ("Can I layer it with the perfume?", "Yes. Applying the lotion first gives the Eau de Toilette something to cling to and helps the scent feel fuller.")],
     "needs-review",
     "needs-review: EAN 8005610472515 not found online; 150ml stand-alone lotion listed only by Cosmetify (Lacoste shows it as 50ml in a gift set) – check the bottle. Notes: Lacoste official + Escentual agree on top red apple/blackberry, heart candyfloss/lily of the valley, base patchouli/musk (macaron accord placed differently, so mentioned in text only). 2015 launch: NST Perfume + ScentAdvice. Hydrating claim general only. Women.")

# 2 Lacoste L'Homme Deodorant Spray 150ml
item("8005610521572", "Lacoste L'Homme Deodorant Spray 150ml", "Lacoste", "Men", "20.49", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     ["Lacoste", "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "L'Homme Lacoste", "Woody Spicy"],
     ("Lacoste L'Homme Deodorant Spray 150ml – Men's Woody Spicy",
      "Shop Lacoste L'Homme Deodorant Spray 150ml for men. Woody spicy freshness with mandarin, quince, black pepper and cedar. Free UK delivery over £40."),
     "Elegant and quietly spicy – sparkling mandarin and quince, a warm twist of black pepper and ginger, and a smooth cedar base.",
     "Lacoste L'Homme Deodorant Spray 150ml is a men's deodorant spray in the scent of L'Homme Lacoste, the woody spicy fragrance Lacoste launched in 2017. "
     "It opens bright and juicy with mandarin, sweet orange, quince and a tart touch of rhubarb, "
     "then grows warmer through a heart of black pepper, ginger, jasmine and almond. "
     "The dry-down is smooth and grown-up, with cedarwood, dry amber, musk, vanilla and Akigalawood giving it a polished woody finish. "
     "A quick spray keeps you feeling fresh and leaves a light veil of the fragrance on the skin.",
     [notes(("Top", "Mandarin, Sweet Orange, Quince, Rhubarb"), ("Heart", "Black Pepper, Ginger, Jasmine, Almond"),
            ("Base", "Cedarwood, Dry Amber, Musk, Vanilla, Akigalawood")), SPRAY_HOW],
     [("Brand", "Lacoste"), ("Product Name", "L'Homme Lacoste Deodorant Spray"), ("Product Type", "Deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Spicy · Fruity"),
      ("Best For", "Work and everyday wear; all year round")],
     [("Smart, easy signature", "a refined woody spicy scent that works as well in the office as at the weekend."),
      ("Fresh in seconds", "a fast spray for underarms and body after the gym or before heading out."),
      ("Builds your fragrance", "pairs naturally with the L'Homme Lacoste Eau de Toilette for a consistent scent all day."),
      ("Thoughtful small gift", "an affordable way to give the L'Homme Lacoste scent.")],
     [("What does L'Homme Lacoste smell like?", "Fresh and juicy at first with mandarin and quince, then gently spicy with pepper and ginger, settling into warm cedar and amber."),
      ("Is it an antiperspirant?", "No. It is a deodorant spray: it keeps odour at bay and leaves a light scent, but it contains no aluminium salts."),
      ("Is it suitable for the office?", "Yes – the scent is polished rather than loud, so it is an easy choice for work days.")],
     "done",
     "EAN 8005610521572 matched on eBay UK ('Lacoste L'Homme 150ml Men's Deodorant Spray'); product on Fragrance Direct + Cosmetify + Lookfantastic (150ml). L'Homme Lacoste 2017 (Mighty Ape + NST Perfume). Notes: Fragrance Direct + Mighty Ape + NST agree (musk FD + NST). Deodorant, not antiperspirant (INCI: Alcohol Denat., no aluminium – Cosmetify); no 24h claim. Woody spicy (FD + Cosmetify). Men.")

# 3 Lancome Bocage Deodorant Roll-On 50ml (antiperspirant)
item("3605530931663", "Lancôme Bocage Deodorant Roll-On 50ml", "Lancôme", "Women", "27.49", 5,
     "Deodorant Roll On", "50", "ml", *AP,
     ["Lancôme", "Women", "Bath & Body", "Antiperspirant", "Roll-On", "Bocage", "Alcohol-Free", "Sensitive Skin"],
     ("Lancôme Bocage Deodorant Roll-On 50ml – Women's Alcohol-Free",
      "Shop Lancôme Bocage Deodorant Roll-On 50ml. A gentle, alcohol-free antiperspirant roll-on for all skin types, even after shaving. Free UK delivery."),
     "A soft, creamy roll-on with a delicate scent – gentle enough for sensitive skin and freshly shaved underarms.",
     "Lancôme Bocage Deodorant Roll-On 50ml is a women's roll-on from Lancôme's long-loved Bocage range, known in French as the Déodorant Bille Caresse Douceur. "
     "Its smooth, creamy texture glides on easily and gives an immediate feeling of freshness, while aluminium chlorohydrate helps to control perspiration with long-lasting protection. "
     "The formula is alcohol-free and suitable for all skin types, including sensitive skin, and can be used after shaving or hair removal. "
     "A light, delicate fragrance leaves underarms feeling clean and cared for rather than heavily perfumed.",
     [("Good to Know", ul(["<strong>Antiperspirant:</strong> contains aluminium chlorohydrate to help reduce sweating.",
                           "<strong>Alcohol-free:</strong> no alcohol denat. in the formula, for a gentler feel on the skin.",
                           "<strong>Skin type:</strong> suitable for all skin types, including sensitive skin.",
                           "<strong>Scent:</strong> a light, delicate fragrance."])),
      ("How to Use", ul(["Apply to clean, dry underarms each morning, for example after showering.",
                         "Allow a moment to dry before dressing.",
                         "Can be used after shaving or hair removal; avoid broken skin."]))],
     [("Brand", "Lancôme"), ("Product Name", "Bocage Deodorant Roll-On"), ("Product Type", "Antiperspirant roll-on, alcohol-free"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including sensitive"),
      ("Best For", "Everyday use, all year round")],
     [("Kind to sensitive skin", "alcohol-free and gentle enough to use straight after shaving."),
      ("Fresh, comfortable feel", "a creamy roll-on that gives instant freshness without a heavy perfume."),
      ("Everyday protection", "an antiperspirant formula to help you feel confident through the day."),
      ("A Lancôme classic", "Bocage is a long-standing favourite for anyone who prefers a soft, discreet roll-on.")],
     [("Is Lancôme Bocage an antiperspirant or a deodorant?", "It works as both: it contains aluminium chlorohydrate, which helps reduce perspiration, and keeps underarms smelling fresh."),
      ("Can I use it after shaving?", "Yes. The alcohol-free formula is suitable for use after shaving or hair removal; just avoid applying it to broken skin."),
      ("Is it strongly scented?", "No – Bocage has a light, delicate fragrance, so it sits comfortably under your usual perfume.")],
     "done",
     "EAN 3605530931663 matched on Boozt ('Bocage Deodorant - Roll-on 50 ml'); also Notino UK, Cosma ('Bocage Gentle Deodorant Roll On 50 ml'), Tesco Marketplace. Antiperspirant: aluminium chlorohydrate (Boozt, Tesco INCI, Notino, Cosma). Alcohol-free (Notino, Cosma, Tesco). All skin types incl. sensitive + after shaving (Notino, Boozt). 48h claim Cosma only – not used. No notes pyramid published. Title keeps 'Deodorant' as on pack. Women.")

# 4 Louis Cardin Aly Perfumed Deodorant Body Spray 200ml
item("6283567789104", "Louis Cardin Aly Perfumed Deodorant Body Spray 200ml", "Louis Cardin", "Women", "13.99", 5,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Women", "Bath & Body", "Deodorant", "Body Spray", "Aly", "Perfumed Deodorant"],
     ("Louis Cardin Aly Perfumed Deodorant Body Spray 200ml – Women's",
      "Shop Louis Cardin Aly Perfumed Deodorant Body Spray 200ml, a feminine perfumed body spray from the Dubai fragrance house. Free UK delivery over £40."),
     "A feminine perfumed body spray from Louis Cardin – an easy, affordable way to feel fresh and lightly scented.",
     "Louis Cardin Aly Perfumed Deodorant Body Spray 200ml is a women's perfumed deodorant from the Dubai-based fragrance house Louis Cardin, sold as Aly Femme. "
     "Designed as an all-over body spray, it freshens underarms and body in one quick mist and leaves a soft veil of fragrance on the skin. "
     "The generous 200ml can makes it a practical everyday staple for the bathroom shelf, gym bag or a quick top-up before going out.",
     [SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Aly Femme Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Best For", "Everyday freshness, all year round")],
     [("Two jobs in one", "a deodorant and a light body fragrance in a single spray."),
      ("Big 200ml can", "plenty of sprays for daily use at a friendly price."),
      ("Quick top-ups", "ideal after the gym or before an evening out.")],
     [("What is Louis Cardin Aly?", "Aly (Aly Femme) is a women's perfumed deodorant body spray from Louis Cardin, a perfume house based in Dubai."),
      ("Where can I spray it?", "On underarms and over the body, from about 15cm away, onto clean, dry skin."),
      ("Is it an antiperspirant?", "No. It is a perfumed deodorant that freshens and scents the skin; it is not sold as an antiperspirant.")],
     "needs-review",
     "needs-review: EAN 6283567789104 not matched online; product found as 'Louis Cardin Aly Femme Perfumed Deodorant Body Spray 200ml' (Cosmetify; Qogita title). No notes/scent family confirmed by 2 sources (Cosmetify only: floral, fresh, sweet, musk) – listing kept general, no notes list. " + LC_NOTE + "Women.")

# 5 Louis Cardin Bleu Marine Homme Perfumed Deodorant Body Spray 200ml
item("6299800204686", "Louis Cardin Bleu Marine Homme Perfumed Deodorant Body Spray 200ml", "Louis Cardin", "Men", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Men", "Bath & Body", "Deodorant", "Body Spray", "Bleu Marine", "Fresh Citrus"],
     ("Louis Cardin Bleu Marine Homme Deodorant Body Spray 200ml – Men's",
      "Shop Louis Cardin Bleu Marine Homme Perfumed Deodorant Body Spray 200ml. A fresh men's spray with lemon, bergamot, cedarwood and amber. Free UK delivery."),
     "Fresh and clean with a sunny citrus lift – lemon and bergamot over a warm base of cedarwood, amber and musk.",
     "Louis Cardin Bleu Marine Homme Perfumed Deodorant Body Spray 200ml is a men's perfumed deodorant from the Bleu Marine line by Dubai fragrance house Louis Cardin. "
     "It opens with a bright, zesty burst of lemon and bergamot that feels instantly refreshing, "
     "then settles onto a smooth, warm base of cedarwood, amber and musk that keeps the finish clean and masculine. "
     "Sprayed over the body after a shower, it freshens up quickly and leaves a light, easy-going scent.",
     [notes(("Top", "Lemon, Bergamot"), ("Base", "Cedarwood, Amber, Musk")), SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Bleu Marine Homme Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Citrus · Woody · Fresh"),
      ("Best For", "Daytime and sport; spring and summer")],
     [("Clean citrus energy", "a zesty, wake-up freshness that suits mornings and warm days."),
      ("Full-body freshness", "a large 200ml can for underarms, chest and back."),
      ("Gym-bag essential", "a quick, affordable refresh after training or a long day."),
      ("Pairs with the perfume", "a natural companion to Louis Cardin's Bleu Marine fragrance.")],
     [("What does Bleu Marine Homme smell like?", "Fresh and citrusy first, with lemon and bergamot, then a smooth woody finish of cedarwood, amber and musk."),
      ("Is it good for summer?", "Yes – its bright citrus opening makes it especially refreshing on warm days and after exercise."),
      ("Is it the same scent as the Bleu Marine Eau de Parfum?", "It belongs to the same Bleu Marine line and shares its citrus and woody character, but the body spray is a lighter, everyday format.")],
     "needs-review",
     "needs-review: EAN 6299800204686 not matched online; product listed by TJ Hughes + Cosmetify (same name, 200ml). Notes: TJ Hughes deodorant page vs Bleu Marine EDP (TJ Hughes + Rackhams) agree only on top lemon/bergamot and base cedarwood/amber/musk – only these tiers shown; heart not confirmed. 'Long-lasting' on 2 sources but not used. " + LC_NOTE + "Men.")

# 6 Louis Cardin Compassion 2 Perfumed Deodorant Body Spray 200ml
item("6299800204693", "Louis Cardin Compassion 2 Perfumed Deodorant Body Spray 200ml", "Louis Cardin", "Women", "13.99", 3,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Women", "Bath & Body", "Deodorant", "Body Spray", "Compassion 2", "Fruity"],
     ("Louis Cardin Compassion 2 Deodorant Body Spray 200ml – Women's Fruity",
      "Shop Louis Cardin Compassion 2 Perfumed Deodorant Body Spray 200ml for women. A light, fruity body spray from the Compassion line. Free UK delivery."),
     "Light, fruity and feminine – a cheerful everyday body spray from Louis Cardin's Compassion 2 line.",
     "Louis Cardin Compassion 2 Perfumed Deodorant Body Spray 200ml is a women's perfumed deodorant from Louis Cardin, sold as Compassion2 Femme. "
     "It belongs to the Compassion 2 family, whose fragrance is described as fruity and suited to spring and summer, "
     "and it is designed to deodorise gently while leaving a soft, pleasant scent rather than an overpowering one. "
     "One quick mist over the body after a shower is all you need for a fresh start to the day.",
     [SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Compassion 2 (Compassion2 Femme) Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Fruity"),
      ("Best For", "Daytime wear; spring and summer")],
     [("Bright and easy-going", "a fruity character that feels fresh rather than heavy."),
      ("Everyday staple", "a 200ml can that lasts for weeks of daily use."),
      ("Budget-friendly scent", "a simple way to enjoy a Louis Cardin fragrance every day.")],
     [("What is Compassion 2?", "Compassion 2 is a women's line from Louis Cardin with a fruity character; this is its perfumed deodorant body spray, sold as Compassion2 Femme."),
      ("Is it different from Louis Cardin Compassion?", "Yes. Compassion and Compassion 2 are separate lines with their own scents; this can is Compassion 2."),
      ("When is it best to wear?", "It is at its best in the daytime and in warmer weather, when a light, fruity scent feels most refreshing.")],
     "needs-review",
     "needs-review: EAN 6299800204693 matched on Superdrug ('Louis Cardin Compassion2 Femme 200ml Perfumed Deodorant Body Spray', women's). Deodorant pages give no notes; Compassion 2 Irresistible EDP notes (TJ Hughes + Rackhams: patchouli/florals, fruity, amber; fruity, spring/summer) – link to this can not stated by any source, so no notes list, family 'fruity' only. " + LC_NOTE + "Women.")

# 7 Louis Cardin Compassion Deodorant Spray 200ml
item("6299800200787", "Louis Cardin Compassion Deodorant Spray 200ml", "Louis Cardin", "Women", "13.99", 5,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Women", "Bath & Body", "Deodorant", "Body Spray", "Compassion", "Floral Woody Musk"],
     ("Louis Cardin Compassion Deodorant Spray 200ml – Women's Floral Musk",
      "Shop Louis Cardin Compassion Deodorant Spray 200ml for women. Passion fruit, orchid, lotus and vanilla musk in a 200ml body spray. Free UK delivery."),
     "Juicy and romantic – passion fruit and raspberry over orchid and lotus, wrapped in vanilla musk.",
     "Louis Cardin Compassion Deodorant Spray 200ml is a women's deodorant body spray in the scent of Compassion, the floral woody musk fragrance Louis Cardin introduced in 2011. "
     "It opens with a juicy burst of passion fruit, raspberry and pomegranate brightened by green notes, "
     "then blooms into a soft floral heart of orchid, lotus and magnolia. "
     "The dry-down is warm and comforting, with musk, amber, patchouli and vanilla giving the scent its cosy, sensual finish.",
     [notes(("Top", "Passion Fruit, Raspberry, Pomegranate, Green Notes"), ("Heart", "Orchid, Lotus, Magnolia"),
            ("Base", "Musk, Amber, Patchouli, Vanilla")), SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Compassion Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Floral · Woody · Musk"),
      ("Best For", "Day or night; spring, autumn and winter")],
     [("Fruity-floral charm", "a sweet, juicy opening that softens into pretty flowers and warm musk."),
      ("Day-to-night versatility", "light enough for daytime, warm enough for an evening out."),
      ("Generous and affordable", "a 200ml can for everyday freshness without the perfume price."),
      ("Easy gift", "a simple stocking filler for anyone who likes sweet floral scents.")],
     [("What does Louis Cardin Compassion smell like?", "Sweet and fruity at first with passion fruit and raspberry, then floral with orchid and lotus, finishing on warm vanilla and musk."),
      ("Is it a day or evening scent?", "Both – it is described as suitable for day and night, and its musky base makes it especially cosy in cooler months."),
      ("Is it the same as Compassion 2?", "No. Compassion and Compassion 2 are separate Louis Cardin lines; this is the original Compassion.")],
     "done",
     "EAN 6299800200787 matched on Superdrug ('Louis Cardin Compassion Deodorant Spray 200ml', women) + The Virtual Mall (GTIN 06299800200787). Notes all 3 tiers agree: TJ Hughes, Rackhams, The Virtual Mall. Floral woody musk, 2011, day/night, spring/autumn/winter (Superdrug, TVM, TJ Hughes). " + LC_NOTE + "Women.")

# 8 Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml
item("6283567789500", "Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml", "Louis Cardin", "Women", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Women", "Bath & Body", "Deodorant", "Body Spray", "Credible Noir", "Perfumed Deodorant"],
     ("Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml",
      "Shop Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml. A perfumed body spray from the Credible Noir line by Louis Cardin. Free UK delivery."),
     "A perfumed body spray from Louis Cardin's Credible Noir line – fresh, practical and lightly scented.",
     "Louis Cardin Credible Noir Perfumed Deodorant Body Spray 200ml is a perfumed deodorant from the Credible Noir line by Dubai fragrance house Louis Cardin. "
     "It works as an all-over body spray, freshening underarms and body in one quick mist and leaving a soft trace of fragrance on the skin. "
     "The 200ml can is a practical size for daily use at home, in the gym bag or before an evening out.",
     [SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Credible Noir Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Best For", "Everyday freshness, all year round")],
     [("Deodorant and fragrance in one", "freshens up and scents the skin in a single step."),
      ("Practical 200ml can", "plenty of sprays for everyday use."),
      ("Easy top-ups", "handy after the gym or before going out.")],
     [("What is Credible Noir?", "Credible Noir is a fragrance line from Louis Cardin; this is its 200ml perfumed deodorant body spray."),
      ("How do I use it?", "Shake the can and spray lightly over clean, dry underarms and body from about 15cm away."),
      ("Is it an antiperspirant?", "No. It is a perfumed deodorant body spray; it is not sold as an antiperspirant.")],
     "needs-review",
     "needs-review: GENDER – supplier says Women (kept per runbook), but Cosmetify sells the deodorant as for men and women and the Credible Noir EDP is a men's fragrance (Superdrug, Rackhams, Parfumo, ScentVerdict) – please check the can and change gender if it is the men's scent. EAN 6283567789500 not matched; product on Cosmetify ('Credible Noir Deodorant Spray 200ml') + Qogita title. EDP notes disagree between sources and link to this can unconfirmed – no notes list. " + LC_NOTE)

# 9 Louis Cardin Empower Deodorant Spray 200ml
item("9922200199937", "Louis Cardin Empower Deodorant Spray 200ml", "Louis Cardin", "Men", "13.99", 5,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Men", "Bath & Body", "Deodorant", "Body Spray", "Empower", "Citrus Aromatic"],
     ("Louis Cardin Empower Deodorant Spray 200ml – Men's Citrus Aromatic",
      "Shop Louis Cardin Empower Deodorant Spray 200ml for men. Bergamot, mint, cardamom and sandalwood in a fresh 200ml body spray. Free UK delivery over £40."),
     "Cool, green and confident – bergamot and mint over spicy cardamom and a smooth sandalwood-musk base.",
     "Louis Cardin Empower Deodorant Spray 200ml is a men's deodorant body spray in the scent of Empower, the citrus aromatic fragrance Louis Cardin introduced in 2011. "
     "It opens crisp and invigorating with bergamot, citrus and a cool hit of mint, "
     "then warms through a gently spicy heart of cardamom and geranium. "
     "The finish is smooth and masculine, with sandalwood and musk giving the freshness a soft woody depth.",
     [notes(("Top", "Bergamot, Citrus, Mint"), ("Heart", "Cardamom, Geranium"), ("Base", "Sandalwood, Musk")), SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Empower Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aromatic · Spicy"),
      ("Best For", "Daytime, work and sport; all year round")],
     [("Instant wake-up", "a minty, citrus freshness that feels great first thing in the morning."),
      ("Clean, masculine finish", "spicy cardamom and sandalwood keep it grown-up rather than sporty-sweet."),
      ("Great value", "a big 200ml can for daily use."),
      ("Gym-bag ready", "a quick full-body refresh after training.")],
     [("What does Louis Cardin Empower smell like?", "Fresh and cool at first with bergamot and mint, then lightly spicy with cardamom, drying down to smooth sandalwood and musk."),
      ("Is this the same as Empower Noir?", "No. This can is the original Empower scent; Empower Noir is a separate, later Louis Cardin fragrance."),
      ("Is it good for the gym?", "Yes – its crisp, minty freshness makes it a natural choice after exercise or a busy day.")],
     "done",
     "EAN 9922200199937 matched on Superdrug ('Louis Cardin Empower Deodorant Spray 200ml'); TJ Hughes same name. Plain Empower (2011 EDP, ScentVerdict), NOT Empower Noir (separate 2020 EDP, already on site). Notes: top bergamot/citrus/mint (Superdrug, TJ Hughes, ScentVerdict); heart cardamom/geranium (Superdrug + TJ Hughes); base musk/sandalwood (all 3). Citrus aromatic/spicy (Superdrug, TJ Hughes). " + LC_NOTE + "Men.")

# 10 Louis Cardin Farrier Deodorant Spray 200ml
item("6299800200848", "Louis Cardin Farrier Deodorant Spray 200ml", "Louis Cardin", "Men", "13.99", 3,
     "Body Spray", "200", "ml", *DEO,
     ["Louis Cardin", "Men", "Bath & Body", "Deodorant", "Body Spray", "Farrier", "Fresh Green"],
     ("Louis Cardin Farrier Deodorant Spray 200ml – Men's Fresh Citrus Green",
      "Shop Louis Cardin Farrier Deodorant Spray 200ml for men. Fresh citrus and green notes with lily of the valley and cedar in a sporty body spray."),
     "Sporty and fresh – zesty citrus and green notes, a clean floral heart and a dry cedar finish.",
     "Louis Cardin Farrier Deodorant Spray 200ml is a men's deodorant body spray with a fresh, sporty character, sold under the Farrier name. "
     "It starts with a lively splash of citrus and crisp green notes, "
     "then moves into a clean, airy heart of lily of the valley and rose that keeps it bright rather than sweet. "
     "Cedar gives the dry-down a light woody backbone, so the freshness feels polished and easy to wear day or night.",
     [notes(("Top", "Citrus, Green Notes"), ("Heart", "Lily of the Valley, Rose"), ("Base", "Cedar")), SPRAY_HOW],
     [("Brand", "Louis Cardin"), ("Product Name", "Farrier Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aromatic · Green"),
      ("Best For", "Sport and everyday wear; day or night")],
     [("Built for active days", "a crisp, sporty freshness that suits training and busy schedules."),
      ("Clean, not heavy", "green and floral notes keep it light and easy to wear."),
      ("Day or night", "works just as well after the gym as before an evening out."),
      ("Value size", "a 200ml can for plenty of everyday sprays.")],
     [("What does Louis Cardin Farrier smell like?", "Fresh and sporty: citrus and green notes first, a clean floral touch of lily of the valley, then a dry cedar finish."),
      ("Is it the Farrier Sports scent?", "Retailers describe this Farrier spray in the same terms as Louis Cardin's Farrier Sports fragrance – fresh, green and aimed at active men – while the can itself is labelled Farrier."),
      ("Can I wear it in the evening?", "Yes. It is described as suitable for day or night, and the cedar base gives it enough depth for after dark.")],
     "done",
     "EAN 6299800200848 matched on McGrocer (with Superdrug code mp-00163045); also TJ Hughes + Cosmetify 'Farrier Deodorant Spray 200ml'. TJ Hughes describes it as 'Farrier Sports' (shop's EDP is Farrier Sports) – titled Farrier as on the can. Notes agreed: citrus/green (TJ Hughes, McGrocer, Parfumo), lily of the valley (all 3), rose + cedar (TJ Hughes + Parfumo); TJ Hughes' longer list not used. Day or night (McGrocer + TJ Hughes). 'Long-lasting' not confirmed. " + LC_NOTE + "Men.")

write_outputs()
