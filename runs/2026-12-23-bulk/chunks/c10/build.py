import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
LF = "Le Falconé"

# ---------------------------------------------------------------- 1 Kylie Minogue Darling EDP 75ml
frag(bc="0810023671664", vendor="Kylie Minogue", title="Kylie Minogue Darling Eau de Parfum 75ml", gender="Women", size="75", price="22.49", qty=5,
     pyr=[("Top", "Passion Fruit, Freesia, Lychee"), ("Heart", "Lily, Boronia"), ("Base", "Sandalwood, Amber Wood, Vanilla")],
     family="Floral · Fruity", best_for="Daytime, weekends and nights out – spring and summer especially",
     hook="A playful, pretty floral – juicy passion fruit and lychee, a soft lily heart and a warm vanilla-sandalwood glow.",
     opening="Kylie Minogue Darling Eau de Parfum 75ml is a fruity floral fragrance for women, a modern reworking of Kylie's original Darling by Firmenich perfumer Ilias Ermenidis. "
             "It opens bright and juicy with passion fruit and lychee, lifted by airy freesia. "
             "The heart turns softly floral with lily and boronia, a sweet, delicate bloom that keeps the scent light and feminine. "
             "It dries down to a smooth, warm base of sandalwood, amber wood and vanilla, giving the flowers a cosy, skin-close finish. "
             "As an eau de parfum, it is made to last longer than a light body mist or cologne.",
     love=[("Fun and feminine", "a cheerful fruity floral that feels effortless to wear every day."),
           ("Warm, smooth finish", "vanilla and woods round off the fruit and flowers so it never turns sharp."),
           ("Pink, lace-detailed bottle", "a shimmering pink bottle with a lace-textured cap that nods to the original design."),
           ("Easy to gift", "a 75ml size that makes a lovely present for any Kylie fan.")],
     faqs=[("Is this the same as the original Kylie Darling?", "It is a reworked, modern version of the original Darling, created by perfumer Ilias Ermenidis with a fruity-floral opening and a warm woody-vanilla base."),
           ("How is Darling different from Disco Darling?", "They are separate fragrances in Kylie's range. Darling is the soft fruity floral with lily and vanilla, while Disco Darling is its own scent with a different character and bottle."),
           ("Is it a heavy fragrance?", "No. It is bright and floral at first and settles into a soft, warm finish, so it suits daytime as well as evenings out.")],
     note="EAN 0810023671664 = The Perfume Shop (Darling EDP 75ml, 16080EDPJU) + Superdrug (Darling 75ml, 834373). Notes = TPS + Superdrug (identical pyramid). "
          "Floral = TPS + Superdrug (Superdrug adds fruity). Perfumer Ilias Ermenidis reworking the original = TPS + Superdrug (sites spell 'Eremendis'; standard spelling used). "
          "Bottle (pink, lace-textured cap) = TPS only, kept general. Launch year 2021 / vegan = TPS only – left out. Both retailers show it unavailable online. Women = supplier + sources.",
     seo_t="Kylie Minogue Darling Eau de Parfum 75ml – Women's Fruity Floral",
     seo_d="Shop Kylie Minogue Darling 75ml Eau de Parfum for women. A playful fruity floral with passion fruit, lily and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Vanilla", "Sandalwood"], pname="Darling Eau de Parfum")

# ---------------------------------------------------------------- 2 Lacoste Original EDP 60ml
frag(bc="3386460149976", vendor="Lacoste", title="Lacoste Original Eau de Parfum 60ml", gender="Men", size="60", price="34.99", qty=5,
     pyr=[("Top", "Bergamot, Pink Pepper"), ("Heart", "Lavender, Clary Sage"), ("Base", "Sandalwood, Patchouli, Amber, Tonka Bean")],
     family="Fougère · Woody · Aromatic", best_for="Office, everyday and evenings – autumn, winter and spring",
     hook="A confident woody fougère – zesty bergamot and pink pepper, aromatic lavender and a creamy sandalwood-tonka finish.",
     opening="Lacoste Original Eau de Parfum 60ml is a woody fougère for men, launched by Lacoste in 2024 with a bottle that nods to the house's very first fragrance from 1984. "
             "It opens with fresh bergamot and a lively spark of pink pepper. "
             "The heart is classic fougère territory: lavender and clary sage bring an aromatic, clean-shaven elegance. "
             "It dries down on creamy sandalwood with patchouli, amber and tonka bean, giving the freshness a warm, modern depth. "
             "As an eau de parfum, it has more presence and staying power than a light eau de toilette.",
     love=[("A modern classic", "the traditional lavender fougère updated with spice and creamy woods."),
           ("Polished every day", "fresh enough for the office, warm enough to take into the evening."),
           ("Heritage bottle", "green and white with black and silver details, inspired by Lacoste's 1984 fragrance."),
           ("Easy 60ml size", "a smart, giftable bottle for anyone who loves clean, masculine scents.")],
     faqs=[("What kind of fragrance is Lacoste Original?", "It is a woody fougère: fresh citrus and pepper up top, aromatic lavender and clary sage in the heart, and a warm, creamy base of sandalwood and tonka bean."),
           ("Is it the same as Lacoste Original Parfum?", "No. This is the Eau de Parfum. Lacoste also makes a separate Original Parfum, which is a different concentration."),
           ("Is it a good office fragrance?", "Yes. Its clean lavender and soft woods feel smart and approachable, so it works well for daytime and work, as well as evenings.")],
     note="EAN 3386460149976 = The Perfume Shop (Original EDP, 75390EDPJU, 60ml/100ml); stockfile also lists 3386460165976. Notes = TPS + lacoste.com launch page (bergamot, pink pepper / lavender, clary sage / sandalwood, tonka, patchouli, amber); "
          "cardamom = lacoste.com only – left out. Fougère woody = lacoste.com + TPS. Launch 2024 = lacoste.com (TPS says 2014 – wrong, 2024 used). Bottle green & white with black/silver, nod to 1984 = lacoste.com + TPS (colours). "
          "60ml = TPS + lacoste.com + Lookfantastic. Perfumer not named. Men = supplier + sources.",
     seo_t="Lacoste Original Eau de Parfum 60ml – Men's Woody Fougère",
     seo_d="Shop Lacoste Original 60ml Eau de Parfum for men. A modern woody fougère with bergamot, lavender, sandalwood and tonka bean. Free UK delivery over £40.",
     of=["Fougere", "Woody", "Aromatic"], fr=["Lavender", "Woody", "Sandalwood", "Citrus"], pname="Original Eau de Parfum")

# ---------------------------------------------------------------- 3 Lacoste Red EDT 75ml
frag(bc="3386460149327", vendor="Lacoste", title="Lacoste Red Eau de Toilette 75ml", gender="Men", size="75", price="31.99", qty=5,
     pyr=[("Top", "Green Apple"), ("Heart", "Pine, Jasmine"), ("Base", "Patchouli, Woody Notes")],
     family="Fougère · Fruity · Woody", best_for="Daytime, sport and casual weekends – spring and summer especially",
     hook="A fresh, energetic men's scent – tangy green apple and crisp pine over a warm patchouli-wood base.",
     opening="Lacoste Red Eau de Toilette 75ml is a fruity fougère for men, first launched in 2004 and made for an energetic, outgoing wearer. "
             "It opens with a tangy burst of green apple that gives it an instantly lively, sporty character. "
             "The heart brings crisp pine with a touch of jasmine, keeping the freshness clean and slightly green. "
             "It settles on a masculine base of patchouli and woods that gives the energy some warmth and grounding. "
             "As an eau de toilette, it is light and easy to wear through the day.",
     love=[("Bright and energising", "the crunchy green apple opening feels like an instant wake-up."),
           ("Sporty, casual character", "an easy fragrance for the gym bag, weekends and daytime."),
           ("Bold red design", "a sleek bottle with the Lacoste crocodile engraved in the glass, in bright red packaging."),
           ("Popular gift choice", "a fresh, crowd-pleasing scent that suits most men.")],
     faqs=[("What does Lacoste Red smell like?", "Fresh and fruity at first, with tangy green apple, then green and slightly aromatic with pine, before settling into a warm, woody patchouli finish."),
           ("Is Lacoste Red good for summer?", "Yes. It is a light, energetic eau de toilette that is at its best in warmer weather and for active, daytime wear."),
           ("What size is this bottle?", "This is the 75ml Eau de Toilette. Lacoste Red is also sold in a larger 125ml bottle.")],
     note="Stockfile EANs 3386460149327 + 3616302931835 – not found on a retailer page (TPS lists 3386460149310 / 3616302931781 for its 75/125ml listing); identity (Red EDT 75ml) clear from supplier name. "
          "Notes: sources disagree on tiers – Lookfantastic (green apple, maclura / jasmine, cedar leaves / precious wood, patchouli), TPS (apple, cedarwood / pine, jasmine / patchouli, vetiver), lacoste.com (green apple, pine, patchouli, woody base). "
          "Shown only notes ≥2 agree on: apple, jasmine, pine (TPS + lacoste.com), patchouli, woods; cedar placed differently so folded into 'woody notes'. Fougère fruity = lacoste.com + TPS; woody = LF. "
          "2004 = TPS + Parfumo listing title. Crocodile engraved bottle = lacoste.com + TPS; red pack = TPS. Men = supplier + sources.",
     seo_t="Lacoste Red Eau de Toilette 75ml – Men's Fresh Fruity Fougère",
     seo_d="Shop Lacoste Red 75ml Eau de Toilette for men. A fresh, energetic fruity fougère with green apple, pine and patchouli. Free UK delivery over £40.",
     of=["Fougere", "Fruity", "Woody"], fr=["Fruity", "Fresh", "Woody"], pname="Red Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Lamborghini Millennials Dinamico EDT 125ml
frag(bc="0810876038126", vendor="Lamborghini", title="Lamborghini Millennials Dinamico Eau de Toilette 125ml", gender="Men", size="125", price="21.99", qty=1,
     pyr=[("Top", "Ozonic Notes, Apple, Grapefruit, Lemon, Lime"), ("Heart", "Water Lily, Bay Leaf, Tobacco, Cashmere Wood, Rose"),
          ("Base", "Ambergris, Oakmoss, Sandalwood, Musk")],
     family="Aromatic · Fruity · Fresh", best_for="Daytime, work and active days – spring and summer especially",
     hook="A high-energy men's fresh scent – airy ozonic citrus and apple, a bay-leaf and tobacco heart, and a smooth sandalwood-musk base.",
     opening="Lamborghini Millennials Dinamico Eau de Toilette 125ml is an aromatic, fruity fragrance for men from the Tonino Lamborghini Millennials line, launched in 2021. "
             "It opens with a cool, airy rush of ozonic notes, crisp apple and zesty grapefruit, lemon and lime. "
             "The heart is more textured, mixing watery lily and aromatic bay leaf with a touch of tobacco, cashmere wood and rose. "
             "It dries down on ambergris, oakmoss, sandalwood and musk – a smooth, slightly mossy finish that matches the dynamic, forward-moving feel of the name. "
             "As an eau de toilette, it is light and fresh for everyday wear.",
     love=[("Built for movement", "a lively, energising scent that suits busy days and warm weather."),
           ("Fresh with depth", "tobacco, woods and oakmoss stop the citrus from feeling thin."),
           ("Big 125ml bottle", "plenty to spray generously as an everyday fragrance."),
           ("Great-value gift", "a car-inspired name and style that appeals to Lamborghini fans.")],
     faqs=[("What does Millennials Dinamico smell like?", "Clean and energetic: an ozonic citrus-and-apple opening, a slightly aromatic heart with bay leaf and a hint of tobacco, and a soft woody-musky finish."),
           ("When is it best to wear?", "It is at its best during the day in spring and summer – at work, on the move or for sport and casual plans."),
           ("Is Dinamico the same as the original Millennials?", "No. Dinamico is a separate scent in the Tonino Lamborghini Millennials range, with its own fresh, fruity-aromatic character.")],
     note="EAN 0810876038126 not found online; Superdrug lists 0810876038119 for the 75ml (name spelled 'Dynamico') – 125ml EDT = FragranceNet (4.2oz EDT, #386734). "
          "Notes = Superdrug + FragranceNet (identical pyramid). Aromatic fruity = Superdrug; FragranceNet gives no family ('animalic, woody, spicy'). 2021 = Superdrug + FragranceNet. "
          "Spring/summer daytime = Superdrug. Bottle not described. Men = supplier + sources.",
     seo_t="Lamborghini Millennials Dinamico Eau de Toilette 125ml – Men's Fresh",
     seo_d="Shop Lamborghini Millennials Dinamico 125ml Eau de Toilette for men. An energetic aromatic with citrus, apple and sandalwood. Free UK delivery over £40.",
     of=["Aromatic", "Fruity", "Fresh"], fr=["Fresh", "Citrus", "Fruity", "Woody"], pname="Millennials Dinamico Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Lattafa Asad Elixir EDP 100ml
frag(bc="6290362346548", vendor="Lattafa", title="Lattafa Asad Elixir Eau de Parfum 100ml", gender="Men", size="100", price="31.99", qty=5,
     pyr=[("Top", "Pink Pepper, Saffron, Grapefruit"), ("Heart", "Cedarwood, Tobacco, Vanilla"), ("Base", "Cashmeran, Frankincense, Patchouli, Amber")],
     family="Oriental · Woody · Spicy", best_for="Evenings, nights out and special occasions – autumn and winter especially",
     hook="A bold, smoky oriental – spicy pink pepper and saffron, a tobacco-vanilla heart and a resinous amber-incense base.",
     opening="Lattafa Asad Elixir Eau de Parfum 100ml is a woody oriental fragrance for men and a richer, more intense take on the popular Lattafa Asad. "
             "It opens with a spicy kick of pink pepper and saffron, brightened by a little grapefruit. "
             "The heart turns smoky and sweet with tobacco and vanilla over dry cedarwood. "
             "It dries down to a warm, resinous base of cashmeran, frankincense, patchouli and amber – this is where the 'Elixir' shows, with a denser, darker and more enveloping finish than the original. "
             "As an eau de parfum, it is made for a strong, lasting presence.",
     love=[("Asad, turned up", "the smoky-spicy Asad style made deeper and more concentrated."),
           ("Made for the evening", "warm tobacco, vanilla and incense feel right for dinners, nights out and colder months."),
           ("Big presence", "a confident fragrance for anyone who likes to be noticed."),
           ("Great value", "a full 100ml eau de parfum at an affordable price – an easy gift.")],
     faqs=[("How is Asad Elixir different from the original Asad?", "Asad Elixir is a more concentrated, darker version: the same spicy, smoky character, but with a richer tobacco-vanilla heart and a deeper amber and incense base."),
           ("Is it suitable for daytime wear?", "It can be worn in the day in cooler weather with a light hand, but its warm, smoky character shines most in the evening and in autumn and winter."),
           ("Does it smell sweet?", "There is a soft sweetness from the vanilla, but the pepper, saffron, tobacco and incense keep it spicy and smoky rather than sugary.")],
     note="EAN 6290362346548 not confirmed on a retailer page (identity clear from supplier name; no other Asad Elixir). Notes = Notino UK (LTF01421) + Justmylook (identical pyramid; JML says 'frankincense' and 'light amber', Notino 'olibanum' and 'amber'). "
          "Oriental woody = Notino + JML (oriental); spicy/smoky = both. 'Bolder/concentrated version of Asad' = Notino + JML. 100ml EDP = Notino + JML + FragranceX. Launch year not confirmed. "
          "Title drops supplier's 'Perfumes' (brand = Lattafa). Men = supplier + sources.",
     seo_t="Lattafa Asad Elixir Eau de Parfum 100ml – Men's Woody Oriental",
     seo_d="Shop Lattafa Asad Elixir 100ml Eau de Parfum for men. A bold woody oriental with saffron, tobacco, vanilla and amber. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Spicy", "Woody", "Vanilla"], pname="Asad Elixir Eau de Parfum")

# ---------------------------------------------------------------- 6 Le Falcone Bonita Hot Pink EDP 100ml
frag(bc="6294019017539", vendor=LF, title="Le Falconé Bonita Hot Pink Eau de Parfum 100ml", gender="Women", size="100", price="27.49", qty=4,
     pyr=[("Top", "Lily, Bergamot, Sorbet, Mandarin Orange"), ("Heart", "Bougainvillea, Jasmine, Pink Pepper"), ("Base", "Musk, Earthy Notes")],
     family="Floral · Fruity · Citrus", best_for="Daytime, summer parties and holidays – spring and summer especially",
     hook="A bright, vivacious fruity floral – sparkling mandarin and sorbet, bougainvillea and jasmine, and a clean musky finish.",
     opening="Le Falconé Bonita Hot Pink Eau de Parfum 100ml is a fruity floral fragrance for women and the boldest, most playful member of the Bonita collection. "
             "It opens fresh and fizzy with bergamot, mandarin orange and a cool sorbet accord, softened by lily. "
             "The heart blooms with bougainvillea and jasmine, given a little heat by pink pepper – a vivid, colourful bouquet that lives up to the 'Hot Pink' name. "
             "It settles on musk and earthy notes for a clean, softly grounded finish. "
             "As an eau de parfum, it is designed to last well through the day.",
     love=[("Bright and bold", "a cheerful, eye-catching fruity floral made for sunny days."),
           ("Fresh, not sugary", "citrus and a sorbet note keep the sweetness light and lively."),
           ("Clean finish", "a musky, earthy base that stays soft on the skin."),
           ("Fun gift", "a generous 100ml bottle that makes a colourful present.")],
     faqs=[("What does Bonita Hot Pink smell like?", "Fresh and juicy at first with mandarin, bergamot and a sorbet note, then a lively floral heart of bougainvillea and jasmine with a hint of pink pepper, finishing on clean musk."),
           ("How is it different from the other Bonita fragrances?", "Hot Pink is the brightest and most playful of the Bonita line, with a sparkling citrus-sorbet opening; La Rose is centred on rose, and Bonita Pour Femme is a fresher lavender-led floral."),
           ("When is it best to wear?", "It shines in warm weather – daytime, holidays and summer parties – thanks to its sparkling citrus and floral character.")],
     note="EAN 6294019017539 = Triple Traders (Bonita Hot Pink EDP 100ml, UPC). Notes = Justmylook + Triple Traders (identical pyramid). Fruity floral = JML (tags floral, fruity, citrus); TT 'fresh and floral'. "
          "'Boldest member of the Bonita collection' = JML only, phrased generally; launch 2024 = JML only – left out. Bottle not described. Women = supplier + sources.",
     seo_t="Le Falconé Bonita Hot Pink Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Le Falconé Bonita Hot Pink 100ml Eau de Parfum for women. A bright fruity floral with mandarin, jasmine and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Citrus"], fr=["Floral", "Fruity", "Citrus", "Jasmine"], pname="Bonita Hot Pink Eau de Parfum")

# ---------------------------------------------------------------- 7 Le Falcone Bonita La Rose EDP 100ml
frag(bc="6294019010639", vendor=LF, title="Le Falconé Bonita La Rose Eau de Parfum 100ml", gender="Women", size="100", price="27.99", qty=1,
     pyr=[("Top", "Turkish Rose, Lychee, Rhubarb, Bergamot, Nutmeg"), ("Heart", "Peony, Musk, Vanilla"), ("Base", "Cashmeran, Cedar, Incense")],
     family="Floral · Fruity · Woody", best_for="Daytime, dates and special occasions – all year round",
     hook="A romantic modern rose – Turkish rose with lychee and rhubarb, a soft peony-vanilla heart and a warm cashmeran-incense base.",
     opening="Le Falconé Bonita La Rose Eau de Parfum 100ml is a rose-centred floral fragrance for women from the Bonita collection. "
             "It opens with Turkish rose made juicy and modern by lychee, tart rhubarb and bergamot, with a warm hint of nutmeg. "
             "The heart softens into peony, gentle musk and vanilla, giving the rose a powdery, tender feel. "
             "It dries down to cashmeran, cedar and incense, wrapping the flowers in a warm, slightly smoky woodiness – rose from the first spray to the last. "
             "As an eau de parfum, it is made to linger beautifully on skin.",
     love=[("Rose, made modern", "fruity lychee and rhubarb give the classic rose a fresh, contemporary lift."),
           ("Soft and romantic", "peony, musk and vanilla make it tender and feminine rather than heady."),
           ("Warm depth", "cashmeran, cedar and incense add an elegant Arabian-inspired warmth."),
           ("A thoughtful gift", "a lovely choice for anyone who adores rose perfumes.")],
     faqs=[("Is Bonita La Rose a strong rose scent?", "Rose is the star from the very first spray, but fruit, musk and vanilla keep it soft and modern rather than old-fashioned or heavy."),
           ("What gives it its warmth?", "The base of cashmeran, cedar and incense adds a gently woody, slightly smoky warmth beneath the rose and peony."),
           ("Can I wear it every day?", "Yes. It is romantic enough for evenings and dates, yet soft and polished enough for everyday wear in any season.")],
     note="EAN 6294019010639 = Triple Traders (Bonita La Rose EDP 100ml, UPC). Notes = Justmylook + Cosmetify (identical pyramid, Cosmetify says 'litchi'; 'Petalia' accord in both left out for clarity); "
          "Triple Traders gives only general notes (citrus/fruity, Turkish rose, musk, woods, amber) – consistent. Floral fruity = JML + Cosmetify; woody = Cosmetify. "
          "'Arabian-inspired' = Cosmetify ('Arabic-inspired'). Bottle not described. Women = supplier + sources.",
     seo_t="Le Falconé Bonita La Rose Eau de Parfum 100ml – Women's Rose Floral",
     seo_d="Shop Le Falconé Bonita La Rose 100ml Eau de Parfum for women. A romantic rose with lychee, peony, vanilla and incense. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Rose", "Floral", "Fruity", "Vanilla"], pname="Bonita La Rose Eau de Parfum")

# ---------------------------------------------------------------- 8 Le Falcone Bonita Pour Femme EDP 100ml
frag(bc="6291107920207", vendor=LF, title="Le Falconé Bonita Pour Femme Eau de Parfum 100ml", gender="Women", size="100", price="27.49", qty=1,
     pyr=[("Top", "Bergamot, Lavender"), ("Heart", "Tropical Fruits, Lily, Geranium, Lily of the Valley"), ("Base", "Sandalwood, Vanilla")],
     family="Floral · Oriental · Fruity", best_for="Everyday wear, office and daytime – spring and summer especially",
     hook="A fresh oriental floral – bergamot and lavender, a lush tropical-fruit and lily heart, and a creamy sandalwood-vanilla base.",
     opening="Le Falconé Bonita Pour Femme Eau de Parfum 100ml is a fresh oriental floral for women from the Le Falconé Bonita collection. "
             "It opens with uplifting bergamot and a clean, aromatic touch of lavender. "
             "The heart is lush and sunny, with juicy tropical fruits woven through lily, geranium and lily of the valley. "
             "It dries down to a smooth, creamy base of sandalwood and soft vanilla that gives the freshness a warm, comforting finish. "
             "As an eau de parfum, it is made to stay with you through the day.",
     love=[("Fresh yet warm", "citrus and lavender up top, creamy vanilla and sandalwood underneath."),
           ("Easy everyday elegance", "a polished floral that suits the office, errands and weekends alike."),
           ("A touch of the tropics", "juicy fruit notes give the classic floral heart a playful lift."),
           ("Generous 100ml", "a large bottle at an affordable price – ideal as a signature scent or gift.")],
     faqs=[("What does Bonita Pour Femme smell like?", "Fresh and bright at first with bergamot and lavender, then a sunny floral heart with tropical fruit, lily and geranium, settling into creamy sandalwood and vanilla."),
           ("Is lavender noticeable in a women's fragrance?", "Here it is a light, aromatic accent in the opening that keeps the scent fresh and clean before the florals and creamy base take over."),
           ("Is it suitable for the office?", "Yes. It is fresh and polished rather than heavy, so it makes a comfortable everyday and work fragrance.")],
     note="EAN 6291107920207 = Triple Traders (Bonita Pour Femme EDP 100ml, UPC) + search results Klinq/Ripley (Le Falcone Bonita 100ml). Notes = Justmylook + Cosmetify + Triple Traders (identical pyramid). "
          "Oriental floral = JML ('fresh oriental floral') + Triple Traders ('oriental floral'). "
          "Not the Maison Asrar 'Bonita' (different brand). Women = supplier + sources.",
     seo_t="Le Falconé Bonita Pour Femme Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Le Falconé Bonita Pour Femme 100ml Eau de Parfum for women. A fresh oriental floral with bergamot, lily and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Fruity", "Vanilla", "Sandalwood"], pname="Bonita Pour Femme Eau de Parfum")

# ---------------------------------------------------------------- 9 Le Falcone Jasper EDP 100ml
frag(bc="6294019015146", vendor=LF, title="Le Falconé Jasper Eau de Parfum 100ml", gender="Men", size="100", price="27.99", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Black Pepper, Nutmeg, Saffron"), ("Heart", "Iris, Cedarwood"), ("Base", "Vanilla, Tonka Bean, Patchouli, Musk")],
     family="Woody · Spicy · Oriental", best_for="Evenings, dinners and the office – autumn and winter especially",
     hook="A refined woody-spicy scent – zesty citrus and black pepper, a powdery iris and cedar heart, and a warm vanilla-tonka finish.",
     opening="Le Falconé Jasper Eau de Parfum 100ml is a warm woody-spicy fragrance for men from the Dubai house Le Falconé. "
             "It opens bright with bergamot and lemon, sharpened by black pepper, nutmeg and a touch of saffron. "
             "The heart turns smooth and elegant, pairing powdery iris with dry cedarwood. "
             "It dries down to a sweet, resinous base of vanilla, tonka bean, patchouli and musk that gives the spice a soft, comforting depth. "
             "As an eau de parfum, it is made for a lasting, polished trail.",
     love=[("Citrus meets spice", "a lively, peppery opening that quickly turns warm and refined."),
           ("Smooth and grown-up", "iris and cedar give it a quietly sophisticated character."),
           ("Cosy finish", "vanilla and tonka make it inviting for cooler evenings."),
           ("Great value", "a full 100ml eau de parfum at an easy price – a smart gift.")],
     faqs=[("What does Jasper smell like?", "Fresh citrus and black pepper at first, then a soft, slightly powdery iris and cedar heart, settling into warm vanilla, tonka and patchouli."),
           ("Is Jasper suitable for daytime?", "Yes – the citrus opening and smooth woods make it wearable in the day, though its warm, spicy base really comes into its own in the evening and in cooler months."),
           ("Can women wear Jasper too?", "It is listed here as a men's fragrance, but its iris and vanilla softness means some retailers describe it as suitable for both men and women.")],
     note="EAN 6294019015146 not found on a retailer page (identity clear). Notes = Justmylook + FilledWithBarakah (identical pyramid). Woody-spicy = JML + FWB; oriental/citrus = JML tags. "
          "Dubai house = JML. Gender: supplier = Men (kept); JML and Triple Traders (unisex collection) market it as unisex – flagged in FAQ and here. Bottle not described.",
     seo_t="Le Falconé Jasper Eau de Parfum 100ml – Men's Woody Spicy",
     seo_d="Shop Le Falconé Jasper 100ml Eau de Parfum for men. A refined woody-spicy scent with black pepper, iris and vanilla. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Oriental"], fr=["Woody", "Spicy", "Citrus", "Vanilla"], pname="Jasper Eau de Parfum")

# ---------------------------------------------------------------- 10 Le Falcone Juman Precious EDP 100ml
frag(bc="6294019030781", vendor=LF, title="Le Falconé Juman Precious Eau de Parfum 100ml", gender="Women", size="100", price="31.99", qty=5,
     pyr=[("Top", "Blackcurrant, Raspberry"), ("Heart", "Rum"), ("Base", "Vanilla")],
     family="Fruity · Gourmand · Oriental", best_for="Evenings, celebrations and cosy days – autumn and winter especially",
     hook="A sweet, indulgent fruity gourmand – tart blackcurrant and raspberry, a boozy rum heart and a creamy vanilla finish.",
     opening="Le Falconé Juman Precious Eau de Parfum 100ml is a fruity gourmand fragrance for women from the house's Juman collection. "
             "It opens with juicy blackcurrant and raspberry, bright and a little tart. "
             "The heart turns warm and boozy with a rich rum accord. "
             "It dries down to smooth, creamy vanilla that leaves a soft, sweet and comforting trail – a simple, beautifully focused composition that feels as precious as its name. "
             "As an eau de parfum, it is made for a long-lasting, enveloping wear.",
     love=[("Dessert-like indulgence", "berries, rum and vanilla make it feel like a treat."),
           ("Simple and focused", "a short, clear pyramid that is easy to love from the first spray."),
           ("Day to night", "sweet enough for evenings and celebrations, soft enough for everyday."),
           ("Perfect for gifting", "a great choice for anyone who loves fruity, vanilla perfumes.")],
     faqs=[("What does Juman Precious smell like?", "Juicy blackcurrant and raspberry first, then a warm, boozy rum note, finishing on soft, creamy vanilla."),
           ("Is it very sweet?", "It is a gourmand, so it is sweet and cosy, but the tart berries and rum keep it from feeling sugary."),
           ("Is it the same as Juman Exclusive?", "No. Juman Exclusive is a separate fragrance in the Le Falconé Juman collection; Juman Precious is the berry, rum and vanilla scent.")],
     note="EAN 6294019030781 not found on a retailer page (identity clear). Notes = Justmylook + Intense Oud (identical pyramid; Kiwla title also blackcurrant, raspberry, vanilla). "
          "Fruity = both; gourmand = Intense Oud; oriental = JML. Juman collection = JML. Gender: supplier = Women (kept) = JML + Intense Oud + Beauty Booth; Kiwla lists it as unisex. Bottle not described.",
     seo_t="Le Falconé Juman Precious Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Le Falconé Juman Precious 100ml Eau de Parfum for women. A sweet fruity gourmand with blackcurrant, rum and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Gourmand", "Oriental"], fr=["Fruity", "Vanilla"], pname="Juman Precious Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c10")
