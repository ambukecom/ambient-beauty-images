import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
CAV = (" Brand: no brand website, Fragrantica or Parfumo entry found; range sold via Morele.net (PL), noon.com UAE "
       "(Divina Perfumes LLC, Dubai) and EU marketplaces. Country of origin unclear (Morele says France, seller in Dubai) – not stated in listing.")

# 1 Armaf Odyssey Pink Pop
t = "Armaf Odyssey Pink Pop Eau de Parfum 100ml"
FS("6295199818459", "Armaf", t, "Women", "100", "31.49", 5,
   [("Top", "Mandarin, Peach, Raspberry, Strawberry, Pineapple, Apple"),
    ("Heart", "Orange Blossom, Jasmine, Magnolia, Rose, Coconut, Amber"),
    ("Base", "Vanilla, Sandalwood, Musk, Amber")],
   "Floral · Fruity · Gourmand", "Daytime, parties and holidays; spring and summer",
   "A playful burst of juicy peach, strawberry and pineapple melting into creamy coconut and vanilla.",
   "Armaf Odyssey Pink Pop Eau de Parfum 100ml is a fun, fruity women's fragrance and one of the newest additions to Armaf's Odyssey line. It opens like a bowl of mixed fruit – sparkling mandarin, ripe peach, raspberry, strawberry, pineapple and crisp apple. As it settles, a bouquet of orange blossom, jasmine, magnolia and rose comes through, softened by a tropical hint of coconut and a glow of amber. The dry-down is smooth and comforting, with vanilla, sandalwood and musk keeping the sweetness soft and warm, so it lives up to its 'pop' name from first spray to last.",
   [("Pure feel-good energy", "bright, candy-like fruit makes it an instant mood-lifter."),
    ("Sweet but balanced", "white flowers and a creamy sandalwood-musk base stop it from becoming sugary."),
    ("Great value", "a full 100ml Eau de Parfum at an everyday price, so you can spray generously."),
    ("Fun gift", "an easy present for anyone who loves fruity, gourmand perfumes.")],
   [("What does Odyssey Pink Pop smell like?", "Think of a tropical fruit cocktail – peach, strawberry and pineapple – served next to a vase of white flowers, finishing on a soft coconut-vanilla cream that sits close to the skin."),
    ("Is Pink Pop suitable for daytime?", "Yes. Its juicy, cheerful opening suits days out, holidays and parties, and the vanilla base gives it enough warmth for an evening too."),
    ("How is it different from other Armaf Odyssey perfumes?", "The Odyssey range spans many characters. Pink Pop is the fruity-gourmand women's edition, built around mixed fruit, white flowers and coconut-vanilla rather than the fresher or woodier styles in the line.")],
   "EAN matched on bjutip.com ('Armaf Odyssey Pink Pop EDP W 100 ml'). Notes agreed by bjutip, scento.com, emiratesoud.co.uk, arabicparfums.com (amber listed in heart and base by all). 2026 launch (arabicparfums, scentadvice). No Fragrantica/Parfumo page yet. Women." + AW,
   "Armaf Odyssey Pink Pop Eau de Parfum 100ml – Women's Fruity Gourmand",
   "Shop Armaf Odyssey Pink Pop 100ml Eau de Parfum for women. A fruity gourmand floral with peach, strawberry, coconut and vanilla. Free UK delivery over £40.",
   ["Fruity", "Floral", "Gourmand"], ["Fruity", "Floral", "Vanilla"], "Odyssey Pink Pop", **EDP)

# 2 Britney Spears Fantasy Intimate Edition
t = "Britney Spears Fantasy Intimate Edition Eau de Parfum 100ml"
FS("0719346191814", "Britney Spears", t, "Women", "100", "28.49", 5,
   [("Top", "Lychee, Violet Leaf, Lemon"), ("Heart", "Lily of the Valley, Jasmine, Brown Sugar"),
    ("Base", "Vanilla, Heliotrope, White Musk, Benzoin")],
   "Floral · Fruity · Sweet", "Date nights, cosy evenings and everyday wear; autumn and winter",
   "A soft, sensual take on Fantasy: juicy lychee, delicate lily of the valley and a warm brown-sugar vanilla glow.",
   "Britney Spears Fantasy Intimate Edition Eau de Parfum 100ml is a women's flanker of the iconic Fantasy, launched in 2015 and named after Britney's Intimate lingerie line. It opens with sweet lychee, green violet leaf and a squeeze of lemon. The heart is softer and more romantic than the original, with lily of the valley and jasmine wrapped in a caramel-like touch of brown sugar. It dries down to a warm, skin-close blend of vanilla, powdery heliotrope, white musk and resinous benzoin – the 'intimate' side of Fantasy, cosier and more sensual than playful.",
   [("Fantasy, grown up", "keeps the signature sweetness but trades the cupcake fun for a softer, more sensual mood."),
    ("Snuggly warmth", "brown sugar, vanilla and benzoin make it feel like a cashmere jumper on cold days."),
    ("Collector's favourite", "the white bottle with pink crystals stands out in any Fantasy collection."),
    ("Easy to gift", "a full 100ml of a much-loved celebrity fragrance at a friendly price.")],
   [("How is Fantasy Intimate Edition different from the original Fantasy?", "The original is a playful sweet gourmand with kiwi, cupcake and white chocolate. Intimate Edition is softer and more romantic, built on lychee, lily of the valley, jasmine and a warm vanilla-benzoin base."),
    ("Is it very sweet?", "It is sweet, but in a soft, powdery way: the brown sugar and vanilla are balanced by green violet leaf, lemon and powdery heliotrope, so it feels cosy rather than sugary."),
    ("When is the best time to wear it?", "Its warm, skin-like base makes it lovely for evenings, dates and the cooler months, while the light floral heart keeps it wearable during the day.")],
   "EAN matched on theperfumespot.com (UPC 719346191814, 3.3 oz EDP) and fruugo.ie (100ml EDP); supplier stockfile also lists alt EAN 7640372090075 (Superdrug uses it). Notes agreed by Boots, theperfumespot, fruugo, Perfumania, justmylook (sources say 'Laotian benzoin' – written as benzoin; 'Italian lemon' – written as lemon; ozone/genet only in some sources, left out). Launched 2015 (nstperfume, musingsofamuse, Bustle). White bottle with pink crystals (2 sources). Women." + AW,
   "Britney Spears Fantasy Intimate Edition Eau de Parfum 100ml – Women",
   "Shop Britney Spears Fantasy Intimate Edition 100ml Eau de Parfum for women. A soft floral with lychee, jasmine and vanilla. Free UK delivery over £40.",
   ["Floral", "Fruity", "Gourmand"], ["Floral", "Fruity", "Vanilla"], "Fantasy Intimate Edition", **EDP)

# 3 Calvin Klein Euphoria 50ml
t = "Calvin Klein Euphoria Eau de Parfum 50ml"
FS("0088300162543", "Calvin Klein", t, "Women", "50", "45.49", 5,
   [("Top", "Pomegranate, Persimmon, Green Notes"), ("Heart", "Black Orchid, Lotus Blossom"),
    ("Base", "Mahogany, Amber, Black Violet, Cream Accord")],
   "Floral · Oriental · Woody", "Evenings, dinners and special occasions; autumn and winter",
   "A dark, seductive floral of juicy pomegranate, exotic black orchid and creamy amber woods.",
   "Calvin Klein Euphoria Eau de Parfum 50ml is the original women's Euphoria, launched in 2005 and created by Dominique Ropion, Carlos Benaïm and Loc Dong. It opens with a fresh, fruity contrast of pomegranate and persimmon lifted by green notes. At its heart, a lush black orchid and lotus blossom bring an exotic, slightly mysterious floral depth. The dry-down is rich and sensual, with mahogany wood, liquid amber, black violet and a soft cream accord lingering warmly on the skin – a modern classic that still feels bold and glamorous.",
   [("A modern icon", "one of Calvin Klein's best-loved women's fragrances, admired for its daring, sensual character."),
    ("Made for evening", "creamy amber and dark woods give it real presence after dark."),
    ("Striking bottle", "a glass-and-metal flacon shaped like a blooming orchid, holding the signature purple juice."),
    ("Perfect size", "the 50ml bottle is ideal as a gift or for trying a classic for the first time.")],
   [("What does Calvin Klein Euphoria smell like?", "Like biting into a pomegranate in a dimly lit hothouse: tart, juicy fruit first, then a rich, velvety orchid, settling into warm, creamy amber and polished wood."),
    ("Is this the original Euphoria for women?", "Yes. This is the original 2005 Euphoria Eau de Parfum for women, not Euphoria Men, My Euphoria or one of the Euphoria Elixir editions."),
    ("Is Euphoria suitable for the office?", "It is a rich, sensual scent, so one or two sprays work for daytime, but it truly shines in the evening and in cooler months.")],
   "EAN matched on Superdrug ('Calvin Klein Euphoria Eau de Parfum for Women 50ml'), upcitemdb (1.7 oz), tendance-parfums, brilanteshop.ie; stockfile alt EAN 0088300162550. Notes agreed by Osmoz, tendance-parfums, scentadvice, The Perfume Shop, Superdrug (champaca/musk only in some – left out). 2005, Ropion/Benaïm/Dong (Osmoz, tendance, scentadvice). Orchid-shaped glass and metal bottle (Osmoz, tendance, Boots). Women. Store already has 160ml EDP and Euphoria Men – not duplicates." + AW,
   "Calvin Klein Euphoria Eau de Parfum 50ml – Women's Floral Oriental",
   "Shop Calvin Klein Euphoria 50ml Eau de Parfum for women. A sensual floral oriental with pomegranate, black orchid and amber. Free UK delivery over £40.",
   ["Floral", "Oriental", "Woody"], ["Floral", "Fruity", "Oriental"], "Euphoria", **EDP)

# 4 Cavalier Alor Homme Sport
t = "Cavalier Alor Homme Sport Eau de Parfum 100ml"
FS("3534886898019", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Fresh · Aromatic", "Everyday wear, the gym bag and casual weekends; all year round",
   "A fresh, sporty men's scent with an aromatic lift and a soft vanilla finish.",
   "Cavalier Alor Homme Sport Eau de Parfum 100ml is a men's fragrance with a fresh, sporty character. Retailers describe it as fresh and aromatic, opening with a clean, energising feel and settling into a smooth finish with a gentle touch of vanilla. Its easy-going style makes it a versatile everyday scent, while the Eau de Parfum concentration gives it more depth than a light body spray.",
   [("Fresh and sporty", "a clean, energetic scent that suits active days and casual plans."),
    ("Everyday versatility", "easy to wear to work, the gym or the weekend."),
    ("Generous 100ml", "a large bottle at a budget-friendly price, so you can spray freely."),
    ("Simple gift", "a practical present for men who like fresh, uncomplicated fragrances.")],
   [("What kind of scent is Alor Homme Sport?", "It is a fresh, aromatic men's fragrance with a sporty feel and a soft vanilla touch in the dry-down."),
    ("Is it suitable for the gym or the office?", "Yes. Its fresh, clean style is easy to wear in both, and one or two sprays are enough for a light, pleasant trail."),
    ("Is it sold under the name Alor Sport too?", "Some retailers shorten the name to 'Alor Sport'. It is the same Cavalier Eau de Parfum 100ml.")],
   "needs-review: no scent pyramid found in 2 sources – listing kept general. EAN matched on Morele.net ('Cavalier Alor Sport EDP 100 ml', men). Name 'Alor Homme Sport' on noon.com and linea-debella; 'Alor Sport' on Morele and hind.ee. Fresh/aromatic + vanilla touch agreed by noon title and linea-debella (slug only); Morele says woody group. Name echoes a designer scent – no 'inspired by' claim made (trademark risk)." + CAV + AW,
   "Cavalier Alor Homme Sport Eau de Parfum 100ml – Men's Fresh Fragrance",
   "Shop Cavalier Alor Homme Sport 100ml Eau de Parfum for men, a fresh, aromatic sporty scent with a soft vanilla touch. Free UK delivery over £40.",
   ["Fresh", "Aromatic"], ["Fresh"], "Alor Homme Sport", status="needs-review", **EDP)

# 5 Cavalier Alton
t = "Cavalier Alton Eau de Parfum 100ml"
FS("3534886897319", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Spicy · Warm", "Evenings, formal occasions and dinners; autumn and winter",
   "A warm, spicy men's Eau de Parfum made for evenings and dressed-up occasions.",
   "Cavalier Alton Eau de Parfum 100ml is a men's fragrance with a warm, spicy character. Retailers place it in the spicy family and recommend it for formal and evening wear, where its richer, more enveloping feel comes into its own. As an Eau de Parfum it has a fuller presence than a light fresh scent, making it a good choice for colder days and nights out.",
   [("Warm and spicy", "a cosy, confident style that suits cooler weather."),
    ("Dressed-up feel", "made for evenings, dinners and formal events."),
    ("Big bottle, small price", "a 100ml Eau de Parfum that is easy on the wallet."),
    ("Easy gift", "a smart choice for someone who prefers warm, spicy scents.")],
   [("What does Cavalier Alton smell like?", "It is a warm, spicy fragrance – richer and more enveloping than a fresh citrus scent."),
    ("When should I wear Alton?", "It is best suited to evenings, formal occasions and the autumn and winter months."),
    ("Can women wear Alton?", "It is sold as a men's fragrance, though one retailer lists it as unisex – anyone who enjoys warm, spicy scents can wear it.")],
   "needs-review: no scent pyramid found in 2 sources – listing kept general. EAN matched on Morele.net ('Cavalier Alton EDP 100 ml'); hind.ee lists it (EAN not seen). Spicy agreed by Morele (spicy group, formal/evening) and noon title ('warm spicy, coffee & musky… almond' – coffee/musk/almond single source, left out). Gender: supplier + Morele + hind.ee = men; noon says unisex – kept Men." + CAV + AW,
   "Cavalier Alton Eau de Parfum 100ml – Men's Warm Spicy Fragrance",
   "Shop Cavalier Alton 100ml Eau de Parfum for men, a warm and spicy fragrance made for evenings, dinners and formal occasions. Free UK delivery over £40.",
   ["Spicy"], ["Spicy"], "Alton", status="needs-review", **EDP)

# 6 Cavalier Avenue
t = "Cavalier Avenue Eau de Parfum 100ml"
FS("3534886897326", "Cavalier", t, "Men", "100", "19.99", 5, [],
   "Men's Eau de Parfum", "Everyday wear and smart-casual occasions; all year round",
   "An elegant, everyday men's Eau de Parfum in a generous 100ml bottle.",
   "Cavalier Avenue Eau de Parfum 100ml is a men's fragrance described by retailers as an elegant scent for everyday wear. Its Eau de Parfum concentration gives it more depth and staying power than a body spray or Eau de Toilette, and the large 100ml bottle makes it a practical signature scent for daily use.",
   [("Everyday elegance", "a smart, easy-to-wear men's scent for work and weekends."),
    ("Eau de Parfum strength", "a richer concentration than an Eau de Toilette."),
    ("Great value", "a 100ml bottle at an affordable price."),
    ("Practical present", "a simple, useful gift for the man who likes to smell put-together.")],
   [("Is Cavalier Avenue an Eau de Parfum?", "Yes. It is an Eau de Parfum in a 100ml spray bottle."),
    ("Is it suitable for everyday wear?", "Yes. It is presented as an elegant everyday men's fragrance, suitable for work and smart-casual occasions."),
    ("Who is Cavalier Avenue for?", "It is made for men who want an affordable, elegant fragrance to wear daily.")],
   "needs-review: no notes or scent family found in any source – listing kept very general. EAN matched on Morele.net ('Cavalier Avenue EDP 100 ml', men; its text also says 'woda toaletowa' – spec field and supplier say EDP); hind.ee lists 'Cavalier Avenue EDP 100 ml' men. No olfactory metafields set." + CAV + AW,
   "Cavalier Avenue Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier Avenue 100ml Eau de Parfum for men, an elegant everyday fragrance in a generous spray bottle at a friendly price. Free UK delivery over £40.",
   [], [], "Avenue", status="needs-review", **EDP)

# 7 Cavalier Baraccat Red 540
t = "Cavalier Baraccat Red 540 Eau de Parfum 100ml"
FS("3534886897333", "Cavalier", t, "Unisex", "100", "19.99", 5, [],
   "Unisex Eau de Parfum", "Evenings and special occasions; all year round",
   "A unisex Eau de Parfum with a bold red name and an elegant, refined character.",
   "Cavalier Baraccat Red 540 Eau de Parfum 100ml is a unisex fragrance that retailers describe as elegant and made with refined ingredients. It is designed to be shared and worn by anyone, and its Eau de Parfum concentration gives it a fuller presence on the skin than a lighter Eau de Toilette.",
   [("Made to share", "a unisex fragrance that suits any style."),
    ("Eau de Parfum depth", "a richer concentration for a more noticeable trail."),
    ("Big 100ml bottle", "plenty to enjoy at a modest price."),
    ("Gift for anyone", "no need to guess – it is made for everyone.")],
   [("Is Baraccat Red 540 unisex?", "Yes. It is sold as a unisex Eau de Parfum, so it can be worn by anyone."),
    ("What size is the bottle?", "It is a 100ml Eau de Parfum spray."),
    ("Is this the same as other 'Baraccat' perfumes?", "This listing is specifically the Cavalier Baraccat Red 540 Eau de Parfum 100ml with barcode 3534886897333; other brands use similar names for different fragrances.")],
   "needs-review: no notes or scent family found in any source – listing kept very general. EAN 3534886897333 matched on Morele.net ('Cavalier Baraccat Red 540 EDP 100ml', unisex); Morele also has a second listing with EAN 3534886897340 – check stock is …333. hind.ee lists 'Baraccat Red 540' and 'Baraccat 540 Red' unisex. No olfactory metafields set. Name echoes a designer scent – no 'inspired by' claim made." + CAV + AW,
   "Cavalier Baraccat Red 540 Eau de Parfum 100ml – Unisex Fragrance",
   "Shop Cavalier Baraccat Red 540 100ml Eau de Parfum, a unisex fragrance with an elegant, refined character for evenings and special occasions.",
   [], [], "Baraccat Red 540", status="needs-review", **EDP)

# 8 Cavalier Billionaire
t = "Cavalier Billionaire Eau de Parfum 100ml"
FS("3534886898064", "Cavalier", t, "Men", "100", "19.49", 5, [],
   "Men's Eau de Parfum", "Nights out and occasions where you want to make an impression; all year round",
   "A confident men's Eau de Parfum with a name that sets the tone for nights out.",
   "Cavalier Billionaire Eau de Parfum 100ml is a men's fragrance with a confident, statement-making name. As an Eau de Parfum it offers more depth and presence than an Eau de Toilette, and the generous 100ml spray makes it an easy choice for regular wear or nights out.",
   [("Confident character", "a name and style made for making an entrance."),
    ("Eau de Parfum concentration", "a richer formula than an Eau de Toilette."),
    ("Generous bottle", "100ml at an affordable price."),
    ("Fun gift", "a light-hearted present with a big-ticket name.")],
   [("Is Cavalier Billionaire a men's fragrance?", "Yes. It is sold as a men's Eau de Parfum."),
    ("Is it the same as other perfumes called 'Billionaire'?", "No. Several brands use the name; this is the Cavalier Billionaire Eau de Parfum 100ml with barcode 3534886898064."),
    ("What occasions suit Billionaire?", "Its Eau de Parfum strength and confident style make it a good choice for evenings out and occasions where you want to stand out.")],
   "needs-review: no notes or scent family found in any source – listing kept very general. EAN matched on Morele.net ('Cavalier Billionaire EDP 100 ml', men) and eBay.it item 168570143866 (MPN 0803|3534886898064, 'per uomini'). linea-debella calls it 'Cavalier 1 Billionaire' – '1' unconfirmed, not used. Not Rivoli 'The Billionaire' or Fragrance World 'One Billionaire'. No olfactory metafields set." + CAV + AW,
   "Cavalier Billionaire Eau de Parfum 100ml – Men's Fragrance",
   "Shop Cavalier Billionaire 100ml Eau de Parfum for men, a confident evening fragrance in a generous spray at a friendly price. Free UK delivery over £40.",
   [], [], "Billionaire", status="needs-review", **EDP)

# 9 Cavalier Black Opal
t = "Cavalier Black Opal Eau de Parfum 100ml"
FS("3534886898026", "Cavalier", t, "Women", "100", "19.49", 5, [],
   "Gourmand · Floral", "Evenings, dates and cosy nights; autumn and winter",
   "A warm, gourmand women's scent built around coffee and vanilla with a white-floral touch.",
   "Cavalier Black Opal Eau de Parfum 100ml is a women's gourmand floral. Retailers describe it as built around rich coffee and sweet vanilla, softened by a white-floral, jasmine-like touch. The result is warm, addictive and a little mysterious, perfect for evenings and the colder months, with the depth you expect from an Eau de Parfum.",
   [("Coffee and vanilla", "a cosy, moreish pairing that feels indulgent and modern."),
    ("Evening glamour", "warm and sensual enough for dates and nights out."),
    ("Affordable luxury", "a full 100ml Eau de Parfum at a friendly price."),
    ("Easy gift", "a great choice for anyone who loves sweet, gourmand perfumes.")],
   [("What does Cavalier Black Opal smell like?", "Like a warm coffee with vanilla, brightened by a soft white flower – sweet, cosy and slightly mysterious."),
    ("Is Black Opal a sweet perfume?", "Yes, it leans gourmand thanks to its coffee and vanilla, with a floral touch keeping it from feeling heavy."),
    ("When is the best time to wear it?", "It suits evenings, dates and autumn and winter days best, when warm, gourmand scents really shine.")],
   "needs-review: full pyramid only on Morele.net (pear, pink pepper / coffee, jasmine / cedar, patchouli, vanilla) – not in a 2nd source, so no notes list. Coffee + vanilla agreed by Morele and noon title ('Vanilla, Coffee & White Floral'); jasmine Morele + linea-debella slug. EAN matched on Morele (women; brand field oddly says 'Orchid'). Not Gissah Black Opal. Name/notes echo a designer scent – no 'inspired by' claim made." + CAV + AW,
   "Cavalier Black Opal Eau de Parfum 100ml – Women's Gourmand Floral",
   "Shop Cavalier Black Opal 100ml Eau de Parfum for women, a warm gourmand floral fragrance built around coffee and vanilla with a white-floral touch.",
   ["Gourmand", "Floral"], ["Vanilla", "Floral"], "Black Opal", status="needs-review", **EDP)

# 10 Cavalier Blue De Chance 90ml
t = "Cavalier Blue De Chance Eau de Parfum 90ml"
FS("3534886896589", "Cavalier", t, "Men", "90", "19.49", 5, [],
   "Men's Eau de Parfum", "Everyday wear and smart occasions; all year round",
   "An elegant, modern men's Eau de Parfum in a 90ml spray.",
   "Cavalier Blue De Chance Eau de Parfum 90ml is a men's fragrance described by its retailer as an elegant scent for modern men. Its Eau de Parfum concentration gives it a fuller presence than an Eau de Toilette, making it a dependable everyday signature at an affordable price.",
   [("Modern and elegant", "a polished men's scent for work and social plans."),
    ("Eau de Parfum strength", "more depth than a light Eau de Toilette."),
    ("Wallet-friendly", "a 90ml Eau de Parfum at a budget price."),
    ("Thoughtful gift", "an easy choice for a partner, father or friend.")],
   [("What size is Blue De Chance?", "It is a 90ml Eau de Parfum spray."),
    ("Is it the same as other perfumes called Blue De Chance?", "No. Other brands sell fragrances with a similar name; this is Cavalier Blue De Chance Eau de Parfum 90ml, barcode 3534886896589."),
    ("Who is it for?", "It is made for men who want an elegant, modern fragrance for everyday wear.")],
   "needs-review: only one web source (Morele.net: 'Cavalier Blue De Chance EDP 90 ml', EAN match, men) plus supplier sheet – no notes or family anywhere, listing kept very general. Not Maison Alhambra Blue De Chance (different EAN). Name close to 'Bleu de Chanel' – trademark risk, owner may prefer not to list. No olfactory metafields set." + CAV + AW,
   "Cavalier Blue De Chance Eau de Parfum 90ml – Men's Fragrance",
   "Shop Cavalier Blue De Chance 90ml Eau de Parfum for men, an elegant and modern everyday fragrance in a convenient spray at a budget-friendly price.",
   [], [], "Blue De Chance", status="needs-review", **EDP)

write_outputs()
