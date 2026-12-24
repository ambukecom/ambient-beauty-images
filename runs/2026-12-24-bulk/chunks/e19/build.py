import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e19"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
PC, PM = "Prime Collection", "Princesse Marina de Bourbon"
PC_SRC = "Prime Collection = Sterling Parfums line (Superdrug + McGrocer). "

# ---------------------------------------------------------------- 1 Mansoub EDP 100ml
frag(bc="3587925403392", vendor=PC, title="Prime Collection Mansoub Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5,
     pyr=[], family="Woody · Oriental", best_for="Evenings and cooler months – autumn and winter especially",
     hook="A rich, warm men's woody fragrance with a smooth, oriental-style character from Sterling's Prime Collection.",
     opening="Prime Collection Mansoub Eau de Parfum 100ml is a bold, refined fragrance for men from the Prime Collection by Sterling Parfums, a range that brings a designer-style feel at an accessible price. "
             "It opens with an immediate, polished warmth before moving into a richer, more exotic heart. "
             "As it settles, the scent becomes smooth and woody, leaving a lingering, grown-up trail on the skin. "
             "As an eau de parfum, it is made to be worn with confidence and to last well through an evening out.",
     love=[("Warm and bold", "a deep, woody character that feels confident without being harsh."),
           ("Made for evenings", "its rich, cosy style comes into its own on cooler nights and special occasions."),
           ("Big 100ml bottle", "plenty of fragrance for regular wear at a very approachable price."),
           ("An easy gift", "a smart choice for someone who enjoys warm, oriental-style scents.")],
     faqs=[("What kind of scent is Mansoub?", "It is a warm, woody men's fragrance with an oriental feel – rich and smooth rather than fresh or sporty."),
           ("When is the best time to wear it?", "Its depth suits evenings, dinners and the colder months best, though a light spritz can work in the daytime too."),
           ("Who makes Prime Collection fragrances?", "Prime Collection is a fragrance line from Sterling Parfums, created to offer a luxury-style scent experience at an affordable price.")],
     note="NEEDS REVIEW: no notes pyramid found on any source (Rackhams, Cosmetify, Superdrug list none) – description kept general, no notes listed. "
          "EAN 3587925403392 = Superdrug marketplace (Mansoub EDP 100ml, mp-00137596). EDP 100ml = Superdrug + Rackhams + Cosmetify. " + PC_SRC +
          "Woody = Rackhams + Cosmetify; oriental/spicy/oud = Cosmetify only (oud not mentioned in the listing). Evening/cooler months = Rackhams. "
          "Men = supplier + Rackhams + Cosmetify (Superdrug files it under unisex).",
     seo_t="Prime Collection Mansoub Eau de Parfum 100ml – Men's Woody Oriental",
     seo_d="Shop Prime Collection Mansoub 100ml Eau de Parfum for men. A rich, warm woody oriental scent made for cool evenings. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental"], pname="Mansoub Eau de Parfum")

# ---------------------------------------------------------------- 2 Maria EDP 100ml
frag(bc="3587925403361", vendor=PC, title="Prime Collection Maria Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=5,
     pyr=[], family="Floral", best_for="Everyday wear and special occasions – all year round",
     hook="An affordable, feminine floral eau de parfum from Sterling's Prime Collection, designed to feel like a designer scent.",
     opening="Prime Collection Maria Eau de Parfum 100ml is a women's fragrance from the Prime Collection by Sterling Parfums, a line created to give a luxury designer-style feel at an accessible price. "
             "It is a floral scent with a soft, feminine character that is easy to wear from morning to evening. "
             "As an eau de parfum, it gives a fuller, longer-lasting presence than a lighter eau de toilette, so a few sprays carry you through the day.",
     love=[("Feminine and easy", "a floral fragrance that suits daily wear as well as dressing up."),
           ("Generous 100ml", "a large bottle to wear every day without worrying about running out."),
           ("Designer feel, smaller price", "Sterling's Prime Collection is all about a luxurious feel at an accessible price."),
           ("Simple to gift", "a pretty, crowd-pleasing choice for birthdays, Christmas or a little treat.")],
     faqs=[("What does Maria smell like?", "It is a feminine floral fragrance. The brand has not published a detailed notes list, so we describe it in general terms rather than guess its notes."),
           ("Is it suitable for everyday wear?", "Yes. It is designed for daily wear and special occasions alike – start with a couple of sprays to pulse points."),
           ("Is Maria an eau de parfum?", "Yes. It is an eau de parfum in a 100ml spray bottle, a stronger concentration than an eau de toilette.")],
     note="NEEDS REVIEW: no notes pyramid found (Superdrug, McGrocer, Cosmetify list none) – kept general. Cosmetify note tags floral, woody, spicy, sweet (one source; only 'floral' used). "
          "EAN 3587925403361 = Superdrug marketplace (Maria EDP 100ml, mp-00137584). EDP 100ml = Superdrug + McGrocer + Cosmetify. " + PC_SRC +
          "Daily wear / special occasions = McGrocer. Women = supplier + Cosmetify (Superdrug files it under unisex).",
     seo_t="Prime Collection Maria Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Prime Collection Maria 100ml Eau de Parfum for women. A feminine floral scent for everyday wear and special occasions. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral"], pname="Maria Eau de Parfum")

# ---------------------------------------------------------------- 3 Prime Blue EDT 100ml
frag(bc="3587925403460", vendor=PC, title="Prime Collection Prime Blue Eau de Toilette 100ml", gender="Men", size="100", price="17.99", qty=5,
     pyr=[], family="Citrus · Woody", best_for="Daytime, work and casual wear – spring and summer especially",
     hook="A fresh, easy-going men's fragrance with a bright citrus feel and a clean woody finish.",
     opening="Prime Collection Prime Blue Eau de Toilette 100ml is a men's fragrance from the Prime Collection by Sterling Parfums, a line known for designer-style scents at accessible prices. "
             "It has a fresh, citrusy start that gives way to a smooth, woody base, making it a versatile everyday scent. "
             "As an eau de toilette, it is light and easy to reapply, ideal for the office, weekends and warmer days.",
     love=[("Fresh and versatile", "a clean citrus-woody style that is easy to wear from morning meetings to casual evenings."),
           ("Light to wear", "an eau de toilette that never feels heavy, even on warm days."),
           ("Value 100ml bottle", "a big bottle for spritzing freely every day."),
           ("Easy gift", "a safe, crowd-pleasing choice for anyone who likes fresh 'blue' fragrances.")],
     faqs=[("What kind of scent is Prime Blue?", "It is a fresh men's fragrance with a citrus opening and a woody base – clean, bright and easy to wear."),
           ("Is it good for everyday and office wear?", "Yes. Its fresh, light character makes it well suited to daytime, work and casual wear."),
           ("How long does an eau de toilette last?", "An eau de toilette is lighter than an eau de parfum, so it suits regular reapplication through the day; a spritz on pulse points and clothing helps it linger.")],
     note="NEEDS REVIEW: only one source found (Boohooman marketplace, SKU M3587925403460 = our EAN) – it lists notes lemon, grapefruit / vetiver, nutmeg / cedar, sandalwood, olibanum, but no second source, so notes left out and description kept general (citrus top + woody base from that page). "
          "Boohooman calls it 'Armaf Prime Blue' and files it under Eau de Parfum – supplier/stockfile say Eau de Toilette; EDT kept, please check the box (EDT vs EDP). Sterling Parfums owns Armaf and Prime Collection. "
          "No UK major retailer page found. Men = supplier + Boohooman.",
     seo_t="Prime Collection Prime Blue Eau de Toilette 100ml – Men's Citrus Woody",
     seo_d="Shop Prime Collection Prime Blue 100ml Eau de Toilette for men. A fresh citrus woody fragrance for everyday and office wear. Free UK delivery over £40.",
     of=["Citrus", "Woody"], fr=["Citrus", "Woody", "Fresh"], pname="Prime Blue Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Timeless Oud EDP 100ml
frag(bc="3587925403484", vendor=PC, title="Prime Collection Timeless Oud Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=1,
     pyr=[], family="Woody · Oud", best_for="Evenings and cooler months – autumn and winter especially",
     hook="A deep, enduring oud fragrance for men – smooth, woody and warm, with a refined, earthy dry-down.",
     opening="Prime Collection Timeless Oud Eau de Parfum 100ml is a men's fragrance from the Prime Collection by Sterling Parfums, built around oud as its defining note. "
             "It opens smooth and enveloping, grows richer and slightly mysterious at the heart, and settles into a warm, earthy woody finish that stays close to the skin. "
             "True to its name, the oud gives it a rich, deep and lasting character rather than a fleeting freshness. "
             "As an eau de parfum, it has the depth and staying power for evenings out.",
     love=[("Oud at the centre", "a rich, woody oud character that feels classic and grown-up."),
           ("Warm and refined", "smooth rather than smoky, with an earthy finish that sits close to the skin."),
           ("Evening-ready", "its depth makes it a natural choice for dinners, events and cold nights."),
           ("Affordable oud", "an easy way to enjoy an oud-style scent in a full 100ml bottle.")],
     faqs=[("What does Timeless Oud smell like?", "Warm, woody and deep, with oud as its main character – it opens smoothly and dries down to a refined, earthy wood finish."),
           ("Is it too heavy for daytime?", "It is a rich scent best suited to evenings and cooler weather; for daytime, one or two sprays are plenty."),
           ("Is it a good introduction to oud fragrances?", "Yes. Its smooth, rounded style is approachable for anyone curious about oud without paying niche prices.")],
     note="NEEDS REVIEW: no notes pyramid confirmed by 2 sources – TJC lists spices, citrus / oud, cedar / amber, woody (one source), Rackhams, Cosmetify, Superdrug, McGrocer list none; kept general. "
          "EAN 3587925403484 = Superdrug marketplace (Timeless Oud EDP 100ml, mp-00137592). EDP 100ml = Superdrug + Rackhams + TJC + McGrocer. " + PC_SRC +
          "Oud as defining note = Rackhams + McGrocer ('rich, deep and enduring') + Cosmetify (oud tag); woody = Rackhams + Cosmetify; development (smooth opening, richer heart, earthy dry-down) = Rackhams. "
          "TJC's '24-hour wear' claim left out. Men = supplier + Rackhams + Superdrug + Cosmetify. Supplier stock only 1.",
     seo_t="Prime Collection Timeless Oud Eau de Parfum 100ml – Men's Woody Oud",
     seo_d="Shop Prime Collection Timeless Oud 100ml Eau de Parfum for men. A rich, warm woody oud fragrance with a refined, earthy finish. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody"], pname="Timeless Oud Eau de Parfum")

# ---------------------------------------------------------------- 5 Asteria EDP 30ml
frag(bc="3494800520047", vendor=PM, title="Princesse Marina de Bourbon Asteria Eau de Parfum 30ml", gender="Women", size="30", price="23.49", qty=5,
     pyr=[("Top", "Plum, Juniper"), ("Heart", "Peony, Clove, Rose"), ("Base", "Amber, Cedar, Sandalwood, Musk")],
     family="Floral · Fruity · Spicy", best_for="Daytime, dates and elegant evenings – autumn and winter especially",
     hook="A soft, elegant spicy floral – juicy plum, a peony-and-rose heart warmed by clove, and a cosy amber-sandalwood finish.",
     opening="Princesse Marina de Bourbon Asteria Eau de Parfum 30ml is a refined, feminine fragrance for women with a fruity, softly spicy floral character. "
             "It opens with ripe plum lifted by a crisp touch of juniper. "
             "The heart is a feminine bouquet of peony and rose, given a gentle spicy warmth by clove. "
             "It dries down on amber, cedar, sandalwood and musk for a soft, cosy and elegant finish. "
             "As an eau de parfum in a handy 30ml size, it is ideal for the handbag or for trying a new signature.",
     love=[("Soft spice, pretty florals", "clove adds warmth to peony and rose without making it heavy."),
           ("Cosy finish", "amber, sandalwood and musk give it a comforting, close-to-the-skin trail."),
           ("Handbag size", "a compact 30ml bottle for top-ups on the go or for travel."),
           ("A graceful gift", "an elegant, affordable present for someone who loves feminine florals.")],
     faqs=[("What does Asteria smell like?", "Fruity and softly spicy at first, with plum and juniper, then a rosy peony heart with a hint of clove, settling into warm amber, woods and musk."),
           ("Is Asteria a heavy fragrance?", "No. It is warm and cosy but soft, so it works in the daytime as well as on cooler evenings."),
           ("Is 30ml a good size to buy?", "Yes. It is perfect for trying the scent, keeping in a handbag or taking away on holiday.")],
     note="Notes = Fragrance Market + ScentVerdict (identical: plum, juniper / peony, clove, rose / amber, cedar, sandalwood, musk); FragranceX attribute table broadly agrees (plum, peony, cedar, sandalwood, amber, musk) but its description/FAQ and perfume.com give different pyramids – majority used. "
          "Floral spicy = Fragrance Market; floral fruity = perfume.com + FragranceX (floral). Launch year left out (2003 vs 2019 conflict). EDP = all sources; 30ml in FragranceX size table. "
          "Supplier EAN 3494800520047 not found online (3494800 = Marina de Bourbon prefix). Women = supplier + all sources.",
     seo_t="Princesse Marina de Bourbon Asteria Eau de Parfum 30ml – Women's",
     seo_d="Shop Princesse Marina de Bourbon Asteria 30ml Eau de Parfum for women. A soft spicy floral with plum, peony, rose and amber. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Spicy"], fr=["Floral", "Fruity", "Rose", "Spicy"], pname="Asteria Eau de Parfum")

# ---------------------------------------------------------------- 6 Royal Marina Turquoise EDP 50ml
frag(bc="3494800023029", vendor=PM, title="Princesse Marina de Bourbon Royal Marina Turquoise Eau de Parfum 50ml", gender="Women", size="50", price="28.49", qty=5,
     pyr=[("Top", "Green Apple, Peach, Green Notes"), ("Heart", "Lily of the Valley, Magnolia, Jasmine"), ("Base", "Sandalwood, Vanilla, Musk")],
     family="Floral · Fruity · Fresh", best_for="Daytime, holidays and warm days – spring and summer especially",
     hook="A bright, fresh fruity floral – crisp green apple and peach over airy white flowers and a soft vanilla-musk base.",
     opening="Princesse Marina de Bourbon Royal Marina Turquoise Eau de Parfum 50ml is a fresh, feminine fragrance for women from the Royal Marina collection, launched in 2015. "
             "It opens crisp and juicy with green apple, ripe peach and green notes. "
             "The heart turns clean and airy with lily of the valley, magnolia and jasmine. "
             "It settles on sandalwood, vanilla and musk for a soft, warm and comforting finish. "
             "Like its turquoise name suggests, it has a light, sunny freshness that suits warmer days.",
     love=[("Fresh and juicy", "green apple and peach give it a lively, uplifting start."),
           ("Clean white florals", "lily of the valley, magnolia and jasmine keep it bright and elegant."),
           ("Soft, warm finish", "vanilla and musk round it off gently, so it never feels sharp."),
           ("Summer favourite", "a cheerful scent for holidays, weekends and sunny days – and a lovely gift.")],
     faqs=[("What does Royal Marina Turquoise smell like?", "Crisp and fruity at first with green apple and peach, then a clean bouquet of white flowers, finishing soft and warm with sandalwood, vanilla and musk."),
           ("Is it a summer fragrance?", "It shines in spring and summer thanks to its fresh, fruity-floral character, but its soft base makes it easy to wear all year."),
           ("Is the 50ml a good size?", "Yes. 50ml is a practical everyday size – enough for regular wear, and compact enough to fit easily on a dressing table or in a weekend bag.")],
     note="Notes = Osmoz + FragranceX + Perfumania (green apple, peach, green notes / lily of the valley, magnolia, jasmine / sandalwood, vanilla, musk; Osmoz adds water fruit, Perfumania adds fruity + woody notes – left out). "
          "Floral fruity = Osmoz + Perfumania; fresh = FragranceX. 2015 = Osmoz + FragranceX. EDP 50ml = Perfumania (1.7oz). Bottle detail (Osmoz only) left out. "
          "Supplier EAN 3494800023029 not found online (3494800 = Marina de Bourbon prefix). Women = supplier + all sources.",
     seo_t="Princesse Marina de Bourbon Royal Marina Turquoise Eau de Parfum 50ml",
     seo_d="Shop Princesse Marina de Bourbon Royal Marina Turquoise 50ml Eau de Parfum for women. A fresh, fruity floral with green apple, peach and jasmine.",
     of=["Floral", "Fruity", "Fresh"], fr=["Floral", "Fruity", "Jasmine", "Vanilla", "Fresh"], pname="Royal Marina Turquoise Eau de Parfum")

# ---------------------------------------------------------------- 7 Symbol Royal EDP 50ml
frag(bc="3494800019022", vendor=PM, title="Princesse Marina de Bourbon Symbol Royal Eau de Parfum 50ml", gender="Women", size="50", price="28.49", qty=5,
     pyr=[("Top", "Peach, Raspberry"), ("Heart", "Orange Blossom, Peony"), ("Base", "Amber, Praline, Patchouli")],
     family="Floral · Fruity · Gourmand", best_for="Evenings, dates and celebrations – autumn and winter especially",
     hook="A sweet, sensual fruity floral – juicy peach and raspberry, soft orange blossom and peony, and a warm praline-amber base.",
     opening="Princesse Marina de Bourbon Symbol Royal Eau de Parfum 50ml is a warm, elegant women's fragrance launched in 2020. "
             "It opens sweet and juicy with peach and raspberry. "
             "The heart softens into orange blossom and peony, fresh and gently floral. "
             "It dries down on amber, praline and patchouli, giving a warm, slightly gourmand and earthy finish that feels sensual and grown-up. "
             "As an eau de parfum, it has a lovely, lasting presence for evenings and special occasions.",
     love=[("Sweet but elegant", "praline adds a touch of gourmand warmth without becoming sugary."),
           ("Fruit and flowers", "peach and raspberry brighten a soft orange blossom and peony heart."),
           ("Sensual finish", "amber and patchouli leave a warm, earthy trail."),
           ("Royal-worthy gift", "a regal-feeling present for birthdays, Christmas or an anniversary.")],
     faqs=[("What does Symbol Royal smell like?", "Juicy peach and raspberry first, then a soft floral heart of orange blossom and peony, settling into warm praline, amber and patchouli."),
           ("Is it a gourmand fragrance?", "Partly. It is a fruity floral at heart, with a praline and amber base that adds a sweet, gourmand warmth."),
           ("Is Symbol Royal the same as Symbol for a Lady?", "No. Symbol Royal is its own fragrance with its own peach, raspberry and praline composition, so check the name on the bottle if you are looking for a specific one.")],
     note="Notes = FragranceNet + ScentVerdict (identical) + FragranceX (adds pear, untiered): peach, raspberry / orange blossom, peony / amber, praline, patchouli. 2020 = FragranceNet + ScentVerdict. "
          "Floral fruity = FragranceNet; fruity gourmand = FragranceX; 'touch gourmand' = ScentVerdict. EDP 50ml = FragranceX (1.7oz). "
          "Parfumo lists a men's 'Symbol Royal' (2022) with different, partly nonsensical note names – unreliable, ignored. Not Symbol for a Lady (separate scent). "
          "Supplier EAN 3494800019022 not found online (3494800 = Marina de Bourbon prefix). Women = supplier + FragranceNet + FragranceX + ScentVerdict.",
     seo_t="Princesse Marina de Bourbon Symbol Royal Eau de Parfum 50ml – Women's",
     seo_d="Shop Princesse Marina de Bourbon Symbol Royal 50ml Eau de Parfum for women. A sweet fruity floral with peach, peony and praline. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Gourmand"], fr=["Floral", "Fruity"], pname="Symbol Royal Eau de Parfum")

# needs-review flags
for p in P:
    if p["note"].startswith("NEEDS REVIEW"): p["status"] = "needs-review"
for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
