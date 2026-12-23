import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d12"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
FL, FO, GP = "Flavia", "Franck Olivier", "Geparlys Parfums"

# ---------------------------------------------------------------- 1 Flavia The One EDP 100ml
frag(bc="6294015129076", vendor=FL, title="Flavia The One Eau de Parfum 100ml", gender="Men", size="100", price="28.49", qty=5,
     pyr=[("Top", "Cardamom, Lemon, Orange"), ("Heart", "Jasmine, Lily"), ("Base", "Vetiver, Sandalwood, Musk, Oakmoss")],
     family="Woody · Aromatic · Citrus", best_for="Everyday wear, the office and relaxed evenings – all year round",
     hook="A clean, woody-aromatic scent – zesty lemon and orange sharpened with cardamom, settling into vetiver and sandalwood.",
     opening="Flavia The One Eau de Parfum 100ml is a woody aromatic fragrance for men from the Flavia line by Sterling Perfumes. "
             "It opens bright and citrusy, with lemon and orange given a warm, spicy edge by cardamom. "
             "A soft floral heart of jasmine and lily follows, smoothing out the freshness without making it sweet. "
             "The drydown is earthy and grounded, built on vetiver, sandalwood, musk and oakmoss. "
             "As an eau de parfum, it gives the fresh opening a more lasting, woody trail.",
     love=[("Fresh but grown-up", "the citrus top is lively, while the oakmoss and vetiver base keep it polished and mature."),
           ("Works most days", "a versatile woody aromatic that suits the office, weekends and dinners out."),
           ("Generous 100ml", "a large bottle for a scent you can wear as an everyday signature."),
           ("Easy to give", "an approachable, crowd-pleasing style that makes a safe gift for him.")],
     faqs=[("What does Flavia The One smell like?", "Fresh citrus and cardamom first, then a light floral softness, drying down to a clean, earthy blend of vetiver, sandalwood and oakmoss."),
           ("Is it too floral for men?", "No. Jasmine and lily sit quietly in the heart; the overall character stays woody and aromatic, with the citrus and vetiver doing most of the talking."),
           ("Can women wear it as well?", "It is sold here as a men's fragrance, but several retailers describe it as unisex, so anyone who likes fresh woody scents can enjoy it.")],
     note="EAN 6294015129076 = Superdrug marketplace (FLAVIA The One EDP 100ml, Fragrance for Him). Notes = Superdrug + FragranceNet + Ferwer (identical pyramid). "
          "Woody aromatic = FragranceNet + Ferwer. Sterling Perfumes = Superdrug. Parfumo 'Dominant Collections The One' (2002, women) is a different, older product – not used. "
          "Gender: supplier Men kept; FragranceNet and Ferwer list it as unisex. EDP 100ml = all three.",
     seo_t="Flavia The One Eau de Parfum 100ml – Men's Woody Aromatic",
     seo_d="Shop Flavia The One 100ml Eau de Parfum for men. A fresh woody aromatic with lemon, cardamom, vetiver and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Citrus"], fr=["Woody", "Citrus"], pname="The One Eau de Parfum")

# ---------------------------------------------------------------- 2 Flavia Zolo EDP 100ml
frag(bc="6294015100174", vendor=FL, title="Flavia Zolo Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=1,
     pyr=[("Top", "Magnolia, Mandarin Orange, Orange, Peach"), ("Heart", "Carnation, Lily of the Valley, Rose, Tuberose, Ylang-Ylang"),
          ("Base", "Blackberry, Patchouli, Vanilla, Musk")],
     family="Floral · Fruity · Citrus", best_for="Daytime, brunches and evenings out – spring and summer especially",
     hook="A sunny, fruity floral – juicy peach and mandarin, a bouquet of rose and tuberose, and a soft vanilla-musk finish.",
     opening="Flavia Zolo Eau de Parfum 100ml is a feminine fruity floral for women from the Flavia line by Sterling Perfumes. "
             "It opens with a bright mix of magnolia, mandarin, orange and peach. "
             "The heart turns richly floral, with carnation, lily of the valley, rose, tuberose and ylang-ylang. "
             "It settles on blackberry, patchouli, vanilla and musk, giving the flowers a sweet, slightly dark and cosy finish. "
             "As an eau de parfum, it is made to last comfortably through the day.",
     love=[("Bright and cheerful", "citrus and peach give the opening a lively, feel-good lift."),
           ("A full floral heart", "white flowers and rose make it feel generous and feminine."),
           ("Soft, sweet drydown", "vanilla and musk keep it smooth and comforting as it wears."),
           ("Great value", "a 100ml eau de parfum that suits everyday wear and gifting alike.")],
     faqs=[("What does Flavia Zolo smell like?", "Fruity and floral: citrus and peach first, then a bouquet of rose, tuberose and ylang-ylang, finishing with a soft blend of vanilla, blackberry and musk."),
           ("Is Zolo very sweet?", "It has a sweet vanilla-and-fruit edge, but the citrus opening and patchouli in the base keep it balanced rather than sugary."),
           ("Is this the same as Zolo Man?", "No. This is the women's Zolo; Flavia also makes a separate Zolo Man eau de parfum for men.")],
     note="NEEDS REVIEW: notes conflict. Pyramid = TheScentBase + Matelier (identical, aggregator sites); Rackhams (UK retailer, 'Zolo Woman EDP 100ml') gives a different woody pyramid (bergamot, pepper / lavender, sage, patchouli / vetiver, musk) – possibly mixed up with Zolo Man. "
          "Cosmetify (women's, 100ml) lists only citrus, floral, woody, spicy accords, which fits the floral pyramid better. EAN 6294015100174 not found on any retailer page. Sterling Perfumes = Rackhams. Women = supplier + all sources. Please check the box notes.",
     seo_t="Flavia Zolo Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Flavia Zolo 100ml Eau de Parfum for women. A fruity floral with peach, mandarin, rose, tuberose and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Rose", "Vanilla"], pname="Zolo Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 3 Franck Olivier In Pink EDP 75ml
frag(bc="3516641525323", vendor=FO, title="Franck Olivier In Pink Eau de Parfum 75ml", gender="Women", size="75", price="23.99", qty=1,
     pyr=[("Top", "Lemon, Blackcurrant"), ("Heart", "Rose, Peach, Cyclamen, Lily"), ("Base", "Amber, Cedar, White Musk")],
     family="Floral · Fruity", best_for="Daytime, work and weekends – spring and summer especially",
     hook="A fresh, youthful fruity floral – zesty lemon and blackcurrant, soft rose and peach, and a clean white-musk finish.",
     opening="Franck Olivier In Pink Eau de Parfum 75ml is a delicately feminine fruity floral for women, launched in 2016 by the French fragrance house Franck Olivier. "
             "It opens crisp and sparkling with lemon and tangy blackcurrant. "
             "The heart is soft and pretty – rose and juicy peach with airy cyclamen and lily – which is where the 'pink' in the name comes through. "
             "It dries down to a light, clean base of amber, cedar and white musk. "
             "As an eau de parfum, it keeps its gentle floral glow for a good part of the day.",
     love=[("Light and pretty", "a fresh, modern floral that never feels heavy."),
           ("Fruit with a twist", "tart blackcurrant and lemon balance the softness of rose and peach."),
           ("Clean finish", "white musk and cedar leave a fresh, skin-close trail."),
           ("Affordable treat", "a well-priced eau de parfum that makes a sweet gift.")],
     faqs=[("What does Franck Olivier In Pink smell like?", "Bright citrus and blackcurrant first, then a soft heart of rose, peach and white flowers, settling into a clean amber, cedar and musk base."),
           ("Is In Pink suitable for everyday wear?", "Yes. Its fresh, light floral character suits the office, daytime and casual weekends."),
           ("Is it a sweet fragrance?", "It is fruity rather than sugary – the lemon and blackcurrant keep it fresh, and the musky base keeps it clean.")],
     note="Notes = FragranceX + ScentVerdict (lemon, blackcurrant / rose, peach, cyclamen, lily / amber, cedar, musk); Ferwer agrees except no peach. Origin words (Italian lemon, Moroccan rose – FragranceX only) left out. "
          "2016 = FragranceX + ScentVerdict. Fruity floral = ScentVerdict + Ferwer + FragranceX description. EDP 75ml for women = Notino UK + FragranceX + Ferwer. EAN 3516641525323 not found online (Franck Olivier 3516... prefix). No Safety Gate alert found. Women = supplier + sources.",
     seo_t="Franck Olivier In Pink Eau de Parfum 75ml – Women's Fruity Floral",
     seo_d="Shop Franck Olivier In Pink 75ml Eau de Parfum for women. A fresh fruity floral with lemon, blackcurrant, rose and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Fruity", "Floral", "Rose"], pname="In Pink Eau de Parfum")

# ---------------------------------------------------------------- 4 Franck Olivier Passion Extreme EDP 75ml
frag(bc="3516640725328", vendor=FO, title="Franck Olivier Passion Extreme Eau de Parfum 75ml", gender="Women", size="75", price="22.49", qty=3,
     pyr=[("Top", "Blackcurrant, Peach, Peach Blossom, Bergamot"), ("Heart", "Rose, Magnolia, Freesia, Lily of the Valley"),
          ("Base", "Musk, Vanilla, Sandalwood, Vetiver, Peru Balsam")],
     family="Floral · Oriental · Fruity", best_for="Dates, evenings and warm summer days",
     hook="A warm, juicy floral oriental – blackcurrant and peach, a heart of rose and magnolia, and a sensual vanilla-sandalwood base.",
     opening="Franck Olivier Passion Extreme Eau de Parfum 75ml is a sensual floral oriental for women, launched in 2007 as a richer take on Franck Olivier Passion. "
             "It opens with juicy blackcurrant, peach and peach blossom, brightened by bergamot. "
             "The heart is a romantic bouquet of rose, magnolia, freesia and lily of the valley. "
             "It dries down to a warm base of musk, vanilla, sandalwood, vetiver and Peru balsam – the balsam and vanilla are what make it more 'extreme', adding depth and warmth to the fruity florals. "
             "As an eau de parfum, it leaves a soft, lingering trail.",
     love=[("Fruity and romantic", "ripe peach and blackcurrant meet a soft bouquet of rose and magnolia."),
           ("Warm, sensual base", "vanilla, balsam and sandalwood give it a cosy, alluring finish."),
           ("Day into evening", "fresh enough for daytime, warm enough for a date night."),
           ("A lovely gift", "a feminine, easy-to-love scent at a friendly price.")],
     faqs=[("What does Passion Extreme smell like?", "Juicy blackcurrant and peach first, then a soft floral heart of rose and magnolia, drying down to warm vanilla, sandalwood and musk."),
           ("How is it different from Franck Olivier Passion?", "Passion Extreme is the warmer, more sensual version, with a richer vanilla, sandalwood and balsam base under the fruity florals."),
           ("When is it best to wear?", "It suits daytime in warm weather and also works for evenings and dates, thanks to its warm, musky base.")],
     note="Notes = TJ Hughes + FragranceNet (identical pyramid); Ferwer gives a shortened version that agrees (blackcurrant, peach / rose, magnolia / sandalwood, musk). 'Turkish' rose left out. "
          "2007 = TJ Hughes + FragranceNet. Floral oriental = TJ Hughes; amber-floral = Ferwer. EDP 75ml women = TJ Hughes + Ferwer + Notino UK. Stockfile also lists 3516642125324; neither EAN found online. 'Richer take on Passion' is a general inference from the name. "
          "Pink bottle with black lace (TJ Hughes only) left out. No Safety Gate alert found. Women = supplier + sources.",
     seo_t="Franck Olivier Passion Extreme Eau de Parfum 75ml – Women's Floral",
     seo_d="Shop Franck Olivier Passion Extreme 75ml Eau de Parfum for women. A warm floral oriental with peach, rose, vanilla and sandalwood. Free UK delivery.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Fruity", "Rose", "Vanilla"], pname="Passion Extreme Eau de Parfum")

# ---------------------------------------------------------------- 5 Geparlys Atelier des Reves L'Absolu EDP 90ml
frag(bc="3700134412775", vendor=GP, title="Geparlys Atelier des Rêves L'Absolu Eau de Parfum 90ml", gender="Unisex", size="90", price="29.99", qty=4,
     pyr=[],
     family="Citrus · Aquatic · Woody", best_for="Daytime, travel and warm-weather wear – spring and summer especially",
     hook="A fresh, breezy scent built on bright citrus, a clean aquatic accord and a smooth woody finish.",
     opening="Geparlys Atelier des Rêves L'Absolu Eau de Parfum 90ml is a unisex fragrance from the French house Geparlys Parfums. "
             "It is a fresh citrus-aquatic style: it opens with a lively citrus brightness, moves into a cool, watery aquatic heart, and settles on a soft woody base. "
             "The result is clean and easy to wear rather than heavy. "
             "As an eau de parfum, it gives the fresh character more staying power than a light cologne.",
     love=[("Clean and fresh", "a citrus-aquatic style that feels crisp and uncomplicated."),
           ("Easy to share", "a unisex scent that suits anyone who loves fresh fragrances."),
           ("Warm-weather favourite", "made for sunny days, holidays and time outdoors."),
           ("Good value", "a 90ml eau de parfum at an accessible price.")],
     faqs=[("What kind of scent is L'Absolu?", "A fresh one: citrus up front, a cool aquatic heart and a light woody finish – clean rather than sweet or heavy."),
           ("Is it for men or women?", "It is sold here as unisex. Its fresh citrus-aquatic style is easy for anyone to wear."),
           ("When should I wear it?", "It is at its best in the daytime and in warmer months, when fresh, airy scents feel most natural.")],
     note="NEEDS REVIEW: full notes not confirmed. Cosmetify lists 'Geparlys Atelier Des Reves L'Absolu Eau de Parfum 90ml' (men's) with citrus, woody, aqua notes only. "
          "ScentVerdict (2025, unisex) + Fraganty (unisex, aromatic aquatic) give a pyramid for 'Geparlys L'Absolu' (bergamot, lemon, apple / sea water, salt / cedar, musk, amber) but call it Eau de Toilette and do not mention Atelier des Rêves – "
          "may be a different version (Parfumo also lists L'Absolu Carbon and L'Absolu Vanille), so notes left out and description kept general (citrus/aquatic/woody = Cosmetify + ScentVerdict/Fraganty). "
          "EAN 3700134412775 not found online. Gender: supplier Unisex kept; Cosmetify says men. EDP 90ml = supplier + Cosmetify. Please check box notes and concentration.",
     seo_t="Geparlys Atelier des Rêves L'Absolu Eau de Parfum 90ml – Unisex Fresh",
     seo_d="Shop Geparlys Atelier des Rêves L'Absolu 90ml Eau de Parfum, a unisex fresh fragrance with citrus, aquatic and woody accords. Free UK delivery over £40.",
     of=["Citrus", "Aquatic", "Woody"], fr=["Citrus", "Aquatic", "Woody"], pname="Atelier des Rêves L'Absolu Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 Yes I Am The King EDT 100ml
frag(bc="3700134409829", vendor=GP, title="Geparlys Yes I Am The King Eau de Toilette 100ml", gender="Men", size="100", price="30.49", qty=4,
     pyr=[("Top", "Lemon, Bergamot"), ("Heart", "Cardamom"), ("Base", "Patchouli")],
     family="Aromatic · Spicy · Woody", best_for="Daytime, nights out and confident everyday wear – all year round",
     hook="A bold, confident men's scent – zesty lemon and bergamot, warm cardamom and an earthy patchouli finish.",
     opening="Geparlys Yes I Am The King Eau de Toilette 100ml is a spicy, woody aromatic fragrance for men, launched in 2018 by Geparlys Parfums. "
             "It opens fresh and energising with lemon and bergamot. "
             "Warm cardamom gives the heart its spicy, aromatic character, and the scent settles on earthy patchouli for a grounded, masculine finish. "
             "The name sets the tone: it is designed to feel bold and self-assured. "
             "As an eau de toilette, it is easy to wear by day and to refresh in the evening.",
     love=[("Confidence in a bottle", "a bold, charismatic scent made for men who like to be noticed."),
           ("Fresh meets spicy", "citrus brightness balanced by warm cardamom and earthy patchouli."),
           ("Day or night", "light enough for daytime, with enough spice for an evening out."),
           ("Striking gift", "the playful, crown-themed name makes it a fun present for him.")],
     faqs=[("What does Yes I Am The King smell like?", "Fresh citrus first, then warm cardamom spice, drying down to an earthy, woody patchouli base."),
           ("Is this the original Yes I Am The King?", "Yes – this is the original eau de toilette. Geparlys also makes flankers such as Le Parfum, Legend, Evolution, Nomade and Nuit d'Orient, which smell different."),
           ("Is it suitable for the office?", "Yes. As an eau de toilette with a fresh citrus opening it is easy to wear at work; apply a couple of sprays for a subtle effect.")],
     note="NEEDS REVIEW: concentration conflict – supplier form says Eau de Parfum but the supplier/stockfile name says Eau de Toilette; FragranceX + Nahdi + makeup.uk sell it as EDT 100ml, so EDT used. Please check the box. "
          "Pyramid = only notes/tiers FragranceX + Nahdi agree on (top lemon, bergamot; heart cardamom; base patchouli); makeup.uk (pepper/bergamot/ambergris) and Parfumo (vermouth, whiskey, leather – likely another version) differ; pepper, lavender, amber etc. left out. "
          "2018 = FragranceX + Parfumo. Aromatic spicy = Nahdi; woody aromatic = FragranceX; spicy woody = FragranceX description. EAN 3700134409829 not found online. Men = supplier + FragranceX/Nahdi (Parfumo says unisex).",
     seo_t="Geparlys Yes I Am The King Eau de Toilette 100ml – Men's Spicy",
     seo_d="Shop Geparlys Yes I Am The King 100ml Eau de Toilette for men. A bold aromatic spicy scent with lemon, bergamot and cardamom. Free UK delivery.",
     of=["Aromatic", "Spicy", "Woody"], fr=["Spicy", "Citrus", "Woody"], pname="Yes I Am The King Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 7 Yes I Am The King Evolution EDP 100ml
frag(bc="3700134412591", vendor=GP, title="Geparlys Yes I Am The King Evolution Eau de Parfum 100ml", gender="Men", size="100", price="30.49", qty=4,
     pyr=[("Top", "Blackcurrant, Bergamot, Mandarin"), ("Heart", "Cedarwood, Apple, Cashmere Wood"), ("Base", "Musk, Amber, Moss")],
     family="Woody · Fruity · Citrus", best_for="Everyday wear, the office and social evenings – spring to autumn",
     hook="A bright, fruity-woody take on the King – cassis and bergamot, crisp apple over cedar and cashmere wood, and a musky amber base.",
     opening="Geparlys Yes I Am The King Evolution Eau de Parfum 100ml is a fresh, fruity woody fragrance for men and a newer chapter in the Yes I Am The King line. "
             "It opens with sparkling blackcurrant, bergamot and mandarin. "
             "The heart pairs crisp apple with cedarwood and soft cashmere wood, so the scent grows deeper and more earthy as it develops. "
             "It dries down to musk, amber and moss for a smooth, warm finish. "
             "True to the name, it evolves from bright and juicy to grounded and woody on the skin.",
     love=[("Fresh, fruity energy", "cassis, citrus and apple give it a lively, modern feel."),
           ("Smooth woody heart", "cedar and cashmere wood add polish and depth."),
           ("Easy to wear", "versatile enough for the office, weekends and evenings out."),
           ("For fans of the King", "a fresher, fruitier alternative to the original Yes I Am The King.")],
     faqs=[("What does Yes I Am The King Evolution smell like?", "Juicy blackcurrant and citrus first, then crisp apple and smooth woods, finishing with warm musk, amber and moss."),
           ("How is Evolution different from the original?", "The original is spicier and more aromatic, while Evolution is a brighter fruity-woody scent built around cassis, apple and cashmere wood."),
           ("Is it a good office fragrance?", "Yes. Its fresh, fruity opening and smooth woods make it pleasant and inoffensive for daily wear at work.")],
     note="EAN 3700134412591 = Elryan (product code 3700134412591-…, Evolution EDP 100ml men) + Vanilla.sa (SKU 3700134412591, Évolution EDP 100ml). "
          "Notes = Cosmetify + Elryan + Vanilla.sa (identical; Vanilla says mandarin, Cosmetify/Elryan tangerine – mandarin used). Citrus/fruity/woody = Cosmetify + Vanilla.sa. "
          "Longevity hours (Vanilla.sa) left out. Men = supplier + Cosmetify + Vanilla (Elryan breadcrumb says unisex).",
     seo_t="Geparlys Yes I Am The King Evolution Eau de Parfum 100ml – Men's",
     seo_d="Shop Geparlys Yes I Am The King Evolution 100ml Eau de Parfum for men. A fruity woody scent with cassis, apple, cedar and musk. Free UK delivery.",
     of=["Woody", "Fruity", "Citrus"], fr=["Woody", "Fruity", "Citrus"], pname="Yes I Am The King Evolution Eau de Parfum")

# ---------------------------------------------------------------- 8 Yes I Am The King Nomade EDP 100ml
frag(bc="3700134412973", vendor=GP, title="Geparlys Yes I Am The King Nomade Eau de Parfum 100ml", gender="Men", size="100", price="30.49", qty=4,
     pyr=[],
     family="Woody · Oriental", best_for="Evenings and cooler months",
     hook="A warm, woody-oriental addition to the Yes I Am The King line, made for evenings and cooler days.",
     opening="Geparlys Yes I Am The King Nomade Eau de Parfum 100ml is a men's fragrance from the Yes I Am The King collection by Geparlys Parfums. "
             "It takes the line in a warmer, woody-oriental direction, with a richer and more opulent feel than the fresher flankers. "
             "As an eau de parfum, it is made for a lasting presence, and its warm character suits evenings and the cooler months best.",
     love=[("Warm and opulent", "a woody-oriental style for men who enjoy richer fragrances."),
           ("Part of a famous line", "a newer flanker in the popular Yes I Am The King collection."),
           ("Evening ready", "its warmth comes into its own on nights out and in cooler weather."),
           ("Collector's choice", "a great pick for anyone building a Yes I Am The King collection.")],
     faqs=[("What kind of scent is Nomade?", "A warm, woody-oriental fragrance – richer and deeper than the fresher Yes I Am The King flankers."),
           ("How is it different from the original Yes I Am The King?", "The original is a fresher, spicier aromatic; Nomade leans warmer and more oriental."),
           ("When is the best time to wear it?", "Evenings and cooler days, when warm, woody scents feel most comfortable.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources. Only Cosmetify (EDP 100ml, men's) gives notes (saffron, peony / leather, incense, sandalwood / oud, raspberry; woody, oriental, oud) – left out; description kept general (woody-oriental). "
          "Parfumo lists 'Yes I Am the King Nomade' as a new Geparlys release (no details). Vanilla.sa page (EDP 100ml) could not be loaded. EAN 3700134412973 not found online. Men = supplier + Cosmetify. Please check the box notes.",
     seo_t="Geparlys Yes I Am The King Nomade Eau de Parfum 100ml – Men's",
     seo_d="Shop Geparlys Yes I Am The King Nomade 100ml Eau de Parfum for men, a warm woody oriental fragrance for evenings and cooler days. Free UK delivery.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental"], pname="Yes I Am The King Nomade Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 9 Yes I Am The King Nuit d'Orient EDP 100ml
frag(bc="3700134412164", vendor=GP, title="Geparlys Yes I Am The King Nuit d'Orient Eau de Parfum 100ml", gender="Men", size="100", price="29.99", qty=4,
     pyr=[("Top", "Cardamom, Bergamot, Rose")],
     family="Oriental · Spicy · Woody", best_for="Evenings, special occasions and the colder months",
     hook="A warm, spiced evening scent – bergamot and cardamom with a touch of rose, deepening into rich woods and amber.",
     opening="Geparlys Yes I Am The King Nuit d'Orient Eau de Parfum 100ml is an oriental spicy fragrance for men from the Yes I Am The King collection. "
             "It opens with fresh bergamot, aromatic cardamom and a soft touch of rose. "
             "From there it turns warm and opulent, with spice, woods and amber taking over – this is where the 'Nuit d'Orient' (Oriental night) of the name comes through. "
             "As an eau de parfum, it is made for a lasting evening presence.",
     love=[("Made for the night", "a warm, opulent scent that comes alive after dark."),
           ("Spice with a soft side", "cardamom and bergamot meet a gentle hint of rose."),
           ("Rich, ambery depth", "woods and amber give it a luxurious, enveloping trail."),
           ("A bold gift", "a striking choice for men who love warm oriental fragrances.")],
     faqs=[("What does Nuit d'Orient smell like?", "Fresh bergamot and cardamom with a touch of rose at first, then a warm, spicy blend of woods and amber."),
           ("Is it suitable for daytime?", "It is warm and rich, so it is best in the evening or in cooler weather; in the daytime, one or two sprays is plenty."),
           ("How is it different from the original Yes I Am The King?", "The original is a fresher aromatic-spicy scent, while Nuit d'Orient is deeper and more oriental, with amber and woods.")],
     note="NEEDS REVIEW: only top notes confirmed. Top cardamom, bergamot, rose = Cosmetify (EDP Intense 100ml, men's) + Fraganty; heart/base (cashmere wood, nutmeg, cedar / sandalwood, amber, musk) from Fraganty only – left out. "
          "Woods + amber + spice in description = Cosmetify ('exotic spice, rich woods and amber'). Oriental spicy = Fraganty + Cosmetify (oriental, woody, spicy). "
          "EAN 3700134412164 = eCosmetics (Nuit d'Orient EDP 3.4oz, image file name). Cosmetify calls it 'Eau de Parfum Intense' – supplier EDP used. Parfumo lists it 'for women' (1889, clearly wrong data). Men = supplier + Cosmetify + eCosmetics.",
     seo_t="Geparlys Yes I Am The King Nuit d'Orient Eau de Parfum 100ml – Men's",
     seo_d="Shop Geparlys Yes I Am The King Nuit d'Orient 100ml Eau de Parfum for men. A warm oriental spicy scent with cardamom, bergamot, woods and amber.",
     of=["Oriental", "Spicy", "Woody"], fr=["Oriental", "Spicy", "Woody"], pname="Yes I Am The King Nuit d'Orient Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
