import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MAKER = ("Maker: sold under the Orchid brand; Welzo describes Orchid as a family-owned Gulf fragrance house (est. 1987) and Parfumo lists the "
         "Orchid range under Gulf Orchid, so the maker is probably Gulf Orchid (UAE) – vendor kept as 'Orchid' per run instruction. ")

def frag(**k):
    k["note"] = MAKER + k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Modena Sicilia 85ml (Women)
frag(bc="3534886810363", vendor=V, title="Orchid Modena Sicilia Eau de Parfum 85ml", gender="Women", size="85", price="26.99", qty=5,
     pyr=[], family="Floral · Fresh", best_for="Daytime and everyday wear, with enough presence for evenings – spring and summer especially",
     hook="A sunny, Sicily-inspired floral for women – bright, fresh and feminine, from the Orchid Modena collection.",
     opening="Orchid Modena Sicilia Eau de Parfum 85ml is a women's fragrance from Orchid's Italian-themed Modena line, named after the Mediterranean island of Sicily. "
             "It is a fresh, floral scent that opens with a bright, airy lift before settling into a soft and graceful floral character. "
             "The dry-down is gentle and polished rather than heavy, keeping the mood light and easy to wear. "
             "As an eau de parfum, it has a lasting but not overpowering presence on the skin.",
     love=[("Mediterranean mood", "a fresh, holiday-bright floral that brings a little Sicilian sunshine to everyday wear."),
           ("Easy from day to night", "soft enough for the office, with enough character for an evening out."),
           ("Generous 85ml", "a full-size eau de parfum at a very approachable price."),
           ("A lovely gift", "an elegant bottle that makes a thoughtful present for anyone who loves fresh florals.")],
     faqs=[("What kind of scent is Modena Sicilia?", "It is a fresh, feminine floral – bright at first and softly floral as it settles, without heavy or smoky notes."),
           ("What is the Modena collection?", "Modena is Orchid's women's line with Italian-inspired names such as Sicilia, Venezia and Sardinia, each with its own character."),
           ("Is Modena Sicilia suitable for everyday wear?", "Yes. Its fresh floral style is easy to wear every day, and the eau de parfum strength gives it good staying power.")],
     status="needs-review",
     note="Identity/size/EDP/women = Rackhams (Orchid Modena Sicilia Per Donne EDP 85ml, two listings) + Cosmetify (85ml, women's). No EAN match found online; barcode 3534886810363 has a French prefix unlike the other Orchid items (6291105). "
          "Notes NOT confirmed: only Rackhams gives a pyramid (lemon, bergamot / orchid, jasmine, rose / cedarwood, patchouli, vanilla); Cosmetify lists only floral, fresh, oriental; a second Rackhams listing says amber family. "
          "Notes section left out, general floral/fresh wording used (floral = both; fresh = Cosmetify, citrus-bright = Rackhams). ",
     seo_t="Orchid Modena Sicilia Eau de Parfum 85ml – Women's Fresh Floral",
     seo_d="Shop Orchid Modena Sicilia 85ml Eau de Parfum for women. A fresh, Sicily-inspired floral that is easy to wear every day. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Modena Sicilia Eau de Parfum")

# ---------------------------------------------------------------- 2 Modena Venezia 85ml (Women)
frag(bc="3534886810356", vendor=V, title="Orchid Modena Venezia Eau de Parfum 85ml", gender="Women", size="85", price="26.99", qty=5,
     pyr=[], family="Floral · Woody", best_for="Elegant daytime wear moving into evenings – all year round",
     hook="A romantic, Venice-inspired women's floral with a soft woody warmth, from Orchid's Modena line.",
     opening="Orchid Modena Venezia Eau de Parfum 85ml is a women's fragrance inspired by the romance of Venice, part of Orchid's Italian-named Modena collection. "
             "It is built around a refined floral heart, wrapped in a smooth, gently woody warmth that gives it a more grown-up, evening-friendly feel than a purely fresh floral. "
             "The result is balanced and elegant, made to carry you from daytime into the evening. "
             "As an eau de parfum, it is designed for lasting wear.",
     love=[("Quietly romantic", "a soft, elegant floral with a warm undertone that feels made for dinners and special plans."),
           ("Balanced character", "neither too sweet nor too sharp – an easy, refined signature."),
           ("Day-to-evening", "polished enough for work and warm enough for a night out."),
           ("Great value 85ml", "a full-size eau de parfum that is easy to gift.")],
     faqs=[("What does Modena Venezia smell like?", "A refined floral softened by a gentle woody warmth – elegant and romantic rather than sharp or sugary."),
           ("How is Venezia different from Modena Sicilia?", "Sicilia is the fresher, brighter of the two, while Venezia leans warmer and more romantic, with a woody touch under its florals."),
           ("Is it the same as 'Modena Veneza'?", "Some retailers spell the name 'Veneza'. It is the same Orchid Modena women's eau de parfum in 85ml.")],
     status="needs-review",
     note="Identity/size/EDP/women = Rackhams + Cosmetify (both spell it 'Modena Veneza Per Donne', 85ml EDP; supplier spells 'Venezia' – kept supplier spelling, FAQ mentions 'Veneza'). No EAN match found online; barcode has French prefix 3534886. "
          "Notes NOT confirmed: only Rackhams gives a pyramid (bergamot, lemon, pink pepper / rose, ylang-ylang, jasmine / benzoin, vanilla, sandalwood; 'citrus, floral, warm oriental'); Cosmetify gives only floral, woody. "
          "Notes section left out; floral = both, woody = Cosmetify + sandalwood in Rackhams. ",
     seo_t="Orchid Modena Venezia Eau de Parfum 85ml – Women's Floral Woody",
     seo_d="Shop Orchid Modena Venezia 85ml Eau de Parfum for women. A romantic, Venice-inspired floral with a soft woody warmth. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Modena Venezia Eau de Parfum")

# ---------------------------------------------------------------- 3 Oceania Aqua 100ml (Unisex)
frag(bc="6291105873802", vendor=V, title="Orchid Oceania Aqua The Collection Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Marine Notes, Citrus"), ("Heart", "White Florals"), ("Base", "Driftwood, Musk, Amber")],
     family="Aquatic · Floral · Woody", best_for="Daytime, holidays and warm weather – spring and summer especially",
     hook="A clean, ocean-fresh scent – cool marine notes and citrus over white florals and sun-bleached driftwood.",
     opening="Orchid Oceania Aqua The Collection Eau de Parfum 100ml is a unisex aquatic fragrance from Orchid's The Collection range, created to capture the clarity and energy of the sea. "
             "It opens with a cool splash of marine notes brightened by citrus. "
             "The heart turns softer and airier with white florals and breezy accords, before drying down to driftwood, musk and a subtle touch of amber. "
             "The 'Aqua' in the name comes through in that crisp, watery freshness that stays clean from start to finish.",
     love=[("Instant freshness", "a crisp, sea-air feel that is perfect for hot days and after a shower."),
           ("Shareable", "a clean unisex scent that suits anyone who likes fresh, uncomplicated fragrances."),
           ("Soft woody finish", "driftwood and musk keep it from feeling thin, so it lingers gently."),
           ("Holiday-ready", "a 100ml bottle that is easy to reach for all summer long.")],
     faqs=[("Is Oceania Aqua a sweet fragrance?", "No. It is a clean aquatic scent – marine and citrus on top, softened by white florals and a light woody-musky base, with only a subtle hint of amber."),
           ("When is the best time to wear it?", "It shines in spring and summer, on holiday and for daytime wear, but its clean character also works year-round for the office."),
           ("Can both men and women wear it?", "Yes. It is a unisex fragrance, and its fresh marine style is easy for anyone to wear.")],
     note="EAN 6291105873802 = Welzo (GTIN, Oceania Aqua The Collection EDP 100ml). 100ml EDP = TJ Hughes + Rackhams + Welzo. "
          "Notes = TJ Hughes + Rackhams (identical wording – probably shared supplier copy): marine notes, citrus / white florals, breezy accords / driftwood, musk, amber. "
          "Aquatic = TJH + Rackhams + Welzo ('floral aquatic'); woody/floral = Rackhams scent spec. Unisex = supplier + Rackhams (Centrepoint lists it under women). ",
     seo_t="Orchid Oceania Aqua The Collection Eau de Parfum 100ml – Aquatic",
     seo_d="Shop Orchid Oceania Aqua 100ml Eau de Parfum, unisex. A clean aquatic scent with marine notes, white florals and driftwood. Free UK delivery over £40.",
     of=["Aquatic", "Floral", "Woody"], fr=["Aquatic", "Fresh", "Citrus"], pname="Oceania Aqua The Collection Eau de Parfum")

# ---------------------------------------------------------------- 4 Opulent 100ml (Unisex)
frag(bc="6291105874151", vendor=V, title="Orchid Opulent Eau de Parfum 100ml", gender="Unisex", size="100", price="24.49", qty=5,
     pyr=[("Heart", "Rose, Jasmine")],
     family="Floral · Amber", best_for="Evenings, celebrations and special occasions – autumn and winter especially",
     hook="A rich, indulgent floral built around a heart of rose and jasmine, with a warm, lingering finish.",
     opening="Orchid Opulent Eau de Parfum 100ml is a unisex fragrance that lives up to its name with a lavish, floral-led character. "
             "It opens softly before blooming into a generous heart of rose and jasmine, the centre of the composition. "
             "From there it settles into a warm, smooth base that gives the florals depth and a refined, long-lasting trail. "
             "The 'Opulent' comes through in that full, enveloping feel – a scent made to be noticed rather than whispered.",
     love=[("Lavish florals", "rose and jasmine give it a rich, luxurious centre."),
           ("Made for occasions", "a statement scent for evenings, weddings and celebrations."),
           ("For anyone", "a unisex fragrance for confident wearers who enjoy full-bodied florals."),
           ("Big 100ml bottle", "plenty to enjoy, and a generous gift.")],
     faqs=[("What does Orchid Opulent smell like?", "Rich and floral, centred on rose and jasmine, with a warm, smooth finish that gives it depth and presence."),
           ("Is Opulent a light or a strong fragrance?", "It is on the richer side – a full, luxurious floral eau de parfum that suits evenings and special occasions best."),
           ("Is it the same as Lattafa Opulent Oud?", "No. This is Orchid Opulent, a different fragrance from a different house.")],
     status="needs-review",
     note="EAN 6291105874151 = Welzo (GTIN, Orchid Opulent EDP 100ml). 100ml EDP = TJ Hughes + Splash + Welzo + Cosmetify. "
          "Notes conflict: TJ Hughes plum, pink pepper, bergamot / tuberose, jasmine, rose / sandalwood, tonka, vanilla; Splash floral soft notes / rose, jasmine petals, ylang-ylang / amber, orchid accord. "
          "Only heart rose + jasmine agreed – shown as the only tier. Floral = TJH + Splash + Welzo + Cosmetify; amber family = Splash (TJH warm vanilla/tonka). "
          "Gender conflict: Splash unisex, Welzo women, Cosmetify men – kept supplier Unisex. ",
     seo_t="Orchid Opulent Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop Orchid Opulent 100ml Eau de Parfum, unisex. A rich, indulgent floral with a heart of rose and jasmine and a warm finish. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Rose", "Jasmine"], pname="Opulent Eau de Parfum")

# ---------------------------------------------------------------- 5 Pina Colada 100ml (Unisex)
frag(bc="6291105875066", vendor=V, title="Orchid Pina Colada Eau de Parfum 100ml", gender="Unisex", size="100", price="30.99", qty=5,
     pyr=[], family="Fruity · Floral", best_for="Summer days, holidays and relaxed weekends",
     hook="A playful, holiday-mood fragrance named after the classic tropical cocktail, from Orchid's Scentology range.",
     opening="Orchid Pina Colada Eau de Parfum 100ml is a unisex fragrance from Orchid's Scentology line, inspired by the famous rum, pineapple and coconut cocktail. "
             "It is a fruity, sunny scent with a soft floral side, designed to bring a carefree, beach-holiday feeling to everyday wear. "
             "As it settles, it becomes smoother and more rounded on the skin. "
             "As an eau de parfum, it is made to last well through the day.",
     love=[("Holiday in a bottle", "a fun, sunny scent that instantly puts you in a vacation mood."),
           ("Fruity and cheerful", "a light-hearted fragrance for anyone who loves playful, juicy scents."),
           ("Unisex appeal", "easy to share and to wear on relaxed days."),
           ("A fun gift", "a characterful pick for friends who love tropical, summery perfumes.")],
     faqs=[("Does it smell exactly like a piña colada drink?", "It is inspired by the cocktail and has a fruity, tropical, holiday character, but it is a perfume rather than a literal food scent."),
           ("What is Scentology?", "Scentology is the Orchid range this fragrance belongs to; retailers list it as Orchid Pina Colada Scentology Eau de Parfum."),
           ("When should I wear Pina Colada?", "It is at its best in warm weather – summer days, holidays, pool parties and relaxed weekends.")],
     status="needs-review",
     note="Identity/100ml EDP = Splash (Orchid Pina Colada Scentology EDP 100ml) + Rackhams ('The Fusion Scentology Pina Colada' EDP 100ml unisex) + Parfumo (Gulf Orchid Piña Colada EDP). No EAN match found. "
          "Notes conflict: Splash pineapple, coconut, mandarin / lily of the valley, rose, violet / musk, vanilla, ambergris; Parfumo rose, davana only; Rackhams lists cognac/cinnamon/date/oud-style notes (looks like wrong copy). "
          "Notes section left out; fruity = Splash ('fruity & citrus') + name; floral via rose (Splash + Parfumo). Cocktail ingredients mentioned only as the drink, not as notes. "
          "Gender: Rackhams + Parfumo unisex, Splash women – kept supplier Unisex. Note Gulf Orchid also sells a different 'Musk Collection Piña Colada' (Notino) – not this item. ",
     seo_t="Orchid Pina Colada Eau de Parfum 100ml – Unisex Fruity",
     seo_d="Shop Orchid Pina Colada 100ml Eau de Parfum, unisex. A playful, fruity holiday scent inspired by the tropical cocktail. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral"], pname="Pina Colada Eau de Parfum")

# ---------------------------------------------------------------- 6 Revolt 100ml (Unisex)
frag(bc="6291105874380", vendor=V, title="Orchid Revolt Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Blood Orange, Ginger, Black Pepper"), ("Heart", "Leather, Rose, Cinnamon"), ("Base", "Smoke, Vetiver, Dark Woods")],
     family="Spicy · Leather · Woody", best_for="Evenings, nights out and statement days – autumn and winter especially",
     hook="A bold, rule-breaking scent – blood orange and black pepper, a leather-and-rose heart and a smoky, dark-wood finish.",
     opening="Orchid Revolt Eau de Parfum 100ml is a unisex fragrance built on contrasts: sharp and smooth, bright and dark. "
             "It opens with a zesty, fiery burst of blood orange, ginger and black pepper. "
             "The heart turns richer and more daring, with leather and rose warmed by cinnamon. "
             "It dries down to smoke, vetiver and dark woods – the 'Revolt' in the name shows in this smouldering, unconventional finish that refuses to play safe.",
     love=[("Bold and different", "a characterful scent for anyone who wants to stand out from the crowd."),
           ("Spice meets smoke", "a brisk, fiery opening that deepens into a dark, smoky trail."),
           ("Evening energy", "made for nights out, events and days when you want to make a statement."),
           ("Unisex statement", "a confident fragrance that suits any wearer with an adventurous streak.")],
     faqs=[("What does Orchid Revolt smell like?", "Spicy and bright at first, with blood orange, ginger and black pepper, then leathery and rosy, finishing smoky and woody with vetiver."),
           ("Is Revolt suitable for daytime?", "It is a bold, smoky scent best suited to evenings and cooler weather, though a light application can work for a statement day."),
           ("Is it more masculine or feminine?", "It is sold as unisex. The leather, smoke and spice give it a darker edge, while the rose heart keeps it balanced.")],
     note="EAN 6291105874380 = Welzo (GTIN, Orchid Revolt EDP 100ml). 100ml EDP = TJ Hughes + Rackhams + Welzo + Cosmetify. "
          "Notes = TJ Hughes + Rackhams (identical pyramid, probably shared supplier copy). Welzo/Cosmetify give only floral, woody, fresh (Cosmetify wrongly says 'by Oriflame'). "
          "Family spicy/leather/woody from the agreed notes + Rackhams (vetiver, orange, rose; 'bright spice with smoky depth'). Evening use = TJH + Rackhams. "
          "Unisex = supplier + Rackhams (Cosmetify men's). ",
     seo_t="Orchid Revolt Eau de Parfum 100ml – Unisex Spicy Leather",
     seo_d="Shop Orchid Revolt 100ml Eau de Parfum, unisex. A bold spicy scent with blood orange, leather, rose and smoky vetiver. Free UK delivery over £40.",
     of=["Spicy", "Leather", "Woody"], fr=["Spicy", "Woody", "Citrus"], pname="Revolt Eau de Parfum")

# ---------------------------------------------------------------- 7 Rotana Al Fatenah 100ml (Unisex)
frag(bc="6291105874014", vendor=V, title="Orchid Rotana Al Fatenah Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Citrus · Floral · Woody", best_for="Daytime and evening wear, from work to special occasions – all year round",
     hook="An elegant Arabian-style eau de parfum – a bright citrus opening, a floral heart and a warm, woody finish.",
     opening="Orchid Rotana Al Fatenah Eau de Parfum 100ml is a unisex fragrance from the Rotana line, balancing elegance with a modern feel. "
             "It opens with a refreshing citrus brightness before a soft floral heart comes through. "
             "As it dries down, it becomes warmer and woodier, giving the composition depth and a smooth, lasting trail. "
             "As an eau de parfum, it is made to carry you comfortably from day into evening.",
     love=[("Bright to warm", "a fresh citrus start that deepens into a cosy woody finish."),
           ("Versatile", "elegant enough for special occasions, easy enough for everyday wear."),
           ("Arabian-style character", "part of the Rotana collection of Middle Eastern-inspired perfumes."),
           ("Gift-worthy", "a 100ml eau de parfum that makes a generous present.")],
     faqs=[("What kind of fragrance is Al Fatenah?", "A citrus-floral scent with a warm, woody base – fresh at first, then softer and richer as it wears."),
           ("Who is Al Fatenah for?", "It is sold here as unisex. Some retailers market it to women and others to men, which reflects its balanced, wearable character."),
           ("Is it part of a collection?", "Yes. It belongs to the Rotana line, alongside fragrances such as Al Ghaliah and Areej Gold.")],
     status="needs-review",
     note="EAN 6291105874014 = Welzo (GTIN, 'Rotana Al Eau de Parfum 100ml', variant Fatenah). 100ml EDP = Splash + Welzo + Cosmetify. "
          "Notes NOT confirmed: only Splash gives a pyramid (mint leaves, white peach, plum, neroli / rose, jasmine, frangipani / vanilla, sandalwood, amber, musk); Welzo citrus / floral / warm woody; Cosmetify citrus, floral, spicy, oud. "
          "Notes section left out; citrus + floral = Welzo + Cosmetify (+ Splash neroli/florals); woody = Welzo + Splash sandalwood. "
          "Gender conflict: Splash women, Cosmetify men – kept supplier Unisex. Rotana line shares the Orchid barcode prefix 6291105. ",
     seo_t="Orchid Rotana Al Fatenah Eau de Parfum 100ml – Unisex Citrus Floral",
     seo_d="Shop Orchid Rotana Al Fatenah 100ml Eau de Parfum, unisex. An elegant Arabian-style citrus floral with a warm woody finish. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Woody"], fr=["Citrus", "Floral", "Woody"], pname="Rotana Al Fatenah Eau de Parfum")

# ---------------------------------------------------------------- 8 Rotana Al Ghaliah 100ml (Unisex)
frag(bc="6291105874205", vendor=V, title="Orchid Rotana Al Ghaliah Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Oriental · Floral · Woody", best_for="Evenings and cooler weather, and special occasions – autumn and winter especially",
     hook="A warm, oriental-style eau de parfum from the Rotana line – rich, refined and softly floral with a woody depth.",
     opening="Orchid Rotana Al Ghaliah Eau de Parfum 100ml is a unisex fragrance that brings together classic oriental richness and a modern, wearable feel. "
             "Florals give it a graceful side, while a woody, musky warmth builds as it develops on the skin. "
             "The dry-down is deep and enveloping, in the tradition of Arabian perfumery. "
             "As an eau de parfum, it is made for a lasting, noticeable presence.",
     love=[("Arabian warmth", "a rich oriental character inspired by Middle Eastern perfume traditions."),
           ("Refined depth", "florals and woods together give it a polished, grown-up feel."),
           ("Cold-weather favourite", "especially comforting on autumn and winter evenings."),
           ("A gift with presence", "a 100ml bottle for anyone who loves warm, rich scents.")],
     faqs=[("What does Al Ghaliah smell like?", "Warm and oriental, with a floral side and a woody, musky depth – rich but refined."),
           ("How does it differ from Al Fatenah?", "Al Fatenah is the brighter, citrus-led of the two, while Al Ghaliah is warmer and more oriental in character."),
           ("Is Al Ghaliah suitable for daytime?", "It is richest in the evening and in cooler months, but a light application works well for daytime too.")],
     status="needs-review",
     note="Identity/100ml EDP = Rackhams (Rotana Al Ghaliah EDP 100ml unisex) + Cosmetify (100ml) + Welzo ('Rotana Al EDP 100ml' Ghaliah variant). No exact EAN match found. "
          "Notes NOT confirmed: only Rackhams gives a pyramid (bergamot, pink pepper, saffron / rose, jasmine, orris / oud, amber, patchouli); Cosmetify floral, woody, oriental, musk. "
          "Notes section left out; oriental = Rackhams + Cosmetify; floral = Cosmetify + Rackhams rose/jasmine; woody = Cosmetify + Rackhams oud/patchouli. Evenings/cooler weather = Rackhams. "
          "Gender: Rackhams unisex, Cosmetify men's – kept supplier Unisex. ",
     seo_t="Orchid Rotana Al Ghaliah Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Orchid Rotana Al Ghaliah 100ml Eau de Parfum, unisex. A warm, refined oriental fragrance with florals and woody depth. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Oriental", "Floral", "Woody"], pname="Rotana Al Ghaliah Eau de Parfum")

# ---------------------------------------------------------------- 9 Rotana Areej Gold 100ml (Unisex)
frag(bc="6291105873994", vendor=V, title="Orchid Rotana Areej Gold Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Oriental · Floral · Woody", best_for="Evenings out and special occasions, as well as relaxed daily wear – autumn and winter especially",
     hook="A warm, golden oriental from the Rotana line – sophisticated, softly floral and smooth with woody depth.",
     opening="Orchid Rotana Areej Gold Eau de Parfum 100ml is a unisex fragrance with a warm, sophisticated character. "
             "It begins with a lively, inviting lift, then reveals a floral-woody heart. "
             "It settles into a smooth, warm base that gives it depth and lasting appeal. "
             "Its 'Gold' name suits that glowing, rich finish – a fragrance with warmth rather than sharpness.",
     love=[("Golden warmth", "a smooth, glowing scent that feels rich and comforting."),
           ("Easy sophistication", "polished enough for evenings, relaxed enough for casual days."),
           ("Shareable", "a unisex oriental that suits anyone who enjoys warm fragrances."),
           ("Twin to Silver", "pair it with Rotana Areej Silver for a gold-and-silver gift idea.")],
     faqs=[("What does Areej Gold smell like?", "Warm and sophisticated – a lively start, a floral-woody heart and a smooth, warm finish."),
           ("Is it also called Aneej Gold?", "Some retailers list it as 'Rotana Aneej Gold'. It is the same 100ml Rotana eau de parfum."),
           ("How does it compare with Areej Silver?", "They are companion fragrances in the Rotana line; Gold is the warm, golden-toned one of the pair.")],
     status="needs-review",
     note="EAN 6291105873994 = Welzo (GTIN, 'Rotana Aneej Gold EDP 100ml', variants Gold/Silver). 100ml EDP = Splash ('Rotana Black Areej Gold' EDP 100ml unisex) + Welzo + Cosmetify ('Aneej Gold' 100ml). Name spelled Areej/Aneej across sources – kept supplier 'Areej'. "
          "Notes NOT confirmed: Splash cinnamon, nutmeg, bergamot / dates, praline, tuberose (base repeats heart – copy error); Welzo citrus / floral-woody / amber, musk; Cosmetify floral, woody, oriental. "
          "Notes section left out; floral + woody = Welzo + Cosmetify; warm/oriental = Splash ('warm & spicy') + Cosmetify; amber/musk base = Welzo only (not used). "
          "Gender: Splash unisex, Cosmetify men's – kept supplier Unisex. ",
     seo_t="Orchid Rotana Areej Gold Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Orchid Rotana Areej Gold 100ml Eau de Parfum, unisex. A warm, sophisticated oriental with a floral-woody heart. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Oriental", "Floral", "Woody"], pname="Rotana Areej Gold Eau de Parfum")

# ---------------------------------------------------------------- 10 Rotana Areej Silver 100ml (Unisex)
frag(bc="6291105874007", vendor=V, title="Orchid Rotana Areej Silver Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Woody · Amber · Spicy", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A smooth, woody-amber eau de parfum from the Rotana line, with a warm and spicy character.",
     opening="Orchid Rotana Areej Silver Eau de Parfum 100ml is a unisex fragrance and the companion to Areej Gold in the Rotana collection. "
             "It has a warm, woody character with a spicy edge, giving it a confident, grown-up feel. "
             "As it develops, it settles into a smooth amber warmth that lingers softly on the skin. "
             "As an eau de parfum, it is made for lasting, evening-ready wear.",
     love=[("Warm and woody", "a smooth, ambery scent with a gently spicy edge."),
           ("Evening presence", "a confident fragrance for nights out and cooler days."),
           ("Silver to Gold's warmth", "the woodier counterpart to Rotana Areej Gold."),
           ("Generous 100ml", "a full-size eau de parfum that makes an easy gift.")],
     faqs=[("What does Areej Silver smell like?", "Warm, woody and ambery with a spicy edge – smooth rather than sharp."),
           ("Is Areej Silver for men or women?", "It is sold here as unisex; retailers differ, with some listing it for men and others for women."),
           ("Is it the same as 'Aneej Silver'?", "Some retailers spell it 'Aneej Silver'. It is the same 100ml Rotana eau de parfum.")],
     status="needs-review",
     note="Identity/100ml EDP = Rackhams ('Rotana Aneej Silver EDP 100ml for him', description says 'Areej Silver Pour Homme') + Centrepoint (Rotana Areej Silver EDP) + Welzo (Aneej page, Silver variant). No exact EAN match found. "
          "Notes NOT confirmed: only Rackhams gives notes (cardamom, cinnamon, citrus, saffron / black oud, sandalwood, leather, cashmere wood / tonka, amber, patchouli, toffee); Welzo Aneej page is generic (citrus / floral-woody / amber, musk). "
          "Notes section left out; woody + amber = Rackhams + Welzo; spicy = Rackhams only. Gender conflict: Rackhams men, Centrepoint women – kept supplier Unisex. Possible confusion with Lattafa Al Areeq Silver (different product). ",
     seo_t="Orchid Rotana Areej Silver Eau de Parfum 100ml – Unisex Woody Amber",
     seo_d="Shop Orchid Rotana Areej Silver 100ml Eau de Parfum, unisex. A smooth, warm woody-amber fragrance with a spicy edge. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Oriental"], fr=["Woody", "Spicy", "Oriental"], pname="Rotana Areej Silver Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e09")
