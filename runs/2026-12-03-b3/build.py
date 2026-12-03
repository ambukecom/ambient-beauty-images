import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Maison Alhambra Como Moiselle
t = "Maison Alhambra Como Moiselle Eau de Parfum 100ml"
FS("6291108730089", "Maison Alhambra", t, "Women", "100", "20.99", 1,
   [("Top", "Bergamot, Orange, Mandarin, Orange Blossom"),
    ("Heart", "Turkish Rose, Jasmine, Mimosa, Ylang-Ylang"),
    ("Base", "Patchouli, Vetiver, Tonka Bean, Vanilla, White Musk, Opoponax")],
   "Floral · Oriental · Citrus", "Office, dates and evenings out; all year round",
   "A bright, polished floral that pairs sparkling orange and bergamot with rose and a warm patchouli finish.",
   "Maison Alhambra Como Moiselle Eau de Parfum 100ml is an elegant floral oriental fragrance for women. It opens with a juicy, sunny burst of orange, mandarin and bergamot lifted by orange blossom. The heart turns softly romantic as rose, jasmine, mimosa and ylang-ylang bloom together, and the scent settles into a smooth, slightly earthy base where patchouli and vetiver meet the creamy warmth of tonka, vanilla, opoponax and white musk.",
   [("Fresh yet grown-up", "the citrus opening feels clean and lively, while patchouli gives it a confident, chic edge."),
    ("Works anywhere", "polished enough for the office and warm enough for a dinner date."),
    ("Great value gift", "a full 100ml Eau de Parfum in a stylish bottle that feels far more expensive than it is."),
    ("Soft, lingering trail", "vanilla, tonka and white musk leave a gentle, comforting finish on skin and clothes.")],
   [("What does Como Moiselle smell like?", "Like freshly peeled oranges and a bouquet of roses and jasmine, slowly melting into a warm, softly earthy blend of patchouli, vanilla and musk."),
    ("Is it a fresh or a warm fragrance?", "Both: it starts bright and citrusy, then becomes warmer and more sensual as the floral heart and patchouli base come through, so it suits daytime and evening alike."),
    ("Does it last well?", "As an Eau de Parfum it has a richer concentration than an Eau de Toilette, and its patchouli, vanilla and musk base helps it stay on the skin through the day.")],
   "Notes: identical pyramid on 5 sources (Bjutip, FragranceNet, Just My Look UK, IntenseOud, ArabicParfums). EAN matched on Bjutip ('Alhambra Como Moiselle EDP W 100 ml'). Family amber floral / floral oriental. Women (supplier; Bjutip, Just My Look, IntenseOud). Coco Mademoiselle 'reminiscent' only weakly sourced – left out." + AW,
   "Maison Alhambra Como Moiselle Eau de Parfum 100ml – Women's Floral",
   "Shop Maison Alhambra Como Moiselle 100ml Eau de Parfum for women. A floral oriental with orange, rose and patchouli. Free UK delivery over £40.",
   ["Floral", "Oriental", "Citrus"], ["Floral", "Citrus", "Rose"], "Como Moiselle", **EDP)

# 2 Maison Alhambra Megara 50ml
t = "Maison Alhambra Megara Eau de Parfum 50ml"
FS("6291108735480", "Maison Alhambra", t, "Unisex", "50", "34.99", 2,
   [("Top", "Bergamot, Lemon"), ("Heart", "Calone, Hedione, Seaweed"), ("Base", "Ambroxan, Cedarwood, Musk")],
   "Aquatic · Woody · Fresh", "Daytime, holidays and warm weather; spring and summer",
   "A breezy, salty sea-air scent of lemon, seaweed and ambroxan.",
   "Maison Alhambra Megara Eau de Parfum 50ml is a fresh aquatic woody fragrance for men and women. It opens with a crisp squeeze of lemon and bergamot, then dives into a watery, mineral heart of calone, airy hedione and salty seaweed that evokes a sea breeze on a sunny coast. As it dries down, ambroxan, cedarwood and musk give the freshness a warm, skin-like, slightly woody depth.",
   [("Bottled sea breeze", "salty, watery and clean, like a walk along the shore on a summer morning."),
    ("Made for sharing", "a unisex scent that suits anyone who loves fresh, marine fragrances."),
    ("Effortless everyday wear", "light enough for the office and the gym bag, with an ambroxan base that keeps it polished."),
    ("Travel-friendly size", "the 50ml bottle is easy to take on holiday or keep in a bag.")],
   [("What does Megara smell like?", "Fresh lemon over cool sea air and seaweed, settling into a clean, warm skin scent of ambroxan, cedar and musk. It feels salty and mineral rather than sweet."),
    ("Can both men and women wear Megara?", "Yes. It is a unisex fragrance, and its fresh aquatic style is equally at home on anyone."),
    ("When is Megara best worn?", "It is at its best on warm days, on holiday and in spring and summer, and its clean character also makes it an easy choice for the office.")],
   "Notes: pyramid agreed by Bjutip, ModeSens, FilledWithBarakah UK, Dubai Aroma, ScentVerdict (FragranceNet same notes, no tiers). EAN matched on ModeSens (Megara EDP 1.7 oz, unisex); Bjutip lists the EAN as 100ml in title but 50ml in text – supplier 50ml kept. Family aquatic woody. Unisex. Parfumo 'Megara' is a different 2015 scent – ignored. Megamare inspiration single-source – left out." + AW,
   "Maison Alhambra Megara Eau de Parfum 50ml – Unisex Aquatic Woody",
   "Shop Maison Alhambra Megara 50ml Eau de Parfum, unisex. A fresh aquatic woody scent with lemon, seaweed and ambroxan. Free UK delivery over £40.",
   ["Aquatic", "Woody", "Fresh"], ["Aquatic", "Fresh", "Citrus"], "Megara", **EDP)

# 3 Maison Alhambra Narissa Rose Musc For Her (EAN not found online)
t = "Maison Alhambra Narissa Rose Musc For Her Eau de Parfum 100ml"
FS("6290360591124", "Maison Alhambra", t, "Women", "100", "31.99", 5,
   [("Top", "Bergamot, Pink Pepper, Plum"), ("Heart", "Rose, Tuberose, Musk"), ("Base", "Vanilla")],
   "Floral · Oriental · Musky", "Evenings, special occasions and cooler days; autumn and winter",
   "A soft, romantic rose and musk scent with a juicy plum and pink pepper sparkle.",
   "Maison Alhambra Narissa Rose Musc For Her Eau de Parfum 100ml is a floral oriental fragrance for women. It opens with a lively mix of bergamot, ripe plum and a little pink pepper spice. True to its name, the heart is all rose and musk: velvety rose and creamy tuberose wrapped in a soft, clean musk that feels close and intimate on the skin. It dries down to a smooth, gently sweet veil of vanilla.",
   [("Rose and musk done beautifully", "a velvety rose softened by musk, never sharp or old-fashioned."),
    ("Feminine and sensual", "plum and tuberose add a rich, romantic touch that is perfect for evenings."),
    ("Soft vanilla finish", "the dry-down is warm and comforting, like a favourite cashmere scarf."),
    ("A lovely gift", "an elegant 100ml Eau de Parfum for anyone who loves rose fragrances.")],
   [("What does Narissa Rose Musc smell like?", "Juicy plum and a pinch of pink pepper at first, then a soft cloud of rose, tuberose and clean musk that settles into a gentle, creamy vanilla."),
    ("Is it the same as Narissa For Her?", "No. Narissa Rose Musc For Her is a separate, rose-and-musk focused fragrance in the Narissa line, with its own notes."),
    ("Is it a good gift for a rose lover?", "Yes. Rose and musk sit at the heart of the scent, with plum and vanilla making it warm and wearable, so it is an easy choice for someone who loves romantic floral perfumes.")],
   "NEEDS REVIEW: EAN 6290360591124 not found on any page (searched alone and with name) – please check barcode/box; do not confuse with Narissa For Her (EAN 6291108730218). Notes identical on FragranceNet, Gush, ScentVerdict, Pague Menos. Family floral oriental (Gush, Pague Menos). Women." + AW,
   "Maison Alhambra Narissa Rose Musc For Her Eau de Parfum 100ml",
   "Shop Maison Alhambra Narissa Rose Musc For Her 100ml Eau de Parfum. A floral musky scent with plum, rose, tuberose and vanilla. Free UK delivery over £40.",
   ["Floral", "Oriental", "Musky"], ["Floral", "Rose", "Vanilla"], "Narissa Rose Musc For Her", status="needs-review", **EDP)

# 4 Maison Alhambra Sugar Me Crème Brûlée
t = "Maison Alhambra Sugar Me Crème Brûlée Eau de Parfum 100ml"
FS("6290362349167", "Maison Alhambra", t, "Women", "100", "27.49", 2,
   [("Top", "Caramel, Vanilla"), ("Heart", "Sugar, Milk Cream, Coconut, Tonka Bean"), ("Base", "Amber, Sandalwood, Musk")],
   "Gourmand · Oriental · Vanilla", "Cosy evenings, weekends and cold weather; autumn and winter",
   "A rich, dessert-sweet gourmand of caramel, vanilla and milky cream.",
   "Maison Alhambra Sugar Me Crème Brûlée Eau de Parfum 100ml is a gourmand oriental fragrance for women. Living up to its name, it opens with the toasted sweetness of caramel and vanilla, just like the crackled sugar top of a crème brûlée. The heart turns creamy and indulgent with sugar, milk cream, a touch of coconut and tonka bean, before settling into a warm, cosy base of amber, sandalwood and musk that keeps the sweetness smooth rather than sugary.",
   [("A dessert you can wear", "caramel, cream and vanilla capture the comfort of a crème brûlée."),
    ("Warm and cosy", "amber and sandalwood give the sweetness a soft, wrapped-up warmth for colder days."),
    ("Irresistible trail", "a sweet, creamy scent that people notice and compliment."),
    ("Perfect for gourmand lovers", "a fun, generous 100ml gift for anyone with a sweet tooth.")],
   [("What does Sugar Me Crème Brûlée smell like?", "Like caramelised sugar and vanilla custard, followed by creamy milk and coconut, then a warm, soft finish of amber, sandalwood and musk."),
    ("Is it too sweet for everyday wear?", "It is a sweet, gourmand scent, but the amber, sandalwood and musk base rounds it off, so it feels cosy rather than sugary. Light sprays work well for daytime."),
    ("When is the best time to wear it?", "It is ideal for autumn and winter, cosy weekends and evenings out, when its warm, creamy sweetness feels most comforting.")],
   "Notes: Emirates Oud UK, ScentVerdict, ArabicParfums agree (FragranceNet same notes, no tiers); Superdrug notes (saffron, oakmoss, ambergris) match no other source – ignored. EAN matched on Superdrug UK (100ml) + Carrefour UAE (100ml). Family oriental vanilla / gourmand. GENDER: supplier Women kept (FragranceNet, Emirates Oud, ArabicParfums); Superdrug UK and Notino UK sell it as unisex. Title spelt Brûlée (supplier 'Brulée')." + AW,
   "Maison Alhambra Sugar Me Crème Brûlée Eau de Parfum 100ml – Women's",
   "Shop Maison Alhambra Sugar Me Crème Brûlée 100ml Eau de Parfum for women. A gourmand with caramel, vanilla and milk cream. Free UK delivery over £40.",
   ["Gourmand", "Oriental"], ["Vanilla", "Oriental"], "Sugar Me Crème Brûlée", **EDP)

# 5 Maison Alhambra Tonic Ice
t = "Maison Alhambra Tonic Ice Eau de Parfum 100ml"
FS("6290360599359", "Maison Alhambra", t, "Men", "100", "21.99", 5,
   [("Top", "Ozonic Notes, Marine Notes, Bergamot, Mandarin"), ("Heart", "Lavender, Lily of the Valley, Amber"),
    ("Base", "Oakmoss, Musk, Patchouli")],
   "Aromatic · Fougère · Aquatic", "Daytime, gym and hot weather; spring and summer",
   "An icy-fresh aromatic of sea air, bergamot and lavender over a mossy base.",
   "Maison Alhambra Tonic Ice Eau de Parfum 100ml is a fresh aromatic fougère for men. As the name suggests, it opens cool and crisp: ozonic, marine notes with bergamot and mandarin give a chilled, fizzy feel like a long drink over ice. Lavender and lily of the valley bring a clean, classic barbershop heart warmed by a touch of amber, and the scent dries down on oakmoss, patchouli and musk for a smooth, masculine finish.",
   [("Instantly refreshing", "a cool, fizzy opening that feels like stepping into fresh sea air."),
    ("Classic yet modern", "a lavender and oakmoss fougère backbone with a bright aquatic twist."),
    ("Easy signature scent", "clean and versatile for work, the gym and weekends."),
    ("Great value", "a full 100ml Eau de Parfum at an everyday price.")],
   [("What does Tonic Ice smell like?", "Cold, salty sea air and zesty citrus at first, then clean lavender and soft florals, finishing on a smooth, slightly earthy mix of oakmoss, patchouli and musk."),
    ("Is Tonic Ice good for summer?", "Yes. Its cool, aquatic citrus opening makes it ideal for hot days, holidays and the gym, while the fougère base keeps it polished for the office."),
    ("Can women wear Tonic Ice?", "It is presented as a men's fragrance, but its fresh aquatic-aromatic style is enjoyed by anyone who likes clean, cool scents; some retailers sell it as unisex.")],
   "Notes: Target, FilledWithBarakah UK, ScentVerdict, ArabicParfums agree (FragranceNet same minus amber); perfume.com list (lemon, mint, green tea) ignored. EAN matched on Target (3.4 fl oz). Family aromatic fougère / fresh aquatic. GENDER: supplier Men kept (Notino UK, ArabicParfums, ScentVerdict); Target + FragranceNet sell it unisex. Gintonic inspiration weakly sourced – left out." + AW,
   "Maison Alhambra Tonic Ice Eau de Parfum 100ml – Men's Aromatic Fougère",
   "Shop Maison Alhambra Tonic Ice 100ml Eau de Parfum for men. A fresh aquatic fougère with bergamot, lavender and oakmoss. Free UK delivery over £40.",
   ["Aromatic", "Fougere", "Aquatic"], ["Aquatic", "Fresh", "Lavender"], "Tonic Ice", **EDP)

# 6 Maison Alhambra Tonic Malt
t = "Maison Alhambra Tonic Malt Eau de Parfum 100ml"
FS("6290360599366", "Maison Alhambra", t, "Men", "100", "21.49", 5,
   [("Top", "Lavender, Cardamom, Mint"), ("Heart", "Orange Blossom, Clary Sage, Rosemary"), ("Base", "Tonka Bean, Cocoa, Benzoin")],
   "Oriental · Fougère · Aromatic", "Evenings, nights out and cooler weather; autumn and winter",
   "A warm, malty aromatic with lavender, cardamom and a cocoa-tonka finish.",
   "Maison Alhambra Tonic Malt Eau de Parfum 100ml is an oriental fougère for men. It opens with fresh lavender, spicy cardamom and a cool hint of mint. Herbal clary sage and rosemary meet the sweetness of orange blossom in the heart, and the scent then turns rich and warm: tonka bean, cocoa and resinous benzoin create the smooth, malty, toasted sweetness the name promises.",
   [("Fresh meets sweet", "a crisp lavender and mint opening that melts into warm cocoa and tonka."),
    ("Built for evenings", "the rich, malty dry-down feels seductive and confident after dark."),
    ("Perfect for cold weather", "spice and sweetness that come alive in autumn and winter."),
    ("Easy to gift", "a full 100ml Eau de Parfum for men who like warm, sweet fragrances.")],
   [("What does Tonic Malt smell like?", "Cool lavender, cardamom and mint first, then herbs and orange blossom, drying down to a sweet, toasty blend of tonka, cocoa and benzoin, like a warm malted drink."),
    ("Is it similar to Le Male Elixir?", "Some retailers describe it as being in the style of Jean Paul Gaultier Le Male Elixir, with lavender, tonka and a sweet resinous base, but it is Maison Alhambra's own fragrance and not an official version."),
    ("When should I wear Tonic Malt?", "It is best on cooler days, evenings and nights out in autumn and winter, when its warm, sweet base really shines.")],
   "Notes: Target, Soghaat UK, FilledWithBarakah UK, Emirates Oud UK, ScentVerdict, vivir.com agree; ArabicParfums and perfume.com lists differ – ignored. EAN matched on Soghaat UK (100ml) and Target (listed 2.7 fl oz) – supplier 100ml kept, check box. Family oriental fougère. Le Male Elixir style: Emirates Oud + vivir.com. GENDER: supplier Men kept (Notino UK, Emirates Oud); Target, FragranceNet, Soghaat, ArabicParfums sell it unisex." + AW,
   "Maison Alhambra Tonic Malt Eau de Parfum 100ml – Men's Oriental Scent",
   "Shop Maison Alhambra Tonic Malt 100ml Eau de Parfum for men. A warm oriental fougère with lavender, cardamom, cocoa and tonka. Free UK delivery over £40.",
   ["Oriental", "Fougere", "Aromatic"], ["Lavender", "Spicy", "Oriental"], "Tonic Malt", **EDP)

# 7 Paris Corner Ministry of Oud Gladiator's Oath (pyramid sources conflict)
t = "Paris Corner Ministry of Oud Gladiator's Oath Eau de Parfum 100ml"
FS("6430021526694", "Paris Corner", t, "Women", "100", "33.99", 5,
   [("Top", "Saffron, Cardamom"), ("Heart", "Lily of the Valley, Ylang-Ylang, Jasmine"), ("Base", "Vanilla, Caramel, Amber, Sandalwood")],
   "Floral · Oriental · Spicy", "Evenings, special occasions and cooler months; autumn and winter",
   "A bold, sweet floral oriental of saffron and jasmine over caramel and sandalwood.",
   "Paris Corner Ministry of Oud Gladiator's Oath Eau de Parfum 100ml is a floral oriental fragrance for women from Paris Corner's Ministry of Oud collection. It opens with warm, spicy saffron and cardamom, giving the scent the rich, Arabian-style character the collection is known for. A creamy floral heart of lily of the valley, ylang-ylang and jasmine follows, and the scent then settles into a sweet, enveloping base of vanilla, caramel, amber and smooth sandalwood.",
   [("Rich and luxurious", "saffron and amber give it the opulent feel of the Ministry of Oud range."),
    ("Sweet floral warmth", "jasmine and ylang-ylang wrapped in caramel and vanilla for a sensual, comforting trail."),
    ("Made for big moments", "confident enough for evenings, celebrations and winter nights."),
    ("Statement bottle", "a striking 100ml Eau de Parfum that looks impressive on a dressing table or as a gift.")],
   [("What does Gladiator's Oath smell like?", "Warm saffron and cardamom spice first, then creamy white flowers, finishing on a sweet, golden blend of caramel, vanilla, amber and sandalwood."),
    ("Does Gladiator's Oath smell of oud?", "Ministry of Oud is the name of the collection. This fragrance is a spicy, sweet floral oriental, and its character comes from saffron, white flowers, amber and sandalwood rather than a strong oud note."),
    ("Can men wear it?", "It is presented here as a women's fragrance, but several retailers sell it as unisex, and its spicy amber warmth suits anyone who enjoys sweet oriental scents.")],
   "NEEDS REVIEW: two different pyramids online. Listed the majority version (IntenseOud UK, ArabicParfums, Ferwer, Bjutip spec table); Lyko/Bjutip text version (cinnamon, suede, oud, tobacco, musk, olibanum) left out. Pepper (2 shared-copy sources) left out. EAN matched on Bjutip (EDP U 100 ml) + TripleTraders. EDP confirmed (one EmiratesOud line says extrait). GENDER: supplier Women kept (IntenseOud, ArabicParfums, Ferwer); Bjutip, Lyko, TripleTraders sell it unisex. Silky Woods inspiration only from dupe retailers – left out." + AW,
   "Paris Corner Ministry of Oud Gladiator's Oath Eau de Parfum 100ml",
   "Shop Paris Corner Ministry of Oud Gladiator's Oath 100ml Eau de Parfum for women. A floral oriental with saffron and amber. Free UK delivery over £40.",
   ["Floral", "Oriental", "Spicy"], ["Floral", "Spicy", "Vanilla"], "Ministry of Oud Gladiator's Oath", status="needs-review", **EDP)

# 8 Paris Corner Papillon des Vents
t = "Paris Corner Papillon des Vents Eau de Parfum 100ml"
FS("6298543264483", "Paris Corner", t, "Women", "100", "28.99", 5,
   [("Top", "Mandarin"), ("Heart", "Vanilla Orchid, Orange Blossom, Peony"), ("Base", "Ambroxan, Vanilla, Tonka Bean")],
   "Floral · Gourmand", "Daytime, brunches and dates; spring and summer",
   "A light, airy floral gourmand of mandarin, orchid and orange blossom on a soft vanilla base.",
   "Paris Corner Papillon des Vents Eau de Parfum 100ml is a feminine floral gourmand fragrance for women. Its name means 'butterfly of the winds', and it feels just as light and fluttering: a bright sparkle of mandarin opens onto a delicate bouquet of vanilla orchid, orange blossom and peony. The dry-down is soft and gently sweet, with ambroxan, vanilla and tonka bean adding a warm, airy, skin-like finish.",
   [("Light as a breeze", "an airy, graceful floral that never feels heavy."),
    ("Softly sweet", "vanilla and tonka add a delicate gourmand touch to the flowers."),
    ("Easy daytime elegance", "pretty enough for dates and fresh enough for every day."),
    ("A charming gift", "a feminine 100ml Eau de Parfum with a romantic name and story.")],
   [("What does Papillon des Vents smell like?", "A burst of sweet mandarin, then a soft bouquet of orchid, orange blossom and peony, settling into a warm, creamy veil of vanilla and tonka with a clean ambroxan glow."),
    ("Is it a heavy or light fragrance?", "It is on the lighter, airier side for a gourmand: the florals stay bright and the vanilla is soft, so it is easy to wear during the day."),
    ("What season suits Papillon des Vents?", "It is lovely in spring and summer and on mild days, though its soft vanilla base keeps it comfortable all year round.")],
   "Notes: identical pyramid on official Paris Corner site, IntenseOud UK, Lyko, Bjutip, ArabicParfums. EAN matched on Bjutip ('Papillons Des Vents EDP U 100 ml') + Galaxus (EDP 100ml). Family floral gourmand. GENDER: supplier Women kept (brand 'feminine', IntenseOud UK); Lyko/Bjutip list unisex. Flora Gorgeous Orchid comparison single-source – left out." + AW,
   "Paris Corner Papillon des Vents Eau de Parfum 100ml – Women's Floral",
   "Shop Paris Corner Papillon des Vents 100ml Eau de Parfum for women. A floral gourmand with mandarin, orchid and vanilla. Free UK delivery over £40.",
   ["Floral", "Gourmand"], ["Floral", "Vanilla", "Citrus"], "Papillon des Vents", **EDP)

# 9 Swiss Arabian Oud 07 50ml (EDP vs Extrait conflict)
t = "Swiss Arabian Oud 07 Eau de Parfum 50ml"
FS("6295124036828", "Swiss Arabian", t, "Unisex", "50", "48.99", 1,
   [("Top", "Saffron, Rose"), ("Heart", "Praline, Akigalawood, Oud, White Amber"), ("Base", "Vanilla, Musk")],
   "Oriental · Woody · Gourmand", "Evenings, special occasions and cold weather; autumn and winter",
   "A rich, sweet oud scent of saffron and rose melting into praline and vanilla.",
   "Swiss Arabian Oud 07 Eau de Parfum 50ml is an oriental oud fragrance for men and women. It opens with warm saffron and velvety rose, a classic Middle Eastern pairing. The name's promise of oud comes through in the heart, where smooth oud wood and peppery akigalawood meet the sweet, nutty softness of praline and the glow of white amber. It dries down to a creamy, comforting base of vanilla and musk that softens the woods into a sweet, wearable oud.",
   [("Oud made easy", "smooth, sweet and rounded, a great introduction for anyone new to oud."),
    ("Gourmand twist", "praline and vanilla bring a delicious sweetness to the woods."),
    ("For him or her", "a unisex scent that suits anyone who loves rich, warm fragrances."),
    ("Heritage house", "from Swiss Arabian, the Dubai perfume house known for its oud blends, in a 50ml bottle.")],
   [("What does Oud 07 smell like?", "Warm saffron and rose first, then smooth, sweet woods with a nutty praline note, settling into soft vanilla and musk. It is cosy and sweet rather than smoky or harsh."),
    ("Is Oud 07 good for beginners to oud?", "Yes. The oud is softened by praline, amber and vanilla, so it feels smooth and approachable rather than animalic."),
    ("Is Oud 07 for men or women?", "It is unisex and is worn by both men and women, especially in the evenings and cooler months.")],
   "NEEDS REVIEW: concentration – the same EAN is sold as EDP (Superdrug, Notino, Nahdi, Splash) and as Extrait de Parfum (Swiss Arabian UAE site, Lyko, Ulta, Bjutip 'EXP'); supplier EDP kept – please check the box. Pyramid identical on brand site, Bjutip, Lyko, Splash. EAN matched on Bjutip + Superdrug (50ml). Unisex. Parfumo 'Oud 07' entry differs (stale) – ignored." + AW,
   "Swiss Arabian Oud 07 Eau de Parfum 50ml – Unisex Oriental Oud",
   "Shop Swiss Arabian Oud 07 50ml Eau de Parfum, unisex. A sweet oriental oud with saffron, rose, praline and vanilla. Free UK delivery over £40.",
   ["Oriental", "Woody", "Gourmand"], ["Oriental", "Woody", "Rose"], "Oud 07", status="needs-review", **EDP)

# 10 Ted Baker Polly (Floralicious / Floret edition – EAN match)
t = "Ted Baker Polly Eau de Toilette 100ml"
FS("5060523017638", "Ted Baker", t, "Women", "100", "31.99", 3,
   [("Top", "Mandarin, Peach, Red Berries"), ("Heart", "Jasmine, Honeysuckle, Peony"),
    ("Base", "Vanilla, Amber, White Musk, Patchouli")],
   "Fruity · Floral", "Daytime, work and weekends; spring and summer",
   "A cheerful fruity floral of peach, red berries and honeysuckle.",
   "Ted Baker Polly Eau de Toilette 100ml is a fruity floral fragrance for women from Ted Baker's Floralicious collection. It opens with a playful, juicy mix of mandarin, peach and red berries. The heart is a pretty bouquet of jasmine, honeysuckle and peony, and the scent settles into a soft, warm base of vanilla, amber, white musk and a touch of patchouli.",
   [("Bright and playful", "juicy peach and berries make it feel light-hearted and fun."),
    ("Everyday easy", "a fresh Eau de Toilette that is perfect for work, weekends and warm days."),
    ("Soft, cosy finish", "vanilla, amber and white musk give the fruit and flowers a gentle warmth."),
    ("Gift-ready", "a pretty Ted Baker bottle that makes a lovely present.")],
   [("What does Ted Baker Polly smell like?", "Juicy peaches, mandarin and red berries, followed by sweet honeysuckle and jasmine, finishing on a soft, warm blend of vanilla, amber and musk."),
    ("Is this the Floralicious Polly?", "Yes. This is Polly from Ted Baker's Floralicious collection (also sold as Floret Polly), a fruity floral Eau de Toilette."),
    ("Is it a good everyday fragrance?", "Yes. As a light, fruity Eau de Toilette it is easy to wear to work and at weekends, especially in spring and summer.")],
   "Notes: Ted Baker official, Boots, Ocado, Debenhams (Superdrug partial) – red berries 4 sources, peony 2 (Ted Baker, Debenhams), patchouli 3. EAN matched on Superdrug ('Ted Baker Floret Polly Women's EDT Fruity Floral 100ml'); Debenhams SKU M5060523017638. Older 'Ted's Sweet Treats Polly' (2012) has different notes – not used. Women." + AW,
   "Ted Baker Polly Eau de Toilette 100ml – Women's Fruity Floral",
   "Shop Ted Baker Polly 100ml Eau de Toilette for women. A fruity floral with peach, red berries, honeysuckle and vanilla. Free UK delivery over £40.",
   ["Fruity", "Floral"], ["Fruity", "Floral", "Vanilla"], "Polly", **EDT)

write_outputs()
