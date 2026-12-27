import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def snotes(*tiers): return ("Scent Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
SPRAY_HOW = how("Shake well before use.", "Hold the can upright and spray into the centre of the room, about 30cm away from surfaces.",
                "Do not spray onto skin, fabrics, polished surfaces or near flames. Keep away from children and pets.")
LT, LJ, LC = "Lattafa", "Liu Jo", "Louis Cardin"

def room(bc, title, price, qty, pname, fam_tags, seo, hook, opening, blocks, profile, best, love, faqs, status, note):
    item("Bath & Body", bc, title, LT, "Unisex", price, qty, "Room Spray", "300", "ml", "air-freshener", GPC["home-fragrance"], {},
         [LT, "Unisex", "Bath & Body", "Room Spray", "Air Freshener", pname] + fam_tags, seo, hook, opening, blocks + [SPRAY_HOW],
         [("Brand", LT), ("Product Name", pname), ("Product Type", "Air freshener room spray"), ("Volume", "300ml / 10.1 fl oz"),
          ("Gender", "Unisex"), ("Scent Profile", profile), ("Best For", best)], love, faqs, status, note)

MIST_HOW = how("Spray onto clean, dry skin from about 15–20cm, focusing on the neck, wrists and décolletage.",
               "Top up during the day whenever you want a refresh.",
               "Avoid the eyes, face and irritated skin. Flammable until dry.")

def mist(vendor, bc, title, price, qty, size, pname, of, fr, ftags, seo, hook, opening, nblocks, family, best, love, faqs, status, note, volume):
    item("Bath & Body", bc, title, vendor, "Women", price, qty, "Body Mist", size, "ml", "body-mist", GPC["fragrance"],
         {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr},
         [vendor, "Women", "Bath & Body", "Body Mist", "Fragrance Mist", pname.replace(" Fragrance Mist", "").replace(" Body Mist", "")] + ftags, seo, hook, opening, nblocks + [MIST_HOW],
         [("Brand", vendor), ("Product Name", pname), ("Product Type", "Body fragrance mist"), ("Volume", volume),
          ("Gender", "Women"), ("Fragrance Family", family), ("Best For", best)], love, faqs, status, note)

ROLL_HOW = how("Apply to clean, dry underarms.", "Let it dry fully before dressing.",
               "Do not apply to broken or irritated skin. Avoid contact with the eyes.")

def roll(bc, title, gender, pname, ftags, seo, hook, opening, nblocks, family, love, faqs, status, note):
    item("Bath & Body", bc, title, LC, gender, "13.99", 1, "Deodorant Roll On", "50", "ml", "deodorant", GPC["personal-care"], {},
         [LC, gender, "Bath & Body", "Deodorant", "Roll-On", pname] + ftags, seo, hook, opening, nblocks + [ROLL_HOW],
         [("Brand", LC), ("Product Name", pname + " Deodorant Roll-On"), ("Product Type", "Roll-on deodorant"), ("Volume", "50ml / 1.7 fl oz"),
          ("Gender", gender), ("Fragrance Family", family), ("Best For", "Everyday freshness, the gym bag and travel, all year round")],
         love, faqs, status, note)

# ---------------------------------------------------------------- 1 Lattafa Maahir Air Freshener 300ml (Maahir vs Maahir Legacy confusion)
room("6291108735152", "Lattafa Maahir Air Freshener 300ml", "13.99", 1, "Maahir", ["Aromatic", "Woody", "Fresh"],
     ("Lattafa Maahir Air Freshener 300ml | Aromatic Woody Spray",
      "Shop Lattafa Maahir Air Freshener 300ml, an aromatic woody room spray with lime, mint, lavender, black pepper and vetiver. Free UK delivery over £40."),
     "A crisp, aromatic room spray – zesty lime and cool mint over black pepper, lavender and a clean woody base.",
     "Lattafa Maahir Air Freshener 300ml is a unisex home fragrance with a fresh, aromatic-woody character that suits almost any room. "
     "A few sprays release a bright burst of lime, grapefruit and pineapple cooled by spearmint and lavender. "
     "The heart turns herbal and gently spicy with rosemary, black pepper, juniper and geranium. "
     "It settles into a clean, modern finish of ambroxan, tonka bean, cashmeran, oakmoss and vetiver that keeps the air feeling fresh rather than heavy.",
     [snotes(("Top", "Lime, Spearmint, Grapefruit, Lavender, Pineapple"), ("Heart", "Rosemary, Black Pepper, Juniper, Geranium"),
             ("Base", "Ambroxan, Tonka Bean, Cashmeran, Oakmoss, Vetiver"))],
     "Aromatic · Woody · Fresh", "Living rooms, bedrooms and the home office, all year round",
     [("Fresh, not fussy", "zesty citrus and mint make rooms feel clean and lively."),
      ("Grown-up depth", "herbs, pepper and woods give it more character than a basic air freshener."),
      ("Works in any room", "from the hallway to the home office."),
      ("Generous 300ml can", "plenty of sprays for regular use.")],
     [("What does Maahir air freshener smell like?", "Crisp and aromatic: lime, mint and grapefruit first, then rosemary, black pepper and juniper, finishing on clean woods, tonka and vetiver."),
      ("Is it good for an office or study?", "Yes. Its fresh, herbal character feels clean and energising, so it suits workspaces as well as living areas."),
      ("How much should I use?", "Two or three sprays into the middle of a room are usually enough; add more in larger spaces.")],
     "needs-review",
     "NEEDS REVIEW: EAN 6291108735152 = Superdrug (300ml, only 'oriental, woody, floral') + Proshop.de (lime, mint, grapefruit, lavender, pineapple / black pepper, rosemary, juniper, geranium / ambroxan, tonka, cashmere, oakmoss, vetiver) + Carrefour UAE (URL; titled 'Maahir Gold', text says Legacy; set 1 same notes + frankincense, set 2 bergamot/peach/peony). "
     "Intense Oud puts this note set under 'Maahir Legacy' and gives Maahir a floral set – check the can's name and scent. Notes = the two EAN sources' agreed set. "
     "Shopify has an ACTIVE 'Maahir Air Freshener Duo 2 x 300ml' + 'Maahir Legacy Duo' – this is the single can. Supplier gender Unisex kept; Fragrance tab -> Bath & Body / Home Fragrance per 27/12 rule.")

# ---------------------------------------------------------------- 2 Lattafa Maahir Black Air Freshener 300ml (one detailed source)
room("6291108735169", "Lattafa Maahir Black Air Freshener 300ml", "14.49", 5, "Maahir Black", ["Oriental", "Spicy"],
     ("Lattafa Maahir Black Air Freshener 300ml | Oriental Spray",
      "Shop Lattafa Maahir Black Air Freshener 300ml, a bold, warm oriental room spray that leaves a rich, long-lasting scent at home. Free UK delivery over £40."),
     "A bold, warm oriental room spray – dark, rich and long-lasting, for a home that feels luxurious.",
     "Lattafa Maahir Black Air Freshener 300ml is a unisex home fragrance with a deep, warm oriental character in the style of Lattafa's darker Arabian scents. "
     "A fine mist quickly fills the room with a rich, elegant warmth that feels more like a perfume than an everyday air freshener. "
     "It lingers well, making it ideal for living areas, hallways and the office, or for setting the mood before guests arrive.",
     [], "Warm · Oriental", "Living rooms, hallways and the office – especially autumn and winter evenings",
     [("Bold and luxurious", "a rich oriental scent that gives any room a touch of Arabian elegance."),
      ("Long-lasting", "a fine mist that lingers in the air."),
      ("Perfect before guests arrive", "makes hallways and lounges feel warm and welcoming."),
      ("Great value", "a 300ml can from one of the best-known Arabian perfume houses.")],
     [("What does Maahir Black air freshener smell like?", "Deep and warm – a bold oriental scent that feels rich and luxurious rather than light and fresh."),
      ("Which rooms is it best for?", "Living rooms, hallways and offices, especially in the cooler months when warm scents feel most at home."),
      ("Can I use it in the car?", "Yes, sparingly. Spray into the air from around 30cm, away from upholstery and the driver's face.")],
     "needs-review",
     "NEEDS REVIEW: notes only from Welzo (EAN; black pepper, pink pepper, saffron / cade, labdanum, rhubarb / leather, cedar, guaiac, patchouli, musk, moss) – no second source, so description kept general ('warm oriental' = Welzo + Walmart). "
     "EAN also on Superdrug (no notes: bold, luxurious, long-lasting, fine mist). Lattafa site lists it (300ml, no notes). Car use = Ferwer. Supplier gender Unisex kept; Fragrance tab -> Bath & Body / Home Fragrance per 27/12 rule.")

# ---------------------------------------------------------------- 3 Lattafa Ra'ed Luxe Air Freshener 300ml
room("6291108735183", "Lattafa Ra'ed Luxe Air Freshener 300ml", "14.49", 1, "Ra'ed Luxe", ["Oriental", "Spicy", "Fruity"],
     ("Lattafa Ra'ed Luxe Air Freshener 300ml | Oriental Spicy",
      "Shop Lattafa Ra'ed Luxe Air Freshener 300ml, a fruity oriental room spray with watermelon, pineapple, cinnamon, vanilla and amber. Free UK delivery."),
     "A fresh-meets-warm oriental room spray – juicy watermelon and pineapple, spicy cinnamon and a sweet vanilla-amber glow.",
     "Lattafa Ra'ed Luxe Air Freshener 300ml is a unisex home fragrance with a modern oriental-spicy character that is fresh, fruity and warm at once. "
     "It opens with juicy watermelon and pineapple, brightened by juniper, jasmine and a lift of pink pepper. "
     "The heart is herbal and spiced, with sage and lavender wrapped in cinnamon. "
     "It settles into a sweet, cosy base of strawberry, vanilla, chestnut and tonka over sandalwood, amber, vetiver and musk, with a cool 'ice' accord keeping it fresh.",
     [snotes(("Top", "Watermelon, Juniper, Pineapple, Jasmine, Pink Pepper"), ("Heart", "Herbal Notes, Sage, Lavender, Cinnamon"),
             ("Base", "Ice Accord, Strawberry, Vanilla, Chestnut, Vetiver, Sandalwood, Amber, Musk, Tonka Bean"))],
     "Oriental · Spicy · Fruity", "Living rooms, the office and entertaining, all year round",
     [("Fresh and warm in one", "juicy fruits up top, cosy vanilla and amber underneath."),
      ("Crowd-pleasing", "sweet and spicy without being heavy – great when guests visit."),
      ("Home, office or car", "a versatile room spray for wherever you need a lift."),
      ("300ml can", "a generous size for everyday use.")],
     [("What does Ra'ed Luxe air freshener smell like?", "Fruity and spicy-sweet: watermelon and pineapple first, then sage, lavender and cinnamon, drying to vanilla, chestnut, amber and soft woods."),
      ("Is it too sweet for everyday use?", "No – the herbal heart and cool, fresh accord balance the vanilla, so it works every day as well as for entertaining."),
      ("Can I use it in the car?", "Yes, sparingly. Spray into the air from around 30cm, away from upholstery and the driver's face.")],
     "done",
     "Notes agreed by Superdrug (EAN 6291108735183; 'Oriental Spicy'; silk tree blossom) + Arabic Parfums (300ml; same notes with acacia blossom instead – blossom left out; 'modern oriental', home/office/car). "
     "Cosmetify: home, office or car. Shopify has Ra'ed Luxe Gold Mane EDP (ACTIVE) – this is the room spray. Supplier gender Unisex kept; Fragrance tab -> Bath & Body / Home Fragrance per 27/12 rule.")

# ---------------------------------------------------------------- 4 Liu Jo Magnetic Peony Fragrance Mist 200ml
mist(LJ, "0810876033077", "Liu Jo Magnetic Peony Fragrance Mist 200ml", "18.99", 4, "200", "Magnetic Peony Fragrance Mist",
     ["Floral", "Fruity", "Gourmand"], ["Floral", "Fruity", "Vanilla"], ["Floral", "Fruity", "Gourmand"],
     ("Liu Jo Magnetic Peony Fragrance Mist 200ml | Women's Floral",
      "Shop Liu Jo Magnetic Peony Fragrance Mist 200ml for women, a fruity floral gourmand body mist with cherry, peony, almond and whipped cream vanilla."),
     "A playful fruity-floral mist – juicy cherry and strawberry, soft peony and a creamy whipped-cream vanilla finish.",
     "Liu Jo Magnetic Peony Fragrance Mist 200ml is a women's fruity-floral body mist with a gourmand twist, made by Liu Jo for a lively, dynamic woman. "
     "It opens with a burst of strawberry, cherry and red fruits. "
     "The heart blooms with peony – the star of the name – alongside violet, lily of the valley and a soft almond note. "
     "It dries down on milk, whipped cream and vanilla, leaving a sweet, creamy veil that is lighter than a perfume and easy to top up.",
     [notes(("Top", "Strawberry, Cherry, Red Fruits"), ("Heart", "Peony, Violet, Lily of the Valley, Almond"), ("Base", "Milk, Whipped Cream, Vanilla"))],
     "Floral · Fruity · Gourmand", "Everyday wear, weekends and warmer days, spring and summer especially",
     [("Sweet and joyful", "juicy cherries and creamy vanilla give it a feel-good character."),
      ("Peony at its heart", "a soft, romantic floral that keeps it pretty rather than sugary."),
      ("Light and refreshable", "mist it freely through the day."),
      ("Italian fashion style", "from Liu Jo, in a 200ml bottle that makes an easy gift.")],
     [("What does Magnetic Peony smell like?", "Like a bowl of cherries and strawberries next to fresh peonies, finished with a creamy, whipped-cream vanilla."),
      ("Is it a good gift?", "Yes – it is a fun, easy-to-wear scent that suits anyone who loves sweet fruity florals."),
      ("Is it as strong as a perfume?", "No. A fragrance mist is lighter than an eau de parfum, giving a softer scent you can reapply through the day.")],
     "done",
     "Notes agreed by Liu Jo Beauty official page (EAN 810876033077; 'Fragrance mist 200 ml'; strawberry, red fruits, cherry, sour cherry / almond, violet, peony, lily of the valley / milk, whipped cream, Madagascar vanilla) + liujo.com 200ml (forest fruits, black cherry, Egyptian violet; same otherwise) + McCabes. "
     "Sour/black cherry and origins left out. Contains alcohol denat. (not alcohol-free). Hair use not claimed. Supplier form 'Body Spray', gender Women kept.", "200ml / 6.8 fl oz")

# ---------------------------------------------------------------- 5 Liu Jo Sweet Carnation Fragrance Mist 200ml
mist(LJ, "0810876033107", "Liu Jo Sweet Carnation Fragrance Mist 200ml", "18.99", 4, "200", "Sweet Carnation Fragrance Mist",
     ["Floral", "Fruity", "Spicy"], ["Floral", "Rose", "Fruity"], ["Floral", "Fruity", "Spicy"],
     ("Liu Jo Sweet Carnation Fragrance Mist 200ml | Women's Floral",
      "Shop Liu Jo Sweet Carnation Fragrance Mist 200ml for women, a sensual floral body mist with pear, blackcurrant, carnation, rose and sandalwood."),
     "A sweet-spicy floral mist – juicy pear and blackcurrant, a heart of carnation and rose, and soft sandalwood musk.",
     "Liu Jo Sweet Carnation Fragrance Mist 200ml is a women's floral body mist built around carnation – which Liu Jo describes as a spicy but sweet flower – for a bold, sensual woman. "
     "It opens fresh and fruity with pear, bergamot, red fruits and blackcurrant. "
     "The heart is a rich bouquet where carnation's gently spicy warmth meets peony, rose, jasmine and lily of the valley. "
     "It settles on creamy sandalwood and musk for a soft, sensual finish that is light enough to wear every day.",
     [notes(("Top", "Pear, Bergamot, Red Fruits, Blackcurrant"), ("Heart", "Carnation, Peony, Rose, Jasmine, Lily of the Valley"), ("Base", "Sandalwood, Musk"))],
     "Floral · Fruity · Spicy", "Daytime, dinners out and special plans, all year round",
     [("A floral with personality", "carnation adds a softly spicy warmth to a classic bouquet."),
      ("Fresh start", "pear and blackcurrant give a bright, juicy opening."),
      ("Sensual finish", "sandalwood and musk leave a smooth, skin-like trail."),
      ("Layer it", "pair it with your favourite body lotion for a longer-lasting scent.")],
     [("What does Sweet Carnation smell like?", "Fresh pear and blackcurrant first, then a warm floral heart of carnation, rose and jasmine, finishing on soft sandalwood and musk."),
      ("Is carnation a spicy scent?", "Carnation has a gentle, clove-like warmth. Here it is softened by fruits, rose and musk, so the mist feels sweet and floral rather than spicy."),
      ("Can I spray it on my hair?", "It is made for the body – spray it onto clean, dry skin and keep it away from the face and hair.")],
     "done",
     "Notes agreed by Liu Jo Beauty official page (EAN 810876033107; pear, Calabrian bergamot, red fruits, blackcurrant / peony, rose, Indian jasmine, lily of the valley, carnation / Indian sandalwood, musk; 'spicy but sweet flower… bold, sensual women') "
     "+ Profumeria Mancino (EAN; same notes, white musk; spray 20cm on pulse points, not on face/hair; layer with body lotion) + McCabes (same notes). Origins left out. Not the body lotion EAN 810876033152. Supplier form 'Body Spray', gender Women kept.", "200ml / 6.8 fl oz")

# ---------------------------------------------------------------- 6 Liu Jo Classy Wild Rose Fragrance Mist 200ml
mist(LJ, "0810876033084", "Liu Jo Classy Wild Rose Fragrance Mist 200ml", "19.99", 4, "200", "Classy Wild Rose Fragrance Mist",
     ["Floral", "Fruity"], ["Rose", "Floral", "Fruity"], ["Floral", "Fruity"],
     ("Liu Jo Classy Wild Rose Fragrance Mist 200ml | Women's Rose",
      "Shop Liu Jo Classy Wild Rose Fragrance Mist 200ml for women, a fruity rose body mist with apricot, nectarine, pink pepper, violet and white musk."),
     "A fresh, feminine rose mist – sunny apricot and nectarine, a sparkle of pink pepper and wild rose over soft white musk.",
     "Liu Jo Classy Wild Rose Fragrance Mist 200ml is a women's fruity-floral body mist that Liu Jo sums up in three words: femininity, vitality, passion. "
     "It opens with juicy apricot and nectarine, given a lively sparkle by pink pepper. "
     "Wild rose leads the heart, wrapped in violet, peony and lily of the valley for a fresh, natural rose rather than a heavy one. "
     "It dries down on white musk, amber and cedarwood, leaving a clean, elegant trail that is light enough to reapply throughout the day.",
     [notes(("Top", "Apricot, Nectarine, Pink Pepper"), ("Heart", "Wild Rose, Violet, Peony, Lily of the Valley"), ("Base", "White Musk, Amber, Cedarwood"))],
     "Floral · Fruity · Musky", "Everyday wear and the office, spring and summer especially",
     [("A modern rose", "fresh and fruity, never old-fashioned."),
      ("Elegant, clean finish", "white musk and cedar keep it polished and soft."),
      ("Easy everyday scent", "light enough for the office and a quick top-up on the go."),
      ("Lovely gift", "a stylish Liu Jo bottle for anyone who loves rose.")],
     [("What does Classy Wild Rose smell like?", "Juicy apricot and nectarine with a hint of pink pepper, then a fresh wild rose and violet heart, settling into clean white musk and soft woods."),
      ("Is it the same as Liu Jo Wild Rose?", "Yes – Liu Jo names this mist Classy Wild Rose; it is the same 200ml wild rose fragrance mist."),
      ("Is it good for the office?", "Yes. Its fresh rose and clean musk are soft and polished, so it suits workdays without overwhelming.")],
     "done",
     "Brand name 'Classy Wild Rose – Fragrance mist 200 ml' (supplier: Wild Rose). Notes agreed by Liu Jo Beauty official page (EAN 810876033084; apricot, nectarine, Madagascar pink pepper / Egyptian violet, peony, lily of the valley, wild rose / white musk, grey amber, Virginia cedar) "
     "+ McCabes 200ml (same; ambergris) + Makeup.ie (matching; spray 15–20cm; for women). Origins left out. Not the Perfumed Body Water (GTIN 0810876032995). Supplier gender Women kept.", "200ml / 6.8 fl oz")

# ---------------------------------------------------------------- 7 Louis Cardin Chamomile Body Mist 250ml
mist(LC, "6299800205232", "Louis Cardin Chamomile Body Mist 250ml", "15.99", 1, "250", "Chamomile Body Mist",
     ["Floral", "Fruity"], ["Floral", "Fruity", "Citrus"], ["Floral", "Fruity"],
     ("Louis Cardin Chamomile Body Mist 250ml | Women's Floral Mist",
      "Shop Louis Cardin Chamomile Body Mist 250ml for women, a soft floral fruity mist with mandarin, blackberry, orange blossom, freesia and musk."),
     "A soft, soothing floral mist – mandarin and blackberry, a gentle bouquet of orange blossom and freesia, and a clean musky finish.",
     "Louis Cardin Chamomile Body Mist 250ml is a women's floral-fruity body mist with a calm, gentle character that matches its name. "
     "It opens with bright mandarin, juicy blackberry and a fresh hint of kiwi. "
     "The heart is soft and floral, with orange blossom, freesia and peony. "
     "It dries down on sandalwood and musk, leaving a light, comforting veil – ideal after a bath or shower and easy to refresh through the day.",
     [notes(("Top", "Mandarin, Blackberry, Kiwi"), ("Heart", "Orange Blossom, Freesia, Peony"), ("Base", "Musk, Sandalwood"))],
     "Floral · Fruity · Musky", "Everyday wear and unwinding at home, all year round",
     [("Calm and comforting", "a gentle floral that feels relaxing rather than loud."),
      ("Fresh fruity lift", "mandarin, blackberry and kiwi keep it bright."),
      ("Big 250ml bottle", "plenty to spray generously from head to toe."),
      ("After-shower ritual", "a light scent to finish your bath or shower routine.")],
     [("What does Chamomile Body Mist smell like?", "Soft and fresh: mandarin, blackberry and kiwi first, then orange blossom, freesia and peony over clean sandalwood and musk."),
      ("Does it smell of chamomile?", "The name reflects its calm, soothing mood. The sources we checked list fruity-floral notes rather than a chamomile note, so expect a soft floral scent."),
      ("When should I use it?", "Spray it generously after a bath or shower, and top up during the day whenever you want a fresh lift.")],
     "done",
     "Notes agreed by Superdrug (EAN 6299800205232; 250ml; mandarin, blackberry, kiwi / orange blossom, freesia, peony / musk, sandalwood; women) + TJ Hughes 250ml (same 8 notes; spray generously after shower). "
     "Cosmetify same notes but text says 175ml. Anabis (EAN) lists different notes (bergamot, chamomile, apple, musk, orange flower) – not used. Supplier gender Women kept.", "250ml / 8.5 fl oz")

# ---------------------------------------------------------------- 8 Louis Cardin Cherry Blossom Body Mist 250ml (one source for notes)
mist(LC, "6299800205188", "Louis Cardin Cherry Blossom Body Mist 250ml", "15.99", 1, "250", "Cherry Blossom Body Mist",
     ["Floral", "Fresh"], ["Floral", "Fresh"], ["Floral", "Fresh"],
     ("Louis Cardin Cherry Blossom Body Mist 250ml | Women's Floral",
      "Shop Louis Cardin Cherry Blossom Body Mist 250ml for women, a fresh, sweet floral body mist with a soft musky finish. Free UK delivery over £40."),
     "A fresh, pretty floral mist – delicate cherry blossom with a sweet, soft musky trail.",
     "Louis Cardin Cherry Blossom Body Mist 250ml is a women's floral body mist with a fresh, sweet and gently musky character. "
     "As the name suggests, it centres on the light, airy feel of cherry blossom, giving a soft floral freshness that feels springlike. "
     "A sweet, musky finish makes it comforting and easy to wear, and the generous 250ml bottle means you can spray it freely from head to toe.",
     [], "Floral · Fresh · Sweet", "Everyday wear, spring and summer especially",
     [("Springtime in a bottle", "a fresh, airy floral inspired by cherry blossom."),
      ("Soft and sweet", "a gentle musky finish that feels comforting on skin."),
      ("Generous 250ml", "plenty to mist freely and top up through the day."),
      ("Easy gift", "a pretty, affordable treat for anyone who loves florals.")],
     [("What does Cherry Blossom Body Mist smell like?", "Fresh and softly sweet – a light, airy floral with a gentle musky finish."),
      ("Is it like a perfume?", "It is lighter than a perfume, so it gives a soft veil of scent you can reapply freely."),
      ("When is the best time to wear it?", "Any day you want something fresh and pretty – it is especially lovely in spring and summer.")],
     "needs-review",
     "NEEDS REVIEW: notes only on Superdrug (EAN 6299800205188; top bergamot, pear, pink pepper / heart cherry blossom, jasmine / base cut off) – no second source, so description kept general. "
     "Cosmetify: 'floral, fresh, sweet and musk', women. Qogita: EAN + 250ml spray, no text. Not Anabis Cherry Blossom (EAN 6299800202439, 175ml). Supplier gender Women kept.", "250ml / 8.5 fl oz")

# ---------------------------------------------------------------- 9 Louis Cardin Compassion Deodorant Roll-On 50ml
roll("6299800201326", "Louis Cardin Compassion Deodorant Roll-On 50ml", "Women", "Compassion", ["Floral", "Woody", "Musky"],
     ("Louis Cardin Compassion Deodorant Roll-On 50ml | Women's",
      "Shop Louis Cardin Compassion Deodorant Roll-On 50ml for women, a floral woody musk roll-on with pomegranate, orchid, lotus and amber. Free UK delivery."),
     "A fragrant everyday roll-on – juicy pomegranate, soft orchid and lotus, and a warm amber-woody finish.",
     "Louis Cardin Compassion Deodorant Roll-On 50ml is a women's deodorant scented with the floral-woody-musk character of the Compassion fragrance. "
     "It opens with a juicy touch of pomegranate, then softens into a floral heart of lotus, orchid and violet. "
     "A warm base of amber and mahogany wood rounds it off, keeping you smelling fresh and feminine through the day. "
     "The easy-glide roll-on is compact enough for your handbag or gym bag.",
     [notes(("Top", "Pomegranate"), ("Heart", "Lotus, Orchid, Violet"), ("Base", "Amber, Mahogany"))],
     "Floral · Woody · Musky",
     [("Smells like a perfume", "the floral-woody Compassion scent in a handy roll-on."),
      ("Fresh all day", "helps neutralise odour so you feel fresh from morning to evening."),
      ("Handbag size", "a compact 50ml roll-on for work, the gym and travel."),
      ("Pairs with the fragrance", "layer it with Compassion Eau de Parfum for a matching scent.")],
     [("What does Compassion roll-on smell like?", "Juicy pomegranate over a soft floral heart of lotus, orchid and violet, warmed by amber and woods."),
      ("Is it an antiperspirant?", "It is sold as a deodorant to help keep you fresh and neutralise odour; it is not described as an antiperspirant."),
      ("Can I wear it with Compassion Eau de Parfum?", "Yes – it carries the Compassion scent, so it layers naturally with the perfume.")],
     "needs-review",
     "NEEDS REVIEW: notes agreed by TJ Hughes roll-on (pomegranate, orchid, amber, lotus, mahogany, violet; floral woody musk for women; apply to clean dry underarms) + ScentVerdict Compassion EDP (same 6 notes), "
     "but Superdrug (EAN 6299800201326, 'Compassion for Her') shows top bergamot + mandarin (rest cut off) – check the pack. Qogita EAN + 50ml roll-on. Cosmetify: helps neutralise odours. Not called antiperspirant. "
     "Shopify has Compassion EDP 90ml + Deodorant Spray 200ml (ACTIVE) – this is the roll-on. Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 Louis Cardin Farrier Sports Deodorant Roll-On 50ml
roll("6299800201333", "Louis Cardin Farrier Sports Deodorant Roll-On 50ml", "Men", "Farrier Sports", ["Fresh", "Woody", "Citrus"],
     ("Louis Cardin Farrier Sports Deodorant Roll-On 50ml | Men's",
      "Shop Louis Cardin Farrier Sports Deodorant Roll-On 50ml for men, a fresh roll-on with citrus, green notes, rose and cedar for busy days. Free UK delivery."),
     "A fresh, sporty men's roll-on – zesty citrus and green notes over a clean floral-cedar base.",
     "Louis Cardin Farrier Sports Deodorant Roll-On 50ml is a men's deodorant made for active lifestyles, carrying the fresh scent of the Farrier Sports fragrance. "
     "It opens with bright citrus and crisp green notes. "
     "A clean heart of lily of the valley and rose adds smoothness, before it settles on dry cedarwood. "
     "The easy-glide roll-on helps keep you feeling fresh through workouts, work and everything in between.",
     [notes(("Top", "Citrus, Green Notes"), ("Heart", "Lily of the Valley, Rose"), ("Base", "Cedar"))],
     "Fresh · Citrus · Woody",
     [("Built for active days", "a sporty, fresh scent for the gym, work and weekends."),
      ("Clean, not overpowering", "citrus and cedar keep it crisp and masculine."),
      ("Easy-glide roll-on", "simple to apply and compact for your kit bag."),
      ("Matches the fragrance", "wear it with Farrier Sports Eau de Parfum for a matching scent.")],
     [("What does Farrier Sports roll-on smell like?", "Fresh and sporty: citrus and green notes first, a smooth touch of lily of the valley and rose, then dry cedarwood."),
      ("Is it good for the gym?", "Yes – it is designed for active lifestyles and is small enough to keep in your kit bag for a post-workout refresh."),
      ("Is it an antiperspirant?", "It is sold as a deodorant for all-day freshness; it is not described as an antiperspirant.")],
     "done",
     "Notes agreed by TJ Hughes roll-on (green notes, citruses, lily-of-the-valley, rose, cedar; apply to clean dry underarms) + ScentVerdict Farrier Sports EDP (same, men). Parfumo EDP differs (unisex, bergamot/oud…) – not used. "
     "Superdrug (EAN 6299800201333): 50ml roll-on for active lifestyles, designed for men, easy-glide. Qogita EAN + 50ml roll-on. Not called antiperspirant. "
     "Shopify has Farrier Sports EDP + Farrier Deodorant Spray (ACTIVE) – this is the roll-on. Supplier gender Men kept.")

write_outputs()
