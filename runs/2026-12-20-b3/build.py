import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
AA, AS = "Alyssa Ashley", "Angel Schlesser"

# ---------------------------------------------------------------- 1 Alyssa Ashley Ambre Rouge EDP 100ml
frag(bc="3495080222102", vendor=AA, title="Alyssa Ashley Ambre Rouge Eau de Parfum 100ml", gender="Unisex",
     size="100", price="37.99", qty=5,
     pyr=[("Top", "Red Berries, Mandarin, Pepper"), ("Heart", "Rose, Hibiscus, Blackberry"), ("Base", "Amber, Benzoin, Patchouli")],
     family="Amber · Fruity · Floral", best_for="Date nights and evenings out, autumn and winter",
     hook="A glowing red amber where juicy berries and rose sink into warm benzoin and patchouli.",
     opening="Alyssa Ashley Ambre Rouge Eau de Parfum 100ml is a unisex amber fragrance built on the house's classic Ambre Gris and given a vivid red, fruity twist. "
             "It opens with a bright burst of red berries and mandarin, sharpened by a pinch of pepper. "
             "In the heart, rose and hibiscus bloom alongside dark, jammy blackberry, so the scent feels romantic rather than simply sweet. "
             "As it settles, warm amber, resinous benzoin and earthy patchouli take over, leaving a smooth, sensual glow on the skin. "
             "As an eau de parfum it has good staying power and a noticeable but comfortable trail.",
     love=[("Amber with a red heart", "the familiar warmth of amber, made livelier and more romantic by berries and rose."),
           ("Shared by everyone", "Alyssa Ashley makes it for anyone, so it suits whoever loves warm, fruity scents."),
           ("Made for cooler evenings", "the resinous, cosy dry-down really comes alive on chilly nights out."),
           ("A thoughtful gift", "a polished, romantic amber at an easy price.")],
     faqs=[("What does Ambre Rouge smell like?", "It starts like a bowl of fresh red berries with a peppery sparkle, turns into a velvety rose-and-blackberry bouquet, and finishes as a soft, warm amber that hugs the skin."),
           ("How is it different from Alyssa Ashley's original Ambre Gris?", "Ambre Rouge uses Ambre Gris as its base but adds red berries, rose and hibiscus, so it is fruitier, more floral and more romantic than the original's pure, soft amber."),
           ("When is the best time to wear it?", "Its warm amber base makes it ideal for autumn and winter evenings, dinners and special occasions, while the fruity opening keeps it pleasant for cooler days too.")],
     note="Pyramid: alyssaashley.com + Fragrantica + Parfumdreams UK + Lyko agree on tiers (brand adds 'white' pepper, 'red' rose, 'black' amber). Family amber/fruity-floral = Fragrantica + Parfumdreams + Lyko. "
          "Built on Ambre Gris = brand. Brand 'No gender', Fragrantica/Parfumdreams unisex = supplier Unisex. EAN not tied to product by any source (brand lists 100ml).",
     seo_t="Alyssa Ashley Ambre Rouge Eau de Parfum 100ml – Unisex Amber",
     seo_d="Shop Alyssa Ashley Ambre Rouge 100ml Eau de Parfum, unisex. A warm amber with red berries, rose, hibiscus and benzoin. Free UK delivery over £40.",
     of=["Oriental", "Fruity", "Floral"], fr=["Oriental", "Fruity", "Rose"], pname="Ambre Rouge", **EDP)

# ---------------------------------------------------------------- 2 Alyssa Ashley Cedro Musk EDP 100ml
frag(bc="3495080352106", vendor=AA, title="Alyssa Ashley Cedro Musk Eau de Parfum 100ml", gender="Unisex",
     size="100", price="42.49", qty=5,
     pyr=[("Top", "Cedar, Lemon, Orange"), ("Heart", "Bay Leaf, Jasmine, Tarragon"), ("Base", "Cedarwood, Guaiac Wood, Patchouli, Musk")],
     family="Woody · Citrus · Aromatic · Musky", best_for="Everyday wear and the office, spring and summer",
     hook="A crisp, sparkling woody musk – zesty lemon and orange over clean cedarwood and soft musk.",
     opening="Alyssa Ashley Cedro Musk Eau de Parfum 100ml is a fresh unisex woody fragrance from the house's Musk family, pairing bright citrus with clean cedar. "
             "It opens with a lively splash of lemon and orange lifted by sparkling cedar. "
             "The heart turns green and aromatic with bay leaf and tarragon, softened by a touch of jasmine. "
             "It dries down to cedarwood, smoky guaiac wood and patchouli wrapped in a skin-like musk, which gives the scent its smooth, comforting finish. "
             "True to its name, cedar runs from the first spray to the last, while the musk keeps it soft and clean.",
     love=[("Fresh without being sporty", "citrus and herbs feel bright and clean, but the woody base gives it real substance."),
           ("Easy to wear anywhere", "understated enough for the office, polished enough for the weekend."),
           ("Genuinely unisex", "a woody-citrus balance that sits as comfortably on her as on him."),
           ("Part of the Musk family", "a natural partner for fans of Alyssa Ashley's well-loved musk fragrances.")],
     faqs=[("What does Cedro Musk smell like?", "Like freshly cut cedar and lemon peel on a warm day: zesty and green at first, then smooth, dry woods and a clean, soft musk that stays close."),
           ("Is it suitable for men as well as women?", "Yes. Alyssa Ashley makes it for everyone, and its woody, aromatic character makes it a natural choice for men who like fresh scents as well as women who prefer something less floral."),
           ("Is it a good everyday scent?", "Yes. Its fresh, clean character is easy to wear to work and through warmer months, and as an eau de parfum it lasts well through the day.")],
     note="Pyramid: us.alyssaashley.com + Fragrantica + Parfumdreams UK + Notino UK agree (Notino omits tarragon; brand + Parfumdreams add amber in base – left out). Family woody/citrus/aromatic/musky = Fragrantica + Notino. "
          "Musk family = brand. Brand 'No gender', all retailers unisex = supplier Unisex. 100ml = brand + Parfumdreams + FragranceNet; EAN not tied by any source.",
     seo_t="Alyssa Ashley Cedro Musk Eau de Parfum 100ml – Unisex Woody Musk",
     seo_d="Shop Alyssa Ashley Cedro Musk 100ml Eau de Parfum, unisex. A fresh woody musk of lemon, orange, cedarwood and guaiac. Free UK delivery over £40.",
     of=["Woody", "Citrus", "Musky"], fr=["Woody", "Citrus", "Fresh"], pname="Cedro Musk", **EDP)

# ---------------------------------------------------------------- 3 Alyssa Ashley Oud Patchouli EDP 100ml
frag(bc="3495080382103", vendor=AA, title="Alyssa Ashley Oud Patchouli Eau de Parfum 100ml", gender="Women",
     size="100", price="34.99", qty=4, status="needs-review",
     pyr=[("Top", "Rose, Pink Pepper"), ("Heart", "Geranium, Labdanum, Saffron"), ("Base", "Oud, Vetiver, Guaiac Wood, Sandalwood, Patchouli")],
     family="Woody · Floral · Spicy", best_for="Evenings and special occasions, autumn and winter",
     hook="A bold, smouldering woody floral – spiced rose and saffron over deep oud and earthy patchouli.",
     opening="Alyssa Ashley Oud Patchouli Eau de Parfum 100ml is a rich women's fragrance from the house's Patchouli family, where a spicy rose meets dark, resinous woods. "
             "It opens with rose brightened by a lively flick of pink pepper. "
             "The heart grows warmer and more exotic as geranium, ambery labdanum and golden saffron unfold. "
             "In the base, oud lends a deep, smoky richness that patchouli, vetiver, guaiac wood and creamy sandalwood round out into a lasting, velvety trail. "
             "The name's promise is kept in the dry-down, where oud and patchouli together give the scent its dark, opulent character.",
     love=[("Oud made wearable", "rose and saffron soften the oud, so it feels refined and warm rather than heavy."),
           ("Presence that lasts", "an eau de parfum with a confident trail that develops beautifully through the evening."),
           ("A cold-weather signature", "its spicy, resinous depth is perfect for cosy winter nights and dressed-up occasions."),
           ("An indulgent gift", "a luxurious-smelling oud for anyone who loves bold, characterful fragrances.")],
     faqs=[("What does Oud Patchouli smell like?", "Like a dark velvet rose dusted with spice: peppery rose first, then warm saffron and amber-like labdanum, settling into smoky oud and earthy patchouli on a creamy sandalwood base."),
           ("Is the oud very strong?", "The oud sits in the base and is cushioned by rose, saffron and sandalwood, so it reads as a smooth, smoky warmth rather than a sharp, medicinal oud."),
           ("Can men wear it too?", "Yes. Alyssa Ashley presents it as suitable for anyone, and its woody, spicy character works well on men who like rose-and-oud blends.")],
     note="NEEDS REVIEW – gender: supplier 'Women' kept, but alyssaashley.com says 'No gender' and Fragrantica, Notino UK and Parfumdreams all call it unisex; please confirm. "
          "Pyramid: alyssaashley.com + Notino UK + Parfumdreams UK agree on tiers (Fragrantica same minus oud). Family woody/floral/spicy = Fragrantica + Notino + Parfumdreams. Patchouli family = brand. "
          "Parfumo 'Oud Patchouli' is a different perfume – not used. Launch year unconfirmed – left out. 100ml = brand + Parfumdreams; EAN not tied by any source.",
     seo_t="Alyssa Ashley Oud Patchouli Eau de Parfum 100ml – Women's Woody",
     seo_d="Shop Alyssa Ashley Oud Patchouli 100ml Eau de Parfum for women. A woody floral of rose, saffron, oud, patchouli and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Floral", "Spicy"], fr=["Woody", "Rose", "Spicy"], pname="Oud Patchouli", **EDP)

# ---------------------------------------------------------------- 4 Alyssa Ashley Red Berry Musk EDP 100ml
frag(bc="3495080362105", vendor=AA, title="Alyssa Ashley Red Berry Musk Eau de Parfum 100ml", gender="Women",
     size="100", price="28.49", qty=2, status="needs-review",
     pyr=[("Top", "Bergamot, Pink Pepper"), ("Heart", "Red Berries, Ambrette Seed, Jasmine, Magnolia, Peach Blossom"), ("Base", "Iris, Vanilla, Musk, White Woods")],
     family="Fruity · Floral · Musky · Powdery", best_for="Daytime and everyday wear, spring and summer",
     hook="A soft, fruity musk – juicy red berries and peach blossom on a powdery bed of iris, vanilla and musk.",
     opening="Alyssa Ashley Red Berry Musk Eau de Parfum 100ml is a women's fruity-floral musk from the house's Musk family, sweet and juicy on top and soft and powdery underneath. "
             "It opens with fresh bergamot and a little pink pepper for sparkle. "
             "Red berries then take centre stage in the heart, blended with jasmine, magnolia, peach blossom and musky ambrette seed. "
             "It settles into iris, vanilla, white woods and clean musk, giving a velvety, powder-soft finish. "
             "The berries make the first impression, but it is the musk that lingers, so the scent stays gentle and comforting as it wears.",
     love=[("Fruity but grown-up", "the berries are juicy and cheerful, but iris and musk keep the scent soft and refined."),
           ("An easy everyday scent", "light and pretty enough for work, weekends and daytime plans."),
           ("Powdery, cosy finish", "the vanilla-iris musk dry-down feels like a soft cashmere jumper."),
           ("Lovely to give", "a sweet, feminine musk that makes an easy, crowd-pleasing present.")],
     faqs=[("What does Red Berry Musk smell like?", "Like a handful of ripe raspberries and redcurrants with a sprinkle of peach blossom, fading into a clean, powdery musk with a hint of vanilla."),
           ("Is it very sweet?", "It is fruity rather than sugary: bergamot and pink pepper keep the opening fresh, and the iris-musk base gives it a soft, powdery finish instead of a heavy sweetness."),
           ("Is it a good everyday perfume?", "Yes. Its soft, cheerful character suits daytime wear all year round and is especially pleasant in spring and summer.")],
     note="NEEDS REVIEW – gender: supplier 'Women' kept, but us.alyssaashley.com says 'No gender' and Fragrantica, Notino UK, Parfumdreams and FragranceNet call it unisex; please confirm. "
          "Pyramid: brand + Fragrantica + Notino UK + Parfumdreams + FragranceNet all match. Family fruity/floral/musky/powdery = Notino + Fragrantica. Musk family = brand. "
          "Notino UK 100ml page uses 3495080362105 in image file names (EAN match).",
     seo_t="Alyssa Ashley Red Berry Musk Eau de Parfum 100ml – Women's Musk",
     seo_d="Shop Alyssa Ashley Red Berry Musk 100ml Eau de Parfum for women. A soft fruity musk with red berries, jasmine, iris and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Musky"], fr=["Fruity", "Floral", "Vanilla"], pname="Red Berry Musk", **EDP)

# ---------------------------------------------------------------- 5 Alyssa Ashley Rose Musk EDP 100ml
frag(bc="3495080322109", vendor=AA, title="Alyssa Ashley Rose Musk Eau de Parfum 100ml", gender="Unisex",
     size="100", price="34.99", qty=2,
     pyr=[("Top", "Rose, Cassis"), ("Heart", "Saffron, Labdanum"), ("Base", "Cedarwood, Musk")],
     family="Floral · Woody · Musky", best_for="Everyday wear and romantic evenings, all year round",
     hook="A velvety rose wrapped in musk – rose and cassis warmed by saffron and smooth cedarwood.",
     opening="Alyssa Ashley Rose Musk Eau de Parfum 100ml is a unisex floral musk from the house's Musk family, pairing a deep, slightly spicy rose with soft musk. "
             "It opens with rose and the tart, fruity twist of cassis. "
             "Saffron and ambery labdanum then add warmth and a gently spiced glow to the heart. "
             "It finishes on dry cedarwood and clean musk, which keep the rose smooth, close to the skin and long-lasting. "
             "The rose is present from start to finish, while the musk softens it into something intimate and modern rather than old-fashioned.",
     love=[("A rose for everyone", "cedar and musk balance the florals, so it works on men and women alike."),
           ("Romantic but not powdery", "warm saffron and woods make the rose feel modern and sensual."),
           ("Day-to-night versatility", "soft enough for every day, warm enough for evenings out."),
           ("A gift that feels special", "a refined rose musk at an accessible price.")],
     faqs=[("What does Rose Musk smell like?", "Like fresh rose petals with a hint of blackcurrant, warmed by a touch of saffron and settling into a clean, silky musk on soft cedarwood."),
           ("Is it only for women?", "No. Alyssa Ashley makes Rose Musk for everyone, and the cedarwood and musk base gives it a balance that men who enjoy rose scents will appreciate."),
           ("When can I wear it?", "It suits every season: soft enough for daily wear and warm enough for romantic evenings, especially in autumn and spring.")],
     note="Pyramid: us.alyssaashley.com + Notino UK + Parfumdreams UK agree on tiers (Fragrantica gives black pepper instead of cassis in top; brand origin claims 'Bulgarian'/'Moroccan'/'Virginia' left out). "
          "Family floral/woody/musky = Fragrantica + Parfumdreams + Notino. Musk family = brand. Brand 'No gender', all retailers unisex = supplier Unisex. "
          "Notino UK page uses 3495080322109 in image file names (EAN match).",
     seo_t="Alyssa Ashley Rose Musk Eau de Parfum 100ml – Unisex Floral Musk",
     seo_d="Shop Alyssa Ashley Rose Musk 100ml Eau de Parfum, unisex. A warm floral musk with rose, cassis, saffron and cedarwood. Free UK delivery over £40.",
     of=["Floral", "Musky", "Woody"], fr=["Rose", "Floral", "Woody"], pname="Rose Musk", **EDP)

# ---------------------------------------------------------------- 6 Angel Schlesser Femme Magique EDP 100ml
frag(bc="8058045431008", vendor=AS, title="Angel Schlesser Femme Magique Eau de Parfum 100ml", gender="Women",
     size="100", price="35.99", qty=3,
     pyr=[("Top", "Raspberry, Bergamot, Grapefruit, Lemon"), ("Heart", "Gardenia, Jasmine, Orange Blossom, Iris"), ("Base", "Vanilla, Liquorice, Musk, Cedar, Amber")],
     family="Oriental · Floral · Fruity · Vanilla", best_for="Evenings out and special occasions, autumn and winter",
     hook="A bewitching floral oriental – sparkling raspberry and gardenia over vanilla, liquorice and amber.",
     opening="Angel Schlesser Femme Magique Eau de Parfum 100ml is a women's oriental fragrance with a playful, mysterious side, created to awaken a little magic. "
             "It opens bright and juicy with raspberry, bergamot, grapefruit and lemon. "
             "A lush white-floral heart of gardenia, jasmine and orange blossom follows, made softer and more elegant by iris. "
             "The base is where the magic happens: vanilla and an unusual touch of liquorice blend with musk, cedar and amber for a sweet, spellbinding warmth. "
             "As an eau de parfum it wears with good presence well into the evening.",
     love=[("A touch of the unexpected", "liquorice adds a dark, intriguing twist to the classic vanilla-amber base."),
           ("Elegant white florals", "gardenia, jasmine and orange blossom give it a polished, feminine heart."),
           ("Made for the evening", "its warm, sweet dry-down shines at dinners, parties and nights out."),
           ("A gift with a spark", "a sweet, magical-feeling scent that makes an elegant present.")],
     faqs=[("What does Femme Magique smell like?", "Like a glass of sparkling raspberry and citrus handed to you in a garden of white flowers, ending in a warm, sweet vanilla and amber glow with a hint of liquorice."),
           ("Is it a heavy fragrance?", "No. The fresh fruity opening and the iris keep it bright and elegant, and the vanilla-amber base adds warmth without feeling cloying."),
           ("Who is it for?", "It is made for women who like a confident, slightly mysterious scent and enjoy sweet, oriental-floral fragrances for evenings and special occasions.")],
     note="EAN 8058045431008 = Superdrug + Perfumes Club UK + Jomashop (100ml EDP). Pyramid: Druni + Ferwer + Trendencias agree (lemon in Druni + Trendencias only). "
          "Oriental family = Druni + Perfumes Club (Superdrug 'oriental-vanilla'). Women = all sources = supplier. Bottle claims single-source (Trendencias) – left out. Brand site / Fragrantica not found.",
     seo_t="Angel Schlesser Femme Magique Eau de Parfum 100ml – Women's Oriental",
     seo_d="Shop Angel Schlesser Femme Magique 100ml Eau de Parfum for women. An oriental floral of raspberry, gardenia, vanilla and amber. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Fruity"], fr=["Oriental", "Floral", "Vanilla"], pname="Femme Magique", **EDP)

# ---------------------------------------------------------------- 7 Angel Schlesser Instinctive Marine EDT 100ml
frag(bc="8058045426790", vendor=AS, title="Angel Schlesser Instinctive Marine Eau de Toilette 100ml", gender="Unisex",
     size="100", price="41.49", qty=5,
     pyr=[("Top", "Marine Accord"), ("Heart", "Lavender"), ("Base", "Tonka Bean")],
     family="Aquatic · Fresh · Aromatic", best_for="Daytime, holidays and the office, spring and summer",
     hook="A salty sea breeze in a bottle – a marine accord softened by clean lavender and warm tonka.",
     opening="Angel Schlesser Instinctive Marine Eau de Toilette 100ml is a fresh unisex aquatic scent from the Les Eaux d'un Instant collection, inspired by waves breaking against the rocks. "
             "It opens with a bracing, salty marine accord that feels like standing on a clifftop above the sea. "
             "Clean, aromatic lavender forms the heart, adding a calm, herbal freshness. "
             "It dries down to tonka bean, whose soft, slightly sweet warmth rounds off the sea air and makes the scent comforting rather than sharp. "
             "As an eau de toilette it is light and easy to reapply through the day.",
     love=[("Pure sea air", "a clean, salty marine opening that instantly feels like a coastal escape."),
           ("Simple and well balanced", "just three notes, so the scent stays clear, fresh and easy to wear."),
           ("For him or her", "a unisex aquatic that suits anyone who loves fresh, clean fragrances."),
           ("Summer-ready", "an easy choice for hot days, holidays and relaxed weekends.")],
     faqs=[("What does Instinctive Marine smell like?", "Like a fresh wind off the sea: salty and bracing at first, then calm herbal lavender, finishing with a soft, warm hint of tonka on the skin."),
           ("Is it a men's or a women's fragrance?", "It is unisex. Its clean marine and lavender notes suit anyone who likes fresh, aquatic scents."),
           ("Is it good for hot weather?", "Yes. As a light, fresh eau de toilette it is ideal for spring and summer, the office and holidays, and you can refresh it easily during the day.")],
     note="Name: supplier 'Instictive' is a typo – official 'Les Eaux d'un Instant Instinctive Marine' (Parfumo, Ferwer text, Perfumes Club, Shop-Apotheke). EAN 8058045426790 = 100ml (Perfumes Club UK, Bol.com, Profumerialady; 150ml = 8058045426806 per Shop-Apotheke). "
          "Pyramid marine / lavender / tonka = Parfumo + Ferwer + Druni + Perfumes Club + Cosmetify. Aquatic-fresh = Parfumo + Ferwer. Gender: supplier Unisex kept (majority unisex; Druni men, Shop-Apotheke women). Wave concept = Druni + Perfumes Club.",
     seo_t="Angel Schlesser Instinctive Marine Eau de Toilette 100ml – Unisex",
     seo_d="Shop Angel Schlesser Instinctive Marine 100ml Eau de Toilette, unisex. A fresh aquatic of sea notes, lavender and tonka. Free UK delivery over £40.",
     of=["Aquatic", "Fresh", "Aromatic"], fr=["Aquatic", "Fresh", "Lavender"], pname="Les Eaux d'un Instant Instinctive Marine", **EDT)

# ---------------------------------------------------------------- 8/9 Angel Schlesser Intimate White Flowers EDT 100ml / 150ml
IWF_PYR = [("Top", "Tiaré Flower (Monoi)"), ("Heart", "Jasmine"), ("Base", "Vanilla")]
IWF_NOTE = ("Pyramid: Ferwer + Cosmetify (tiaré) and Druni + Farma2go + Easycosmetic (monoi = coconut oil with tiaré) agree – tiaré/monoi top, jasmine heart, vanilla base. "
            "Parfumo and Maisondesfragrances give unrelated pyramids – outliers, not used. Les Eaux d'un Instant collection = Ferwer + Farma2go + Easycosmetic. Floral = Ferwer + Druni. "
            "Gender: supplier Unisex kept (Ferwer/Easycosmetic/eBay unisex; Druni/Farma2go/BigBuy women). Perfumer single-source – left out. ")
frag(bc="8058045426707", vendor=AS, title="Angel Schlesser Intimate White Flowers Eau de Toilette 100ml", gender="Unisex",
     size="100", price="31.99", qty=5, pyr=IWF_PYR,
     family="Floral · White Floral · Vanilla", best_for="Sunny days and holidays, spring and summer",
     hook="A tropical white-floral escape – creamy tiaré and jasmine melting into soft vanilla.",
     opening="Angel Schlesser Intimate White Flowers Eau de Toilette 100ml is a unisex floral fragrance from the Les Eaux d'un Instant collection, inspired by a tropical breeze and a shower of white petals on warm skin. "
             "It opens with tiaré flower in its sunny monoi form, creamy and faintly reminiscent of coconut-scented skin. "
             "Jasmine blooms at the heart, adding a luminous, heady white-floral glow. "
             "It settles on vanilla, which gives the flowers a soft, creamy warmth that stays close and comforting. "
             "As an eau de toilette it is light and airy, making it easy to wear on warm days.",
     love=[("A holiday feeling", "creamy tiaré and monoi evoke sun-warmed skin and faraway islands."),
           ("Soft and intimate", "jasmine and vanilla create a gentle floral warmth that feels close and personal."),
           ("Light enough for every day", "an airy eau de toilette for sunny days, weekends and holidays."),
           ("For anyone who loves white flowers", "a floral scent that is made to be shared, with a soft feminine lean.")],
     faqs=[("What does Intimate White Flowers smell like?", "Like a summer evening on a tropical island: creamy tiaré blossom with a hint of monoi, luminous jasmine, and a soft vanilla finish on warm skin."),
           ("Is it a unisex fragrance?", "It is sold as unisex, though its creamy white-floral character has a softer, feminine lean that appeals most to lovers of floral scents."),
           ("When is the best time to wear it?", "It is at its best in spring and summer, on holiday and on sunny days, when its light, tropical florals feel most natural.")],
     note=IWF_NOTE + "100ml EAN link weak: Farma2go code CD_8058045426707 and BigBuy SKU on 100ml pages (not labelled EAN).",
     seo_t="Angel Schlesser Intimate White Flowers Eau de Toilette 100ml – Unisex",
     seo_d="Shop Angel Schlesser Intimate White Flowers 100ml Eau de Toilette, unisex. A tropical floral of tiaré, jasmine and vanilla. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral", "Jasmine", "Vanilla"], pname="Les Eaux d'un Instant Intimate White Flowers", **EDT)

frag(bc="8058045426714", vendor=AS, title="Angel Schlesser Intimate White Flowers Eau de Toilette 150ml", gender="Unisex",
     size="150", price="35.99", qty=5, pyr=IWF_PYR, volume="150ml / 5.1 fl oz",
     family="Floral · Tropical · Vanilla", best_for="Generous everyday wear, warm weather and holidays",
     hook="Sunshine and soft petals in a generous 150ml – tiaré, jasmine and creamy vanilla.",
     opening="Angel Schlesser Intimate White Flowers Eau de Toilette 150ml is the large-size bottle of this unisex floral from the Les Eaux d'un Instant collection, ideal if you love to spray freely. "
             "The scent begins with sun-kissed tiaré flower, the blossom behind monoi, with its creamy, coconut-like softness. "
             "At its heart, radiant jasmine adds a bright white-floral bloom. "
             "Vanilla then wraps everything in a smooth, gently sweet warmth that lingers softly on the skin. "
             "Light and airy as an eau de toilette, it is made for spraying generously after a shower or before heading out into the sun.",
     love=[("More to enjoy", "the 150ml bottle means you can spray generously all summer long."),
           ("Tropical and relaxing", "tiaré and vanilla bring a laid-back, island-holiday mood to every day."),
           ("Clean, soft florals", "jasmine keeps the scent luminous and fresh rather than heavy."),
           ("Great value", "a large-size bottle of a designer floral at an easy price.")],
     faqs=[("Is the 150ml the same scent as the 100ml?", "Yes. It is the same Intimate White Flowers eau de toilette, simply in a larger bottle for those who wear it often."),
           ("What does it smell like on the skin?", "Soft and sunny: creamy tiaré with a hint of monoi, a bright touch of jasmine, then a smooth vanilla warmth that stays close to the skin."),
           ("How long does it last?", "As an eau de toilette it is light and airy, with moderate staying power, so it is easy to top up during the day – which the large bottle makes easy.")],
     note=IWF_NOTE + "150ml exists with UPC 8058045426714 = eBay item 278435302255; Cosmetify, Maquilleo and Amazon list 150ml. Same scent assumed from shared name + Cosmetify 150ml notes.",
     seo_t="Angel Schlesser Intimate White Flowers Eau de Toilette 150ml – Unisex",
     seo_d="Shop Angel Schlesser Intimate White Flowers 150ml Eau de Toilette, unisex. Sunny tiaré, jasmine and vanilla in a big bottle. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral", "Jasmine", "Vanilla"], pname="Les Eaux d'un Instant Intimate White Flowers", **EDT)

# ---------------------------------------------------------------- 10 Angel Schlesser Absolu Sublime Rose EDP 100ml
frag(bc="8058045426998", vendor=AS, title="Angel Schlesser Les Eaux d'un Instant Absolu Sublime Rose Eau de Parfum 100ml", gender="Unisex",
     size="100", price="41.49", qty=2,
     pyr=[("Top", "Cypress"), ("Heart", "Rose"), ("Base", "Saffron")],
     family="Floral · Woody · Oriental", best_for="Evenings and special occasions, autumn and winter",
     hook="An opulent spiced rose – fresh cypress, velvety rose petals and a warm glow of saffron.",
     opening="Angel Schlesser Les Eaux d'un Instant Absolu Sublime Rose Eau de Parfum 100ml is a unisex floral-woody fragrance from the Absolu eau de parfum line of the Les Eaux d'un Instant collection. "
             "It opens with green, resinous cypress that gives the rose a crisp, woody frame. "
             "The heart is a deep, velvety rose, lush and full-bodied. "
             "Saffron warms the base with a golden, gently spicy glow that makes the rose feel opulent and sensual. "
             "As an eau de parfum it wears with depth and good staying power, leaving a warm rose trail.",
     love=[("A rose with depth", "cypress and saffron turn a classic rose into something rich and modern."),
           ("Minimalist elegance", "just three carefully chosen notes, presented in a clean, elegant bottle."),
           ("Made to be shared", "a unisex rose that suits anyone drawn to warm, spiced florals."),
           ("Evening-worthy", "its warm saffron finish feels luxurious for dinners and special occasions.")],
     faqs=[("What does Sublime Rose smell like?", "Like rose petals scattered across a sun-warmed wooden floor: a fresh green hint of cypress, then a velvety rose, settling into a warm, golden saffron glow."),
           ("What does 'Absolu' mean in this collection?", "The Absolu fragrances are the eau de parfum range within Angel Schlesser's Les Eaux d'un Instant collection, which includes scents such as Sensual Patchouli and Opulent Vanilla."),
           ("Can men wear it?", "Yes. It is a unisex fragrance, and the cypress and saffron give the rose a woody, spicy edge that works beautifully on men as well as women.")],
     note="EAN 8058045426998 = Jomashop + eBay UPC + Klinq SKU (100ml EDP, unisex). Official name 'Les Eaux d'un Instant Absolu Sublime Rose' (Notino UK, Jomashop). "
          "Pyramid cypress / rose / saffron = Notino UK + Ferwer + Klinq. Family floral-woody (Notino), oriental-floral (Ferwer). Absolu line incl. Sensual Patchouli, Opulent Vanilla = Notino + Parfumo. Unisex = all sources = supplier.",
     seo_t="Angel Schlesser Absolu Sublime Rose Eau de Parfum 100ml – Unisex",
     seo_d="Shop Angel Schlesser Absolu Sublime Rose 100ml Eau de Parfum, unisex. An opulent floral woody of cypress, rose and saffron. Free UK delivery over £40.",
     of=["Floral", "Woody", "Oriental"], fr=["Rose", "Woody", "Spicy"], pname="Les Eaux d'un Instant Absolu Sublime Rose", **EDP)

write_outputs()
