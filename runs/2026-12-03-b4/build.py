import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# 1 Ted Baker Tailored Amber
t = "Ted Baker Tailored Amber Eau de Parfum 100ml"
FS("5060523017881", "Ted Baker", t, "Men", "100", "34.49", 1,
   [("Top", "Bergamot, Green Apple"), ("Heart", "Jasmine, Lavender, Leather"), ("Base", "Amber, Moss, Musk")],
   "Amber · Woody · Aromatic", "Evenings, smart occasions and the office; autumn and winter",
   "A smart, warm men's scent where crisp green apple and lavender give way to soft leather and glowing amber.",
   "Ted Baker Tailored Amber Eau de Parfum 100ml is a warm amber fragrance for men from Ted Baker's Tailored collection, launched in 2025. It opens bright and clean, with sparkling bergamot and a crunchy green apple. The heart becomes more refined as aromatic lavender and jasmine are wrapped in a smooth leather accord, like a well-cut jacket. The amber promised by the name arrives in the dry-down, where it is laid over mossy, earthy depth and a soft musk for a warm, polished finish that sits close to the skin.",
   [("Sharp but warm", "fresh apple and bergamot keep the opening lively before the amber base turns it cosy and grown-up."),
    ("Dressed-up character", "a touch of leather and lavender gives it the polished feel of a tailored suit."),
    ("Day to night", "smooth enough for the office, rich enough for dinner on a cold evening."),
    ("A gift with style", "a Ted Baker Eau de Parfum in a generous 100ml bottle, ideal for birthdays or Christmas.")],
   [("What does Tailored Amber smell like?", "It starts with a crisp, juicy apple and citrus freshness, then softens into lavender and supple leather, before settling into a warm, slightly mossy amber and musk that feels like a cashmere scarf on a cold day."),
    ("Is Tailored Amber a sweet fragrance?", "Not really. The amber gives it warmth and the apple a hint of fruit, but the lavender, leather and moss keep it dry and refined rather than sugary."),
    ("When is the best time to wear it?", "It shines in autumn and winter and in the evening, but its fresh opening also makes it easy to wear to the office on cooler days.")],
   "Notes: Ted Baker official site, Retail Times launch article and JustMyLook agree (bergamot, green apple / jasmine, lavender, leather / amber, moss, musk; brand also lists pink pepper, vetiver – single source, left out). Superdrug/Very (EAN pages) give a generic clove/nutmeg/cedar pyramid that matches no other source – ignored. EAN matched on Superdrug mp-00287392 and Very ('Tailored Amber EDP 100ml'). Family woody amber (Very) / aromatic oriental (JustMyLook). Launched June 2025. Men." + AW,
   "Ted Baker Tailored Amber Eau de Parfum 100ml – Men's Amber Woody",
   "Shop Ted Baker Tailored Amber 100ml Eau de Parfum for men. A warm amber scent with green apple, lavender, leather and musk. Free UK delivery over £40.",
   ["Oriental", "Woody", "Aromatic"], ["Oriental", "Lavender", "Fruity"], "Tailored Amber", **EDP)

# 2 Tommy Hilfiger Tommy gift set (men)
t = "Tommy Hilfiger Tommy Eau de Toilette 50ml Gift Set"
FS("0022548151631", "Tommy Hilfiger", t, "Men", "50", "28.49", 5,
   [("Top", "Lavender, Mint, Bergamot, Grapefruit"), ("Heart", "Apple, Cranberry, Rose"), ("Base", "Amber, Cotton Flower, Cactus")],
   "Fresh · Aromatic · Fruity", "Everyday wear, work and weekends; spring and summer",
   "The all-American classic: cool lavender and mint, a crisp bite of apple and a clean cotton-flower finish.",
   "Tommy Hilfiger Tommy Eau de Toilette 50ml Gift Set brings together the brand's iconic 1995 men's fragrance and a matching body wash. Tommy opens with an invigorating rush of lavender, mint, bergamot and grapefruit, as fresh as a morning outdoors. The heart adds a crunchy, fruity twist of apple and cranberry with a hint of rose, and the scent dries down to a clean, relaxed base of cotton flower, cactus and soft amber – easy-going, preppy and effortlessly fresh.",
   [("Shower-to-spray routine", "use the Tommy body wash first, then spray the Eau de Toilette for a fresh scent that lasts longer."),
    ("A true classic", "one of the best-known men's fragrances of the 1990s, still loved for its clean, all-American style."),
    ("Easy to wear", "light and fresh enough for every day, from the office to the gym bag."),
    ("Ready to give", "boxed and ready, an easy present for a teenager, partner or dad.")],
   [("What's in the Tommy gift set?", "Tommy Eau de Toilette 50ml and Tommy Body Wash 100ml, presented together in a gift box."),
    ("What does the original Tommy smell like?", "Clean and outdoorsy: cool lavender and mint with a splash of grapefruit, then crisp green apple and cranberry, finishing on a soft, cotton-fresh warmth."),
    ("Is it a good gift for a younger man?", "Yes. Tommy's fresh, uncomplicated style makes it a popular first fragrance, and the set with body wash is a practical, ready-wrapped present.")],
   "EAN 0022548151631 matched on Superdrug mp-00494415 ('Tommy Gift Set 50ml EDT + 100ml Body Wash'); alt 7640496671396 on Superdrug mp-00508302; Cloud10 lists 'Tommy Body Wash 100ml' (plain body wash, not hair & body). Notes agreed by Osmoz, Superdrug, ScentAdvice; Cloud10 and The Perfume Shop give different pyramids (maple, spruce, patchouli) – not used. Osmoz family woody spicy; written as fresh aromatic from the agreed notes. Launched 1995. Men." + AW,
   "Tommy Hilfiger Tommy Eau de Toilette 50ml Gift Set – Men's",
   "Shop the Tommy Hilfiger Tommy 50ml Eau de Toilette gift set with 100ml body wash for men. A fresh, timeless classic with lavender, mint and apple.",
   ["Fresh", "Aromatic", "Fruity"], ["Fresh", "Lavender", "Fruity"], "Tommy Gift Set",
   extra_blocks=[("What's Inside", ul(["Tommy Eau de Toilette 50ml", "Tommy Body Wash 100ml"]))],
   volume="50ml Eau de Toilette + 100ml Body Wash", **EDT)

# 3 Tommy Girl Forever gift set (EAN not found online)
t = "Tommy Hilfiger Tommy Girl Forever Eau de Toilette 100ml Gift Set"
FS("7640496672508", "Tommy Hilfiger", t, "Women", "100", "35.99", 5,
   [("Top", "Bergamot, Pear, Blackberry"), ("Heart", "Jasmine, Peony, Iris"), ("Base", "Amber, Sandalwood, Cedarwood")],
   "Fruity · Floral · Fresh", "Daytime, work and weekends; spring and summer",
   "A juicy, modern floral of pear and blackberry, soft peony and a warm sandalwood glow.",
   "Tommy Hilfiger Tommy Girl Forever Eau de Toilette 100ml Gift Set is a women's fragrance set built around Tommy Girl Forever, the 2024 addition to the Tommy Girl family. It opens with a lively, juicy splash of bergamot, ripe pear and blackberry. The heart blooms with jasmine, peony and a powdery touch of iris, and the fragrance settles into a smooth, gently warm base of amber, sandalwood and cedarwood – a fresh, feel-good scent with a soft, comforting finish.",
   [("Layer it up", "the matching body lotion softens skin and helps the fragrance linger for longer."),
    ("Fresh and optimistic", "juicy fruit and bright florals give it a happy, carefree feel."),
    ("A full 100ml", "a generous bottle of Eau de Toilette for spraying every day."),
    ("Ready-made present", "an easy birthday or Christmas gift for anyone who loves fruity florals.")],
   [("What's in the Tommy Girl Forever gift set?", "Tommy Girl Forever Eau de Toilette 100ml and Tommy Girl Forever Body Lotion 100ml."),
    ("Is Tommy Girl Forever the same as the original Tommy Girl?", "No. Tommy Girl Forever is a newer fragrance from 2024 with its own notes – pear, blackberry, peony and sandalwood – while the original Tommy Girl from 1996 is built around blackcurrant, camellia and rose."),
    ("What does Tommy Girl Forever smell like?", "Like biting into a juicy pear with a handful of blackberries, followed by a fresh bouquet of jasmine and peony, finishing soft and warm with sandalwood and amber.")],
   "NEEDS REVIEW: EAN 7640496672508 not found online – please check the box. Contents: supplier and McCabes Pharmacy / Chemist Warehouse say EDT 100ml + Body Lotion 100ml, but a Zalando set says EDT 100ml + Bodywash 100ml – check which is in the box. EDT confirmed (The Perfume Shop, Superdrug, Next, FragranceNet, Parfumo). Notes agreed by Parfumo and The Perfume Shop (Next partial). Launched 2024. Women." + AW,
   "Tommy Hilfiger Tommy Girl Forever Eau de Toilette 100ml Gift Set",
   "Shop the Tommy Girl Forever 100ml Eau de Toilette gift set with body lotion. A fresh fruity floral with pear, blackberry, peony and sandalwood.",
   ["Fruity", "Floral", "Fresh"], ["Fruity", "Floral", "Fresh"], "Tommy Girl Forever Gift Set", status="needs-review",
   extra_blocks=[("What's Inside", ul(["Tommy Girl Forever Eau de Toilette 100ml", "Tommy Girl Forever Body Lotion 100ml"]))],
   volume="100ml Eau de Toilette + 100ml Body Lotion", **EDT)

# 4 Tommy Girl gift set 100ml
t = "Tommy Hilfiger Tommy Girl Eau de Toilette 100ml Gift Set"
FS("7640496670573", "Tommy Hilfiger", t, "Women", "100", "35.99", 3,
   [("Top", "Mandarin, Blackcurrant"), ("Heart", "Rose, Lily"), ("Base", "Cedarwood")],
   "Fresh · Floral · Citrus", "Daytime, work and casual weekends; spring and summer",
   "The original Tommy Girl: sparkling mandarin and blackcurrant with fresh rose and lily over a clean cedar base.",
   "Tommy Hilfiger Tommy Girl Eau de Toilette 100ml Gift Set pairs the brand's best-loved women's fragrance with a matching body lotion. Created in 1996, Tommy Girl captures a breezy, all-American spirit: it opens with zesty mandarin and tangy blackcurrant, brightened by camellia and apple blossom. Fresh rose and lily form the heart, and the scent settles onto a light, clean cedarwood base that keeps it airy and natural from morning to evening.",
   [("A modern classic", "Tommy Girl has been a favourite since the 1990s for its fresh, carefree character."),
    ("Matching body lotion", "moisturise first, then spray, for soft skin and a scent that stays fresher for longer."),
    ("Big 100ml bottle", "plenty of Eau de Toilette for spraying generously every day."),
    ("Easy gifting", "a ready-to-wrap set that suits teens, students and grown-up Tommy Girl fans alike.")],
   [("What's in the Tommy Girl 100ml gift set?", "Tommy Girl Eau de Toilette 100ml and Tommy Girl Body Lotion 100ml."),
    ("Is this the original Tommy Girl?", "Yes. This set contains the original 1996 Tommy Girl, not Tommy Girl Now or Tommy Girl Forever, which are different fragrances."),
    ("Is Tommy Girl a fresh or a sweet fragrance?", "Fresh. Citrus, blackcurrant and light florals over cedarwood give it a clean, airy feel rather than a heavy or sugary one, which is why it works so well in the daytime and in warm weather.")],
   "EAN 7640496670573 not found online; alt EAN 7640496671662 matched on Superdrug mp-00505768 ('Tommy Girl Gift Set EDT 100ml + Body Lotion 100ml'). Notes: only tiers agreed by 2+ sources (FragranceNet, ScentAdvice, Superdrug): mandarin, blackcurrant / rose, lily / cedarwood; camellia and apple blossom mentioned in text without a tier (sources disagree on tier); musk, jasmine single-source – left out. Family fresh floral / floral citrus (Superdrug), fruity floral (FragranceNet). Launched 1996. Women." + AW,
   "Tommy Hilfiger Tommy Girl Eau de Toilette 100ml Gift Set – Women's",
   "Shop the Tommy Girl 100ml Eau de Toilette gift set with 100ml body lotion. The original fresh floral with mandarin, blackcurrant, rose and cedar.",
   ["Fresh", "Floral", "Citrus"], ["Fresh", "Floral", "Citrus"], "Tommy Girl Gift Set",
   extra_blocks=[("What's Inside", ul(["Tommy Girl Eau de Toilette 100ml", "Tommy Girl Body Lotion 100ml"]))],
   volume="100ml Eau de Toilette + 100ml Body Lotion", **EDT)

# 5 Tommy Girl gift set 50ml
t = "Tommy Hilfiger Tommy Girl Eau de Toilette 50ml Gift Set"
FS("0022548430514", "Tommy Hilfiger", t, "Women", "50", "28.49", 5,
   [("Top", "Mandarin, Blackcurrant"), ("Heart", "Rose, Lily"), ("Base", "Cedarwood")],
   "Fresh · Floral · Fruity", "School, work, weekends and holidays; spring and summer",
   "A light, happy floral – juicy blackcurrant and mandarin, a fresh rose-and-lily heart and soft cedar.",
   "Tommy Hilfiger Tommy Girl Eau de Toilette 50ml Gift Set is a women's set featuring the 1996 classic Tommy Girl in a handy 50ml size, with a moisturising body lotion. The fragrance bursts open with mandarin and tart blackcurrant, with hints of camellia and apple blossom adding a dewy, green touch. Rose and lily give the heart its fresh, sunny femininity, and a clean cedarwood base rounds it off lightly, so the scent always feels relaxed and easy.",
   [("Perfect first fragrance", "fresh, light and uncomplicated – a lovely introduction to perfume."),
    ("Handy 50ml size", "small enough to slip into a bag or take on holiday."),
    ("Moisturise and scent", "the 100ml body lotion leaves skin soft and gently scented."),
    ("Great value gift", "a classic designer fragrance with a bonus lotion, boxed and ready to give.")],
   [("What's in the Tommy Girl 50ml gift set?", "Tommy Girl Eau de Toilette 50ml and Tommy Girl moisturising Body Lotion 100ml."),
    ("Is Tommy Girl suitable for teenagers?", "Yes. Its light, fresh floral style and gentle Eau de Toilette strength make it a popular first fragrance for teens, while still being loved by adults."),
    ("What does Tommy Girl smell like?", "Like a fresh spring morning: tangy blackcurrant and mandarin, a soft bunch of rose and lily, and a clean, woody whisper of cedar.")],
   "EAN 0022548430514 matched on Superdrug mp-00494485 ('Tommy Girl Gift Set 50ml EDT + 100ml Body Lotion'); alt 7640496671419 on Superdrug mp-00509034 (same set, 'moisturising body lotion'). Notes as Tommy Girl 100ml set (FragranceNet, ScentAdvice, Superdrug agreed tiers only; camellia, apple blossom in text without tier). Launched 1996. Women." + AW,
   "Tommy Hilfiger Tommy Girl Eau de Toilette 50ml Gift Set – Women's",
   "Shop the Tommy Girl 50ml Eau de Toilette gift set with 100ml body lotion. A light, fresh, classic floral with blackcurrant, mandarin, rose and lily.",
   ["Fresh", "Floral", "Fruity"], ["Fresh", "Floral", "Fruity"], "Tommy Girl Gift Set",
   extra_blocks=[("What's Inside", ul(["Tommy Girl Eau de Toilette 50ml", "Tommy Girl Body Lotion 100ml"]))],
   volume="50ml Eau de Toilette + 100ml Body Lotion", **EDT)

# 6 Tommy Girl New York
t = "Tommy Hilfiger Tommy Girl New York Eau de Toilette 100ml"
FS("7640496672171", "Tommy Hilfiger", t, "Women", "100", "29.49", 5,
   [("Top", "Bergamot, Star Fruit, Apple"), ("Heart", "Rose, Pomarose, Lily of the Valley"), ("Base", "Patchouli, Sandalwood, Ambrofix")],
   "Floral · Fruity · Fresh", "City days, brunch and evenings out; spring and summer",
   "A bright city floral of star fruit and apple, dewy roses and a smooth patchouli-sandalwood base.",
   "Tommy Hilfiger Tommy Girl New York Eau de Toilette 100ml is a fresh fruity floral for women, launched in 2025 and inspired by the energy of New York City. It opens with a zingy, exotic mix of bergamot, star fruit and crisp apple. The heart is a vibrant rose bouquet – classic rose with juicy Pomarose and delicate lily of the valley – and the scent settles on a modern base of patchouli, creamy sandalwood and the clean, ambery warmth of Ambrofix.",
   [("Big-city energy", "fizzy fruit and fresh roses feel upbeat, confident and on the move."),
    ("A modern Tommy Girl", "a new 2025 take on the Tommy Girl spirit, with a more contemporary rose heart."),
    ("Day into evening", "fresh enough for daytime, with a sandalwood and patchouli base that carries on into the night."),
    ("A stylish gift", "a 100ml bottle that makes a smart present for any Tommy fan.")],
   [("What does Tommy Girl New York smell like?", "Sparkling and juicy at first, with tropical star fruit and crunchy apple, then a fresh, fruity rose heart, drying down to a smooth, softly woody warmth."),
    ("Is it the same as the original Tommy Girl?", "No. Tommy Girl New York is a separate 2025 fragrance. It shares the brand's fresh, optimistic style but is built around a fruity rose accord rather than the original's blackcurrant and camellia."),
    ("Is there a men's version?", "Yes. Tommy New York for men was launched alongside it as a pair, with a fresh, spicy woody character.")],
   "EAN 7640496672171 seen in search results for eBay ('Tommy Girl New York EDT 3.4 oz'), parfumswinkel.com (EAN in URL, 100ml), lojashampoo.pt and Drogasmil (100ml) – pages not opened. Notes agreed by Next UK, Cloud10 Beauty, Paris.cl (Cloud10 also amber – left out). Launch 2025 (ScentAdvice; Aviontourism 2026 article on the pair). Family fresh floral fruity (Cloud10), floral (Paris.cl). Women." + AW,
   "Tommy Hilfiger Tommy Girl New York Eau de Toilette 100ml – Women's",
   "Shop Tommy Hilfiger Tommy Girl New York 100ml Eau de Toilette. A fruity floral with star fruit, apple, rose and sandalwood. Free UK delivery over £40.",
   ["Floral", "Fruity", "Fresh"], ["Floral", "Fruity", "Rose"], "Tommy Girl New York", **EDT)

# 7 Tommy Girl Summer (2025 edition)
t = "Tommy Hilfiger Tommy Girl Summer 2025 Eau de Toilette 100ml"
FS("7640496670399", "Tommy Hilfiger", t, "Women", "100", "34.99", 5,
   [("Top", "Bergamot, Watermelon"), ("Heart", "Neroli, Gardenia"), ("Base", "Vetiver, Musk")],
   "Floral · Citrus · Fruity", "Holidays, beach days and sunny weekends; summer",
   "A sunny holiday scent of juicy watermelon and bergamot, sun-warmed gardenia and a soft sandy vetiver.",
   "Tommy Hilfiger Tommy Girl Summer 2025 Eau de Toilette 100ml is the seasonal summer edition of Tommy Girl for women. It opens with a refreshing splash of bergamot and juicy watermelon, like the first sip of something cold on a hot day. Neroli and creamy gardenia give the heart a bright, solar floral glow, and it dries down to a relaxed base of sandy vetiver and soft musk that recalls warm skin after a day at the beach.",
   [("Summer in a bottle", "watermelon, neroli and gardenia feel light, sunny and carefree."),
    ("Made for warm weather", "a fresh Eau de Toilette that never feels heavy in the heat."),
    ("Seasonal edition", "the 2025 summer edition of Tommy Girl, with its own holiday-inspired notes."),
    ("Holiday-ready", "a cheerful choice for beach bags, festivals and summer gifts.")],
   [("Which Tommy Girl Summer is this?", "This is the Tommy Girl Summer 2025 edition (also sold as Summer Edition or Summer 25 Edition), not the earlier Vibrant Summer or Endless Summer versions, which have different notes."),
    ("What does Tommy Girl Summer 2025 smell like?", "Fresh and juicy, with watermelon and bergamot up front, a sunny neroli and gardenia heart, and a soft, warm, sandy finish of vetiver and musk."),
    ("Can I wear it outside of summer?", "Yes. It is designed for hot days and holidays, but its clean, bright character also works as a fresh everyday scent in spring.")],
   "EAN 7640496670399 matched on parfumswinkel.nl ('Tommy Girl Summer 25 Edition EDT' 100ml) and greta.shop ('Tommy Girl Summer Edition EDT' 100ml); search results Beautyplaza, iciParis XL. Title given '2025' to separate it from Vibrant Summer (2024, already on Shopify) – supplier name 'Tommy Girl Summer'. Notes agreed by parfumswinkel.nl, greta.shop, Luxplus UK. Family solar floral citrus (Luxplus only). Women." + AW,
   "Tommy Hilfiger Tommy Girl Summer 2025 Eau de Toilette 100ml – Women's",
   "Shop Tommy Hilfiger Tommy Girl Summer 2025 100ml Eau de Toilette. A sunny floral with watermelon, bergamot, neroli and gardenia. Free UK delivery over £40.",
   ["Floral", "Citrus", "Fruity"], ["Floral", "Citrus", "Fruity"], "Tommy Girl Summer 2025", **EDT)

# 8 Tommy New York (men)
t = "Tommy Hilfiger Tommy New York Eau de Toilette 100ml"
FS("7640496672140", "Tommy Hilfiger", t, "Men", "100", "29.49", 5,
   [("Top", "Bergamot, Lavender, Sage"), ("Heart", "Coriander, Cardamom, Pink Pepper, Elemi, Patchouli"), ("Base", "Cedarwood, Vetiver")],
   "Woody · Aromatic · Spicy", "Work, city days and evenings; all year round",
   "A fresh, spicy woody scent: lavender and sage, a buzz of cardamom and pink pepper, and dry cedar and vetiver.",
   "Tommy Hilfiger Tommy New York Eau de Toilette 100ml is a woody aromatic fragrance for men, launched in 2025 as a tribute to the pace of New York. It opens crisp and clean with bergamot, lavender and herbal sage. The heart warms up with a lively spice blend of coriander, cardamom and pink pepper, deepened by resinous elemi and earthy patchouli, before it settles on a dry, modern base of cedarwood and vetiver that feels sharp and put-together.",
   [("Fresh with a kick", "aromatic lavender and sage meet warm spices for a scent with real personality."),
    ("Effortlessly smart", "a clean woody finish that works with a suit as well as with jeans."),
    ("Year-round wear", "fresh enough for summer days, spicy enough for winter evenings."),
    ("A new Tommy", "a 2025 launch, paired with Tommy Girl New York – a great gift for couples.")],
   [("What does Tommy New York smell like?", "Like a crisp morning in the city: fresh citrus and herbal lavender, a warm buzz of cardamom and pepper, and a dry, woody finish of cedar and vetiver."),
    ("Is it like the original Tommy?", "It keeps Tommy's fresh, easy-going feel, but it is spicier and woodier than the classic 1995 Tommy, which is built around lavender, mint and apple."),
    ("Is it suitable for the office?", "Yes. It is clean and well-mannered, with enough spice to stand out without overpowering a room.")],
   "EAN 7640496672140 matched on Cocopanda FI ('Tommy New York EDT 100ml'); search results Hagel-shop, Beautyplaza, Profumerie Piselli. Notes agreed by Next UK, Cloud10, Notino FR, Cocopanda (Parfumo largely agrees). Third base note disputed (amber / Ambrofix / ambergris) – left out. Family woody aromatic (Cloud10, Hagel). Launch 2025 (Parfumo, ScentAdvice). Men." + AW,
   "Tommy Hilfiger Tommy New York Eau de Toilette 100ml – Men's Woody",
   "Shop Tommy Hilfiger Tommy New York 100ml Eau de Toilette for men. A woody aromatic with lavender, cardamom and cedar. Free UK delivery over £40.",
   ["Woody", "Aromatic", "Spicy"], ["Woody", "Spicy", "Lavender"], "Tommy New York", **EDT)

# 9 Tommy Now 100ml
t = "Tommy Hilfiger Tommy Now Eau de Toilette 100ml"
FS("0022548407912", "Tommy Hilfiger", t, "Men", "100", "36.99", 3,
   [("Top", "Bergamot, Mandarin"), ("Heart", "Ginger, Cardamom, Geranium"), ("Base", "Moss, Amberwood")],
   "Woody · Spicy · Citrus", "Everyday wear, the gym bag and nights out; spring and summer",
   "A zesty, energetic scent of mandarin, fresh ginger and a warm amberwood trail.",
   "Tommy Hilfiger Tommy Now Eau de Toilette 100ml is a woody spicy fragrance for men, launched in 2018 as the upbeat, digital-age counterpart to Tommy Girl Now. It opens with a juicy burst of bergamot and mandarin. Fresh ginger and cardamom bring a tingling spice to the heart, softened by green geranium, and the scent dries down to a smooth, modern base of moss and amberwood with a gently woody warmth.",
   [("Instant energy", "the citrus and ginger opening is bright and wakes you up."),
    ("Clean, modern spice", "cardamom and ginger give it character without any heaviness."),
    ("Great value size", "a 100ml bottle for generous, everyday spraying."),
    ("Casual and confident", "a laid-back scent that suits weekends, the gym and evenings out.")],
   [("What does Tommy Now smell like?", "Fresh and zesty, with mandarin and bergamot first, then a lively hit of ginger and cardamom, finishing on a warm, slightly mossy amberwood."),
    ("Is Tommy Now for men?", "Yes. Tommy Now is the men's fragrance; Tommy Girl Now is the separate women's version launched at the same time."),
    ("Is it a fresh or a warm fragrance?", "Mostly fresh: citrus and ginger lead, with a softly warm amberwood base, so it works best in the daytime and warmer months.")],
   "EAN 0022548407912 partly confirmed: in vperfumes URL ('Tommy Now EDT For Men' 100ml), UPCitemdb and Superbuys search titles (100ml EDT men). Alt EAN 7640496670252 confirmed on official usa.tommy.com and Jomashop (3.4oz EDT). Notes agreed by tommy.com, Escentual, Parfumo, Notino UK; Superdrug pyramid (grapefruit, sage, sandalwood) differs – not used. Family woody spicy (Escentual, vperfumes). Launch 2018. Men." + AW,
   "Tommy Hilfiger Tommy Now Eau de Toilette 100ml – Men's Woody Spicy",
   "Shop Tommy Hilfiger Tommy Now 100ml Eau de Toilette for men. A woody spicy scent with mandarin, ginger and amberwood. Free UK delivery over £40.",
   ["Woody", "Spicy", "Citrus"], ["Woody", "Spicy", "Citrus"], "Tommy Now", **EDT)

# 10 Tommy Now 30ml
t = "Tommy Hilfiger Tommy Now Eau de Toilette 30ml"
FS("7640496670269", "Tommy Hilfiger", t, "Men", "30", "23.99", 5,
   [("Top", "Bergamot, Mandarin"), ("Heart", "Ginger, Cardamom, Geranium"), ("Base", "Moss, Amberwood")],
   "Woody · Spicy · Citrus", "Travel, the gym and casual days out; spring and summer",
   "A pocket-sized hit of freshness: sparkling citrus, a spark of ginger and soft mossy woods.",
   "Tommy Hilfiger Tommy Now Eau de Toilette 30ml is the compact size of Tommy Now, the men's woody spicy scent from 2018. The first spray is all sunshine, with mandarin and bergamot. Within minutes a warm-cool contrast appears as ginger and cardamom meet the green, rosy freshness of geranium, and over time it relaxes into a soft trail of moss and amberwood that feels clean and comfortable.",
   [("Fits anywhere", "the 30ml bottle slips into a gym bag, jacket pocket or hand luggage."),
    ("Try it first", "a smaller, lower-cost way to get to know Tommy Now."),
    ("Easy refresh", "a quick spray after the gym or before going out brings back the citrus lift."),
    ("Stocking filler", "a neat, affordable designer gift for teens and young men.")],
   [("Is the 30ml the same scent as the 100ml?", "Yes. It is exactly the same Tommy Now Eau de Toilette, just in a smaller, travel-friendly bottle."),
    ("Can I take it in hand luggage?", "Yes. At 30ml it is well under the usual 100ml limit for liquids in cabin bags."),
    ("Who is Tommy Now best suited to?", "It suits anyone who likes fresh, citrusy fragrances with a little spice – it is light, easy-going and a popular choice for younger wearers.")],
   "EAN 7640496670269 matched on Walmart ('Tommy Now EDT Spray 1 oz', men) and Jomashop (1 oz, men). Same fragrance as Tommy Now 100ml: notes agreed by tommy.com, Escentual, Parfumo, Notino UK; Walmart lists bergamot, mandarin, 'spicy'. Superdrug calls the 30ml 'Tommy Homme Now'. Family woody spicy. Launch 2018. Men." + AW,
   "Tommy Hilfiger Tommy Now Eau de Toilette 30ml – Men's Woody Spicy",
   "Shop Tommy Hilfiger Tommy Now 30ml Eau de Toilette for men. A travel-size woody spicy scent with mandarin and ginger. Free UK delivery over £40.",
   ["Woody", "Spicy", "Citrus"], ["Woody", "Spicy", "Citrus"], "Tommy Now", **EDT)

write_outputs()
