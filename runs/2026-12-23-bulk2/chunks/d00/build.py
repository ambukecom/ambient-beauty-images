import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

AJ = "Ajmal"

# ---------------------------------------------------------------- 1 Afnan Modest Deux EDP 100ml (Women)
frag(bc="6290171001935", vendor="Afnan", title="Afnan Modest Deux Eau de Parfum 100ml", gender="Women", size="100", price="30.49", qty=1,
     pyr=[("Top", "Strawberry, Cherry"), ("Heart", "Vanilla"), ("Base", "Patchouli, Musk")],
     family="Gourmand · Fruity · Sweet", best_for="Evenings, dates and cosy occasions – autumn and winter especially",
     hook="A sweet, playful gourmand – ripe red berries and cherry folded into creamy vanilla over a patchouli-musk trail.",
     opening="Afnan Modest Deux Eau de Parfum 100ml is a sweet, fruity gourmand fragrance for women from the Dubai house Afnan, the feminine 'Pour Femme Deux' chapter of its Modest line. "
             "It opens juicy and bright with strawberry and cherry, a red-fruit sweetness that feels fun rather than sugary. "
             "As it settles, a soft vanilla heart rounds the fruit into something smoother and more comforting. "
             "The dry-down turns warmer and deeper with patchouli and musk, giving the sweetness an earthy, grown-up backbone. "
             "As an eau de parfum, it is made to linger well through the day and into the evening.",
     love=[("Dessert-like but balanced", "the fruit-and-vanilla sweetness is grounded by patchouli, so it never feels one-note."),
           ("Made for cooler months", "its cosy, sweet character comes into its own on autumn and winter evenings."),
           ("Big bottle, fair price", "a generous 100ml eau de parfum from a well-loved Middle Eastern house."),
           ("A fun gift", "an easy pick for anyone who loves sweet, fruity gourmand perfumes.")],
     faqs=[("Is Modest Deux very sweet?", "It is on the sweet side – red fruits and vanilla lead – but patchouli and musk in the base add depth, so it wears warm and rounded rather than sugary."),
           ("Is this the same as Modest Une?", "No. Modest Deux (Pour Femme Deux) is a separate fragrance in Afnan's Modest range, with its own fruity-gourmand character."),
           ("When is it best worn?", "It suits evenings, dates and relaxed weekends, and its warmth makes it especially nice in autumn and winter.")],
     note="NEEDS REVIEW: notes conflict across sources. Agreed tiers used = Perfume.com (strawberry, cherry, raspberry / chocolate, vanilla / musk, patchouli; 'gourmand') + Splash Fashions AE (strawberry, cherry, dark chocolate / vanilla, spices / patchouli, gardenia, musk). "
          "Lyko (raspberry, rose, cassis / pink pepper, peony, jasmine / cedar, patchouli, white musk; 2019) and FragranceX (mandarin, pineapple / jasmine, rose / vanilla, musk) give different pyramids; Parfumo entry is a mismatched men's record – ignored. Please check the box. "
          "EDP 100ml Women = Lyko + Splash + Perfume.com + FragranceX. EAN 6290171001935 not found on a retailer page. Women = supplier + sources.",
     seo_t="Afnan Modest Deux Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Afnan Modest Deux 100ml Eau de Parfum for women. A sweet fruity gourmand with strawberry, cherry, vanilla and musk. Free UK delivery over £40.",
     of=["Gourmand", "Fruity"], fr=["Fruity", "Vanilla"], pname="Modest Deux Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 2 Ahmed Al Maghribi Blush Noire EDP 75ml (Unisex)
frag(bc="6290360618098", vendor="Ahmed Al Maghribi", title="Ahmed Al Maghribi Blush Noire Eau de Parfum 75ml", gender="Unisex", size="75", price="41.49", qty=1,
     pyr=[("Top", "Clary Sage, Rhubarb, Blackberry"), ("Heart", "Jasmine, Marine Notes, Lily of the Valley"), ("Base", "Mineral Notes, Ambergris, Musk")],
     family="Fruity · Floral · Aquatic · Musky", best_for="Day-to-evening wear, gatherings and smart occasions – all year round",
     hook="A crisp, modern fruity floral – tart rhubarb and blackberry, an airy marine-jasmine heart and a clean mineral-musk finish.",
     opening="Ahmed Al Maghribi Blush Noire Eau de Parfum 75ml is a contemporary unisex fragrance that balances brightness with a cool, polished depth. "
             "It opens crisp and slightly tart, with rhubarb and blackberry sharpened by herbal clary sage. "
             "The heart turns airy and luminous as jasmine and lily of the valley meet a breezy marine accord. "
             "It dries down to mineral notes, ambergris and musk for a soft, skin-like trail – the 'Noire' side of the name, a smooth, darker finish under the blush of fruit and flowers. "
             "As an eau de parfum, it gives a steady, refined presence.",
     love=[("Fresh, not sugary", "tart rhubarb and herbal sage keep the berry opening crisp and grown-up."),
           ("Airy floral-marine heart", "jasmine and lily of the valley feel light and clean thanks to the marine twist."),
           ("Skin-like finish", "mineral, ambergris and musk leave a polished, close trail."),
           ("Easy to share", "a unisex scent that works for anyone who likes clean, modern fragrances.")],
     faqs=[("Is Blush Noire a fresh or a sweet fragrance?", "It leans fresh: the berries are tart rather than candy-sweet, and the marine and mineral notes keep it clean and airy."),
           ("Can men wear Blush Noire?", "Yes. It is unisex – the sage, marine and mineral notes give it a cool edge that suits everyone."),
           ("Is it suitable for the office?", "Yes. Its clean, musky dry-down is polished and not overpowering, so it works from the office to evening plans.")],
     note="EAN 6290360618098 not found on a retailer page. Notes = FilledWithBarakah UK + Cosmetify UK + Sharaf DG UAE (all contain clary sage, rhubarb, blackberry / jasmine, marine, lily of the valley / mineral, ambergris, musk; Sharaf DG lists a much longer merged list, Cosmetify adds apple + vanilla – left out). "
          "'Egyptian' jasmine origin word left out. EDP 75ml = Sharaf DG + Cosmetify (FWB title says Extrait de Parfum, URL says EDP). Unisex = supplier + Sharaf DG (Cosmetify files it under women). Not 'Lush Noir' (different AAM fragrance).",
     seo_t="Ahmed Al Maghribi Blush Noire Eau de Parfum 75ml – Unisex Floral",
     seo_d="Shop Ahmed Al Maghribi Blush Noire 75ml Eau de Parfum, unisex. A fresh fruity floral with rhubarb, blackberry, jasmine and musk. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Aquatic"], fr=["Fruity", "Floral", "Jasmine", "Aquatic"], pname="Blush Noire Eau de Parfum")

# ---------------------------------------------------------------- 3 Ajmal Alcheme EDP 90ml (Unisex) – size conflict
frag(bc="6293708020263", vendor=AJ, title="Ajmal Alcheme Eau de Parfum 90ml", gender="Unisex", size="90", price="30.49", qty=1,
     pyr=[("Top", "Bergamot, Orange, Green Tea"), ("Heart", "Iris, Jasmine"), ("Base", "Amber, Musk")],
     family="Citrus · Green · Floral", best_for="Daytime, the office and smart-casual occasions – spring and summer especially",
     hook="A bright, polished citrus green floral – bergamot, orange and green tea flowing into soft iris and a warm amber finish.",
     opening="Ajmal Alcheme Eau de Parfum 90ml is a refined unisex citrus green floral from the Dubai perfume house Ajmal. "
             "It opens fresh and sparkling with bergamot and orange, given a clean, green lift by green tea. "
             "The heart becomes softer and more elegant as powdery iris and jasmine come through. "
             "It settles on a smooth, warm base of amber and musk that keeps the freshness feeling sophisticated rather than sharp. "
             "As an eau de parfum, it carries well through the working day.",
     love=[("Clean and uplifting", "a bright citrus-and-tea opening that feels fresh from the first spray."),
           ("Quietly elegant", "iris gives the heart a soft, polished, slightly powdery character."),
           ("Office-friendly", "fresh and refined enough to wear every day without overwhelming a room."),
           ("Easy to share", "a unisex scent that suits anyone who prefers fresh, elegant fragrances.")],
     faqs=[("What kind of fragrance is Alcheme?", "A citrus green floral: fresh bergamot, orange and green tea first, then iris and jasmine, finishing on soft amber and musk."),
           ("Is Alcheme suitable for warm weather?", "Yes. Its fresh citrus and green tea opening makes it a natural choice for spring and summer days."),
           ("Is it a strong fragrance?", "It is fresh and refined rather than heavy; as an eau de parfum it lasts well while keeping a polished, moderate trail.")],
     note="NEEDS REVIEW – SIZE: supplier says 100ml, but EAN 6293708020263 = Anabis 'Alcheme EDP 90ml' and the Ajmal UK + US brand sites and FragranceNet (3 oz) all sell it as 90ml; only Cosmetify lists 100ml. Listed as 90ml – please check the bottle. "
          "Notes = FragranceNet (bergamot, orange, green tea / jasmine, iris / amber, musk) + Cosmetify (same + lily of the valley) + Ajmal UK (bergamot, iris, amber; 'citrus green floral'); Anabis gives a different pyramid (bergamot, ylang, plum / rose, jasmine, saffron / sandalwood, musk, ambergris). "
          "Gender: Ajmal UK = men, Cosmetify = women, Anabis + FragranceNet = unisex; supplier Unisex kept.",
     seo_t="Ajmal Alcheme Eau de Parfum 90ml – Unisex Citrus Green Floral",
     seo_d="Shop Ajmal Alcheme 90ml Eau de Parfum, unisex. A fresh citrus green floral with bergamot, green tea, iris and amber. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Fresh"], fr=["Citrus", "Floral", "Fresh"], pname="Alcheme Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Ajmal Desert Aura EDP 100ml (Unisex)
frag(bc="6293708022199", vendor=AJ, title="Ajmal Desert Aura Eau de Parfum 100ml", gender="Unisex", size="100", price="33.99", qty=1,
     pyr=[("Top", "Grapefruit, Bergamot, Jasmine, Magnolia"), ("Heart", "Ginger, Herbal Notes, Powdery Notes"), ("Base", "Musk, Cedar, Amber, Patchouli, Orris Root")],
     family="Citrus · Floral · Woody · Powdery", best_for="Everyday wear from day into night – spring through autumn",
     hook="A fresh yet earthy desert breeze – sparkling grapefruit and white flowers over spicy ginger and a warm cedar-amber base.",
     opening="Ajmal Desert Aura Eau de Parfum 100ml is a unisex fragrance inspired by the open air of the desert, fresh at first and warm and earthy underneath. "
             "It opens bright and airy with grapefruit and bergamot, softened by jasmine and magnolia. "
             "The heart brings a gentle warmth of ginger with herbal and powdery facets. "
             "It dries down to musk, cedar, amber, patchouli and orris root – a smooth, woody-amber base that gives the 'aura' its lingering, understated glow. "
             "As an eau de parfum, it lasts comfortably through the day.",
     love=[("Fresh meets warm", "a citrus-floral opening that settles into a grounded woody-amber finish."),
           ("Soft spice", "ginger and herbal notes add interest without heaviness."),
           ("Understated trail", "musk and orris leave a smooth, powdery aura close to the skin."),
           ("Wear it anywhere", "a unisex scent that moves easily from work to evening.")],
     faqs=[("What does Desert Aura smell like?", "Bright citrus and soft white flowers at first, then a lightly spicy, powdery heart, finishing warm and woody with cedar, amber and musk."),
           ("Is Desert Aura unisex?", "Yes. Its balance of fresh citrus, soft spice and woods suits everyone."),
           ("How does it compare with Desert Intense?", "Desert Aura is the fresher, airier of the two, while Desert Intense is a warmer, sweeter oriental-woody scent with toffee, cinnamon and vanilla.")],
     note="EAN 6293708022199 = Superdrug marketplace (Desert Aura EDP 100ml, unisex; 'fresh grapefruit, bergamot and florals on a warm woody-musky base'). "
          "Pyramid = Fragrance Hub UK + FilledWithBarakah UK (identical: grapefruit, bergamot, jasmine, magnolia / ginger, herbal, powdery / musk, cedar, amber, patchouli, orris root). "
          "EDP 100ml = Superdrug + Fragrance Hub + FWB. Unisex = supplier + Superdrug + Fragrance Hub.",
     seo_t="Ajmal Desert Aura Eau de Parfum 100ml – Unisex Woody Citrus",
     seo_d="Shop Ajmal Desert Aura 100ml Eau de Parfum, unisex. A fresh, earthy scent with grapefruit, jasmine, ginger, cedar and amber. Free UK delivery over £40.",
     of=["Citrus", "Woody", "Powdery"], fr=["Citrus", "Floral", "Woody"], pname="Desert Aura Eau de Parfum")

# ---------------------------------------------------------------- 5 Ajmal Desert Intense EDP 100ml (Unisex)
frag(bc="6293708022205", vendor=AJ, title="Ajmal Desert Intense Eau de Parfum 100ml", gender="Unisex", size="100", price="33.99", qty=1,
     pyr=[("Top", "Pink Pepper, Juniper"), ("Heart", "Toffee, Cinnamon"), ("Base", "Vanilla, Tonka Bean, Suede")],
     family="Oriental · Woody · Spicy · Gourmand", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A bold, warming oriental-woody – sparkling pink pepper, a toffee-cinnamon heart and a creamy vanilla-suede finish.",
     opening="Ajmal Desert Intense Eau de Parfum 100ml is a rich unisex oriental-woody fragrance that evokes desert dunes at sunset. "
             "It opens lively and spicy with pink pepper and juniper. "
             "The heart turns warm and indulgent as toffee meets cinnamon, a sweet-spiced accord that defines the scent. "
             "It dries down to vanilla, tonka bean and soft suede, creamy and enveloping – this depth and sweetness is what makes it the 'Intense' of the Desert range. "
             "As an eau de parfum, it leaves a warm, noticeable trail.",
     love=[("Sweet spice done well", "toffee and cinnamon give a cosy, gourmand warmth that stays refined."),
           ("Velvety dry-down", "vanilla, tonka and suede make a smooth, comforting finish."),
           ("An evening statement", "rich enough for nights out, dinners and celebrations."),
           ("Winter favourite", "a great gift for anyone who loves warm, spicy fragrances in the colder months.")],
     faqs=[("Is Desert Intense a sweet fragrance?", "Yes, in a warm, spiced way: toffee, cinnamon and vanilla lead, lifted at the start by pink pepper and juniper so it never feels flat."),
           ("Is it better for day or night?", "It shines in the evening and in cooler weather, when its warmth and sweetness can unfold."),
           ("Can both men and women wear it?", "Yes. It is a unisex scent – the spice and suede balance the sweetness for any wearer.")],
     note="EAN 6293708022205 = Superdrug marketplace (Desert Intense EDP 100ml, unisex: pink pepper, juniper / toffee, cinnamon / vanilla, tonka, suede; 'oriental woody'). "
          "Fragrance Hub UK agrees and adds violet / lavender, sage / amber – extras left out. Oriental-woody + desert-sunset theme = Superdrug + Fragrance Hub. Unisex = supplier + Superdrug.",
     seo_t="Ajmal Desert Intense Eau de Parfum 100ml – Unisex Oriental Woody",
     seo_d="Shop Ajmal Desert Intense 100ml Eau de Parfum, unisex. A warm oriental woody with pink pepper, toffee, cinnamon and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy", "Gourmand"], fr=["Spicy", "Vanilla", "Oriental"], pname="Desert Intense Eau de Parfum")

# ---------------------------------------------------------------- 6 Ajmal Desert Sunrise EDP 100ml (Men)
frag(bc="6293708021307", vendor=AJ, title="Ajmal Desert Sunrise Eau de Parfum 100ml", gender="Men", size="100", price="33.99", qty=1,
     pyr=[("Top", "Grapefruit, Lemon, Bergamot, Lime, Thyme, Artemisia, Galbanum"),
          ("Heart", "Vetiver, Juniper Berries, Black Currant, Apple, Pink Pepper, Cedar, Cypriol"),
          ("Base", "Ambergris, Leather, Vanilla, Benzoin, Labdanum")],
     family="Aromatic · Fougère · Citrus · Woody", best_for="Daytime and the office through to evening – spring and summer especially",
     hook="A zesty aromatic for men – a sunrise burst of citrus and thyme over juniper and vetiver, warming to leather and amber.",
     opening="Ajmal Desert Sunrise Eau de Parfum 100ml is an aromatic fougère-style fragrance for men that captures the move from a cool desert morning to the warmth of the day. "
             "It opens with a fresh, zesty rush of grapefruit, lemon, bergamot and lime, sharpened by green thyme, artemisia and galbanum. "
             "The heart grows woody and lightly spiced with vetiver, juniper berries, pink pepper and cedar, brightened by black currant and apple. "
             "It dries down warm and resinous on ambergris, leather, vanilla, benzoin and labdanum – the 'sunrise' turning into full desert heat. "
             "As an eau de parfum, it keeps its character well through the day.",
     love=[("A real wake-up", "a bright citrus-and-herb opening that feels clean and energising."),
           ("Depth underneath", "leather, benzoin and labdanum give the freshness a warm, masculine finish."),
           ("Versatile", "fresh enough for the office, warm enough to carry into the evening."),
           ("Pairs with Sunset", "the morning counterpart to Ajmal Desert Sunset – a natural gift pairing.")],
     faqs=[("What does Desert Sunrise smell like?", "Zesty citrus and green herbs first, then a woody, lightly spicy heart, settling into warm leather, amber and resins."),
           ("Is it a fresh or a warm fragrance?", "Both: it starts fresh and aromatic, then gradually warms up, so it suits daytime wear but has enough depth for evenings."),
           ("How is it different from Desert Sunset?", "Sunrise is the fresher, citrus-aromatic scent; Desert Sunset is a sweet, spicy oriental-vanilla with cinnamon and praline.")],
     note="EAN 6293708021307 not found on a retailer page. Pyramid = FilledWithBarakah UK + DXB Perfume UK + Cosmetify UK (identical; FWB/DXB also list lily of the valley, rose, jasmine in heart – Cosmetify omits them, left out; 'nagarmotha' = cypriol). "
          "Aromatic fougère = DXB Perfume + Cosmetify. EDP 100ml = FWB + Cosmetify. Men = supplier + DXB + Cosmetify.",
     seo_t="Ajmal Desert Sunrise Eau de Parfum 100ml – Men's Aromatic Fougère",
     seo_d="Shop Ajmal Desert Sunrise 100ml Eau de Parfum for men. A zesty aromatic fougère with grapefruit, thyme, vetiver and leather. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Citrus"], fr=["Citrus", "Woody", "Fresh"], pname="Desert Sunrise Eau de Parfum")

# ---------------------------------------------------------------- 7 Ajmal Desert Sunset EDP 100ml (Men)
frag(bc="6293708021291", vendor=AJ, title="Ajmal Desert Sunset Eau de Parfum 100ml", gender="Men", size="100", price="33.99", qty=1,
     pyr=[("Top", "Cinnamon, Cardamom, Orange Blossom, Bergamot"), ("Heart", "Vanilla, Elemi"),
          ("Base", "Praline, Musk, Ambroxan, Guaiac Wood, Tonka, Candied Almond")],
     family="Oriental · Vanilla · Spicy · Gourmand", best_for="Evenings, dinners and dates – autumn and winter especially",
     hook="A warm oriental vanilla for men – cinnamon and cardamom melting into creamy vanilla, praline and candied almond.",
     opening="Ajmal Desert Sunset Eau de Parfum 100ml is a warm, sophisticated oriental-vanilla fragrance for men, inspired by the glow of desert twilight. "
             "It opens spicy and bright with cinnamon and cardamom, softened by orange blossom and bergamot. "
             "At the heart, creamy vanilla is given a slightly resinous, smoky edge by elemi. "
             "It dries down smooth and indulgent with praline, candied almond and tonka, while ambroxan, musk and guaiac wood add lift and a soft woody finish. "
             "As an eau de parfum, it leaves a lasting, inviting trail.",
     love=[("Gourmand with a spine", "spice, elemi and guaiac wood keep the vanilla and praline masculine."),
           ("Cosy and inviting", "a warm, sweet trail that is made for close evenings."),
           ("Colder-month signature", "rich enough to shine on autumn and winter nights."),
           ("Pairs with Sunrise", "the evening counterpart to Ajmal Desert Sunrise – an easy gift duo.")],
     faqs=[("What does Desert Sunset smell like?", "Spicy cinnamon and cardamom at first, then creamy vanilla, finishing on sweet praline and almond with a soft woody, musky warmth."),
           ("Is it too sweet for men?", "It is sweet, but cinnamon, cardamom, elemi and guaiac wood give it a warm, spicy, masculine edge."),
           ("When should I wear it?", "It is best in the evening and in cooler months – dinners, dates and festive occasions.")],
     note="EAN 6293708021291 = Superdrug marketplace (Desert Sunset EDP 100ml, 'oriental-vanilla for men': cinnamon, cardamom, vanilla, praline, musk, candied almond). "
          "Full pyramid = FilledWithBarakah UK + DXB Perfume UK (identical). 'Bourbon' origin word left out. Oriental vanilla = Superdrug + DXB. Men = supplier + Superdrug + DXB.",
     seo_t="Ajmal Desert Sunset Eau de Parfum 100ml – Men's Oriental Vanilla",
     seo_d="Shop Ajmal Desert Sunset 100ml Eau de Parfum for men. A warm oriental vanilla with cinnamon, cardamom, praline and almond. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Spicy"], fr=["Vanilla", "Spicy", "Oriental"], pname="Desert Sunset Eau de Parfum")

# ---------------------------------------------------------------- 8 Ajmal Evoke Silver Edition EDP 90ml (Men)
frag(bc="6293708008926", vendor=AJ, title="Ajmal Evoke Silver Edition Eau de Parfum 90ml", gender="Men", size="90", price="32.49", qty=1,
     pyr=[("Top", "Cardamom, Bergamot"), ("Heart", "Olibanum, Orange Blossom"), ("Base", "Amber, Musk")],
     family="Spicy · Woody · Aromatic", best_for="Daily wear, the office and evenings out – all year round",
     hook="A clean, spicy-woody signature for men – cardamom and bergamot over smoky olibanum and a smooth amber-musk base.",
     opening="Ajmal Evoke Silver Edition Eau de Parfum 90ml is an aromatic, spicy-woody fragrance for men from Ajmal's Evoke collection. "
             "It opens fresh and lightly spiced with cardamom and bergamot. "
             "The heart brings resinous olibanum (frankincense) softened by orange blossom, giving the scent a calm, polished depth. "
             "It dries down to warm amber and musk for a smooth, lasting finish. "
             "As an eau de parfum, it is made for confident all-day wear.",
     love=[("Polished everyday scent", "fresh spice and soft incense make an easy signature for work and beyond."),
           ("A touch of incense", "olibanum adds a smooth, resinous character without smokiness taking over."),
           ("Smart silver edition", "a cooler, cleaner take within Ajmal's Evoke line."),
           ("Great value gift", "a 90ml eau de parfum that is a safe bet for most men.")],
     faqs=[("What does Evoke Silver Edition smell like?", "Fresh cardamom and bergamot at first, then a soft incense-and-orange-blossom heart, finishing warm with amber and musk."),
           ("How is it different from Evoke Gold or Midnight?", "Each Evoke edition is its own scent; the Silver Edition is the fresher, aromatic spicy-woody one, built around cardamom and olibanum."),
           ("Is it suitable for the office?", "Yes. It is clean and refined, with a moderate trail that suits daily wear.")],
     note="EAN 6293708008926 = Superdrug marketplace (Evoke Silver Edition EDP 90ml, men: cardamom, bergamot / olibanum, orange blossom / amber, musk, cedar). "
          "Ajmal UK brand site lists bergamot, olibanum, cardamom, orange blossom, violet, amber, musk (no tiers; 'spicy woody'; 2016) – agreed notes used, cedar (Superdrug only) and violet (brand only) left out. "
          "EDP 90ml men = Superdrug + Ajmal UK. Men = supplier + sources.",
     seo_t="Ajmal Evoke Silver Edition Eau de Parfum 90ml – Men's Spicy Woody",
     seo_d="Shop Ajmal Evoke Silver Edition 90ml Eau de Parfum for men. A spicy woody scent with cardamom, bergamot, olibanum and amber. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Aromatic"], fr=["Spicy", "Woody", "Citrus"], pname="Evoke Silver Edition Eau de Parfum")

# ---------------------------------------------------------------- 9 Ajmal Exquisite Essence EDP 100ml (Unisex)
frag(bc="6293708019540", vendor=AJ, title="Ajmal Exquisite Essence Eau de Parfum 100ml", gender="Unisex", size="100", price="51.99", qty=1,
     pyr=[("Top", "Bergamot, Lavender, Geranium"), ("Heart", "Amber, Pink Pepper"), ("Base", "Vanilla, Coffee, Woods")],
     family="Oriental · Floral · Spicy · Sweet", best_for="Work days into evenings – spring and autumn especially",
     hook="A modern oriental with a floral twist – fresh lavender and bergamot over amber and pink pepper, finishing on vanilla and coffee.",
     opening="Ajmal Exquisite Essence Eau de Parfum 100ml is a unisex fragrance that pairs traditional oriental warmth with a modern floral touch. "
             "It opens fresh and aromatic with bergamot, lavender and geranium. "
             "The heart warms up with amber and a spark of pink pepper. "
             "It dries down to a rich, sweet base of vanilla, coffee and woods, smooth and slightly roasted. "
             "As an eau de parfum, it gives a refined, steady presence from day into night.",
     love=[("Fresh to rich", "an aromatic lavender opening that deepens into a warm vanilla-coffee finish."),
           ("Coffee accent", "a subtle roasted note that makes the dry-down feel modern and distinctive."),
           ("Day-to-night", "polished enough for work, warm enough for an evening out."),
           ("A thoughtful gift", "a unisex eau de parfum that suits lovers of warm, sweet scents.")],
     faqs=[("What does Exquisite Essence smell like?", "Fresh bergamot and lavender first, then warm amber with a touch of pink pepper, settling into sweet vanilla, coffee and woods."),
           ("Is it unisex?", "Yes. The aromatic lavender opening and warm woody base make it easy for anyone to wear."),
           ("Is the coffee note strong?", "It is an accent rather than the star – it adds a soft roasted warmth to the vanilla and woods in the dry-down.")],
     note="NEEDS REVIEW: notes conflict. Notes = Ferwer + Cosmetify UK (identical: bergamot, lavender, geranium / amber, pink pepper / vanilla, coffee, woods; Ferwer: 2023, oriental with floral touch; Cosmetify: floral, oriental, spicy, sweet). "
          "Doubt: Anabis (which shows EAN 6293708019540, EDP 100ml unisex) gives a different pyramid (rose, saffron / agarwood, spices / amber, musk, woods) – please check the box. EDP 100ml unisex = Anabis + Ferwer + Cosmetify. Unisex = supplier + sources.",
     seo_t="Ajmal Exquisite Essence Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Ajmal Exquisite Essence 100ml Eau de Parfum, unisex. A modern oriental with lavender, amber, pepper, vanilla and coffee. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Spicy"], fr=["Lavender", "Vanilla", "Oriental"], pname="Exquisite Essence Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 10 Ajmal Noble Notes EDP 100ml (Unisex)
frag(bc="6293708019557", vendor=AJ, title="Ajmal Noble Notes Eau de Parfum 100ml", gender="Unisex", size="100", price="51.99", qty=1,
     pyr=[("Top", "Raspberry, Saffron, Incense"), ("Heart", "Birch, Geranium, Rose"), ("Base", "Benzoin, Oud")],
     family="Oriental · Woody · Fruity · Spicy", best_for="Evenings and formal occasions – autumn and winter especially",
     hook="A refined, smoky oriental – raspberry and saffron with incense, a rose-and-birch heart and a resinous benzoin-oud base.",
     opening="Ajmal Noble Notes Eau de Parfum 100ml is an elegant unisex oriental-woody fragrance with a smoky, fruity character. "
             "It opens with juicy raspberry warmed by saffron and wrapped in a veil of incense. "
             "The heart is floral and woody, where rose and geranium meet smoky birch. "
             "It dries down rich and resinous on benzoin and oud – the depth that gives the scent its 'noble', formal feel. "
             "As an eau de parfum, it has a lasting, distinguished presence.",
     love=[("Smoky and refined", "incense and birch add an elegant smoulder to the fruit and flowers."),
           ("Oud, made approachable", "raspberry and rose soften the resinous oud base."),
           ("Formal-occasion scent", "a confident choice for evenings, weddings and special events."),
           ("Share it", "a unisex fragrance for anyone who loves rich oriental perfumes.")],
     faqs=[("What does Noble Notes smell like?", "Fruity, spiced and smoky at first with raspberry, saffron and incense, then rose and birch, finishing warm and resinous with benzoin and oud."),
           ("Is Noble Notes an oud fragrance?", "Oud is in the base alongside benzoin, giving depth, but the scent is balanced by raspberry, rose and incense rather than dominated by oud."),
           ("When is it best worn?", "It suits evenings, formal occasions and cooler months, when its smoky warmth can shine.")],
     note="NEEDS REVIEW: notes conflict. Notes = FilledWithBarakah UK + Cosmetify UK (identical: raspberry, saffron, incense / birch, geranium, rose / benzoin, oud; Cosmetify adds amberwood). "
          "Doubt: Anabis (which shows EAN 6293708019557, EDP 100ml unisex) gives a different pyramid (cardamom, cloves, black pepper / rose, cedar, leather / patchouli, amber, musk); Parfumo's 2016 entry is different again – please check the box. "
          "EDP 100ml = Anabis + FWB + Cosmetify. Unisex = supplier + Anabis + Cosmetify description.",
     seo_t="Ajmal Noble Notes Eau de Parfum 100ml – Unisex Oriental Woody",
     seo_d="Shop Ajmal Noble Notes 100ml Eau de Parfum, unisex. A smoky oriental woody with raspberry, saffron, incense, rose and oud. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Fruity"], fr=["Fruity", "Rose", "Woody", "Oriental"], pname="Noble Notes Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d00")
