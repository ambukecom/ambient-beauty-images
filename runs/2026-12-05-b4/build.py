import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
CAV = (" Brand: no brand website, Fragrantica or Parfumo entry; sources are Morele.net (PL, EAN match) and noon.com / EU shop titles."
       " No designer comparison or 'inspired by' claim used (trademark risk).")
NR = "needs-review: no scent pyramid found in 2 sources – listing kept general, no notes list. "
NOFAM = " No scent family confirmed by 2 sources – no olfactory metafields set."
CHEAP = "a full 100ml Eau de Parfum for under £20."

# 1 Scorpion (Unisex) – woody spicy agreed by Morele + noon title
FS("3534886898088", "Cavalier", "Cavalier Scorpion Eau de Parfum 100ml", "Unisex", "100", "19.99", 5, [],
   "Woody · Spicy", "Evenings, nights out and cooler months; autumn and winter",
   "A warm, confident woody-spicy scent with a dry, grounded edge that anyone can wear.",
   "Cavalier Scorpion Eau de Parfum 100ml is a unisex fragrance from the woody and spicy families. Spice gives it a lively, warming start, and as it settles the woods take over, leaving a dry, grounded trail with real presence. Like its name, it has a bit of sting – this is a scent with attitude rather than a soft, sweet one, and the Eau de Parfum strength gives it more body on the skin than a light splash.",
   [("Bold character", "warm spice and dry woods make a statement without being loud."),
    ("Made to share", "a unisex scent that suits him, her or both of you."),
    ("Cold-weather companion", "the warm, woody feel comes into its own on chilly evenings."),
    ("Great value", CHEAP)],
   [("What does Scorpion smell like?", "Warm and dry: a spicy opening that settles into woods, giving a confident, slightly edgy feel. Its full notes have not been published, so we don't list them."),
    ("Can both men and women wear Scorpion?", "Yes. It is made as a unisex fragrance, and woody-spicy scents like this sit comfortably on anyone."),
    ("When is the best time to wear it?", "Its warmth suits evenings, nights out and autumn and winter days best.")],
   NR + "EAN matched on Morele.net (unisex, EDP 100ml, notes 'woody, spicy'). noon UAE title 'Cavalier Scorpion EDP 100ML Unisex Woody Spicy Perfume' (page not readable). kaina24.lt and hind.ee list it unisex EDP 100ml. Woody/spicy agreed by 2 sources." + CAV + AW,
   "Cavalier Scorpion Eau de Parfum 100ml – Unisex Woody Spicy Fragrance",
   "Shop Cavalier Scorpion 100ml Eau de Parfum, a unisex woody spicy fragrance with warm spice and dry woods, made for evenings, nights out and cooler days.",
   ["Woody", "Spicy"], ["Woody", "Spicy"], "Scorpion", status="needs-review", **EDP)

# 2 Time Black (Unisex) – only Morele gives family
FS("3534886897258", "Cavalier", "Cavalier Time Black Eau de Parfum 100ml", "Unisex", "100", "19.49", 5, [],
   "Unisex Eau de Parfum", "Evenings and special occasions; all year round",
   "A dark, sleek unisex Eau de Parfum from Cavalier's Time collection, made for after-dark moments.",
   "Cavalier Time Black Eau de Parfum 100ml is a unisex fragrance from the Time collection, which also includes Time Oud and Time Leather. As its name suggests, it is the evening member of the line – a scent to reach for when you dress in black and head out. Its full notes have not been published, so we don't list them, but the Eau de Parfum concentration gives it more depth and staying power than an Eau de Toilette.",
   [("Night-out ready", "a polished choice for dinners, events and late evenings."),
    ("For everyone", "a unisex scent that suits any wardrobe."),
    ("Part of a collection", "pair it with Time Oud or Time Leather to build your own Time wardrobe."),
    ("Great value", CHEAP)],
   [("Who is Time Black for?", "It is made as a unisex fragrance, so it suits men and women alike."),
    ("How is Time Black different from Time Oud and Time Leather?", "They are separate fragrances in the same Cavalier Time collection, each with its own character. Full notes for the line have not been published, so we can't compare them note by note."),
    ("Is it a good gift?", "Yes – a full 100ml unisex Eau de Parfum at an easy price is a simple present for almost anyone.")],
   NR + "EAN matched on Morele.net (unisex, EDP 100ml, notes 'woody, spicy' – one source only, not used). kaina24.lt lists it unisex EDP 100ml. No second scent source." + NOFAM + CAV + AW,
   "Cavalier Time Black Eau de Parfum 100ml – Unisex Fragrance",
   "Shop Cavalier Time Black 100ml Eau de Parfum, a sleek unisex fragrance from the Time collection for evenings, events and special nights out.",
   [], [], "Time Black", status="needs-review", **EDP)

# 3 Time Leather (Unisex) – nothing found online
FS("3534886897265", "Cavalier", "Cavalier Time Leather Eau de Parfum 100ml", "Unisex", "100", "19.49", 5, [],
   "Unisex Eau de Parfum", "Everyday wear and evenings; all year round",
   "A unisex Eau de Parfum from Cavalier's Time collection, named for the timeless appeal of leather.",
   "Cavalier Time Leather Eau de Parfum 100ml is a unisex fragrance and part of Cavalier's Time collection alongside Time Black and Time Oud. Its name nods to leather, a classic theme in perfumery associated with warmth and a refined, lived-in character. The full notes have not been published, so we don't list them; the Eau de Parfum concentration gives it more presence than an Eau de Toilette.",
   [("Classic theme", "inspired by leather, one of perfumery's most enduring ideas."),
    ("Unisex by design", "made to be worn by anyone."),
    ("Collect the line", "sits alongside Time Black and Time Oud in the Time collection."),
    ("Great value", "a 100ml Eau de Parfum at under £20.")],
   [("Is Time Leather for men or women?", "It is made as a unisex fragrance, so it is for anyone who likes it."),
    ("What does Time Leather smell like?", "Its notes have not been published, so we can't describe it note by note. The name points to a leather theme, part of Cavalier's Time collection."),
    ("How long does it last?", "As an Eau de Parfum it lasts longer than an Eau de Toilette; how long depends on your skin and the weather.")],
   NR + "No online source found at all (no Morele, noon, kaina24 or hind.ee listing; EAN search empty). Name, gender (supplier Unisex) and leather character unconfirmed – please check the box." + NOFAM + CAV + AW,
   "Cavalier Time Leather Eau de Parfum 100ml – Unisex Fragrance",
   "Shop Cavalier Time Leather 100ml Eau de Parfum, a unisex fragrance from Cavalier's Time collection, named for the timeless, classic appeal of leather.",
   [], [], "Time Leather", status="needs-review", **EDP)

# 4 Time Oud (Unisex) – woody oriental Morele only
FS("3534886897272", "Cavalier", "Cavalier Time Oud Eau de Parfum 100ml", "Unisex", "100", "19.99", 5, [],
   "Unisex Eau de Parfum", "Evenings and cooler days; autumn and winter",
   "A warm, intense unisex Eau de Parfum from Cavalier's Time collection, built around the theme of oud.",
   "Cavalier Time Oud Eau de Parfum 100ml is a unisex fragrance from the Time collection. Oud – the rich, resinous wood treasured in Middle Eastern perfumery – gives the scent its name, and retailers describe it as warm and intense, a fragrance for cooler days rather than summer heat. Its full notes have not been published, so we don't list them; as an Eau de Parfum it has more depth than a lighter Eau de Toilette.",
   [("Warm and intense", "a cosy, enveloping style for cooler weather."),
    ("Oud-inspired", "a budget-friendly way to try an oud-themed scent."),
    ("Shareable", "unisex, so it works for anyone in the house."),
    ("Great value", CHEAP)],
   [("Does Time Oud smell like real oud?", "It is an oud-themed fragrance described as warm and intense. The exact notes have not been published, so we can't say which ingredients it uses."),
    ("When should I wear Time Oud?", "Its warmth suits autumn and winter, evenings and cooler days best."),
    ("Is it suitable for men and women?", "Yes, it is made as a unisex fragrance.")],
   NR + "EAN matched on Morele.net (unisex, EDP 100ml, family woody oriental, 'warm and intense, for cooler days' – one source only, family not used as metafield). kaina24.lt lists it unisex EDP 100ml." + NOFAM + CAV + AW,
   "Cavalier Time Oud Eau de Parfum 100ml – Unisex Oud Fragrance",
   "Shop Cavalier Time Oud 100ml Eau de Parfum, a warm, intense unisex fragrance from the Time collection, made for autumn, winter and evenings.",
   [], [], "Time Oud", status="needs-review", **EDP)

# 5 Tobacco (Men) – tobacco + spicy agreed (Morele + noon title); pyramid single-source
FS("3534886897289", "Cavalier", "Cavalier Tobacco Eau de Parfum 100ml", "Men", "100", "19.99", 5, [],
   "Spicy · Warm", "Evenings, smart-casual plans and cold weather; autumn and winter",
   "A warm, spicy men's scent where tobacco leads the way, rich and comforting rather than sharp.",
   "Cavalier Tobacco Eau de Parfum 100ml is a men's fragrance that does exactly what its name promises: tobacco sits at its centre, warmed by spice for a rounded, inviting character. Rather than the smell of smoke, think of the warm, rounded richness of tobacco leaf – a scent that feels at home in a heavy coat on a cold evening. The Eau de Parfum concentration gives it a fuller, longer-lasting trail than an Eau de Toilette.",
   [("Tobacco done warmly", "rich and comforting rather than ashy or harsh."),
    ("Winter-ready", "a cosy, spicy scent for cold days and long evenings."),
    ("Grown-up character", "a classic, masculine theme with plenty of presence."),
    ("Great value", CHEAP)],
   [("Does Tobacco smell like cigarettes?", "No. It is built on the warm character of tobacco with spices, not stale smoke."),
    ("When should I wear Cavalier Tobacco?", "It shines in autumn and winter and in the evening, when its warmth feels most natural."),
    ("Is it a good gift for him?", "Yes – tobacco scents are a popular men's choice, and a full 100ml Eau de Parfum at this price is an easy present.")],
   "needs-review: only tobacco and spices agreed by 2 sources – no notes list. EAN matched on Morele.net (men, EDP 100ml, woody; pyramid tobacco, spices / vanilla, cocoa, tonka / dried fruits, woods – single source, not used). noon UAE title 'The Cavalier Tobacco Paris 100ml … Warm Spicy & Smoky … Honey and Floral Touch' (conflicts on honey/floral). parfumurile.ro lists it men EDP 100ml." + CAV + AW,
   "Cavalier Tobacco Eau de Parfum 100ml – Men's Spicy Tobacco Fragrance",
   "Shop Cavalier Tobacco 100ml Eau de Parfum for men, a warm, spicy tobacco fragrance with a rich, comforting trail for autumn and winter evenings.",
   ["Spicy"], ["Spicy"], "Tobacco", status="needs-review", **EDP)

# 6 Versai Pour Homme (Men) – no scent data
FS("3534886897296", "Cavalier", "Cavalier Versai Pour Homme Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Men's Eau de Parfum", "Everyday wear, work and weekends; all year round",
   "A smart, easy-going men's Eau de Parfum for every day, from the office to the weekend.",
   "Cavalier Versai Pour Homme Eau de Parfum 100ml is a men's fragrance – 'pour homme' simply means 'for men'. It is an uncomplicated everyday choice in a generous 100ml bottle. Its notes have not been published, so we don't list them or guess at them; as an Eau de Parfum it is richer and longer-lasting than a lighter Eau de Toilette.",
   [("Everyday staple", "a reliable scent to reach for on workdays and weekends."),
    ("Generous size", "100ml to see you through months of daily wear."),
    ("Easy present", "a simple, affordable gift for him."),
    ("Great value", CHEAP)],
   [("What does Versai Pour Homme smell like?", "The notes have not been published, so we can't describe it note by note. If you would like more detail before buying, please get in touch."),
    ("Is it only for men?", "It is made as a men's fragrance, but anyone who likes it can wear it."),
    ("Is this an Eau de Parfum or Eau de Toilette?", "It is an Eau de Parfum, a richer concentration than Eau de Toilette, in a 100ml bottle.")],
   NR + "EAN matched on Morele.net ('Cavalier Versai EDP 100 ml', men, scent family 'no data'). bigbox.lt lists 'Cavalier Versai EDP 100ml' for men. Neither source uses 'Pour Homme' – supplier name kept. Name echoes a designer brand – no comparison used (trademark/name-rights check advised)." + NOFAM + CAV + AW,
   "Cavalier Versai Pour Homme Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier Versai Pour Homme 100ml Eau de Parfum for men, a smart, easy-going everyday fragrance for the office, weekends and evenings out.",
   [], [], "Versai Pour Homme", status="needs-review", **EDP)

# 7 Versus Black Crystal (Women) – no scent data
FS("3534886898095", "Cavalier", "Cavalier Versus Black Crystal Eau de Parfum 100ml", "Women", "100", "19.49", 5, [],
   "Women's Eau de Parfum", "Evenings, dates and special occasions; all year round",
   "An elegant, sensual women's Eau de Parfum with a sophisticated, after-dark feel.",
   "Cavalier Versus Black Crystal Eau de Parfum 100ml is a women's fragrance described by retailers as elegant, sensual and sophisticated. The 'black crystal' name sets the mood: polished, glamorous and made for evening rather than the school run. Its notes have not been published, so we don't list them; the Eau de Parfum concentration gives it more depth than an Eau de Toilette.",
   [("Evening glamour", "an elegant choice for dinners, dates and celebrations."),
    ("Sensual mood", "a sophisticated, grown-up style."),
    ("Gift-friendly", "an affordable present that still feels special."),
    ("Great value", CHEAP)],
   [("What is Versus Black Crystal like?", "Retailers describe it as elegant, sensual and sophisticated. Its notes have not been published, so we don't list them."),
    ("When is the best time to wear it?", "Its glamorous, sensual character makes it a natural choice for evenings and special occasions."),
    ("Is it a good gift for her?", "Yes – a full 100ml women's Eau de Parfum at an easy price makes a thoughtful present.")],
   NR + "EAN matched on Morele.net ('Orchid Cavalier Versus Black Crystal EDP 100ml', women, 'elegant, sensual, sophisticated', no notes). fasnacht24.ch search title 'Cavalier Versus Black Crystal EDP für Frauen 100 ml' (page not readable). Morele lists the brand field as 'Orchid' with producer Cavalier – check box branding. Name echoes designer scents – no comparison used." + NOFAM + CAV + AW,
   "Cavalier Versus Black Crystal Eau de Parfum 100ml – Women's Fragrance",
   "Shop Cavalier Versus Black Crystal 100ml Eau de Parfum for women, an elegant, sensual fragrance for evenings, dates and those special nights out.",
   [], [], "Versus Black Crystal", status="needs-review", **EDP)

# 8 You (Men) – warm & sweet Morele only
FS("3534886897302", "Cavalier", "Cavalier You Eau de Parfum 100ml", "Men", "100", "19.49", 5, [],
   "Men's Eau de Parfum", "Evenings, dates and cooler days; all year round",
   "A warm, gently sweet men's Eau de Parfum with an easy, approachable charm.",
   "Cavalier You Eau de Parfum 100ml is a men's fragrance described by a retailer as built on warm and sweet notes – an inviting, close-to-the-skin style rather than a sharp, sporty one. It is the kind of scent that feels personal, as its name suggests. The full notes have not been published, so we don't list them; as an Eau de Parfum it has more richness than an Eau de Toilette.",
   [("Warm and inviting", "a soft, approachable style that people notice up close."),
    ("Date-night pick", "a natural choice for evenings and time together."),
    ("Easy gift", "a simple present – the name says the rest."),
    ("Great value", CHEAP)],
   [("What does Cavalier You smell like?", "It is described as warm and gently sweet. Full notes have not been published, so we don't list them."),
    ("When should I wear it?", "Its warmth suits evenings, dates and cooler days, though it is easy enough to wear any time."),
    ("Is it a good gift for him?", "Yes – a full 100ml men's Eau de Parfum at this price makes an easy, thoughtful present.")],
   NR + "EAN matched on Morele.net (men, EDP 100ml, 'warm and sweet notes', perfumer 'Cecile Matton' – unverified single source, not used). hind.ee lists it men EDP 100ml (page not readable)." + NOFAM + CAV + AW,
   "Cavalier You Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier You 100ml Eau de Parfum for men, a warm, gently sweet fragrance with easy, approachable charm for evenings, dates and cooler days.",
   [], [], "You", status="needs-review", **EDP)

# 9 Cerruti Image (Woman) EDT 75ml
FS("5050456523757", "Cerruti", "Cerruti Image Eau de Toilette 75ml", "Women", "75", "21.49", 5,
   [("Top", "Grapefruit, Green Leaves, Pimento"), ("Heart", "Gentian Root, Water Mint, Mineral Accord"),
    ("Base", "Cedar, Amber, Birch")],
   "Fresh · Citrus · Woody", "Daytime, office and warm weather; spring and summer",
   "A crisp, airy women's scent of tangy grapefruit, cool water mint and pale cedar.",
   "Cerruti Image Eau de Toilette 75ml is the women's Image fragrance (also sold as Image Woman), created by perfumer Harry Frémont and launched in 2000. It opens bright and green, with juicy grapefruit and crushed leaves sharpened by a pinch of pimento. The heart turns cool and clean with water mint and gentian root over a mineral, almost stony accord, and it dries down to a soft base of cedar, amber and birch. The result is fresh, understated and quietly modern – a clean-skin scent rather than a sweet one.",
   [("Clean and cool", "a fresh, minty-citrus feel that is easy to wear in warm weather."),
    ("Understated style", "polished enough for the office, never overpowering."),
    ("A modern classic", "a turn-of-the-millennium Cerruti still loved for its crisp, minimalist feel."),
    ("Great price", "a designer Eau de Toilette at an everyday price.")],
   [("What does Cerruti Image smell like?", "Like a fresh morning: tart grapefruit and green leaves, then cool mint over a clean, mineral heart, settling into soft woods and a little amber warmth."),
    ("Is this the men's or women's Cerruti Image?", "This is the women's version, Image Woman, launched in 2000. The men's Image from 1998 is a different fragrance."),
    ("When is the best time to wear it?", "Its fresh, citrusy character is perfect for daytime, the office and spring and summer days.")],
   "EAN 5050456523757 matched on The Perfume Shop ('Cerruti Image Eau de Toilette Spray 75ML', women's, family Fresh, notes top/heart) and The Virtual Mall UK (women, EDT 75ml, full pyramid). Pyramid agreed by Parfumo (Image Femme, 2000, Harry Frémont) and Virtual Mall; Osmoz agrees (no leather) – leather left out of base. The Perfume Shop gives launch 2002 vs 2000 (Parfumo, Osmoz) – 2000 used. Women." + AW,
   "Cerruti Image Eau de Toilette 75ml – Women's Fresh Citrus Fragrance",
   "Shop Cerruti Image 75ml Eau de Toilette for women. A crisp, fresh citrus scent with grapefruit, water mint, cedar and amber. Free UK delivery over £40.",
   ["Fresh", "Citrus", "Woody"], ["Fresh", "Citrus", "Woody"], "Image (Woman)", volume="75ml / 2.5 fl oz", **EDT)

# 10 DKNY Be Delicious gift set
t = "DKNY Be Delicious Eau de Parfum 100ml Gift Set"
FS("0085715961051", "DKNY", t, "Women", "100", "53.99", 5,
   [("Top", "Apple, Cucumber, Grapefruit"), ("Heart", "Magnolia, Tuberose, Lily of the Valley, Rose, Violet"),
    ("Base", "Sandalwood, White Amber, Woody Notes")],
   "Fruity · Floral · Fresh", "Daytime, weekends and gifting; spring and summer, worn all year",
   "The iconic big-apple scent: crisp green apple, cool cucumber and a soft bouquet of magnolia and rose.",
   "DKNY Be Delicious Eau de Parfum 100ml Gift Set is a women's fragrance set built around Be Delicious, the 2004 fragrance by perfumer Maurice Roucel that put an apple-shaped bottle on dressing tables everywhere. It opens with a crunchy bite of apple brightened by cucumber and grapefruit, as fresh as a New York morning. The heart softens into magnolia, tuberose, lily of the valley, rose and violet, and the scent settles on a smooth base of sandalwood and white amber. Alongside the full-size bottle you get a 15ml travel spray and a matching shower mousse to layer the scent from the shower onwards.",
   [("Iconic apple bottle", "the famous apple-shaped flacon looks as good on the dressing table as it does in the box."),
    ("Layer from the shower", "start with the shower mousse, then spray for a fuller, longer-lasting scent."),
    ("Take it with you", "the 15ml travel spray slips into a handbag for top-ups on the go."),
    ("Ready to give", "a complete, boxed present for birthdays and Christmas.")],
   [("What's in the DKNY Be Delicious gift set?", "Be Delicious Eau de Parfum 100ml, a Be Delicious Eau de Parfum 15ml travel spray and a 150ml Be Delicious shower mousse."),
    ("What does Be Delicious smell like?", "Like biting into a cold green apple: crisp and juicy with a cool cucumber freshness, then a soft floral heart of magnolia and rose and a smooth, woody finish."),
    ("Is it a good gift for a first designer fragrance?", "Yes. Its fresh, fruity style is easy to love, and the set gives her a full bottle, a travel size and a shower mousse in one box.")],
   "EAN 0085715961051 matched on Superdrug marketplace mp-00482046, PerfumeOutlet.eu and p-eleven.com: EDP 100ml + EDP 15ml + 150ml shower mousse, women. (Alt EAN 0085715961143 on another Superdrug listing calls the 150ml a 'Shimmer Mist' – probably an error; check box.) Notes agreed by Tesco and Notino (LookFantastic, Marie Claire support); Notino puts magnolia in top. Family fruity floral (Notino, Superdrug, Marie Claire). 2004, Maurice Roucel (ScentAdvice, NST). Women." + AW,
   "DKNY Be Delicious Eau de Parfum 100ml Gift Set – Women's Fruity Floral",
   "Shop the DKNY Be Delicious 100ml Eau de Parfum gift set with 15ml travel spray and shower mousse. A crisp apple fruity floral for women. Free UK delivery.",
   ["Fruity", "Floral", "Fresh"], ["Fruity", "Floral", "Fresh"], "Be Delicious Gift Set",
   extra_blocks=[("What's Inside", ul(["Be Delicious Eau de Parfum 100ml", "Be Delicious Eau de Parfum 15ml travel spray", "Be Delicious Shower Mousse 150ml"]))],
   volume="100ml + 15ml Eau de Parfum, 150ml Shower Mousse")

write_outputs()
