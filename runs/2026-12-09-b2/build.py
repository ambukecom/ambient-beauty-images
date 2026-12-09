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
V200 = "200ml / 6.8 fl oz"
LC_NOTE = "Louis Cardin 200ml perfumed deodorant body spray (aerosol); deodorant, no antiperspirant claim found. "
LC = "Louis Cardin"

# 1 Ferocious
item("6299800200978", "Louis Cardin Ferocious Deodorant Spray 200ml", LC, "Women", "13.99", 2,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Women", "Bath & Body", "Deodorant", "Body Spray", "Ferocious", "Citrus Floral"],
     ("Louis Cardin Ferocious Deodorant Spray 200ml – Women's Citrus Floral",
      "Shop Louis Cardin Ferocious Deodorant Spray 200ml for women. Sparkling citrus over rose, jasmine and orris on a warm amber musk base. Free UK delivery."),
     "Bright yet bold – a citrus sparkle of bergamot and mandarin, a bouquet of rose and jasmine, and a warm amber trail.",
     "Louis Cardin Ferocious Deodorant Spray 200ml is a women's perfumed deodorant body spray that lives up to its fierce name with a confident, full-bodied floral. "
     "It opens with a zesty burst of bergamot, mandarin and lemon, then blooms into a rich heart of rose, jasmine, lily of the valley and powdery orris. "
     "As it settles, cedarwood, amber and musk lend warmth and depth, so the freshness feels self-assured rather than delicate.",
     [notes(("Top", "Bergamot, Mandarin, Lemon"), ("Heart", "Rose, Jasmine, Lily of the Valley, Orris"),
            ("Base", "Amber, Cedarwood, Musk")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Ferocious Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Citrus · Floral · Woody"),
      ("Best For", "Day or night; spring, autumn and winter")],
     [("Confident florals", "a generous bouquet that feels polished and grown-up rather than sugary."),
      ("Fresh start, warm finish", "citrus lifts the first spray while amber and musk give it staying character on the skin."),
      ("Goes from day to evening", "smart enough for work and warm enough for a night out."),
      ("Generous 200ml can", "plenty of sprays for everyday use at a friendly price.")],
     [("What does Louis Cardin Ferocious smell like?", "Like a sunny bunch of flowers with a zest of citrus: bright bergamot and mandarin first, then rose and jasmine, settling into a cosy amber and musk finish."),
      ("Is it too strong for daytime?", "No – as a body spray it is lighter than an Eau de Parfum, so it suits the office as well as evenings."),
      ("Which seasons suit it best?", "Its warm floral heart works well in the cooler months, while the citrus opening keeps it fresh in spring.")],
     "needs-review",
     "needs-review: EAN conflict – Welzo lists GTIN 6299800200978 as Ferocious Deodorant Spray 200ml, but Superdrug + Oasis tie the same number to La Viola Paradise EDP 100ml, and Superdrug's Ferocious deodorant page shows EAN 6299810000018 – check the can. Notes agreed: Superdrug deodorant page + Debenhams Ferocious EDP (bergamot/mandarin; rose/jasmine/lily of the valley/orris; amber/cedarwood/musk); lemon Superdrug + Welzo. Floral (Superdrug, Debenhams), citrus floral (Welzo). Women (all). " + LC_NOTE)

# 2 Fickle
item("6299800202880", "Louis Cardin Fickle Deodorant Spray 200ml", LC, "Women", "13.99", 5,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Women", "Bath & Body", "Deodorant", "Body Spray", "Fickle", "Citrus Spicy"],
     ("Louis Cardin Fickle Deodorant Spray 200ml – Women's Citrus Spicy",
      "Shop Louis Cardin Fickle Deodorant Spray 200ml for women. Juicy citrus, peach and rose over sandalwood, leather and amber. Free UK delivery over £40."),
     "Playful and changeable – juicy orange and grapefruit, a soft peach and rose heart, and a surprisingly smoky leather-amber base.",
     "Louis Cardin Fickle Deodorant Spray 200ml is a women's perfumed deodorant body spray in the scent of Fickle, the citrus spicy Louis Cardin fragrance launched in 2018. "
     "True to its name, it shifts character as it wears: a sparkling, juicy opening of orange, mandarin, bergamot and grapefruit gives way to a feminine heart of rose, jasmine, orange blossom and ripe peach. "
     "The dry-down turns warmer and more daring, with cedarwood, sandalwood, patchouli and amber wrapped around a hint of leather.",
     [notes(("Top", "Orange, Mandarin, Bergamot, Grapefruit, Green Notes"),
            ("Heart", "Rose, Jasmine, Lily of the Valley, Orange Blossom, Peach"),
            ("Base", "Cedarwood, Sandalwood, Patchouli, Musk, Amber, Leather")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Fickle Deodorant Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Citrus · Floral · Spicy"),
      ("Best For", "Day or night; autumn, winter and spring")],
     [("A scent with a twist", "starts fresh and fruity, then reveals a warmer, leathery side as the day goes on."),
      ("Light enough for every day", "a body spray that freshens without overwhelming."),
      ("Matches the perfume", "a natural partner for anyone who already wears Louis Cardin Fickle."),
      ("Easy gift", "an affordable stocking filler for fans of fruity, feminine scents.")],
     [("What does Louis Cardin Fickle smell like?", "Juicy and bright at first, like freshly peeled oranges and grapefruit, then soft and floral with peach and rose, before a warm, slightly smoky leather and amber finish."),
      ("Is this the same as Fickle Noir?", "No. This can carries the original Fickle scent; Fickle Noir is a separate Louis Cardin fragrance."),
      ("How do I use it for the best result?", "Spray from about 15cm onto clean, dry underarms and body, and top up after exercise or a long day.")],
     "done",
     "EAN 6299800202880 matched on Superdrug ('Louis Cardin Fickle Deodorant Spray 200ml') + The Virtual Mall (GTIN 06299800202880). Notes identical on Virtual Mall + Rackhams deodorant pages + Parfumo Fickle EDP. Citrus spicy for women (Superdrug, Rackhams, Virtual Mall); 2018 launch; winter/spring/autumn, day or night. Not Fickle Noir. " + LC_NOTE + "Women.")

# 3 Gold
item("6283567789302", "Louis Cardin Gold Perfumed Deodorant Spray 200ml", LC, "Women", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Women", "Bath & Body", "Deodorant", "Body Spray", "Gold Femme", "Floral Musk"],
     ("Louis Cardin Gold Perfumed Deodorant Spray 200ml – Women's Floral",
      "Shop Louis Cardin Gold Perfumed Deodorant Spray 200ml, the Gold Femme body spray for women: a soft floral, sweet and musky scent. Free UK delivery."),
     "Soft, sweet and feminine – a floral body spray with a warm, musky glow.",
     "Louis Cardin Gold Perfumed Deodorant Spray 200ml is a women's perfumed deodorant from Louis Cardin, sold as Gold Femme. "
     "Retailers describe its scent as floral and sweet with an oriental warmth and a soft musky finish, so it feels comforting and feminine rather than sharp or sporty. "
     "A light mist over the body freshens you up and leaves a gentle, golden trace of fragrance that sits comfortably alongside your favourite perfume.",
     [SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Gold Femme Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Floral · Oriental · Musky"),
      ("Best For", "Everyday wear; autumn and winter evenings")],
     [("Warm and comforting", "a sweet floral-musk character that feels cosy and feminine."),
      ("Freshness plus fragrance", "one spray deodorises and scents the skin at the same time."),
      ("Practical size", "a 200ml can for the bathroom shelf or gym bag.")],
     [("Is this the same as Louis Cardin Exotic Gold or White Gold?", "No. This is Gold (Gold Femme), a women's scent; Exotic Gold, White Gold, Scenty Gold and Illusion Gold are separate Louis Cardin fragrances."),
      ("What kind of scent is it?", "A soft floral with a sweet, warm and musky character – easy to wear and not sharp."),
      ("Can I wear it with perfume?", "Yes. Its gentle floral-musk scent sits comfortably under most feminine perfumes.")],
     "needs-review",
     "needs-review: EAN 6283567789302 only seen as a barcode-search hit on Qogita ('Gold Femme Perfumed Deodorant Body Spray 200ml', page not readable) – check the can. Cosmetify (same name) gives scent types floral, oriental, sweet, musk only. Gold EDP pyramid (Parfumo, Superdrug, Rackhams) not used: no source links the deodorant to the EDP and families conflict. No notes list. " + LC_NOTE + "Women.")

# 4 Holiday
item("6299800203337", "Louis Cardin Holiday Perfumed Deodorant Body Spray 200ml", LC, "Men", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Men", "Bath & Body", "Deodorant", "Body Spray", "Holiday", "Fresh Spicy Woody"],
     ("Louis Cardin Holiday Perfumed Deodorant Body Spray 200ml – Men's",
      "Shop Louis Cardin Holiday Perfumed Deodorant Body Spray 200ml for men. A fresh, spicy woody scent in a fine mist that dries without residue."),
     "Fresh, spicy and woody – a cool citrus-mint lift, a warm hint of ginger and nutmeg, and an earthy finish of vetiver and amber.",
     "Louis Cardin Holiday Perfumed Deodorant Body Spray 200ml is a men's perfumed deodorant in the scent of Holiday, the fresh spicy-woody Louis Cardin fragrance from 2017. "
     "Its character is relaxed and upbeat, like the start of a break: crisp citrus and mint keep the first impression cool, a gentle spice warms it through, "
     "and earthy woods and amber give the finish a grounded, masculine feel. "
     "The fine mist dries quickly without a sticky residue, so it is easy to use before getting dressed.",
     [SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Holiday Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Woody · Aromatic · Spicy"),
      ("Best For", "Weekends and travel; spring, autumn and winter")],
     [("Holiday mood, any day", "a fresh-yet-warm scent with an easy, laid-back feel."),
      ("Dries clean", "a fine mist that leaves no sticky film on skin or clothes."),
      ("Travel companion", "a handy all-in-one refresh for gym bags and weekend bags."),
      ("Affordable signature", "a simple way to wear the Holiday scent every day.")],
     [("What does Louis Cardin Holiday smell like?", "Cool and fresh at first with citrus and mint, then gently spicy with ginger and nutmeg, finishing earthy and warm with vetiver, patchouli and amber."),
      ("Is it suitable for everyday use?", "Yes – it is a light body spray, so it works for daily wear, after the gym and before a night out."),
      ("Does it match the Holiday Eau de Parfum?", "It carries the same Holiday name and fresh spicy-woody character, making it a good everyday partner to the perfume.")],
     "needs-review",
     "needs-review: EAN 6299800203337 only seen as a barcode-search hit on Qogita (same name, page not readable). Cosmetify deodorant: citrus, floral, woody, musk; fine mist, no sticky residue. Holiday EDP 2017 men's: notes agreed as a set (TJ Hughes + ScentVerdict + Jadof: pink pepper, lemon, mint, jasmine, nutmeg, ginger, vetiver, patchouli, amber, labdanum) but tiers disagree – no notes list, notes mentioned in text only; family woody aromatic (TJ Hughes). Deodorant-to-EDP link by name only. " + LC_NOTE + "Men.")

# 5 La Viola Paradise
item("6299800204631", "Louis Cardin La Viola Paradise Perfumed Deodorant Body Spray 200ml", LC, "Women", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Women", "Bath & Body", "Deodorant", "Body Spray", "La Viola Paradise", "Fruity Floral"],
     ("Louis Cardin La Viola Paradise Deodorant Body Spray 200ml – Women's",
      "Shop Louis Cardin La Viola Paradise Perfumed Deodorant Body Spray 200ml. A tropical fruity scent with green apple, guava and coconut. Free UK delivery."),
     "A tropical escape in a can – crisp green apple and guava, creamy coconut and pineapple, softened by sandalwood and musk.",
     "Louis Cardin La Viola Paradise Perfumed Deodorant Body Spray 200ml is a women's perfumed deodorant in the scent of La Viola Paradise, the 2016 Louis Cardin fragrance for her. "
     "As the name suggests, it is all about a holiday paradise: it opens juicy and refreshing with green apple, guava and watermelon, "
     "moves into a sunny heart of coconut and pineapple, and settles on a smooth, soft base of cedar, sandalwood and musk. "
     "Sprayed after a shower, it freshens up the body and leaves a cheerful, summery trail.",
     [notes(("Top", "Green Apple, Guava, Watermelon"), ("Heart", "Coconut, Pineapple"), ("Base", "Cedar, Sandalwood, Musk")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "La Viola Paradise Femme Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Oriental"),
      ("Best For", "Day or night; spring, summer and autumn")],
     [("Instant sunshine", "a juicy, tropical scent that lifts your mood on grey days."),
      ("Light and fresh", "a body spray that feels breezy rather than heavy."),
      ("Summer essential", "perfect for warm weather, holidays and after the beach or pool."),
      ("Fun gift", "an inexpensive treat for anyone who loves sweet, fruity fragrances.")],
     [("What does La Viola Paradise smell like?", "Like a tropical fruit cocktail: crunchy green apple, guava and watermelon, creamy coconut and pineapple, then a soft woody-musky finish."),
      ("Is it the same as La Viola Homme?", "No. La Viola Homme is a separate men's fragrance; La Viola Paradise is the fruity women's scent."),
      ("Is it good for summer?", "Yes – its juicy, tropical character is at its best in warm weather, though it is pleasant all year.")],
     "needs-review",
     "needs-review: EAN 6299800204631 only seen as a barcode-search hit on Qogita (page not readable); Cosmetify sells 'La Viola Paradise Femme Deodorant Spray' (no notes). Notes from La Viola Paradise EDP (2016): Superdrug + Rackhams + Oasis agree (green apple/guava/watermelon; coconut/pineapple; cedar/sandalwood/musk) – link to the can by name only. Floral oriental (Superdrug, Oasis, Rackhams). Not La Viola Homme. " + LC_NOTE + "Women.")

# 6 Musk Al Sabaya
item("6299800204655", "Louis Cardin Musk Al Sabaya Perfumed Deodorant Body Spray 200ml", LC, "Men", "13.99", 2,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Men", "Bath & Body", "Deodorant", "Body Spray", "Musk Al Sabaya", "Floral Musk"],
     ("Louis Cardin Musk Al Sabaya Deodorant Body Spray 200ml – Men's Musk",
      "Shop Louis Cardin Musk Al Sabaya Perfumed Deodorant Body Spray 200ml. A clean, fresh musk scent with white musk and sandalwood. Free UK delivery."),
     "Clean and softly floral – a fresh musk body spray that settles on white musk and creamy sandalwood.",
     "Louis Cardin Musk Al Sabaya Perfumed Deodorant Body Spray 200ml is a perfumed deodorant from Louis Cardin's Musk Al Sabaya line, listed here for men. "
     "As the name promises, musk is at its heart: it starts fresh and clean with a soft floral touch, then dries down to a smooth, skin-like base of white musk and sandalwood. "
     "The effect is understated and freshly laundered rather than heavy, the kind of scent that simply makes you smell clean all day.",
     [notes(("Base", "White Musk, Sandalwood")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Musk Al Sabaya Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Musky · Floral · Fresh"),
      ("Best For", "Everyday wear, all year round")],
     [("Clean-skin feel", "a soft musk scent that smells fresh and freshly showered."),
      ("Subtle, not shouty", "easy to wear at work and alongside other fragrances."),
      ("Big 200ml can", "a generous everyday size for body and underarms.")],
     [("What does Musk Al Sabaya smell like?", "Fresh and clean, with a soft floral lift and a smooth, comforting finish of white musk and sandalwood."),
      ("Can women wear it too?", "Yes. Musk scents are very versatile, and several retailers present Musk Al Sabaya as suitable for women or as unisex."),
      ("Is it an Arabian-style musk?", "It shares the clean, soft musk character popular in Middle Eastern perfumery, but in a light everyday body spray.")],
     "needs-review",
     "needs-review: gender conflict – supplier Men (kept per runbook; splitscentss 'Men's Musk Al Sabaya Deodorant Spray' with this EAN in the URL; Cosmetify files deodorant under Men's Grooming) but TJ Hughes markets the deodorant to women and Superdrug/McGrocer call the EDP unisex. Notes conflict: TJ Hughes deodorant pyramid differs from EDP (ScentVerdict, Cosmetify); only base white musk + sandalwood agreed by deodorant and EDP sources – only Base tier shown. Family fresh/floral musk. " + LC_NOTE)

# 7 Pink Cloud
item("6299800200190", "Louis Cardin Pink Cloud Perfumed Deodorant Body Spray 200ml", LC, "Women", "13.99", 4,
     "Body Spray", "200", "ml", *DEO,
     [LC, "Women", "Bath & Body", "Deodorant", "Body Spray", "Pink Cloud", "Fruity Floral"],
     ("Louis Cardin Pink Cloud Deodorant Body Spray 200ml – Women's Fruity",
      "Shop Louis Cardin Pink Cloud Perfumed Deodorant Body Spray 200ml for women. A sweet fruity floral with strawberry, jasmine and patchouli. Free UK delivery."),
     "Sweet as candy floss – juicy strawberry, a soft jasmine heart and a gently earthy patchouli finish.",
     "Louis Cardin Pink Cloud Perfumed Deodorant Body Spray 200ml is a women's perfumed deodorant, sold as Pink Cloud Femme, in a sweet, fruity floral scent. "
     "Just as the name suggests, it feels light, fluffy and pink: ripe strawberry leads the way, "
     "jasmine adds a soft white-floral heart, and a touch of patchouli keeps the sweetness grounded so it never turns sickly. "
     "A quick all-over mist leaves you feeling fresh with a playful, feminine trail.",
     [notes(("Top", "Strawberry"), ("Heart", "Jasmine"), ("Base", "Patchouli")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Pink Cloud Femme Perfumed Deodorant Body Spray"), ("Product Type", "Perfumed deodorant body spray"),
      ("Volume", V200), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Sweet"),
      ("Best For", "Daytime and weekends; spring and summer")],
     [("Sweet and playful", "a cheerful strawberry scent that feels fun and youthful."),
      ("Balanced sweetness", "patchouli adds depth so it stays pretty rather than sugary."),
      ("Everyday freshness", "a big 200ml can for daily top-ups."),
      ("Lovely little gift", "a budget-friendly treat for fans of fruity fragrances.")],
     [("What does Pink Cloud smell like?", "Like a bowl of sweet strawberries with a soft jasmine bloom, finished by a gentle, earthy patchouli."),
      ("Is it very sweet?", "It is sweet and fruity, but the patchouli base keeps it balanced and wearable."),
      ("Who is it best for?", "Anyone who enjoys light, fruity-floral scents – it is a fun everyday choice and a popular gift.")],
     "needs-review",
     "needs-review: EAN 6299800200190 only seen as a barcode-search hit on Qogita ('Pink Cloud Femme Deodorant Spray 200ml', page not readable); Cosmetify 'Pink Cloud Femme Deodorant Body Spray 200ml' (fruity, floral, sweet, musk). Notes from Pink Cloud EDP: strawberry, jasmine, patchouli agreed by ScentVerdict + McGrocer + Anabis (tiers from ScentVerdict only); link to the can by name only. Women (Cosmetify, McGrocer). " + LC_NOTE)

# 8 Sacred
item("6283567789401", "Louis Cardin Sacred Deodorant Spray 200ml", LC, "Men", "13.99", 4,
     "Deodorant Spray", "200", "ml", *DEO,
     [LC, "Men", "Bath & Body", "Deodorant", "Body Spray", "Sacred", "Citrus Woody"],
     ("Louis Cardin Sacred Deodorant Spray 200ml – Men's Citrus Woody",
      "Shop Louis Cardin Sacred Deodorant Spray 200ml for men. A fresh citrus opening with warm, spicy and woody depth in a 200ml body spray. Free UK delivery."),
     "Fresh to start, warm to finish – a citrus opening that deepens into spicy, woody warmth.",
     "Louis Cardin Sacred Deodorant Spray 200ml is a men's deodorant body spray carrying the name of one of Louis Cardin's best-known scents. "
     "It opens with a fresh, citrusy brightness, then reveals a warmer side with spicy and woody facets that give it a rich, slightly oriental feel. "
     "The result is clean enough for daytime yet characterful enough for the evening, in a generous can for everyday use.",
     [SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Sacred Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Citrus · Woody · Oriental"),
      ("Best For", "Day into evening; autumn and winter")],
     [("Fresh with depth", "a citrus start that grows warmer and more interesting on the skin."),
      ("Day-to-night ready", "fresh enough for work, warm enough for going out."),
      ("Everyday value", "a 200ml can for plenty of daily use.")],
     [("What does Louis Cardin Sacred deodorant smell like?", "It starts fresh and citrusy, then turns warm, spicy and woody – a smart, slightly oriental scent."),
      ("Is it the same as the Sacred Eau de Parfum?", "It shares the Sacred name, but retailers describe this spray as a fresher, citrus-led scent than the sweet, gourmand Eau de Parfum."),
      ("When is it best to wear?", "It suits cooler days and evenings, when its warm, spicy side comes through best.")],
     "needs-review",
     "needs-review: EAN 6283567789401 matched on Superdrug ('Louis Cardin Sacred 200ml Deodorant Spray', For Him) – supplier name 'Sacred Deodorant 200ml', titled 'Deodorant Spray' as on Superdrug. Scent conflict: Superdrug top bergamot/pink pepper/grapefruit/mandarin, heart lavender/sage/cardamom (no base); Cosmetify citrus, woody, fresh, oriental; Watsans (unisex) and Sacred EDP sources (ScentVerdict, TJ Hughes) gourmand vanilla/caramel. Nothing agreed beyond citrus – no notes list, general description. Gender: Superdrug men, Watsans + EDP unisex – supplier Men kept. " + LC_NOTE)

# 9 Silver
item("6283567789203", "Louis Cardin Silver Deodorant Spray 200ml", LC, "Men", "13.99", 3,
     "Deodorant Spray", "200", "ml", *DEO,
     [LC, "Men", "Bath & Body", "Deodorant", "Body Spray", "Silver", "Oriental Spicy"],
     ("Louis Cardin Silver Deodorant Spray 200ml – Men's Oriental Spicy",
      "Shop Louis Cardin Silver Deodorant Spray 200ml for men. Oriental spicy with bergamot, grapefruit, ginger, vanilla and tonka bean. Free UK delivery."),
     "Cool citrus meets warm spice – bergamot and grapefruit up top, a kick of ginger, and a smooth vanilla-tonka base.",
     "Louis Cardin Silver Deodorant Spray 200ml is a men's deodorant body spray with an oriental spicy character. "
     "It opens with a crisp, invigorating splash of bergamot and grapefruit, warms up through a heart of ginger, "
     "and settles into a smooth, slightly sweet base of vanilla, tonka bean, white musk and cedarwood. "
     "That contrast of fresh and warm makes it a versatile everyday scent, with the base adding a comforting depth as the day goes on.",
     [notes(("Top", "Bergamot, Grapefruit"), ("Heart", "Ginger"), ("Base", "Vanilla, Tonka Bean, White Musk, Cedarwood")), SPRAY_HOW],
     [("Brand", LC), ("Product Name", "Silver Deodorant Spray"), ("Product Type", "Deodorant body spray"),
      ("Volume", V200), ("Gender", "Men"), ("Fragrance Family", "Oriental · Spicy · Citrus"),
      ("Best For", "Everyday and evenings; autumn, winter and spring")],
     [("Fresh meets warm", "a bright citrus start with a cosy vanilla finish – easy to like."),
      ("Morning routine ready", "a quick spray on clean, dry underarms sets you up for the day."),
      ("Smooth, modern masculinity", "sweet-spicy warmth that feels current without being overpowering."),
      ("Great value", "a generous 200ml can at a pocket-friendly price.")],
     [("What does Louis Cardin Silver smell like?", "Zesty and clean at first with bergamot and grapefruit, a warming touch of ginger, then a smooth, slightly sweet vanilla and tonka finish."),
      ("Is it the same as Safar Silver?", "No. This is Louis Cardin Silver; Safar Silver is a separate Louis Cardin fragrance."),
      ("Is it good for colder months?", "Yes – its vanilla and tonka base feels especially comforting in autumn and winter, while the citrus keeps it fresh in spring.")],
     "done",
     "EAN 6283567789203 matched on Superdrug ('Louis Cardin Silver Deodorant Spray 200ml', Mens Body Sprays; no longer available there). Also TJ Hughes + McGrocer (same name). Notes agreed: bergamot/grapefruit (all 3), ginger (Superdrug + TJ Hughes), vanilla (all 3), tonka/white musk (Superdrug + TJ Hughes), cedarwood (Superdrug + McGrocer). Oriental spicy (all 3). Men (all 3; Cosmetify says both). Not Safar Silver. " + LC_NOTE)

# 10 Medicube Kojic Acid Turmeric Body Peel Shot 280ml
item("8800289461408", "Medicube Kojic Acid Turmeric Body Peel Shot 280ml", "Medicube", "Unisex", "25.99", 2,
     "Body Peel", "280", "ml", "body-scrub", GPC["body-scrub"], {"age-group": ["Adults"], "product-form": ["Liquid"]},
     ["Medicube", "Unisex", "Bath & Body", "Body Exfoliator", "Body Peel", "Kojic Acid", "Brightening", "Korean Skincare"],
     ("Medicube Kojic Acid Turmeric Body Peel Shot 280ml – Exfoliating",
      "Shop Medicube Kojic Acid Turmeric Body Peel Shot 280ml. A gentle BHA, LHA and PHA body peel with kojic acid and turmeric for smoother, brighter skin."),
     "A gentle body peel that rolls away dull, rough skin – with kojic acid and turmeric for a brighter, smoother look.",
     "Medicube Kojic Acid Turmeric Body Peel Shot 280ml is a unisex exfoliating body serum from the Korean skincare brand Medicube. "
     "Its watery, fast-spreading texture is massaged onto dry skin, where a blend of BHA, LHA and PHA helps lift away dead skin cells and excess sebum – you can see them roll up before you rinse. "
     "Kojic acid and turmeric extract work alongside to help refresh the look of dull, uneven skin, while hyaluronic acid and ceramide NP support hydration, "
     "making it a smart choice for rough elbows and knees, bumpy arms and legs, and visible build-up.",
     [("Key Ingredients", ul(["<strong>Kojic acid + turmeric (Curcuma longa) root extract:</strong> help brighten the look of dull, uneven-looking skin.",
                              "<strong>BHA, LHA and PHA:</strong> salicylic acid, capryloyl salicylic acid and gluconolactone gently exfoliate dead skin and excess sebum.",
                              "<strong>Hyaluronic acid + ceramide NP:</strong> support hydration and the skin barrier.",
                              "<strong>Also contains:</strong> niacinamide, centella asiatica extract, panthenol and allantoin."])),
      ("How to Use", ul(["Shake well, then apply to dry skin on the body (not the face) and massage gently.",
                         "As dead skin starts to roll up, rinse off thoroughly with lukewarm water.",
                         "Follow with your usual body lotion or cream.",
                         "Avoid intimate, irritated or broken skin, and wait until skin is calm after shaving or waxing. For external use only; stop using if irritation occurs."]))],
     [("Brand", "Medicube"), ("Product Name", "Kojic Acid Turmeric Body Peel Shot"), ("Product Type", "Exfoliating body peel serum (rinse-off)"),
      ("Volume", "280ml / 9.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; body only"),
      ("Best For", "Rough, bumpy or dull skin on arms, legs, elbows and knees")],
     [("See it work", "dead skin visibly rolls away as you massage – satisfying and easy to rinse off."),
      ("Brighter-looking skin", "kojic acid and turmeric target the look of dullness and uneven tone."),
      ("Smooth without scrubbing", "chemical exfoliants do the work, so there are no gritty particles."),
      ("Hydrating support", "hyaluronic acid and ceramide help skin feel comfortable afterwards.")],
     [("Is it a scrub?", "Not a grainy one. It is a watery peel serum: BHA, LHA and PHA loosen dead skin, which rolls up as you massage and rinses away."),
      ("Can I use it on my face?", "No – it is made for the body. Keep it away from the face, intimate areas and irritated or freshly shaved skin."),
      ("Is it suitable for sensitive skin?", "Medicube lists it for all skin types, including sensitive, and says it is low-irritation tested and non-comedogenic. It does contain fragrance and essential oils, so stop using it if irritation occurs.")],
     "done",
     "EAN 8800289461408 = Dodoskin SKU ('medicube Kojic Acid Turmeric Body Peel Shot 280ml'); barcode search also hits YesStyle, Ulta, W Cosmetics AU. 280ml: Dodoskin + W Cosmetics (Ulta 9.46oz). BHA/LHA/PHA, kojic acid, turmeric, hyaluronic acid, ceramide NP, niacinamide, centella: official medicube.us + Ulta + Dodoskin + W Cosmetics. Use on dry skin, massage, rinse, moisturise (official + Ulta); body only (Dodoskin, W Cosmetics); warnings official + Ulta. All skin types (official + Dodoskin). Not fragrance-free (INCI). No frequency stated, clinical % not used. Unisex.")

write_outputs()
