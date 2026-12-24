import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e23"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
XDP = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Parfum Extract")
SF, SO, SDJ = "Salvatore Ferragamo", "Street Origins", "Sol de Janeiro"

def balm(bc, title, pname, pyr, family, best_for, hook, opening, love, faqs, note, seo_t, seo_d, of, fr, status="done"):
    """Solid perfume balm (twist-up stick, 4g). No Spray product-form/dispenser (store has no Balm/Stick metaobject)."""
    blocks = [("Fragrance Notes", kd(pyr)),
              ("How to Use", ul(["Twist the stick up only a little at a time.",
                                 "Swipe onto the wrists, neck and décolleté.",
                                 "Wear it on its own, as a base under the matching Sol de Janeiro Perfume Mist, or layered with another Jelly Perfume Balm.",
                                 "Reapply through the day whenever you want a refresh."]))]
    specs = [("Brand", SDJ), ("Product Name", pname), ("Concentration", "Solid perfume balm (alcohol-free)"),
             ("Size", "4g / 0.14 oz"), ("Gender", "Women"), ("Fragrance Family", family), ("Best For", best_for)]
    add(cat_name="Fragrances", bc=bc, title=title, vendor=SDJ, type=TYPE["Women"], gender="Women",
        cat=TAXON["perfume"], price="28.99", cmp=None, qty=5, tags=[SDJ, "Women", "Perfume Balm"], seo=(seo_t, seo_d),
        status=status, form="Perfume Balm", size="4", unit="g", note=note + AW, gpc=GPC["fragrance"],
        mf={"age-group": ["Adults"], "olfactory-family": list(of), "fragrance": list(fr)},
        desc=std_body(hook, opening, blocks, specs, love, faqs))

# ---------------------------------------------------------------- 1 Incanto Charms EDT 100ml
frag(bc="8032529114076", vendor=SF, title="Salvatore Ferragamo Incanto Charms Eau de Toilette 100ml", gender="Women", size="100", price="29.49", qty=1,
     pyr=[("Top", "Passion Fruit, Honeysuckle"), ("Heart", "Jasmine, Rose"), ("Base", "Musk, Woody Notes")],
     family="Floral · Fruity", best_for="Daytime, weekends and holidays – spring and summer especially",
     hook="A playful, sunny fruity floral – tropical passion fruit and honeysuckle with a soft heart of jasmine and rose.",
     opening="Salvatore Ferragamo Incanto Charms Eau de Toilette 100ml is a light-hearted floral-fruity fragrance for women, launched in 2006 and composed by perfumer Béatrice Piquet. "
             "The first spray is juicy and carefree, with passion fruit and nectar-sweet honeysuckle. "
             "As it warms on the skin, jasmine and rose bring a gentle, feminine bouquet that keeps the fruit from feeling sugary. "
             "It settles on a clean base of musk and soft woods, leaving a close, comforting trail. "
             "As an eau de toilette it is airy and easy to reapply, making the generous 100ml bottle ideal for everyday spritzing.",
     love=[("Optimistic mood", "a bright, cheerful scent that feels like a sunny afternoon, without any heaviness."),
           ("Effortless everyday wear", "light enough for the office, errands or a day at the beach."),
           ("Generous 100ml", "the larger size for anyone who wears Incanto Charms as a daily signature."),
           ("A sweet gift", "an accessible designer fragrance that suits younger wearers and fans of fruity florals alike.")],
     faqs=[("Is Incanto Charms very sweet?", "It is fruity rather than sugary: the passion fruit is balanced by jasmine and rose and then softened by musk and woods, so it stays fresh and wearable."),
           ("Is it a good choice for hot weather?", "Yes. As a light, fruity eau de toilette it is especially pleasant in spring and summer and for daytime wear."),
           ("Which is better value, the 50ml or the 100ml?", "If you wear it most days, the 100ml bottle gives you twice as much fragrance and is the more economical choice; the 50ml is handier for trying it.")],
     note="EAN 8032529114076 = Galaxus CH (Incanto Charms EDT 100ml, women). EDT 100ml = Galaxus + Mighty Ape NZ + Perfumania (3.4oz). "
          "Notes = Mighty Ape + Perfumania (passion fruit, honeysuckle / rose, jasmine / musk, woods); Parfumo + Galaxus agree on top/heart; base woods = Parfumo amyris, Galaxus amber/cedarwood – shown as 'Woody Notes'. "
          "Floral-fruity = Parfumo + Mighty Ape + Perfumania. 2006 + perfumer Béatrice Piquet = Parfumo + Mighty Ape. 'Turkish rose' origin left out. Mighty Ape calls it limited edition (not used). "
          "Store already has the 50ml (other size, not a duplicate). Women = supplier + sources.",
     seo_t="Salvatore Ferragamo Incanto Charms Eau de Toilette 100ml – Women's",
     seo_d="Shop Salvatore Ferragamo Incanto Charms 100ml Eau de Toilette for women. A sunny, light fruity floral with passion fruit, honeysuckle, jasmine and rose.",
     of=["Floral", "Fruity", "Musky"], fr=["Fruity", "Floral", "Jasmine", "Rose"], pname="Incanto Charms Eau de Toilette", **EDT)

SDJ_COMMON = ("Alcohol-free twist-up solid perfume, translucent non-sticky finish, wrists/neck/décolleté, wear alone or under the Perfume Mist or layered = soldejaneiro.com + Sephora US + Ulta/Space NK/MECCA. "
              "'Up to 10 hours' = brand (panel study) + Sephora – stated as the brand's claim. Supplier form column said Eau de Parfum – listed as a solid perfume balm (4g, unit g). "
              "No 'Balm/Stick' product-form or dispenser-type metaobject in the store, so those metafields were left out. Women = supplier (brand markets the range broadly).")

# ---------------------------------------------------------------- 2 Cheirosa '40 Jelly Perfume Balm
balm("0810912039568", "Sol de Janeiro Cheirosa '40 Jelly Perfume Balm 4g", "Cheirosa '40 Jelly Perfume Balm",
     [("Top", "Black Amber Plum, Crème de Cassis"), ("Heart", "Jasmine Blooms, Brazilian Orchid"), ("Base", "Vanilla Woods, Warm Musk")],
     "Floral · Fruity · Musky", "Touch-ups on the go, evenings out and travel – autumn and winter especially",
     "A warm, pocket-sized floral – dark black amber plum and jasmine blooms melting into vanilla woods and musk.",
     "Sol de Janeiro Cheirosa '40 Jelly Perfume Balm 4g is an alcohol-free solid perfume for women in the brand's warm, sultry Cheirosa '40 scent. "
     "It opens rich and fruity with black amber plum and a splash of crème de cassis. "
     "Jasmine blooms and Brazilian orchid then bring a lush, feminine floral heart. "
     "The dry-down wraps everything in vanilla woods and warm musk, for a cosy, skin-close finish. "
     "The jelly-like twist-up stick glides on with a translucent, non-sticky feel, and Sol de Janeiro says the scent lasts up to 10 hours.",
     [("Spill-proof and travel-ready", "a solid stick with no liquid to leak, so it can live in your handbag, gym bag or cabin luggage."),
      ("Gentle, alcohol-free formula", "a balm texture that melts onto the skin rather than spraying."),
      ("Layer the Cheirosa '40 scent", "swipe it on under the matching perfume mist to build a richer, longer-lasting trail."),
      ("A stocking filler they'll use", "a small, jewel-coloured stick that makes an easy gift for Sol de Janeiro fans.")],
     [("Does it smell the same as the Cheirosa '40 Perfume Mist?", "Yes, it is the same Cheirosa '40 scent in a solid, alcohol-free balm, so it pairs perfectly with the mist and the rest of the Cheirosa '40 range."),
      ("Will the colour of the jelly transfer onto skin?", "No. The tinted balm goes on with a translucent, non-sticky finish."),
      ("Is it vegan and cruelty-free?", "Sephora and Ulta both list the Jelly Perfume Balm as vegan and cruelty-free.")],
     "EAN 0810912039568 = Space NK UK (UK200062595, shows 8109120395682 = same digits + check). 4g = brand + Space NK + Lookfantastic/Cult Beauty titles; 0.14 oz = Sephora + Ulta. "
     "Notes = soldejaneiro.com + Ulta (identical pyramid; Sephora key notes plum, jasmine, vanilla woods, musk agree). Floral/fruity floral = Sephora; warm floral = Ulta. Vegan + cruelty-free = Sephora + Ulta. " + SDJ_COMMON,
     "Sol de Janeiro Cheirosa '40 Jelly Perfume Balm 4g – Solid Perfume",
     "Shop Sol de Janeiro Cheirosa '40 Jelly Perfume Balm 4g, an alcohol-free solid perfume with plum, jasmine and vanilla woods. Free UK delivery over £40.",
     ["Floral", "Fruity", "Musky"], ["Floral", "Fruity", "Jasmine", "Vanilla"])

# ---------------------------------------------------------------- 3 Cheirosa '62 Jelly Perfume Balm
balm("0810912039544", "Sol de Janeiro Cheirosa '62 Jelly Perfume Balm 4g", "Cheirosa '62 Jelly Perfume Balm",
     [("Top", "Pistachio, Almond"), ("Heart", "Heliotrope, Jasmine Petals"), ("Base", "Vanilla, Salted Caramel, Sandalwood")],
     "Gourmand · Floral · Warm", "Everyday comfort, holidays and touch-ups on the go – all year round",
     "A sunny, edible gourmand – creamy pistachio and almond with salted caramel and vanilla, in a solid stick you can carry anywhere.",
     "Sol de Janeiro Cheirosa '62 Jelly Perfume Balm 4g is an alcohol-free solid perfume for women in Cheirosa '62, the brand's warm, sweet gourmand scent. "
     "It opens with creamy pistachio and almond, nutty and moreish. "
     "A soft floral heart of heliotrope and jasmine petals adds a powdery, sunlit lift. "
     "It dries down to vanilla, salted caramel and sandalwood – a sweet-salty finish that feels warm and sun-kissed. "
     "The twist-up jelly stick melts onto the skin with a translucent, non-sticky finish, and Sol de Janeiro says the scent lasts up to 10 hours.",
     [("Pocket-sized gourmand", "the Cheirosa '62 aroma in a compact balm for instant touch-ups."),
      ("Comforting and moreish", "pistachio and salted caramel give a cosy, feel-good warmth that people notice up close."),
      ("Fuss-free top-ups", "no spray, no spills – just swipe on wrists or neck after the gym or before dinner."),
      ("Layer to make it last", "swipe it on under the Cheirosa '62 Perfume Mist or combine it with another Jelly Perfume Balm for your own blend.")],
     [("Can I mix it with other Jelly Perfume Balms?", "Yes. Sol de Janeiro suggests layering the balms with one another, or with a Perfume Mist, to create your own scent combination."),
      ("Is it too sweet for daytime?", "It is a gourmand, but the jasmine and heliotrope keep it light and sunny, so it works well for daytime and casual wear."),
      ("How long does one stick last?", "Sol de Janeiro says each stick gives up to 1,000 swipes; only twist it up a little at a time so it doesn't break.")],
     "EAN 0810912039544 = Space NK UK (UK200062594, shows 8109120395446 = same digits + check). 4g = brand + Space NK + Lookfantastic + Kruidvat titles; 0.14 oz = Sephora + Ulta. "
     "Notes = soldejaneiro.com + Ulta + Space NK (identical). Gourmand = Sephora (warm & sweet gourmand) + Ulta (warm gourmand). "
     "Up to 1,000 swipes = brand pages. Vegan + cruelty-free = Sephora + Ulta (not used in copy). " + SDJ_COMMON,
     "Sol de Janeiro Cheirosa '62 Jelly Perfume Balm 4g – Gourmand",
     "Shop Sol de Janeiro Cheirosa '62 Jelly Perfume Balm 4g, an alcohol-free solid perfume with pistachio, salted caramel, vanilla. Free UK delivery over £40.",
     ["Gourmand", "Floral"], ["Vanilla", "Jasmine", "Sandalwood"])

# ---------------------------------------------------------------- 4 Cheirosa '68 Jelly Perfume Balm
balm("0810912039605", "Sol de Janeiro Cheirosa '68 Jelly Perfume Balm 4g", "Cheirosa '68 Jelly Perfume Balm",
     [("Top", "Pink Dragon Fruit, Lychee Essence"), ("Heart", "Brazilian Jasmine, Ocean Air, Hibiscus"), ("Base", "Sheer Vanilla, Sun Musk")],
     "Fruity Floral · Fresh", "Daytime, summer holidays and quick refreshes – spring and summer especially",
     "A juicy, beachy fruity floral – pink dragon fruit and lychee with Brazilian jasmine and a breath of ocean air.",
     "Sol de Janeiro Cheirosa '68 Jelly Perfume Balm 4g is an alcohol-free solid perfume for women in Cheirosa '68, the vibrant fruity-floral scent of the Beija Flor range. "
     "It bursts open with pink dragon fruit and lychee essence, bright and refreshing. "
     "The heart blends Brazilian jasmine and hibiscus with a fresh, airy ocean note that gives it a sun-and-sea feel. "
     "It settles on sheer vanilla and sun musk for a soft, glowing finish rather than a heavy one. "
     "The twist-up jelly stick blends into the skin with a translucent, non-sticky feel, and Sol de Janeiro says the scent lasts up to 10 hours.",
     [("Holiday in your pocket", "a lush, tropical scent that instantly feels like summer, whatever the weather."),
      ("Fresh rather than heavy", "ocean air and sheer vanilla keep the fruit and flowers bright and easy to wear."),
      ("Made for touch-ups", "a compact, alcohol-free stick for busy days and nights out."),
      ("Matches the Beija Flor range", "layer it with the Cheirosa '68 Perfume Mist or Beija Flor body care for a longer-lasting scent.")],
     [("What does Cheirosa '68 smell like?", "Juicy and tropical at first, with dragon fruit and lychee, then a fresh floral of jasmine and hibiscus with a sea-breeze note, finishing on soft vanilla and musk."),
      ("Is it the same scent as Beija Flor?", "Yes. Cheirosa '68 is the fragrance of Sol de Janeiro's Beija Flor collection, so the balm layers naturally with that range."),
      ("Can I take it on a plane?", "Yes. It is a solid perfume rather than a liquid, so it is easy to keep in your hand luggage.")],
     "EAN 0810912039605 = Space NK IE (UK200062596, shows 8109120396054 = same digits + check). 4g = brand + Space NK + MECCA + Lookfantastic title; 0.14 oz = Sephora. "
     "Notes = soldejaneiro.com + Space NK + MECCA (identical). Fruity floral = Sephora + Space NK. Beija Flor = Cheirosa '68 scent per earlier Beija Flor listings (store, 11/12 run) + Sol de Janeiro range naming. "
     "TSA-friendly/travel-ready = brand + Space NK. Vegan claim only seen on Sephora for '68 – left out. MECCA shows it discontinued in AU. " + SDJ_COMMON,
     "Sol de Janeiro Cheirosa '68 Jelly Perfume Balm 4g – Fruity Floral",
     "Shop Sol de Janeiro Cheirosa '68 Jelly Perfume Balm 4g, an alcohol-free solid perfume with dragon fruit, jasmine and vanilla. Free UK delivery over £40.",
     ["Floral", "Fruity", "Aquatic"], ["Fruity", "Floral", "Jasmine", "Aquatic"])

# ---------------------------------------------------------------- 5 Cape Town Grace EDP 75ml
frag(bc="6298042001381", vendor=SO, title="Street Origins Cape Town Grace Eau de Parfum 75ml", gender="Unisex", size="75", price="33.99", qty=1,
     pyr=[("Top", "Bergamot, Lemon, Marigold, Neroli"), ("Heart", "Jasmine, Violet, Cyclamen"), ("Base", "Praline, Vetiver, Cedarwood, Amber, Musk")],
     family="Citrus · Floral · Woody", best_for="Mornings, daytime and travel – spring and summer especially",
     hook="A bright, graceful citrus floral – sparkling bergamot and neroli, a delicate violet-jasmine heart and a soft praline-woods finish.",
     opening="Street Origins Cape Town Grace Eau de Parfum 75ml is a radiant unisex fragrance inspired by the city of Cape Town, launched in 2025. "
             "It opens with a sunny burst of bergamot and lemon, given a herbal, slightly unusual twist by marigold and the soft bitterness of neroli. "
             "The heart turns delicate and airy with jasmine, violet and cyclamen. "
             "In the dry-down a touch of praline adds gentle sweetness to vetiver, cedarwood, amber and musk, so it finishes clean and polished rather than sugary – the 'grace' of the name. "
             "As an eau de parfum it keeps a soft, refined presence through the day.",
     love=[("Morning freshness", "zesty citrus and marigold make it an uplifting way to start the day."),
           ("Elegant, not loud", "a delicate floral heart and clean woods keep it understated and easy to wear anywhere."),
           ("Made to share", "a unisex scent that suits anyone who likes fresh, light fragrances."),
           ("A city-inspired gift", "a scent named after Cape Town – a fun present for travellers and city lovers.")],
     faqs=[("Is Cape Town Grace a fresh or a sweet fragrance?", "Mainly fresh: it opens with citrus and soft florals, and the praline in the base adds only a light touch of sweetness to the woods."),
           ("How is it different from Cape Town Dream?", "They are separate Street Origins fragrances with different compositions. Cape Town Grace is the bright citrus floral of the two, with a delicate violet-jasmine heart and a clean woody base."),
           ("Who is it for?", "It is a unisex eau de parfum, ideal for anyone who prefers light, elegant daytime scents.")],
     note="EAN 6298042001381 not found on any retailer page; it fits Street Origins' EDP EAN series (6298042001xxx, e.g. Cape Town Dream 6298042001251 in store) – please check the box. "
          "EDP 75ml = FilledWithBarakah + ScentVerdict + Notino UK + Ferwer. Notes = FilledWithBarakah + Ferwer + ScentVerdict (bergamot, lemon, marigold, neroli / jasmine, violet, cyclamen / praline, vetiver, cedarwood, amber, musk; ScentVerdict's card swaps praline/vetiver). "
          "Parfumo lists a different pyramid (linked to Sahar Al Fairooz) – ignored as outlier. Floral-woody = Ferwer; citrus/floral/woody = FWB + ScentVerdict. 2025 = ScentVerdict + Ferwer. "
          "Gender: ScentVerdict + Ferwer unisex, Notino/Centrepoint/Parfumo women – supplier's Unisex kept.",
     seo_t="Street Origins Cape Town Grace Eau de Parfum 75ml – Unisex Citrus",
     seo_d="Shop Street Origins Cape Town Grace 75ml Eau de Parfum, a unisex citrus floral with bergamot, neroli, violet and praline. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Woody"], fr=["Citrus", "Floral", "Woody", "Fresh"], pname="Cape Town Grace Eau de Parfum")

# ---------------------------------------------------------------- 6 Oui Belong in Paris Extrait 75ml
frag(bc="6290360379777", vendor=SO, title="Street Origins Oui Belong in Paris Extrait de Parfum 75ml", gender="Unisex", size="75", price="46.49", qty=1,
     pyr=[("Top", "Cinnamon, Bergamot, Cardamom, Orange Blossom"), ("Heart", "Bourbon Vanilla, Elemi"), ("Base", "Musk, Praline, Ambroxan, Guaiac Wood")],
     family="Amber · Gourmand · Spicy", best_for="Date nights and dressy evenings – autumn and winter especially",
     hook="A romantic, golden-hour gourmand – warm cinnamon and cardamom over bourbon vanilla, praline and smoky guaiac wood.",
     opening="Street Origins Oui Belong in Paris Extrait de Parfum 75ml is a warm, romantic unisex fragrance inspired by Paris at night, launched in 2025. "
             "It opens with a glow of cinnamon and cardamom, lifted by bright bergamot and orange blossom. "
             "The heart is smooth bourbon vanilla with the resinous, slightly peppery edge of elemi. "
             "It dries down to praline and musk over ambroxan and guaiac wood, whose soft smokiness keeps the sweetness polished and grown-up. "
             "As an extrait de parfum, it has a rich, concentrated character with a lasting, close-to-the-skin trail.",
     love=[("Paris after dark", "a sensual vanilla-and-spice blend made for candlelit dinners and evenings out."),
           ("Sweet with sophistication", "a curl of smoky guaiac wood stops the praline and vanilla from feeling sugary."),
           ("Extrait strength", "a concentrated formula, so a few sprays go a long way."),
           ("Romantic gift", "a natural choice for anniversaries, Valentine's Day or a city-break souvenir.")],
     faqs=[("Is Oui Belong in Paris a vanilla fragrance?", "Yes – bourbon vanilla sits at its heart, warmed by cinnamon and cardamom and deepened by praline, so vanilla is the main impression."),
           ("Is it the same as Bisous Bisous, Paris?", "No. Both are Street Origins extraits inspired by Paris, but Oui Belong in Paris is a spiced vanilla gourmand with its own composition."),
           ("When is it best to wear?", "Its warm, spicy sweetness suits cooler months, evenings and special occasions best.")],
     note="EAN 6290360379777 = Superdrug (Street Origins Oui Belong In Paris 75ml Extrait, unisex; now unavailable). Extrait 75ml = Superdrug + FilledWithBarakah + ScentVerdict + Ferwer. "
          "Notes = FilledWithBarakah + Ferwer + ScentVerdict (identical). Gourmand = FWB + ScentVerdict; amber-gourmand = Ferwer. Warm vanilla, romantic Paris night = Superdrug + FWB. 2025 = ScentVerdict + Ferwer. "
          "Supplier form column said Eau de Parfum but name and all sources say Extrait – listed as Extrait. Unisex = supplier + Superdrug + Ferwer + ScentVerdict (Centrepoint lists men).",
     seo_t="Street Origins Oui Belong in Paris Extrait de Parfum 75ml – Unisex",
     seo_d="Shop Street Origins Oui Belong in Paris 75ml Extrait de Parfum, a romantic unisex spiced vanilla gourmand with cinnamon, cardamom, praline and guaiac wood.",
     of=["Gourmand", "Oriental", "Spicy"], fr=["Vanilla", "Spicy", "Oriental", "Woody"], pname="Oui Belong in Paris Extrait de Parfum", **XDP)

# ---------------------------------------------------------------- 7 That's London, Love Extrait 75ml
frag(bc="6290360379852", vendor=SO, title="Street Origins That's London, Love Extrait de Parfum 75ml", gender="Unisex", size="75", price="46.49", qty=1,
     pyr=[("Top", "Mandarin, Pear, Ginger"), ("Heart", "Jasmine, Orange Blossom, Rose"), ("Base", "Ambergris, Sandalwood")],
     family="Floral · Fruity · Musky", best_for="Day-to-night city wear, brunches and evenings out – all year round",
     hook="A sharp, cheeky city floral – juicy pear and mandarin with a kick of ginger, over jasmine, rose and warm sandalwood.",
     opening="Street Origins That's London, Love Extrait de Parfum 75ml is a confident unisex fragrance inspired by London's style – sharp, posh and just a little cheeky – and launched in 2025. "
             "It opens with fresh mandarin and crisp pear, given an edge by spicy ginger. "
             "The heart is a polished bouquet of jasmine, orange blossom and rose. "
             "It settles on ambergris and sandalwood for a smooth, softly warm finish that gives the florals their 'London in heels' poise. "
             "As an extrait de parfum it is richly concentrated and lingers well on skin.",
     love=[("Florals with attitude", "ginger and pear give classic jasmine and rose a crisp, modern edge."),
           ("Day to night", "fresh enough for daytime, polished enough for drinks after work."),
           ("Concentrated extrait", "a little goes a long way."),
           ("A London keepsake", "a playful gift for anyone who loves the city – or misses it.")],
     faqs=[("What does That's London, Love smell like?", "Bright and juicy at first with pear, mandarin and ginger, then a floral heart of jasmine, orange blossom and rose, drying down to a smooth ambergris-and-sandalwood base."),
           ("Is it an eau de parfum or an extrait?", "It is an extrait de parfum, as stated on the retail listings for this barcode – a richer concentration than an eau de parfum."),
           ("Can men wear it?", "Yes. It is a unisex fragrance; the ginger and woods give the florals a crisp, gender-neutral edge.")],
     note="EAN 6290360379852 = Superdrug (Street Origins That's London, Love 75ml Extrait, unisex; now unavailable). Extrait 75ml = Superdrug + Ferwer + Whatscent; barcode fits Street Origins' extrait EAN series (6290360379xxx). "
          "Supplier name/form said Eau de Parfum – listed as Extrait de Parfum per sources, please check the box. Notes = Ferwer + Whatscent (mandarin, pear, ginger / jasmine, orange blossom, rose / grey amber = ambergris, sandalwood); "
          "'Peruvian flowers' (Ferwer) / 'floral' (Whatscent) base note left out. Floral musky = Ferwer; floral = Whatscent. Quote 'sharp, posh and just a little cheeky … London in heels' = Superdrug. 2025 = Ferwer. Unisex = supplier + all sources.",
     seo_t="Street Origins That's London, Love Extrait de Parfum 75ml – Unisex",
     seo_d="Shop Street Origins That's London, Love 75ml Extrait de Parfum, a cheeky unisex fruity floral with pear, ginger, jasmine, rose and warm sandalwood.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Fruity", "Jasmine", "Rose", "Sandalwood"], pname="That's London, Love Extrait de Parfum", **XDP)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
