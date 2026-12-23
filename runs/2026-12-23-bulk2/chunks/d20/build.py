import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
JB, JJ, KL, LC = "Jacques Bogart", "Just Jack", "Karl Lagerfeld", "Lacoste"

# ---------------------------------------------------------------- 1 Silver Scent Platinum EDP 100ml
frag(bc="3355991001671", vendor=JB, title="Jacques Bogart Silver Scent Platinum Eau de Parfum 100ml", gender="Unisex", size="100", price="29.49", qty=5,
     pyr=[("Top", "Cardamom, Pink Pepper, Elemi"), ("Heart", "Lavender, Cypress, Sage"), ("Base", "Amber, Cedarwood, Patchouli")],
     family="Woody · Aromatic · Spicy", best_for="Evenings out, work and smart occasions – autumn and winter especially",
     hook="A polished, spicy-aromatic take on Silver Scent – sparkling cardamom and pink pepper over lavender, sage and a warm amber-cedar base.",
     opening="Jacques Bogart Silver Scent Platinum Eau de Parfum 100ml is a unisex woody aromatic fragrance and a newer, eau de parfum member of the Silver Scent family. "
             "It opens with a lively, peppery spark of cardamom, pink pepper and resinous elemi. "
             "The heart turns cool and herbal, as lavender, cypress and sage give it a clean, aromatic backbone. "
             "It settles into a smooth base of amber, cedarwood and patchouli, warm and woody without feeling heavy. "
             "As an eau de parfum, it has more depth and staying power than the original Silver Scent eau de toilette.",
     love=[("A sleek Silver Scent flanker", "the familiar Bogart signature reinterpreted as a spicier, more refined eau de parfum."),
           ("Spice with a clean finish", "warm pepper and cardamom are balanced by fresh herbs, so it feels sharp rather than sweet."),
           ("Easy to share", "a unisex aromatic-woody scent that suits anyone who likes crisp, grown-up fragrances."),
           ("Great value 100ml", "a generous eau de parfum bottle at an accessible price – a smart gift.")],
     faqs=[("How is Silver Scent Platinum different from the original Silver Scent?", "Platinum is an eau de parfum built on pink pepper, cardamom, lavender and amber-cedar woods, giving a more aromatic, spicy-woody character than the classic eau de toilette."),
           ("Is Silver Scent Platinum for men or women?", "It is sold as a unisex fragrance. Its aromatic, woody style leans classic-masculine, but the clean lavender heart makes it easy for anyone to wear."),
           ("When is it best worn?", "Its warm amber and cedar base shines on cooler days and evenings, while the fresh herbal heart keeps it smart enough for the office.")],
     note="EAN 3355991001671 = Jomashop (Unisex Silver Scent Platinum EDP Spray 3.4oz) + eBay title. EDP 100ml = Jomashop + Sugapash AU + Perfume-Click. "
          "Notes = Sugapash pyramid (cardamom, pink pepper, elemi / lavender, cypress, sage / amber, cedarwood, patchouli) + Perfume-Click (same nine notes, unlayered). "
          "Woody aromatic = Perfume-Click; aromatic/woody/spicy/amber accords = Sugapash. Launch year left out (only Perfume-Click: 2020). Few sources overall – brand page not found. "
          "Unisex = supplier + Jomashop + Sugapash (Perfume-Click lists men).",
     seo_t="Jacques Bogart Silver Scent Platinum Eau de Parfum 100ml – Unisex",
     seo_d="Shop Jacques Bogart Silver Scent Platinum 100ml Eau de Parfum, unisex. A woody aromatic with cardamom, lavender, sage and amber. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Spicy"], fr=["Spicy", "Lavender", "Woody"], pname="Silver Scent Platinum Eau de Parfum")

# ---------------------------------------------------------------- 2 Just Jack Italian Leather EDP 100ml
frag(bc="6294015119404", vendor=JJ, title="Just Jack Italian Leather Eau de Parfum 100ml", gender="Unisex", size="100", price="22.99", qty=1,
     pyr=[("Top", "Saffron, Raspberry"), ("Heart", "Thyme, Olibanum, Night-Blooming Jasmine"), ("Base", "Black Suede, Amberwood")],
     family="Leather · Amber · Woody", best_for="Evenings, dinners and formal occasions – autumn and winter especially",
     hook="A rich, velvety leather scent – spiced saffron and juicy raspberry wrapped in incense, jasmine and soft black suede.",
     opening="Just Jack Italian Leather Eau de Parfum 100ml is a unisex leather fragrance made by Sterling Perfumes, with a smooth, amber-woody character. "
             "It opens on a striking contrast of warm, leathery saffron and tart, fruity raspberry. "
             "The heart brings herbal thyme, smoky olibanum and heady night-blooming jasmine, adding depth and a hint of mystery. "
             "It dries down to black suede and amberwood – this is where the 'Italian Leather' comes through, as a soft, supple leather accord rather than a harsh one, warmed by glowing amber woods. "
             "As an eau de parfum, it is made to linger.",
     love=[("Leather made soft", "a suede-like leather finish that feels refined and wearable, not heavy."),
           ("Spice meets fruit", "saffron and raspberry give an addictive opening that sets it apart from classic leathers."),
           ("For anyone", "a unisex scent that suits both her and him for evenings and special occasions."),
           ("Luxury feel, friendly price", "an indulgent leather-amber style in a generous 100ml bottle – an easy gift.")],
     faqs=[("What does Just Jack Italian Leather smell like?", "Warm and plush: saffron and raspberry at first, then a smoky incense and jasmine heart, settling into soft suede and amber woods."),
           ("Is it a strong leather fragrance?", "It is a smooth, suede-style leather rather than a raw, smoky one, so it feels rich but approachable."),
           ("Is Italian Leather a good choice for winter?", "Yes. Its amberwood and suede base feels cosy in cooler months and is ideal for evenings and dressier occasions.")],
     note="EAN 6294015119404 = Notino UK image filenames (Italian Leather EDP unisex 100ml, code JJK00465). EDP 100ml = Notino + Tesco + McGrocer + Ferwer. "
          "Notes = Notino + Ferwer + Tesco + McGrocer (identical; 'black suede' per Tesco/McGrocer, 'suede' per Notino/Ferwer). Made by Sterling Perfumes = Tesco + McGrocer. "
          "Leather/amber/woody = Ferwer + suede/amberwood notes; Notino says aromatic. Autumn/winter, evening = Ferwer. Unisex = supplier + Notino + Ferwer.",
     seo_t="Just Jack Italian Leather Eau de Parfum 100ml – Unisex Leather",
     seo_d="Shop Just Jack Italian Leather 100ml Eau de Parfum, unisex. A rich leather scent with saffron, raspberry, jasmine and suede. Free UK delivery over £40.",
     of=["Leather", "Woody", "Spicy"], fr=["Spicy", "Fruity", "Jasmine", "Woody"], pname="Italian Leather Eau de Parfum")

# ---------------------------------------------------------------- 3 Just Jack Patchouli EDP 100ml (new design)
frag(bc="6294015175875", vendor=JJ, title="Just Jack Patchouli Eau de Parfum 100ml", gender="Women", size="100", price="28.49", qty=1,
     pyr=[("Top", "Bergamot, Peony, White Flowers"), ("Heart", "Rose, Jasmine"), ("Base", "Patchouli, Woody Notes")],
     family="Woody · Floral", best_for="Late afternoons and evenings – autumn and winter especially",
     hook="A warm, sophisticated patchouli – bright bergamot and peony, a soft rose-jasmine heart and an earthy, woody finish.",
     opening="Just Jack Patchouli Eau de Parfum 100ml is a rich, woody-floral fragrance for women, presented here in the brand's new bottle design. "
             "It opens bright and airy with bergamot, peony and white flowers. "
             "A smooth floral heart of rose and jasmine follows, rounding the scent out with softness. "
             "In the drydown patchouli takes centre stage – earthy, deep and slightly sweet – set on warm woody notes, so the name is delivered as a lasting, grounded base that carries the scent. "
             "As an eau de parfum, it gives a warm trail that stays with you.",
     love=[("Patchouli, polished", "flowers soften the earthy patchouli for a refined, modern take on a classic note."),
           ("From day to evening", "a bright start for daytime that deepens into something cosy for evenings."),
           ("Warm and grown-up", "an elegant woody floral for anyone who loves depth over sweetness."),
           ("Refreshed design", "the new-look Just Jack bottle makes it a smart, affordable gift.")],
     faqs=[("What does Just Jack Patchouli smell like?", "It opens fresh and floral with bergamot and peony, moves through rose and jasmine, then settles into a warm, earthy patchouli and wood base."),
           ("Is it a heavy patchouli fragrance?", "Not really. The citrus and floral notes keep it smooth and balanced, with patchouli showing most in the drydown."),
           ("Can I wear it during the day?", "Yes. The bergamot and peony opening feels bright enough for daytime, though the warm patchouli drydown really comes into its own from late afternoon into the evening.")],
     note="EAN 6294015175875 = The Virtual Mall/Shopperazzi UK (GTIN 06294015175875, Patchouli EDP 100ml). EDP 100ml = Virtual Mall + Rackhams + Cosmetify. "
          "Notes = Virtual Mall (bergamot, white flowers, peony / rose, jasmine / patchouli, woody notes) + Rackhams (bergamot, white peony, coriander / rose absolute, jasmine, ambrette / patchouli, blonde woods, incense) – only shared notes used. "
          "Woody = Rackhams; floral woody = Virtual Mall + Cosmetify. Evening/cooler weather = Rackhams. Old vs new design scent sameness not confirmed – not claimed. "
          "Gender: supplier says Women (kept); Notino has a women's variant, but Rackhams/Cosmetify file it under men – please check.",
     seo_t="Just Jack Patchouli Eau de Parfum 100ml – Women's Woody Floral",
     seo_d="Shop Just Jack Patchouli 100ml Eau de Parfum for women. A warm woody floral with bergamot, peony, rose, jasmine and patchouli. Free UK delivery over £40.",
     of=["Woody", "Floral"], fr=["Woody", "Floral", "Rose", "Jasmine"], pname="Patchouli Eau de Parfum")

# ---------------------------------------------------------------- 4 Just Jack Vetiver EDP 100ml (new design)
frag(bc="6294015175882", vendor=JJ, title="Just Jack Vetiver Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=1,
     pyr=[("Top", "Orange Blossom, Grapefruit"), ("Heart", "Spicy Notes, Orris Root, Nutmeg"), ("Base", "Vetiver, Amber, Oakmoss")],
     family="Woody · Citrus · Spicy", best_for="Daytime through evening, everyday and special occasions – especially cooler months",
     hook="A crisp, earthy vetiver – zesty grapefruit and orange blossom, warm nutmeg and orris, and a mossy amber-vetiver base.",
     opening="Just Jack Vetiver Eau de Parfum 100ml is a unisex citrus-spicy woody fragrance, shown here in the brand's new bottle design. "
             "It opens fresh and bright with grapefruit and orange blossom. "
             "The heart warms up with spices, powdery orris root and nutmeg, adding an earthy, slightly sweet edge. "
             "Vetiver comes through fully in the base – green, smoky and rooty – grounded by amber and oakmoss, which is how the scent lives up to its name. "
             "As an eau de parfum, it leaves a smooth, lasting trail.",
     love=[("Vetiver at its heart", "a dry, earthy vetiver drydown framed by amber and mossy depth."),
           ("Fresh to warm", "a citrus lift that gives way to spice, so it works from morning to night."),
           ("For him and her", "a unisex woody scent that is easy to share."),
           ("New-look bottle", "the updated Just Jack design makes it a stylish, affordable gift.")],
     faqs=[("What does Just Jack Vetiver smell like?", "It starts with zesty grapefruit and orange blossom, warms into nutmeg and orris, and dries down to an earthy, mossy vetiver with amber."),
           ("Is it suitable for everyday wear?", "Yes. The fresh citrus opening keeps it easy for daytime, while the woody base gives it enough depth for evenings."),
           ("Does it suit women as well as men?", "Yes. It is a unisex fragrance – its citrus and orris notes soften the woody vetiver so anyone can wear it.")],
     note="EAN 6294015175882 = The Virtual Mall/Shopperazzi UK (GTIN 06294015175882, Vetiver EDP 100ml, listed as new). EDP 100ml = Shopperazzi + Notino + Rackhams. "
          "Notes = Shopperazzi + Notino (identical: orange blossom, grapefruit / spicy notes, orris root, nutmeg / vetiver, amber, oakmoss); Rackhams agrees on most (puts vetiver/sage in heart). "
          "Citrus/aromatic/spicy = Notino; citrus spicy woody = Shopperazzi. Daytime-to-evening, cooler months = Rackhams. Notino's older-design EAN is 6294015119442. "
          "Unisex = supplier + Notino description ('for him and for her'); Notino/Superdrug categorise it under men.",
     seo_t="Just Jack Vetiver Eau de Parfum 100ml – Unisex Woody Citrus",
     seo_d="Shop Just Jack Vetiver 100ml Eau de Parfum, unisex. An earthy woody scent with grapefruit, nutmeg, orris, vetiver and oakmoss. Free UK delivery over £40.",
     of=["Woody", "Citrus", "Spicy"], fr=["Woody", "Citrus", "Spicy"], pname="Vetiver Eau de Parfum")

# ---------------------------------------------------------------- 5 Karl Lagerfeld Vienna Opera EDT 100ml
frag(bc="3386460130066", vendor=KL, title="Karl Lagerfeld Vienna Opera Eau de Toilette 100ml", gender="Unisex", size="100", price="24.99", qty=1,
     pyr=[("Top", "Grapefruit, Basil, Black Pepper"), ("Heart", "Lavender, Sage, Apple"), ("Base", "Sandalwood, Cedarwood, Vetiver")],
     family="Aromatic · Woody · Fresh", best_for="Daytime, the office and city breaks – spring and autumn especially",
     hook="A fresh, cultured aromatic – peppery grapefruit and basil, a lavender-sage heart and a smooth sandalwood-cedar finish.",
     opening="Karl Lagerfeld Vienna Opera Eau de Toilette 100ml is a fresh aromatic-woody fragrance from Karl Lagerfeld's collection of city-inspired fragrances, launched in 2022 and inspired by Vienna, a city Karl Lagerfeld knew well. "
             "It opens with sparkling grapefruit, green basil and a crack of black pepper. "
             "The heart is herbal and gently fruity, with lavender, sage and crisp apple. "
             "It dries down to sandalwood, cedarwood and vetiver for a clean, refined woody trail. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("A city in a bottle", "part of Karl Lagerfeld's collection of fragrances inspired by his favourite cities."),
           ("Fresh with a spicy edge", "black pepper and basil give the classic aromatic style a modern twist."),
           ("Effortless everyday scent", "light enough for the office, polished enough for an evening at the theatre."),
           ("A cultured gift", "a stylish choice for anyone who loves travel, design and fresh woody fragrances.")],
     faqs=[("What inspired Vienna Opera?", "It is part of Karl Lagerfeld's city-inspired fragrance collection and draws on Vienna's cultural heritage – Karl Lagerfeld taught at the city's Academy of Fine Arts and often visited its opera house."),
           ("What does it smell like?", "Fresh and aromatic: zesty grapefruit and basil with a peppery kick, a herbal lavender-sage heart with a touch of apple, and a smooth woody base."),
           ("Is it a good office fragrance?", "Yes. As a clean, fresh eau de toilette it is easy-going and not overpowering, making it ideal for daytime and work.")],
     note="EAN 3386460130066 = Notino UK image filenames (Vienna Opera EDT 100ml, code LAG00735). EDT 100ml = Notino + Fragrance Direct + Lookfantastic + Proshop. "
          "Notes = Parfumo + Notino (identical); Fragrance Direct lists a different pyramid (mandarin, rose, gardenia, patchouli) – majority used. "
          "Aromatic woody = Notino; fresh-woody = Parfumo; fresh aromatic = Fragrance Direct. 2022 = Parfumo + Notino. Cities collection + Vienna Academy/opera link = Notino (+ FD Vienna inspiration). "
          "Perfumer (Aliénor Massenet, Parfumo only) left out. Gender: supplier says Unisex (kept as instructed), but all sources sell it as a MEN'S fragrance – please check.",
     seo_t="Karl Lagerfeld Vienna Opera Eau de Toilette 100ml – Aromatic Woody",
     seo_d="Shop Karl Lagerfeld Vienna Opera 100ml Eau de Toilette. A fresh aromatic woody scent with grapefruit, basil and sandalwood. Free UK delivery over £40.",
     of=["Aromatic", "Woody", "Fresh"], fr=["Citrus", "Lavender", "Sandalwood", "Woody"], pname="Vienna Opera Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Lacoste L.12.12 Blanc EDT 100ml
frag(bc="0737052413174", vendor=LC, title="Lacoste Eau de Lacoste L.12.12 Blanc Eau de Toilette 100ml", gender="Men", size="100", price="43.99", qty=3,
     pyr=[("Top", "Grapefruit, Cardamom"), ("Heart", "Tuberose, Ylang-Ylang"), ("Base", "Vetiver, Suede")],
     family="Woody · Aromatic", best_for="Everyday wear, sport and casual weekends – spring and summer especially",
     hook="Crisp and clean like a fresh white polo – zesty grapefruit and cardamom, a surprising floral heart and a soft suede-vetiver base.",
     opening="Lacoste Eau de Lacoste L.12.12 Blanc Eau de Toilette 100ml is a woody aromatic fragrance for men, inspired by the iconic L.12.12 polo shirt created by René Lacoste. "
             "It opens fresh and invigorating with grapefruit and a cool, spicy touch of cardamom. "
             "The heart brings an unexpected smoothness with tuberose and ylang-ylang, giving it a modern, relaxed masculinity. "
             "It dries down to vetiver and suede, clean and softly textured – just like the piqué cotton of the white polo it is named after. "
             "As an eau de toilette, it is light, fresh and easy to reapply.",
     love=[("The white polo, bottled", "a clean, sporty-chic scent inspired by Lacoste's most famous shirt."),
           ("Fresh but not plain", "a floral heart and suede base give it more character than a typical fresh scent."),
           ("Iconic design", "the bottle and box feature the petit piqué pattern and the Lacoste crocodile."),
           ("A dependable gift", "a modern classic that suits almost any man's everyday wardrobe.")],
     faqs=[("What does L.12.12 Blanc smell like?", "Clean and fresh: zesty grapefruit and cardamom first, a smooth tuberose and ylang-ylang heart, then a soft finish of vetiver and suede."),
           ("Is this the Eau de Toilette or the Eau de Parfum?", "This is the original L.12.12 Blanc Eau de Toilette in 100ml. The L.12.12 Blanc Eau de Parfum is a separate fragrance with its own listing."),
           ("Is L.12.12 Blanc good for summer?", "Yes. Its crisp citrus opening and light woody base make it a great warm-weather and everyday fragrance, though it is easy to wear all year.")],
     note="EAN 0737052413174 = Galeries Lafayette L.12.12 Blanc EDT listings + Dillard's (search hit for the barcode); stockfile also lists 3386460149082. EDT 100ml = Boots + Lookfantastic + Escentual + Galeries Lafayette. "
          "Notes = Boots + Escentual (identical: grapefruit, cardamom / tuberose, ylang-ylang / vetiver, suede). Woody aromatic = Boots + Escentual. "
          "L.12.12 polo inspiration + petit piqué bottle with crocodile = Boots + Escentual. Not a duplicate of existing Blanc EAU DE PARFUM listing (3386460149129, a separate product). "
          "Men = supplier + sources. No safety alerts seen on retailer pages.",
     seo_t="Lacoste Eau de Lacoste L.12.12 Blanc Eau de Toilette 100ml – Men's",
     seo_d="Shop Lacoste L.12.12 Blanc 100ml Eau de Toilette for men. A clean woody aromatic with grapefruit, cardamom, tuberose and suede. Free UK delivery over £40.",
     of=["Woody", "Aromatic", "Fresh"], fr=["Citrus", "Floral", "Woody"], pname="Eau de Lacoste L.12.12 Blanc Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d20")
