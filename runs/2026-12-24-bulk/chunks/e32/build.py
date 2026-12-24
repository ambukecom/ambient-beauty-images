import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e32"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
TW = "The Woods Collection"

# ---------------------------------------------------------------- 1 Sunrise EDP 100ml
frag(bc="3760294350843", vendor=TW, title="The Woods Collection Sunrise Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=1,
     pyr=[("Top", "Bergamot"), ("Base", "Vanilla, Tobacco")],
     family="Woody · Spicy · Sweet", best_for="Evenings and cooler days – autumn and winter especially, with a sunny warmth that also suits spring mornings",
     hook="A warm, golden unisex scent – a bright lift of bergamot giving way to soft woods, wild tobacco and sweet vanilla.",
     opening="The Woods Collection Sunrise Eau de Parfum 100ml is a unisex fragrance for women and men from the French house, introduced in 2020. "
             "It opens with a clear, sparkling bergamot, like the first light of the day. "
             "As it settles, a soft violet accent and the smoky warmth of guaiac wood take over, giving the scent its woody, gently spiced character. "
             "The dry-down is where the name truly comes through: tobacco and vanilla melt together into a glowing, amber-toned finish that feels like low golden sunlight on the skin. "
             "As an eau de parfum, it wears with a rich, lasting presence.",
     love=[("Golden warmth", "a sweet-woody blend that feels cosy and enveloping without being heavy."),
           ("Made to share", "a genuinely unisex scent that sits just as well on him as on her."),
           ("Day into night", "bright enough to start the day, deep enough to carry into the evening."),
           ("Nature-inspired gift", "from a niche collection built around woods and nature – a thoughtful present for someone who likes something different.")],
     faqs=[("Is Sunrise a sweet fragrance?", "It has a gentle sweetness from vanilla, balanced by tobacco and woods, so it reads as warm and smooth rather than sugary."),
           ("Is it better for summer or winter?", "Its tobacco-vanilla base makes it especially comforting in autumn and winter, while the bergamot opening keeps it bright enough for cool spring mornings."),
           ("Is Sunrise suitable for men and women?", "Yes. The Woods Collection presents it as unisex, and its woody, sweet-spicy balance makes it easy for anyone to wear.")],
     note="EAN 3760294350843 = Laure.sa (image filenames, Sunrise 100ml EDP) + supplier. EDP 100ml unisex = Ferwer + FragranceNet + Cosmetics Online NZ. "
          "Notes: bergamot top = FragranceNet + Cosmetics Online NZ; vanilla + tobacco base = FragranceNet + Cosmetics Online NZ + Laure (wild tobacco, sweet vanilla). "
          "Violet and guaiac wood confirmed by FragranceNet + Cosmetics Online NZ but tiers disagree (violet heart vs top; guaiac base vs heart) – kept out of the pyramid, mentioned only in the text. "
          "Parfumo lists different, garbled notes (freesia, melon, plum + nonsense entry) – ignored. Woody/sweet/spicy = FragranceNet; aromatic-spicy = Ferwer. 2020 = Ferwer + FragranceNet + Cosmetics Online NZ. Unisex = supplier + sources.",
     seo_t="The Woods Collection Sunrise Eau de Parfum 100ml – Unisex Woody",
     seo_d="Shop The Woods Collection Sunrise 100ml Eau de Parfum, unisex. A warm woody fragrance with bergamot, tobacco and vanilla. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Vanilla"], pname="Sunrise Eau de Parfum")

# ---------------------------------------------------------------- 2 Timeless Sands EDP 100ml
frag(bc="3760294350584", vendor=TW, title="The Woods Collection Timeless Sands Eau de Parfum 100ml", gender="Unisex", size="100", price="39.99", qty=1,
     pyr=[("Top", "Bergamot, Orange Blossom"), ("Base", "Cedar, Tonka Bean")],
     family="Floral · Woody · Fresh", best_for="Daytime, holidays and relaxed weekends – spring and summer especially",
     hook="A luminous, sun-warmed unisex scent – fresh bergamot and orange blossom drifting into smooth cedar and creamy tonka.",
     opening="The Woods Collection Timeless Sands Eau de Parfum 100ml is a unisex fragrance for women and men, inspired by sunlit Mediterranean shores. "
             "It opens fresh and radiant, with zesty bergamot and the soft white-floral glow of orange blossom. "
             "As it warms on the skin, it moves into a dry, elegant woodiness of cedar. "
             "Tonka bean rounds off the base with a gentle, creamy warmth – this is how the scent delivers its name, evoking the softness of sand that has held the heat of the sun all day. "
             "As an eau de parfum, it keeps that calm, warm glow close to the skin for a good part of the day.",
     love=[("Holiday in a bottle", "a fresh, luminous blend that brings to mind a warm afternoon by the sea."),
           ("Light but polished", "bright citrus and florals with a smooth woody base, so it never feels too sweet or too heavy."),
           ("Easy for everyone", "a relaxed unisex character that suits every day, from the office to a weekend away."),
           ("Great value 100ml", "a generous bottle at an accessible price – a lovely gift or a daily signature.")],
     faqs=[("What kind of fragrance is Timeless Sands?", "A fresh, softly floral woody scent: citrus and orange blossom on top, settling into cedar and a creamy tonka warmth."),
           ("Is it a heavy scent?", "No. It is bright and airy at first and becomes smooth and comforting, which makes it easy to wear in warm weather and in the daytime."),
           ("Can I wear it to work?", "Yes – its clean citrus-floral opening and soft woody finish are refined and unobtrusive, ideal for the office.")],
     note="EAN 3760294350584 = Laure.sa (image filenames, Timeless Sands 100ml EDP) + supplier. EDP 100ml unisex = FragranceNet + Laure + French Fragrance AE + Jashanmal. "
          "Notes = FragranceNet (coriander, bergamot, orange blossom / cedar / ambrette, vanilla, tonka) + Laure (bergamot, lemon, mandarin, orange flower top; cedar, tonka, amber, benzoin base) – only agreed notes kept; Laure's tiers used (FragranceNet lists cedar mid). "
          "Parfumo lists a completely different 2022 pyramid (pear, white cognac, iris, jasmine, white musk…) – possibly a reformulation/new packaging; FragranceNet says 2017 'old packaging'. Majority (EAN-matched Laure + FragranceNet) used; launch year left out. "
          "Floral/woody = FragranceNet; fresh = Laure + Parfumo. Mediterranean shores inspiration = Laure. Unisex = supplier + sources.",
     seo_t="The Woods Collection Timeless Sands Eau de Parfum 100ml – Unisex",
     seo_d="Shop The Woods Collection Timeless Sands 100ml Eau de Parfum, unisex. A fresh woody floral with bergamot, cedar and tonka. Free UK delivery over £40.",
     of=["Floral", "Woody", "Fresh"], fr=["Floral", "Citrus", "Woody"], pname="Timeless Sands Eau de Parfum")

# ---------------------------------------------------------------- 3 Twilight EDP 100ml
frag(bc="3760294350591", vendor=TW, title="The Woods Collection Twilight Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=1,
     pyr=[("Top", "Fruity Notes"), ("Heart", "Tuberose, Ylang-Ylang, Jasmine"), ("Base", "Amber, Musk, Woody Notes, Patchouli")],
     family="Floral · Woody · Musky", best_for="Evenings, dates and nights out – autumn and winter especially",
     hook="A sensual dusk-time scent – a juicy fruity opening, a lush heart of tuberose and jasmine, and a warm amber-musk trail.",
     opening="The Woods Collection Twilight Eau de Parfum 100ml is a unisex fragrance for women and men, launched in 2017 and inspired by the moment day turns to night. "
             "It opens bright and fruity, with a lively sweetness that catches the last light. "
             "The heart then blooms into rich white flowers – creamy tuberose, exotic ylang-ylang and heady jasmine. "
             "As darkness falls in the dry-down, amber, musk, patchouli and woods take over, wrapping the florals in a deep, sensual warmth that gives Twilight its evening mood. "
             "As an eau de parfum, it leaves a noticeable, lasting trail.",
     love=[("After-dark character", "a floral-musky blend designed for the evening, with real depth and allure."),
           ("White flowers, warmly wrapped", "lush florals balanced by amber and patchouli so they feel rich rather than sweet."),
           ("Confident to share", "a unisex scent for anyone who enjoys bold floral woods."),
           ("Memorable gift", "a niche-style fragrance that stands out from the usual high-street choices.")],
     faqs=[("Is Twilight more floral or woody?", "Both: it is floral at heart, built on tuberose, ylang-ylang and jasmine, but the amber, musk and patchouli base gives it a clear woody, musky finish."),
           ("When is the best time to wear Twilight?", "As the name suggests, it shines in the evening – dinners, dates and nights out, especially in the cooler months."),
           ("Can men wear a tuberose and jasmine scent?", "Yes. Twilight is designed as unisex, and its musky, woody base keeps the white flowers grounded and easy to wear for anyone.")],
     note="EAN 3760294350591 = Qogita (GTIN, Twilight EDP) + supplier. EDP 100ml unisex = Ferwer + Niceone SA + FragranceNet. "
          "Notes = Niceone SA + Ferwer (identical pyramid: fruity notes / tuberose, ylang-ylang, jasmine / amber, musk, woody notes, patchouli) + FragranceNet (same notes, untiered). "
          "Floral woody musk = Niceone + Ferwer; 2017 = FragranceNet + Niceone; dusk/evening concept = Ferwer + Niceone. Unisex = supplier + sources.",
     seo_t="The Woods Collection Twilight Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop The Woods Collection Twilight 100ml Eau de Parfum, unisex. A sensual floral woody musk with tuberose, jasmine and amber. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Jasmine", "Woody"], pname="Twilight Eau de Parfum")

# ---------------------------------------------------------------- 4 Wild Roses EDP 100ml (needs-review: tiers unconfirmed)
frag(bc="3760294350607", vendor=TW, title="The Woods Collection Wild Roses Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=1,
     pyr=[("Key Notes", "Rose, Jasmine, Amber, Musk")],
     family="Floral · Woody", best_for="Daytime, spring outings and romantic occasions – spring and summer especially",
     hook="A romantic, nature-inspired rose – blooming rose and jasmine softened by warm amber and musk.",
     opening="The Woods Collection Wild Roses Eau de Parfum 100ml is a unisex fragrance for women and men, inspired by roses blooming freely in nature. "
             "It opens fresh and bright before the rose comes forward, delivering the name with an open, natural floral character rather than a powdery, old-fashioned one. "
             "Jasmine adds a soft, luminous depth to the bouquet. "
             "As it settles, amber and musk give the flowers a gentle warmth and a smooth, skin-close finish. "
             "As an eau de parfum, it carries the scent comfortably through the day.",
     love=[("Rose with a natural feel", "a fresh, untamed take on rose that feels romantic but modern."),
           ("Soft, warm finish", "amber and musk round off the florals for a smooth, comforting trail."),
           ("For him or her", "a unisex floral that anyone who loves rose can make their own."),
           ("A thoughtful gift", "an elegant floral from a nature-inspired niche collection, ideal for birthdays and anniversaries.")],
     faqs=[("Is Wild Roses a single-note rose fragrance?", "No – rose leads, but jasmine, amber and musk build it into a fuller, softly warm floral."),
           ("Is it suitable for men?", "Yes. It is presented as unisex, and its amber-musk warmth makes the rose easy for anyone to wear."),
           ("When does Wild Roses work best?", "It feels most at home in spring and summer and in the daytime, but the warm base also makes it a lovely choice for a romantic evening.")],
     note="NEEDS REVIEW: notes rose, jasmine, amber, musk confirmed by FragranceNet + Ferwer, but only FragranceNet gives tiers (rose top / musk, amber heart / jasmine base – unusual) and EAN-matched Laure.sa describes a citrus opening into florals – so notes are shown as 'Key Notes' without a pyramid; please confirm the pyramid. "
          "EAN 3760294350607 = Qogita (GTIN) + Laure (image filenames) + supplier. EDP 100ml unisex = Ferwer + FragranceNet + Laure. Floral with woody notes = Ferwer; fresh floral = Laure; 2016 = FragranceNet + Ferwer (left out of text). Unisex = supplier + sources.",
     seo_t="The Woods Collection Wild Roses Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop The Woods Collection Wild Roses 100ml Eau de Parfum, unisex. A romantic floral fragrance with rose, jasmine and amber. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Jasmine"], pname="Wild Roses Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 5 Versace The Dreamer EDT 50ml
frag(bc="8011003996179", vendor="Versace", title="Versace The Dreamer Eau de Toilette 50ml", gender="Men", size="50", price="28.99", qty=1,
     pyr=[("Top", "Juniper, Tarragon, Artemisia"), ("Heart", "Iris, Lily, Flax Flower"), ("Base", "Amber, Tobacco Flower")],
     family="Oriental · Aromatic · Floral", best_for="Everyday wear, the office and relaxed evenings – all year round, autumn especially",
     hook="A dreamy, softly warm men's classic – aromatic tarragon and juniper, an unusual floral heart of iris and flax, and a gentle amber-tobacco finish.",
     opening="Versace The Dreamer Eau de Toilette 50ml is a men's fragrance and one of Versace's best-loved classics, an oriental with a distinctive, gently unconventional character. "
             "It opens herbal and fresh, with juniper, tarragon and artemisia giving a green, slightly bittersweet lift. "
             "The heart turns unexpectedly floral for a men's scent – powdery iris, lily and airy flax flower lend it a soft, contemplative mood that suits its name. "
             "It dries down on warm amber and tobacco flower, creating a smooth, quietly sensual finish. "
             "As an eau de toilette, it is light enough for daily wear and easy to refresh through the day.",
     love=[("A cult classic", "a long-standing Versace signature with a loyal following and a character all of its own."),
           ("Fresh meets warm", "herbal brightness balanced by a mellow amber-tobacco base, so it works from morning to evening."),
           ("Understated sophistication", "a refined scent for men who prefer subtle over loud."),
           ("Handy 50ml size", "a practical bottle that is easy to carry and a well-priced gift.")],
     faqs=[("Why is it called The Dreamer?", "Its soft floral heart of iris, lily and flax, wrapped in amber and tobacco flower, gives it a calm, reflective and slightly romantic mood rather than a loud, sporty one."),
           ("Is The Dreamer a fresh or a warm fragrance?", "Both: it opens fresh and herbal with juniper and tarragon, then becomes softer and warmer as amber and tobacco flower come through."),
           ("Is it suitable for the office?", "Yes. As a smooth eau de toilette with a gentle projection, it is refined enough for work and easy to wear every day.")],
     note="EAN 8011003996179 = Tendance Parfums (image filenames, The Dreamer EDT 50ml) + supplier; 50ml EDT also listed by Notino UK. "
          "Notes = The Perfume Shop + Notino UK + Tendance Parfums (juniper, tarragon, artemisia/mugwort / iris, lily, flax flower / amber, tobacco flower; Tendance adds elderberry – left out). "
          "Oriental = TPS + Notino + Tendance. Launch year (1996, Tendance only) left out. Not the 100ml (already live). Men = supplier + sources.",
     seo_t="Versace The Dreamer Eau de Toilette 50ml – Men's Oriental",
     seo_d="Shop Versace The Dreamer 50ml Eau de Toilette for men. An aromatic oriental with tarragon, iris, amber and tobacco flower. Free UK delivery over £40.",
     of=["Oriental", "Aromatic", "Floral"], fr=["Oriental", "Floral"], pname="The Dreamer Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Versace Woman EDP 50ml
frag(bc="8018365250260", vendor="Versace", title="Versace Woman Eau de Parfum 50ml", gender="Women", size="50", price="28.49", qty=5,
     pyr=[("Top", "Jasmine, Bergamot, Frangipani"), ("Heart", "Lotus, Raspberry, Plum, Cedar"), ("Base", "Ambergris")],
     family="Floral · Fruity · Woody", best_for="Evenings, special occasions and date nights – autumn and winter especially",
     hook="A glamorous fruity floral – jasmine and frangipani, juicy raspberry and plum, and a smooth ambergris finish.",
     opening="Versace Woman Eau de Parfum 50ml is a women's fragrance that captures the elegant, confident spirit of the Versace woman. "
             "It opens with jasmine and frangipani brightened by bergamot, giving a radiant floral start. "
             "At the heart, delicate lotus meets ripe raspberry and plum, with a soft woody accent of cedar that adds structure to the sweetness. "
             "It dries down on warm ambergris for a smooth, sensual finish. "
             "As an eau de parfum, it has a polished, lasting presence that suits dressing up.",
     love=[("Effortless glamour", "a fruity floral with a touch of couture elegance, made for occasions."),
           ("Fruit with finesse", "raspberry and plum add juiciness, while cedar and ambergris keep it refined and grown-up."),
           ("A classic Versace signature", "a well-established women's fragrance from the Italian fashion house."),
           ("Perfect 50ml gift", "an elegant size and price point that makes a lovely present.")],
     faqs=[("Is Versace Woman a sweet perfume?", "It has a gentle fruity sweetness from raspberry and plum, balanced by jasmine, cedar and ambergris, so it feels elegant rather than sugary."),
           ("Is Versace Woman floral or fruity?", "Both: jasmine, frangipani and lotus give it a floral heart, raspberry and plum add a ripe fruity touch, and cedar and ambergris lend a smooth woody finish."),
           ("When is it best to wear?", "It shines at evening events, dinners and special occasions, and its warm base makes it especially lovely in the cooler months.")],
     note="EAN 8018365250260 = Superdrug (Versace Woman EDP Sp 50ml, product 805952) + Tendance Parfums (image filenames, 50ml). EDP 50ml = Superdrug + Lookfantastic + Escentual + Boots. "
          "Notes = Tendance Parfums + Escentual (jasmine, bergamot, frangipani / lotus, raspberry, plum, cedar / ambergris); cedar in heart = Escentual + Tendance expert text; Escentual adds wild rose, musk, inoki wood (single source; Superdrug mentions roses and cassis untiered) – left out. "
          "Floral = Tendance + Escentual; fruity/woody = Escentual. Perfumer (Christine Nagel) Escentual only – left out. Not the 100ml (already live). Women = supplier + sources.",
     seo_t="Versace Woman Eau de Parfum 50ml – Women's Fruity Floral",
     seo_d="Shop Versace Woman 50ml Eau de Parfum for women. An elegant fruity floral with jasmine, raspberry, plum and ambergris. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Jasmine", "Fruity"], pname="Versace Woman Eau de Parfum")

write_outputs(OUT)
