import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d10"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDC = dict(conc="Eau De Cologne", concl="Eau de Cologne", abbr="EDC")
DS, ES, EA, ET, ETR = "DSquared²", "Elie Saab", "Elizabeth Arden", "Elizabeth Taylor", "Ellen Tracy"
ET_GEN = ("Ellen Tracy publishes no full notes pyramid for this scent and UK retailers give only short or conflicting scent descriptions, "
          "so notes are kept general (needs-review: confirm the pyramid before going live).")

# ---------------------------------------------------------------- 1 Red Wood gift set
frag(bc="8011003862740", vendor=DS, title="DSquared² Red Wood Eau de Toilette 100ml Gift Set with 150ml Body Lotion", gender="Women", size="100", price="41.49", qty=5,
     pyr=[("Top", "Pink Pepper, Cranberry"), ("Heart", "Lychee, Rose, Magnolia"), ("Base", "Musk, Cedarwood, Amber Woods")],
     family="Fruity · Woody · Floral", best_for="Daytime, weekends and casual evenings – spring and summer, and Christmas or birthday gifting",
     hook="A juicy, confident fruity-woody duo – tangy cranberry and pink pepper, a lychee-rose heart and soft musky woods, with a matching body lotion.",
     opening="The DSquared² Red Wood Gift Set for women pairs a 100ml Red Wood Eau de Toilette spray with a 150ml Red Wood body lotion, so the scent can be layered from skin to spray. "
             "The fragrance starts with a sparkling, slightly tart burst of cranberry sharpened by pink pepper. "
             "Lychee then brings a juicy sweetness to a floral heart of rose and magnolia. "
             "The 'Wood' of the name arrives in the dry-down, where cedarwood, amber woods and soft musk give the red fruits a warm, sensual backbone. "
             "Smoothing on the lotion first helps the light eau de toilette feel fuller and stay close to the skin for longer.",
     extra_blocks=[("What's Inside", ul(["DSquared² Red Wood Eau de Toilette spray, 100ml", "DSquared² Red Wood body lotion, 150ml"]))],
     love=[("Two-step layering", "the perfumed body lotion and the eau de toilette share the same scent for a richer, more lasting veil."),
           ("Full-size bottle", "a 100ml eau de toilette, not a travel spray, plus a generous 150ml lotion."),
           ("Fruit with an edge", "pink pepper and woods stop the cranberry and lychee from ever feeling sugary."),
           ("Ready to wrap", "a boxed two-piece set that makes an easy present for a fan of fresh, fruity scents.")],
     faqs=[("What is included in the Red Wood Gift Set?", "A 100ml DSquared² Red Wood Eau de Toilette spray and a 150ml Red Wood body lotion."),
           ("How should I use the lotion and the fragrance together?", "Apply the body lotion after showering while the skin is still slightly damp, then spray the eau de toilette on pulse points on top of it for a softer, longer-lasting trail."),
           ("Is Red Wood a sweet fragrance?", "It is fruity rather than sugary: cranberry and lychee are balanced by spicy pink pepper and a woody, musky base, so it feels fresh and grown-up.")],
     note="EAN 8011003862740 = ecosmetics (Red Wood Gift Set 2pc: EDT 3.4oz + body lotion 5.07oz; EAN in image filename); Cosmetify lists 'Red Wood Gift Set 100ml EDT + 150ml Body Lotion'. "
          "Notes = Escentual + Superdrug (pink pepper, cranberry / lychee, rose, magnolia / musk, cedarwood, amber woods); Cosmetify puts lychee in top. Fruity-woody = Escentual + Superdrug. "
          "Women = supplier + sources. Bottle details (Escentual only) and launch year left out. No safety alerts seen.",
     seo_t="DSquared² Red Wood Eau de Toilette 100ml Gift Set – Women's Fruity",
     seo_d="Shop the DSquared² Red Wood gift set for women: 100ml Eau de Toilette and 150ml body lotion. Fruity-woody with cranberry, lychee, rose and cedarwood.",
     of=["Fruity", "Woody", "Floral"], fr=["Fruity", "Floral", "Woody", "Rose"], pname="Red Wood Eau de Toilette Gift Set",
     volume="100ml / 3.4 fl oz Eau de Toilette + 150ml Body Lotion", **EDT)

# ---------------------------------------------------------------- 2 Girl of Now Shine 90ml
frag(bc="7640233340257", vendor=ES, title="Elie Saab Girl of Now Shine Eau de Parfum 90ml", gender="Women", size="90", price="56.99", qty=1,
     pyr=[("Top", "Pistachio, Pineapple, Mandarin Orange"), ("Heart", "Orange Blossom, Jasmine, Ylang-Ylang"), ("Base", "Vanilla, Iris, Patchouli")],
     family="Floral · Gourmand · Fruity", best_for="Daytime, brunches and summer evenings – spring and summer especially",
     hook="A sunny, nutty-sweet floral – roasted pistachio and pineapple over orange blossom and jasmine, warmed by vanilla and iris.",
     opening="Elie Saab Girl of Now Shine Eau de Parfum 90ml is a radiant women's fragrance that gives the Girl of Now signature a brighter, warmer glow. "
             "It opens with a playful contrast of creamy pistachio and juicy pineapple, lifted by mandarin orange. "
             "The heart turns luminous and floral with orange blossom, jasmine and ylang-ylang. "
             "Vanilla, powdery iris and patchouli form a smooth, gently gourmand base – which is where the 'Shine' comes through, the sweetness glowing on the skin rather than feeling heavy. "
             "As an eau de parfum, it wears with a comfortable, lasting presence.",
     love=[("Gourmand with sunshine", "nutty pistachio and tropical fruit make the floral heart feel light-hearted and modern."),
           ("Generous 90ml", "the largest size, ideal if Shine is your everyday signature."),
           ("A beautiful bottle", "the textured Girl of Now glass flacon is finished with a golden cap."),
           ("Gift-worthy", "a feminine, crowd-pleasing scent that suits anyone who loves sweet florals.")],
     faqs=[("How is Shine different from the original Girl of Now?", "Shine is a brighter, warmer take on Girl of Now: pineapple and mandarin give it a sunnier, fruitier opening, while pistachio and vanilla keep it soft and creamy."),
           ("Is Girl of Now Shine very sweet?", "It is sweet but balanced: orange blossom and jasmine keep it floral, and iris and patchouli give the vanilla base a soft, powdery depth."),
           ("Is it suitable for the office?", "Yes. Its warm, luminous character is easy to wear in the daytime; one or two sprays are enough for a close, polished trail.")],
     note="EAN 7640233340257: web search for the EAN returns only Girl of Now Shine EDP 90ml listings (Kruidvat, Lookfantastic, Galaxus, Justmylook, Perfumes Club); EAN not printed on a page read. "
          "Notes = Escentual + Justmylook agree on pistachio, pineapple, mandarin / orange blossom, jasmine, ylang-ylang / vanilla, iris, patchouli; almond (JML) and ormond flower (Escentual, Next) and pear (Escentual/Next prose) left out. "
          "Family: Next 'powdery gourmand', Escentual 'white floral', JML 'floral oriental'. Textured glass bottle + gold cap = Escentual + JML. Perfumers only on Escentual – left out. 'Brighter, warmer take on the original' = Justmylook. "
          "Existing 50ml Shine listing is a different size (not a duplicate). Women = supplier + sources.",
     seo_t="Elie Saab Girl of Now Shine Eau de Parfum 90ml – Women's Floral",
     seo_d="Shop Elie Saab Girl of Now Shine 90ml Eau de Parfum for women. A radiant floral gourmand with roasted pistachio, pineapple, jasmine and warm vanilla.",
     of=["Floral", "Gourmand", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Vanilla"], pname="Girl of Now Shine Eau de Parfum")

# ---------------------------------------------------------------- 3 Green Tea Citron Freesia 100ml
frag(bc="0085805254476", vendor=EA, title="Elizabeth Arden Green Tea Citron Freesia Eau de Toilette 100ml", gender="Unisex", size="100", price="19.49", qty=1,
     pyr=[("Top", "Green Tea, Bergamot, Mandarin, Lemongrass"), ("Heart", "Freesia, Reseda, Cyclamen, Jasmine Sambac, Black Pepper"), ("Base", "Maté, Birch, Musk")],
     family="Citrus · Floral · Fresh", best_for="Everyday wear, warm days and after the gym – spring and summer especially",
     hook="A zesty, energising citrus floral – green tea and bergamot, a breezy freesia heart with a pinch of black pepper, and a clean musky finish.",
     opening="Elizabeth Arden Green Tea Citron Freesia Eau de Toilette 100ml is a fresh, uplifting unisex fragrance from the Green Tea collection. "
             "It opens with the collection's signature green tea, brightened by bergamot, mandarin and lemongrass – the 'citron' of the name, sparkling and juicy. "
             "Freesia leads the heart with reseda, cyclamen and jasmine sambac, while black pepper adds a subtle, crackling spice. "
             "The dry-down is soft and clean, with maté, birch and musk. "
             "As an eau de toilette, it is light and easy to reapply whenever you want a lift.",
     love=[("Instant pick-me-up", "bright citrus and green tea feel invigorating from the first spray."),
           ("Not just citrus", "freesia and a hint of black pepper give it more character than a simple splash."),
           ("Easy to share", "a clean, airy scent that works for anyone who likes fresh fragrances."),
           ("Layer it", "pair it with other Green Tea collection scents or body creams for your own blend.")],
     faqs=[("What does Green Tea Citron Freesia smell like?", "Fresh and sparkling: green tea and citrus first, then a light, airy freesia bouquet with a peppery twist, finishing on soft woods and clean musk."),
           ("How is it different from the original Green Tea?", "It keeps the green tea signature but leans brighter and more floral, with lemongrass and mandarin up top and freesia at the heart."),
           ("Can it be worn by men and women?", "Yes. It is listed here as unisex, and its citrus-and-tea freshness is easy for anyone to wear, although some retailers file it under women's fragrances.")],
     note="EAN 0085805254476 = elizabetharden.co.uk (EAN 85805254476, 100ml) + Tendance Parfums (EAN in image filename). "
          "Notes = EA UK + FragranceNet (+ Tendance for top/heart/base minus lemongrass); cyclamen = Tendance + FragranceNet (not on EA UK). "
          "Citrus floral = EA UK; citrus = Tendance; citrus aromatic = FragranceNet. Vegan/upcycled claims (EA only) and 2023 launch (FragranceNet only) left out. "
          "Gender kept Unisex (supplier); EA UK names no gender, FragranceNet calls it unisex, Tendance/Myer file it as women's.",
     seo_t="Elizabeth Arden Green Tea Citron Freesia Eau de Toilette 100ml Unisex",
     seo_d="Shop Elizabeth Arden Green Tea Citron Freesia 100ml Eau de Toilette, unisex. A zesty, energising citrus floral with green tea, bergamot and freesia.",
     of=["Citrus", "Floral", "Fresh"], fr=["Citrus", "Floral", "Fresh"], pname="Green Tea Citron Freesia Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Splendor EDP 125ml
frag(bc="0085805120900", vendor=EA, title="Elizabeth Arden Splendor Eau de Parfum 125ml", gender="Women", size="125", price="21.99", qty=1,
     pyr=[("Top", "Bergamot, Wisteria, Freesia, Sweet Pea"), ("Heart", "Magnolia, Tea Rose, Orchid, Jasmine, Lily of the Valley"), ("Base", "Sandalwood, Amber, Musk, Rosewood")],
     family="Floral · Oriental", best_for="Special occasions and elegant evenings, as well as everyday wear – all year round",
     hook="A soft, graceful bouquet – sweet pea and wisteria, a heart of magnolia and tea rose, and a warm sandalwood-amber glow.",
     opening="Elizabeth Arden Splendor Eau de Parfum 125ml is a refined floral fragrance for women, first launched in 1998. "
             "It opens light and airy with bergamot, wisteria, freesia and delicate sweet pea. "
             "The heart is a generous floral arrangement of magnolia, tea rose, orchid, jasmine and lily of the valley. "
             "Beneath the flowers, sandalwood, amber, musk and rosewood add a smooth, gently oriental warmth that lets the bouquet linger. "
             "The eau de parfum strength gives it a lasting, polished presence.",
     love=[("Classic femininity", "a gentle, cheerful floral that feels elegant without being heavy."),
           ("Warmth underneath", "amber and woods give the flowers depth, so it moves easily from day to evening."),
           ("Large 125ml bottle", "plenty of fragrance for everyday use at a very approachable price."),
           ("A thoughtful gift", "a timeless choice for someone who loves soft, romantic florals.")],
     faqs=[("What does Splendor smell like?", "Light and floral at first with sweet pea and wisteria, then a full bouquet of magnolia, rose and jasmine, settling into a soft, warm base of sandalwood and amber."),
           ("Is Splendor a day or evening fragrance?", "Both. The airy floral opening suits daytime, while the warm amber-wood base makes it elegant enough for evenings and special occasions."),
           ("Is this the original Splendor?", "Yes. This is Elizabeth Arden Splendor Eau de Parfum, the women's floral first released in 1998, in the 125ml spray.")],
     note="EAN 0085805120900 = Superdrug (Splendor EDP 125ml) + Carrefour UAE (product ID 85805120900, EDP 125ml). "
          "Notes = Escentual + Mighty Ape majority (bergamot, wisteria, freesia, sweet pea / magnolia, tea rose, orchid, jasmine, lily of the valley / sandalwood, amber, musk, rosewood); "
          "Superdrug gives a shorter pyramid (sweet pea, water lily, freesia / magnolia, champagne, musk / amber, rosewood, sandalwood) – majority used. "
          "Oriental floral = Superdrug + Mighty Ape; floral = Escentual. 1998 = Superdrug + Mighty Ape. Superdrug shows it unavailable online. Women = supplier + sources.",
     seo_t="Elizabeth Arden Splendor Eau de Parfum 125ml – Women's Floral",
     seo_d="Shop Elizabeth Arden Splendor 125ml Eau de Parfum for women. A soft, elegant floral oriental with sweet pea, magnolia, tea rose and warm sandalwood.",
     of=["Floral", "Oriental"], fr=["Floral", "Rose", "Jasmine", "Sandalwood"], pname="Splendor Eau de Parfum")

# ---------------------------------------------------------------- 5 Passion for Men EDC 118ml
frag(bc="0719346125536", vendor=ET, title="Elizabeth Taylor Passion for Men Eau de Cologne 118ml", gender="Men", size="118", price="23.49", qty=5,
     pyr=[("Top", "Lavender, Bergamot, Orange, Lemon, Neroli, Galbanum"),
          ("Heart", "Cinnamon, Nutmeg, Carnation, Jasmine, Geranium, Patchouli, Cedar, Sandalwood"),
          ("Base", "Amber, Vanilla, Tonka Bean, Benzoin, Oakmoss, Musk, Vetiver")],
     family="Oriental · Woody · Spicy", best_for="Evenings, formal dinners and special occasions – autumn and winter especially",
     hook="A warm, spicy classic for men – citrus and lavender, a heart of cinnamon and nutmeg over woods, and a rich amber-vanilla base.",
     opening="Elizabeth Taylor Passion for Men Eau de Cologne 118ml is the masculine companion to the famous Passion, a warm oriental-woody fragrance for men. "
             "It opens with bright citrus – bergamot, orange, lemon and neroli – given an aromatic edge by lavender and green galbanum. "
             "The heart is where the passion shows: cinnamon, nutmeg and carnation bring heat and spice, wrapped in patchouli, cedar and sandalwood. "
             "It dries down to a rich, resinous base of amber, vanilla, tonka bean and benzoin, grounded by oakmoss, musk and vetiver. "
             "Despite the lighter cologne concentration, its depth makes it best suited to cooler days and evenings.",
     love=[("Old-school charm", "a confident, traditional men's oriental with real warmth and character."),
           ("Spice and woods", "cinnamon and nutmeg over sandalwood and cedar give it a smouldering, grown-up feel."),
           ("Big 118ml bottle", "a generous size that makes it great value as an evening signature."),
           ("Gift for a classic gent", "ideal for someone who prefers rich, spicy fragrances to fresh, sporty ones.")],
     faqs=[("Is this the same as the women's Passion?", "No. Passion for Men is a separate men's fragrance: it shares the warm, spicy spirit of the women's Passion but is built on citrus, lavender, spice and woods."),
           ("What does Passion for Men smell like?", "Bright citrus and lavender at first, then warm cinnamon and nutmeg over woods, finishing with a sweet, ambery vanilla and oakmoss base."),
           ("When is the best time to wear it?", "Its warm, spicy character shines on autumn and winter evenings, at dinners and on special occasions.")],
     note="EAN 0719346125536 = eBay UK product page (GTIN/UPC 0719346125536, Elizabeth Taylor Passion for Men Cologne Spray 118ml EDC). Supplier name 'Passion EDC 118ml' = Passion for Men (men's EDC); titled 'Passion for Men' per Superdrug/eBay/Perfumania. "
          "Notes = Perfumania + FragranceX notes section (identical lists, trimmed: balsam fir, styrax, fruity notes left out); FragranceX attribute table gives a different list; Superdrug confirms only general citrus/aromatic, spicy, smoky woods, amber/wood. "
          "Oriental-woody = Superdrug; warm & spicy oriental = Perfumania; woody amber = FragranceX. Launch year (FragranceX 1989 only) left out. Existing ET Passion 74ml EDT is the women's fragrance (not a duplicate). Men = supplier + sources.",
     seo_t="Elizabeth Taylor Passion for Men Eau de Cologne 118ml – Men's Spicy",
     seo_d="Shop Elizabeth Taylor Passion for Men 118ml Eau de Cologne. A warm, spicy oriental-woody scent with lavender, cinnamon, sandalwood and amber.",
     of=["Oriental", "Woody", "Spicy"], fr=["Spicy", "Woody", "Lavender", "Oriental"], pname="Passion for Men Eau de Cologne",
     volume="118ml / 4 fl oz", **EDC)

# ---------------------------------------------------------------- 6 Ellen Tracy Candy Apple
frag(bc="0849017016723", vendor=ETR, title="Ellen Tracy Candy Apple Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1, pyr=[],
     family="Fruity · Sweet", best_for="Everyday wear, weekends and casual days out – autumn and winter especially",
     hook="A playful, sweet fruity fragrance inspired by the classic red candy apple.",
     opening="Ellen Tracy Candy Apple Eau de Parfum 100ml is a sweet, fun-loving fragrance for women, inspired by the glossy red candy apple of fairgrounds and bonfire nights. "
             "It is a fruity scent with a sugary, treat-like character that opens bright and sweet, then softens into a smoother, warmer finish on the skin. "
             "The name sets the mood: crisp fruit with a candied sweetness, made for easy, cheerful everyday wear. "
             "As an eau de parfum, it has a comfortable, lasting presence.",
     love=[("Feel-good sweetness", "a cheerful fruity scent that is simply fun to wear."),
           ("Easy everyday wear", "uncomplicated and approachable, from errands to evenings in."),
           ("Generous 100ml", "a full-size eau de parfum at a very friendly price."),
           ("Stocking-filler star", "a sweet, budget-friendly present for anyone with a sweet tooth.")],
     faqs=[("Does Candy Apple smell like real apples?", "It is designed around the idea of a candy apple, so expect fruit wrapped in a sweet, sugary character rather than the sharp scent of a fresh green apple."),
           ("Is Candy Apple suitable for daytime?", "Yes. It is made for relaxed everyday wear; a couple of sprays give a sweet, friendly trail."),
           ("Who would enjoy this fragrance?", "Anyone who loves sweet, fruity and gourmand-style perfumes – it is a fun choice for younger wearers too.")],
     note="EAN 0849017016723 not confirmed on any page (Flannels lists Ellen Tracy Candy Apple EDP 100ml but would not load). 100ml EDP women's = Cosmetify + Flannels title. "
          "Only Cosmetify gives notes (red apple, vanilla / berries, caramel / amber, musk) – single source, so not listed. Fruity gourmand = Cosmetify. " + ET_GEN,
     seo_t="Ellen Tracy Candy Apple Eau de Parfum 100ml – Women's Fruity",
     seo_d="Shop Ellen Tracy Candy Apple 100ml Eau de Parfum for women. A playful, sweet fruity fragrance inspired by the classic, glossy red candy apple.",
     of=["Fruity"], fr=["Fruity"], pname="Candy Apple Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 7 Dream Florals Pink Daisy
frag(bc="0849017015399", vendor=ETR, title="Ellen Tracy Dream Florals Pink Daisy Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1, pyr=[],
     family="Floral · Fresh", best_for="Daytime, spring outings and everyday wear – spring and summer especially",
     hook="A soft, luminous floral inspired by pink daisies in a spring garden.",
     opening="Ellen Tracy Dream Florals Pink Daisy Eau de Parfum 100ml is a delicate, feminine fragrance for women from the Dream Florals collection, where each scent is inspired by a single flower. "
             "Pink Daisy captures the light, sunny mood of a spring garden: a gentle, luminous bouquet with a fresh, airy feel. "
             "It is soft and approachable rather than heady, the kind of easy floral you can wear every day. "
             "As an eau de parfum, it stays with you comfortably through the day.",
     love=[("Spring in a bottle", "a fresh, gentle floral that feels bright and optimistic."),
           ("Never overpowering", "soft enough for the office, school run or a lunch with friends."),
           ("Layer-friendly", "works well alongside body lotions and other light fragrances."),
           ("Sweet little gift", "an affordable treat for anyone who loves pretty florals.")],
     faqs=[("What is the Dream Florals collection?", "A range of Ellen Tracy eau de parfums each inspired by one flower – including Pink Daisy, Purple Rose and Red Dahlia."),
           ("Is Pink Daisy a strong fragrance?", "No. It is a soft, luminous floral designed for everyday wear, so it sits close and feels gentle."),
           ("Is it a good choice for spring and summer?", "Yes. Its fresh, garden-inspired character is perfect for warmer days and daytime wear.")],
     note="EAN 0849017015399 not confirmed on any page. 100ml EDP = Superdrug (mp-00452924, 'delicate, luminous bouquet', no notes) + Cosmetify ('fruity, floral, fresh, musk'; spring-garden inspired). "
          "Superdrug Pink Daisy gift set lists peony, jasmine, powdery vanilla – single source, not listed. " + ET_GEN,
     seo_t="Ellen Tracy Dream Florals Pink Daisy Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy Dream Florals Pink Daisy 100ml Eau de Parfum for women. A soft, luminous floral inspired by pink daisies in a spring garden.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Dream Florals Pink Daisy Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 8 Dream Florals Purple Rose
frag(bc="0849017015382", vendor=ETR, title="Ellen Tracy Dream Florals Purple Rose Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1, pyr=[],
     family="Floral · Fruity", best_for="Date nights, dinners and everyday romance – all year round",
     hook="A romantic rose fragrance with a fresh, fruity lift and a soft, warm finish.",
     opening="Ellen Tracy Dream Florals Purple Rose Eau de Parfum 100ml is a romantic floral fragrance for women from the Dream Florals collection. "
             "True to its name, rose is the star: freshly picked petals given a bright, fruity lift at the start. "
             "As it settles, the rose turns softer and warmer, leaving a gentle, lasting trail on the skin. "
             "It is easy to wear from day into evening, and the eau de parfum strength gives it good staying power.",
     love=[("Rose, made modern", "a fresh, fruity twist keeps the rose youthful rather than old-fashioned."),
           ("Day-to-night", "romantic enough for a date, gentle enough for the office."),
           ("Full 100ml", "a generous bottle of eau de parfum at a friendly price."),
           ("For rose lovers", "an easy gift for anyone whose favourite flower is the rose.")],
     faqs=[("Is Purple Rose a classic rose perfume?", "It is rose-led but not old-fashioned: the rose is brightened with fruit and finished softly, giving it a modern, romantic feel."),
           ("When should I wear Purple Rose?", "It suits day and evening, and its romantic character makes it a nice choice for dates and dinners."),
           ("How does it compare with Red Dahlia?", "Both are Dream Florals eau de parfums; Purple Rose centres on rose, while Red Dahlia is built around a bolder dahlia-led floral heart.")],
     note="EAN 0849017015382 = The Perfume Spot (UPC 849017015382, Dream Florals Purple 3.4oz EDP women). 100ml EDP women = TJ Hughes + Perfume Spot. "
          "Notes conflict: TJ Hughes (bergamot, pear, blackcurrant / purple rose, jasmine, peony / musk, sandalwood, vanilla) vs Perfume Spot ('fresh picked roses with juicy raspberries, warm caramel finish'); only rose + fruity opening agree. " + ET_GEN,
     seo_t="Ellen Tracy Dream Florals Purple Rose Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy Dream Florals Purple Rose 100ml Eau de Parfum for women. A romantic rose fragrance with a fresh, fruity lift and a soft finish.",
     of=["Floral", "Fruity"], fr=["Rose", "Floral", "Fruity"], pname="Dream Florals Purple Rose Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 9 Dream Florals Red Dahlia EDP
frag(bc="0849017015375", vendor=ETR, title="Ellen Tracy Dream Florals Red Dahlia Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1, pyr=[],
     family="Floral", best_for="Day or evening, from the office to nights out – autumn and winter especially",
     hook="A bold, modern floral inspired by the rich red dahlia.",
     opening="Ellen Tracy Dream Florals Red Dahlia Eau de Parfum 100ml is a confident floral fragrance for women from the Dream Florals collection. "
             "Inspired by the deep red dahlia, it opens bright and lively before developing a richer, fuller floral heart. "
             "It settles into a smooth, warm finish that gives the flowers a little depth and charm. "
             "As an eau de parfum, it is made to last from day into evening.",
     love=[("Bolder than most florals", "a richer, more striking bouquet for women who like a scent to be noticed."),
           ("Warm and charming", "a smooth, warm finish keeps it cosy on cooler days."),
           ("Day to night", "versatile enough for work and evenings out."),
           ("Great value", "a full 100ml eau de parfum at an easy price.")],
     faqs=[("What kind of fragrance is Red Dahlia?", "A bold, modern floral: bright at first, with a fuller floral heart and a smooth, warm finish."),
           ("Is Red Dahlia also available as a gift set?", "Yes, Ellen Tracy also offers a Red Dahlia set pairing the eau de parfum with a matching body lotion; this listing is the eau de parfum on its own."),
           ("Is it suitable for evening wear?", "Yes. Its richer floral character works well in the evening, while staying wearable enough for the daytime.")],
     note="EAN 0849017015375 not confirmed on any page. 100ml EDP women = TJ Hughes (SKU 6040079) + Cosmetify listing. "
          "Only TJ Hughes gives notes (red berries, bergamot, pear / red dahlia, jasmine, peony / musk, sandalwood, vanilla) – single source (and its Purple Rose notes conflict with another retailer), so not listed. "
          "'Bold, modern floral … smooth, warm base' = TJ Hughes; 'warm and charming' = Cosmetify (gift set). " + ET_GEN,
     seo_t="Ellen Tracy Dream Florals Red Dahlia Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy Dream Florals Red Dahlia 100ml Eau de Parfum for women. A bold, modern floral inspired by the rich red dahlia, for day or night.",
     of=["Floral"], fr=["Floral"], pname="Dream Florals Red Dahlia Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 10 Red Dahlia gift set
frag(bc="0849017015405", vendor=ETR, title="Ellen Tracy Dream Florals Red Dahlia Eau de Parfum 100ml Gift Set with 100ml Body Lotion", gender="Women", size="100", price="24.49", qty=1, pyr=[],
     family="Floral", best_for="Christmas, birthdays and treating yourself – day or evening wear",
     hook="A ready-to-give red dahlia floral duo: eau de parfum plus matching body lotion for layering.",
     opening="The Ellen Tracy Dream Florals Red Dahlia Gift Set for women brings together a 100ml Red Dahlia Eau de Parfum spray and a 100ml body lotion in the same scent, presented in a gift box. "
             "The fragrance is a warm, charming floral inspired by the red dahlia, moving easily from day to night. "
             "Using the lotion first moisturises the skin and gives the perfume something to cling to, so the scent feels softer, fuller and longer-lasting. "
             "It is a simple, complete fragrance ritual in one box.",
     extra_blocks=[("What's Inside", ul(["Ellen Tracy Dream Florals Red Dahlia Eau de Parfum spray, 100ml", "Ellen Tracy Dream Florals Red Dahlia body lotion, 100ml"]))],
     love=[("Layer for longevity", "lotion and perfume share the same scent, building a longer-lasting trail."),
           ("Full-size duo", "a 100ml eau de parfum plus a 100ml lotion – not minis."),
           ("Gift-boxed", "arrives ready to give, with no wrapping stress."),
           ("Budget-friendly present", "a generous floral set at a very approachable price.")],
     faqs=[("What is in the Red Dahlia Gift Set?", "A 100ml Ellen Tracy Dream Florals Red Dahlia Eau de Parfum spray and a 100ml Red Dahlia body lotion."),
           ("How do I get the most from the set?", "Massage the body lotion into clean skin, then spray the eau de parfum on pulse points; layering helps the fragrance last longer."),
           ("Who is this set a good gift for?", "Anyone who enjoys warm, feminine florals – it makes an easy Christmas, birthday or thank-you present.")],
     note="EAN 0849017015405 not confirmed on any page (Flannels 'Dream Florals Red Dahlia 2 piece set' would not load). Contents 100ml EDP + 100ml body lotion = Superdrug (mp-00452702, photobox) + Cosmetify. "
          "Scent: Cosmetify 'citrus, floral, oriental; warm and charming, day-to-night'; no notes pyramid found in 2 sources. " + ET_GEN,
     seo_t="Ellen Tracy Dream Florals Red Dahlia Eau de Parfum 100ml Gift Set",
     seo_d="Shop the Ellen Tracy Dream Florals Red Dahlia gift set for women: 100ml Eau de Parfum and 100ml body lotion. A warm floral. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral"], pname="Dream Florals Red Dahlia Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 100ml Body Lotion", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
