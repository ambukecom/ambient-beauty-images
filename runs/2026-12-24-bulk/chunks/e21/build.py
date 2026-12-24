import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e21"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

def frag(**k):
    k["note"] = k["note"] + AW
    FS(vendor=RV, gender="Women", **k)

# ---------------------------------------------------------------- 1 Charlie Black EDT 30ml
frag(bc="5051389020078", title="Revlon Charlie Black Eau de Toilette 30ml", size="30", price="15.99", qty=5,
     pyr=[("Top", "Mandarin, Lychee, Cherry"), ("Heart", "Almond, Caramel"), ("Base", "Amber, Vanilla, Heliotrope, Coumarin, Musk")],
     family="Fruity · Oriental · Sweet", best_for="Evenings out and cosy occasions – autumn and winter especially",
     hook="The bold, after-dark member of the Charlie family – juicy cherry and lychee melting into almond, caramel and warm vanilla.",
     opening="Revlon Charlie Black Eau de Toilette 30ml is a sweet, slightly rebellious fragrance for women, launched in 2009 as the edgier sister of the classic Charlie line. "
             "It opens with a bright, fruity spark of mandarin, lychee and cherry. "
             "The heart turns gourmand-soft with almond and caramel, giving the scent a creamy, dessert-like warmth. "
             "It dries down on amber, vanilla, heliotrope, coumarin and musk, a powdery-sweet base that keeps the trail close and comforting. "
             "As an eau de toilette in a compact 30ml bottle, it is easy to carry and reapply when you head out.",
     love=[("Sweet with attitude", "fruit, almond and caramel give Charlie a darker, more playful twist."),
           ("Handbag-friendly size", "the 30ml bottle slips easily into a bag for evenings out."),
           ("Cosy cold-weather wear", "the amber-vanilla base feels warm and inviting on chilly nights."),
           ("Stocking filler", "an affordable treat for anyone who loves sweet, fruity scents.")],
     faqs=[("How is Charlie Black different from the original Charlie?", "The original Charlie (now Charlie Blue) is a fresh floral, while Charlie Black is a sweeter, warmer fruity-amber scent built around cherry, almond, caramel and vanilla."),
           ("Is Charlie Black very sweet?", "It is on the sweet side thanks to caramel and vanilla, but the mandarin and lychee opening keeps it lively rather than heavy."),
           ("Is 30ml a good size to try it?", "Yes. It is a small, inexpensive way to see whether this sweeter Charlie suits you before choosing a larger bottle.")],
     note="EAN 5051389020078 = OnBuy UK (Charlie Black 30ml EDT, listing expired). 30ml EDT = OnBuy + Cosmetify UK + desertcart title. "
          "Notes = Cosmetify (mandarin, lychee, cherry / almond, caramel / amber, vanilla, heliotrope, coumarin, musk) + Scentverdict (same pyramid) + OnBuy overview base + Wikipedia (orange, cherry, almond, caramel, amber, vanilla); OnBuy's long description gives a different, generic pyramid – ignored. "
          "2009 = Wikipedia + Scentverdict. Fruity/oriental = Cosmetify; amber vanilla = Wikipedia. Women = supplier + sources.",
     seo_t="Revlon Charlie Black Eau de Toilette 30ml – Women's Fruity Oriental",
     seo_d="Shop Revlon Charlie Black 30ml Eau de Toilette for women. A sweet fruity oriental with cherry, almond, caramel and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Oriental"], fr=["Fruity", "Vanilla"], pname="Charlie Black Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Charlie Blue EDT 100ml
frag(bc="5000386004628", title="Revlon Charlie Blue Eau de Toilette 100ml", size="100", price="14.49", qty=5,
     pyr=[("Top", "Citrus, Peach, Hyacinth"), ("Heart", "Cyclamen, Carnation, Orris Root, Lily of the Valley, Rose"),
          ("Base", "Sandalwood, Musk, Vanilla, Oakmoss, Cedar")],
     family="Floral · Aldehydic · Woody", best_for="Everyday daytime wear, work and weekends – all year round",
     hook="The original 1973 Charlie – a bright, aldehydic floral with sparkling citrus, rose and a mossy sandalwood finish.",
     opening="Revlon Charlie Blue Eau de Toilette 100ml is the original Charlie fragrance for women, launched in 1973 and created by Francis Camail, and famously one of the first perfumes marketed for a woman to buy for herself. "
             "It opens with a fresh sparkle of citrus, softened by peach and green hyacinth. "
             "The heart is a classic floral bouquet of cyclamen, spicy carnation, powdery orris root, lily of the valley and rose. "
             "It settles on sandalwood, musk, vanilla, oakmoss and cedar, giving the flowers a smooth, slightly mossy depth that recalls the great floral-aldehyde classics. "
             "As an eau de toilette, it is light enough for every day.",
     love=[("A true icon", "the confident, free-spirited scent that defined Revlon's Charlie for decades."),
           ("Clean and classic", "a fresh floral that suits the office, errands and weekends alike."),
           ("Generous 100ml", "plenty of fragrance for spritzing freely every day."),
           ("Nostalgic gift", "a lovely present for anyone who wore Charlie the first time round.")],
     faqs=[("Is Charlie Blue the original Charlie?", "Yes. Charlie Blue is the original 1973 Charlie fragrance; later members of the family, such as Charlie Red, White and Gold, followed in the 1990s."),
           ("Does it smell old-fashioned?", "It is a classic floral-aldehyde style, so it has a vintage, powdery elegance, but its bright citrus opening keeps it fresh and wearable today."),
           ("When is it best to wear?", "It is a light, everyday eau de toilette that works well in the daytime and in any season.")],
     note="EAN 5000386004628 = The Perfume Shop UK (Charlie Blue EDT 100ml; also lists 5000386022561) + Carrefour UAE (product code DJ5000386004628). EDT 100ml = TPS + Chemist Warehouse AU + Carrefour. "
          "Notes = TPS + Everfumed (identical pyramid, lemon blossom/citrus) + FragranceX table (citrus, hyacinth, peach / carnation, cyclamen, LotV, rose / cedar, sandalwood, oakmoss; musk + vanilla in its text); Carrefour gives a different list – not used. "
          "1973 = TPS + Wikipedia + FragranceX + Everfumed; Francis Camail = Wikipedia + Everfumed; 'first perfume a woman could buy for herself' = Wikipedia. Floral aldehyde = Wikipedia + FragranceX + Everfumed; floral woody = Carrefour. Women = supplier + sources.",
     seo_t="Revlon Charlie Blue Eau de Toilette 100ml – Women's Floral Aldehyde",
     seo_d="Shop Revlon Charlie Blue 100ml Eau de Toilette for women. The original 1973 Charlie: a classic floral with rose and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Rose", "Sandalwood"], pname="Charlie Blue Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Charlie Blue Eau Fraiche 100ml (needs review – no pyramid)
frag(bc="5000386024596", title="Revlon Charlie Blue Eau Fraiche Eau de Toilette 100ml", size="100", price="13.49", qty=5, pyr=[],
     family="Floral · Fresh", best_for="Casual daytime wear and warm days – spring and summer especially",
     hook="A breezy Eau Fraiche take on the original Charlie – soft jasmine and rose over a smooth, musky sandalwood.",
     opening="Revlon Charlie Blue Eau Fraiche Eau de Toilette 100ml is a light, easy-going version of the classic Charlie Blue for women, presented in the familiar Charlie bottle. "
             "It keeps the floral spirit of the 1973 original but in a fresher, more relaxed style designed for everyday wear. "
             "Soft floral notes such as jasmine and rose lead the way, settling onto a gentle, musky sandalwood finish. "
             "It is the kind of fragrance you can spritz generously in the morning without it ever feeling too much.",
     extra_specs=[("Edition", "Eau Fraiche (fresh version of Charlie Blue)")],
     love=[("Fresh and easy", "a relaxed, light floral made for spritzing any time of day."),
           ("The Charlie signature", "the floral character of the original, in a breezier style."),
           ("Big 100ml bottle", "generous enough for daily wear and top-ups."),
           ("Budget-friendly treat", "an affordable everyday scent or small gift.")],
     faqs=[("How is Charlie Blue Eau Fraiche different from Charlie Blue Eau de Toilette?", "The Eau Fraiche is a lighter, fresher interpretation of Charlie Blue, made for relaxed, everyday spritzing, while the classic eau de toilette has a more powdery, vintage floral depth."),
           ("Is it suitable for daytime and work?", "Yes. Its soft, fresh floral character is subtle enough for the office and daytime wear."),
           ("Can I layer it with other Charlie fragrances?", "Yes. Because it is light and floral, it layers easily – for example over a body lotion or under a warmer Charlie scent in the evening.")],
     status="needs-review",
     note="NEEDS REVIEW: no reliable top/heart/base pyramid found – notes kept general. Sources disagree: FragranceNet (rose, geranium, jasmine, sandalwood, oakmoss, musk), desertcart ZA (geranium, jasmine, rose, musky sandalwood), Tesco UK (hyacinth, jasmine, sandalwood, vanilla, white lily). "
          "Only jasmine, rose, sandalwood, musk (2+ sources) named in copy. EAN 5000386024596 not found on any page. 'Eau Fraiche Eau de Toilette 100ml' = Tesco UK + Notino UK + Rackhams UK (EDT, fresh). Fresh/floral = Rackhams + desertcart + Tesco. Women = supplier + sources.",
     seo_t="Revlon Charlie Blue Eau Fraiche Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Revlon Charlie Blue Eau Fraiche 100ml Eau de Toilette for women. A light, fresh floral with jasmine, rose and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Jasmine", "Fresh"], pname="Charlie Blue Eau Fraiche", **EDT)

# ---------------------------------------------------------------- 4 Charlie Gold EDT 100ml
frag(bc="5000386111838", title="Revlon Charlie Gold Eau de Toilette 100ml", size="100", price="15.49", qty=5,
     pyr=[("Top", "Orange, Apricot, Plum"), ("Heart", "Cinnamon, Violet, Freesia, Jasmine, Rose"), ("Base", "Caramel, Amber, Cedar, Musk")],
     family="Oriental · Floral · Spicy", best_for="Daytime into evening, autumn and the festive season",
     hook="A golden, spiced floral – ripe apricot and plum, a cinnamon-warmed bouquet and a soft caramel-amber glow.",
     opening="Revlon Charlie Gold Eau de Toilette 100ml is a warm oriental floral for women, introduced in 1995 as the richest, most glowing member of the Charlie family. "
             "It opens with juicy orange, apricot and plum. "
             "The heart brings a floral bouquet of violet, freesia, jasmine and rose, warmed by a sprinkle of cinnamon that gives the scent its golden, spiced character. "
             "It dries down on caramel, amber, cedar and musk for a sweet, cosy finish. "
             "As an eau de toilette, it stays approachable enough to wear from morning through to evening.",
     love=[("Warm golden glow", "cinnamon, caramel and amber give a comforting, spiced sweetness."),
           ("Fruity and floral", "apricot and plum keep the opening bright and cheerful."),
           ("Day-to-night wear", "soft enough for daytime, cosy enough for evenings."),
           ("Festive favourite", "a natural Christmas gift for lovers of warm, sweet scents.")],
     faqs=[("What makes Charlie Gold different from other Charlie scents?", "It is the warmest of the family – a spiced oriental floral with cinnamon and caramel, compared with the fresher florals of Charlie Blue and Charlie White."),
           ("Is Charlie Gold suitable for daytime?", "Yes. It is an eau de toilette with a fruity, floral opening, so it suits the daytime, while the spiced base makes it lovely for evenings too."),
           ("Is it the same as Charlie Gold Eau Fraiche?", "No. Charlie Gold Eau Fraiche is a separate, lighter version; this is the original Charlie Gold Eau de Toilette.")],
     note="EAN 5000386111838 not found on any page (OnBuy UK lists Charlie Gold EDT 100ml under 0885864042720). EDT 100ml = OnBuy + FairPrice SG + Notino UK + Perfumania. "
          "Notes = OnBuy (orange, apricot, plum / violet, freesia, peach, jasmine / amber, cinnamon, musk, cedar) + Perfumania (apricot, peach, orange, plum / rose, cinnamon, violet, freesia, jasmine / caramel, cedar, sandalwood, amber, musk, cloves) + FragranceX (orange, apricot, plum / cinnamon, violet, jasmine / amber, vanilla, cedar, musk; table adds freesia, rose). "
          "Peach left out of the pyramid (tier conflict); caramel = Perfumania base + Wikipedia + FairPrice. Parfumo 'Charlie Gold 1996' shows a different pyramid – not used. "
          "1995 = Wikipedia + FragranceX + eCosmetics + OnBuy. Oriental floral = Perfumania + FragranceX + eCosmetics + OnBuy. Women = supplier + sources.",
     seo_t="Revlon Charlie Gold Eau de Toilette 100ml – Women's Oriental Floral",
     seo_d="Shop Revlon Charlie Gold 100ml Eau de Toilette for women. A warm oriental floral with apricot, cinnamon, caramel and amber. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Spicy"], fr=["Spicy", "Fruity", "Floral"], pname="Charlie Gold Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Charlie Gold Eau Fraiche 100ml (needs review – no pyramid)
frag(bc="5000386120359", title="Revlon Charlie Gold Eau Fraiche Eau de Toilette 100ml", size="100", price="14.49", qty=5, pyr=[],
     family="Fruity · Floral · Spicy", best_for="Relaxed daytime wear – spring through autumn",
     hook="A lighter, sunnier Charlie Gold – juicy peach, plum and apricot with soft florals and a gentle hint of cinnamon.",
     opening="Revlon Charlie Gold Eau Fraiche Eau de Toilette 100ml is a fresher, easy-wear version of Charlie Gold for women. "
             "It keeps the fruity, spiced personality of the 1995 original but presents it in a breezier style for everyday wear. "
             "Ripe stone fruits such as peach, apricot and plum mingle with soft flowers like rose, jasmine and freesia, while a touch of cinnamon and woods adds the warmth that makes Gold feel golden. "
             "It is designed to lift your mood during the day without feeling heavy.",
     extra_specs=[("Edition", "Eau Fraiche (fresh version of Charlie Gold)")],
     love=[("Golden but lighter", "the fruity-spiced Charlie Gold feel in an airier style."),
           ("Daytime pick-me-up", "a cheerful, fruity scent made for spritzing during the day."),
           ("Large 100ml bottle", "lots of fragrance for everyday wear."),
           ("Thoughtful little gift", "an easy present for fans of Charlie Gold.")],
     faqs=[("How is Charlie Gold Eau Fraiche different from Charlie Gold Eau de Toilette?", "The Eau Fraiche is a fresher, lighter interpretation for everyday wear, while the original eau de toilette is warmer and sweeter, with a richer caramel-amber base."),
           ("Does it smell spicy?", "Only gently. Cinnamon adds a soft warmth beneath the fruity, floral notes rather than a strong spiciness."),
           ("When is the best time to wear it?", "It is made for daytime – work, errands and weekend outings – and suits mild and warm weather especially well.")],
     status="needs-review",
     note="NEEDS REVIEW: no top/heart/base pyramid found – notes kept general. FragranceNet (plum, peach, apricot, orange / rose, jasmine, freesia, violet / cinnamon, cloves, amber, woods – untiered) + Ferwer (peach, apricot, plum, citrus, LotV, freesia, rose, jasmine, cinnamon, caramel, sandalwood, cedarwood, musk – untiered); only notes in both used. "
          "Parfumo has no notes. EAN 5000386120359 not found on any page. 'Eau de Toilette 100ml' = Notino UK; 100ml = Ferwer + FragranceNet. 1995 (Gold line) = FragranceNet + Wikipedia. Fruity floral = Ferwer; oriental floral = FragranceNet. Women = supplier + sources (Parfumo lists women and men).",
     seo_t="Revlon Charlie Gold Eau Fraiche Eau de Toilette 100ml – Women's",
     seo_d="Shop Revlon Charlie Gold Eau Fraiche 100ml Eau de Toilette for women. A light fruity floral with peach, plum and cinnamon. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Spicy"], pname="Charlie Gold Eau Fraiche", **EDT)

# ---------------------------------------------------------------- 6 Charlie Red EDT 100ml
frag(bc="5000386008466", title="Revlon Charlie Red Eau de Toilette 100ml", size="100", price="14.99", qty=5,
     pyr=[("Top", "Orange Blossom, Gardenia, Plum, Blackcurrant, Violet, Peach"),
          ("Heart", "Carnation, Tuberose, Orchid, Jasmine, Ylang-Ylang, Lily of the Valley, Rose"),
          ("Base", "Honey, Sandalwood, Amber, Musk, Cedar")],
     family="Floral · Oriental · Fruity", best_for="Evenings, dates and dressing up – autumn and winter especially",
     hook="A rich, warm floral bouquet – plum and blackcurrant, lush tuberose and jasmine, and a honeyed amber base.",
     opening="Revlon Charlie Red Eau de Toilette 100ml is a warm oriental floral for women, launched in 1993 as the boldest, most romantic shade of Charlie. "
             "It opens with orange blossom and gardenia, made juicy by plum, blackcurrant, violet and peach. "
             "The heart is a lavish bouquet of carnation, tuberose, orchid, jasmine, ylang-ylang, lily of the valley and rose. "
             "It dries down on honey, sandalwood, amber, musk and cedar, which give the flowers a sweet, woody warmth that lingers softly. "
             "As an eau de toilette, it offers that richness in an easy-to-wear form.",
     love=[("Romantic and rich", "a full, lush bouquet with a honey-sweet warmth beneath."),
           ("Fruity sparkle", "plum and blackcurrant add depth and colour to the opening."),
           ("Made for evenings", "warm enough for dates, dinners and nights out."),
           ("Great-value classic", "a generous 100ml of a much-loved Charlie favourite.")],
     faqs=[("What kind of scent is Charlie Red?", "A warm oriental floral: fruity and floral on top, with a rich bouquet of white flowers and a sweet honey-amber, woody finish."),
           ("Is Charlie Red stronger than Charlie Blue?", "It feels richer and warmer than the fresh, classic Charlie Blue, thanks to its honey, amber and sandalwood base, though both are eau de toilettes."),
           ("Is it the same as Charlie Red Eau Fraiche?", "No. This is the original Charlie Red Eau de Toilette; the Eau Fraiche is a separate, lighter version.")],
     note="EAN 5000386008466 = The Perfume Shop UK (Charlie Red EDT 100ml; number shown next to brand) + OnBuy IE (listed under an 'Eau Fraiche' title but this EAN – TPS treated as authoritative). "
          "Notes = TPS + Notino UK + Parfumo (identical pyramid). 1993 = TPS + Parfumo + Wikipedia. Oriental floral = TPS + Notino; floral-amber = Wikipedia; floral/sweet/fruity accords = Parfumo. Perfumer not confirmed. Women = supplier + sources.",
     seo_t="Revlon Charlie Red Eau de Toilette 100ml – Women's Oriental Floral",
     seo_d="Shop Revlon Charlie Red 100ml Eau de Toilette for women. A warm oriental floral with plum, tuberose, jasmine and honey. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Fruity", "Sandalwood"], pname="Charlie Red Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Charlie Red Eau Fraiche 100ml (needs review – no pyramid)
frag(bc="5000386001047", title="Revlon Charlie Red Eau Fraiche Eau de Toilette 100ml", size="100", price="14.49", qty=5, pyr=[],
     family="Floral · Fresh · Fruity", best_for="Everyday daytime wear – spring and summer especially",
     hook="A brighter, breezier Charlie Red – fresh orange blossom, jasmine and ylang-ylang in an easy everyday spritz.",
     opening="Revlon Charlie Red Eau Fraiche Eau de Toilette 100ml is a lighter, uplifting take on Charlie Red for women, made for easy, everyday wear. "
             "Where the original Charlie Red is rich and warm, the Eau Fraiche feels playful and fresh, with floral notes such as orange blossom, jasmine and ylang-ylang at its heart. "
             "It is designed to be refreshing rather than heavy, staying pleasant through the day without overpowering those around you. "
             "Spritz it after a shower or before heading out for a quick lift.",
     extra_specs=[("Edition", "Eau Fraiche (lighter version of Charlie Red)")],
     love=[("Light and uplifting", "a fresh, feminine spritz with a playful, confident feel."),
           ("Never overpowering", "a gentle scent that suits offices and close company."),
           ("Generous 100ml", "plenty to spray freely every day."),
           ("Easy gift", "a cheerful, affordable present for Charlie Red fans.")],
     faqs=[("How is Charlie Red Eau Fraiche different from Charlie Red Eau de Toilette?", "The Eau Fraiche is a lighter, fresher interpretation for daily wear, while the original Charlie Red is a richer oriental floral with a honeyed amber base."),
           ("Is it suitable for the office?", "Yes. It is designed as an easy-wear fragrance that lasts through the day without overpowering your surroundings."),
           ("When does it work best?", "It is ideal in the daytime and in warmer months, whenever you want something fresh and floral.")],
     status="needs-review",
     note="NEEDS REVIEW: no confirmed top/heart/base pyramid – notes kept general. Tesco UK (orange flower, jasmine, amber, ylang ylang; 'floral oriental') + OnBuy IE (peach, apricot, orange blossom / rose, jasmine, ylang-ylang / sandalwood, vanilla, musk – but its EAN is the Charlie Red EDT barcode, so unreliable); Cosmetify only 'citrus, fruity, floral, musk'. "
          "Only orange blossom, jasmine, ylang-ylang (2 sources) named. EAN 5000386001047 = Superdrug UK (Charlie Red 100ml Eau Fraiche Spray: 'lighter concentration', easy-wear, lasts without overpowering). "
          "Eau Fraiche EDT 100ml = Tesco + Cosmetify + OnBuy + Walmart title. Women = supplier + sources.",
     seo_t="Revlon Charlie Red Eau Fraiche Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Revlon Charlie Red Eau Fraiche 100ml Eau de Toilette for women. A light, fresh floral with orange blossom and jasmine. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Jasmine", "Fresh"], pname="Charlie Red Eau Fraiche", **EDT)

# ---------------------------------------------------------------- 8 Charlie Silver EDT 100ml
frag(bc="5000386147745", title="Revlon Charlie Silver Eau de Toilette 100ml", size="100", price="14.49", qty=1,
     pyr=[("Top", "Apricot"), ("Heart", "Magnolia, Lily of the Valley")],
     family="Fruity · Floral · Fresh", best_for="Daytime, work and sunny weekends – spring and summer especially",
     hook="A sparkling, carefree fruity floral – zesty lime and crisp pear with soft magnolia and lily of the valley.",
     opening="Revlon Charlie Silver Eau de Toilette 100ml is a fresh fruity floral for women, introduced in 1998 as the light, sparkling member of the Charlie family. "
             "It opens with a juicy touch of apricot, brightened by the zesty lime and crisp pear that run through the whole scent. "
             "At its heart, creamy magnolia and delicate lily of the valley give a clean, airy floral feel. "
             "The result is crisp and easy-going rather than sweet or heavy, made for everyday wear. "
             "As an eau de toilette, it is ideal for spritzing through the day.",
     love=[("Crisp and sparkling", "lime and pear keep it fresh and lively."),
           ("Soft florals", "magnolia and lily of the valley add a clean, feminine touch."),
           ("Everyday ease", "light enough for work, errands and warm days."),
           ("Easy to gift", "a fresh, crowd-pleasing scent at a friendly price.")],
     faqs=[("What does Charlie Silver smell like?", "Fresh and fruity-floral: zesty lime and juicy pear with a little apricot, over a soft, clean heart of magnolia and lily of the valley."),
           ("Is Charlie Silver sweet?", "Not very. It is crisp and airy, with fruit that feels fresh rather than sugary."),
           ("Who would enjoy Charlie Silver?", "Anyone who likes light, cheerful daytime scents – it is a good pick if you find Charlie Gold or Charlie Black too sweet.")],
     note="EAN 5000386147745 not found on any page. EDT 100ml = Chemist Warehouse AU + Nahdi SA title + FragranceNet. "
          "Notes: Perfumania (lime, pear, apricot / magnolia, LotV / peach) + FragranceNet (apricot top, magnolia + LotV heart, lime + pear 'finish') + Wikipedia (lime, pear, magnolia, LotV). Tiers agree only for apricot (top) and magnolia/LotV (heart) – lime/pear tier conflict so left out of the pyramid (named in copy only), base not confirmed. "
          "Chemist Warehouse mentions amber + musk (single source, left out). Parfumo 'Charlie Silver' (1982, different notes, entry looks vandalised) not used. 1998 = Wikipedia + Chemist Warehouse. Fruity floral = Wikipedia + Perfumania + FragranceNet. Women = supplier + sources. Supplier stock 8, qty 1.",
     seo_t="Revlon Charlie Silver Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Revlon Charlie Silver 100ml Eau de Toilette for women. A fresh fruity floral with lime, pear, apricot and magnolia. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Fresh"], fr=["Fruity", "Floral", "Citrus"], pname="Charlie Silver Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 9 Charlie White EDT 100ml
frag(bc="5000386101310", title="Revlon Charlie White Eau de Toilette 100ml", size="100", price="15.49", qty=5,
     pyr=[("Top", "Bergamot, Peach"), ("Heart", "Jasmine, Lily of the Valley, Rose, Violet"), ("Base", "Sandalwood, Musk")],
     family="Floral · Fresh · Aquatic", best_for="Daytime and warm weather – spring and summer especially",
     hook="A light, watery floral – juicy watermelon and peach, violet and jasmine, and a soft sandalwood-musk finish.",
     opening="Revlon Charlie White Eau de Toilette 100ml is a fresh, airy floral for women, launched in 1994 and known for its clean, aquatic character. "
             "It opens with bergamot and peach, with a cool, juicy watermelon accord that gives the scent its refreshing, watery feel. "
             "The heart is a gentle bouquet of jasmine, lily of the valley, rose and violet. "
             "It settles on soft sandalwood and musk for a clean, skin-like finish. "
             "As an eau de toilette, it is light and easy to wear all day.",
     love=[("Cool and refreshing", "the watermelon accord makes it feel like a breath of fresh air."),
           ("Soft florals", "violet, jasmine and rose keep it feminine and pretty."),
           ("Summer favourite", "light enough for the warmest days."),
           ("Easy everyday scent", "clean and gentle for work, school runs and weekends.")],
     faqs=[("What makes Charlie White different from the other Charlie fragrances?", "It is the freshest, most watery of the family – a light aquatic floral with watermelon, where Charlie Red and Gold are warmer and sweeter."),
           ("Is Charlie White good for summer?", "Yes. Its clean, juicy and floral character is especially refreshing in warm weather."),
           ("Is it a heavy fragrance?", "No. It is a light eau de toilette with a soft sandalwood-musk base, so it stays gentle and easy to wear.")],
     note="EAN 5000386101310 = Superdrug UK (Charlie White EDT 100ml) + OnBuy UK. EDT 100ml = Superdrug + OnBuy + Chemist Warehouse AU. "
          "Pyramid = notes two or more of OnBuy (orange, bergamot, peach / jasmine, LotV, rose / musk, sandalwood, amber), FragranceX (bergamot, orange blossom / jasmine, LotV, rose, violet, peach, watermelon / sandalwood, vetiver; FAQ adds musk) and Perfumania (watermelon, peach / LotV, violet, jasmine / rose; FAQ sandalwood, musk) put in the same tier. "
          "Watermelon = Wikipedia + Superdrug + Chemist Warehouse + FragranceX + Perfumania but tier conflicts (heart vs top) – named in copy only. 1994 = Superdrug + OnBuy + Chemist Warehouse + Wikipedia + FragranceX. "
          "Aquatic floral = Wikipedia + Chemist Warehouse ('aquatic'); floral green = Superdrug; fresh = Perfumania. Women = supplier + sources.",
     seo_t="Revlon Charlie White Eau de Toilette 100ml – Women's Aquatic Floral",
     seo_d="Shop Revlon Charlie White 100ml Eau de Toilette for women. A fresh aquatic floral with watermelon, peach, violet and jasmine. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Aquatic"], fr=["Floral", "Aquatic", "Fresh"], pname="Charlie White Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Ciara 100% Strength EDC 68ml
frag(bc="0309979057993", title="Revlon Ciara 100% Strength Eau de Cologne 68ml", size="68", price="19.99", qty=3,
     pyr=[("Top", "Bergamot, Lemon, Raspberry"), ("Heart", "Jasmine, Ylang-Ylang, Rosewood"), ("Base", "Musk, Vanilla, Opopanax")],
     family="Oriental · Floral · Woody", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A rich, retro oriental – citrus and raspberry over jasmine and rosewood, sinking into warm vanilla, musk and opopanax.",
     opening="Revlon Ciara 100% Strength Eau de Cologne 68ml is a concentrated cologne spray for women from Revlon's classic Ciara line, which dates back to 1973. "
             "It opens with bergamot and lemon, given a sweet, fruity twist by raspberry. "
             "The heart is a creamy floral-woody blend of jasmine, ylang-ylang and rosewood. "
             "It dries down on musk, vanilla and resinous opopanax, a warm, balsamic base that gives Ciara its famously rich oriental character. "
             "The 100% Strength concentrated formula is designed to give this deep, vintage-style scent a lasting presence on the skin.",
     volume="68ml / 2.3 fl oz",
     love=[("Vintage glamour", "a rich, old-school oriental with a loyal following since the 1970s."),
           ("Concentrated cologne", "the 100% Strength formula delivers a fuller scent than a standard cologne."),
           ("Warm and enveloping", "vanilla, musk and opopanax make it cosy for cooler days and evenings."),
           ("A nostalgic gift", "perfect for someone who has loved Ciara for years.")],
     faqs=[("What does '100% Strength' mean?", "It is Revlon's name for this concentrated cologne version of Ciara, made to give a fuller, richer scent than a lighter cologne – Revlon also sells an 80% Strength version."),
           ("What does Ciara smell like?", "Warm and opulent: bright citrus and raspberry at first, then creamy jasmine and rosewood, finishing in a sweet, resinous vanilla-musk base."),
           ("Is Ciara suitable for daytime?", "It can be, but its rich oriental character shines most in the evening and in autumn and winter – a light application works well for daytime.")],
     note="EAN 0309979057993 = Debenhams IE (Ciara 100 Strength 68ml EDC, SKU M309979057993); Welzo UK shows GTIN 309973520356 for the 68ml. 68ml concentrated cologne = Chemist Warehouse AU + Debenhams + Welzo + eBay titles. "
          "Notes = Chemist Warehouse (bergamot, lemon, raspberry / jasmine, ylang ylang, rosewood / musk, oakmoss, tonka, vanilla, balsam, opopanax) + Debenhams (neroli, bergamot, lemon, raspberry / jasmine, ylang-ylang, rosewood, palmarosa, orris / leather, opoponax, musk, vanilla, incense) – only shared notes used; 'Brazilian' left out. "
          "Oriental + floral woody = Chemist Warehouse; Parfumo Ciara concentrate = leathery/floral/resinous. 1973 line = Debenhams + Welzo. 80% Strength version = Walmart/Europacosmetica titles. Women = supplier + sources.",
     seo_t="Revlon Ciara 100% Strength Eau de Cologne 68ml – Women's Oriental",
     seo_d="Shop Revlon Ciara 100% Strength 68ml Eau de Cologne for women. A rich oriental with raspberry, jasmine, rosewood and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Oriental", "Vanilla", "Jasmine"], pname="Ciara 100% Strength Eau de Cologne",
     conc="Eau De Cologne", concl="Eau de Cologne", abbr="EDC")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
