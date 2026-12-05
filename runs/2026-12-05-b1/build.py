import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
CAV = (" Brand: no brand website, Fragrantica or Parfumo entry; range sold via Morele.net (PL), noon.com UAE and a few EU shops."
       " Name echoes a designer scent – no 'inspired by' claim made (trademark risk).")
NR = "needs-review: no scent pyramid found in 2 sources – listing kept general, no notes list. "

# 1 Cavalier Bomb Shell
t = "Cavalier Bomb Shell Eau de Parfum 100ml"
FS("3534886896572", "Cavalier", t, "Women", "100", "19.49", 5, [],
   "Floral · Fruity", "Daytime, weekends and special occasions; spring and summer",
   "A bright, feminine floral-fruity Eau de Parfum with a fresh, flirty character.",
   "Cavalier Bomb Shell Eau de Parfum 100ml is a women's fragrance from the floral-fruity family. Its retailer describes it as fresh and feminine, combining a light, fruity lift with a soft floral heart, and suggests it for everyday wear as well as special occasions. The Eau de Parfum strength gives it a little more presence than an Eau de Toilette, so the scent stays with you through the day.",
   [("Fresh and feminine", "a light, cheerful style that is easy to enjoy every day."),
    ("Day to night", "casual enough for daytime, polished enough for an occasion."),
    ("Big 100ml bottle", "plenty of fragrance at a budget-friendly price."),
    ("Easy gift", "a safe choice for anyone who likes pretty floral-fruity scents.")],
   [("What kind of scent is Bomb Shell?", "It is a floral-fruity women's fragrance – fresh and bright rather than heavy or smoky."),
    ("Is Bomb Shell suitable for everyday wear?", "Yes. Its light floral-fruity style works for work, errands and weekends, and it can be dressed up for evenings too."),
    ("Is this the Victoria's Secret perfume?", "No. This is Cavalier Bomb Shell Eau de Parfum 100ml, an affordable fragrance from the Cavalier range, not a Victoria's Secret product.")],
   NR + "EAN matched on Morele.net ('Cavalier Bomb Shell EDP 100 ml', women, floral-fruity group, fresh, everyday/special occasions). No second source found (not in noon UAE Cavalier store). Family is single-source." + CAV + AW,
   "Cavalier Bomb Shell Eau de Parfum 100ml – Women's Floral Fruity",
   "Shop Cavalier Bomb Shell 100ml Eau de Parfum for women, a fresh floral-fruity fragrance for every day and special days. Free UK delivery over £40.",
   ["Floral", "Fruity"], ["Floral", "Fruity"], "Bomb Shell", status="needs-review", **EDP)

# 2 Cavalier Bulgaria Tiger
t = "Cavalier Bulgaria Tiger Eau de Parfum 100ml"
FS("3534886898217", "Cavalier", t, "Women", "100", "20.49", 5, [],
   "Women's Eau de Parfum", "Evenings out and special occasions; all year round",
   "A bold-named women's Eau de Parfum made for confident, elegant evenings.",
   "Cavalier Bulgaria Tiger Eau de Parfum 100ml is a women's fragrance presented by its retailer as an elegant, luxurious scent. As an Eau de Parfum it has a fuller, longer-lasting presence than a lighter Eau de Toilette, and the generous 100ml bottle makes it an affordable way to own a statement perfume for evenings and occasions.",
   [("Statement name", "a striking perfume for women who like to make an entrance."),
    ("Eau de Parfum richness", "a deeper concentration than an Eau de Toilette."),
    ("Great value", "a full 100ml at a friendly price."),
    ("Gift-ready", "a fun, bold present for a friend or partner.")],
   [("Who is Bulgaria Tiger for?", "It is sold as a women's Eau de Parfum for those who enjoy an elegant, confident fragrance."),
    ("Is Bulgaria Tiger made by Bvlgari?", "No. It is a Cavalier fragrance and is not made by or connected with Bvlgari."),
    ("How much do I need to spray?", "As an Eau de Parfum, two or three sprays on the neck and wrists are usually enough for a noticeable trail.")],
   "needs-review: only one web source (Morele.net, EAN match, EDP 100ml, women's, generic text, no notes or family) – listing kept very general. Morele spec table lists the brand as 'Bvlgari' while its text says Cavalier – trademark risk, owner may prefer not to list. Not in noon UAE store. No olfactory metafields set." + CAV + AW,
   "Cavalier Bulgaria Tiger Eau de Parfum 100ml – Women's Fragrance",
   "Shop Cavalier Bulgaria Tiger 100ml Eau de Parfum for women, an elegant and confident fragrance for evenings and special days. Free UK delivery over £40.",
   [], [], "Bulgaria Tiger", status="needs-review", **EDP)

# 3 Cavalier Cool Girl
t = "Cavalier Cool Girl Eau de Parfum 100ml"
FS("3534886896565", "Cavalier", t, "Women", "100", "19.49", 5, [],
   "Floral · Oriental", "Evenings, dates and cosy days; autumn and winter",
   "A soft white-floral women's scent with a sweet, warm vanilla touch.",
   "Cavalier Cool Girl Eau de Parfum 100ml is a women's floral fragrance. Retailers describe a white-floral character warmed by a sweet vanilla touch, giving it a soft oriental glow as it settles on the skin. The result is feminine and comforting rather than sharp, and the Eau de Parfum concentration lets it linger for longer than a light mist.",
   [("Soft and sweet", "white flowers wrapped in a gentle vanilla warmth."),
    ("Evening-friendly", "cosy enough for dates and dinners, gentle enough for the day."),
    ("Minimalist bottle", "an elegant, simple bottle that looks good on any dressing table."),
    ("Affordable treat", "a 100ml Eau de Parfum at a pocket-friendly price.")],
   [("What does Cool Girl smell like?", "Imagine a bunch of creamy white flowers with a drizzle of soft vanilla – feminine, sweet and warm without being sugary."),
    ("Is Cool Girl a sweet perfume?", "It is gently sweet thanks to its vanilla touch, balanced by a floral heart."),
    ("When is it best to wear Cool Girl?", "Its warm, sweet side makes it lovely for evenings, dates and the cooler months.")],
   NR + "EAN matched on Morele.net (women, family floral + oriental, minimalist bottle; says detailed composition not given). noon.com UAE title: 'Cool Girl EDP 100ml … for Women with Sweet Vanilla White Floral Notes' (page not opened). Floral + women agreed by both; vanilla noon only, oriental Morele only." + CAV + AW,
   "Cavalier Cool Girl Eau de Parfum 100ml – Women's Floral Vanilla",
   "Shop Cavalier Cool Girl 100ml Eau de Parfum for women, a soft white floral fragrance warmed by a sweet touch of vanilla. Free UK delivery over £40.",
   ["Floral", "Oriental"], ["Floral", "Vanilla"], "Cool Girl", status="needs-review", **EDP)

# 4 Cavalier D'Or Homme
t = "Cavalier D'Or Homme Eau de Parfum 100ml"
FS("3534886897432", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Floral · Aromatic · Powdery", "Office, smart occasions and evenings; autumn and winter",
   "A refined men's scent with an aromatic floral heart and a soft, powdery-earthy finish.",
   "Cavalier D'Or Homme Eau de Parfum 100ml is a men's fragrance that retailers describe as floral and aromatic with a powdery, earthy touch. It has a polished, grown-up feel – smooth rather than sporty – and its retailer presents it as combining French refinement with an Arabian sense of warmth. The Eau de Parfum concentration gives it depth for long days and evenings out.",
   [("Refined character", "a smooth, powdery men's scent that feels elegant rather than loud."),
    ("Something different", "a floral-aromatic style for men who want to step away from fresh sports scents."),
    ("Smart wear", "suits the office, dinners and dressed-up occasions."),
    ("Value Eau de Parfum", "a 100ml bottle at a modest price.")],
   [("Is D'Or Homme a floral fragrance for men?", "Yes. It is a men's scent with an aromatic floral heart and a powdery, earthy touch – elegant and smooth rather than sweet."),
    ("Is D'Or Homme suitable for the office?", "Yes. Its soft, powdery character is refined enough for work; one or two sprays are plenty indoors."),
    ("Is the name D'Or Homme or D'Or Homme Man?", "The supplier lists it as 'D'Or Homme Man'; retailers call it Cavalier D'Or Homme. It is the same 100ml Eau de Parfum.")],
   NR + "Title shortened from supplier 'D'Or Homme Man' to 'D'Or Homme' (Morele + noon use that). EAN matched on Morele.net (men, floral, country of origin Saudi Arabia; lists iris, sandalwood / amber, vanilla / musk, cedar – single source, left out). noon.com UAE title: 'D'or Homme … Floral Aromatic Fragrance with Powdery Earthy Touch, men 100ml'. Men + floral agreed." + CAV + AW,
   "Cavalier D'Or Homme Eau de Parfum 100ml – Men's Floral Aromatic",
   "Shop Cavalier D'Or Homme 100ml Eau de Parfum for men, a refined floral aromatic fragrance with a soft powdery, earthy touch. Free UK delivery over £40.",
   ["Floral", "Aromatic", "Powdery"], ["Floral"], "D'Or Homme", status="needs-review", **EDP)

# 5 Cavalier Donedeal Disert
t = "Cavalier Donedeal Disert Eau de Parfum 100ml"
FS("3534886898033", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Spicy · Fresh · Musky", "Everyday wear, work and evenings; all year round",
   "A fresh-spicy men's Eau de Parfum with a clean, musky warmth.",
   "Cavalier Donedeal Disert Eau de Parfum 100ml is a men's fragrance in the spicy family. Retailers describe it as fresh and spicy with a musky edge – lively at first, then warmer and smoother as it wears. It balances everyday freshness with a touch of elegance, and the Eau de Parfum concentration helps it last through a working day.",
   [("Fresh meets spicy", "a lively, energetic opening with a warm, spicy character."),
    ("Musky warmth", "a clean, skin-like finish that feels confident and masculine."),
    ("All-rounder", "works for the office, weekends and evenings."),
    ("Budget-friendly", "a 100ml Eau de Parfum at a very fair price.")],
   [("What does Donedeal Disert smell like?", "It is fresh and spicy at first, settling into a smooth, musky warmth – energetic but still grown-up."),
    ("Is it a long-lasting fragrance?", "As an Eau de Parfum it has more staying power than an Eau de Toilette; how long it lasts depends on your skin and how much you apply."),
    ("Can I wear it in summer?", "Yes. Its fresh side keeps it wearable in warm weather, while its spice and musk make it just as good in winter.")],
   NR + "EAN matched on Morele.net (men, spicy group, 'everyday freshness', long-lasting). noon.com UAE title: 'Donedeal Disert … Men's … Fresh Spicy Musky 100ml'. Men + spicy agreed; fresh in both (descriptor on Morele); musky noon only." + CAV + AW,
   "Cavalier Donedeal Disert Eau de Parfum 100ml – Men's Fresh Spicy",
   "Shop Cavalier Donedeal Disert 100ml Eau de Parfum for men, a fresh and spicy fragrance with a smooth, musky warmth. Free UK delivery over £40.",
   ["Spicy", "Fresh", "Musky"], ["Spicy", "Fresh"], "Donedeal Disert", status="needs-review", **EDP)

# 6 Cavalier Eclat
t = "Cavalier Eclat Eau de Parfum 100ml"
FS("3534886896558", "Cavalier", t, "Women", "100", "19.49", 5, [],
   "Floral · Fresh", "Daytime, work and spring days; spring and summer",
   "A fresh, elegant floral for women with a soft green, musky glow.",
   "Cavalier Eclat Eau de Parfum 100ml is a women's floral fragrance with a fresh, elegant character. Retailers describe a light floral heart with a green, airy freshness and a soft musky finish that gives it a clean, sensual feel on the skin. It is graceful rather than heavy, and the Eau de Parfum concentration gives it a gentle but lasting trail.",
   [("Fresh elegance", "a light floral that feels polished and graceful."),
    ("Clean finish", "a soft musk that sits close to the skin."),
    ("Office-friendly", "subtle enough for daytime and work."),
    ("Thoughtful gift", "an easy pick for anyone who loves fresh flowers.")],
   [("What does Eclat smell like?", "Like a fresh bouquet with green stems still attached, softened by a clean musky glow – bright, elegant and easy to wear."),
    ("Is Eclat a light fragrance?", "It is fresh and floral rather than heavy, which makes it a good daytime scent, while the Eau de Parfum strength helps it last."),
    ("Is Cavalier Eclat the same as Lanvin Éclat d'Arpège?", "No. This is Cavalier Eclat Eau de Parfum 100ml, an independent fragrance; it is not made by Lanvin.")],
   NR + "EAN matched on Morele.net (brand field 'Orchid', text says Cavalier; women; floral group; 'floral-fruity, fresh, sensual') and fasnacht24.ch (Cavalier Eclat EDP 100ml women). noon.com UAE title: 'Éclat EDP 100ml … for Women … Green & Musky … Fresh Floral'. Floral + women agreed; fruity Morele only; green/musky noon only." + CAV + AW,
   "Cavalier Eclat Eau de Parfum 100ml – Women's Fresh Floral",
   "Shop Cavalier Eclat 100ml Eau de Parfum for women, a fresh and elegant floral fragrance with a soft green, musky finish. Free UK delivery over £40.",
   ["Floral", "Fresh"], ["Floral", "Fresh"], "Eclat", status="needs-review", **EDP)

# 7 Cavalier Eskoda Cherry
t = "Cavalier Eskoda Cherry Eau de Parfum 100ml"
FS("3534886898040", "Cavalier", t, "Women", "100", "19.49", 5, [],
   "Floral · Fruity · Gourmand", "Daytime, dates and parties; spring and summer",
   "A playful fruity floral for women with a creamy vanilla sweetness.",
   "Cavalier Eskoda Cherry Eau de Parfum 100ml is a women's fragrance that blends juicy fruit, pretty flowers and vanilla. Retailers describe it as fresh, floral and fruity with a sweet vanilla side, so it feels cheerful at first and softer and creamier as it settles. True to its fruity name, it is a fun, youthful scent, made richer by its Eau de Parfum concentration.",
   [("Fun and fruity", "a cheerful, youthful scent that lifts your mood."),
    ("Sweet but fresh", "vanilla creaminess balanced by floral freshness."),
    ("Party-ready", "lively enough for nights out and celebrations."),
    ("Gift for fruity-scent fans", "a 100ml bottle at a friendly price.")],
   [("Does Eskoda Cherry smell sweet?", "Yes, in a fresh, fruity way: juicy fruit and flowers on top of a creamy vanilla touch."),
    ("Is it suitable for teenagers and young women?", "Its playful fruity-floral style is popular with younger wearers, but anyone who loves sweet, fruity scents can enjoy it."),
    ("When should I wear Eskoda Cherry?", "It shines on warm days, at parties and on casual dates – anywhere a bright, happy scent fits.")],
   NR + "EAN matched on Morele.net (women; scent group floral, fruity, vanilla; country of origin France). noon.com UAE title: 'Eskoda Cherry EDP 100 ml … Women's … Fresh, Floral, Fruity & Vanilla Notes'. Floral/fruity/vanilla agreed by both. Cherry is in the name only – not stated as a note. Also on kaufland.fr, Smartech.ee." + CAV + AW,
   "Cavalier Eskoda Cherry Eau de Parfum 100ml – Women's Fruity Floral",
   "Shop Cavalier Eskoda Cherry 100ml Eau de Parfum for women, a playful fruity floral fragrance with a sweet, creamy vanilla touch. Free UK delivery over £40.",
   ["Floral", "Fruity", "Gourmand"], ["Floral", "Fruity", "Vanilla"], "Eskoda Cherry", status="needs-review", **EDP)

# 8 Cavalier F..K Fabuleux
t = "Cavalier F..K Fabuleux Eau de Parfum 100ml"
FS("3534886898002", "Cavalier", t, "Unisex", "100", "19.99", 5, [],
   "Unisex Eau de Parfum", "Evenings and nights out; all year round",
   "A daring unisex Eau de Parfum in a stylish, modern bottle.",
   "Cavalier F..K Fabuleux Eau de Parfum 100ml is a unisex fragrance made to be worn by anyone. Its retailer highlights an elegant, modern bottle and carefully chosen ingredients, and the cheeky name sets the tone for a confident, attention-grabbing scent. As an Eau de Parfum it offers more depth and staying power than a light body spray.",
   [("For everyone", "a unisex scent to share or wear as your own."),
    ("Cheeky confidence", "a bold name for people who like to stand out."),
    ("Stylish bottle", "a modern, elegant design for your shelf."),
    ("Wallet-friendly", "a full 100ml Eau de Parfum at a low price.")],
   [("Is F..K Fabuleux for men or women?", "It is a unisex fragrance, so anyone can wear it."),
    ("Is this the Tom Ford perfume?", "No. This is Cavalier F..K Fabuleux Eau de Parfum 100ml, an independent fragrance not made by or connected with Tom Ford."),
    ("Does it come in a gift box?", "It is supplied as a 100ml Eau de Parfum spray; please see the product photos for the packaging.")],
   "needs-review: no notes or scent family in any source – listing kept very general. EAN matched on Morele.net ('F..K Fabuleux' EDP 100ml unisex, generic text: elegant, modern bottle); also listed on Smartech.ee via hind.ee (EDP, unisex, 100ml). Not in noon UAE store. Name may be seen as offensive/trademark-adjacent – owner to decide. No olfactory metafields set." + CAV + AW,
   "Cavalier F..K Fabuleux Eau de Parfum 100ml – Unisex Fragrance",
   "Shop Cavalier F..K Fabuleux 100ml Eau de Parfum, a bold unisex fragrance in a stylish modern bottle at a friendly price. Free UK delivery over £40.",
   [], [], "F..K Fabuleux", status="needs-review", **EDP)

# 9 Cavalier Farengate
t = "Cavalier Farengate Eau de Parfum 100ml"
FS("3534886897357", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Men's Eau de Parfum", "Everyday wear and evenings; all year round",
   "An intense, long-lasting men's Eau de Parfum with a distinctive name.",
   "Cavalier Farengate Eau de Parfum 100ml is a men's fragrance that its retailer describes as intense and long-lasting. The Eau de Parfum concentration gives it a fuller presence than an Eau de Toilette, and the 100ml bottle makes it a practical everyday signature for men who want a noticeable scent without a big price tag.",
   [("Intense character", "a men's scent made to be noticed."),
    ("Staying power", "an Eau de Parfum concentration for longer wear."),
    ("Big bottle", "100ml for daily use at a low price."),
    ("Simple gift", "a handy present for brothers, dads and partners.")],
   [("Is Farengate a strong fragrance?", "It is described as intense and long-lasting, so start with one or two sprays and build up."),
    ("Is Farengate made by Dior?", "No. Cavalier Farengate is an independent fragrance and is not made by or connected with Dior."),
    ("Who is Farengate for?", "It is sold as a men's Eau de Parfum for everyday wear and evenings.")],
   "needs-review: no notes found anywhere; scent group only on Morele.net ('aquatic', single source and at odds with the name's designer echo – left out). EAN matched on Morele.net ('Farengate EDP for men 100ml', intense, long-lasting); pezhmanshop.ir lists Cavalier Farengate 100ml men's EDP (search result only). Not in noon UAE store. No olfactory metafields set." + CAV + AW,
   "Cavalier Farengate Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier Farengate 100ml Eau de Parfum for men, an intense, long-lasting fragrance for everyday wear and evenings out. Free UK delivery over £40.",
   [], [], "Farengate", status="needs-review", **EDP)

# 10 Cavalier Game Pour Homme
t = "Cavalier Game Pour Homme Eau de Parfum 100ml"
FS("3534886897364", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Woody · Spicy", "Evenings, nights out and smart occasions; autumn and winter",
   "A woody-spicy men's Eau de Parfum with a smooth, slightly sweet edge.",
   "Cavalier Game Pour Homme Eau de Parfum 100ml is a men's fragrance with a woody, spicy character. Retailers place it in the woody family and describe a fresh-spicy opening that turns smoother and slightly sweet as it settles. It has a confident, play-to-win attitude that suits evenings and dressed-up plans, with the depth you expect from an Eau de Parfum.",
   [("Woody and spicy", "a warm, masculine style with a touch of sweetness."),
    ("Night-out ready", "confident enough for dinners, parties and dates."),
    ("Cold-weather favourite", "its woody warmth comes alive in autumn and winter."),
    ("Great value", "a 100ml Eau de Parfum at an easy price.")],
   [("What kind of fragrance is Game Pour Homme?", "It is a woody, spicy men's scent – fresh and lively at first, then warmer and slightly sweet."),
    ("Is Game Pour Homme good for evenings?", "Yes. Its warm, woody character is ideal for evenings out and cooler months."),
    ("Is it the same as Davidoff The Game?", "No. This is Cavalier Game Pour Homme Eau de Parfum 100ml, an independent fragrance not made by Davidoff.")],
   NR + "EAN matched on Morele.net ('Game EDP for Men 100 ml', men, woody group). noon.com UAE title: 'Game Pour Homme EDP 100ml … Men with Fresh Spicy, Sweet, Patchouli & Violet Notes' (patchouli/violet single source, left out). Smartech.ee lists Cavalier Game EDP men 100ml. Men agreed; woody vs spicy-sweet only partly agree." + CAV + AW,
   "Cavalier Game Pour Homme Eau de Parfum 100ml – Men's Woody Spicy",
   "Shop Cavalier Game Pour Homme 100ml Eau de Parfum for men, a woody, spicy fragrance with a smooth and slightly sweet finish. Free UK delivery over £40.",
   ["Woody", "Spicy"], ["Woody", "Spicy"], "Game Pour Homme", status="needs-review", **EDP)

write_outputs()
