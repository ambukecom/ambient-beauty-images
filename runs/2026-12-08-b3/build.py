import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def ki(*pairs): return ("Key Ingredients", ul([f"<strong>{a}:</strong> {b}" for a, b in pairs]))
def scent(txt): return ("Scent", f"<p>{txt}</p>")
CREAM = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]})
MIST = ("body-mist", GPC["fragrance"])
def mmf(of, fr): return {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}
MIST_HOW = ("How to Use", ul(["Hold the bottle about 15–20cm away and mist over clean, dry skin.",
                              "Spritz after a shower for a soft all-over scent, and top up during the day whenever you like.",
                              "Avoid the eyes and broken or irritated skin. Keep away from flames and heat."]))
DEO = ("deodorant", GPC["personal-care"], {})
DEO_HOW = ("How to Use", ul(["Hold the can about 15cm from clean, dry skin and spray onto the underarms and body.",
                             "Re-apply during the day after sport or whenever you want to freshen up.",
                             "Avoid the eyes, face and broken skin. Use in a well-ventilated area and keep away from flames and heat."]))
HRX_NOTE = ("HRX fragrance range by Baccarose under licence from HRX (Hrithik Roshan), launched Dec 2022 – ANI press release (theprint.in) + mannpublications. "
            "Sold as 'Deodorant Body Spray'; no source says antiperspirant, gas-free, ingredients or hours, so none claimed. ")

# 1 Elizabeth Arden White Tea Wild Rose Body Cream 384g
item("0085805228484", "Elizabeth Arden White Tea Wild Rose Body Cream 384g", "Elizabeth Arden", "Women", "23.49", 2,
     "Body Cream", "384", "g", *CREAM,
     ["Elizabeth Arden", "Women", "Bath & Body", "Body Cream", "White Tea", "Floral", "Shea Butter"],
     ("Elizabeth Arden White Tea Wild Rose Body Cream 384g – Women's Floral",
      "Shop Elizabeth Arden White Tea Wild Rose Body Cream for women. A rich floral body cream with white tea, rose and peony. Free UK delivery over £40."),
     "A gentle rose garden after rain – airy white tea and pear blossom wrapped around rose and peony, in a rich, comforting body cream.",
     "Elizabeth Arden White Tea Wild Rose Body Cream 384g is a women's scented body cream from the White Tea collection, made to give skin intense, long-lasting moisture. "
     "The fragrance opens fresh and luminous with white tea, pear tree blossom and a tart touch of red currant, "
     "then blooms into the 'wild rose' of the name – rose with blush peony and a herbal hint of clary sage – so the rose feels natural and breezy rather than powdery. "
     "It settles on a soft, warm base of musk, tonka bean and amber that stays close to the skin. "
     "Shea butter and cocoa butter in the formula leave skin feeling soft and nourished.",
     [notes(("Top", "White Tea, Pear Tree Blossom, Red Currant, Palmarosa"), ("Heart", "Rose, Blush Peony, Clary Sage"),
            ("Base", "Musk, Mate Absolute, Tonka Bean, Amber")),
      ki(("Shea butter", "a rich butter that helps soften and comfort dry skin."),
         ("Cocoa seed butter", "adds a cushioning, nourishing feel."),
         ("Glycerin", "helps draw moisture into the skin."),
         ("Aloe leaf juice and white tea leaf extract", "light plant ingredients that round off the formula.")),
      ("How to Use", ul(["Smooth over the body daily, or whenever skin feels dry.",
                         "Use on its own or before the matching White Tea Wild Rose fragrance to layer the scent.",
                         "Use only as directed and avoid contact with the eyes."]))],
     [("Brand", "Elizabeth Arden"), ("Product Name", "White Tea Wild Rose Body Cream"), ("Product Type", "Scented body cream"),
      ("Size", "384g"), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry"),
      ("Fragrance Family", "Floral · Woody"), ("Best For", "Everyday body care with a soft rose scent; spring and all year round")],
     [("Rose made light", "white tea and pear blossom keep the rose fresh and modern, never heavy."),
      ("Long-lasting moisture", "a rich cream with shea and cocoa butter for skin that feels soft all day."),
      ("Perfect for layering", "wear it under the White Tea Wild Rose eau de toilette for a deeper, longer-lasting scent."),
      ("Pretty, practical gift", "a generous pot that suits anyone who loves a gentle floral.")],
     [("What does White Tea Wild Rose smell like?", "Fresh and softly romantic: the clean, airy feel of white tea and blossom first, then a natural, dewy rose with peony, finishing warm and musky."),
      ("Is it heavy or greasy?", "It is a rich cream made for intense moisture, but a little goes a long way. Smooth on a small amount and add more only to drier areas such as elbows and knees."),
      ("Is it the same as White Tea Pure Indulgence Body Cream?", "No. Pure Indulgence carries the original White Tea scent; this cream has the rosier White Tea Wild Rose fragrance.")],
     "needs-review",
     "EAN 085805228484 on Boozt ('White Tea Wild Rose Body Cream'). Name confirmed Boozt + Zalando + The Iconic. SIZE: supplier 384g; retailers list 400ml (Zalando, Boozt, Iconic) – 384g likely net weight but not verified: check box. 'Pure Indulgence' in name not confirmed, left out. Notes agreed Boozt (cream) + Ulta (WTWR EDT, same line); 'Bulgarian/Turkish rose' origins left out (1 source). Floral (Boozt) / woody floral (Ulta). Ingredients from INCI on Zalando + Boozt. Women. Taxonomy body lotion/moisturiser.")

# 2 Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml
item("0719346635059", "Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml", "Elizabeth Taylor", "Women", "15.49", 5,
     "Body Mist", "235", "ml", *MIST, mmf(["Floral", "Citrus"], ["Floral", "Citrus"]),
     ["Elizabeth Taylor", "Women", "Bath & Body", "Body Mist", "White Diamonds", "Floral", "Citrus"],
     ("Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml – Women's",
      "Shop Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml for women. A bright floral mist with neroli, gardenia, jasmine. Free UK delivery over £40."),
     "A lighter, sparkling take on a Hollywood classic – glowing neroli and gardenia over jasmine and rose, with a soft amber-musk finish.",
     "Elizabeth Taylor Sparkling White Diamonds Body Mist 235ml is a women's body mist in the scent of Sparkling White Diamonds, the 1999 flanker to Elizabeth Taylor's famous White Diamonds. "
     "Where the original is rich and opulent, this version is brighter: it opens with a shimmer of neroli, lily and creamy gardenia, "
     "moves into a heart of jasmine, narcissus and rose, and dries down to a smooth glow of amber, musk and soft woods. "
     "That 'sparkle' comes from the luminous citrus-floral start, which keeps a glamorous bouquet feeling fresh enough for daytime. "
     "As a mist it gives a gentle veil of scent you can spray generously and refresh through the day.",
     [notes(("Top", "Neroli, Lily, Gardenia"), ("Heart", "Jasmine, Narcissus, Rose"), ("Base", "Amber, Musk, Woods")), MIST_HOW],
     [("Brand", "Elizabeth Taylor"), ("Product Name", "Sparkling White Diamonds"), ("Product Type", "Body mist"),
      ("Volume", "235ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Citrus"),
      ("Best For", "Daytime glamour, office and weekends; spring and summer")],
     [("Classic glamour, lighter touch", "the White Diamonds spirit in a fresher, easier-to-wear form."),
      ("Spray-and-go freshness", "a light mist that is easy to apply all over and top up when you need a lift."),
      ("Great value bouquet", "a big 235ml bottle of an iconic floral at an everyday price."),
      ("A thoughtful gift", "ideal for anyone who loves White Diamonds but wants something brighter for daytime.")],
     [("How is it different from the original White Diamonds?", "The original is a rich, powdery floral. Sparkling White Diamonds is lighter and brighter, with a fresh neroli and gardenia opening that makes it feel more daytime."),
      ("When is the best time to wear it?", "It suits daytime best – work, lunches and warm-weather weekends – and is easy to re-spray in the evening for a soft refresh."),
      ("Can I spray it on my clothes or hair?", "A light mist on clothes or hair can help the scent linger, but test on an unseen area of delicate fabric first.")],
     "needs-review",
     "EAN 0719346635059 confirmed on eBay catalogue p/596838894 ('Body Mist 235ml'). Name/235ml Superdrug (features say 236ml; 8 fl oz eBay/FragranceX). 1999 (FragranceX, eBay, ScentAdvice). NOTES: pyramid agreed FragranceX + ScentAdvice, but Superdrug's mist page lists different notes (mandarin, neroli / lily, jasmine, tuberose / sandalwood, amber, patchouli, musk) – check box. Family floral-citrus. Women.")

# 3 FCUK Her Body Mist 250ml
item("0085715672964", "FCUK Her Body Mist 250ml", "FCUK", "Women", "13.99", 5,
     "Body Mist", "250", "ml", *MIST, mmf(["Floral", "Fruity", "Woody"], ["Floral", "Fruity", "Woody"]),
     ["FCUK", "Women", "Bath & Body", "Body Mist", "FCUK Her", "Fruity Floral", "Musky"],
     ("FCUK Her Body Mist 250ml – Women's Fruity Floral Body Mist",
      "Shop FCUK Her Body Mist 250ml for women. A playful fruity floral mist with jasmine over a soft cedar and sandalwood base. Free UK delivery over £40."),
     "Playful and pretty – a fruity-floral mist with jasmine at its heart and a soft, creamy woody finish.",
     "FCUK Her Body Mist 250ml is a women's body mist in the scent of FCUK Her, French Connection's signature fragrance for women. "
     "It opens bright and fruity, then turns floral with a heart built around jasmine, "
     "before drying down to a soft, woody-musky base of cedarwood and sandalwood that keeps it warm and easy to wear. "
     "The large bottle and light mist format make it a go-to for spraying on after a shower, before a night out or whenever you want a quick refresh.",
     [scent("Fruity-floral with a jasmine heart, settling onto soft cedarwood, sandalwood and musk."), MIST_HOW],
     [("Brand", "FCUK (French Connection)"), ("Product Name", "FCUK Her"), ("Product Type", "Body mist"),
      ("Volume", "250ml / 8.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Woody"),
      ("Best For", "Everyday wear, gym bag and nights out; all year round")],
     [("Easy everyday scent", "fruity, floral and soft – a mist you can wear anywhere without thinking twice."),
      ("Generous 250ml bottle", "plenty to spray freely from head to toe."),
      ("Fits in your routine", "light enough for the morning, easy to top up before going out."),
      ("A fun, affordable gift", "a cheerful choice for teens and fans of the FCUK Her perfume.")],
     [("What does FCUK Her smell like?", "Light and cheerful: a fruity, girly opening and a soft jasmine-floral heart, with a gentle woody-musky warmth underneath."),
      ("Is this the same scent as the FCUK Her perfume?", "It carries the FCUK Her name and scent family, in a lighter body mist format that is designed to be sprayed generously and re-applied."),
      ("How is a body mist different from an eau de toilette?", "A body mist is lighter, so the scent is softer and fades sooner. It is perfect for an all-over freshness that you top up during the day.")],
     "needs-review",
     "Supplier name 'FCUK Body Mist 250ml' is generic: EAN 0085715672964 = 'FCUK Her Body Mist 250ml' on OnBuy (p106516773, p185493758 UPC) and Superdrug mp-00116970 ('FCUK Body Mist 250ml', women, no longer online); Cosmetify 'Fcuk Her Body Mist'. Title uses 'FCUK Her'. NOTES NOT CONFIRMED (OnBuy mist vs Parfumo FCUK Her overlap only jasmine, cedar, sandalwood) – no pyramid, kept general. Family fruity/floral/woody/musk (Cosmetify + OnBuy). Women.")

# 4 FCUK Connect Her Body Mist 250ml
item("0085715674043", "FCUK Connect Her Body Mist 250ml", "FCUK", "Women", "14.49", 5,
     "Body Mist", "250", "ml", *MIST, mmf(["Floral", "Fruity", "Musky"], ["Floral", "Fruity"]),
     ["FCUK", "Women", "Bath & Body", "Body Mist", "Connect", "Fruity Floral", "Musky"],
     ("FCUK Connect Her Body Mist 250ml – Women's Fruity Floral Mist",
      "Shop FCUK Connect Her Body Mist 250ml for women. A bright, fruity floral everyday mist with a soft musky finish, in a big 250ml bottle. Free UK delivery."),
     "Bright, fruity and floral with a clean musky glow – an easy-going mist made for every day.",
     "FCUK Connect Her Body Mist 250ml is a women's body mist from French Connection's Connect line, which also has a men's counterpart, Connect Him. "
     "It starts with a sparkling, fruity-citrus lift, opens into a fresh bouquet of white flowers, "
     "and settles on a soft, clean musk that keeps the scent close and comforting. "
     "It is a friendly, easy-going scent rather than a loud one, so it suits everyday wear. "
     "Its light mist format is made for spraying freely and topping up whenever you want.",
     [scent("Fruity and citrusy to start, with a fresh floral heart and a soft, clean musky base."), MIST_HOW],
     [("Brand", "FCUK (French Connection)"), ("Product Name", "Connect Her"), ("Product Type", "Body mist"),
      ("Volume", "250ml / 8.4 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"),
      ("Best For", "School, work, gym and weekends; spring and summer")],
     [("Bright and wearable", "a cheerful fruity floral that suits almost any day."),
      ("Light, refreshing mist", "spray it all over after a shower or straight from your bag."),
      ("Matches the Connect perfume", "a lighter way to enjoy the Connect Her scent family."),
      ("Gift for him and her", "pair it with something from Connect Him for a couple's present.")],
     [("What does Connect Her smell like?", "Fresh and happy: juicy fruit and a little citrus at first, then soft white flowers, finishing with a clean, cosy musk."),
      ("Is it a good first fragrance for a teenager?", "It can be. It is a light, fruity floral mist that is easy to re-apply, so it suits someone trying out fragrance for the first time."),
      ("Is there a men's version?", "Yes. FCUK Connect also comes for men as Connect Him, so the two make a nice matching gift.")],
     "needs-review",
     "Name/250ml: Superdrug mp-00136889, McGrocer, Cosmetify (women). EAN 0085715674043 NOT found online – name/size match only. Notes on Superdrug + McGrocer identical (McGrocer copied – not independent) and Connect Her EDT notes differ (Fragrance Direct) – no pyramid, kept general fruity floral musky (Cosmetify citrus/fruity/floral/musk consistent). Connect Him exists (Shopify has FCUK Him Connect EDT). Women.")

# 5 Guess Seductive Noir Women Body Mist 125ml
item("0085715323491", "Guess Seductive Noir Women Body Mist 125ml", "Guess", "Women", "15.99", 5,
     "Body Mist", "125", "ml", *MIST, mmf(["Floral", "Oriental"], ["Floral", "Vanilla"]),
     ["Guess", "Women", "Bath & Body", "Body Mist", "Seductive Noir", "Floral", "Amber"],
     ("Guess Seductive Noir Women Body Mist 125ml – Women's Amber Floral",
      "Shop Guess Seductive Noir Women Body Mist 125ml. A sensual amber floral mist with bergamot, peony, jasmine, iris and vanilla. Free UK delivery over £40."),
     "Dark, soft and seductive – peony and jasmine sambac wrapped in creamy vanilla and suede.",
     "Guess Seductive Noir Women Body Mist 125ml is a women's body mist in the scent of Seductive Noir, the 2019 evening-mood fragrance from Guess. "
     "It opens with a fresh glint of bergamot, peony and sage, then deepens into a heart of jasmine sambac, iris and lily of the valley. "
     "The 'noir' comes through in the dry-down, where vanilla, vetiver and soft suede give the flowers a smoky, sensual depth. "
     "In a light mist, that mood becomes easy to wear: spray it on before going out and top it up whenever you like.",
     [notes(("Top", "Bergamot, Peony, Sage"), ("Heart", "Jasmine Sambac, Iris, Lily of the Valley"), ("Base", "Vanilla, Vetiver, Suede")), MIST_HOW],
     [("Brand", "Guess"), ("Product Name", "Seductive Noir Women"), ("Product Type", "Body mist"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Amber · Sweet"),
      ("Best For", "Evenings, dates and nights out; autumn and winter")],
     [("Evening mood in a mist", "a darker, sensual floral that feels dressed-up without being heavy."),
      ("Soft vanilla-suede finish", "a warm, skin-close dry-down that is easy to love."),
      ("Handy 125ml size", "slim enough for your handbag for a refresh before going out."),
      ("Gift-ready", "a lovely present for anyone who wears the Seductive Noir perfume.")],
     [("What does Seductive Noir smell like?", "Like a black-dress evening: fresh bergamot and peony first, then smooth jasmine and iris, melting into creamy vanilla and soft suede."),
      ("Is it a day or a night scent?", "It leans towards evenings thanks to its vanilla and suede base, but as a mist it is light enough to wear in the daytime too."),
      ("Is there a men's Seductive Noir?", "Yes. Guess makes Seductive Noir Homme for men; this mist is the women's version.")],
     "done",
     "125ml confirmed Cosmetify ('Seductive Noir Fragrance Mist') + Ferwer ('Seductive Noir Women Body Spray' 125/250ml); Notino 'scented body spray'. EAN 0085715323491 NOT found online (250ml EAN 0085715320261 on Rossmann – same Guess sequence). Notes agreed Parfumo + Beauty Bay + Cosmetify (mist) + Ferwer; origins (Haitian, pallida) left out. Amber floral (Beauty Bay), sweet floral oriental (Parfumo). 2019 (Parfumo). Women (Cosmetify lists unisex – outlier).")

# 6 HRX Charge Deodorant Body Spray 250ml
item("8901027701067", "HRX Charge Deodorant Body Spray 250ml", "HRX", "Men", "14.99", 4,
     "Deodorant Spray", "250", "ml", *DEO,
     ["HRX", "Men", "Bath & Body", "Deodorant", "Body Spray", "Aquatic", "Hrithik Roshan"],
     ("HRX Charge Deodorant Body Spray 250ml – Men's Aquatic Deodorant",
      "Shop HRX Charge Deodorant Body Spray 250ml for men. A fresh aquatic body spray with bergamot, mint and lime from Hrithik Roshan's HRX. Free UK delivery."),
     "A cool, energising splash of aquatic freshness – bergamot, mint and lime over a soft woody-musky trail.",
     "HRX Charge Deodorant Body Spray 250ml is a men's deodorant body spray from HRX, the active lifestyle brand of actor Hrithik Roshan. "
     "True to the name, Charge is built to wake you up: it opens with a burst of bergamot, cool mint and zesty lime, "
     "then moves into a fresh aquatic character before settling on a softer woody, musky finish. "
     "It is an easy way to feel fresh before training, after a shower or on the way out.",
     [notes(("Top", "Bergamot, Mint, Lime")), DEO_HOW],
     [("Brand", "HRX (by Hrithik Roshan)"), ("Product Name", "Charge"), ("Product Type", "Deodorant body spray"),
      ("Volume", "250ml"), ("Gender", "Men"), ("Fragrance Family", "Aquatic · Fresh"),
      ("Best For", "Gym, sport and everyday freshness; spring and summer")],
     [("Instant energy", "a minty, citrusy blast that feels like a cold splash of water."),
      ("Big 250ml can", "plenty for daily all-over use."),
      ("Made for active days", "from a brand built around fitness – easy to keep in your gym bag."),
      ("Pairs with its siblings", "part of the HRX men's line-up with Edge, Escape and Extreme.")],
     [("What does HRX Charge smell like?", "Cool and fresh: bergamot, mint and lime up front, with an aquatic feel and a soft, clean woody-musky finish."),
      ("Is it an antiperspirant?", "No. It is a deodorant body spray for freshness and fragrance; it is not described as an antiperspirant."),
      ("Who is behind HRX?", "HRX is the fitness and lifestyle brand founded by Bollywood actor Hrithik Roshan; this fragrance range is made under licence.")],
     "needs-review",
     HRX_NOTE + "Charge 250ml: press release + Netmeds + Cosmetify; Tata CLiQ 3-pack. EAN 8901027701067 NOT found online. Aquatic + top bergamot/mint/lime agreed press release + Netmeds (Netmeds text likely copied – not fully independent). Other notes (guaiac, lavender, rose, musk, tonka, moss) disagree on tier – only Top shown. Supplier name 'Deodorant 250ml' – title adds 'Body Spray' as sold. Men.")

# 7 HRX Edge Deodorant Body Spray 250ml
item("8901027701050", "HRX Edge Deodorant Body Spray 250ml", "HRX", "Men", "14.99", 4,
     "Deodorant Spray", "250", "ml", *DEO,
     ["HRX", "Men", "Bath & Body", "Deodorant", "Body Spray", "Aromatic Woody", "Hrithik Roshan"],
     ("HRX Edge Deodorant Body Spray 250ml – Men's Aromatic Woody",
      "Shop HRX Edge Deodorant Body Spray 250ml for men. A sharp aromatic woody body spray with pink pepper, clary sage, patchouli and cacao. Free UK delivery."),
     "Sharp and modern – spicy pink pepper and clary sage over a smooth, dark base of ambroxan, patchouli and cacao.",
     "HRX Edge Deodorant Body Spray 250ml is a men's deodorant body spray from Hrithik Roshan's HRX, with an aromatic-woody scent. "
     "It opens with a spicy crackle of pink pepper and herbal clary sage that gives it its edge, "
     "then deepens as the warm base comes through: ambroxan, akigalawood, patchouli leaf and a dark, slightly gourmand hint of cacao pod. "
     "The result is a confident, grown-up scent in an easy everyday spray.",
     [notes(("Top", "Pink Pepper, Clary Sage"), ("Base", "Ambroxan, Akigalawood, Patchouli Leaf, Cacao Pod")), DEO_HOW],
     [("Brand", "HRX (by Hrithik Roshan)"), ("Product Name", "Edge"), ("Product Type", "Deodorant body spray"),
      ("Volume", "250ml"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Woody · Spicy"),
      ("Best For", "Work, evenings and everyday wear; autumn and winter")],
     [("Spice with depth", "a peppery start and a smooth woody base make it feel more like a fragrance than a basic deodorant."),
      ("Polished everyday scent", "sharp enough for the office, warm enough for an evening out."),
      ("Big 250ml can", "a generous size for your daily spray."),
      ("A smart, affordable gift", "an easy present for fans of HRX or of warm woody scents.")],
     [("What does HRX Edge smell like?", "Spicy and woody: fresh pink pepper and sage on top, then a warm, dark trail of patchouli, woods and a hint of cacao."),
      ("Is it more of a day or evening scent?", "Its warm woody base makes it a great pick for evenings and cooler months, but it is not heavy, so it works in the day too."),
      ("How does it compare with HRX Charge?", "Charge is cool, minty and aquatic; Edge is warmer and spicier, with a darker woody finish.")],
     "done",
     HRX_NOTE + "EAN 8901027701050 matched on Galaxus.fr ('HRX Edge Deodorant 250ml Spray'; its descriptive text unreliable – not used). Name/250ml press release + Netmeds + Cosmetify. Aromatic-woody + notes press release + Netmeds (2 pages); top pink pepper/clary sage from Netmeds, base from both; bergamot, vetiver, leather untiered – left out; origins dropped. Men.")

# 8 HRX Escape Deodorant Body Spray 250ml
item("8901027701043", "HRX Escape Deodorant Body Spray 250ml", "HRX", "Men", "14.99", 5,
     "Deodorant Spray", "250", "ml", *DEO,
     ["HRX", "Men", "Bath & Body", "Deodorant", "Body Spray", "Citrus Aquatic", "Hrithik Roshan"],
     ("HRX Escape Deodorant Body Spray 250ml – Men's Citrus Aquatic",
      "Shop HRX Escape Deodorant Body Spray 250ml for men. A bright citrus aquatic body spray for all-day freshness from Hrithik Roshan's HRX. Free UK delivery."),
     "A breath of open air – bright citrus and a cool aquatic freshness that feels like a weekend away.",
     "HRX Escape Deodorant Body Spray 250ml is a men's deodorant body spray from HRX, the fitness and lifestyle brand of Hrithik Roshan. "
     "Escape is a citrus aquatic scent: it starts zesty and sunlit, then opens up into a clean, watery freshness, "
     "with a gentle, soft finish that keeps it easy to wear. "
     "Just as the name suggests, it is made to feel like a quick getaway – a burst of fresh air at the start of the day or after a workout.",
     [scent("Citrus aquatic: zesty and bright at first, with a cool, clean watery freshness."), DEO_HOW],
     [("Brand", "HRX (by Hrithik Roshan)"), ("Product Name", "Escape"), ("Product Type", "Deodorant body spray"),
      ("Volume", "250ml"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aquatic · Fresh"),
      ("Best For", "Daily wear, sport and holidays; spring and summer")],
     [("Fresh-air feeling", "a clean citrus aquatic that lifts your mood in seconds."),
      ("For every day", "light and versatile enough to use every morning."),
      ("Gym-bag essential", "a big 250ml can to freshen up after training."),
      ("Part of the HRX family", "one of four men's scents alongside Charge, Edge and Extreme.")],
     [("What does HRX Escape smell like?", "Bright and breezy: juicy citrus over a cool, watery freshness – a clean, outdoorsy smell."),
      ("Is it good for hot weather?", "Yes. Light citrus aquatic scents like this are at their best in warm weather and after exercise."),
      ("Can I use it all over?", "Yes. It is a body spray, so you can use it on the underarms, chest and body.")],
     "needs-review",
     HRX_NOTE + "EAN 8901027701043 matched on Welzo. Name/250ml Myntra, Tata CLiQ, Amazon UK title, Welzo. 'Citrus aquatic' agreed press release + Welzo. Full note list only in press release (1 source) – not listed, kept general. Welzo: all-day freshness, daily wear. Men.")

# 9 HRX Extreme Deodorant Body Spray 250ml
item("8901027701036", "HRX Extreme Deodorant Body Spray 250ml", "HRX", "Men", "14.99", 5,
     "Deodorant Spray", "250", "ml", *DEO,
     ["HRX", "Men", "Bath & Body", "Deodorant", "Body Spray", "Marine Woody", "Hrithik Roshan"],
     ("HRX Extreme Deodorant Body Spray 250ml – Men's Marine Woody",
      "Shop HRX Extreme Deodorant Body Spray 250ml for men. A marine woody body spray with grapefruit, mandarin, bay leaf, ambergris. Free UK delivery over £40."),
     "Salt air meets smoky woods – marine notes and grapefruit over bay leaf, ambergris and guaiac wood.",
     "HRX Extreme Deodorant Body Spray 250ml is a men's deodorant body spray from Hrithik Roshan's HRX, with a bold marine-woody scent. "
     "It opens with a fresh sea-spray accord, sharpened by grapefruit and mandarin orange, "
     "then a heart of jasmine and aromatic bay leaf adds texture. "
     "The 'extreme' part arrives in the dry-down, where ambergris, guaiac wood, oak moss and patchouli give it a smoky, rugged depth.",
     [notes(("Top", "Marine Notes, Grapefruit, Mandarin Orange"), ("Heart", "Jasmine, Bay Leaf"),
            ("Base", "Ambergris, Guaiac Wood, Oak Moss, Patchouli")), DEO_HOW],
     [("Brand", "HRX (by Hrithik Roshan)"), ("Product Name", "Extreme"), ("Product Type", "Deodorant body spray"),
      ("Volume", "250ml"), ("Gender", "Men"), ("Fragrance Family", "Aquatic · Woody"),
      ("Best For", "Sport, outdoor days and evenings; all year round")],
     [("Fresh start, rugged finish", "sea-fresh citrus that turns smoky and woody as it settles."),
      ("Confidence in a can", "a bold scent designed to make you feel ready for anything."),
      ("Everyday 250ml size", "plenty for daily use at home or in the gym."),
      ("Great value", "a characterful fragrance profile at an everyday price.")],
     [("What does HRX Extreme smell like?", "Fresh and rugged: a salty marine opening with grapefruit and mandarin, then bay leaf, and a smoky woody base of ambergris and guaiac wood."),
      ("Is it a strong scent?", "It has a deeper, smokier woody dry-down than the fresher Charge and Escape, but as a body spray it is still lighter than a perfume."),
      ("Can I wear it every day?", "Yes. It is made for daily use – spray on after your shower and top up after the gym.")],
     "done",
     HRX_NOTE + "Name/250ml press release + Netmeds (2 pages, MRP Rs 449) + Cosmetify. EAN 8901027701036 NOT found online. Marine-woody + tiered notes agreed press release + Netmeds (Netmeds may copy release). Not the 2026 PCA 'Xtreme'. Cosmetify sweat claim not used. Men.")

# 10 HRX Impact Deodorant Body Spray 150ml
item("8901027701029", "HRX Impact Deodorant Body Spray 150ml", "HRX", "Women", "13.99", 5,
     "Deodorant Spray", "150", "ml", *DEO,
     ["HRX", "Women", "Bath & Body", "Deodorant", "Body Spray", "Floral Woody", "Hrithik Roshan"],
     ("HRX Impact Deodorant Body Spray 150ml – Women's Floral Woody",
      "Shop HRX Impact Deodorant Body Spray 150ml for women. A fresh floral body spray with a warm woody base, sized for your bag or gym kit. Free UK delivery."),
     "Fresh, floral and confident – a bright bouquet that settles on a warm, woody base.",
     "HRX Impact Deodorant Body Spray 150ml is a women's deodorant body spray from HRX, the active lifestyle brand of Hrithik Roshan. "
     "Impact is a floral scent with real presence: it starts fresh and bright, blooms into a clean floral heart, "
     "and finishes on a warm, earthy-woody base that gives it more depth than a typical body spray. "
     "The compact 150ml can is easy to carry in your bag or gym kit for a quick refresh.",
     [scent("Fresh and floral, settling onto a warm, earthy-woody base."), DEO_HOW],
     [("Brand", "HRX (by Hrithik Roshan)"), ("Product Name", "Impact for Women"), ("Product Type", "Deodorant body spray"),
      ("Volume", "150ml"), ("Gender", "Women"), ("Fragrance Family", "Floral · Woody"),
      ("Best For", "Gym, work and everyday freshness; all year round")],
     [("Bright with depth", "fresh florals backed by a warm woody finish."),
      ("Bag-friendly size", "the 150ml can slips easily into a handbag or gym kit."),
      ("Made for active days", "from Hrithik Roshan's fitness-led HRX brand."),
      ("Easy everyday pick", "a fresh, feminine scent for daily use.")],
     [("What does HRX Impact smell like?", "Fresh and floral at first, with a warm, slightly earthy woody base that keeps it grounded."),
      ("Is HRX Impact for women?", "Yes. Impact is one of the two HRX women's body sprays, alongside Power."),
      ("Is it an antiperspirant?", "No. It is a deodorant body spray for freshness and fragrance, not an antiperspirant.")],
     "needs-review",
     HRX_NOTE + "Women confirmed by all sources (press release women's range: Impact + Power, 150ml). Name/150ml press release, SSBeauty, Cosmetify, eBay. EAN: indirect match only (SSBeauty code A23HRX701029) – check box. Supplier name 'Deodorant 150ml Body' = truncated 'Deodorant Body Spray 150ml'. Scent: press release citrus-floral, SSBeauty 'floral, earthy & woody' – agree only on floral + woody base; detailed notes single source, kept general.")

write_outputs()
