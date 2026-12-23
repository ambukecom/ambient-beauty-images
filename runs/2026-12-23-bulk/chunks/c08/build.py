import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
JC, KS, KZ = "Jimmy Choo", "Kate Spade", "Kenzo"

# ---------------------------------------------------------------- 1 Jimmy Choo Floral EDT 90ml
frag(bc="3386460103688", vendor=JC, title="Jimmy Choo Floral Eau de Toilette 90ml", gender="Women", size="90", price="44.99", qty=5,
     pyr=[("Top", "Bergamot, Mandarin, Nectarine"), ("Heart", "Magnolia, Sweet Pea, Apricot Blossom"), ("Base", "Ambroxan, Musk, Blond Woods")],
     family="Floral · Fruity · Fresh", best_for="Daytime, brunches and weekends away – spring and summer especially",
     hook="A bright, springlike fruity floral – juicy nectarine and mandarin, a soft magnolia and sweet pea heart, and a clean musky finish.",
     opening="Jimmy Choo Floral Eau de Toilette 90ml is a fresh, light-hearted women's fragrance that captures the feeling of the city in springtime, with flowers in bloom and fruit at every stall. "
             "It opens with a sparkling burst of bergamot and mandarin, made sweeter and juicier by nectarine. "
             "The heart turns softly floral, with creamy magnolia, delicate sweet pea and apricot blossom. "
             "It settles on a smooth base of ambroxan, musk and blond woods that keeps the flowers clean and airy rather than heavy. "
             "As an eau de toilette, it is easy to spritz on through the day.",
     love=[("Spring in a bottle", "a cheerful, sunny floral that lifts the mood on bright days."),
           ("Light and wearable", "fresh enough for the office, the park or a long lunch with friends."),
           ("A pretty green bottle", "textured mint-green glass with a carved, jewel-like cap that looks lovely on a dressing table."),
           ("Generous 90ml", "the largest size of Floral, made for wearing as an everyday signature.")],
     faqs=[("How is Floral different from the original Jimmy Choo Eau de Parfum?", "Floral is lighter and more playful. It leans on juicy fruit and spring flowers, while the original Jimmy Choo is a richer, sweeter fruity-chypre style."),
           ("Is Jimmy Choo Floral good for summer?", "Yes. Its citrus-and-nectarine opening and airy floral heart are made for warm weather and daytime wear."),
           ("Is it a strong fragrance?", "It is an eau de toilette with a soft, fresh character, so it sits closer to the skin than a heavy eau de parfum and is easy to reapply.")],
     note="Name/size/EDT match supplier; EAN 3386460103688 not found on retailer pages (searches returned nothing) – identity from name + size. 90ml EDT = Lookfantastic 12611942 + Notino UK. "
          "Notes = Lookfantastic + Notino (identical pyramid; LF 'blond wood', Notino 'woody notes'; tangerine = mandarin). Floral = LF; fruity floral = Notino. "
          "Green textured bottle with carved cap = LF; mint Murano-style glass = Notino. Launch 2019 (Notino only) left out. Comparison with the original JC EDP is general. Women = supplier + sources.",
     seo_t="Jimmy Choo Floral Eau de Toilette 90ml – Women's Fruity Floral",
     seo_d="Shop Jimmy Choo Floral 90ml Eau de Toilette for women. A fresh fruity floral with nectarine, magnolia, sweet pea and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fruity", "Fresh"], pname="Floral Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Jimmy Choo Man Ice EDT 100ml
frag(bc="3386460082174", vendor=JC, title="Jimmy Choo Man Ice Eau de Toilette 100ml", gender="Men", size="100", price="48.99", qty=5,
     pyr=[("Top", "Mandarin, Bergamot, Cedrat"), ("Heart", "Vetiver, Patchouli, Cedarwood, Apple"), ("Base", "Musk, Moss, Dry Amber")],
     family="Citrus · Woody · Aromatic", best_for="Day-to-night wear, the office and warm-weather evenings – spring and summer especially",
     hook="A cool, citrus-led men's scent – icy mandarin and bergamot over earthy vetiver and a dry amber-musk base.",
     opening="Jimmy Choo Man Ice Eau de Toilette 100ml is a fresh, confident fragrance for men that takes the Jimmy Choo Man signature in a crisper, more refreshing direction. "
             "It opens with a cool burst of mandarin, bergamot and cedrat – the 'ice' of the name, bright and chilled rather than sweet. "
             "The heart warms with earthy vetiver, patchouli and cedarwood, lifted by a crisp touch of apple. "
             "It dries down to musk, moss and dry amber for a smooth, masculine trail. "
             "As an eau de toilette, it feels light and invigorating while keeping a grown-up, woody backbone.",
     love=[("Refreshing but not simple", "a citrus opening that settles into earthy woods, so it stays interesting all day."),
           ("Day-to-night versatility", "fresh enough for work, polished enough for dinner."),
           ("Great for warm weather", "its chilled citrus character comes into its own on hot days."),
           ("Big 100ml bottle", "a generous size for an everyday signature, and an easy gift for him.")],
     faqs=[("What does the 'Ice' in Man Ice mean?", "It refers to the cool, chilled citrus opening of mandarin, bergamot and cedrat, which makes it brighter and fresher than the original Jimmy Choo Man."),
           ("Is Man Ice suitable for the office?", "Yes. It is fresh and clean with a soft woody base, so it is easy to wear in close company."),
           ("Is it a summer fragrance?", "It shines in spring and summer, but its vetiver, moss and amber base gives it enough depth to wear year round.")],
     note="Name/size/EDT match supplier; EAN 3386460082174 not found on retailer pages – identity from name + size. 100ml EDT = Lookfantastic 11998219 + John Lewis 46785703. "
          "Notes = Lookfantastic + Selfridges (identical pyramid) + John Lewis (same notes but ambroxan instead of dry amber in base – LF/Selfridges used). Citrus = LF + John Lewis; fresh aromatic = John Lewis; earthy = LF. "
          "Day-to-night = Selfridges. Bottle/launch year/perfumer not confirmed – left out. JL says discontinued online. Men = supplier + sources.",
     seo_t="Jimmy Choo Man Ice Eau de Toilette 100ml – Men's Citrus Woody",
     seo_d="Shop Jimmy Choo Man Ice 100ml Eau de Toilette for men. A cool citrus woody scent with mandarin, vetiver and dry amber. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Aromatic"], fr=["Citrus", "Woody", "Fresh"], pname="Man Ice Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Jimmy Choo Man Intense EDT 50ml
frag(bc="3386460078887", vendor=JC, title="Jimmy Choo Man Intense Eau de Toilette 50ml", gender="Men", size="50", price="40.99", qty=5,
     pyr=[("Top", "Lavender"), ("Heart", "Davana"), ("Base", "Amber, Cistus, Tonka Bean")],
     family="Fougère · Amber · Woody", best_for="Evenings, nights out and date nights – autumn and winter especially",
     hook="A darker, more seductive Jimmy Choo Man – bittersweet lavender and davana warming into amber, cistus and tonka.",
     opening="Jimmy Choo Man Intense Eau de Toilette 50ml is a richer, deeper version of Jimmy Choo Man for men, made for a confident, free-spirited character. "
             "It opens on aromatic lavender, sharpened with a hint of black pepper. "
             "The heart brings fruity, slightly boozy davana, softened by a juicy touch of honeydew melon. "
             "It dries down to warm amber, resinous cistus and sweet tonka bean, with patchouli adding depth – and this is where the 'Intense' shows, in a warmer, more ambery trail than the original. "
             "As an eau de toilette, it is still easy to wear, just with more evening presence.",
     love=[("Original with more depth", "the fresh lavender signature of Jimmy Choo Man reworked with amber and tonka for a warmer finish."),
           ("Made for evenings", "a seductive, ambery character that suits nights out and cooler months."),
           ("Hip-flask bottle", "a sleek, dark bottle inspired by an antique hip flask, in black translucent lacquer with gunmetal accents."),
           ("Easy 50ml size", "a practical bottle for trying a new evening scent or giving as a gift.")],
     faqs=[("How is Man Intense different from Jimmy Choo Man?", "Man Intense is warmer and more sensual. It keeps the lavender opening but adds davana, amber, cistus and tonka bean for a deeper, sweeter trail."),
           ("Is Jimmy Choo Man Intense an eau de toilette or eau de parfum?", "This is the eau de toilette. 'Intense' describes the richer, ambery character of the scent rather than the concentration."),
           ("When is the best time to wear it?", "Its warm fougère-amber character is ideal for evenings, dates and the autumn and winter months.")],
     note="EAN 3386460078887 = Harvey Nichols (Man Intense EDT 50ml, UPC field). 50ml EDT = Harvey Nichols + Lookfantastic 11998215. "
          "Notes: sources disagree on tiers – LF: lavender, patchouli, black pepper / honeydew, davana / amber, cistus, tonka; Parfumo: lavender, melon, mandarin / geranium, pepper, davana / cistus, patchouli, tonka; HN: lavender / davana / ambroxan (+ patchouli, pepper, melon, amber in text). "
          "Only agreed tiers listed (lavender top; davana heart; cistus + tonka base = LF + Parfumo; amber = LF + HN). Pepper, melon, patchouli (all 3 sources) mentioned in prose only. "
          "Fougère amber woody = HN; oriental fougère = LF. Hip-flask bottle, black lacquer + gunmetal = HN + LF. Men = supplier + sources.",
     seo_t="Jimmy Choo Man Intense Eau de Toilette 50ml – Men's Fougère Amber",
     seo_d="Shop Jimmy Choo Man Intense 50ml Eau de Toilette for men. A warm fougère amber with lavender, davana and tonka bean. Free UK delivery over £40.",
     of=["Fougere", "Oriental", "Woody"], fr=["Lavender", "Woody", "Oriental"], pname="Man Intense Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Kate Spade Chérie EDP 60ml
frag(bc="3386460136341", vendor=KS, title="Kate Spade Chérie Eau de Parfum 60ml", gender="Women", size="60", price="30.99", qty=4,
     pyr=[("Top", "Redcurrant, Raspberry, Mandarin"), ("Heart", "Sweet Pea, Jasmine Sambac, Rose"), ("Base", "White Woods, Ambrofix, Musk")],
     family="Floral · Fruity · Musky", best_for="Everyday wear, dates and celebrations – spring and summer especially",
     hook="A joyful, tangy-sweet floral – redcurrant and raspberry over sweet pea and jasmine, finished with cosy white musks.",
     opening="Kate Spade Chérie Eau de Parfum 60ml is a playful women's fragrance inspired by enchanting adventure, mixing New York energy with Parisian romance – chérie means 'sweetheart' in French. "
             "It opens with a tangy burst of redcurrant, raspberry and mandarin. "
             "The heart is a bouquet of sweet pea, jasmine sambac and rose, soft and romantic. "
             "It settles on white woods, Ambrofix and musk, leaving a warm, optimistic trail that lingers close to the skin. "
             "As an eau de parfum, it has the depth to carry from morning into the evening.",
     love=[("Fun and romantic", "a fruity-floral that feels cheerful and flirty without being too sugary."),
           ("Cosy finish", "white woods and musk give the bright fruit a soft, comforting landing."),
           ("Pop-art bottle", "a bold, colourful bottle in hot pink and red with Kate Spade's signature stripes."),
           ("A sweet gift", "the name and the playful bottle make it a lovely present for a friend, partner or daughter.")],
     faqs=[("What does Chérie mean?", "Chérie is French for 'sweetheart' or 'dearest' – the fragrance blends New York spirit with a romantic Parisian feel."),
           ("Is Chérie very sweet?", "It is fruity and bright, but the tangy redcurrant and the floral heart keep it fresh, and the musky woods stop it from feeling sugary."),
           ("Which size is this?", "This is the 60ml (2 fl oz) Eau de Parfum spray – a mid-size bottle that is easy to keep on the dressing table.")],
     note="Supplier name typo 'Eau de Pafrum' corrected to Eau de Parfum. EAN 3386460136341 not found on retailer pages – identity from name + size. 60ml EDP = katespade.co.uk KS005A02. "
          "Notes = katespade.co.uk (redcurrant, raspberry / sweet pea, jasmine sambac / white woods, Ambrofix, musk) + Dillard's + FQ magazine (both add Italian mandarin top, rose heart). "
          "Floral fruity musky = Dillard's. 'Sweetheart'/New York + Paris inspiration = Kate Spade UK + Dillard's. Pop-art bottle, hot pink/red, stripes = FQ (bottle in product images). "
          "Perfumer Louise Turner + launch year single source – left out. Women = supplier + sources.",
     seo_t="Kate Spade Chérie Eau de Parfum 60ml – Women's Fruity Floral",
     seo_d="Shop Kate Spade Chérie 60ml Eau de Parfum for women. A joyful fruity floral with redcurrant, sweet pea, jasmine and musk. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Fruity", "Floral", "Jasmine", "Rose"], pname="Chérie Eau de Parfum")

# ---------------------------------------------------------------- 5 Kate Spade Bloom EDT 60ml
frag(bc="3386460145053", vendor=KS, title="Kate Spade Bloom Eau de Toilette 60ml", gender="Women", size="60", price="33.49", qty=5,
     pyr=[("Top", "Lemon, Granny Smith Apple, Sweet Orange"), ("Heart", "White Camellia, Orange Blossom, Ylang-Ylang"), ("Base", "Cedarwood, Cashmeran, Sandalwood")],
     family="Citrus · Floral · Woody", best_for="Daytime, work and weekend wear – spring and summer especially",
     hook="A fresh, radiant citrus floral – zesty lemon and green apple, a white camellia heart and a soft cashmeran-sandalwood base.",
     opening="Kate Spade New York Bloom Eau de Toilette 60ml is a bright, cheerful women's fragrance designed as an easy-to-love signature scent. "
             "It opens with sparkling lemon, crisp Granny Smith apple and sweet orange. "
             "The heart blossoms into white camellia, orange blossom and ylang-ylang – this is where the name comes alive, like a garden coming into flower. "
             "It dries down to a warm, woody base of cedarwood, cashmeran and sandalwood that softens the freshness. "
             "As an eau de toilette, it feels light and uplifting.",
     love=[("Instantly uplifting", "a zesty, sunny opening that feels like a breath of fresh air."),
           ("Clean white florals", "camellia and orange blossom give it a soft, polished elegance."),
           ("Soft woody warmth", "cashmeran and sandalwood leave a smooth, skin-like finish."),
           ("Feminine bottle", "softly curved glass with a pale pink and rose gold cap carrying the spade logo.")],
     faqs=[("What does Kate Spade Bloom smell like?", "Fresh and sunny: zesty lemon and crisp green apple first, then a soft bouquet of white flowers, settling into a creamy, woody warmth."),
           ("Is Bloom a good everyday perfume?", "Yes. It is a light, fresh eau de toilette designed as a signature scent, so it suits work, weekends and daytime plans."),
           ("How does it compare with Kate Spade Chérie?", "Bloom is fresher and more citrus-floral, while Chérie is a fruitier, berry-led eau de parfum with a musky finish.")],
     note="EAN 3386460145053 not found on retailer pages – identity from name + size. 60ml EDT = katespade.co.uk KS007A02 + Notino UK. Title uses 'Kate Spade' (vendor) – supplier 'Kate Spade New York Bloom'. "
          "Notes = katespade.co.uk + Notino + Zalora blog (identical; 'Lemon Primofiore'/'Sicilian lemon' = lemon; Zalora adds musky notes in base). Citrus/fruity/floral/woody = Notino; fresh citrus-floral = KS UK. "
          "Bottle (curved, pale pink + rose gold cap with spade logo) = Zalora (+ product images). Launch 2024 + perfumer Sophie Labbé = Zalora only – left out. Women = supplier + sources.",
     seo_t="Kate Spade Bloom Eau de Toilette 60ml – Women's Citrus Floral",
     seo_d="Shop Kate Spade Bloom 60ml Eau de Toilette for women. A fresh citrus floral with lemon, green apple, camellia and sandalwood. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Woody"], fr=["Citrus", "Floral", "Sandalwood", "Fresh"], pname="Bloom Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Kenzo Flower Ikebana Indigo EDP 75ml
frag(bc="3274872480728", vendor=KZ, title="Kenzo Flower Ikebana Indigo Eau de Parfum 75ml", gender="Women", size="75", price="51.49", qty=4,
     pyr=[("Top", "Indigo Ink Accord"), ("Heart", "Iris"), ("Base", "Blue Vanilla Accord")],
     family="Floral · Amber · Mineral", best_for="Daytime and evening wear, from the office to dinner – all year round",
     hook="A minimalist, inky floral amber – an indigo ink accord, powdery iris and a soft blue vanilla finish.",
     opening="Kenzo Flower Ikebana Indigo Eau de Parfum 75ml is a women's fragrance from the Flower Ikebana collection, launched in 2025 and created with perfumer Ane Ayo. "
             "It opens on an unusual indigo ink accord, giving the scent a cool, mineral, almost watercolour feel. "
             "At its heart sits iris, soft and slightly powdery. "
             "It dries down to a blue vanilla accord that wraps the flower in a gentle, ambery warmth – this is where the 'Indigo' comes through, the deep blue mood of ink meeting creamy vanilla. "
             "As an eau de parfum, it gives a lasting, close-to-the-skin trail.",
     love=[("Something different", "a fresh take on the Kenzo Flower family, built on ink, iris and vanilla rather than a classic bouquet."),
           ("Minimal and elegant", "only three key accords, so it feels clean, modern and refined."),
           ("Soft warmth", "blue vanilla gives the cool, mineral opening a comforting, ambery finish."),
           ("A modern gift", "part of the Flower Ikebana collection, a thoughtful choice for someone who loves contemporary, understated florals.")],
     faqs=[("What does an 'indigo ink' note smell like?", "It is a mineral, slightly cool accord inspired by ink – it gives the opening a clean, airy, watercolour-like quality before the iris and vanilla appear."),
           ("Is Ikebana Indigo sweet?", "Only gently. The blue vanilla adds softness and warmth, but the iris and the mineral ink accord keep it elegant rather than sugary."),
           ("How is it different from other Flower by Kenzo scents?", "The classic Flower by Kenzo is a powdery poppy-violet floral, while Ikebana Indigo is a more minimalist floral amber built on ink, iris and vanilla.")],
     note="EAN 3274872480728 = Superdrug mp-00505796 (Ikebana Indigo EDP 75ml). 75ml EDP = Superdrug + Tendance Parfums (40/75ml). TPS 40ml EAN 3274872480711 (sister size). "
          "Notes = Superdrug + The Perfume Shop + Tendance Parfums (ink / iris / vanilla; TPS + Tendance name 'Indigo Ink Accord' + 'Blue Vanilla'; TPS also mentions jasmine – single source, left out). "
          "Floral amber = TPS + Tendance + Sephora FR product name ('Notes Florales Ambrées'); mineral = TPS. 2025 = Superdrug + TPS. Ane Ayo = Superdrug + Tendance (Superdrug adds Florian Gallo). "
          "Bottle details (indigo stem, recycled glass) = Tendance only – left out. Flower by Kenzo comparison general (brand family). Women = supplier + sources.",
     seo_t="Kenzo Flower Ikebana Indigo Eau de Parfum 75ml – Women's Floral Amber",
     seo_d="Shop Kenzo Flower Ikebana Indigo 75ml Eau de Parfum for women. A minimalist floral amber with indigo ink, iris and blue vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Powdery"], fr=["Floral", "Vanilla", "Oriental"], pname="Flower Ikebana Indigo Eau de Parfum")

# ---------------------------------------------------------------- 7 Kenzo Homme EDT 110ml
frag(bc="3274872423336", vendor=KZ, title="Kenzo Homme Eau de Toilette 110ml", gender="Men", size="110", price="54.49", qty=4,
     pyr=[("Top", "Sea Notes"), ("Heart", "Pine"), ("Base", "Sandalwood")],
     family="Woody · Aquatic · Aromatic", best_for="Everyday wear, the office and warm days by the coast – spring and summer especially",
     hook="A timeless woody marine for men – salty sea air, fresh pine and smooth sandalwood.",
     opening="Kenzo Homme Eau de Toilette 110ml is the classic men's fragrance first created in 1991 by perfumer Christian Matthieu, now presented in a new bamboo-inspired bottle and faithful to the original. "
             "It opens with the salty freshness of sea spray, like a walk along the coast. "
             "Aromatic pine follows at the heart, with hints of nutmeg and cedar adding a little spice and structure. "
             "It dries down to warm, creamy sandalwood that gives the freshness a grounded, woody finish. "
             "As an eau de toilette, it is clean, invigorating and easy to wear every day.",
     love=[("A true original", "one of the early aquatic men's fragrances, still loved for its clean, salty freshness."),
           ("Fresh but grounded", "marine notes and pine are balanced by smooth sandalwood, so it never feels thin."),
           ("Bamboo-inspired bottle", "deep green glass shaped like bamboo with a bevelled, katana-inspired cap, using recycled glass and less plastic."),
           ("Extra-large 110ml", "the biggest size, for wearing it as an everyday signature.")],
     faqs=[("Is this the original Kenzo Homme?", "Yes. This is Kenzo Homme Eau de Toilette, the woody marine scent from 1991, in its updated green bamboo-shaped bottle."),
           ("Why is the bottle 110ml instead of 100ml?", "The redesigned bottle uses lighter glass, which allowed Kenzo to add an extra 10ml of fragrance."),
           ("How is it different from Kenzo Homme Intense or Marine?", "The Eau de Toilette is the classic fresh woody marine. The Intense is a warmer, spicier version, while Marine is a sunnier, softer take with ylang-ylang and musk.")],
     note="EAN 3274872423336 = Tendance Parfums (110ml image file; 40ml 3274872423312, 60ml 3274872423329). 110ml EDT = Tendance + Notino UK + Printemps UK. "
          "Notes: tiers disagree – Notino: sea notes / pine / sandalwood (text adds nutmeg, cedar, labdanum); Tendance: nutmeg / pine, cedar / sandalwood; Printemps: sea spray, pine, sandalwood (no tiers). "
          "Pyramid = majority tiers (sea notes top = Notino + Printemps accords; pine heart = Notino + Tendance; sandalwood base = all). Nutmeg + cedar (Notino + Tendance) in prose only. "
          "1991 + Christian Matthieu = Notino + Tendance + Printemps. Woody marine/aquatic = Tendance + Printemps + Notino. Bamboo bottle, katana cap, recycled glass, 34% less plastic = Notino + Tendance + Printemps; +10ml from lighter glass = Tendance + Printemps. "
          "ScentVerdict shows a different (Quentin Bisch) pyramid – not used (likely 2022 EDP). Intense/Marine comparison general (existing store products). Men = supplier + sources.",
     seo_t="Kenzo Homme Eau de Toilette 110ml – Men's Woody Aquatic",
     seo_d="Shop Kenzo Homme 110ml Eau de Toilette for men. The classic woody marine fragrance with sea notes, pine and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Aquatic", "Aromatic"], fr=["Aquatic", "Woody", "Sandalwood", "Fresh"], pname="Kenzo Homme Eau de Toilette", volume="110ml / 3.7 fl oz", **EDT)

# ---------------------------------------------------------------- 8 Kenzo Homme Marine EDT 60ml
frag(bc="3274872438071", vendor=KZ, title="Kenzo Homme Marine Eau de Toilette 60ml", gender="Men", size="60", price="41.49", qty=4,
     pyr=[("Top", "Marine Accord"), ("Heart", "Ylang-Ylang"), ("Base", "Sandalwood, Musk")],
     family="Woody · Aquatic", best_for="Sunny days, holidays and casual daytime wear – spring and summer especially",
     hook="A sunny, salty take on Kenzo Homme – a fresh marine accord, bright ylang-ylang and creamy sandalwood with soft musk.",
     opening="Kenzo Homme Marine Eau de Toilette 60ml is a fresh woody aquatic fragrance for men, created by perfumer Quentin Bisch as the sunniest member of the Kenzo Homme family. "
             "It opens on a salty marine accord that brings to mind sea spray and warm coastal air. "
             "The heart is lit by bright, solar ylang-ylang, an unexpected floral touch that gives the freshness a sunny glow. "
             "It dries down to creamy sandalwood and musk for a smooth, skin-like finish. "
             "As an eau de toilette, it is light and easy to wear on warm days.",
     love=[("Sea air with sunshine", "a salty marine freshness warmed by luminous ylang-ylang."),
           ("Soft, creamy finish", "sandalwood and musk keep it smooth and comfortable on the skin."),
           ("Water-green bottle", "translucent bamboo-inspired glass with a bevelled, katana-style cap, made with recycled glass."),
           ("Holiday-ready 60ml", "a handy size for weekends away and summer travel.")],
     faqs=[("How is Kenzo Homme Marine different from the original Kenzo Homme?", "Both are woody aquatics, but Marine is sunnier and softer, with ylang-ylang and musk, while the original Eau de Toilette is fresher and more piney."),
           ("Is ylang-ylang too floral for a men's fragrance?", "No. Here it adds a bright, sunny warmth to the marine accord rather than a perfumey floral note, and the sandalwood and musk keep it masculine."),
           ("When should I wear it?", "It is at its best in spring and summer, in the daytime and on holiday, when its salty, sunny freshness really shines.")],
     note="Title word order aligned with existing store product 'Kenzo Homme Marine Eau de Toilette 110ml' (supplier: 'Eau de Toilette Marine'). Not a duplicate (different size). "
          "EAN 3274872438071 = Superdrug mp-00516797 (Homme EDT Marine 60ml) + Tendance Parfums (60ml image file; 110ml 3274872438088). "
          "Notes = Superdrug (sea notes / ylang-ylang / sandalwood, musk) + Tendance (ylang / sandalwood, musk) + Printemps + NST (marine accord, ylang, sandalwood, musk). Woody aquatic = Superdrug + Tendance. "
          "Quentin Bisch = Superdrug + Tendance + Printemps + NST. 2023 = Superdrug + NST (not used in copy). Sunniest/salty = Printemps + NST. Water-green bamboo bottle, katana cap, recycled glass = Tendance + Printemps. Men = supplier + sources.",
     seo_t="Kenzo Homme Marine Eau de Toilette 60ml – Men's Woody Aquatic",
     seo_d="Shop Kenzo Homme Marine 60ml Eau de Toilette for men. A sunny woody aquatic with a marine accord, ylang-ylang and sandalwood. Free UK delivery over £40.",
     of=["Aquatic", "Woody"], fr=["Aquatic", "Sandalwood", "Fresh", "Woody"], pname="Kenzo Homme Marine Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c08")
