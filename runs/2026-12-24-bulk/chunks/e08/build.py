import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OR = "Orchid"
TJH, RK, SP, WZ = "TJ Hughes", "Rackhams", "Splash (UAE/KW)", "Welzo"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Evoke
frag(bc="6291105874397", vendor=OR, title="Orchid Evoke Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Mandarin, Pear Blossom, Pink Pepper"), ("Heart", "Peony, Freesia, Jasmine"), ("Base", "White Musk, Cashmere Wood, Vanilla")],
     family="Floral · Fruity · Woody", best_for="Daytime, the office and relaxed evenings – spring and summer especially",
     hook="A bright, polished floral-woody scent – sparkling mandarin and pear blossom, a fresh peony heart and a soft vanilla-musk finish.",
     opening="Orchid Evoke Eau de Parfum 100ml is a modern, easy-to-wear unisex fragrance that balances fruit, flowers and creamy woods. "
             "It opens with a juicy lift of mandarin and pear blossom, sharpened by a little pink pepper. "
             "The heart turns fresh and floral with peony, freesia and jasmine, airy rather than heady. "
             "It settles into a clean, gently sweet trail of white musk, cashmere wood and vanilla that sits close to the skin. "
             "As an eau de parfum, it is made to carry you comfortably from morning into the evening.",
     love=[("Uplifting from the first spray", "the fruity, peppery opening feels cheerful and fresh without being sharp."),
           ("Soft, clean finish", "musk, cashmere wood and vanilla leave a cosy, skin-like trail rather than a loud one."),
           ("Shareable", "a unisex blend that suits anyone who likes fresh florals with a creamy edge."),
           ("Everyday value", "a generous 100ml eau de parfum at an easy price for daily wear.")],
     faqs=[("Is Orchid Evoke sweet?", "Only lightly. The vanilla in the base adds softness, but the fresh pear blossom and peony keep it bright rather than sugary."),
           ("Is it suitable for the office?", "Yes. Its clean floral-woody character and close-to-the-skin dry-down make it an easy, inoffensive choice for work."),
           ("Can men wear Evoke?", "Yes. It is sold as unisex – the pink pepper and cashmere wood give the florals a smooth, balanced edge that works on anyone.")],
     note="EAN 6291105874397 = Welzo (Orchid Evoke EDP 100ml, unisex). EDP 100ml = TJ Hughes + Rackhams + Welzo + Splash UAE. "
          "Notes = TJ Hughes + Rackhams + Splash UAE spec list (identical: mandarin, pear blossom, pink pepper / peony, freesia, jasmine / white musk, cashmere wood, vanilla). "
          "Welzo and the Splash description text give a different list (blackcurrant, mandarin, pink pepper, violet, soft wood, musk) – majority pyramid used. "
          "Floral/woody = TJ Hughes + Welzo + Rackhams; floral = Splash. Unisex = supplier + Rackhams + Welzo + Splash. Maker not named by any source (vendor Orchid kept).",
     seo_t="Orchid Evoke Eau de Parfum 100ml – Unisex Fruity Floral Woody",
     seo_d="Shop Orchid Evoke 100ml Eau de Parfum, a unisex floral-woody scent with mandarin, pear blossom, peony and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Jasmine", "Vanilla"], pname="Evoke Eau de Parfum")

# ---------------------------------------------------------------- 2 Exotic Shade
frag(bc="6291105874465", vendor=OR, title="Orchid Exotic Shade Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Mandarin, Pink Pepper, Blackcurrant"), ("Heart", "Ylang-Ylang, Tuberose, Jasmine"), ("Base", "Sandalwood, Amber, Vanilla")],
     family="Floral · Amber · Woody", best_for="Evenings out and special occasions – autumn and winter especially",
     hook="A warm, exotic floral-amber – juicy blackcurrant and pink pepper, lush tuberose and ylang-ylang, and a creamy sandalwood-vanilla base.",
     opening="Orchid Exotic Shade Eau de Parfum 100ml is a rich, unisex floral-amber fragrance made for after-dark wear. "
             "It opens bright and fruity with mandarin and blackcurrant, given a little spark by pink pepper. "
             "The heart is where the 'exotic' comes through: a smooth, sunny white-floral blend of ylang-ylang, tuberose and jasmine. "
             "It dries down to sandalwood, amber and vanilla for a warm, creamy and lingering finish. "
             "As an eau de parfum, it has the depth to stay with you through a long evening.",
     love=[("Lush white florals", "tuberose, ylang-ylang and jasmine give the scent a sensual, tropical warmth."),
           ("Creamy, glowing dry-down", "the sandalwood, amber and vanilla base wraps the florals in softness."),
           ("Evening-ready", "a richer, more dressed-up scent for dinners, parties and cooler nights."),
           ("A generous 100ml", "plenty of fragrance to enjoy, at a very easy price.")],
     faqs=[("Is Exotic Shade a heavy fragrance?", "It is warm and rich rather than heavy. The fruity opening keeps it lively, and the creamy base is smooth instead of smoky."),
           ("When is the best time to wear it?", "It shines in the evening and in cooler months, when its amber and vanilla warmth really comes through."),
           ("Is it more floral or more amber?", "Both: the heart is clearly white-floral, while the dry-down is a soft woody amber with vanilla, so it moves from one to the other as it wears.")],
     note="EDP 100ml = TJ Hughes + Rackhams + Splash UAE. Notes = TJ Hughes + Rackhams (identical: mandarin, pink pepper, blackcurrant / ylang-ylang, tuberose, jasmine / sandalwood, amber, vanilla); "
          "Splash UAE gives a shorter list (bergamot top, florals, sandalwood + amber base) that agrees on the base. Floral amber = TJ Hughes + Rackhams; amber = Splash. "
          "Unisex = supplier + Rackhams (Splash lists it under men). No EAN match found online. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Exotic Shade Eau de Parfum 100ml – Unisex Floral Amber",
     seo_d="Shop Orchid Exotic Shade 100ml Eau de Parfum, a unisex floral amber with blackcurrant, tuberose, ylang-ylang and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Woody"], fr=["Floral", "Jasmine", "Sandalwood", "Vanilla"], pname="Exotic Shade Eau de Parfum")

# ---------------------------------------------------------------- 3 Flora
frag(bc="6291105874069", vendor=OR, title="Orchid Flora Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Bergamot, Green Leaves, Pear"), ("Heart", "Rose, Peony, Lily"), ("Base", "White Musk, Amber, Cedarwood")],
     family="Floral · Fresh · Green", best_for="Daytime and everyday wear – spring and summer especially",
     hook="A fresh garden-in-bloom floral – crisp bergamot, green leaves and pear, a soft rose and peony heart, and a light cedar-musk finish.",
     opening="Orchid Flora Eau de Parfum 100ml is a delicate, fresh floral fragrance, sold here as unisex, inspired by a garden in full bloom. "
             "It opens with bright bergamot, juicy pear and the crisp snap of green leaves. "
             "The heart is gently floral, with rose, peony and lily that feel petal-soft rather than heavy – the 'Flora' of the name. "
             "It settles on white musk, amber and cedarwood for a clean, softly woody dry-down. "
             "As an eau de parfum, it gives a light floral a little more presence through the day.",
     love=[("Fresh and green", "pear and green leaves keep the florals crisp and airy."),
           ("Soft florals", "rose, peony and lily give a pretty, easy bouquet that never feels powdery or old-fashioned."),
           ("A spring-summer signature", "light enough to spray freely on warm days."),
           ("Easy gift", "a cheerful floral at a friendly price that suits most floral lovers.")],
     faqs=[("What kind of floral is Orchid Flora?", "A fresh, green floral: bright pear and leaves first, then a soft rose-peony-lily bouquet, finishing clean and woody."),
           ("Is it suitable for everyday wear?", "Yes. It is light and fresh enough for daily wear, the office and daytime plans."),
           ("Is Flora unisex?", "We list it as unisex, as our supplier does. Some retailers market it to women because of its floral heart, but the green, woody frame makes it easy for anyone who enjoys florals.")],
     note="EDP 100ml = TJ Hughes + Rackhams + Cosmetify. Notes = TJ Hughes + Rackhams (identical: bergamot, green leaves, pear / rose, peony, lily / white musk, amber, cedarwood). "
          "Floral/fresh = TJ Hughes + Rackhams + Cosmetify. Gender: supplier Unisex kept; Rackhams lists it 'for her', TJ Hughes calls it feminine, Cosmetify lists it under men. "
          "No EAN match found online. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Flora Eau de Parfum 100ml – Unisex Fresh Floral",
     seo_d="Shop Orchid Flora 100ml Eau de Parfum, a fresh green floral with bergamot, pear, rose, peony and a soft cedarwood-musk base. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Rose", "Fresh", "Fruity"], pname="Flora Eau de Parfum")

# ---------------------------------------------------------------- 4 Glorious
frag(bc="6291105874076", vendor=OR, title="Orchid Glorious Eau de Parfum 100ml", gender="Unisex", size="100", price="21.99", qty=5,
     pyr=[("Top", "Pear, Melon, Magnolia, Peach, Mandarin, Bergamot"), ("Heart", "Jasmine, Lily of the Valley, Tuberose, Freesia, Rose, Orchid"), ("Base", "Musk, Vanilla, Blackberry, Cedar")],
     family="Floral · Fruity · Woody", best_for="Day-to-evening wear all year round",
     hook="A lush fruity-floral – juicy pear, melon and peach, a big bouquet of jasmine, tuberose and orchid, and a soft vanilla-cedar base.",
     opening="Orchid Glorious Eau de Parfum 100ml is a generous, unisex fruity-floral fragrance from the Pendora Scents collection, crafted in Dubai. "
             "It opens fresh and juicy with pear, melon and peach, brightened by mandarin and bergamot and softened by magnolia. "
             "The heart is a full floral bouquet of jasmine, lily of the valley, tuberose, freesia, rose and orchid. "
             "It dries down to musk, vanilla, blackberry and cedar, a warm and lightly woody finish that keeps a touch of fruit. "
             "As an eau de parfum, it lasts comfortably from day into night.",
     love=[("Fruit-bowl opening", "pear, melon and peach make the first spray feel bright and cheerful."),
           ("A full bouquet", "six heart florals, orchid included, give it a rich, glamorous middle."),
           ("Smooth finish", "vanilla, musk and cedar round off the sweetness so it stays elegant."),
           ("Great value", "a 100ml eau de parfum at one of our friendliest prices.")],
     faqs=[("Who makes Orchid Glorious?", "It is part of the Pendora Scents collection, made in Dubai and sold under the Orchid name."),
           ("Is Glorious very sweet?", "It is fruity and floral, with vanilla in the base, but cedar and musk keep it balanced, so it reads as juicy and bright rather than sugary."),
           ("Is it the same as French Avenue Glorious Oud?", "No. This is Orchid Glorious, a fruity-floral eau de parfum. Glorious Oud by French Avenue is a different, oud-based extrait.")],
     note="EDP 100ml = TJ Hughes + Rackhams. Notes = TJ Hughes + Rackhams (identical lists; Rackhams leaves plum and violet without a tier, so they are left out). "
          "Pendora Scents collection, crafted in Dubai = TJ Hughes + Rackhams; both name the maker as Paris Corner (Pendora Scents is a Paris Corner line) – vendor kept as Orchid as instructed, brand collection Orchid. "
          "Floral fruity = TJ Hughes + Rackhams. Unisex = supplier + Rackhams (TJ Hughes describes it as feminine). No EAN match found online.",
     seo_t="Orchid Glorious Eau de Parfum 100ml – Unisex Fruity Floral",
     seo_d="Shop Orchid Glorious 100ml Eau de Parfum, a unisex fruity floral with pear, melon, peach, jasmine, tuberose and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine", "Vanilla"], pname="Glorious Eau de Parfum")

# ---------------------------------------------------------------- 5 Gyan (needs review)
frag(bc="6291105873840", vendor=OR, title="Orchid Gyan Eau de Parfum 100ml", gender="Men", size="100", price="25.49", qty=5,
     pyr=[], family="Floral · Woody · Musky", best_for="Day or evening, all year round",
     hook="A refined, introspective scent – a soft floral opening, aromatic herbs and smooth woods, and a warm, musky trail.",
     opening="Orchid Gyan Eau de Parfum 100ml is a calm, sophisticated fragrance, listed here for men, built around floral, woody and musky facets. "
             "It begins with a delicate burst of florals before moving into a heart of aromatic herbs and soft woods. "
             "The dry-down is warm and grounding, staying close to the skin for a quietly confident finish. "
             "As an eau de parfum, it is made for lasting wear without being overpowering.",
     love=[("Quietly confident", "a thoughtful, understated scent rather than a loud statement."),
           ("Florals meet woods", "a soft floral start balanced by aromatic herbs and smooth woods."),
           ("Day-to-night", "subtle enough for the office, warm enough for the evening."),
           ("Easy to share", "its gentle floral-woody style also appeals to anyone who likes softer scents.")],
     faqs=[("What does Orchid Gyan smell like?", "Soft and refined: a light floral opening, an aromatic, herbal-woody heart and a warm, musky base that stays close to the skin."),
           ("Is Gyan a strong fragrance?", "No. It is designed to be calm and balanced, with a close, warm dry-down rather than heavy projection."),
           ("Is Gyan only for men?", "We list it for men, but its gentle floral-woody character means it can be worn by anyone who enjoys a soft, musky scent.")],
     status="needs-review",
     note="NEEDS REVIEW: notes not confirmed – TJ Hughes + Rackhams only describe tiers generally (floral top, aromatic herbs + soft woods heart, warm base); Splash KW lists hyacinth, pineapple / iris, jasmine, pink pepper / vetiver, musk, patchouli, amber, vanilla (single source); Welzo lists no notes. General wording used. "
          "Gender: supplier says Men (kept); TJ Hughes, Rackhams and Splash sell it as unisex and Welzo calls it a women's perfume – please check the pack. "
          "EAN 6291105873840 = Welzo (Orchid Gyan EDP 100ml). EDP 100ml = TJ Hughes + Rackhams + Welzo + Splash. Floral/woody/musky = TJ Hughes + Rackhams. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Gyan Eau de Parfum 100ml – Men's Floral Woody Musk",
     seo_d="Shop Orchid Gyan 100ml Eau de Parfum for men, a refined floral-woody fragrance with aromatic herbs and a warm, musky trail. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody"], pname="Gyan Eau de Parfum")

# ---------------------------------------------------------------- 6 Heritage Pour Homme
frag(bc="6291105875004", vendor=OR, title="Orchid Heritage Eau de Parfum 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=[("Top", "Lemon Zest, Cardamom, Mint"), ("Heart", "Violet Leaf, Cinnamon, Clove"), ("Base", "Leather, Oakmoss, Sandalwood")],
     family="Aromatic · Spicy · Leather", best_for="Smart daywear, the office and formal evenings – autumn and winter especially",
     hook="A classic-meets-modern men's scent – zesty lemon, cardamom and mint, a spiced violet-leaf heart and a leather-oakmoss base.",
     opening="Orchid Heritage Eau de Parfum 100ml (sold as Heritage Pour Homme) is a refined men's fragrance that pairs a classic structure with a modern finish. "
             "It opens with a bright, fresh lift of lemon zest, cardamom and cool mint. "
             "The heart turns spiced and green with violet leaf, cinnamon and clove. "
             "It settles into a deep, grounded base of leather, oakmoss and sandalwood – this is where the 'Heritage' comes through, with a traditional, barbershop-style depth. "
             "As an eau de parfum, it has the staying power for a full day and into the evening.",
     love=[("Timeless character", "leather, oakmoss and spice give it the feel of a classic gentleman's fragrance."),
           ("Fresh start", "lemon and mint keep the opening clean and energising."),
           ("Made for smart occasions", "polished enough for the office, formal events and dinners."),
           ("A great gift for him", "a 100ml eau de parfum that suits men who like traditional, well-groomed scents.")],
     faqs=[("Is Orchid Heritage a fresh or a warm fragrance?", "Both: it starts fresh with lemon and mint, then warms up with cinnamon and clove, finishing on leather and woods."),
           ("Is it suitable for the office?", "Yes. Its clean, refined character works well for daily wear at work, especially with a light application."),
           ("Who will enjoy it most?", "Men who like classic aromatic-spicy scents with a leathery, mossy base – a more traditional style than sweet modern fragrances.")],
     note="EAN 6291105875004 = Welzo (Orchid Heritage Pour Homme EDP 100ml, men). EDP 100ml = TJ Hughes + Rackhams + Welzo + ClearChemist + Cosmetify. "
          "Notes = TJ Hughes + Rackhams (identical: lemon zest, cardamom, mint / violet leaf, cinnamon, clove / leather, oakmoss, sandalwood). ClearChemist gives a different, vague list (orchid + violet heart, cedar, amber, musk base); Welzo only 'floral and dark spice' – majority used. "
          "Family wording from the notes (aromatic/spicy/leather). Men = supplier + all sources. Retail name is 'Heritage Pour Homme'; title kept as 'Orchid Heritage' to match the other Orchid drafts in this run (which drop Pour Homme/Femme). Maker not named (vendor Orchid kept).",
     seo_t="Orchid Heritage Eau de Parfum 100ml – Men's Spicy Leather",
     seo_d="Shop Orchid Heritage Pour Homme 100ml Eau de Parfum for men. A classic spicy scent with lemon, clove, leather and oakmoss. Free UK delivery over £40.",
     of=["Aromatic", "Spicy", "Leather"], fr=["Spicy", "Citrus", "Woody", "Sandalwood"], pname="Heritage Pour Homme Eau de Parfum")

# ---------------------------------------------------------------- 7 Magnificent Night
frag(bc="6291105873796", vendor=OR, title="Orchid Magnificent Night Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[("Top", "Blackcurrant, Saffron, Bergamot"), ("Heart", "Rose, Tuberose, Incense"), ("Base", "Patchouli, Oud, Tonka Bean")],
     family="Oriental · Woody · Spicy", best_for="Evenings, celebrations and special occasions – autumn and winter especially",
     hook="A dark, smoky evening scent – blackcurrant and saffron, rose and incense, and a deep oud-patchouli base.",
     opening="Orchid Magnificent Night Eau de Parfum 100ml is a rich, mysterious unisex fragrance made for twilight and after-dark occasions. "
             "It opens with juicy blackcurrant, warm saffron and a bright touch of bergamot. "
             "The heart brings rose and tuberose wrapped in smoky incense, giving it a sensual, almost ceremonial feel. "
             "It dries down to patchouli, oud and tonka bean – this is how it delivers on 'Night': a deep, resinous and slightly sweet trail that lingers. "
             "As an eau de parfum, it is built for a long evening out.",
     love=[("Made for after dark", "smoky incense and oud give it a sophisticated, nocturnal mood."),
           ("Rose with depth", "rose and tuberose sit on a resinous base for a rich, sensual heart."),
           ("Warm, lingering trail", "tonka bean softens the oud and patchouli for a smooth finish."),
           ("Festive and gift-worthy", "a natural choice for winter nights, parties and celebrations.")],
     faqs=[("Does Magnificent Night contain oud?", "Yes, oud is one of its base notes, alongside patchouli and tonka bean, which give the dry-down its dark, warm depth."),
           ("Is it suitable for daytime?", "It is best in the evening. Its smoky incense and oud base feel rich, so use a light hand if you wear it during the day."),
           ("Who is it for?", "Anyone who enjoys Middle Eastern-style rose-and-oud scents. It is unisex and wears beautifully on both men and women.")],
     note="EDP 100ml = TJ Hughes + Rackhams + Splash UAE. Notes = TJ Hughes + Rackhams (identical: blackcurrant, saffron, bergamot / damask rose, tuberose, incense / patchouli, oud, tonka bean; 'damask' left out); "
          "Splash UAE has a longer list that agrees on bergamot, rose, tuberose, incense, oud, patchouli. Warm/spicy oriental = Splash + TJ Hughes ('rich, mysterious'). "
          "Unisex = supplier + Rackhams (Splash lists it under men). No EAN match found online. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Magnificent Night Eau de Parfum 100ml – Unisex Oud Rose",
     seo_d="Shop Orchid Magnificent Night 100ml Eau de Parfum, a unisex evening scent with saffron, rose, incense, oud and patchouli. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Rose", "Oriental", "Spicy", "Woody"], pname="Magnificent Night Eau de Parfum")

# ---------------------------------------------------------------- 8 Margarita
frag(bc="6291105875073", vendor=OR, title="Orchid Margarita Eau de Parfum 100ml", gender="Unisex", size="100", price="30.99", qty=5,
     pyr=[("Top", "Lime Zest, Lemon, Orange"), ("Heart", "Sea Salt, Tequila Accord, Mint Leaves"), ("Base", "Amber, White Woods, Musk")],
     family="Citrus · Aromatic · Fresh", best_for="Daytime, holidays and relaxed summer evenings – spring and summer especially",
     hook="A fresh cocktail in a bottle – zesty lime and lemon, salty tequila and mint, and a soft amber-woods finish.",
     opening="Orchid Margarita Eau de Parfum 100ml, from The Fusion Scentology collection, is a playful, unisex citrus-aromatic fragrance inspired by a freshly mixed margarita. "
             "It opens with a bright squeeze of lime zest, lemon and orange. "
             "The heart is where the cocktail comes alive: a salty-rim accord of sea salt with a tequila accord and cool mint leaves. "
             "It dries down to amber, white woods and musk, a smooth and gently warm finish that keeps the freshness going. "
             "As an eau de parfum, it gives a zesty scent more staying power than a typical cologne.",
     love=[("Cocktail-hour fun", "a fresh, salty-citrus twist that feels like a holiday."),
           ("Cooling and zesty", "lime, lemon and mint are made for hot days."),
           ("Smooth dry-down", "amber, white woods and musk keep it from fading too fast."),
           ("A fun gift", "part of Orchid's Fusion Scentology cocktail-inspired line – a playful present for citrus lovers.")],
     faqs=[("Does it smell like an actual margarita?", "It is inspired by one: fresh lime and lemon, a salty sea-salt accord and a tequila accord, softened by mint and a smooth woody-musk base."),
           ("Is it a summer fragrance?", "Yes. Its citrus, salt and mint character is at its best in spring and summer, from daytime to relaxed evenings."),
           ("Is it sweet?", "No. It is fresh and zesty rather than sugary, with only a gentle warmth from the amber in the base.")],
     note="EDP 100ml = TJ Hughes + Rackhams; Centrepoint KSA lists 'Orchid Margarita Scentology EDP' (women). Notes = TJ Hughes + Rackhams (identical: lime zest, lemon, orange / sea salt, tequila accord, mint leaves / amber, white woods, musk). "
          "Citrus aromatic = TJ Hughes + Rackhams. Retail name 'The Fusion Scentology Margarita'; title follows supplier name 'Orchid Margarita' to match the sibling drafts (Pina Colada, Aperol Spritz). Unisex = supplier + Rackhams. No EAN match found online. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Margarita Eau de Parfum 100ml – Unisex Citrus Aromatic",
     seo_d="Shop Orchid Margarita 100ml Eau de Parfum from The Fusion Scentology line, a unisex citrus with lime, sea salt and mint. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Fresh"], fr=["Citrus", "Fresh"], pname="Margarita Eau de Parfum (The Fusion Scentology)")

# ---------------------------------------------------------------- 9 Modena Contessa (needs review)
frag(bc="3534886810332", vendor=OR, title="Orchid Modena Contessa Eau de Parfum 85ml", gender="Women", size="85", price="26.99", qty=5,
     pyr=[], family="Floral", best_for="Evenings and special occasions, as well as everyday elegance",
     hook="An elegant, feminine floral with a modern, confident character – made to feel polished from day to night.",
     opening="Orchid Modena Contessa Eau de Parfum 85ml is a women's floral fragrance from Orchid's Italian-inspired Modena collection. "
             "It is designed to balance classic elegance with modern charm, with a sensual floral character at its heart. "
             "The scent develops from a bright opening into a soft, feminine floral heart and finishes with a warm, lingering dry-down. "
             "As an eau de parfum, it is made for lasting wear.",
     love=[("Italian-inspired collection", "part of the Modena 'Per Donne' range, alongside Sardinia, Sicilia and Veneza."),
           ("Elegant and feminine", "a refined floral that feels dressed-up without being fussy."),
           ("Day or night", "polished enough for special occasions, easy enough for everyday."),
           ("Handy 85ml size", "a generous bottle that is easy to gift.")],
     faqs=[("What is the Modena collection?", "Modena is Orchid's 'Per Donne' line of women's eau de parfums with Italian-inspired names – Contessa, Sardinia, Sicilia and Veneza."),
           ("Is Contessa suitable for special occasions?", "Yes. It is designed with an elegant, sensual floral character that suits evenings and occasions, while staying wearable every day."),
           ("What does 'Per Donne' mean?", "It is Italian for 'for women' – Contessa is a women's fragrance.")],
     status="needs-review",
     note="NEEDS REVIEW: notes not confirmed by 2 sources – only Rackhams lists notes (blackcurrant, pink pepper, mandarin / tuberose, rose, iris / amber, vanilla, sandalwood; floral oriental); Cosmetify says only 'floral and woody'. General floral wording used. "
          "EDP 85ml women = Rackhams + Cosmetify + Welzo (Modena variant list). Modena range Contessa/Sardinia/Sicilia/Veneza = Welzo + Rackhams + Cosmetify. "
          "EAN 3534886810332 not found online (sibling Sardinia 3534886810349 is confirmed by Welzo, so the code range fits). Sources spell the sister scent 'Veneza'; the sibling draft uses 'Venezia'. Retail name includes 'Per Donne'; title matches sibling drafts Modena Sicilia/Venezia. Women = supplier + sources. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Modena Contessa Eau de Parfum 85ml – Women's Floral",
     seo_d="Shop Orchid Modena Contessa Per Donne 85ml Eau de Parfum for women, an elegant floral from the Italian-inspired Modena range. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral"], pname="Modena Contessa Per Donne Eau de Parfum")

# ---------------------------------------------------------------- 10 Modena Sardinia
frag(bc="3534886810349", vendor=OR, title="Orchid Modena Sardinia Eau de Parfum 85ml", gender="Women", size="85", price="26.99", qty=5,
     pyr=[("Top", "Bergamot, Mandarin"), ("Heart", "Orchid"), ("Base", "Sandalwood")],
     family="Floral · Woody · Citrus", best_for="Daytime and summer evenings – spring and summer especially",
     hook="A sunlit Mediterranean floral – crisp bergamot and mandarin, a creamy orchid heart and a soft sandalwood finish.",
     opening="Orchid Modena Sardinia Eau de Parfum 85ml is a bright floral-woody fragrance for women, inspired by Mediterranean sunshine. "
             "It opens with a crisp, sparkling burst of bergamot and mandarin. "
             "The heart is a smooth, creamy floral built around orchid, with a sunny, slightly tropical feel that suits its island name. "
             "It settles into warm, soft sandalwood for a gentle, lingering finish. "
             "As an eau de parfum, it carries comfortably from daytime into the evening.",
     love=[("Holiday mood", "citrus and creamy florals that bring Sardinian sunshine to mind."),
           ("Orchid at the heart", "a soft, elegant floral centre that is fitting for the Orchid house."),
           ("Warm woody finish", "sandalwood keeps the dry-down smooth and close to the skin."),
           ("Part of the Modena range", "an Italian-inspired 'Per Donne' collection that is lovely to gift.")],
     faqs=[("What does Modena Sardinia smell like?", "Bright and sunny: fresh bergamot and mandarin, a creamy orchid-led floral heart and a soft, warm sandalwood base."),
           ("Is it a summer fragrance?", "It is at its best in spring and summer, but its woody base also makes it easy to wear on cooler evenings."),
           ("How is it different from Modena Contessa?", "Sardinia is the fresher, sunnier citrus-floral of the range, while Contessa is the more elegant, sensual floral.")],
     note="EAN 3534886810349 = Welzo (Orchid Modena Sardinia Per Donne EDP 85ml). EDP 85ml women = Rackhams + Welzo + Cosmetify. "
          "Notes = only those Rackhams and Welzo agree on (bergamot, mandarin / orchid / sandalwood); Rackhams also lists green leaves, frangipani, ylang-ylang, musk, amber, Welzo jasmine and vanilla – left out. "
          "Floral woody = Welzo + Rackhams; Mediterranean inspiration = Rackhams. Retail name includes 'Per Donne'; title matches sibling drafts Modena Sicilia/Venezia. Women = supplier + sources. Maker not named (vendor Orchid kept).",
     seo_t="Orchid Modena Sardinia Eau de Parfum 85ml – Women's Floral",
     seo_d="Shop Orchid Modena Sardinia Per Donne 85ml Eau de Parfum for women. A sunny floral with bergamot, orchid and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Citrus"], fr=["Floral", "Citrus", "Sandalwood"], pname="Modena Sardinia Per Donne Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e08")
