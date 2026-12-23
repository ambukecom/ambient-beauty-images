import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
G = "Guess"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Guess 1981 EDT 100ml (W)
frag(bc="0085715321510", vendor=G, title="Guess 1981 Eau de Toilette 100ml", gender="Women", size="100", price="31.49", qty=5,
     pyr=[("Top", "Ambrette, Violet"), ("Heart", "Jasmine, Pear"), ("Base", "Musk, Cedarwood, Sandalwood")],
     family="Floral · Woody · Musky", best_for="Everyday and daytime wear – spring and summer especially",
     hook="A soft, airy floral-woody scent – powdery violet and ambrette, a sweet touch of pear and a clean musk-and-cedar finish.",
     opening="Guess 1981 Eau de Toilette 100ml is a feminine floral fragrance for women with a gentle woody undertone, named after 1981, the year Guess was founded. "
             "It opens fresh and airy with ambrette seed and violet, giving a soft, slightly powdery first impression. "
             "The heart turns sweeter and more feminine as jasmine meets juicy pear. "
             "It settles into a warm, skin-like base of musk, cedarwood and sandalwood that keeps the whole composition relaxed and easy to wear. "
             "As an eau de toilette, it is a light, comfortable scent made for wearing every day.",
     love=[("A nod to the brand's roots", "named after the year Guess began, with a laid-back, denim-casual spirit."),
           ("Soft rather than loud", "a gentle floral-musk character that suits the office, errands and weekends alike."),
           ("Generous 100ml bottle", "plenty of fragrance for anyone who wants an everyday signature."),
           ("An easy gift", "a pretty, uncomplicated scent that is simple to choose for someone who likes soft florals.")],
     faqs=[("Why is it called 1981?", "1981 is the year the Guess brand was founded in Los Angeles; the fragrance celebrates that heritage."),
           ("Is Guess 1981 the same as 1981 Los Angeles?", "No. 1981 Los Angeles is a separate fragrance in the same family. This is the original Guess 1981 Eau de Toilette for women."),
           ("Is it a strong fragrance?", "It is an eau de toilette with a soft floral-musky character, so it sits closer to the skin than an eau de parfum and is easy to reapply through the day.")],
     note="Name/size 100ml EDT women = Notino UK (1981 EDT for women, 100ml and 50ml) + FragranceX (3.4oz EDT). EAN 0085715321510 not found on any retailer page (no online match) – supplier value used. "
          "Notes = Notino + FragranceX agree on ambrette, violet / jasmine, pear / musk, cedar; sandalwood listed by both (Notino heart, FragranceX base) – placed in base. Amber (Notino only) left out. "
          "Floral woody = Notino + FragranceX ('woody floral musk'). 2017 launch and name after 1981 founding = Notino + FragranceX (year not used in copy). Parfumo page gave garbled notes – ignored. Women = supplier + sources.",
     seo_t="Guess 1981 Eau de Toilette 100ml – Women's Floral Woody Musk",
     seo_d="Shop Guess 1981 100ml Eau de Toilette for women. A soft floral woody scent with violet, jasmine, pear and cedar musk. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Fruity", "Woody"], pname="1981 Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Amore Venezia EDT 100ml (U)
frag(bc="0085715002358", vendor=G, title="Guess Amore Venezia Eau de Toilette 100ml", gender="Unisex", size="100", price="26.99", qty=1,
     pyr=[("Top", "Bergamot, Pink Pepper, Juniper Berry"), ("Heart", "Orris, Rose, Peony"), ("Base", "Olibanum, Suede, Vanilla")],
     family="Floral · Amber", best_for="Evenings, dates and city weekends – autumn and winter especially",
     hook="A romantic, softly smoky floral amber inspired by Venice – sparkling bergamot and pink pepper, powdery orris and rose, and a creamy suede-vanilla trail.",
     opening="Guess Amore Venezia Eau de Toilette 100ml is a unisex floral amber fragrance from the Guess Amore collection, created to be worn by anyone and named after the city of Venice. "
             "It opens with bright bergamot lifted by pink pepper and juniper berry. "
             "The heart is powdery and romantic, with orris, rose and peony. "
             "It dries down to a smoky, creamy base of olibanum, soft suede and vanilla – the mysterious, candle-lit side of Venice that the name promises. "
             "As an eau de toilette, it wears with a smooth, moderate presence.",
     love=[("Venice in a bottle", "a romantic, slightly mysterious mood inspired by one of Italy's most atmospheric cities."),
           ("Made to share", "a genuinely unisex floral amber that works equally well on him or her."),
           ("Smoke meets softness", "incense and suede give the powdery florals an intriguing, grown-up edge."),
           ("Collector's piece", "part of the Guess Amore collection – a lovely find, as UK stockists are thinning out.")],
     faqs=[("Is Amore Venezia for men or women?", "It is designed as a unisex fragrance, so anyone can wear it – the floral heart is balanced by smoky olibanum and suede."),
           ("What does Amore Venezia smell like?", "Fresh and peppery at first, then powdery iris and rose, finishing warm and creamy with incense, suede and vanilla."),
           ("Which other scents are in the Guess Amore collection?", "Amore Venezia sits alongside other city-inspired Amore scents such as Amore Capri, each with its own character.")],
     note="EAN 0085715002358 = The Perfume Shop (Amore Venezia EDT 100ml, also lists 0085715323606) + Tendance-parfums image file name. Notes = Interparfums (licensee) + The Perfume Shop + Tendance (identical pyramid). "
          "Floral amber = Interparfums + Tendance. Unisex = supplier + Tendance + Interparfums ('meant to be worn by anyone'). Venice inspiration = TPS + Tendance. "
          "TPS marks it discontinued. Amore Capri named as collection sibling from our own store listing (Guess Amore Capri EDT) – please check.",
     seo_t="Guess Amore Venezia Eau de Toilette 100ml – Unisex Floral Amber",
     seo_d="Shop Guess Amore Venezia 100ml Eau de Toilette, a unisex floral amber scent with pink pepper, orris, rose and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental"], fr=["Floral", "Rose", "Vanilla", "Spicy"], pname="Amore Venezia Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Bella Vita EDP 100ml (W)
frag(bc="0085715333001", vendor=G, title="Guess Bella Vita Eau de Parfum 100ml", gender="Women", size="100", price="34.99", qty=4,
     pyr=[("Top", "Black Currant, Sour Cherry, Italian Lemon"), ("Heart", "Tuberose, Jasmine, Vanilla Orchid"), ("Base", "Praline, Tonka Bean, Amberwood, Musk")],
     family="Fruity · Floral · Gourmand", best_for="Evenings out and special occasions – autumn and winter especially",
     hook="A sparkling fruity floral with a sweet heart – juicy cherry and lemon, creamy tuberose, and a warm praline-tonka finish.",
     opening="Guess Bella Vita Eau de Parfum 100ml is a fruity floral fragrance for women, inspired by sunny Southern California and the Mediterranean 'good life' its name means in Italian. "
             "It opens bright and zesty with Italian lemon, black currant and sour cherry. "
             "The heart is creamy and feminine, built on tuberose, jasmine and vanilla orchid. "
             "It melts into a comforting base of praline, tonka bean, amberwood and musk that gives the scent its sweet, gourmand warmth. "
             "As an eau de parfum, it leaves a richer, more lasting trail than a lighter eau de toilette.",
     love=[("La dolce vita mood", "a joyful, confident fragrance that feels like a sunny Mediterranean evening."),
           ("Sweet but polished", "praline and tonka add warmth without hiding the bright fruit and white florals."),
           ("Rich eau de parfum", "a fuller concentration that gives the sweet base a lasting, comforting trail."),
           ("A crowd-pleasing gift", "fruity, floral and sweet – an easy present for someone who loves feminine scents.")],
     faqs=[("What does Bella Vita smell like?", "Juicy and sparkling at first with cherry, black currant and lemon, then creamy tuberose and jasmine, settling into warm, sweet praline and tonka."),
           ("Is it a sweet fragrance?", "Yes, it has a gourmand side from praline and tonka bean, but the citrus opening and white florals keep it bright rather than sugary."),
           ("Is this the same as La Mia Bella Vita or Bella Vita Rosa?", "No. This is the original Bella Vita Eau de Parfum. Bella Vita Rosa and La Mia Bella Vita are separate fragrances in the same family.")],
     note="EAN 0085715333001 = Dis-Chem ZA (Bella Vita EDP 100ml, barcode 85715333001); stockfile also lists 0171715333001. 100ml EDP women = Dis-Chem + Notino UK + Guess AU. "
          "Notes = Tendance + Notino (identical except black currant, which Notino lists and Dis-Chem confirms as cassis; Guess AU confirms cherry, tuberose, tonka). "
          "Fruity floral = Notino + Tendance + Dis-Chem; gourmand = Tendance (+ Guess AU 'fruity floral oriental'). SoCal/Mediterranean inspiration = Tendance only (kept as brand story; please check); peony medallion bottle (Tendance only) not used. "
          "Perfumers C. Hassan/V. Garnuch-Mentzel (Tendance; Notino names Hassan) not used. Women = supplier + sources.",
     seo_t="Guess Bella Vita Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Guess Bella Vita 100ml Eau de Parfum for women. A fruity floral gourmand with cherry, tuberose, praline and tonka. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla", "Citrus"], pname="Bella Vita Eau de Parfum")

# ---------------------------------------------------------------- 4 Dare for Men EDT 30ml (M)
frag(bc="0085715321237", vendor=G, title="Guess Dare for Men Eau de Toilette 30ml", gender="Men", size="30", price="16.99", qty=5,
     pyr=[("Top", "Bergamot, White Pepper, Juniper Berries"), ("Heart", "Cashmere Wood, Jasmine, Geranium"), ("Base", "Musk, Patchouli, Cedarwood")],
     family="Woody · Spicy · Fresh", best_for="Daytime, work and casual evenings – all year round",
     hook="A fresh, spicy-woody scent with attitude – bergamot and white pepper over cashmere wood, finishing on patchouli and cedar.",
     opening="Guess Dare for Men Eau de Toilette 30ml is a woody spicy fragrance for men, made for a confident, adventurous character. "
             "It opens fresh and lively with bergamot, white pepper and juniper berries. "
             "The heart warms up with smooth cashmere wood, jasmine and geranium, adding a sensual, slightly floral edge. "
             "It dries down to a woody base of musk, patchouli and cedarwood that gives the scent its grounded, masculine finish – the bold side the name 'Dare' suggests. "
             "As an eau de toilette, it is fresh and versatile for everyday wear.",
     love=[("Bold but easy", "spice and woods give it character, while the fresh opening keeps it wearable day to day."),
           ("Pocket-friendly 30ml", "a compact bottle that fits a gym bag, desk drawer or travel kit."),
           ("Try before you commit", "a smaller size that is ideal for discovering Dare before buying the 100ml."),
           ("Great value gift", "an affordable present or stocking filler for men who like woody fragrances.")],
     faqs=[("What does Guess Dare for Men smell like?", "Fresh and peppery at first, then warm cashmere wood with a hint of jasmine and geranium, finishing on earthy patchouli and cedar."),
           ("Is Dare for Men different from Guess Dare?", "Yes. Guess Dare for Men is the men's eau de toilette; Guess Dare (without 'for Men') is a separate women's fragrance."),
           ("Is 30ml a good size?", "30ml is a handy travel and starter size – perfect if you want to carry it with you or try the scent before choosing a larger bottle.")],
     note="Dare for Men EDT exists in 30ml = Dealmoon/Nordstrom Rack listing (30 ml); 100ml = Notino + Tendance + FragranceX. EAN 0085715321237 not found online (our existing 100ml has 0085715321213, same series) – supplier value used. "
          "Notes = Notino + Tendance + FragranceX (bergamot, white pepper, juniper / cashmere wood, jasmine, geranium [Tendance + FX] / musk, patchouli, cedar). "
          "Woody spicy = Notino + Tendance; fresh = FragranceX. Perfumer J. Huclier (Tendance only) and 2016 (FragranceX only) not used. Men = supplier + sources. Guess Dare women's = separate product in our store.",
     seo_t="Guess Dare for Men Eau de Toilette 30ml – Men's Woody Spicy",
     seo_d="Shop Guess Dare for Men 30ml Eau de Toilette. A fresh woody spicy fragrance with bergamot, white pepper, patchouli and cedar. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Fresh"], fr=["Woody", "Spicy", "Citrus"], pname="Dare for Men Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Seductive EDT 75ml (W)
frag(bc="0085715320117", vendor=G, title="Guess Seductive Eau de Toilette 75ml", gender="Women", size="75", price="27.99", qty=5,
     pyr=[("Top", "Bergamot, Blackcurrant, Pear"), ("Heart", "Jasmine, Orange Blossom, Orris"), ("Base", "Vanilla, Olibanum, Cashmere Wood")],
     family="Fruity · Floral", best_for="Evenings and nights out – all year round",
     hook="A sparkling, sexy fruity floral – crisp pear and blackcurrant, a heart of jasmine and iris, and a warm vanilla-incense glow.",
     opening="Guess Seductive Eau de Toilette 75ml is the original Seductive fragrance for women, a glamorous fruity floral created by perfumer Véronique Nyberg. "
             "It opens with sparkling bergamot, blackcurrant and crisp pear. "
             "The heart is built around orris, wrapped in jasmine and orange blossom for a soft, sensual femininity. "
             "It settles on vanilla, olibanum and cashmere wood, a warm, slightly smoky base that gives the scent its seductive, lingering finish. "
             "As an eau de toilette, it is light enough for day yet alluring enough for evenings.",
     love=[("The original Seductive", "the scent that started the much-loved Guess Seductive family."),
           ("Glamour without effort", "fruit and florals up top, warmth and allure underneath – it simply works."),
           ("Day-to-night versatility", "fresh enough for daytime, with a sensual base that comes alive after dark."),
           ("A safe-bet gift", "a classic, feminine Guess fragrance that most lovers of fruity florals will enjoy.")],
     faqs=[("What does Guess Seductive smell like?", "Juicy and bright at first with pear and blackcurrant, then softly floral and powdery with jasmine and iris, finishing warm with vanilla and incense."),
           ("Is this the original Guess Seductive?", "Yes. This is the original Seductive for women – not Seductive Noir, Red, Blue, Charm or the men's Seductive Homme."),
           ("Can I wear it every day?", "Yes. As an eau de toilette it is easy to wear in the daytime, and its warm vanilla base makes it a natural choice for evenings too.")],
     note="Supplier name 'Guess Guess Seductive' = original Guess Seductive for women. 75ml EDT = Notino UK + Tendance + Woolworths ZA. EAN 0085715320117 not found online; stockfile also lists 3607341795724 (older Coty-era code). "
          "Notes = Notino + Tendance + Woolworths (bergamot, blackcurrant [Notino+Woolworths], pear / jasmine, orange blossom, orris / vanilla, olibanum, cashmere wood [Tendance+Woolworths]). "
          "Fruity floral = Notino + Tendance. 2010 (Notino only) not used; perfumer V. Nyberg = Notino + Tendance. Orris-centred = Tendance + Woolworths. Women = supplier + sources.",
     seo_t="Guess Seductive Eau de Toilette 75ml – Women's Fruity Floral",
     seo_d="Shop Guess Seductive 75ml Eau de Toilette for women. A sparkling fruity floral with pear, jasmine, iris and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Jasmine", "Vanilla"], pname="Seductive Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Seductive Blue EDT 75ml (W)
frag(bc="0085715324283", vendor=G, title="Guess Seductive Blue Eau de Toilette 75ml", gender="Women", size="75", price="29.49", qty=4,
     pyr=[("Top", "Pear, Bergamot"), ("Heart", "Peony, Rosewater, Freesia, Cyclamen"), ("Base", "Plum, Amber, Patchouli, Musk")],
     family="Fruity · Floral · Woody", best_for="Daytime and evenings – spring and summer especially",
     hook="A dewy, fruity floral with a cool, fresh feel – crisp pear, rosewater and peony over a silky musk and patchouli base.",
     opening="Guess Seductive Blue Eau de Toilette 75ml is a fruity floral fragrance for women, a fresher, more airy take on the Seductive family. "
             "It opens with crisp pear and Italian bergamot. "
             "A watery, dewy floral heart follows with peony petals, rosewater, freesia and cyclamen, which gives the 'Blue' its clean, fresh mood. "
             "The drydown turns sensual and warm with plum, amber, patchouli and silky musk. "
             "As an eau de toilette, it is light and fresh, ideal for daytime wear and warmer weather.",
     love=[("Fresh and feminine", "dewy florals and cool rosewater make it feel bright and clean."),
           ("Seductive, cooled down", "the allure of the Seductive line in a lighter, breezier style."),
           ("Soft, lasting drydown", "plum, patchouli and musk give the fresh florals a gently warm finish."),
           ("A lovely summer gift", "a fresh floral that suits someone who prefers lighter fragrances.")],
     faqs=[("What does Seductive Blue for women smell like?", "Crisp and fruity at first with pear and bergamot, then dewy and floral with peony and rosewater, finishing softly warm with plum, patchouli and musk."),
           ("Is this the same as Seductive Homme Blue?", "No. This is Seductive Blue for women. Seductive Homme Blue is the separate men's fragrance."),
           ("When is it best worn?", "It shines in spring and summer and in the daytime, though its musky, patchouli base also carries it into the evening.")],
     note="75ml EDT women = Guess AU (Seductive Blue for Women EDT 75ml, product code GSF32428 = matches EAN 0085715324283) + Notino UK (30/50/75ml). "
          "Notes = Guess AU + Notino (pear, bergamot / peony, rosewater, freesia, cyclamen / plum, amber, patchouli, musk). Fruity floral = Notino + Guess AU copy; woody/aquatic = Notino. "
          "Not the men's Seductive Homme Blue (already in store). Women = supplier + sources.",
     seo_t="Guess Seductive Blue Eau de Toilette 75ml – Women's Fruity Floral",
     seo_d="Shop Guess Seductive Blue 75ml Eau de Toilette for women. A fresh fruity floral with pear, peony, rosewater and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Fresh"], fr=["Fruity", "Floral", "Rose", "Fresh"], pname="Seductive Blue Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Seductive Charm EDT 75ml (W)
frag(bc="0085715331502", vendor=G, title="Guess Seductive Charm Eau de Toilette 75ml", gender="Women", size="75", price="30.49", qty=5,
     pyr=[("Top", "Grapefruit, Apple"), ("Heart", "Water Lily, Freesia, Peony, Frangipani"), ("Base", "Musk, Sandalwood, Amber")],
     family="Fruity · Floral · Musky", best_for="Daytime and everyday wear – spring especially",
     hook="A juicy, sunny floral – zesty grapefruit and apple, a bouquet of water lily and frangipani, and a soft musk-sandalwood finish.",
     opening="Guess Seductive Charm Eau de Toilette 75ml is a fruity floral fragrance for women, a fresh and light addition to the Guess Seductive collection. "
             "It opens juicy and bright with grapefruit and apple. "
             "The heart blooms with water lily, freesia, peony and frangipani, like a sunny spring garden. "
             "It settles on a warm, gently woody base of musk, sandalwood and amber that keeps the charm soft and close. "
             "As an eau de toilette, it is a light, cheerful scent to wear every day.",
     love=[("Light-hearted and fresh", "zesty fruit and watery florals make it feel uplifting and easy."),
           ("Soft, warm finish", "musk and sandalwood add comfort so it never feels thin or sharp."),
           ("Easy everyday wear", "a carefree scent for work, weekends and spring days out."),
           ("A sweet gift", "a cheerful fruity floral from a brand many fragrance lovers already know.")],
     faqs=[("What does Seductive Charm smell like?", "Bright and juicy with grapefruit and apple, then a fresh floral heart of water lily, freesia, peony and frangipani, drying down to soft musk, sandalwood and amber."),
           ("How does it differ from the original Guess Seductive?", "The original Seductive is warmer and more sensual with iris and vanilla; Seductive Charm is fresher and fruitier, built around grapefruit and watery florals."),
           ("Is it suitable for daytime?", "Yes. Its fresh, fruity character makes it ideal for daytime and everyday wear, especially in spring.")],
     note="EAN 0085715331502 = Sharaf DG UAE (Seductive Charm EDT 75ml, model no. 85715331502). 75ml EDT women = Sharaf DG + FragranceX + Notino UK. "
          "Notes = FragranceX + Sharaf DG + makeup.uk (grapefruit, apple / water lily, freesia, peony, frangipani-plumeria / musk, sandalwood, amber); Notino gives a shorter, partly different list (grapefruit, freesia, amber) – majority used. "
          "Fruity floral = FragranceX + makeup.uk; spring = FragranceX. 2022 (makeup.uk only) not used. Women = supplier + sources.",
     seo_t="Guess Seductive Charm Eau de Toilette 75ml – Women's Fruity Floral",
     seo_d="Shop Guess Seductive Charm 75ml Eau de Toilette for women. A juicy fruity floral with grapefruit, water lily and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Musky"], fr=["Fruity", "Floral", "Citrus", "Sandalwood"], pname="Seductive Charm Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 8 Uomo Intenso EDP 100ml (M)
frag(bc="0085715002501", vendor=G, title="Guess Uomo Intenso Eau de Parfum 100ml", gender="Men", size="100", price="31.99", qty=3,
     pyr=[("Top", "Ozone, Bergamot, Mint, Armoise"), ("Heart", "Lavender, Thyme, Orange Blossom, Cinnamon, Sage"), ("Base", "Benzoin, Sandalwood, Tonka Bean, Amber")],
     family="Amber · Fougère · Aromatic", best_for="Evenings, dates and colder months – autumn and winter especially",
     hook="A rich, aromatic amber fougère – cool mint and bergamot, a lavender-and-cinnamon heart, and a deep benzoin-tonka base.",
     opening="Guess Uomo Intenso Eau de Parfum 100ml is an amber fougère for men, a deeper, warmer interpretation of Guess Uomo. "
             "It opens fresh and invigorating with ozonic notes, bergamot, mint leaf and armoise. "
             "The aromatic heart brings lavender, thyme and sage, warmed by orange blossom and cinnamon bark. "
             "It dries down to benzoin, sandalwood, tonka bean and amber – this rich, resinous base is what makes it 'Intenso', giving it more depth and warmth than the original. "
             "As an eau de parfum, it is made for a longer-lasting presence.",
     love=[("Fresh start, warm finish", "an invigorating minty opening that turns into a smooth, ambery trail."),
           ("A modern fougère", "classic lavender and herbs with a sweeter, resinous twist."),
           ("Evening-ready intensity", "the richer eau de parfum concentration suits dates and nights out."),
           ("A great gift for him", "an easy pick for men who like aromatic, warm fragrances.")],
     faqs=[("How is Uomo Intenso different from Guess Uomo?", "Uomo Intenso is an eau de parfum with a warmer, more ambery and resinous base of benzoin, tonka and amber, while the original Uomo eau de toilette is lighter."),
           ("What does Guess Uomo Intenso smell like?", "Cool and fresh at first with mint and bergamot, then aromatic lavender, herbs and a touch of cinnamon, finishing sweet and warm with tonka, benzoin and sandalwood."),
           ("Is it suitable for daytime?", "It can be worn in the day with a light hand, but its rich amber base makes it especially good for evenings and the cooler months.")],
     note="EAN 0085715002501 = Dis-Chem ZA (Uomo Intenso EDP 100ml, barcode 085715002501); stockfile also lists 0085715326706 (not verified). Supplier name 'GUESS Uomo Intenso Men' – title normalised. "
          "Notes = Interparfums (licensee) + Dis-Chem (identical: fresh ozone, bergamot, mint leaf, armoise / lavender, thyme, orange blossom, cinnamon bark, sage / benzoin, sandalwood, tonka, Amber Xtreme). "
          "Amber fougère = Interparfums; aromatic fougère = Dis-Chem. Perfumer J-M Chaillan (Interparfums only) not used. Men = supplier + sources.",
     seo_t="Guess Uomo Intenso Eau de Parfum 100ml – Men's Amber Fougère",
     seo_d="Shop Guess Uomo Intenso 100ml Eau de Parfum for men. A rich amber fougère with mint, lavender, cinnamon and tonka bean. Free UK delivery over £40.",
     of=["Fougere", "Oriental", "Aromatic"], fr=["Lavender", "Spicy", "Sandalwood", "Fresh"], pname="Uomo Intenso Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c03")
