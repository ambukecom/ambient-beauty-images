import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
HO, HB = "Hollister", "Hugo Boss"

# ---------------------------------------------------------------- 1 Feelin' Good For Him Gift Set
frag(bc="0085715261861", vendor=HO, title="Hollister Feelin' Good For Him Eau de Toilette 50ml Gift Set with Shower Gel", gender="Men", size="50", price="20.99", qty=1,
     pyr=[("Top", "Lemon, Mint"), ("Heart", "Clary Sage"), ("Base", "Cedarwood, Vanilla, Musk")],
     family="Woody · Aromatic · Citrus", best_for="Everyday wear, college and weekends – spring and summer especially",
     hook="A clean, upbeat woody set – zesty lemon and cool mint over clary sage and cedarwood, with a matching shower gel to start the routine.",
     opening="The Hollister Feelin' Good For Him Gift Set pairs a 50ml Eau de Toilette spray for men with a 100ml shower gel in the same fresh, woody scent. "
             "The fragrance opens with a bright squeeze of lemon and a cool lift of mint, instantly crisp and awake. "
             "Earthy, aromatic clary sage gives the heart a grounded, slightly herbal character. "
             "It settles on cedarwood softened by vanilla and musk, leaving a relaxed, clean-skin warmth – the easy, good-mood feeling the name promises. "
             "Using the shower gel first and spraying afterwards helps the scent feel seamless.",
     extra_blocks=[("What's Inside", ul(["Hollister Feelin' Good For Him Eau de Toilette spray, 50ml",
                                         "Hollister Feelin' Good For Him shower gel, 100ml"]))],
     love=[("A ready-made routine", "wash with the shower gel, then spray the eau de toilette for a light, matching layer of scent."),
           ("Uncomplicated freshness", "a clean, feel-good scent that suits school, work, the gym bag and weekends alike."),
           ("Easy first fragrance", "approachable and casual, a natural pick for a teen or young man discovering scent."),
           ("Gift-boxed", "a two-piece set that is ready to give for birthdays, Christmas or a stocking.")],
     faqs=[("What is in the Feelin' Good For Him Gift Set?", "A 50ml Feelin' Good For Him Eau de Toilette spray and a 100ml Feelin' Good For Him shower gel."),
           ("Is it a strong fragrance?", "No – as an eau de toilette it is light and fresh, designed for relaxed daytime wear. A spritz or two on the neck and wrists is plenty, and you can top up later in the day."),
           ("Who would this set suit?", "Anyone who likes clean, citrus-and-woods scents rather than heavy, sweet ones – it works especially well as a gift for teens and young men.")],
     note="EAN 0085715261861 = Eclair Parfumeries (Feelin' Good Him EDT 50ml + Gel 100ml, EAN in URL) + Perfume-click.ie (Gift Set 50ml EDT + 100ml Shower Gel). Contents = Eclair + Perfume-click + Cosmetify. "
          "Notes: lemon top, clary sage heart, cedarwood base = Lookfantastic + Escentual + Cosmetify; mint, vanilla, musk = Escentual + Cosmetify (Escentual also lists apple, geranium, bitter orange – single source, left out). "
          "Woody = Lookfantastic + Escentual; citrus/woody/musk = Cosmetify. 'Italian' origin of lemon left out. Men = supplier + sources.",
     seo_t="Hollister Feelin' Good For Him EDT 50ml Gift Set – Men's Woody",
     seo_d="Shop the Hollister Feelin' Good For Him gift set: 50ml Eau de Toilette and 100ml shower gel. A fresh woody scent with lemon, sage and cedarwood.",
     of=["Woody", "Aromatic", "Citrus"], fr=["Woody", "Citrus", "Fresh"], pname="Feelin' Good For Him Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 100ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 2 Festival Nite For Her EDP 100ml
frag(bc="0085715268112", vendor=HO, title="Hollister Festival Nite For Her Eau de Parfum 100ml", gender="Women", size="100", price="22.99", qty=5,
     pyr=[("Top", "Coconut, Mandarin, Pink Freesia"), ("Heart", "Blackcurrant, Apple Blossom, Orchid"), ("Base", "Vanilla, Amber")],
     family="Fruity · Floral · Amber", best_for="Summer evenings, concerts and nights out – warm weather especially",
     hook="A sweet, sunset-to-midnight fruity amber – creamy coconut and juicy blackcurrant melting into warm vanilla and golden amber.",
     opening="Hollister Festival Nite For Her Eau de Parfum 100ml is a playful fruity amber fragrance for women, inspired by the glow of a summer music festival after dark. "
             "It opens bright and tropical, with creamy coconut, sparkling mandarin and delicate pink freesia. "
             "The heart turns juicy and floral as blackcurrant meets apple blossom and orchid. "
             "As it dries down, vanilla and amber wrap everything in a soft, cosy warmth – the 'Nite' side of the scent, sweeter and richer than a daytime splash. "
             "As an eau de parfum, it has a little more presence for evenings out.",
     love=[("Made for after dark", "a warmer, sweeter scent that feels right for gigs, parties and late summer nights."),
           ("Fun and youthful", "a carefree, holiday-mood fragrance that does not take itself too seriously."),
           ("Generous 100ml", "a big bottle for anyone who loves to spray freely all summer."),
           ("Great-value gift", "an easy present for teens and young women who love sweet, fruity scents.")],
     faqs=[("Is Festival Nite sweet?", "Yes – it is a sweet, fruity amber. Coconut and blackcurrant keep it juicy at first, and the vanilla-amber base makes the dry-down soft and cosy rather than sharp."),
           ("How is Festival Nite different from Festival Vibes?", "Festival Vibes is the lighter fruity-floral daytime scent. Festival Nite is its evening counterpart, with coconut up top and a warmer vanilla and amber base."),
           ("Can I wear it during the day?", "You can – a light spray works for daytime in summer – but its warm, sweet trail really comes into its own in the evening.")],
     note="Notes = Lookfantastic (12611922) + Perfumania (coconut, tangerine/mandarin, pink freesia / orchid, blackcurrant, apple blossom / vanilla, amber); base 'pink clouds' (LF) and 'marshmallow' (Perfumania) not matched – left out. "
          "Fruity amber = LF headline; floral / warm & sweet gourmand = Perfumania. EDP 100ml = LF + Perfumania + Notino FR. No exact EAN match found online (30ml = 085715268136 at Carrefour UAE, same series). "
          "LF INCI checked: no BMHCA/lilial; no Safety Gate alert found (gov.uk/gov.je recall pages checked). Women = supplier + sources.",
     seo_t="Hollister Festival Nite For Her Eau de Parfum 100ml – Women's Fruity",
     seo_d="Shop Hollister Festival Nite For Her 100ml Eau de Parfum for women. A sweet fruity amber scent with coconut, blackcurrant, orchid and vanilla.",
     of=["Fruity", "Floral", "Oriental"], fr=["Fruity", "Floral", "Vanilla"], pname="Festival Nite For Her Eau de Parfum")

# ---------------------------------------------------------------- 3 Festival Vibes For Her EDP 100ml
frag(bc="0085715268013", vendor=HO, title="Hollister Festival Vibes For Her Eau de Parfum 100ml", gender="Women", size="100", price="22.99", qty=5,
     pyr=[("Top", "Quince, Goji Berry"), ("Heart", "Pink Peony, Hibiscus"), ("Base", "Cashmere Wood, Musk")],
     family="Fruity · Floral", best_for="Sunny days, weekends and festivals – spring and summer",
     hook="A bright, carefree fruity floral – tangy quince and goji berry over pink peony and a soft cashmere-wood finish.",
     opening="Hollister Festival Vibes For Her Eau de Parfum 100ml is an energetic fruity floral fragrance for women, made to capture the free-spirited feeling of a summer festival. "
             "It opens with fresh quince and goji berries, juicy and slightly tart. "
             "Pink peony and hibiscus bloom in the heart, keeping it pretty and colourful. "
             "It dries down on cashmere wood and soft musk, which give the fruit a smooth, skin-close finish. "
             "As an eau de parfum, it carries that sunny mood comfortably through the day.",
     love=[("Pure holiday mood", "a playful, upbeat scent that feels like sunshine, open fields and good music."),
           ("Easy daytime wear", "fruity and floral without being heavy, so it suits weekends, days out and casual plans."),
           ("Colourful bottle", "a rounded, bright Hollister bottle that looks fun on any dressing table."),
           ("A cheerful gift", "an easy present for anyone who loves light, fruity fragrances.")],
     faqs=[("What does Festival Vibes For Her smell like?", "Juicy and bright – tart fruit up front, a soft pink-floral heart and a gentle musky-woody finish."),
           ("Is it a light or heavy scent?", "It sits on the lighter, fresher side for an eau de parfum, which makes it ideal for warm days and casual wear."),
           ("Is it the same as Festival Vibes for Him?", "No. This is the women's fruity floral eau de parfum; Festival Vibes for Him is a separate men's eau de toilette.")],
     status="needs-review",
     note="NEEDS REVIEW – ingredient warning: the Lookfantastic page (12611919) INCI list includes Butylphenyl Methylpropional (BMHCA/lilial), prohibited in cosmetics in the UK/EU since 2022. "
          "No Safety Gate / gov.uk recall naming Hollister found (Savers recall 2605-0070 and gov.je recalls checked), but please check the batch/packaging INCI of the supplier stock before activating. "
          "Notes = Lookfantastic + Perfumania (quince, goji berries / pink peony, hibiscus / cashmere wood, musk); Perfumania also lists bergamot, vanilla orchid, osmanthus, tonka – single source, left out. "
          "Fruity floral = LF + Perfumania. EDP 100ml = LF + Perfumania + Galaxus. No exact EAN match found online. Parfumo entry gives an unrelated 2009 note list – ignored. Women = supplier + sources.",
     seo_t="Hollister Festival Vibes For Her Eau de Parfum 100ml – Fruity Floral",
     seo_d="Shop Hollister Festival Vibes For Her 100ml Eau de Parfum for women. A bright fruity floral scent with quince, goji berry, pink peony and musk.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral"], pname="Festival Vibes For Her Eau de Parfum")

# ---------------------------------------------------------------- 4 Wave for Her EDP 100ml
frag(bc="0085715261014", vendor=HO, title="Hollister Wave For Her Eau de Parfum 100ml", gender="Women", size="100", price="23.49", qty=1,
     pyr=[("Top", "Blackberry Sorbet"), ("Heart", "Wild Orchid, Hibiscus, California Poppy"), ("Base", "Sandalwood, Amber")],
     family="Fruity · Floral · Woody", best_for="Daytime, holidays and summer evenings – spring and summer especially",
     hook="A California-sunset fruity floral – icy blackberry sorbet, wild orchid and hibiscus over creamy sandalwood.",
     opening="Hollister Wave For Her Eau de Parfum 100ml is a bright fruity floral fragrance for women, inspired by a Californian sunset by the sea. "
             "It opens with a cool, juicy blackberry sorbet that feels instantly refreshing. "
             "The heart blooms with wild orchid, hibiscus and California poppy for a sunny, colourful floral bouquet. "
             "It settles on creamy sandalwood and a touch of amber, which adds a soft warmth as the scent fades into the evening. "
             "As an eau de parfum, it lingers a little longer than a body mist or eau de toilette.",
     love=[("Beach-day feeling", "a breezy, sun-warmed scent that brings back holidays and long summer evenings."),
           ("Fruity but soft", "the blackberry opening is fun, while the sandalwood base keeps it smooth and wearable."),
           ("Pretty pink bottle", "a round, pale-pink bottle with a metallic cap that looks lovely on display."),
           ("A thoughtful gift", "a crowd-pleasing choice for teens and young women who love fresh, fruity scents.")],
     faqs=[("What does Wave For Her smell like?", "Fresh and fruity at first, with a cool blackberry note, then floral and sunny, drying down to a soft, creamy sandalwood warmth."),
           ("Is Wave For Her the same as Wave 2 For Her?", "No. Wave 2 is a later, separate fragrance in the range. This is the original Wave For Her eau de parfum."),
           ("Is it suitable for everyday wear?", "Yes – it is light and cheerful enough for school, work or weekends, and the warmer base means it also works for summer evenings.")],
     note="EAN 0085715261014 = The Perfume Shop (Wave For Her EDP Spray 100ml, 35600EDPJU). EDP 100ml = TPS + Lookfantastic + Beauty Bay. "
          "Notes: blackberry sorbet / wild orchid / sandalwood = TPS + LF + Beauty Bay; hibiscus, California poppy, amber = LF + Beauty Bay (+ TPS description). Star fruit and quince (LF only) left out. "
          "Fruity floral = TPS + LF; floral oriental = Beauty Bay. Pale-pink round bottle = LF. TPS and LF show it unavailable. No BMHCA in sources checked; no Safety Gate alert found. Women = supplier + sources.",
     seo_t="Hollister Wave For Her Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Hollister Wave For Her 100ml Eau de Parfum for women. A fresh fruity floral scent with blackberry sorbet, wild orchid and creamy sandalwood.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Floral", "Sandalwood"], pname="Wave For Her Eau de Parfum")

# ---------------------------------------------------------------- 5 Wave for Him Gift Set 50ml + 15ml
frag(bc="0085715261779", vendor=HO, title="Hollister Wave For Him Eau de Toilette 50ml + 15ml Gift Set", gender="Men", size="50", price="23.49", qty=5,
     pyr=[("Top", "Grapefruit, Yuzu, Bamboo Leaves"), ("Heart", "Lavender, Neroli, Cypress"), ("Base", "Driftwood, Musk, Tonka Bean")],
     family="Citrus · Woody · Fresh", best_for="Everyday wear, travel and summer days – spring and summer especially",
     hook="An ocean-breeze citrus woody duo – sparkling grapefruit and yuzu over cypress and driftwood, with a 15ml spray for on the go.",
     opening="The Hollister Wave For Him Gift Set pairs a 50ml Eau de Toilette for men with a handy 15ml eau de toilette of the same scent. "
             "Wave For Him opens with a zesty rush of grapefruit and yuzu, lifted by green bamboo leaves. "
             "A heart of lavender, neroli and cypress keeps it clean and aromatic, like a cool breeze off the water. "
             "It dries down on driftwood, musk and tonka bean for a relaxed, sun-warmed finish that captures the laid-back Californian coast in the name. "
             "The 15ml bottle slips into a pocket or gym bag for an easy refresh.",
     extra_blocks=[("What's Inside", ul(["Hollister Wave For Him Eau de Toilette spray, 50ml",
                                         "Hollister Wave For Him Eau de Toilette, 15ml"]))],
     love=[("Two sizes, one scent", "keep the 50ml at home and carry the 15ml for top-ups at work, the gym or on holiday."),
           ("Fresh and versatile", "a clean citrus-woody style that suits everyday wear without feeling heavy."),
           ("Laid-back character", "an easy, beach-inspired scent with a relaxed, confident feel."),
           ("Ready to give", "a gift-boxed duo that makes a simple, practical present.")],
     faqs=[("What is in the Wave For Him Gift Set?", "A 50ml Wave For Him Eau de Toilette spray and a 15ml Wave For Him Eau de Toilette – the same fragrance in two sizes."),
           ("What does Wave For Him smell like?", "Fresh and bright: juicy citrus up top, a clean aromatic heart and a soft, woody-musky base reminiscent of a breezy day by the sea."),
           ("Is the 15ml bottle allowed in hand luggage?", "Its 15ml size is well under the usual 100ml liquid limit for cabin bags, so it is a handy travel size – always check your airline's current rules.")],
     note="Contents 50ml EDT + 15ml EDT = Cosmetify (Wave for Him EDT 50ml gift set) + Netmeds (Wave For Him Set EDT 50ml + 15ml); no exact EAN match found online for 0085715261779. "
          "Notes = The Perfume Shop (71410EDTJU) + Escentual (grapefruit, yuzu, bamboo leaves / lavender, neroli, cypress / driftwood, musk, tonka bean); 'rainforest accord' (TPS) and salt (Escentual) single-source, left out; Netmeds also names grapefruit, cypress, driftwood. "
          "Citrus woody = Escentual + Cosmetify; fresh = Cosmetify + Superdrug. Men = supplier + sources.",
     seo_t="Hollister Wave For Him EDT 50ml + 15ml Gift Set – Men's Citrus Woody",
     seo_d="Shop the Hollister Wave For Him gift set: 50ml and 15ml Eau de Toilette. A fresh citrus woody scent with grapefruit, yuzu, cypress and driftwood.",
     of=["Citrus", "Woody", "Fresh"], fr=["Citrus", "Woody", "Fresh"], pname="Wave For Him Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz + 15ml / 0.5 fl oz Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Boss Bottled EDT 200ml
frag(bc="0737052189765", vendor=HB, title="Hugo Boss Boss Bottled Eau de Toilette 200ml", gender="Men", size="200", price="62.99", qty=2,
     pyr=[("Top", "Apple"), ("Heart", "Geranium, Cinnamon, Clove"), ("Base", "Sandalwood, Cedarwood, Vetiver")],
     family="Woody · Spicy · Fruity", best_for="Office, everyday and evening wear – all year round",
     hook="The modern classic for men – crisp apple and warm cinnamon over a smooth base of sandalwood, cedar and vetiver.",
     opening="Hugo Boss Boss Bottled Eau de Toilette 200ml is the house's signature woody fragrance for men, in a generous large bottle. "
             "It opens fresh and fruity with crisp apple. "
             "The heart warms up with geranium and spicy cinnamon and clove, giving it its familiar inviting, spicy-floral character. "
             "It dries down on sandalwood, cedarwood and vetiver for a clean, sensual woody finish that feels polished from morning meetings to evening plans. "
             "As an eau de toilette, it gives a balanced, versatile trail you can top up through the day.",
     love=[("A true signature scent", "one of the best-known men's fragrances, easy to wear and widely loved."),
           ("Office to evening", "fresh enough for the working day, warm enough for dinner and drinks."),
           ("Big 200ml bottle", "the largest size, ideal for anyone who wears Boss Bottled every day."),
           ("An easy gift", "a safe, much-appreciated choice for partners, dads and brothers.")],
     faqs=[("Is this the original Boss Bottled?", "Yes – this is the classic Boss Bottled Eau de Toilette, not the Night, Infinite, Elixir or Parfum versions."),
           ("How does the eau de toilette compare with the eau de parfum?", "The eau de toilette is the original fresh, fruity-woody take. The Boss Bottled Eau de Parfum is a separate, richer interpretation with more depth and intensity."),
           ("Is 200ml worth it?", "If Boss Bottled is your everyday scent, the 200ml bottle gives you the best value per ml and lasts much longer than the 50ml or 100ml sizes.")],
     note="EAN 0737052189765 = hugoboss.com US (Boss Bottled EDT 200ml, URL ID 737052189765) + WatchMaxx. EDT 200ml = Hugo Boss + Lookfantastic (11858153) + John Lewis. "
          "Notes: apple top = LF + John Lewis (HB: 'fresh, fruity'); geranium, clove heart = HB + JL; cinnamon = LF + JL; sandalwood, cedar, vetiver base = HB + LF + JL. Citrus, olivewood, amber/musk (JL only) left out. "
          "Woody = John Lewis; fruity/spicy = LF + HB. Launch year left out (single source). Store has Boss Bottled EDT 100ml (other size, not a duplicate). Men = supplier + sources.",
     seo_t="Hugo Boss Boss Bottled Eau de Toilette 200ml – Men's Woody Spicy",
     seo_d="Shop Hugo Boss Boss Bottled 200ml Eau de Toilette for men. A classic woody spicy fragrance with apple, cinnamon and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Fruity"], fr=["Woody", "Spicy", "Fruity", "Sandalwood"], pname="Boss Bottled Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d16")
