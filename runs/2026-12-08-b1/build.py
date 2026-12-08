import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))

MIST_HOW = ("How to Use", ul(["Hold the bottle about 15–20cm away and mist over clean, dry skin.",
                              "Use it after a shower for a light all-over scent, and top up whenever you want a refresh.",
                              "Avoid the eyes and any broken or irritated skin. Contains alcohol: keep away from flames."]))
MIST = ("body-mist", GPC["fragrance"])
def mmf(of, fr): return {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": of, "fragrance": fr}
VOL = "250ml / 8.4 fl oz"

# 1 DKNY Be Delicious Bay Breeze Body Mist 250ml
item("0085715950703", "DKNY Be Delicious Bay Breeze Body Mist 250ml", "DKNY", "Women", "19.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Aromatic", "Fruity", "Citrus"], ["Citrus", "Fruity", "Fresh"]),
     ["DKNY", "Women", "Bath & Body", "Body Mist", "Be Delicious", "Pool Party", "Aromatic Fruity"],
     ("DKNY Be Delicious Bay Breeze Body Mist 250ml – Women's Aromatic Fruity",
      "Shop DKNY Be Delicious Bay Breeze Body Mist 250ml for women. A breezy aromatic fruity mist with mandarin, juniper, apricot and raspberry. Free UK delivery."),
     "Like a sea breeze on a summer afternoon – zesty mandarin and juniper, a soft swirl of apricot and lily of the valley, and a juicy raspberry finish.",
     "DKNY Be Delicious Bay Breeze Body Mist 250ml is a women's body mist from the limited-edition Be Delicious Pool Party collection. "
     "It opens bright and airy with mandarin and bergamot sharpened by a crisp, gin-like touch of juniper berry, "
     "then softens into a heart of velvety apricot and delicate lily of the valley. "
     "As it settles, ripe raspberry and a light hint of sandalwood keep the scent fruity and relaxed rather than sweet. "
     "The mist format makes it easy to spritz generously on warm days and refresh whenever you like.",
     [notes(("Top", "Mandarin, Bergamot, Juniper Berry"), ("Heart", "Lily of the Valley, Apricot"), ("Base", "Raspberry")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Bay Breeze (Pool Party collection)"), ("Product Type", "Body mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Fruity · Citrus"),
      ("Best For", "Beach days, holidays and casual daytime wear; spring and summer")],
     [("Holiday in a bottle", "a breezy, cocktail-inspired scent that feels like a day by the water."),
      ("Light enough to layer on", "spritz it all over after a shower without it feeling heavy in the heat."),
      ("Limited-edition find", "part of DKNY's playful Pool Party collection, so it makes a fun treat or gift for Be Delicious fans."),
      ("Big 250ml bottle", "plenty to use freely through the summer months.")],
     [("What does Bay Breeze smell like?", "Fresh and sunny: sparkling citrus with a slightly herbal juniper edge, softened by peachy apricot and a sweet, juicy raspberry finish."),
      ("Is Bay Breeze a summer scent?", "Yes. It was created for DKNY's Pool Party collection and its light, fruity character suits warm weather, holidays and outdoor days best."),
      ("How long does a body mist last?", "Body mists are lighter than an eau de toilette, so the scent is softer and fades sooner; it's designed to be re-applied through the day.")],
     "done",
     "EAN 0085715950703 matched on Superdrug ('Be Delicious Bay Breeze Body Mist 250ml') + The Perfume Shop (body spray). Notes agreed by Escentual, The Perfume Shop, Beauty Bay (juniper top on 2 of 3); sandalwood untiered on 3 sources – mentioned in text only. Aromatic fruity (Escentual, Beauty Bay). Pool Party limited edition (Escentual, NST). Alcohol denat (3 sources). Launch year conflicts (TPS 2017 / NST 2019) – left out. Women.")

# 2 DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml
item("0085715962102", "DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml", "DKNY", "Women", "18.99", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Fruity", "Floral", "Gourmand"], ["Fruity", "Floral"]),
     ["DKNY", "Women", "Bath & Body", "Fragrance Mist", "Be Delicious", "Ice Pop", "Fruity Floral"],
     ("DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml – Women's",
      "Shop DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml for women. A fruity floral treat of mango, raspberry, strawberry and cotton candy."),
     "A frozen berry treat in a mist – cool mint and mango, juicy raspberry and strawberry, and a fluffy cotton-candy finish.",
     "DKNY Be Delicious Ice Pop Berry Bliss Fragrance Mist 250ml is a women's fragrance mist from the 2025 Be Delicious Ice Pop collection, inspired by summer ice lollies. "
     "It opens with a cool flick of mint leaves over sweet mango and soft almond blossom, "
     "then bursts into a berry heart of raspberry and strawberry brightened by freesia and water lily. "
     "The dry-down is where the 'ice pop' idea comes through: sugary cotton candy and creamy coconut melt into smooth sandalwood, like the last sweet bite of a lolly. "
     "It's a playful, easy scent to mist on and enjoy all day.",
     [notes(("Top", "Mint Leaves, Mango, Almond Blossom"), ("Heart", "Raspberry, Strawberry, Freesia, Water Lily"), ("Base", "Cotton Candy, Coconut, Sandalwood")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Ice Pop Berry Bliss"), ("Product Type", "Fragrance mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Sweet"),
      ("Best For", "Fun daytime wear, festivals and sunny weekends; spring and summer")],
     [("Sweet but cool", "a hint of mint keeps the berries and cotton candy fresh instead of sugary-heavy."),
      ("Mood-lifting scent", "bright, juicy and playful – the kind of fragrance that makes you smile when you spray it."),
      ("Great for gifting", "a colourful, on-trend present for anyone who loves fruity, sweet scents."),
      ("Generous size", "250ml to spritz from head to toe as often as you like.")],
     [("What does Berry Bliss smell like?", "Like a mixed-berry ice lolly: cool mint and mango first, then a rush of raspberry and strawberry, finishing soft and sugary with cotton candy and coconut."),
      ("Is it very sweet?", "It is on the sweet side, but the mint and floral notes keep it light and fresh, so it suits daytime wear rather than feeling heavy."),
      ("Is it the same scent as the Berry Bliss Eau de Parfum?", "The mist is built around the same Berry Bliss notes, in a lighter format made for spraying all over and topping up through the day.")],
     "done",
     "Name/size confirmed by Cosmetify (250ml), FragranceNet (8.4oz, women), Lyko (250ml). EAN 0085715962102 seen only in eCosmetics image file name (weak). Notes agreed by Interparfums (brand licensee), Parfumo (mist page), eCosmetics, Lyko; Cosmetify lists different notes – ignored as error. Floral fruity (Interparfums, Lyko). Ice Pop 2025 (NST, Parfumo). Women.")

# 3 DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml
item("0085715962119", "DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml", "DKNY", "Women", "18.99", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Fruity", "Floral", "Citrus"], ["Fruity", "Citrus", "Floral"]),
     ["DKNY", "Women", "Bath & Body", "Fragrance Mist", "Be Delicious", "Ice Pop", "Fruity Floral"],
     ("DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml – Women's",
      "Shop DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml for women. A zesty fruity floral with peach sorbet, grapefruit, peony and amber."),
     "Bright and tangy like a sorbet on a hot day – peach sorbet and grapefruit over peony, freesia and a warm amber glow.",
     "DKNY Be Delicious Ice Pop Citrus Splash Fragrance Mist 250ml is a women's fragrance mist from DKNY's 2025 Be Delicious Ice Pop collection. "
     "The 'citrus splash' comes from the opening: tart grapefruit paired with a cool, juicy peach-sorbet accord that feels instantly refreshing. "
     "It then turns softly floral with peony and freesia, "
     "before drying down to a gentle warmth of amber and sandalwood that stops the scent from vanishing as quickly as a plain citrus. "
     "Light and cheerful, it's made for spritzing generously whenever you want a lift.",
     [notes(("Top", "Peach Sorbet, Grapefruit"), ("Heart", "Peony, Freesia"), ("Base", "Amber, Sandalwood")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Ice Pop Citrus Splash"), ("Product Type", "Fragrance mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral · Citrus"),
      ("Best For", "Hot days, the gym bag and after-shower freshness; spring and summer")],
     [("Instant refresh", "a zingy, sorbet-cool opening that wakes you up on warm mornings."),
      ("Not just citrus", "peony and a soft amber base give it more body than a simple splash."),
      ("Easy everyday scent", "light enough for work, college or weekends without overpowering anyone."),
      ("Gift-ready fun", "a cheerful present for fans of the Be Delicious apple and fruity fragrances.")],
     [("What does Citrus Splash smell like?", "Juicy and tangy: grapefruit and peach sorbet up front, a soft floral middle of peony and freesia, and a light, warm finish of amber and woods."),
      ("Is it a lemon scent?", "Not really. Despite the name, the citrus comes mainly from grapefruit, balanced by peach – so it smells fruity and sparkling rather than sharp and lemony."),
      ("When is the best time to wear it?", "It shines in warm weather and during the day – after a shower, before the gym or on holiday – and is easy to re-spray whenever you want a pick-me-up.")],
     "done",
     "Name/size confirmed by Lyko (250ml), Cosmetify, FragranceNet (item 527230). EAN 0085715962119 seen only in eCosmetics image file name; Qogita search hit could not be opened (weak). Notes agreed by Interparfums, Lyko, Cosmetify, NST (Interparfums-only extras left out). Floral fruity (Interparfums, Lyko). Ice Pop 2025. Women.")

# 4 DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml
item("0085715962096", "DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml", "DKNY", "Women", "18.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Fruity", "Floral"], ["Fruity", "Floral", "Sandalwood"]),
     ["DKNY", "Women", "Bath & Body", "Fragrance Mist", "Be Delicious", "Ice Pop", "Fruity Floral"],
     ("DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml – Women's",
      "Shop DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml for women. A juicy fruity floral of cherry, lychee, pear, peony and sandalwood."),
     "Cherry-red and playful – a cherry-lolly opening with lychee and bergamot, a soft pear and peony heart, and smooth sandalwood underneath.",
     "DKNY Be Delicious Ice Pop Very Cherry Fragrance Mist 250ml is a women's fragrance mist from the 2025 Be Delicious Ice Pop collection. "
     "True to its name, it opens with a bold, juicy cherry accord, lifted by lychee and a fresh twist of bergamot. "
     "The heart is softer and more floral, with crisp pear, peony and red poppy, "
     "and it settles onto creamy sandalwood warmed by amber and musk, so the sweetness feels rounded rather than sugary. "
     "It's a light, fun scent to spritz on whenever you want something bright.",
     [notes(("Top", "Cherry, Lychee, Bergamot"), ("Heart", "Pear, Peony, Red Poppy"), ("Base", "Sandalwood, Amber, Musk")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Ice Pop Very Cherry"), ("Product Type", "Fragrance mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Casual days, parties and summer evenings; spring and summer")],
     [("For cherry lovers", "a juicy, unmistakable cherry note right from the first spray."),
      ("Balanced sweetness", "pear, peony and sandalwood keep it fresh and wearable, not candy-heavy."),
      ("A bright little pick-me-up", "mist it on before heading out for an instant hit of fun."),
      ("Lovely present", "a playful gift for teens and adults who love fruity scents.")],
     [("What does Very Cherry smell like?", "Like a cherry ice lolly with a floral twist: ripe cherry and lychee first, then pear and soft petals, drying down to creamy sandalwood and musk."),
      ("Is it suitable for everyday wear?", "Yes. As a mist it's lighter than a perfume, so it's easy to wear daily and to refresh during the day."),
      ("Does it go with other Be Delicious scents?", "It's part of the Be Delicious Ice Pop family, so it sits comfortably alongside the other fruity Be Delicious fragrances if you like to mix and match.")],
     "needs-review",
     "EAN 0085715962096 NOT found on any page (follows the Ice Pop run …096/…102/…119) – needs-review. Name/size confirmed by FragranceNet (8.4oz, item 527231), Cosmetify, Lyko, PromoFarma (250ml). Notes agreed by Interparfums, NST, Lyko, PromoFarma, Cosmetify (amber/musk: Interparfums + Cosmetify). Floral fruity (Interparfums, Lyko, PromoFarma). Women.")

# 5 DKNY Be Delicious Lime Mojito Body Mist 250ml
item("0085715950697", "DKNY Be Delicious Lime Mojito Body Mist 250ml", "DKNY", "Women", "19.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Citrus", "Floral", "Fresh"], ["Citrus", "Fresh", "Floral"]),
     ["DKNY", "Women", "Bath & Body", "Body Mist", "Be Delicious", "Pool Party", "Citrus Floral"],
     ("DKNY Be Delicious Lime Mojito Body Mist 250ml – Women's Citrus Floral",
      "Shop DKNY Be Delicious Lime Mojito Body Mist 250ml for women. A zesty citrus floral of lime leaf, lemon, lemon meringue, honeysuckle and musk."),
     "A cocktail-hour mist – zingy lime leaf and lemon, a fluffy lemon-meringue heart with honeysuckle, and a clean musky finish.",
     "DKNY Be Delicious Lime Mojito Body Mist 250ml is a women's body mist from the limited-edition Be Delicious Pool Party collection, inspired by the classic summer cocktail. "
     "It opens sharp and sparkling with bergamot, Italian lemon and lime leaf – the fresh, green-citrus snap you'd expect from a mojito. "
     "The heart turns softer and a little dessert-like, with a lemon-meringue accord and sweet honeysuckle, "
     "and it settles into soft musk with a hint of blonde woods for a clean, skin-close finish. "
     "Refreshing rather than sweet, it's perfect for misting on in the heat.",
     [notes(("Top", "Bergamot, Italian Lemon, Lime Leaf"), ("Heart", "Lemon Meringue, Honeysuckle"), ("Base", "Musk")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Lime Mojito (Pool Party collection)"), ("Product Type", "Body mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Citrus · Floral · Fresh"),
      ("Best For", "Hot days, holidays and post-workout freshness; spring and summer")],
     [("Cool and zesty", "a burst of lime and lemon that feels like a cold drink on a hot day."),
      ("A touch of sweetness", "the lemon-meringue heart softens the citrus so it never smells sharp."),
      ("Clean finish", "light musk leaves skin smelling fresh and just-showered."),
      ("Limited-edition favourite", "from DKNY's Pool Party range – a fun gift for summer birthdays.")],
     [("What does Lime Mojito smell like?", "Fresh and tangy: lime leaf and lemon with a green, cocktail-like sparkle, softened by a creamy lemon-meringue note and honeysuckle, then a clean musky finish."),
      ("Does it smell like alcohol or mint?", "No. The name refers to the mojito mood – it's a citrus-floral scent built on lime and lemon, not a boozy or minty one."),
      ("Is it good for hot weather?", "Very. Its light, zesty character is made for summer, holidays and freshening up after the gym.")],
     "done",
     "EAN 0085715950697 matched on Superdrug ('Lime Mojito Body Mist 250ml', discontinued online) + The Perfume Shop (body spray). Notes agreed by Escentual, The Perfume Shop, Beauty Bay, Superdrug; blonde woods (Beauty Bay base, Escentual/NST text) mentioned in text only. Citrus floral (Beauty Bay citrus/floral/woody; Escentual floral fruity). Pool Party limited edition (Escentual, NST). Alcohol denat (3 sources). Launch year conflicts – left out. Women.")

# 6 DKNY Be Delicious Mai Tai Body Mist 250ml
item("0085715950680", "DKNY Be Delicious Mai Tai Body Mist 250ml", "DKNY", "Women", "19.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Floral", "Fruity"], ["Fruity", "Floral", "Jasmine"]),
     ["DKNY", "Women", "Bath & Body", "Body Mist", "Be Delicious", "Pool Party", "Floral Fruity"],
     ("DKNY Be Delicious Mai Tai Body Mist 250ml – Women's Floral Fruity",
      "Shop DKNY Be Delicious Mai Tai Body Mist 250ml for women. A sunny floral fruity mist with blackcurrant, orange, pink pepper, peach and amber."),
     "Tropical and sun-warmed – blackcurrant, orange and a pinch of pink pepper over peach and jasmine, glowing with amber.",
     "DKNY Be Delicious Mai Tai Body Mist 250ml is a women's body mist from the Be Delicious Pool Party collection, named after the rum-and-fruit cocktail. "
     "It starts juicy and lively with cassis (blackcurrant) and orange oil, given a little sparkle by pink pepper. "
     "In the heart, soft peach mingles with jasmine sambac and peony for a fruity-floral sweetness, "
     "while the base brings warmth with heliotrope, sunny solar notes and amber for a warm, golden-hour glow. "
     "A light mist you can spray freely and top up through the day.",
     [notes(("Top", "Cassis, Orange Oil, Pink Pepper"), ("Heart", "Peach, Jasmine Sambac, Peony"), ("Base", "Heliotrope, Solar Notes, Amber")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Mai Tai (Pool Party collection)"), ("Product Type", "Body mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Amber"),
      ("Best For", "Summer evenings, holidays and parties; spring and summer")],
     [("Cocktail-hour mood", "fruity, warm and a little spicy – like sipping a drink at sunset."),
      ("Warmer than most mists", "the amber and heliotrope base gives it a softer, lingering glow."),
      ("Day-to-night", "fresh enough for the beach, warm enough for an evening out."),
      ("Fun gift idea", "a cheerful pick for anyone who loves Be Delicious or tropical scents.")],
     [("What does Mai Tai smell like?", "Juicy and sunny: blackcurrant and orange with a peppery twinkle, a soft peach and jasmine heart, and a warm, slightly powdery amber finish."),
      ("Is it sweet?", "It's fruity-sweet, but the pink pepper and amber give it a grown-up warmth, so it feels more sunset cocktail than sweet shop."),
      ("Can I wear it in the evening?", "Yes. Its warm amber base makes it one of the better DKNY mists for summer evenings and parties, not just daytime.")],
     "done",
     "EAN 0085715950680 matched on Superdrug ('Be Delicious Mai Tai Body Mist 250ml', discontinued online, women). Notes: full pyramid identical on Beauty Bay + Ferwer; Escentual agrees on a subset in same tiers; Superdrug text pink pepper/orange/peach/amber. Floral fruity (Beauty Bay, Ferwer). Alcohol denat (Beauty Bay). Launch year unclear (scent 2019, mist maybe 2024) – left out. Women.")

# 7 DKNY Be Delicious Orchard St Body Mist 250ml
item("0085715950574", "DKNY Be Delicious Orchard St Body Mist 250ml", "DKNY", "Women", "18.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Floral", "Fruity", "Woody"], ["Fruity", "Jasmine", "Woody"]),
     ["DKNY", "Women", "Bath & Body", "Body Mist", "Be Delicious", "Orchard St", "Floral Fruity"],
     ("DKNY Be Delicious Orchard St Body Mist 250ml – Women's Floral Fruity",
      "Shop DKNY Be Delicious Orchard St Body Mist 250ml for women. A crisp floral fruity mist with Pink Lady apple, grapefruit, jasmine and cedarwood."),
     "Crisp, juicy and city-bright – Pink Lady apple and grapefruit, a jasmine and berry heart, grounded with smooth cedarwood.",
     "DKNY Be Delicious Orchard St Body Mist 250ml is a women's body mist carrying Be Delicious Orchard St, a New York-inspired twist on the Be Delicious apple. "
     "It opens with the crunch of a Pink Lady apple, the signature fruit of the Be Delicious line, brightened by a squeeze of grapefruit. "
     "The heart blooms with jasmine alongside raspberry, pomegranate and a soft, powdery touch of orris, "
     "before cedarwood brings a clean, woody finish that keeps the fruit from feeling sugary. "
     "In mist form it's a lighter, easy-going way to wear the scent from morning to night.",
     [notes(("Top", "Pink Lady Apple, Grapefruit"), ("Heart", "Jasmine, Raspberry, Pomegranate, Orris"), ("Base", "Cedarwood")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Orchard St"), ("Product Type", "Body mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Woody"),
      ("Best For", "Everyday wear, work and weekends; all year round")],
     [("A fresh take on the apple", "the Be Delicious apple made rosier and juicier with berries and pomegranate."),
      ("Smart and polished", "cedarwood gives it a clean, modern edge that works for the office."),
      ("Layer with the Eau de Parfum", "use the mist under Orchard St Eau de Parfum for a fuller, longer scent."),
      ("Well-priced gift", "a generous 250ml bottle for fans of fruity florals.")],
     [("What does Orchard St smell like?", "Like biting into a crisp pink apple on a city morning: juicy apple and grapefruit, a pretty jasmine and red-berry middle, and a clean cedarwood finish."),
      ("How is it different from the original Be Delicious?", "Both centre on apple, but Orchard St uses a rosier Pink Lady apple with jasmine, red fruits and cedarwood, so it feels warmer and more floral than the green, crisp original."),
      ("Can I wear it all year?", "Yes. It's fresh enough for summer but the floral and woody notes make it comfortable in cooler months too.")],
     "done",
     "EAN 0085715950574 matched on Superdrug (discontinued online) + Target (UPC 085715950574). Main pyramid (apple/jasmine/cedarwood) agreed by Superdrug + Target; grapefruit, raspberry, pomegranate, orris by Ferwer + Sharaf DG. Pink pepper single source – left out. Family Superdrug 'Floral Amber Fruity', Target 'Floriental Fruity'. Alcohol denat (Target). Launch year single source – left out. Women.")

# 8 DKNY Be Delicious Golden Delicious Body Mist 250ml
item("0085715950529", "DKNY Be Delicious Golden Delicious Body Mist 250ml", "DKNY", "Women", "19.49", 5, "Body Mist", "250", "ml", *MIST,
     mmf(["Floral", "Fruity", "Musky"], ["Fruity", "Floral", "Rose", "Sandalwood"]),
     ["DKNY", "Women", "Bath & Body", "Body Mist", "Golden Delicious", "Be Delicious", "Floral Fruity"],
     ("DKNY Golden Delicious Body Mist 250ml – Women's Floral Fruity",
      "Shop DKNY Be Delicious Golden Delicious Body Mist 250ml for women. A warm floral fruity mist of golden apple, plum, white rose, lily and musk."),
     "Golden and glowing – a Golden Delicious apple with mirabelle plum and orange blossom, white rose and lily, on a soft sandalwood-musk base.",
     "DKNY Be Delicious Golden Delicious Body Mist 250ml is a women's body mist carrying Golden Delicious, the warmer, more radiant sister of the classic Be Delicious. "
     "It opens with the honeyed sweetness of a golden apple, joined by juicy mirabelle plum and luminous orange blossom. "
     "At its heart, white rose and lily add a soft, elegant floral bouquet with a creamy hint of vanilla orchid, "
     "and the scent dries down to smooth sandalwood and musk for a warm, skin-close glow. "
     "The mist makes this feminine scent easy to wear every day.",
     [notes(("Top", "Golden Delicious Apple, Mirabelle Plum, Orange Blossom"), ("Heart", "White Rose, Lily"), ("Base", "Sandalwood, Musk")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "Be Delicious Golden Delicious"), ("Product Type", "Body mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"),
      ("Best For", "Everyday elegance, dinners and special occasions; autumn, winter and spring")],
     [("Warm and radiant", "a golden, honeyed apple that feels more sophisticated than a fresh green one."),
      ("Elegant florals", "white rose and lily give a soft, feminine polish."),
      ("Cosy dry-down", "sandalwood and musk leave a gentle, comforting trail."),
      ("A thoughtful gift", "lovely for anyone who wears Golden Delicious or prefers warmer fruity florals.")],
     [("What does Golden Delicious smell like?", "Sweet and glowing: golden apple and plum with a touch of orange blossom, a creamy rose and lily heart, and a soft, warm finish of sandalwood and musk."),
      ("Is it the same as the original Be Delicious?", "No. Golden Delicious is warmer and more floral, using a golden apple, plum and white flowers so it feels richer and softer than the crisp, fresh original."),
      ("Is it a good gift?", "Yes – its elegant, easy-to-like scent and large 250ml size make it a popular present, especially for fans of the Golden Delicious perfume.")],
     "needs-review",
     "EAN 0085715950529 NOT matched on any page – needs-review (supplier name 'Golden Delicious Body Fragrance Mist 250ml'; retailers 'Be Delicious Golden Delicious Body Mist 250ml'). Notes agreed by Escentual + Ferwer (vanilla orchid tier disputed – text only; teak wood / muguet single source – left out). Floral fruity (Escentual, Ferwer). Women.")

# 9 DKNY Women Energizing Fragrance Mist 250ml
item("0085715950581", "DKNY Women Energizing Fragrance Mist 250ml", "DKNY", "Women", "19.99", 3, "Body Mist", "250", "ml", *MIST,
     mmf(["Citrus", "Floral", "Fresh"], ["Citrus", "Fresh", "Floral", "Woody"]),
     ["DKNY", "Women", "Bath & Body", "Fragrance Mist", "DKNY Women", "Energizing", "Citrus Floral"],
     ("DKNY Women Energizing Fragrance Mist 250ml – Women's Citrus Floral",
      "Shop DKNY Women Energizing Fragrance Mist 250ml. A crisp, fresh citrus floral of citrus, vodka accord, violet leaf, lotus, orchid and birch."),
     "Crisp, cool and wide awake – sparkling citrus with an icy vodka accord and green violet leaf, over lotus, orchid and pale birch wood.",
     "DKNY Women Energizing Fragrance Mist 250ml is a women's fragrance mist carrying DKNY Women Energizing, the 2011 refresh of the original DKNY Women scent. "
     "It opens with a burst of citrus and a chilled, watery vodka accord, made greener by violet leaf and a snap of tomato leaf. "
     "Lotus, orchid and narcissus form a light, clean floral heart, "
     "and the dry-down turns soft and airy with birch and gentle woody notes – fresh rather than sweet, true to the 'energizing' name. "
     "As a mist, it's an easy way to feel refreshed any time of day.",
     [notes(("Top", "Citrus, Vodka Accord, Violet Leaf"), ("Heart", "Lotus, Orchid"), ("Base", "Birch")), MIST_HOW],
     [("Brand", "DKNY"), ("Product Name", "DKNY Women Energizing"), ("Product Type", "Fragrance mist"),
      ("Volume", VOL), ("Gender", "Women"), ("Fragrance Family", "Citrus · Floral · Fresh"),
      ("Best For", "Mornings, office days and warm weather; spring and summer")],
     [("A real wake-up call", "cool citrus and a crisp vodka accord feel instantly refreshing."),
      ("Clean and understated", "green, watery florals that suit people who don't like sweet scents."),
      ("Office-friendly", "light and fresh enough to wear all day without overwhelming anyone."),
      ("Easy to top up", "keep the 250ml bottle at home or work for a quick refresh.")],
     [("What does DKNY Women Energizing smell like?", "Clean and invigorating: zesty citrus with a cool, watery vodka note and green leaves, light lotus and orchid florals, and a soft birch-wood finish."),
      ("Is it the same as the original DKNY Women?", "It's a 2011 reworking of the original DKNY Women with a fresher, greener, more citrus-led character, so fans of the original will recognise its clean style."),
      ("Is it good for people who dislike sweet perfumes?", "Yes. It has no gourmand or sugary notes – it's crisp, green and clean, which makes it a good choice if sweet fragrances aren't for you.")],
     "done",
     "Supplier name 'DNKY Energizing Fragrance Mist 250ml' (typo) – identity = DKNY Women Energizing. EAN/UPC 085715950581 matched on The Perfume Spot ('DKNY Energizing 8.4oz Body Mist for Women'); name 'DKNY Women Energizing Fragrance Mist 250ml' on Tesco + Rackhams. Notes tiers agreed by Tesco + The Perfume Spot; tomato leaf (Perfume Spot + Rackhams) and narcissus/daffodil (Tesco + Rackhams) mentioned in text only. 2011 (Tesco + Parfumo/NST titles). Citrus (Tesco) / floral fruity clean (Rackhams). Alcohol denat (Tesco). Women.")

# 10 Elizabeth Arden Eight Hour Daily Hydrating Body Lotion 380ml
item("0085805259198", "Elizabeth Arden Eight Hour Daily Hydrating Body Lotion 380ml", "Elizabeth Arden", "Unisex", "22.99", 5,
     "Body Lotion", "380", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     ["Elizabeth Arden", "Unisex", "Bath & Body", "Body Lotion", "Eight Hour", "Dry Skin", "Vegan"],
     ("Elizabeth Arden Eight Hour Daily Hydrating Body Lotion 380ml – Unisex",
      "Shop Elizabeth Arden Eight Hour Daily Hydrating Body Lotion 380ml. A light, vegan lotion with shea butter and avocado oil for dry skin. Free UK delivery."),
     "Light, fast-absorbing all-over hydration from the Eight Hour family – shea butter, avocado oil and a prebiotic complex for soft, comfortable skin.",
     "Elizabeth Arden Eight Hour Daily Hydrating Body Lotion 380ml is a unisex everyday body lotion from the brand's famous Eight Hour range, made for dry and dehydrated skin. "
     "It brings the comforting spirit of the original Eight Hour Cream to a lightweight, non-greasy lotion that sinks in quickly, so you can dress straight after applying. "
     "Elizabeth Arden says it helps relieve dry skin and strengthen the skin's moisture barrier for soft, luminous, healthy-looking skin, with long-lasting, all-over hydration. "
     "It has an uplifting scent and a vegan formula.",
     [("Key Ingredients", ul(["<strong>Shea butter:</strong> a rich, softening butter that helps nourish dry skin.",
                              "<strong>Avocado oil:</strong> a conditioning plant oil that leaves skin feeling supple.",
                              "<strong>Glycerin:</strong> a humectant that draws moisture into the skin.",
                              "<strong>Prebiotic complex:</strong> included to support the skin's moisture barrier."])),
      ("Suitable For", "<p>All skin types, especially dry or dehydrated skin, for men and women. The formula is scented, so if you have very sensitive skin or a known fragrance allergy, patch-test first.</p>"),
      ("How to Use", ul(["Apply generously all over the body, morning and night.",
                         "Massage in until absorbed – focus on dry areas such as elbows, knees and shins.",
                         "For external use only. Avoid the eyes."]))],
     [("Brand", "Elizabeth Arden"), ("Product Name", "Eight Hour Daily Hydrating Body Lotion"), ("Product Type", "Body lotion"),
      ("Volume", "380ml / 12.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; ideal for dry or dehydrated skin"),
      ("Texture", "Lightweight, fast-absorbing, non-greasy"), ("Best For", "Daily body care after a bath or shower; all year round, especially winter")],
     [("Comfort for dry skin", "made to relieve dryness and help strengthen the skin's moisture barrier."),
      ("No greasy feel", "a light lotion that absorbs quickly, so it fits into busy mornings."),
      ("Vegan formula", "shea butter, avocado oil and glycerin with no animal-derived ingredients."),
      ("Big 380ml bottle", "a generous size for using all over, every day.")],
     [("Is this the same as Eight Hour Cream?", "No. It belongs to the same Eight Hour family, but it's a light body lotion for everyday all-over use, while the original Eight Hour Cream is a thicker, multi-purpose balm for targeted dry spots."),
      ("Is it suitable for very dry skin?", "Yes – it's designed for dry and dehydrated skin and is suitable for all skin types. For very rough patches you can apply a little extra, morning and night."),
      ("Does it have a scent?", "Yes, it has a light, uplifting fragrance. It isn't fragrance-free, so patch-test first if your skin reacts to perfumed products.")],
     "done",
     "EAN 0085805259198 matched on elizabetharden.com (085805259198, 'Eight Hour Daily Hydrating Body Lotion' 12.8oz). UK retailers M&S, Boots, John Lewis: 'Eight Hour Cream Hydrating Body Lotion 380ml'. Claims quoted from brand site/M&S/Boots (relieve dry skin, strengthen moisture barrier, long-lasting all-over hydration); NO hours claim – 'Eight Hour' is range name only. Key ingredients shea butter, avocado oil, glycerin, prebiotic complex (brand, M&S, John Lewis). Scented (brand, M&S). Vegan (brand, Boots, M&S, JL). All skin types (brand). Gender not stated – supplier Unisex kept. Taxonomy body lotion hb-3-2-9-10.")

write_outputs(".")
