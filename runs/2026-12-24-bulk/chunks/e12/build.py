import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MAKER = (" Maker: sources name only the brand 'Orchid' (Welzo: manufacturer 'Orchid'); 6291105 EAN prefix is UAE – not confirmed as Gulf Orchid, "
         "vendor kept as 'Orchid' per run instruction.")
TC_GENDER = (" Gender: supplier {g} kept; Rackhams sells every True Color shade as unisex, Cosmetify breadcrumbs put Chartreuse/Galactica/Galazio/Woodbine/Xanadu "
             "under men's and Crayola under women's.")
TC_NR = ("NEEDS REVIEW: only Rackhams gives a named pyramid ({p}); Cosmetify lists note families only ({c}); Welzo True Color page (GTIN 6291105873741, Galactica, "
         "7 shades) is generic. Notes not confirmed by 2 sources, so the listing uses family-level wording only. ")


def frag(**k):
    k["note"] = k["note"] + MAKER + AW
    FS(bc=k.pop("bc"), vendor=V, size="100", qty=5, **k)

# ---------------------------------------------------------------- 1 Sostice (Unisex) – general
frag(bc="6291105874366", title="Orchid Sostice Eau de Parfum 100ml", gender="Unisex", price="25.49", pyr=[],
     family="Floral · Woody", best_for="Daytime and warm evenings – spring and summer especially",
     hook="A light, sun-warmed floral-woody scent – airy and optimistic, with a soft woody finish.",
     opening="Orchid Sostice Eau de Parfum 100ml is a unisex fragrance from Orchid (also sold by some retailers as Orchid Solstice), inspired by long, bright days and changing skies. "
             "It starts light and airy, with a sunny, uplifting feel. "
             "As it settles, a soft floral character comes through, gentle rather than heady. "
             "The dry-down turns smooth and woody, keeping the scent close and comfortable on the skin. "
             "As an eau de parfum, it gives good presence for a light, seasonal style.",
     love=[("Sunshine in a bottle", "a bright, easy mood that suits spring mornings and long summer evenings."),
           ("Made to share", "a unisex floral-woody style that works on anyone who prefers soft over loud."),
           ("Light yet lasting", "airy on first spray, with a woody base that keeps it going."),
           ("Simple gift", "a 100ml bottle at an easy price for a friend who loves fresh, seasonal scents.")],
     faqs=[("Is Sostice the same as Orchid Solstice?", "Yes. Some retailers spell the name Solstice; it is the same Orchid 100ml eau de parfum."),
           ("Is it a strong fragrance?", "No. It is described as light and airy, with a soft woody finish, so it suits daytime and warm weather."),
           ("How should I apply it for the best wear?", "Spray onto clean, moisturised skin at the pulse points – wrists, neck and inner elbows – and let it dry without rubbing.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources. TJ Hughes gives mandarin, lemon blossom, pink pepper / jasmine sambac, ylang-ylang, solar accord / white musk, driftwood, benzoin; "
          "Welzo (GTIN 6291105874366 = EAN match) gives orchid top, cedar/sandalwood-inspired base – no overlap, so general wording used. "
          "Floral woody = Welzo + TJ Hughes notes (florals + driftwood). Light, airy, seasonal/summer = TJ Hughes; day-to-night = Welzo. Application tip = TJ Hughes. "
          "Name: supplier/TJ Hughes/Welzo title 'Sostice', Welzo text 'Solstice' – mentioned in description. Gender: supplier Unisex kept; Welzo calls it a women's perfume, TJ Hughes no gender.",
     seo_t="Orchid Sostice Eau de Parfum 100ml – Unisex Floral Woody",
     seo_d="Shop Orchid Sostice 100ml Eau de Parfum, a unisex fragrance. A light, sunny floral-woody scent for spring and summer days. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Sostice Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 2 Sunset Time (Unisex) – general
frag(bc="6291105873819", title="Orchid Sunset Time The Collection Eau de Parfum 100ml", gender="Unisex", price="25.49", pyr=[],
     family="Fruity · Floral · Woody · Musky", best_for="Relaxed evenings, casual dinners and weekends – all year round",
     hook="A warm, golden-hour fruity floral – juicy and soft at first, settling into musky woods.",
     opening="Orchid Sunset Time The Collection Eau de Parfum 100ml is a unisex fragrance from Orchid that sets out to capture the calm warmth of early evening. "
             "It opens sweet and juicy, with a fruity brightness that feels relaxed rather than sugary. "
             "A soft floral heart follows, rounding the fruit out with a gentle, sunny warmth. "
             "It dries down to a smooth, musky and woody base that lingers on the skin – the 'sunset' part of the name, where the scent turns quieter and cosier. "
             "As an eau de parfum, it carries comfortably from late afternoon into the evening.",
     love=[("Golden-hour mood", "fruity and warm, made for unwinding after the day is done."),
           ("Smooth, cosy finish", "musky woods give it a soft trail that stays close to the skin."),
           ("Works for anyone", "an easy-going unisex style that is sweet without being heavy."),
           ("Sleek modern bottle", "a smart 100ml flacon that looks good on a dressing table or as a gift.")],
     faqs=[("What kind of scent is Sunset Time?", "A fruity floral: juicy fruit at first, soft flowers in the middle and a warm, musky woody finish."),
           ("Is it better for day or evening?", "It works for both, but its warm, relaxed dry-down makes it especially nice for evenings, dinners and weekends."),
           ("Should I rub it into my wrists?", "No – spray it onto warm pulse points such as wrists and inner elbows and let it settle; rubbing can flatten the opening.")],
     note="NEEDS REVIEW: notes not confirmed by 2 sources. TJ Hughes gives peach, mandarin, red berries / peony, orange blossom, freesia / musk, vanilla, blonde woods; "
          "Welzo (GTIN 6291105873819 = EAN match) names no notes (floral opening, warm woody base); Cosmetify lists families only (fruity, floral, woody, musk). "
          "Fruity floral with musky woody base = TJ Hughes + Cosmetify (+ Welzo woody). Evening/relaxed = TJ Hughes + Welzo + Cosmetify. Sleek modern bottle + no-rub tip = TJ Hughes. "
          "Gender: supplier Unisex kept; Welzo calls it a women's perfume, Cosmetify breadcrumb men's, TJ Hughes none.",
     seo_t="Orchid Sunset Time The Collection Eau de Parfum 100ml – Unisex Fruity",
     seo_d="Shop Orchid Sunset Time The Collection 100ml Eau de Parfum, unisex. A warm fruity floral with a soft musky, woody finish. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody", "Musky"], fr=["Fruity", "Floral", "Woody"], pname="Sunset Time The Collection Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 3 Treasure (Men) – pyramid
frag(bc="6291105874984", title="Orchid Treasure Eau de Parfum 100ml", gender="Men", price="26.99",
     pyr=[("Top", "Bergamot, Green Apple, Nutmeg"), ("Heart", "Lavender, Marine Accord, Geranium"), ("Base", "Amberwood, Patchouli, Suede")],
     family="Aromatic · Woody · Fresh", best_for="Everyday wear, the office and evenings out – all year round",
     hook="A confident, quietly luxurious men's scent – crisp bergamot and green apple, a lavender heart and a soft suede finish.",
     opening="Orchid Treasure Eau de Parfum 100ml is a men's fragrance (sold as Treasure Pour Homme) made for understated, grown-up style. "
             "It opens clean and bright, with zesty bergamot and crunchy green apple warmed by a pinch of nutmeg. "
             "The heart turns aromatic and breezy, as lavender and geranium meet a cool marine accord. "
             "It settles into a richer, textured dry-down of amberwood, patchouli and suede – the 'treasure' of the scent, where the freshness gives way to something smoother and more refined. "
             "As an eau de parfum, it is made for steady wear through the day.",
     love=[("Fresh to refined", "a lively, clean start that deepens into a smooth, suede-soft finish."),
           ("Office to evening", "polished enough for work and warm enough for dinner plans."),
           ("Quiet confidence", "noticeable without shouting – a scent for timeless rather than flashy style."),
           ("Gift for him", "a generous 100ml bottle that suits most men who like fresh, aromatic fragrances.")],
     faqs=[("Is Orchid Treasure the same as Treasure Pour Homme?", "Yes. Retailers list it as Orchid Treasure Pour Homme Eau de Parfum 100ml; it is the same men's fragrance."),
           ("Is it a fresh or a warm fragrance?", "Both: it starts fresh and fruity-aromatic, then settles into a warmer, woody base with patchouli and suede."),
           ("Where should I spray it?", "On clean, dry skin at the pulse points – wrists, neck and chest – for the best projection through the day.")],
     note="EAN 6291105874984 = Welzo (Orchid Treasure Pour Homme EDP 100ml, GTIN shown). EDP 100ml men = TJ Hughes + Rackhams + Welzo. "
          "Notes = TJ Hughes + Rackhams (identical pyramid; possibly shared supplier copy); Welzo names no notes ('woody and spicy'). "
          "Family: aromatic from lavender/geranium (TJH + Rackhams), woody = Welzo + base notes, fresh = TJH ('fresh vibrance') + Rackhams ('clean and bright'). "
          "Daily/occasion wear = TJH + Rackhams + Welzo; pulse-point tip = TJ Hughes. Retail name 'Pour Homme' mentioned in description only. Men = supplier + sources.",
     seo_t="Orchid Treasure Eau de Parfum 100ml – Men's Aromatic Woody",
     seo_d="Shop Orchid Treasure 100ml Eau de Parfum for men. A fresh aromatic woody scent with bergamot, green apple, lavender and suede. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Fresh"], fr=["Fresh", "Lavender", "Woody"], pname="Treasure Eau de Parfum")

# ---------------------------------------------------------------- 4 True Color Chartreuse (Women) – general
frag(bc="6291105873710", title="Orchid True Color Chartreuse Eau de Parfum 100ml", gender="Women", price="25.49", pyr=[],
     family="Citrus · Floral · Fresh", best_for="Daytime wear and warm weather – spring and summer especially",
     hook="A vivid, zesty citrus floral – as bright and energising as the yellow-green shade it is named after.",
     opening="Orchid True Color Chartreuse Eau de Parfum 100ml is a women's fragrance from Orchid's True Color range, where each scent is named after a colour. "
             "Chartreuse opens with a tart, juicy citrus burst that feels instantly uplifting. "
             "It then softens into a luminous floral heart, keeping the freshness clean and light. "
             "The finish is smooth and polished, with a slightly earthy edge that stops it from feeling sharp. "
             "As an eau de parfum, it gives a fresh scent more staying power than a light splash.",
     love=[("Instant lift", "a sparkling citrus start that wakes up the senses on busy mornings."),
           ("Fresh, never heavy", "a clean citrus floral that suits hot days and the office alike."),
           ("A colourful range", "part of the True Color line, so it is fun to collect or gift alongside other shades."),
           ("Everyday value", "a full 100ml bottle for anyone who loves a bright daytime scent.")],
     faqs=[("What does Chartreuse smell like?", "Bright, zesty citrus at first, then soft, luminous florals, finishing clean with a gently earthy, polished feel."),
           ("Why is it called Chartreuse?", "Each fragrance in Orchid's True Color range is named after a colour; Chartreuse is the vivid yellow-green shade, matching the scent's fresh, zesty energy."),
           ("Can it be shared?", "It is listed here as a women's fragrance, but its fresh citrus style is easy to wear and the True Color range is often sold as unisex.")],
     note=TC_NR.format(p="lime, grapefruit, green apple / neroli, magnolia, green tea / cedarwood, white musk, vetiver", c="citrus, floral, fresh")
          + "Citrus floral fresh = Rackhams (spec: neroli, lime, floral) + Cosmetify. Daytime/warm weather = Rackhams; everyday = Cosmetify. No source shows EAN 6291105873710."
          + TC_GENDER.format(g="Women"),
     seo_t="Orchid True Color Chartreuse Eau de Parfum 100ml – Women's Citrus",
     seo_d="Shop Orchid True Color Chartreuse 100ml Eau de Parfum for women. A vivid, zesty citrus floral that feels fresh and uplifting. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Fresh"], fr=["Citrus", "Floral", "Fresh"], pname="True Color Chartreuse Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 5 True Color Crayola (Women) – partial pyramid
frag(bc="6291105873727", title="Orchid True Color Crayola Eau de Parfum 100ml", gender="Women", price="25.49",
     pyr=[("Heart", "Freesia"), ("Base", "Musk, Soft Woods")],
     family="Floral · Fresh · Fruity", best_for="Easy daytime wear, weekends and warm days – spring and summer especially",
     hook="A playful, cheerful floral – bright and lively up top, with fresh freesia and a soft musky finish.",
     opening="Orchid True Color Crayola Eau de Parfum 100ml is a women's fragrance from Orchid's colour-themed True Color range, made to feel bright, easy-going and upbeat. "
             "It opens lively and sparkling, giving an instant feel-good lift. "
             "The heart is clean and youthful, with fresh freesia at its centre. "
             "It settles into a soft, comforting base of musk and gentle woods, so the playfulness ends on a warm, skin-close note. "
             "As an eau de parfum, it lasts well while staying light enough for everyday wear.",
     love=[("Feel-good scent", "bright and cheerful, the fragrance equivalent of a colourful outfit."),
           ("Soft, cosy dry-down", "musk and soft woods leave a gentle, comforting trail."),
           ("Light enough for every day", "never overpowering, so it is easy to wear from morning to evening."),
           ("Fun to gift", "a colourful True Color shade that makes a cheerful little present.")],
     faqs=[("What does Crayola smell like?", "Fresh and bright at first, then a clean floral heart of freesia, finishing on soft musk and light woods."),
           ("Is it sweet?", "It leans fresh and floral rather than sugary, with a softly warm, musky finish."),
           ("Is it a good choice for someone new to perfume?", "Its light, cheerful and non-overpowering style makes it an easy, approachable choice for anyone new to fragrance.")],
     note="NEEDS REVIEW: only partly confirmed pyramid. Rackhams: red berries, mandarin, pear / peony, freesia, violet / vanilla, musk, sandalwood; "
          "Splash (Bahrain): bergamot, lemon, green notes / jasmine, freesia, light floral / musk, soft woods, amber. Top tiers disagree, so only agreed notes shown: heart freesia, base musk + woods (sandalwood vs soft woods). "
          "Cosmetify lists floral, fresh, sweet only. Floral fresh = Rackhams + Splash + Cosmetify; fruity = Rackhams spec. Light/everyday/not overpowering = Rackhams + Splash + Cosmetify. No source shows EAN 6291105873727."
          + TC_GENDER.format(g="Women") + " Splash also lists it as unisex.",
     seo_t="Orchid True Color Crayola Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid True Color Crayola 100ml Eau de Parfum for women. A bright, playful floral with fresh freesia and soft musk. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Fruity", "Musky"], fr=["Floral", "Fresh", "Fruity"], pname="True Color Crayola Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 True Color Galactica (Men) – general
frag(bc="6291105873741", title="Orchid True Color Galactica Eau de Parfum 100ml", gender="Men", price="25.49", pyr=[],
     family="Floral · Woody · Fresh", best_for="Day-to-evening wear and nights out – all year round",
     hook="A smooth, cosmic-themed blend for men – bright and tangy to start, with a warm, velvety woody close.",
     opening="Orchid True Color Galactica Eau de Parfum 100ml is a men's fragrance from Orchid's True Color range, each scent named after a colour or mood. "
             "Galactica opens bright and slightly tangy, with a lively, fresh energy. "
             "Its heart brings a floral smoothness that softens the opening and gives it polish. "
             "It finishes warm and velvety with soft woods – a deeper, night-sky dry-down that suits the name. "
             "As an eau de parfum, it moves easily from daytime into the evening.",
     love=[("Bright then velvety", "a fresh, tangy start that settles into a warm, smooth finish."),
           ("Day into night", "versatile enough for work and relaxed enough for evenings out."),
           ("Something different", "a floral-woody style for men who want a softer alternative to sharp, sporty scents."),
           ("Easy gift", "a 100ml True Color bottle that is simple to give.")],
     faqs=[("What kind of fragrance is Galactica?", "A smooth floral-woody blend with a bright, tangy opening and a warm, velvety finish."),
           ("Is a floral note unusual in a men's scent?", "Not at all – here the florals are soft and balanced by warm woods, so the overall feel is smooth rather than flowery."),
           ("When is it best worn?", "It works from day into evening; the warm, velvety dry-down makes it especially good for nights out.")],
     note=TC_NR.format(p="bergamot, black currant / orchid, jasmine, peony / amber, sandalwood, musk", c="floral, woody, fresh, oriental")
          + "Welzo True Color (GTIN 6291105873741 = EAN match, variant Galactica) gives only fresh floral / orchid / amber, musk. Floral woody fresh = Rackhams description (florals + soft woods, bright tangy) + Cosmetify; "
          "Welzo agrees on floral + amber/musk. Day or evening = Rackhams + Cosmetify."
          + TC_GENDER.format(g="Men"),
     seo_t="Orchid True Color Galactica Eau de Parfum 100ml – Men's Floral Woody",
     seo_d="Shop Orchid True Color Galactica 100ml Eau de Parfum for men. A bright, tangy floral-woody scent with a warm, velvety finish. Free UK delivery over £40.",
     of=["Floral", "Woody", "Fresh"], fr=["Floral", "Woody", "Fresh"], pname="True Color Galactica Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 7 True Color Galazia (Men) – general
frag(bc="6291105873758", title="Orchid True Color Galazia Eau de Parfum 100ml", gender="Men", price="25.49", pyr=[],
     family="Fresh · Floral · Woody", best_for="Everyday wear and warm weather – spring and summer especially",
     hook="A cool, clear and refreshing scent for men – crisp and airy, with a light woody-musky base.",
     opening="Orchid True Color Galazia Eau de Parfum 100ml is a men's fragrance from Orchid's True Color range (also listed by retailers as Galazio, from the Greek for light blue). "
             "It opens crisp and refreshing, with a clean, almost watery brightness. "
             "The heart stays airy, with soft florals that keep it light rather than sweet. "
             "It dries down to a gentle base of musks and soft woods for a calm, clear finish. "
             "As an eau de parfum, it gives a fresh style more staying power for everyday wear.",
     love=[("Cool and clear", "a crisp, refreshing scent that feels like a breath of fresh air."),
           ("Made for warm days", "light and expressive without weighing you down in the heat."),
           ("Calm, clean finish", "soft musks and woods keep the dry-down relaxed and easy."),
           ("Everyday go-to", "a 100ml bottle for anyone who wants a simple, fresh signature.")],
     faqs=[("Is Galazia the same as Galazio?", "Yes. Some retailers spell it Galazio; it is the same Orchid True Color 100ml eau de parfum."),
           ("What does it smell like?", "Fresh and crisp at first, then airy and lightly floral, settling on soft musks and woods."),
           ("Is it a good summer fragrance?", "Yes. Its clean, refreshing character is ideal for warmer weather and everyday wear.")],
     note=TC_NR.format(p="lemon, green apple, aquatic notes / bluebell, lotus, jasmine / white musk, amber, cedarwood", c="floral, woody, fresh")
          + "Fresh floral = Rackhams (fresh, floral, musky; spec lemon, floral, jasmine) + Cosmetify; woody = Cosmetify + Rackhams cedarwood base. Warm weather/everyday = Rackhams; everyday = Cosmetify. "
          "Name: supplier 'Galazia', Rackhams/Cosmetify/Welzo 'Galazio' – supplier spelling kept in title per run instruction, Galazio mentioned in description. 'Galazio' = Greek for light blue (general language fact). "
          "No source shows EAN 6291105873758." + TC_GENDER.format(g="Men"),
     seo_t="Orchid True Color Galazia Eau de Parfum 100ml – Men's Fresh Floral",
     seo_d="Shop Orchid True Color Galazia (Galazio) 100ml Eau de Parfum for men. A crisp, fresh scent with soft florals, musk and woods. Free UK delivery over £40.",
     of=["Fresh", "Floral", "Woody"], fr=["Fresh", "Floral", "Woody"], pname="True Color Galazia Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 True Color Wisteria (Women) – general
frag(bc="6291105873765", title="Orchid True Color Wisteria Eau de Parfum 100ml", gender="Women", price="25.49", pyr=[],
     family="Floral · Fresh", best_for="Daytime wear – spring and summer especially",
     hook="A soft, romantic floral inspired by wisteria in full bloom – airy, clean and gently pretty.",
     opening="Orchid True Color Wisteria Eau de Parfum 100ml is a women's fragrance from Orchid's True Color range, built around the delicate charm of wisteria. "
             "It opens light and fresh, with a clean, springlike brightness. "
             "The heart is where the name comes through: a soft, cascading floral impression that feels romantic without becoming heavy. "
             "It finishes clean and airy, letting the flowers linger softly on the skin. "
             "As an eau de parfum, it keeps a delicate scent present for longer.",
     love=[("Romantic but light", "a pretty floral that never feels heavy or old-fashioned."),
           ("Spring in a bottle", "made for blossom season and sunny summer days."),
           ("Clean, airy finish", "a soft trail that suits the office as well as weekends."),
           ("Lovely to gift", "a gentle floral that most flower lovers will enjoy.")],
     faqs=[("What does Wisteria smell like?", "Soft and floral, with a fresh, springlike opening and a clean, airy finish – inspired by wisteria in bloom."),
           ("Is it a heavy floral?", "No. It is light and romantic, made for daytime and warmer seasons."),
           ("Is it suitable for the office?", "Yes. Its soft, clean character is gentle enough for work and close company.")],
     note=TC_NR.format(p="pear blossom, lemon zest, violet leaf / wisteria, lilac, muguet / white musk, blonde woods, amber", c="floral, fresh")
          + "Floral fresh = Rackhams (floral profile; spec floral, lemon, musk; clean airy finish) + Cosmetify. Daytime/spring-summer = Rackhams; everyday = Cosmetify. No source shows EAN 6291105873765."
          + TC_GENDER.format(g="Women"),
     seo_t="Orchid True Color Wisteria Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid True Color Wisteria 100ml Eau de Parfum for women. A soft, romantic floral with a clean, airy finish for spring. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="True Color Wisteria Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 9 True Color Woodbine (Men) – general
frag(bc="6291105873772", title="Orchid True Color Woodbine Eau de Parfum 100ml", gender="Men", price="25.49", pyr=[],
     family="Floral · Woody · Fresh", best_for="Day-to-evening wear – spring and summer especially, but easy all year",
     hook="A green garden-in-bloom scent for men – fresh and leafy, softened by florals and grounded in smooth woods.",
     opening="Orchid True Color Woodbine Eau de Parfum 100ml is a men's fragrance from Orchid's True Color range, named after the climbing honeysuckle often found in hedgerows. "
             "It opens fresh and green, like stepping into a garden after rain. "
             "The heart adds a soft floral touch that brings warmth without sweetness. "
             "It settles into a composed, modern base of soft woods, which gives the scent its grounded, grown-up finish. "
             "As an eau de parfum, it carries smoothly from daytime into the evening.",
     love=[("Green and grounded", "fresh greenery meets smooth woods for a balanced, natural feel."),
           ("Modern and composed", "a calm, confident scent rather than a loud one."),
           ("Day to evening", "fresh enough for daytime, smooth enough for dinner."),
           ("Gift with a story", "named after the hedgerow honeysuckle – a nice touch for a nature lover.")],
     faqs=[("What does Woodbine smell like?", "Fresh and green at first, softly floral in the heart, with a smooth, woody finish."),
           ("What is woodbine?", "Woodbine is a traditional name for wild honeysuckle, a climbing plant – the scent takes its garden-in-bloom mood from it."),
           ("Is it a floral fragrance for men?", "It has a floral heart, but fresh green notes and soft woods keep it balanced and masculine-leaning.")],
     note=TC_NR.format(p="bergamot, mint, green notes / orchid, honeysuckle, jasmine / sandalwood, cedar, musk", c="floral, woody, fresh")
          + "Floral woody fresh = Rackhams (spec jasmine, woody, floral; fresh greenery + soft woods) + Cosmetify. Day to evening = Rackhams; everyday + occasions = Cosmetify. "
          "Woodbine = common name for honeysuckle (general dictionary fact). No source shows EAN 6291105873772." + TC_GENDER.format(g="Men"),
     seo_t="Orchid True Color Woodbine Eau de Parfum 100ml – Men's Woody Floral",
     seo_d="Shop Orchid True Color Woodbine 100ml Eau de Parfum for men. A fresh, green garden scent with soft florals and smooth woods. Free UK delivery over £40.",
     of=["Floral", "Woody", "Fresh"], fr=["Floral", "Woody", "Fresh"], pname="True Color Woodbine Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 10 True Color Xanadu (Men) – general
frag(bc="6291105873789", title="Orchid True Color Xanadu Eau de Parfum 100ml", gender="Men", price="25.49", pyr=[],
     family="Floral · Woody · Fresh", best_for="Everyday wear and special occasions – all year round",
     hook="A warm yet refreshing men's scent – a smooth balance of freshness, soft florals and woods.",
     opening="Orchid True Color Xanadu Eau de Parfum 100ml is a men's fragrance from Orchid's True Color range, named after the legendary place of splendour. "
             "It begins fresh and clean, giving an easy, refreshing first impression. "
             "As it unfolds, a soft floral character rounds out the scent. "
             "It settles into a warm, woody and comforting finish that develops gradually on the skin. "
             "As an eau de parfum, it is made for lasting wear through the day.",
     love=[("Refreshing and comforting", "a fresh opening and a warm woody close in one bottle."),
           ("Unfolds slowly", "the scent develops gradually, so it stays interesting through the day."),
           ("Sleek bottle", "a smart, modern True Color flacon that looks good on the shelf."),
           ("Versatile signature", "easy for everyday wear yet polished enough for special occasions.")],
     faqs=[("What kind of scent is Xanadu?", "A balanced floral-woody fragrance: fresh at first, softly floral as it develops and warm and woody in the dry-down."),
           ("Where does the name come from?", "Xanadu is the legendary summer capital made famous by Coleridge's poem – a byword for splendour, which the range uses as the scent's name."),
           ("Is it suitable for everyday wear?", "Yes. Its fresh, warm balance makes it easy for daily wear, and it is refined enough for special occasions too.")],
     note="NEEDS REVIEW: no notes pyramid found from any source (no Rackhams page for Xanadu). Cosmetify: floral, woody, fresh, 'warm and elegant, refreshing and comforting', unfolds gradually, sleek bottle, men's; "
          "Welzo True Color page lists Xanadu as a variant only (generic copy). Family/character from Cosmetify only (single source) – general wording. "
          "Xanadu name origin = general knowledge (Coleridge's Kubla Khan). No source shows EAN 6291105873789." + TC_GENDER.format(g="Men"),
     seo_t="Orchid True Color Xanadu Eau de Parfum 100ml – Men's Floral Woody",
     seo_d="Shop Orchid True Color Xanadu 100ml Eau de Parfum for men. A warm yet refreshing floral-woody scent for everyday and occasions. Free UK delivery over £40.",
     of=["Floral", "Woody", "Fresh"], fr=["Floral", "Woody", "Fresh"], pname="True Color Xanadu Eau de Parfum", status="needs-review")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e12")
