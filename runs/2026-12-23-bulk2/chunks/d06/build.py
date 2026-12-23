import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
C = "Cuba"

# ---------------------------------------------------------------- 1 Exclusive EDT 100ml (W)
frag(bc="5425039223728", vendor=C, title="Cuba Exclusive Eau de Toilette 100ml", gender="Women", size="100", price="16.49", qty=1, **EDT,
     pyr=[("Top", "Bergamot, Rhubarb, Lychee"), ("Heart", "Peony, Rose, Petalia, Nutmeg"), ("Base", "Cashmeran, Cedar, Vetiver, Musk")],
     family="Floral · Fruity · Musky", best_for="Everyday wear, daytime and the office – spring and summer especially",
     hook="A soft, modern fruity floral – tangy rhubarb and juicy lychee opening onto peony and rose over a clean, woody musk.",
     opening="Cuba Exclusive Eau de Toilette 100ml is a light, feminine fragrance for women from the Cuba Paris range. "
             "It opens fresh and a little tart, with bergamot, rhubarb and lychee giving a bright, fruity sparkle. "
             "The heart turns soft and petal-like, with peony, rose and petalia warmed by a pinch of nutmeg. "
             "It dries down on cashmeran, cedar, vetiver and musk for a smooth, powdery-woody skin scent. "
             "As an eau de toilette, it is easy to spritz generously and refresh through the day.",
     love=[("Fresh but feminine", "the fruity opening keeps the rose and peony heart light and youthful rather than old-fashioned."),
           ("Easy everyday scent", "soft enough for the office, the school run or weekend plans."),
           ("Big bottle, small price", "a generous 100ml that makes daily wear easy without worrying about running out."),
           ("Stocking-filler friendly", "an affordable treat for anyone who likes clean, pretty florals.")],
     faqs=[("What does Cuba Exclusive smell like?", "Like a bowl of fresh rhubarb and lychee beside a vase of peonies and roses – fruity and bright at first, then soft, powdery and musky."),
           ("Is Cuba Exclusive a heavy fragrance?", "No. It is a light, airy eau de toilette with a clean woody-musk finish, so it suits daytime and warmer weather."),
           ("Can I layer it with other scents?", "Yes. Its soft musk and cedar base sits well under a vanilla or musky body lotion if you want a warmer, longer-lasting trail.")],
     note="NEEDS REVIEW: concentration conflict – supplier + ScentVerdict (Cuba Exclusive EDT, women) say Eau de Toilette; Notino.fr (Exclusive EDP pour femme 100ml, CUB01668), eCosmetics (image file named 5425039223728, 3.3oz EDP) and Perfume.com say Eau de Parfum. Kept supplier EDT – check the box. "
          "Notes = ScentVerdict + Notino.fr (bergamot, rhubarb, lychee / peony, rose, petalia, nutmeg / cashmeran, cedar, vetiver, musk; both also add vanilla + incense, left out). eCosmetics (peppermint, rum, tobacco…) and Perfume.com (apple, cinnamon, amber; says men) give different pyramids. "
          "Floral/fruity = Notino.fr + ScentVerdict; musky/powdery woody = ScentVerdict. No EAN match found online except the eCosmetics image filename. Women = supplier + sources.",
     status="needs-review",
     seo_t="Cuba Exclusive Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Cuba Exclusive 100ml Eau de Toilette for women. A fresh, fruity floral with rhubarb, lychee, peony and rose. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Musky"], fr=["Floral", "Rose", "Fruity"], pname="Exclusive Eau de Toilette")

# ---------------------------------------------------------------- 2 Gold EDT 100ml (M)
frag(bc="5425017732389", vendor=C, title="Cuba Gold Eau de Toilette 100ml", gender="Men", size="100", price="17.49", qty=1, **EDT,
     pyr=[("Top", "Bergamot, Grapefruit"), ("Heart", "Lavender, Jasmine, Vetiver"), ("Base", "Amber, Woody Notes")],
     family="Aromatic · Woody · Amber", best_for="Everyday wear, the office and relaxed evenings – all year round",
     hook="A warm, easy-going aromatic for men – zesty bergamot and grapefruit, a lavender-and-vetiver heart and a golden amber-wood base.",
     opening="Cuba Gold Eau de Toilette 100ml is a classic men's fragrance from Cuba, presented in the brand's signature cigar-shaped bottle. "
             "It opens with a bright citrus lift of bergamot and grapefruit. "
             "The heart turns aromatic with lavender and earthy vetiver, softened by a touch of jasmine. "
             "It settles on warm amber and woody notes – the 'Gold' in the name comes through in this glowing, slightly sweet amber finish. "
             "As an eau de toilette, it feels fresh and wearable rather than heavy.",
     love=[("Fresh meets warm", "citrus and lavender keep it clean, while the amber base gives it a comforting glow."),
           ("Cigar-shaped bottle", "the distinctive Cuba bottle makes it stand out on a shelf or in a gift bag."),
           ("Versatile wear", "smart enough for work, relaxed enough for weekends."),
           ("Great-value gift", "a full 100ml men's fragrance at a pocket-friendly price.")],
     faqs=[("What does Cuba Gold smell like?", "Fresh and citrusy at first, then aromatic lavender and vetiver, drying down to a warm, ambery wood – a classic barbershop-style scent with a golden twist."),
           ("Is Cuba Gold good for winter?", "Yes. Its amber and woody base gives it warmth for colder months, while the citrus top keeps it light enough to wear year-round."),
           ("Does Cuba Gold suit the office?", "Yes. Its citrus and lavender opening is clean and professional, and as an eau de toilette it stays polite rather than overpowering.")],
     note="EAN 5425017732389 not found online (Notino 35ml variant images use 5425017732112; aio.lv lists 5425017734161 for a Cuba Gold 100ml). "
          "Notes: Notino (untiered: bergamot, wood, jasmine, lavender, vetiver) + Ferwer (citrus/aromatic top; spicy + white flowers heart; ambery, woody base; names bergamot, lavender, vetiver, jasmine) + FragranceX (pink pepper, grapefruit / lavender, vetiver / amber, vanilla) + Parfumo (long list incl. bergamot, grapefruit top; jasmine heart; amber, vetiver base). "
          "Tiers chosen where ≥2 agree; vetiver tier varies (heart FragranceX, base Parfumo). Aromatic/woody = Notino; amber = Ferwer + FragranceX. Cigar-shaped bottle = Ferwer. "
          "Men = supplier + Notino + Ferwer + FragranceX (Parfumo says unisex).",
     seo_t="Cuba Gold Eau de Toilette 100ml – Men's Aromatic Amber",
     seo_d="Shop Cuba Gold 100ml Eau de Toilette for men. A warm aromatic fragrance with bergamot, lavender, vetiver and amber. Free UK delivery over £40.",
     of=["Aromatic", "Woody"], fr=["Lavender", "Woody", "Citrus"], pname="Gold Eau de Toilette")

# ---------------------------------------------------------------- 3 Grey EDT 100ml (M)
frag(bc="5425017736233", vendor=C, title="Cuba Grey Eau de Toilette 100ml", gender="Men", size="100", price="16.99", qty=1, **EDT,
     pyr=[("Top", "Lemon, Bergamot, Green Notes"), ("Heart", "Lavender, Vetiver"), ("Base", "Woody Notes, Moss")],
     family="Woody · Aromatic · Fresh", best_for="Daytime, work and casual wear – spring and summer especially",
     hook="A crisp, clean woody-aromatic – lemon and green notes, herbal lavender and vetiver, and a soft mossy wood finish.",
     opening="Cuba Grey Eau de Toilette 100ml is a fresh men's fragrance from Cuba, housed in the brand's cigar-shaped bottle. "
             "It starts with zesty lemon and bergamot lifted by green notes for an instantly clean feel. "
             "The heart is herbal and aromatic, with lavender and vetiver giving it a polished, barbershop-fresh character. "
             "It dries down to soft woody notes and moss that keep it understated and smooth. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("Clean and fresh", "citrus and herbs make it an easy, no-fuss scent for hot days and busy mornings."),
           ("Office-safe", "subtle enough for work without fading into nothing."),
           ("Iconic Cuba bottle", "the cigar-shaped flacon is a fun nod to Havana."),
           ("Budget-friendly 100ml", "a big bottle for daily spritzing.")],
     faqs=[("What does Cuba Grey smell like?", "Fresh, green and herbal: lemon and green notes, then lavender and vetiver, finishing on a soft mossy wood."),
           ("Is Cuba Grey suitable for everyday wear?", "Yes. It is a light woody-aromatic eau de toilette that suits work, casual days and warm weather."),
           ("Is Cuba Grey a sweet fragrance?", "No. It is clean and aromatic rather than sweet, with a dry, woody-mossy finish.")],
     note="NEEDS REVIEW: Ferwer shows an EU safety notice (A12/01858/24) for Cuba Grey 100ml batch A8511 (BMHCA found; Hungary sales ban/recall from 31/10/2023) – check our stock's batch code is not A8511 before going live. "
          "EAN 5425017736233 not found online. Notes: Ferwer (bergamot, lemon, mandarin-apple, green / vetiver, geranium, clary sage, lavender, tonka / moss, musk) + Notino (untiered: lavender, vetiver, wood) + FragranceX (citrus, lemon top; lavender heart; wood, tobacco base) + TJ Hughes (citrus, green top; floral heart; woody base). "
          "Pyramid = notes ≥2 agree; moss = Ferwer only for base tier but kept as 'woody notes, moss' – check. Woody aromatic = Notino + Ferwer + FragranceX. Cigar bottle = TJ Hughes. "
          "Parfumo 'Cuba Grey' (2019 limited, unisex, almond/milk) appears to be a different product – ignored. Men = supplier + sources.",
     status="needs-review",
     seo_t="Cuba Grey Eau de Toilette 100ml – Men's Woody Aromatic",
     seo_d="Shop Cuba Grey 100ml Eau de Toilette for men. A fresh woody aromatic fragrance with lemon, lavender, vetiver and moss. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Lavender", "Woody", "Citrus"], pname="Grey Eau de Toilette")

# ---------------------------------------------------------------- 4 Jungle Snake EDP 100ml (W)
frag(bc="5425017732488", vendor=C, title="Cuba Jungle Snake Eau de Parfum 100ml", gender="Women", size="100", price="16.49", qty=1,
     pyr=[("Top", "Citrus"), ("Heart", "Jasmine, Rose"), ("Base", "Musk")],
     family="Floral · Musky", best_for="Daytime, weekends and casual evenings – spring and summer especially",
     hook="A bright, playful floral – a citrus spark, a heart of jasmine and rose, and a soft, clean musk.",
     opening="Cuba Jungle Snake Eau de Parfum 100ml is a feminine floral fragrance for women from Cuba's animal-themed Jungle collection, first launched in 2010. "
             "It opens with a fresh citrus lift. "
             "The heart blooms with jasmine and rose for a pretty, white-floral character. "
             "It settles into a soft musk that keeps the scent clean and close to the skin. "
             "As an eau de parfum, it gives a little more depth and staying power than a light body mist.",
     love=[("Wild name, soft scent", "the Jungle Snake name contrasts with a gentle, easy floral."),
           ("Uncomplicated floral", "jasmine and rose keep it pretty and wearable for every day."),
           ("Clean musky finish", "a soft dry-down that never feels heavy."),
           ("Fun little gift", "a playful name and an affordable 100ml size.")],
     faqs=[("What does Cuba Jungle Snake smell like?", "Fresh citrus first, then a soft bouquet of jasmine and rose, drying down to a clean, gentle musk."),
           ("Is Jungle Snake the same as Jungle Tiger or Zebra?", "No. They belong to the same Jungle collection, but each has its own scent – Snake is a soft, classic floral of jasmine, rose and musk."),
           ("When is Jungle Snake best worn?", "It suits daytime and relaxed evenings, especially in spring and summer when a clean floral feels fresh.")],
     note="NEEDS REVIEW: Ferwer says batch A9598 was in a 2023 EU alert for butylphenyl methylpropional (BMHCA) with a sales ban on that batch – check our stock's batch code. "
          "EAN 5425017732488 not found online. Notes: tiers disagree – ScentVerdict (angelica, tuberose / rose, jasmine / musk), FragranceX (citrus, green / jasmine, ylang / vanilla, amber, musk), Ferwer (white flowers / green / musk), Parfumo (untiered: apple, jasmine, lemon, orange, raspberry, rose, violet). "
          "Kept only: citrus top (FragranceX + Parfumo lemon/orange), jasmine + rose heart (ScentVerdict + FragranceX/Parfumo), musk base (ScentVerdict + FragranceX + Ferwer). "
          "Floral = Ferwer + FragranceX. 2010 = Ferwer + Parfumo page title. EDP = Ferwer + FragranceX + ScentVerdict. Women = supplier + sources.",
     status="needs-review",
     seo_t="Cuba Jungle Snake Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Cuba Jungle Snake 100ml Eau de Parfum for women. A playful floral fragrance with citrus, jasmine, rose and soft musk. Free UK delivery over £40.",
     of=["Floral", "Musky"], fr=["Floral", "Jasmine", "Rose", "Citrus"], pname="Jungle Snake Eau de Parfum")

# ---------------------------------------------------------------- 5 Jungle Tiger EDP 100ml (W)
frag(bc="5425017732471", vendor=C, title="Cuba Jungle Tiger Eau de Parfum 100ml", gender="Women", size="100", price="16.49", qty=1,
     pyr=[("Top", "Mandarin, Magnolia, Iris"), ("Heart", "Hyacinth, Violet"), ("Base", "Cashmere Wood, Vetiver")],
     family="Citrus · Floral · Woody", best_for="Everyday wear and special occasions – spring and autumn especially",
     hook="A sunny, sensual floral – green mandarin and magnolia, a violet-hyacinth heart and a warm cashmere-wood finish.",
     opening="Cuba Jungle Tiger Eau de Parfum 100ml is a vibrant women's fragrance from Cuba's animal-themed Jungle collection. "
             "It opens with juicy mandarin brightened by magnolia and a powdery touch of iris. "
             "The heart is a soft bouquet of hyacinth and violet, romantic and lightly green. "
             "It dries down on cashmere wood and vetiver for a smooth, woody-musky warmth. "
             "As an eau de parfum, it has a fuller presence than an eau de toilette.",
     love=[("Bold name, balanced scent", "the Tiger name promises drama; the scent delivers a bright citrus floral with a cosy woody base."),
           ("Powdery-floral heart", "iris, violet and hyacinth give it a soft, feminine charm."),
           ("Day-to-night", "fresh enough for daytime, warm enough for an evening out."),
           ("Eye-catching gift", "a fun, affordable present for anyone who loves statement packaging.")],
     faqs=[("What does Cuba Jungle Tiger smell like?", "Bright mandarin and creamy magnolia first, then violet and hyacinth, settling into a soft, warm cashmere wood and vetiver."),
           ("Is Jungle Tiger fruity or floral?", "Mostly floral, with a citrus opening – it is fresh at first, then flowery and softly woody."),
           ("Is it suitable for the office?", "Yes, applied lightly. Its citrus-floral character is pleasant and not overpowering, while the eau de parfum strength gives it presence.")],
     note="EAN 5425017732471 not found online. Notes = Notino UK (CUB0043: tangerine, magnolia, iris / hyacinth, violet / cashmere wood, vetiver) + Ferwer (green mandarin, magnolia, iris / violet, hyacinth / cashmere wood, vetiver) – identical. "
          "FragranceX gives a different pyramid (citrus / jasmine, gardenia / cedar, musk) – majority used. Citrus aromatic = Notino + Ferwer; floral = Notino description + FragranceX. EDP 100ml = Notino + Ferwer + FragranceX. "
          "Women = supplier + Notino + Ferwer.",
     seo_t="Cuba Jungle Tiger Eau de Parfum 100ml – Women's Citrus Floral",
     seo_d="Shop Cuba Jungle Tiger 100ml Eau de Parfum for women. A citrus floral with mandarin, magnolia, violet and cashmere wood. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Floral"], fr=["Citrus", "Floral", "Woody"], pname="Jungle Tiger Eau de Parfum")

# ---------------------------------------------------------------- 6 Jungle Zebra EDP 100ml (W)
frag(bc="5425017732464", vendor=C, title="Cuba Jungle Zebra Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Key Notes", "Water Lily, Cardamom, Nutmeg, Spices")],
     family="Aromatic · Spicy · Floral", best_for="Daytime and casual wear – autumn and winter especially",
     hook="A fresh-meets-warm women's scent – watery lily lifted by cardamom, nutmeg and a gentle spice.",
     opening="Cuba Jungle Zebra Eau de Parfum 100ml is a women's fragrance from Cuba's Jungle collection, in a cigar-shaped bottle with a zebra motif. "
             "It balances a cool, watery floral of water lily with the warmth of cardamom and nutmeg. "
             "The result is aromatic and gently spicy, soft at first and then quietly warm on the skin. "
             "It is a scent of contrasts – strength and softness – which suits the bold zebra motif of its bottle. "
             "As an eau de parfum, it offers a fuller, longer presence than a light splash.",
     love=[("Unusual pairing", "aquatic floral and warm spice make it more distinctive than a typical sweet floral."),
           ("Striking zebra bottle", "a cigar-shaped flacon with bold stripes that looks great on a dressing table."),
           ("Everyday warmth", "spice notes give it a cosy feel for cooler days."),
           ("Easy gift", "an affordable 100ml eau de parfum with standout packaging.")],
     faqs=[("What does Cuba Jungle Zebra smell like?", "Watery and floral with a warm, spicy edge – water lily softened by cardamom and nutmeg."),
           ("Is Jungle Zebra a sweet perfume?", "Not especially. It is more aromatic and spicy than sugary, with a fresh floral note keeping it light."),
           ("How does it compare with Jungle Tiger?", "Tiger is a citrus-floral with a woody base; Zebra is spicier and more aromatic, with a cool water-lily note.")],
     note="EAN 5425017732464 not found online. Notes = Notino UK (CUB0044, untiered: water lily, spices, cardamom, nutmeg) + Ferwer (untiered: water lily, cardamom, nutmeg, other spicy notes) – no top/heart/base split in either, so shown as Key Notes. "
          "Aromatic spicy = Notino + Ferwer; floral/aquatic accords = Ferwer. Cigar-shaped bottle with zebra motif = Ferwer. 'Strength and softness' = Notino description. EDP 100ml = Notino + Ferwer + BestBuy CA. Women = supplier + sources.",
     seo_t="Cuba Jungle Zebra Eau de Parfum 100ml – Women's Aromatic Spicy",
     seo_d="Shop Cuba Jungle Zebra 100ml Eau de Parfum for women. An aromatic spicy scent with water lily, cardamom and nutmeg. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Floral"], fr=["Spicy", "Floral"], pname="Jungle Zebra Eau de Parfum")

# ---------------------------------------------------------------- 7 Lion EDP 100ml (W)
frag(bc="5425039223735", vendor=C, title="Cuba Lion Eau de Parfum 100ml", gender="Women", size="100", price="16.49", qty=1,
     pyr=[("Top", "Citrus, Spicy Notes"), ("Heart", "Patchouli, Vetiver"), ("Base", "Amber, Musk")],
     family="Woody · Oriental · Spicy", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A bold, earthy scent with a wild streak – zesty citrus and spice over patchouli, vetiver and warm amber.",
     opening="Cuba Lion Eau de Parfum 100ml is a confident women's fragrance from Cuba with a warm, woody-oriental character. "
             "It opens with a bright burst of citrus sharpened by spicy notes. "
             "The heart turns earthy and grounded with patchouli and vetiver. "
             "It dries down on amber and musk for a warm, lingering finish – the 'Lion' comes through in this strong, untamed, slightly mysterious feel. "
             "As an eau de parfum, it has good presence for an evening out.",
     love=[("Strong character", "earthy patchouli and vetiver give it more backbone than a typical floral."),
           ("Warm amber finish", "a cosy, sensual dry-down for cooler evenings."),
           ("Shareable style", "its woody, spicy profile appeals to anyone who likes bolder scents."),
           ("Value 100ml", "a generous eau de parfum at an easy price.")],
     faqs=[("What does Cuba Lion smell like?", "Zesty citrus and spice at first, then earthy patchouli and vetiver, settling into warm amber and musk."),
           ("Is Cuba Lion a floral perfume?", "Not really – it is woody and spicy with an amber base, so it suits people who prefer warmer, earthier scents to sweet florals."),
           ("Can men wear Cuba Lion?", "It is sold as a women's fragrance, but its woody-spicy character is quite unisex, so anyone who likes earthy, ambery scents may enjoy it.")],
     note="EAN 5425039223735 not found online. Notes = ScentVerdict (citrus, spicy notes / patchouli, vetiver / amber, musk; women) + FragranceX (#569325: citrus, warm spices / vetiver, patchouli / musk, amber; woody oriental; details say women, FAQ says mainly men) – identical. "
          "Perfume.com gives a different fruity-floral pyramid (peach, passion fruit / jasmine, rose / vanilla, musk, amber) – majority used. Woody oriental = FragranceX; woody/earthy = ScentVerdict. Women = supplier + ScentVerdict + FragranceX + Perfume.com.",
     seo_t="Cuba Lion Eau de Parfum 100ml – Women's Woody Oriental",
     seo_d="Shop Cuba Lion 100ml Eau de Parfum for women. A bold woody oriental fragrance with citrus, patchouli, vetiver and amber. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Spicy", "Citrus"], pname="Lion Eau de Parfum")

# ---------------------------------------------------------------- 8 My Love EDP 100ml (W)
frag(bc="5425039222165", vendor=C, title="Cuba My Love Eau de Parfum 100ml", gender="Women", size="100", price="16.99", qty=1,
     pyr=[("Top", "Red Fruits"), ("Heart", "Datura"), ("Base", "White Musk")],
     family="Floral · Fruity", best_for="Everyday wear, weekends and date nights – spring and summer especially",
     hook="A sweet, youthful fruity floral – juicy red fruits, a creamy datura flower heart and soft white musk.",
     opening="Cuba My Love Eau de Parfum 100ml is a romantic women's fragrance from Cuba, presented in a pink, cigar-shaped bottle. "
             "It opens with a juicy burst of red fruits, sweet and playful. "
             "The heart reveals datura, a creamy white flower that gives the scent its soft, sensual side. "
             "It dries down to a clean white musk that feels close and skin-like. "
             "As an eau de parfum, it lasts nicely from day into evening.",
     love=[("Sweet and romantic", "red fruits and white flowers live up to the 'My Love' name."),
           ("Pretty pink bottle", "the playful pink cigar-shaped flacon makes it a lovely dressing-table piece."),
           ("Soft finish", "white musk keeps the sweetness light and clean."),
           ("Sweet gift idea", "an affordable present for Valentine's, birthdays or Christmas.")],
     faqs=[("What does Cuba My Love smell like?", "Juicy red fruits first, then a creamy white-floral datura heart, finishing on soft, clean white musk."),
           ("What is datura?", "Datura is a trumpet-shaped white flower; in perfume it gives a creamy, slightly exotic floral note."),
           ("Is Cuba My Love too sweet for everyday?", "It is sweet but light, with a clean musky finish, so it works well for daytime as well as date nights.")],
     note="EAN 5425039222165 = The Perfume Spot (UPC 05425039222165, Cuba My Love 3.3oz EDP women). Notes = Perfume Spot (red fruits / datura / musk, meta 'white musk') + Ferwer (red fruits / datura / white musk). "
          "Floral fruity = Ferwer + Perfume Spot. Pink cigar-shaped bottle = Ferwer. EDP 100ml = Ferwer + Perfume Spot + Rackhams title. Women = supplier + sources.",
     seo_t="Cuba My Love Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Cuba My Love 100ml Eau de Parfum for women. A sweet fruity floral with red fruits, creamy datura and white musk. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Fruity", "Floral"], pname="My Love Eau de Parfum")

# ---------------------------------------------------------------- 9 Prestige Black EDT 90ml (M)
frag(bc="5425017735748", vendor=C, title="Cuba Prestige Black Eau de Toilette 90ml", gender="Men", size="90", price="17.99", qty=1, **EDT,
     pyr=[("Top", "Mint"), ("Heart", "Jasmine"), ("Base", "Amber, Musk, Woody Notes, Moss")],
     family="Aromatic · Woody · Fresh", best_for="Everyday wear, the office and evenings out – spring to autumn",
     hook="A smart, fresh aromatic for men – cool mint, a touch of jasmine and a grounded amber, moss and wood base.",
     opening="Cuba Prestige Black Eau de Toilette 90ml is a refined men's fragrance from Cuba's Prestige line, in a bottle with a crocodile-skin texture. "
             "It opens cool and invigorating with mint. "
             "A subtle jasmine note at the heart adds a polished, slightly floral smoothness. "
             "It settles on amber, musk, woody notes and moss for a masculine, earthy finish with gentle warmth. "
             "As an eau de toilette, it is fresh and easy to wear day to day.",
     love=[("Fresh, grown-up aromatic", "mint and moss give it a clean yet confident character."),
           ("Textured black bottle", "the crocodile-effect Prestige design looks far more expensive than it is."),
           ("Work to weekend", "light enough for daytime, with a woody base that works in the evening."),
           ("Gift for him", "a smart 90ml men's fragrance at an easy price.")],
     faqs=[("What does Cuba Prestige Black smell like?", "Cool mint up top, a soft jasmine heart, then a warm, earthy blend of amber, musk, wood and moss."),
           ("Is Prestige Black a fresh or warm fragrance?", "Both: it starts fresh and minty, then becomes warmer and woodier as it dries down."),
           ("Is it good for formal occasions?", "Yes. Its clean aromatic style and woody-mossy base suit the office, dinners and smarter events.")],
     note="EAN 5425017735748 not found online. Notes: Notino UK (CUB0051: heart lychee, mint, jasmine / base amber, musk, wood) + Perfume.com (mint, pepper, geranium / lavender, coriander, jasmine / musk, oakmoss, cedar) + TJ Hughes (citrus, woody, fresh / aromatic, green, white flowers / woody, mossy, amber, musk). "
          "Kept only notes ≥2 agree: mint (top = Perfume.com, heart = Notino – tier conflict, shown in top), jasmine heart (Notino + Perfume.com), amber/musk/woody/moss base (≥2 each). "
          "Aromatic = Notino + Perfume.com. Crocodile-skin bottle = TJ Hughes. 90ml EDT = Notino + TJ Hughes + Perfume.com (3oz). Men = supplier + sources.",
     seo_t="Cuba Prestige Black Eau de Toilette 90ml – Men's Aromatic",
     seo_d="Shop Cuba Prestige Black 90ml Eau de Toilette for men. A fresh aromatic fragrance with mint, jasmine, amber and moss. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Fresh"], fr=["Fresh", "Woody", "Jasmine"], pname="Prestige Black Eau de Toilette")

# ---------------------------------------------------------------- 10 Prestige Elixir EDT 90ml (M)
frag(bc="5425039223667", vendor=C, title="Cuba Prestige Elixir Eau de Toilette 90ml", gender="Men", size="90", price="17.99", qty=1, **EDT,
     pyr=[("Top", "Citrus, Spices"), ("Heart", "Lavender, Woody Notes, Smoky Notes"), ("Base", "Patchouli, Amber, Earthy Notes")],
     family="Spicy · Woody · Aromatic", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A dark, spicy elixir for men – citrus and spice, smoky lavender and wood, and a deep patchouli-amber base.",
     opening="Cuba Prestige Elixir Eau de Toilette 90ml is a men's fragrance launched in 2025 as part of Cuba's Prestige line. "
             "It opens with a lively mix of citrus and warm and fresh spices. "
             "The heart turns richer, with lavender wrapped in woody and smoky accords. "
             "It dries down on patchouli, amber and earthy notes, giving the 'Elixir' its deep, potion-like warmth. "
             "As an eau de toilette, it stays wearable while still feeling intense and evening-ready.",
     love=[("Smoky and seductive", "lavender, wood and smoke give it a moody character for nights out."),
           ("Deep, warm base", "patchouli and amber leave a rich, lingering trail."),
           ("New for 2025", "one of the newest additions to the Cuba Prestige collection."),
           ("Affordable luxury", "a dark, sophisticated scent at a gift-friendly price.")],
     faqs=[("What does Cuba Prestige Elixir smell like?", "Spicy citrus at first, then smoky lavender and woods, drying down to earthy patchouli and warm amber."),
           ("Is Prestige Elixir an eau de toilette or eau de parfum?", "It is an eau de toilette, so it feels lighter on the skin than its deep, smoky character suggests – reapply during a long evening for the best trail."),
           ("When should I wear Prestige Elixir?", "It is best for evenings, dates and special occasions, especially in autumn and winter.")],
     note="EAN 5425039223667 not found online. Notes = Ferwer (warm/fresh spices, citrus / woody, lavender, smoky / patchouli, amber, earthy; men; 90ml EDT; 2025) + Parfumo (citrus, spices / lavender, smoky, woody / amber, earthy, patchouli; men; 2025; PC Design) – identical. "
          "Spicy/woody family from the pyramids (neither source names a family). Evening/special occasions = Ferwer. Supplier name 'Prestige Elixir For Men' – 'For Men' dropped from title as a descriptor. Men = supplier + sources.",
     seo_t="Cuba Prestige Elixir Eau de Toilette 90ml – Men's Spicy Woody",
     seo_d="Shop Cuba Prestige Elixir 90ml Eau de Toilette for men. A smoky spicy woody scent with citrus, lavender, patchouli and amber. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Aromatic"], fr=["Spicy", "Woody", "Lavender", "Citrus"], pname="Prestige Elixir Eau de Toilette")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d06")
