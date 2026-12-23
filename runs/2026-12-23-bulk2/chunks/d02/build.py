import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d02"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
AZ = "Ard Al Zaafaran"

# ---------------------------------------------------------------- 1 Angel Schlesser Splendid Orange Blossom EDT 100ml
frag(bc="8058045426912", vendor="Angel Schlesser", title="Angel Schlesser Splendid Orange Blossom Eau de Toilette 100ml", gender="Unisex", size="100", price="33.49", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "Orange Blossom"), ("Base", "Vanilla")],
     family="Citrus · Floral", best_for="Daytime, weekends and warm-weather wear – spring and summer especially",
     hook="A sunny, uplifting citrus floral – sparkling bergamot, luminous orange blossom and a soft touch of vanilla.",
     opening="Angel Schlesser Splendid Orange Blossom Eau de Toilette 100ml is a bright, easy-going unisex fragrance from the Les Eaux d'un Instant collection, built around one of perfumery's most cheerful flowers. "
             "It opens with a crisp, zesty flash of bergamot that feels instantly refreshing. "
             "The heart is all about orange blossom – this is where the name delivers, with a clean, radiant and gently honeyed white floral that feels like stepping into the sunshine. "
             "It settles on a soft vanilla base that rounds off the citrus and gives the flower a smooth, comforting finish. "
             "As an eau de toilette, it is light and airy, made for spritzing freely through the day.",
     love=[("A mood-lifter", "the bright citrus-floral character feels fresh and optimistic from the first spray."),
           ("Orange blossom in the spotlight", "a scent built around a single, beautifully clear floral theme rather than a crowded bouquet."),
           ("Easy to share", "light and clean enough to suit anyone who loves fresh florals."),
           ("Generous 100ml", "a large bottle for everyday, all-summer wear.")],
     faqs=[("What does Splendid Orange Blossom smell like?", "Fresh and sunny: a zesty bergamot opening, a clean, glowing orange blossom heart and a soft, lightly sweet vanilla finish."),
           ("Is it too sweet?", "No. The vanilla sits quietly in the base, so the overall impression stays fresh and floral rather than sugary."),
           ("Is it suitable for both men and women?", "Yes. It is listed as unisex, and its clean citrus-floral style works well on anyone who enjoys fresh, bright fragrances.")],
     note="EAN 8058045426912 = Glow Empire UK (Splendid Orange Blossom EDT 100ml Spray) + Galaxus CH (EDT 100ml). Les Eaux d'un Instant range = makeup.uk + parfumdreams. "
          "Notes = agreed by Galaxus + Druni + Glow Empire: bergamot (all 3), orange blossom (all 3), vanilla base (Galaxus + Druni); Glow Empire adds mandarin, neroli, jasmine, musk, cedarwood; Druni adds bitter orange, patchouli – not used. "
          "Citrus floral = Galaxus + Druni. Parfumo lists a different 2002 scent of similar name (leather, rose) – ignored. Unisex = supplier + Glow Empire + Galaxus ('can be worn unisex'); Druni lists it for women.",
     seo_t="Angel Schlesser Splendid Orange Blossom Eau de Toilette 100ml – Unisex",
     seo_d="Shop Angel Schlesser Splendid Orange Blossom 100ml Eau de Toilette, unisex. A sunny citrus floral with bergamot and vanilla. Free UK delivery over £40.",
     of=["Citrus", "Floral"], fr=["Citrus", "Floral", "Vanilla"], pname="Splendid Orange Blossom Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Antonio Banderas Diavolo for Men EDT 100ml
frag(bc="8411061849330", vendor="Antonio Banderas", title="Antonio Banderas Diavolo for Men Eau de Toilette 100ml", gender="Men", size="100", price="21.99", qty=1,
     pyr=[("Top", "Mandarin, Bergamot, Green Leaves"), ("Heart", "Pepper, Geranium"), ("Base", "Patchouli, Sandalwood, Leather")],
     family="Spicy · Woody · Citrus", best_for="Evenings and nights out – autumn and winter especially, though wearable year-round",
     hook="A devilishly warm, peppery men's classic – juicy mandarin and bergamot, a spicy geranium heart and a smooth leather-and-woods finish.",
     opening="Antonio Banderas Diavolo for Men Eau de Toilette 100ml is a confident, spicy men's fragrance first launched in 1997, and one of the best-known scents in the Banderas line. "
             "It opens bright and zesty with mandarin and bergamot, freshened by green leaves. "
             "The heart turns warmer and bolder, with black-pepper spice and aromatic geranium – and this is where 'Diavolo' earns its name, giving the scent a slightly mischievous, fiery edge. "
             "It dries down on earthy patchouli, creamy sandalwood and a smooth note of leather. "
             "As an eau de toilette, it gives a lively, noticeable trail that is easy to top up.",
     love=[("A 90s icon", "a much-loved classic with a bold, characterful style that still turns heads."),
           ("Fresh meets fiery", "the citrus opening keeps it lively while the spice and leather add warmth and swagger."),
           ("Great for evenings", "a natural choice for dinners, parties and cooler nights."),
           ("Great-value gift", "a large 100ml bottle that makes an easy present for him.")],
     faqs=[("What does Diavolo for Men smell like?", "Fresh and citrusy at first, then warm and peppery, settling into an earthy, woody base with a touch of smooth leather."),
           ("Is Diavolo a good everyday fragrance?", "It can be worn any time, but its spicy warmth makes it particularly good for evenings and the colder months. Use a light hand in the office."),
           ("Is this the same as Diavolo Gentleman?", "No. This is the original Diavolo for Men eau de toilette. Diavolo Gentleman is a separate, later fragrance in the range.")],
     note="EAN 8411061849330 = French Fragrance (Diavolo for Men EDT 100ml); 100ml EDT = French Fragrance + Ferwer + McGrocer + BigBuy. "
          "Notes = majority of Ferwer, FragranceX, French Fragrance, FragranceNet: top mandarin, bergamot, green leaves (3-4 sources); heart pepper (Ferwer + FF + FN), geranium (Ferwer + FX); base patchouli (FX + FF), sandalwood (Ferwer + FX), leather (Ferwer + FN). "
          "FX lists cinnamon, FF cardamom/nutmeg/vetiver/cedar – not used. Parfumo lists a different (fruity) pyramid – ignored. 1997 = FragranceX + FragranceNet. Spicy/woody = French Fragrance + Ferwer ('oriental spicy'). Men = supplier + sources.",
     seo_t="Antonio Banderas Diavolo for Men Eau de Toilette 100ml – Spicy",
     seo_d="Shop Antonio Banderas Diavolo for Men 100ml Eau de Toilette. A warm, spicy classic with mandarin, pepper, patchouli and leather. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Citrus"], fr=["Spicy", "Woody", "Citrus"], pname="Diavolo for Men Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Ahlam Al Khaleej EDP 80ml  (needs-review: notes)
frag(bc="6259582682010", vendor=AZ, title="Ard Al Zaafaran Ahlam Al Khaleej Eau de Parfum 80ml", gender="Men", size="80", price="21.99", qty=1,
     pyr=[("Key Notes", "Saffron, Rose, Amber, Musk")],
     family="Spicy · Floral · Oriental", best_for="Evenings, celebrations and special occasions – autumn and winter especially",
     hook="A rich, Gulf-inspired spicy floral – warm saffron and rose wrapped in a glowing amber and musk base.",
     opening="Ard Al Zaafaran Ahlam Al Khaleej Eau de Parfum 80ml – 'Dreams of the Gulf' – is a luxurious Arabian-style men's fragrance with a warm, spiced character. "
             "It opens fresh and spicy before saffron comes through, giving the scent its golden, exotic glow. "
             "Rose blooms at the heart, adding a lush floral richness that keeps the spice smooth rather than sharp. "
             "It settles into a warm, lasting base of amber and musk with a woody depth. "
             "As an eau de parfum, it has the presence and staying power you would expect from a Middle Eastern-style scent.",
     love=[("Arabian character", "a warm saffron-and-rose style inspired by the perfume traditions of the Gulf."),
           ("Made for occasions", "rich enough for evenings out, celebrations and Eid gatherings."),
           ("Warm and enveloping", "the amber and musk dry-down leaves a cosy, lingering trail."),
           ("Easy to give", "a handsome 80ml bottle that makes a thoughtful, great-value gift.")],
     faqs=[("What does Ahlam Al Khaleej mean?", "It translates roughly as 'Dreams of the Gulf' – a nod to the rich, spiced perfume style of the Arabian Gulf."),
           ("Is it a heavy fragrance?", "It is warm and full-bodied, so one or two sprays are enough. It shines most in the evening and in cooler weather."),
           ("Can women wear it too?", "It is listed here as a men's fragrance, but several retailers describe it as unisex, so anyone who loves saffron and rose may enjoy it.")],
     note="NEEDS REVIEW: retailer pyramids disagree (Intense Oud: musk, bergamot / blackcurrant, saffron, pepper, rose / jasmine, ylang, birch, patchouli, musk; FragranceX: citrus, spices / rose, saffron / amber, vanilla, oud, sandalwood, musk; ScentVerdict: pineapple, plum, saffron / carnation, jasmine, lavender / amber, leather, musk, oakmoss, patchouli, sandalwood). "
          "Only notes in ≥2 sources listed, without tiers: saffron (IO + FX + SV), rose (IO + FX), amber (FX + SV + Superdrug 'amber-woody'), musk (IO + FX + SV). "
          "EAN 6259582682010 = Superdrug (Ahlam Al Khaleej 80ml EDP Spray, in Fragrance for Him); 80ml EDP = Superdrug + Intense Oud + FragranceX. Oriental = FragranceX; spicy floral = Superdrug + Intense Oud. "
          "Men = supplier + Superdrug + ScentVerdict; Intense Oud and FragranceX call it unisex. 'Dreams of the Gulf' = literal Arabic translation of the name.",
     status="needs-review",
     seo_t="Ard Al Zaafaran Ahlam Al Khaleej Eau de Parfum 80ml – Men's Spicy",
     seo_d="Shop Ard Al Zaafaran Ahlam Al Khaleej 80ml Eau de Parfum for men. A rich Arabian spicy floral with saffron, rose and amber. Free UK delivery over £40.",
     of=["Spicy", "Floral", "Oriental"], fr=["Spicy", "Rose", "Oriental"], pname="Ahlam Al Khaleej Eau de Parfum")

# ---------------------------------------------------------------- 4 Marina Deep & Dark EDP 50ml
frag(bc="6438585524750", vendor=AZ, title="Ard Al Zaafaran Marina Deep & Dark Eau de Parfum 50ml", gender="Men", size="50", price="25.49", qty=1,
     pyr=[("Top", "Saffron, Carnation, Nutmeg, Cumin"), ("Heart", "Jasmine, Violet"), ("Base", "Leather, Cedarwood, Amber, Musk")],
     family="Spicy · Leather · Woody", best_for="Evenings, nights out and cooler seasons – autumn and winter especially",
     hook="A bold, brooding spiced leather – saffron and cumin, a powdery jasmine-violet heart and a dark cedar-and-leather base.",
     opening="Ard Al Zaafaran Marina Deep & Dark Eau de Parfum 50ml is an intense, Arabian-style men's fragrance built on contrasts of spice, flowers and woods. "
             "It opens warm and piquant with saffron, carnation, nutmeg and cumin. "
             "The heart softens into jasmine and violet, adding a gently floral, slightly powdery note. "
             "It dries down to leather, cedarwood, amber and musk – and this is where 'Deep & Dark' comes alive, with a resinous, smoky-leather trail that feels rich and mysterious. "
             "As an eau de parfum, it has a confident presence that lasts well on the skin.",
     love=[("Dark and distinctive", "spice and leather give it a moody, grown-up character that stands apart from fresh everyday scents."),
           ("Spice with polish", "the jasmine and violet heart keeps the boldness smooth and refined."),
           ("Made for the evening", "a natural choice for nights out, dinners and colder months."),
           ("Compact 50ml", "an easy size to carry or to try a richer style of fragrance.")],
     faqs=[("What does Marina Deep & Dark smell like?", "Warm and spicy at first, softly floral in the middle and dark, leathery and woody in the dry-down."),
           ("How is it different from Ard Al Zaafaran Marina?", "Marina is lighter, with a fruity-fresh, herbal character. Deep & Dark is its bolder sibling, centred on spice, leather and amber."),
           ("Is it suitable for daytime?", "It is quite rich, so it is best in the evening or in cooler weather. For daytime, one light spray is plenty.")],
     note="EAN 6438585524750 = Superdrug (Marina Deep and Dark EDP 50ml). Notes identical on Superdrug + Lyko + Intense Oud + Emirates Oud (saffron, carnation, nutmeg, cumin / jasmine, violet / leather, cedarwood, amber, musk). "
          "Spicy/floral/woody character = Lyko + Intense Oud; leathery = Intense Oud + Emirates Oud. Retailer 'inspired by' comparison left out. "
          "Gender: supplier says Men (kept); Superdrug, Lyko, Intense Oud and Emirates Oud all list it as unisex.",
     seo_t="Ard Al Zaafaran Marina Deep & Dark Eau de Parfum 50ml – Men's Leather",
     seo_d="Shop Ard Al Zaafaran Marina Deep & Dark 50ml Eau de Parfum for men. A bold spicy leather with saffron, jasmine and cedarwood. Free UK delivery over £40.",
     of=["Spicy", "Leather", "Woody"], fr=["Spicy", "Jasmine", "Woody"], pname="Marina Deep & Dark Eau de Parfum")

# ---------------------------------------------------------------- 5 Marina EDP 50ml
frag(bc="6438585524767", vendor=AZ, title="Ard Al Zaafaran Marina Eau de Parfum 50ml", gender="Unisex", size="50", price="25.49", qty=1,
     pyr=[("Top", "Black Currant, Green Mandarin"), ("Heart", "Cardamom, Sage"), ("Base", "Musk, Patchouli, Vanilla")],
     family="Fruity · Aromatic · Fresh", best_for="Everyday wear, the office and daytime – spring and summer especially",
     hook="A crisp, modern fresh scent – juicy black currant and green mandarin, aromatic cardamom and sage, and a soft musky vanilla finish.",
     opening="Ard Al Zaafaran Marina Eau de Parfum 50ml is a fresh, contemporary unisex fragrance with a clean, breezy feel. "
             "It opens with tangy black currant and crisp green mandarin for a lively, fruity sparkle. "
             "Cardamom and sage give the heart a cool, herbal-spicy freshness. "
             "It settles on musk, patchouli and vanilla, adding a smooth, slightly earthy warmth that keeps the freshness from fading too fast. "
             "As an eau de parfum, it offers good staying power for a fresh-style scent.",
     love=[("Fresh but not thin", "the patchouli and vanilla base gives the bright opening real depth."),
           ("Effortless everyday scent", "clean and versatile enough for work, weekends and warmer days."),
           ("Made to share", "a unisex fragrance that suits anyone who likes fresh, modern scents."),
           ("Travel-friendly 50ml", "a handy size for your bag or to try something new.")],
     faqs=[("What does Ard Al Zaafaran Marina smell like?", "Fresh and fruity to start, with black currant and mandarin, then cool and herbal, drying down to a soft, musky vanilla warmth."),
           ("Is Marina an aquatic fragrance?", "It has a fresh, breezy feel that suits its name, but its character comes mainly from fruit, herbs and a soft musky base rather than strong sea notes."),
           ("Should I choose Marina or Marina Deep & Dark?", "Choose Marina for a lighter, fresh daytime scent; choose Deep & Dark if you prefer something spicy, leathery and evening-ready.")],
     note="EAN 6438585524767 = Superdrug (Marina EDP 50ml, unisex). Notes = Emirates Oud + FragranceNet (identical: black currant, green mandarin / cardamom, sage / musk, patchouli, vanilla). "
          "Superdrug (citrus, marine / jasmine, lily / amber, woods) and Lyko (salt, lemon, davana / lily of the valley, iris / oakmoss, ambergris, sandalwood) give different pyramids – majority-pair used; worth a check against the box. "
          "Fresh = FragranceNet ('aquatic, fresh', 2023 launch – single source, not stated) + Lyko ('refreshing'). Unisex = supplier + all sources.",
     seo_t="Ard Al Zaafaran Marina Eau de Parfum 50ml – Unisex Fresh",
     seo_d="Shop Ard Al Zaafaran Marina 50ml Eau de Parfum, unisex. A fresh, modern scent with black currant, mandarin, sage and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Aromatic", "Fresh"], fr=["Fruity", "Fresh", "Vanilla"], pname="Marina Eau de Parfum")

# ---------------------------------------------------------------- 6 Mousuf Wardi EDP 100ml
frag(bc="6295199793428", vendor=AZ, title="Ard Al Zaafaran Mousuf Wardi Eau de Parfum 100ml", gender="Women", size="100", price="22.49", qty=1,
     pyr=[("Top", "Lychee, Rhubarb, Strawberry"), ("Heart", "Rose, Vanilla, Apple"), ("Base", "Cashmeran, White Musk")],
     family="Fruity · Floral · Musky", best_for="Daytime, brunches and parties – spring and summer especially",
     hook="A juicy, rosy fruit cocktail – sparkling lychee and strawberry, a creamy rose-vanilla heart and a soft cashmeran musk finish.",
     opening="Ard Al Zaafaran Mousuf Wardi Eau de Parfum 100ml is a playful, feminine women's fragrance and the rosy member of the Mousuf collection – 'Wardi' means rosy in Arabic. "
             "It opens bright and sweet with red lychee, tangy rhubarb and ripe strawberry. "
             "At the heart, rose takes centre stage, softened by creamy vanilla and a crisp bite of apple – this is how the scent lives up to its rosy name. "
             "It settles on cashmeran and white musk for a clean, soft, skin-like trail. "
             "As an eau de parfum, it lasts well while staying light and cheerful.",
     love=[("Fun and fruity", "a juicy, sparkling opening that feels joyful and youthful."),
           ("Rose made modern", "fruit and vanilla make the rose heart sweet and creamy rather than old-fashioned."),
           ("Soft, clean finish", "cashmeran and white musk leave a cosy, close trail."),
           ("A pretty gift", "a generous 100ml bottle that is easy to give to anyone who loves sweet florals.")],
     faqs=[("What does Mousuf Wardi smell like?", "Sweet and fruity at first, with lychee and strawberry, then a creamy rose heart with a hint of apple, finishing on soft, clean musk."),
           ("How is it different from the original Mousuf?", "Mousuf Wardi is the rosy, fruit-led version of the Mousuf line, with lychee, strawberry and rose giving it a sweeter, more feminine character."),
           ("Is it suitable for daytime wear?", "Yes. Its fresh fruit and clean musk make it easy to wear in the day, and it is lively enough for parties too.")],
     note="Notes = Intense Oud + Emirates Oud (identical: lychee, rhubarb, strawberry / rose, vanilla, apple / cashmeran, white musk); Notino UK gives a different auto-generated pyramid (lychee, raspberry, blackcurrant / rose / patchouli, benzoin, amber, musk) – majority used. "
          "Fruity = Intense Oud + Notino; floral = Notino + Emirates Oud ('creamy floral'). 100ml EDP = Notino + Emirates Oud + Intense Oud + Dubai Perfume Shop. "
          "EAN 6295199793428 not found online (no retailer match) – identity from supplier name only. Women = supplier + Emirates Oud; Notino and Intense Oud list unisex. 'Wardi' = Arabic for rosy.",
     seo_t="Ard Al Zaafaran Mousuf Wardi Eau de Parfum 100ml – Women's Fruity",
     seo_d="Shop Ard Al Zaafaran Mousuf Wardi 100ml Eau de Parfum for women. A juicy fruity floral with lychee, strawberry, rose and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Musky"], fr=["Fruity", "Rose", "Vanilla"], pname="Mousuf Wardi Eau de Parfum")

# ---------------------------------------------------------------- 7 Turab Al Dhahab EDP 100ml
frag(bc="6423080593851", vendor=AZ, title="Ard Al Zaafaran Turab Al Dhahab Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1,
     pyr=[("Top", "Bergamot, Lime, Tangerine, Coconut"), ("Heart", "Jasmine, Hibiscus, Ylang-Ylang, Ginger"), ("Base", "Sugar Cane, White Musk")],
     family="Floral · Citrus · Tropical", best_for="Daytime, holidays and summer evenings – spring and summer especially",
     hook="A golden, tropical floral – zesty lime and creamy coconut, exotic jasmine and hibiscus, and a sweet sugar-cane musk finish.",
     opening="Ard Al Zaafaran Turab Al Dhahab Eau de Parfum 100ml – 'Gold Dust' – is a sunny, tropical women's fragrance with a bright, sweet character. "
             "It opens with a zesty burst of bergamot, lime and tangerine, softened by creamy coconut. "
             "The heart is exotic and floral, with jasmine, hibiscus blossom and ylang-ylang lifted by a warm hint of ginger. "
             "It dries down on sugar cane and white musk for a sweet, clean and light trail – the kind of glowing, sun-warmed finish the golden name suggests. "
             "As an eau de parfum, it gives good staying power for a fresh, summery scent.",
     love=[("Holiday in a bottle", "coconut, citrus and tropical flowers bring an instant sunshine mood."),
           ("Sweet but fresh", "the citrus opening and clean musk keep the sweetness light and wearable."),
           ("Generous 100ml", "a large bottle for spritzing all summer long."),
           ("A cheerful gift", "an easy choice for anyone who loves sweet, tropical florals.")],
     faqs=[("What does Turab Al Dhahab smell like?", "Bright and tropical: zesty citrus and coconut first, then exotic white and tropical flowers with a touch of ginger, finishing on sweet sugar cane and soft musk."),
           ("What does the name mean?", "Turab Al Dhahab translates from Arabic as 'gold dust', reflecting its warm, glowing, golden character."),
           ("Is it the same as Turab Al Dhahab Amazing Rose?", "No. Amazing Rose is a separate fragrance in the range. This is the original Turab Al Dhahab eau de parfum.")],
     note="Notes = Intense Oud UK + Almanaar UK (identical: bergamot, lime, tangerine, coconut / jasmine, hibiscus, ylang-ylang, ginger / sugar cane, white musk); TJ Hughes gives a shorter, different pyramid (white flowers, lime / coconut milk, vanilla, nutmeg / musk). "
          "Floral citrus = Intense Oud + Almanaar; sweet = TJ Hughes + Intense Oud. 100ml EDP = TJ Hughes + Almanaar + Intense Oud. Women = supplier + Intense Oud + TJ Hughes. "
          "EAN 6423080593851 not found online – identity from supplier name only. Not the Turab Al Dhahab gift set already in store. 'Gold dust' = Arabic translation of name.",
     seo_t="Ard Al Zaafaran Turab Al Dhahab Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Ard Al Zaafaran Turab Al Dhahab 100ml Eau de Parfum for women. A tropical floral with lime, coconut, jasmine and musk. Free UK delivery over £40.",
     of=["Floral", "Citrus", "Fruity"], fr=["Floral", "Citrus", "Jasmine"], pname="Turab Al Dhahab Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
