import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e05"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
NR = "Nina Ricci"

# ---------------------------------------------------------------- 1 Nina Illusion EDP 80ml
frag(bc="3137370361336", vendor=NR, title="Nina Ricci Nina Illusion Eau de Parfum 80ml", gender="Women", size="80", price="61.49", qty=5,
     pyr=[("Top", "Pink Pepper, Lemon, Yuzu"), ("Heart", "Orange Blossom, Raspberry"), ("Base", "Patchouli, Vanilla")],
     family="Fruity · Floral · Chypre", best_for="Daytime, brunches and evenings out – spring and summer especially",
     hook="A playful, sparkling fruity chypre – a zing of pink pepper and yuzu, juicy raspberry with orange blossom, and a velvety patchouli-vanilla trail.",
     opening="Nina Ricci Nina Illusion Eau de Parfum 80ml is a fruity floral chypre for women, created by perfumers Olivier Cresp and Nicolas Bonneville as a more grown-up chapter in the Nina story. "
             "It opens with a bright, tingling burst of pink pepper, lemon and yuzu. "
             "Raspberry and orange blossom then bloom at the heart, sweet and luminous without turning sugary. "
             "The drydown is where the 'Illusion' takes shape: a velvety patchouli and soft vanilla base gives the fruit a deeper, chypre-style polish, so the scent shifts from carefree to quietly sophisticated on the skin. "
             "As an eau de parfum, it has a fuller, longer-lasting presence than a light eau de toilette.",
     love=[("Fruit with a twist", "the patchouli base turns a cheerful raspberry-and-blossom scent into something more refined and modern."),
           ("A bottle to keep", "the iconic Nina apple in iridescent pink, finished with a green satin ribbon and a pink flower jewel that can be worn."),
           ("Day-to-night easy", "fresh enough for daytime yet warm enough at the base to carry into the evening."),
           ("A charming gift", "a pretty, collectable present for anyone who loves the Nina apple bottles.")],
     faqs=[("What does Nina Illusion smell like?", "Sparkling and fruity at first, with pink pepper and citrus, then sweet raspberry and orange blossom, settling into a smooth patchouli and vanilla finish."),
           ("Is Nina Illusion sweeter than the original Nina?", "It shares the playful fruity Nina spirit, but its patchouli-led chypre base makes it feel deeper and less candied than the original eau de toilette."),
           ("Can the flower jewel on the bottle be worn?", "Yes. Nina Ricci describes the ribbon and pink flower jewel as wearable – as a choker, bracelet or ring.")],
     note="EAN 3137370361336 = Tendance-parfums (Nina Illusion EDP 80ml image code) + supplier stockfile. EDP 80ml = Tendance + Notino UK + Beautytheshop. "
          "Notes = Tendance (yuzu, pink pepper / orange blossom, raspberry / patchouli, vanilla; lemon listed) + ScentVerdict (identical incl. lemon) + Notino (pink pepper / orange blossom, raspberry / patchouli, vanilla); brand site names orange blossom, raspberry, patchouli, lemon. "
          "Chypre fruity floral = ninaricci.com; fruity floral = Tendance + Notino. Perfumers Cresp + Bonneville = Tendance + ScentVerdict. "
          "Bottle (iridescent pink apple, green satin ribbon, wearable flower jewel) = ninaricci.com + Tendance. Launch year left out (only ScentVerdict: 2024). 'Madagascar/Bourbon' vanilla origin words left out. Women = supplier + sources.",
     seo_t="Nina Ricci Nina Illusion Eau de Parfum 80ml – Women's Fruity Chypre",
     seo_d="Shop Nina Ricci Nina Illusion 80ml Eau de Parfum for women. A fruity floral chypre with pink pepper, raspberry and patchouli. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Vanilla"], pname="Nina Illusion Eau de Parfum")

# ---------------------------------------------------------------- 2 Nina Le Parfum EDP 80ml
frag(bc="3137370359494", vendor=NR, title="Nina Ricci Nina Le Parfum Eau de Parfum 80ml", gender="Women", size="80", price="69.99", qty=1,
     pyr=[("Top", "Apple, Italian Lemon"), ("Heart", "Tuberose, Orange Blossom, Gardenia"), ("Base", "Amberwood, Vanilla")],
     family="Floral · Fruity · Woody", best_for="Evenings, special occasions and date nights – autumn and winter especially",
     hook="A radiant, grown-up Nina – crisp apple and lemon wrapped in creamy white flowers and a warm amberwood-vanilla glow.",
     opening="Nina Ricci Nina Le Parfum Eau de Parfum 80ml is the richer, more intense take on the much-loved Nina for women, launched in 2023. "
             "It opens with the house's signature apple, sharpened by Italian lemon for a fresh, juicy start. "
             "The heart is a lush bouquet of white flowers – tuberose, orange blossom and gardenia – that gives the fragrance a creamy, sensual fullness. "
             "It dries down on amberwood and vanilla, a warm, woody base that explains the 'Le Parfum' name: deeper, smoother and more enveloping than the original Nina eau de toilette. "
             "As an eau de parfum, it is made to linger.",
     love=[("Nina, intensified", "the playful apple of the Nina family, matured with white flowers and warm woods."),
           ("Elegant white florals", "tuberose and gardenia give a soft, creamy richness that feels polished rather than heavy."),
           ("Evening-ready", "the amberwood and vanilla base gives it the depth to carry you from dinner to late nights."),
           ("Generous 80ml", "the largest size of the Le Parfum, a lovely gift for a Nina fan.")],
     faqs=[("How is Nina Le Parfum different from the original Nina?", "It keeps the signature apple and lemon but adds a heart of tuberose, gardenia and orange blossom and a warm amberwood-vanilla base, so it is fuller, creamier and more sophisticated."),
           ("Is Nina Le Parfum good for evenings?", "Yes. Its white-floral heart and woody, ambery drydown make it especially well suited to evenings and special occasions."),
           ("Does it still smell of apple?", "Yes – apple is the opening note, giving it the familiar fresh, fruity Nina sparkle before the flowers and woods take over.")],
     note="EAN 3137370359494 = Tendance-parfums (Nina Le Parfum EDP 80ml image code) + supplier stockfile; stockfile also lists 3137370365167 (not verified – possibly another edition/packaging). "
          "EDP 80ml = Tendance + Notino UK + Beautytheshop + Tata Cliq. Notes = Tendance (red/green apple, Italian lemon / tuberose, orange blossom, gardenia / amber wood, vanilla) + Notino UK (Italian lemon, apple / white flowers, orange blossom, gardenia, tuberose / amberwood, vanilla); brand site confirms apple + lemon. "
          "Floral woody fruity = ninaricci.com + Tendance. 2023 = Tendance + Notino. Perfumers listed differently (Tendance: Ermenidis, Lorson, Cresp; brand page lists Cresp + Ermenidis) – left out. Parfumo page showed an unrelated pyramid – ignored. Women = supplier + sources.",
     seo_t="Nina Ricci Nina Le Parfum Eau de Parfum 80ml – Women's Floral Woody",
     seo_d="Shop Nina Ricci Nina Le Parfum 80ml Eau de Parfum for women. A rich, woody floral of apple, tuberose, gardenia and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Vanilla", "Woody"], pname="Nina Le Parfum Eau de Parfum")

# ---------------------------------------------------------------- 3 Nina Nature EDT 50ml
frag(bc="3137370358916", vendor=NR, title="Nina Ricci Nina Nature Eau de Toilette 50ml", gender="Women", size="50", price="47.99", qty=1,
     pyr=[("Top", "Granny Smith Apple, Italian Lemon"), ("Heart", "Lily of the Valley, Jasmine"), ("Base", "White Musk, Vanilla")],
     family="Green · Floral · Fruity", best_for="Daytime, weekends and warm-weather wear – spring and summer especially",
     hook="A fresh, green floral with a conscience – crunchy Granny Smith apple, dewy lily of the valley and a clean white-musk finish.",
     opening="Nina Ricci Nina Nature Eau de Toilette 50ml is a limited-edition green floral for women, created by Olivier Cresp and Ilias Ermenidis with a clean, vegan formula of 91% natural-origin ingredients. "
             "It opens crisp and tangy with Granny Smith apple and upcycled Italian lemon – lemons rejected by the food trade for their looks rather than their quality. "
             "A delicate heart of lily of the valley and jasmine follows, light and airy. "
             "It settles on soft white musk and vanilla for a gentle, clean finish – fittingly natural and uncomplicated, just as the name promises. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("Greener by design", "a vegan formula with 91% natural-origin ingredients, upcycled lemon and a bottle made with 20% recycled glass."),
           ("Fresh and uplifting", "the crunchy green apple opening feels like a breath of spring air."),
           ("Opaline green apple", "the iconic Nina apple bottle in a soft opaline green, in a reduced, FSC-certified paper box."),
           ("Limited edition", "a collectable version of Nina, made for fans of the apple bottle.")],
     faqs=[("What does Nina Nature smell like?", "Crisp and green: tart Granny Smith apple and lemon first, then soft lily of the valley and jasmine, finishing on clean white musk with a hint of vanilla."),
           ("Is Nina Nature vegan?", "Nina Ricci describes the formula as vegan, with 91% ingredients of natural origin and no ingredients of animal origin."),
           ("How is it different from the original Nina?", "It is greener and lighter: crisp Granny Smith apple and white flowers replace the sweeter candied style of the original Nina eau de toilette.")],
     note="EAN 3137370358916 = supplier stockfile only (no retailer EAN match found); identity confirmed by name + size. EDT 50ml = Tendance + TJ Hughes + ninaricci.com. "
          "Notes = ninaricci.com + Tendance + TJ Hughes (identical pyramid). Green floral = ninaricci.com + Tendance. Vegan, 91% natural origin, upcycled lemon, 20% recycled glass, FSC box = ninaricci.com + Tendance; opaline green bottle = brand site (TJ Hughes 'mint green'). "
          "Perfumers Cresp + Ermenidis = brand + Tendance. Limited edition = brand + Tendance. Launch year left out (TJ Hughes only: 2023). Parfumo 'nina nature' entry is a different 2016 product – ignored. Women = supplier + sources.",
     seo_t="Nina Ricci Nina Nature Eau de Toilette 50ml – Women's Green Floral",
     seo_d="Shop Nina Ricci Nina Nature 50ml Eau de Toilette for women. A fresh vegan green floral of Granny Smith apple, jasmine and musk. Free UK delivery over £40.",
     of=["Floral", "Fresh", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Fresh"], pname="Nina Nature Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Nina Rose EDT 50ml
frag(bc="3137370352167", vendor=NR, title="Nina Ricci Nina Rose Eau de Toilette 50ml", gender="Women", size="50", price="44.49", qty=5,
     pyr=[("Top", "Bergamot, Pear"), ("Heart", "Neroli, Orange Blossom"), ("Base", "White Musk")],
     family="Fresh · Fruity · Floral", best_for="Daytime, summer days and casual weekends – spring and summer especially",
     hook="A bright, optimistic splash of fruit and blossom – sparkling bergamot and juicy pear over neroli and a soft white-musk veil.",
     opening="Nina Ricci Nina Rose Eau de Toilette 50ml is a fresh, joyful fruity floral for women, introduced in 2020. "
             "It opens with sparkling bergamot and crisp, juicy pear. "
             "The heart brings neroli and orange blossom, giving the scent a luminous, sunny brightness. "
             "It dries down on a clean, airy white musk that keeps everything soft and close to the skin. "
             "Despite its name, Nina Rose is less about the rose flower than the colour – a cheerful pink mood carried by fresh fruit and white blossoms. "
             "As an eau de toilette, it is light and easy to spritz through the day.",
     love=[("Pure optimism", "Nina Ricci describes it as an infusion of optimism and joie de vivre – a feel-good, sunny scent."),
           ("Light and juicy", "bergamot and pear keep it fresh and playful, never cloying."),
           ("Pink apple bottle", "the iconic Nina apple flacon dressed in pink."),
           ("Easy to give", "a cheerful 50ml gift for teens and young-at-heart fragrance lovers alike.")],
     faqs=[("Does Nina Rose smell of roses?", "Not mainly. Its main notes are bergamot, pear, neroli and orange blossom on a white-musk base, so it reads as fresh and fruity-floral rather than rosy."),
           ("Is Nina Rose a light fragrance?", "Yes. It is a fresh eau de toilette with a soft musky base, ideal for daytime and warm weather."),
           ("How is it different from Nina Rose Garden?", "Nina Rose is brighter and citrusy with bergamot, while Nina Rose Garden adds green cut-grass notes and a touch of vanilla.")],
     note="EAN 3137370352167 = supplier stockfile only (no retailer EAN match found); identity confirmed by name + size. EDT 30/50/80ml = ninaricci.com + NST. "
          "Notes = Notino IE (bergamot, pear / neroli, orange blossom / white musk) + NST (bergamot, lemon, pear, orange blossom, jasmine, neroli, musk, cedar – untiered); only overlapping notes used, tiers from Notino (NST untiered – flag). "
          "Fresh = ninaricci.com; fruity floral = Notino. 2020 = NST + Notino. Perfumer Olivier Cresp = NST only – left out. Pink apple bottle = NST photo/colour + brand images. "
          "Comparison with Rose Garden based on Rose Garden notes (Tendance + ScentVerdict). Women = supplier + sources.",
     seo_t="Nina Ricci Nina Rose Eau de Toilette 50ml – Women's Fruity Floral",
     seo_d="Shop Nina Ricci Nina Rose 50ml Eau de Toilette for women. A fresh, joyful fruity floral with bergamot, pear and orange blossom. Free UK delivery over £40.",
     of=["Fresh", "Fruity", "Floral"], fr=["Fruity", "Floral", "Fresh", "Citrus"], pname="Nina Rose Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Nina Rose Garden EDT 50ml
frag(bc="3137370352914", vendor=NR, title="Nina Ricci Nina Rose Garden Eau de Toilette 50ml", gender="Women", size="50", price="46.99", qty=5,
     pyr=[("Top", "Pear, Grass"), ("Heart", "Neroli, Orange Blossom"), ("Base", "Vanilla, White Musk")],
     family="Fresh · Green · Fruity Floral", best_for="Daytime, garden parties and summer lunches – spring and summer especially",
     hook="A green, sun-dappled fruity floral – crunchy pear and cut grass, soft neroli blossom and a sweet vanilla-musk finish.",
     opening="Nina Ricci Nina Rose Garden Eau de Toilette 50ml is a limited-edition fresh fruity floral for women, created by Olivier Cresp in 2021. "
             "It opens with crunchy pear and the green snap of freshly cut grass – the 'Garden' of the name, like a summer lunch outdoors. "
             "Neroli and orange blossom bloom at the heart, adding a soft, sensual brightness. "
             "It settles on vanilla and white musk, a sweet, clean base that keeps the green freshness gentle. "
             "As an eau de toilette, it is light and breezy, perfect for warm days.",
     love=[("A garden in a bottle", "cut grass and pear give it a crisp, outdoorsy freshness that feels made for sunny afternoons."),
           ("Soft and sweet finish", "vanilla and white musk round off the green notes so it never turns sharp."),
           ("Gingham-ribbon apple", "the glossy pink Nina apple bottle tied with a Vichy (gingham) ribbon."),
           ("Limited edition", "a collectable treat for Nina fans and a sweet summer gift.")],
     faqs=[("What does Nina Rose Garden smell like?", "Fresh and green: juicy pear and cut grass first, then neroli and orange blossom, drying down to soft vanilla and clean musk."),
           ("Is Nina Rose Garden a limited edition?", "Yes. It was released as a limited edition of Nina Rose, so availability can be limited."),
           ("When is it best to wear?", "It shines in spring and summer and in the daytime – picnics, garden parties and relaxed weekends.")],
     note="EAN 3137370352914 = supplier stockfile only (no retailer EAN match found); identity confirmed by name + size. EDT 50ml = Tendance + ScentVerdict + Galaxus + Beautytheshop. "
          "Notes = Tendance (pear, grass / neroli, orange blossom / vanilla, white musk) + ScentVerdict (pear, grass / neroli, orange blossom / musk, vanilla) + Cosma (cut grass, pear; neroli, orange blossom, vanilla, white musk). "
          "Fruity floral = Tendance; fresh floral = Cosma; green floral = ScentVerdict. 2021 + Olivier Cresp = Tendance + ScentVerdict. Pink apple bottle with Vichy ribbon + limited edition = Tendance + Cosma. Women = supplier + sources.",
     seo_t="Nina Ricci Nina Rose Garden Eau de Toilette 50ml – Women's Green",
     seo_d="Shop Nina Ricci Nina Rose Garden 50ml Eau de Toilette for women. A green fruity floral with pear, cut grass, neroli and vanilla. Free UK delivery over £40.",
     of=["Fresh", "Fruity", "Floral"], fr=["Fruity", "Floral", "Fresh", "Vanilla"], pname="Nina Rose Garden Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Nina Rouge Crush EDP 30ml
frag(bc="3137370363125", vendor=NR, title="Nina Ricci Nina Rouge Crush Eau de Parfum 30ml", gender="Women", size="30", price="41.99", qty=5,
     pyr=[("Top", "Cherry, Raspberry"), ("Heart", "Rose, Gardenia"), ("Base", "Vanilla")],
     family="Fruity · Floral · Amber", best_for="Evenings, parties and dates – autumn and winter especially",
     hook="A bold, glossy cherry crush – juicy cherry and raspberry, a heart of rose and gardenia, and a warm vanilla glow.",
     opening="Nina Ricci Nina Rouge Crush Eau de Parfum 30ml is a fruity ambery floral for women and the newest red chapter of the Nina family, introduced in 2025. "
             "It bursts open with ripe cherry and tangy raspberry – the 'Crush' of the name, an unapologetic ode to red fruit. "
             "Rose and gardenia then add a lush floral heart. "
             "It settles on a warm, ambery vanilla base that makes the fruit feel rich and addictive rather than sharp. "
             "As an eau de parfum, it is more intense and longer-wearing than the Nina eau de toilettes.",
     love=[("Cherry lovers' dream", "a vivid, juicy cherry note sits at the centre of the scent."),
           ("Warm and sweet", "vanilla gives the fruit a cosy, ambery depth that is made for colder evenings."),
           ("Bitten red apple", "a super-glossy, bitten red apple bottle that looks striking on any dressing table."),
           ("Handbag-friendly 30ml", "a compact size that is perfect for trying the new scent or carrying on the go.")],
     faqs=[("What does Nina Rouge Crush smell like?", "Juicy and sweet: cherry and raspberry up front, a soft heart of rose and gardenia, and a warm vanilla finish."),
           ("How is Rouge Crush different from Nina Rouge?", "Rouge Crush is an eau de parfum built around cherry with an ambery vanilla base, while Nina Rouge is a lighter eau de toilette led by raspberry and caramel."),
           ("Is a 30ml bottle a good gift?", "Yes – it is an easy, affordable way to give a new fragrance, and the red apple bottle looks special even in the small size.")],
     note="EAN 3137370363125 = supplier stockfile only (no retailer EAN match found); identity confirmed by name + size. EDP 30ml = ninaricci.com + NST (30/50/80ml). "
          "Notes = Notino UK (cherry, raspberry / damask rose, gardenia / vanilla, cedar) + NST (cherry, raspberry, rose, gardenia, vanilla – untiered); cedar only Notino – left out; 'damask' origin word left out; tiers from Notino. "
          "Fruity ambery floral = ninaricci.com + NST. Bitten glossy red bottle = brand + NST. 2025 = NST (announced March 2025) + brand 'new perfume'. Women = supplier + sources.",
     seo_t="Nina Ricci Nina Rouge Crush Eau de Parfum 30ml – Women's Fruity",
     seo_d="Shop Nina Ricci Nina Rouge Crush 30ml Eau de Parfum for women. A fruity ambery floral with cherry, raspberry, rose and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Oriental"], fr=["Fruity", "Floral", "Rose", "Vanilla"], pname="Nina Rouge Crush Eau de Parfum")

# ---------------------------------------------------------------- 7 Nina Rouge EDT 50ml Gift Set + lipstick
frag(bc="3137370351450", vendor=NR, title="Nina Ricci Nina Rouge Eau de Toilette 50ml Gift Set with Fancy Pink Lipstick", gender="Women", size="50", price="50.99", qty=5,
     pyr=[("Top", "Raspberry, Citron"), ("Heart", "Gardenia, Ginger Flower"), ("Base", "Vanilla, Caramel")],
     family="Fruity · Floral · Gourmand", best_for="Gifting, nights out and parties – autumn and winter especially",
     hook="A tempting red-fruit gourmand with a matching pout – tangy raspberry, white gardenia and caramel-vanilla, paired with a pink matte lipstick.",
     opening="The Nina Ricci Nina Rouge Gift Set for women pairs a 50ml Nina Rouge Eau de Toilette spray with a 2.5g Jumbo Matte Lipstick in Fancy Pink. "
             "The fragrance, created by Olivier Cresp in 2019, opens juicy and tangy with raspberry and citron. "
             "Its heart of gardenia and ginger flower adds a soft, slightly spicy floral glow. "
             "It dries down on a sweet, gourmand blend of vanilla and caramel, which gives the bright fruit a warm, indulgent finish. "
             "The creamy, high-pigment matte lipstick completes a coordinated, gift-ready duo.",
     extra_blocks=[("What's Inside", ul(["Nina Ricci Nina Rouge Eau de Toilette spray, 50ml",
                                         "Nina Ricci Jumbo Matte Lipstick in Fancy Pink, 2.5g"]))],
     love=[("Scent and colour", "a fragrance and a lipstick together, so the set feels like a complete beauty treat."),
           ("Sweet but tangy", "raspberry and citron keep the caramel-vanilla base bright and playful."),
           ("Red lacquered apple", "the famous bitten Nina apple bottle in a glossy, irresistible red."),
           ("Ready to give", "gift-ready packaging makes it an easy Christmas or birthday present.")],
     faqs=[("What is in the Nina Rouge Gift Set?", "A 50ml Nina Rouge Eau de Toilette spray and a 2.5g Jumbo Matte Lipstick in the shade Fancy Pink."),
           ("What does Nina Rouge smell like?", "Fruity and gourmand: tangy raspberry and citron, a floral heart of gardenia and ginger flower, and a sweet caramel-vanilla drydown."),
           ("What is the lipstick like?", "Fancy Pink is a luminous pink shade with a creamy matte finish and high colour payoff.")],
     note="EAN 3137370351450 = Superdrug (Nina Ricci Les Belles Set – Nina Rouge 50ml EDT + Fancy Pink Jumbo Lipstick Matte). Supplier form says 'Eau de Parfum' but the supplier name and Superdrug both say EDT – listed as EDT. "
          "Lipstick weight 2.5g = supplier name only (Superdrug gives no weight). Notes = Tendance (raspberry, cedrat / gardenia, ginger flower / caramel, vanilla) + NST (raspberry, citron, gardenia, ginger flower, vanilla caramel) + Cosma; Superdrug gives a different pyramid (red berry, rose / vanilla, praline, musk) – majority used. "
          "Fruity floral gourmand = Tendance + Superdrug; NST 'floral gourmand'. Olivier Cresp + 2019 = Tendance + NST. Red lacquered bitten-apple bottle = Tendance; Women = supplier + sources.",
     seo_t="Nina Ricci Nina Rouge Eau de Toilette 50ml Gift Set – Women's",
     seo_d="Shop the Nina Ricci Nina Rouge gift set for women: 50ml Eau de Toilette and Fancy Pink matte lipstick. A fruity gourmand scent. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="Nina Rouge Eau de Toilette Gift Set",
     volume="50ml / 1.7 fl oz Eau de Toilette + 2.5g Lipstick", **EDT)

for p in P:
    t, d = p["seo"]; print(len(t), len(d), p["title"])
write_outputs(OUT)
