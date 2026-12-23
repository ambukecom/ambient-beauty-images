import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d11"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

ET, FL = "Ellen Tracy", "Flavia"
SG = " No Safety Gate / UK recall found for this EAN (checked gov.uk OPSS recall 2605-0070 and Safety Gate lilial round-up; retailer pages show no alert)."

# ---------------------------------------------------------------- 1 Ellen Tracy English Garden Pink Peony
frag(bc="0849017015504", vendor=ET, title="Ellen Tracy English Garden Pink Peony Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1,
     pyr=[("Top", "Red Apple"), ("Heart", "Pink Peony, Jasmine"), ("Base", "Musk")],
     family="Floral · Fruity", best_for="Daytime, everyday wear and garden parties – spring and summer especially",
     hook="A soft, romantic floral inspired by an English garden in bloom – crisp red apple opening onto pink peony and jasmine.",
     opening="Ellen Tracy English Garden Pink Peony Eau de Parfum 100ml is a gently feminine floral fragrance for women from the English Garden collection. "
             "It opens with a fresh, fruity crispness of red apple that gives the flowers a lively start. "
             "As it settles, the heart blooms into pink peony – the flower the scent is named after – woven with soft jasmine for a rosy, petal-like warmth. "
             "It dries down to a clean, comforting musk that keeps the bouquet close to the skin. "
             "As an eau de parfum, it is made to last comfortably through the day.",
     love=[("Peony at its heart", "a fragrance built around the fresh, rosy charm of pink peony rather than a heavy floral."),
           ("Uplifting, not overpowering", "light and pretty enough for the office, errands and weekends."),
           ("A large 100ml bottle", "plenty to wear as a daily signature without rationing it."),
           ("Easy to give", "a sweet, approachable choice for birthdays and Mother's Day.")],
     faqs=[("Is Pink Peony a sweet fragrance?", "It is softly fruity rather than sugary: the apple brings a fresh, juicy lift, while peony and jasmine keep it floral and the musk keeps it clean."),
           ("Is it suitable for everyday wear?", "Yes. It is a light, uplifting floral that sits comfortably at work and during the day."),
           ("Are there other scents in the English Garden range?", "Yes. Ellen Tracy English Garden also includes Sweet Pea and White Freesia, each centred on a different garden flower.")],
     note="NEEDS REVIEW: pyramids differ between sources. EAN 0849017015504 = The Perfume Spot (UPC 849017015504, 'Pink Peony by Ellen Tracy' EDP 3.4oz, women). "
          "EDP 100ml = TJ Hughes (SKU 6040086) + Perfume Spot. TJ Hughes notes: bergamot, red apple, rose petals / pink peony, jasmine, lily of the valley / musk, amber, sandalwood; "
          "Perfume Spot: red apple, magnolia / pink peony, rose blush, jasmine / ambroxan, white suede, soft musk – only agreed notes listed (red apple / pink peony, jasmine / musk). "
          "Floral (TJH) / floral fruity (Perfume Spot); everyday wear = TJH. English Garden range incl. Sweet Pea + White Freesia = TJH/Superdrug/Flannels + existing store listing. Women = supplier + sources." + SG,
     seo_t="Ellen Tracy English Garden Pink Peony Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy English Garden Pink Peony 100ml Eau de Parfum for women. A soft floral with red apple, peony and jasmine. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Jasmine"], pname="English Garden Pink Peony Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 2 Ellen Tracy English Garden Sweet Pea
frag(bc="0849017015498", vendor=ET, title="Ellen Tracy English Garden Sweet Pea Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1,
     pyr=[("Top", "Pear"), ("Heart", "Sweet Pea"), ("Base", "Musk, Vanilla")],
     family="Floral · Fruity", best_for="Everyday daytime wear – spring and summer especially",
     hook="A cheerful, airy floral built around the sweet pea – juicy pear first, then delicate petals over soft vanilla musk.",
     opening="Ellen Tracy English Garden Sweet Pea Eau de Parfum 100ml is a delicate, delightfully feminine fragrance for women, inspired by sweet pea blossoms in a sunlit garden. "
             "It opens bright and playful with juicy pear, giving the scent a fresh, fruity sparkle. "
             "The heart is the star of the show: sweet pea, with its light, dewy, slightly powdery floral character, which is exactly what the name promises. "
             "It settles on a gentle base of musk and vanilla, adding a soft, lingering warmth without weighing the flowers down. "
             "As an eau de parfum, it gives a little more presence than a body mist while staying easy to wear.",
     love=[("A true sweet pea scent", "the flower takes centre stage, fresh and petal-soft rather than heavy or perfumey."),
           ("Fresh to warm", "a fruity pear lift at the start, a cosy vanilla-musk finish later on."),
           ("Daytime favourite", "light and sunny enough for the office, lunches and weekends."),
           ("Gift-friendly", "a pretty, easy-to-love choice for someone who prefers soft florals.")],
     faqs=[("What does sweet pea smell like in this perfume?", "Light, fresh and softly sweet – a dewy floral note, framed here by juicy pear on top and a gentle vanilla-musk dry-down."),
           ("Is it a strong fragrance?", "No. It is a soft, airy floral; the eau de parfum concentration simply helps it stay with you a little longer."),
           ("Who would enjoy it?", "Anyone who loves fresh, sweet and gently floral perfumes, especially for daytime and warmer months.")],
     note="EAN 0849017015498 = The Perfume Spot (UPC 849017015498, 'Sweet Pea by Ellen Tracy' EDP 3.4oz, women, floral fruity). EDP 100ml = TJ Hughes (SKU 6040093) + Flannels (387085) + Superdrug marketplace (mp-00452664). "
          "Notes: TJH + Flannels (identical: bergamot, pear, raspberry / sweet pea, freesia, peony / musk, vanilla, amber) vs Perfume Spot (juicy pear, orchard fruits / sweet pea, jasmine / white musk, vanilla) – only agreed notes listed. "
          "'Delicate, delightfully feminine', everyday wear = TJH + Flannels; sunlit English garden = Superdrug. Women = supplier + sources." + SG,
     seo_t="Ellen Tracy English Garden Sweet Pea Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy English Garden Sweet Pea 100ml Eau de Parfum for women. A fresh, airy floral with pear, sweet pea and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity"], fr=["Floral", "Fruity", "Vanilla"], pname="English Garden Sweet Pea Eau de Parfum")

# ---------------------------------------------------------------- 3 Ellen Tracy Quilted Magnolia
frag(bc="0849017014613", vendor=ET, title="Ellen Tracy Quilted Magnolia Eau de Parfum 100ml", gender="Women", size="100", price="21.99", qty=1,
     pyr=[("Top", "Bergamot"), ("Heart", "Jasmine"), ("Base", "Musk, Amber")],
     family="Floral", best_for="Daytime and the office – spring and summer especially",
     hook="An elegant, luminous magnolia floral – bright bergamot, creamy blossoms and jasmine, resting on warm amber and musk.",
     opening="Ellen Tracy Quilted Magnolia Eau de Parfum 100ml is a soft, graceful floral fragrance for women that celebrates the beauty of magnolia blossoms. "
             "It opens with a fresh, sunny lift of bergamot. "
             "Magnolia is the theme throughout, its creamy, lightly lemony petals joined in the heart by jasmine for a smooth, feminine bouquet. "
             "It dries down to amber and musk, giving the flowers a warm, subtly sensual trail. "
             "As an eau de parfum, it lasts well for a fragrance that feels this light.",
     love=[("Magnolia, done softly", "creamy blossom notes that feel polished and fresh rather than heady."),
           ("Easy elegance", "a refined floral that suits workdays and smart daytime plans."),
           ("Warm finish", "amber and musk give the dry-down a comforting glow."),
           ("Part of the Quilted range", "a pretty companion to Ellen Tracy Quilted Vanilla and Quilted Gardenia.")],
     faqs=[("What does Quilted Magnolia smell like?", "Fresh and floral: a citrusy bergamot opening, creamy magnolia and jasmine at its heart, and a soft amber-musk finish."),
           ("Is it a heavy floral?", "No. It is light and gracefully floral, which makes it well suited to daytime wear."),
           ("Is it the same as Ellen Tracy Magnolia?", "This bottle's barcode is sold online as 'Magnolia by Ellen Tracy'; the Quilted name refers to the range it belongs to. Please contact us if you need to check the exact packaging.")],
     note="NEEDS REVIEW: pyramids differ and US listing name differs. EAN 0849017014613 = The Perfume Spot (UPC 849017014613, listed as 'Magnolia by Ellen Tracy' EDP 3.4oz, women, floral fruity – no 'Quilted' in the name). "
          "'Quilted Magnolia' EDP 100ml = TJ Hughes (SKU 6040130) only. TJH notes: lemon, bergamot, green accord / magnolia, jasmine, freesia / musk, amber, cedarwood; Perfume Spot: magnolia, bergamot, pear / jasmine, peony, rose / sandalwood, musk, amber – "
          "only agreed notes by tier listed (magnolia in both but in different tiers, so it is described in the text, not the pyramid). Daytime + 'gracefully floral' = TJH. Quilted Vanilla + Quilted Gardenia = existing store listing + TJH. Please check pack name. Women = supplier + sources." + SG,
     seo_t="Ellen Tracy Quilted Magnolia Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Ellen Tracy Quilted Magnolia 100ml Eau de Parfum for women. An elegant floral with bergamot, magnolia, jasmine and amber. Free UK delivery over £40.",
     of=["Floral"], fr=["Floral", "Jasmine", "Citrus"], pname="Quilted Magnolia Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 4 Flavia Blackart Rouge Intense
frag(bc="6294015151701", vendor=FL, title="Flavia Blackart Rouge Intense Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=5,
     pyr=[("Top", "Saffron, Jasmine, Fruity Notes"), ("Heart", "Amberwood, Ambergris"), ("Base", "Cedar, Fir Balsam, Sweet Notes")],
     family="Floral · Amber · Woody", best_for="Evenings, dates and special occasions – autumn and winter especially",
     hook="A rich, seductive amber floral – saffron and jasmine glowing over amberwood, cedar and a resinous fir balsam.",
     opening="Flavia Blackart Rouge Intense Eau de Parfum 100ml is a luxurious, sensual unisex fragrance launched in 2023. "
             "It opens with sweet jasmine and juicy fruity notes, warmed straight away by a glowing thread of saffron. "
             "The heart turns deep and radiant with amberwood and ambergris, giving a smooth, almost glowing warmth. "
             "It dries down to cedar, balsamic fir resin and a sweet, gourmand touch – and this is where 'Intense' delivers: the resins and amber woods give it a dense, lingering trail. "
             "As an eau de parfum, it is built for a confident, long-lasting presence.",
     love=[("Made for after dark", "warm, luxurious and seductive – ideal for parties, dates and dinners."),
           ("Amber with a twist", "saffron and jasmine give the amber-wood core a bright, red-tinged glow."),
           ("Shareable", "a unisex scent that wears beautifully on anyone."),
           ("Big statement, fair price", "a generous 100ml bottle of a bold, intense eau de parfum.")],
     faqs=[("What does Blackart Rouge Intense smell like?", "Warm, sweet and resinous: saffron, jasmine and fruit at first, then a radiant amber-wood heart and a balsamic cedar-fir finish."),
           ("Is it better for day or evening?", "Its depth and sweetness suit evenings and cooler months best, though a light spray works for a smart daytime look."),
           ("Is it suitable for men and women?", "Yes. It is a unisex eau de parfum, so it suits anyone who loves warm amber and saffron scents.")],
     note="Notes = Makeup.uk (662670) + Ferwer (PRFZ875757) + ScentVerdict (identical: saffron, jasmine, fruity notes / amberwood, grey ambergris / cedar, fir resin/balsam, sweet/gourmand accord). FragranceNet gives only bergamot + pink pepper top – not used. "
          "EDP 100ml unisex = Makeup.uk + Ferwer + ScentVerdict + FragranceNet. Floral-oriental/amber = Makeup.uk + Ferwer. 2023 = ScentVerdict. Evening/autumn = Ferwer; parties/dates = Makeup.uk. "
          "Title uses retail name 'Blackart Rouge Intense Eau de Parfum' (supplier: 'Blackart Rouge Eau de Parfum Intense'). EAN not found on any retailer page (Flavia/Sterling 6294015 prefix). Unisex = supplier + sources." + SG,
     seo_t="Flavia Blackart Rouge Intense Eau de Parfum 100ml – Unisex Amber",
     seo_d="Shop Flavia Blackart Rouge Intense 100ml Eau de Parfum, unisex. A sensual amber floral with saffron, jasmine and cedar. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Woody"], fr=["Floral", "Jasmine", "Woody", "Oriental"], pname="Blackart Rouge Intense Eau de Parfum")

# ---------------------------------------------------------------- 5 Flavia Cherry Lust
frag(bc="6294015151725", vendor=FL, title="Flavia Cherry Lust Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=1,
     pyr=[("Top", "Sour Cherry, Bitter Almond"), ("Heart", "Plum, Rose, Clove, Jasmine Sambac"), ("Base", "Tonka Bean, Vanilla, Sandalwood, Peru Balsam, Vetiver, Patchouli")],
     family="Fruity · Floral · Woody", best_for="Evenings out, dates and the festive season – autumn and winter especially",
     hook="A bold, edgy cherry fragrance – tart sour cherry and almond, a spiced plum-rose heart and a creamy tonka-vanilla base.",
     opening="Flavia Cherry Lust Eau de Parfum 100ml is a warm, sensual unisex fragrance launched in 2023. "
             "It opens with a mouth-watering burst of sour cherry, rounded by the marzipan-like richness of bitter almond – the cherry-almond pairing that gives Cherry Lust its tempting, almost edible character. "
             "In the heart, dark plum meets rose, jasmine sambac and a warm pinch of clove. "
             "It dries down to tonka bean, vanilla and sandalwood, deepened by Peru balsam, vetiver and patchouli for a smooth, woody-sweet finish. "
             "As an eau de parfum, it gives a rich, lasting trail.",
     love=[("Cherry with depth", "tart fruit and almond balanced by spice and woods, so it never feels like a sweet shop."),
           ("Seductive dry-down", "tonka, vanilla and balsam leave a warm, cosy trail."),
           ("For everyone", "a unisex scent that suits both bold and soft styles."),
           ("A festive pick", "rich and warming – perfect for winter evenings and Christmas parties.")],
     faqs=[("Is Cherry Lust very sweet?", "It is sweet but balanced: the sour cherry has a tart edge, clove adds spice, and vetiver and patchouli keep the base woody."),
           ("What gives it the almond note?", "Bitter almond sits in the opening alongside sour cherry, giving that classic cherry-almond, marzipan-like richness."),
           ("Can men wear Cherry Lust?", "Yes. It is designed as a unisex fragrance for both women and men.")],
     note="Notes = Ferwer (PRFZ875761) + ScentVerdict (identical pyramid; 'Turkish' origin word left out). EDP 100ml unisex = Ferwer + ScentVerdict. Fruity-floral with warm woody base = Ferwer. 2023 = ScentVerdict. "
          "Bold/warm/sensual/edgy mood = ScentVerdict. Season advice general. EAN not found on any retailer page (Flavia/Sterling 6294015 prefix). Unisex = supplier + sources." + SG,
     seo_t="Flavia Cherry Lust Eau de Parfum 100ml – Unisex Fruity Floral",
     seo_d="Shop Flavia Cherry Lust 100ml Eau de Parfum, unisex. A bold fruity scent with sour cherry, bitter almond, plum and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Woody"], fr=["Fruity", "Rose", "Vanilla", "Sandalwood"], pname="Cherry Lust Eau de Parfum")

# ---------------------------------------------------------------- 6 Flavia Initial
frag(bc="6294015157017", vendor=FL, title="Flavia Initial Eau de Parfum 100ml", gender="Unisex", size="100", price="23.49", qty=5,
     pyr=[("Top", "Lavender, Nutmeg, Saffron"), ("Heart", "Woody Notes"), ("Base", "Patchouli, Musk, Agarwood (Oud)")],
     family="Woody · Spicy · Oud", best_for="Evenings and smart occasions – autumn and winter especially",
     hook="A warm, confident spicy oud – lavender, nutmeg and saffron over woods, patchouli and smooth agarwood.",
     opening="Flavia Initial Eau de Parfum 100ml is a warm, spicy unisex fragrance with a sophisticated oud heart. "
             "It opens with aromatic lavender sharpened by nutmeg and saffron, a combination that feels both fresh and exotic. "
             "The heart settles into dry woody notes that link the spice to the base. "
             "It dries down to patchouli, musk and agarwood (oud), giving a deep, smoky-woody finish with a soft musky edge. "
             "As an eau de parfum, it is made to stay with you through the evening.",
     love=[("Oud made approachable", "lavender and musk soften the agarwood for an easy-to-wear oud."),
           ("Warm spice", "saffron and nutmeg give it a stylish, exotic glow."),
           ("Works for anyone", "a unisex scent that suits a crisp shirt as well as a little black dress."),
           ("Great value", "a full 100ml eau de parfum with a luxurious feel.")],
     faqs=[("Is Initial an oud fragrance?", "Yes. Agarwood (oud) sits in the base with patchouli and musk, softened by lavender and spice up top, so it is a gentle introduction to oud."),
           ("What does it smell like when first sprayed?", "Aromatic and spicy: lavender with nutmeg and saffron, before the woods and oud come through."),
           ("Is it suitable for daytime?", "It leans towards evenings and cooler weather, but one or two sprays work well for a polished daytime look.")],
     note="Notes = FragranceNet (454958) + ScentVerdict (identical: lavender, nutmeg, saffron / woody notes / patchouli, musk, agarwood-oud); Cosmetics Online AU + eCosmetics list the same notes (eCosmetics puts lavender in heart); Parfumo lists only lavender + peppermint. "
          "EAN 6294015157017 = eCosmetics product image file name (not labelled). EDP 100ml/3.4oz = FragranceNet + ScentVerdict + Cosmetics Online + eCosmetics. Warm spicy = FragranceNet; spicy oud, long-lasting woody = eCosmetics. "
          "Unisex = supplier + FragranceNet + Parfumo + ScentVerdict (eCosmetics files it under women)." + SG,
     seo_t="Flavia Initial Eau de Parfum 100ml – Unisex Spicy Oud",
     seo_d="Shop Flavia Initial 100ml Eau de Parfum, unisex. A warm, spicy woody oud with lavender, saffron, nutmeg and patchouli. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Aromatic"], fr=["Woody", "Spicy", "Lavender"], pname="Initial Eau de Parfum")

# ---------------------------------------------------------------- 7 Flavia Koral
frag(bc="6294015151749", vendor=FL, title="Flavia Koral Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=5,
     pyr=[("Top", "Blackcurrant, Passion Fruit, Peach, Pear, Raspberry"), ("Heart", "Lily of the Valley, White Flowers"), ("Base", "Musk, Patchouli, Sandalwood, Vanilla")],
     family="Fruity · Chypre", best_for="Summer days, holidays and casual everyday wear",
     hook="A juicy, sun-soaked fruit cocktail – blackcurrant, passion fruit and peach over white flowers and a soft patchouli-vanilla base.",
     opening="Flavia Koral Eau de Parfum 100ml is a light, fresh and fruity unisex fragrance with a chypre-style base, made for hot weather and easy everyday wear. "
             "It bursts open with a vivid mix of blackcurrant, passion fruit, peach, pear and raspberry. "
             "The heart brightens with lily of the valley and white flowers, adding a clean, airy floral touch. "
             "It dries down to musk, patchouli, sandalwood and vanilla, giving the fruit a smooth, earthy-sweet anchor. "
             "As an eau de parfum, it keeps that summery mood going for hours.",
     love=[("Instant holiday mood", "a bright, tropical fruit opening that feels like summer in a bottle."),
           ("Fresh but grounded", "the patchouli and sandalwood base stops the fruit from feeling flimsy."),
           ("Effortless everyday scent", "light enough for daytime, work and weekends away."),
           ("Easy to share", "a crowd-pleasing fruity scent that suits anyone.")],
     faqs=[("What does Koral smell like?", "Juicy and sunny: a mix of berries, passion fruit, peach and pear, softened by white flowers and finished with musk, patchouli and vanilla."),
           ("Is Koral good for hot weather?", "Yes. Its light, fresh-fruity character is designed with warm days and summer in mind."),
           ("Is it a men's or women's fragrance?", "We list it as unisex. Some retailers market it to men, but its bright fruity-floral style suits anyone who enjoys fresh, juicy scents.")],
     note="Notes = Makeup.uk (662703) + Notino UK (ARF03703) (identical pyramid). EDP 100ml = Makeup.uk + Notino. Chypre fruity = Makeup.uk; light, fresh, fruity, hot weather = Notino. "
          "GENDER: supplier says Unisex (kept); Makeup.uk and Notino both market it 'for men' – please check if needed. EAN not found on any retailer page (Flavia/Sterling 6294015 prefix). Notino shows out of stock." + SG,
     seo_t="Flavia Koral Eau de Parfum 100ml – Unisex Fruity Chypre",
     seo_d="Shop Flavia Koral 100ml Eau de Parfum, unisex. A juicy fruity chypre with blackcurrant, passion fruit, peach and patchouli. Free UK delivery over £40.",
     of=["Fruity", "Floral"], fr=["Fruity", "Fresh", "Sandalwood"], pname="Koral Eau de Parfum")

# ---------------------------------------------------------------- 8 Flavia Leather Noir
frag(bc="6294015129083", vendor=FL, title="Flavia Leather Noir Eau de Parfum 100ml", gender="Unisex", size="100", price="28.49", qty=5,
     pyr=[("Top", "Cardamom"), ("Heart", "Leather, Jasmine Sambac"), ("Base", "Ambergris, Oakmoss, Patchouli")],
     family="Leather · Oriental · Woody", best_for="Evenings, nights out and cooler months",
     hook="A deep, mysterious leather – spicy cardamom, supple leather and jasmine over amber, moss and patchouli.",
     opening="Flavia Leather Noir Eau de Parfum 100ml is a deep, sensual unisex fragrance from Flavia's Dominant Collections, launched in 2024. "
             "It opens with the warm, aromatic spice of cardamom. "
             "The heart is where the name comes alive: a smooth, dark leather accord softened by jasmine sambac, so it feels refined rather than harsh. "
             "It dries down to ambergris, oakmoss and patchouli, giving an earthy, mossy depth with a warm amber glow. "
             "As an eau de parfum, it leaves a rich, lingering trail.",
     love=[("Leather with polish", "jasmine and amber smooth the leather into something elegant and wearable."),
           ("Moody and mysterious", "a bold, sensual scent for evenings and nights out."),
           ("Unisex appeal", "dark and sophisticated without being aimed at just one person."),
           ("A strong gift choice", "a 100ml eau de parfum for anyone who loves deep, grown-up fragrances.")],
     faqs=[("Does Leather Noir smell like real leather?", "It has a smooth leather accord at its heart, warmed by cardamom and softened with jasmine, so it reads as polished leather rather than raw hide."),
           ("Is it too heavy for daytime?", "It is a deep, rich scent best suited to evenings and cooler weather; for daytime, a single spray is plenty."),
           ("What collection is Leather Noir from?", "It belongs to Flavia's Dominant Collections line.")],
     note="Notes = Makeup.uk (662726, spec list: cardamom / leather, sambac jasmine / ambergris, moss, patchouli) + ScentVerdict (cardamom / jasmine, leather / amber, oakmoss, patchouli); Ferwer (PRFZ875764) confirms jasmine, amber, patchouli. "
          "Makeup.uk marketing copy also mentions hyacinth, pineapple, iris, vanilla, vetiver – not used. EDP 100ml = Makeup.uk + Ferwer + ScentVerdict. Eastern/oriental-woody = Makeup.uk; deep, sensual = Makeup.uk; bold/mysterious = ScentVerdict. "
          "Dominant Collections = Ferwer + Parfumo. 2024 = ScentVerdict. Bottle not described (1 source only). GENDER: supplier Unisex kept = Ferwer + ScentVerdict; Makeup.uk says for men. EAN not found on retailer pages." + SG,
     seo_t="Flavia Leather Noir Eau de Parfum 100ml – Unisex Leather",
     seo_d="Shop Flavia Leather Noir 100ml Eau de Parfum, unisex. A deep, sensual leather scent with cardamom, jasmine, oakmoss and amber. Free UK delivery over £40.",
     of=["Leather", "Oriental", "Woody"], fr=["Spicy", "Woody", "Jasmine"], pname="Leather Noir Eau de Parfum")

# ---------------------------------------------------------------- 9 Flavia Peach Honey
frag(bc="6294015151763", vendor=FL, title="Flavia Peach Honey Eau de Parfum 100ml", gender="Unisex", size="100", price="26.99", qty=5,
     pyr=[("Top", "Peach, Orange, Cardamom"), ("Heart", "Davana, Jasmine"),
          ("Base", "Vanilla, Sandalwood, Tonka Bean, Benzoin, Cashmeran, Patchouli, Labdanum, Vetiver, Styrax")],
     family="Oriental · Gourmand · Fruity", best_for="Cosy evenings, date nights and cooler months",
     hook="A sweet, warm gourmand built around juicy peach – spiced with cardamom and melting into vanilla, tonka and balsams.",
     opening="Flavia Peach Honey Eau de Parfum 100ml is a sweet, warm unisex gourmand-oriental fragrance launched in 2023, with juicy peach as its central theme. "
             "It opens with ripe peach and orange, given a gentle spicy lift by cardamom. "
             "The heart adds the fruity, boozy warmth of davana with a soft floral touch of jasmine, building the honeyed richness the name suggests. "
             "It dries down to a deep, balsamic base of vanilla, tonka bean, benzoin, labdanum and styrax, with sandalwood, cashmeran, patchouli and vetiver adding smooth woody depth. "
             "As an eau de parfum, it wears warm and long.",
     love=[("Juicy and cosy", "ripe peach up front and a warm, honeyed amber-vanilla finish."),
           ("A grown-up gourmand", "spice, woods and resins keep the sweetness rich rather than sugary."),
           ("Unisex warmth", "a comforting scent that suits anyone who loves sweet, ambery fragrances."),
           ("Generous bottle", "a full 100ml eau de parfum for everyday indulgence.")],
     faqs=[("Does Peach Honey contain honey notes?", "Honey isn't listed as a separate note; the honeyed feel comes from ripe peach, fruity davana and the warm vanilla, tonka and benzoin base."),
           ("Is it very sweet?", "It is sweet and warm, but cardamom, vetiver and patchouli add balance so it doesn't feel cloying."),
           ("When is it best to wear?", "It shines in cooler weather and in the evening, though its fruity opening also makes it a cosy everyday scent.")],
     note="Notes = Makeup.uk (591719) + Ferwer (PRFZ875767) (agreed notes; Makeup.uk also lists heliotrope, cognac, rum – not in Ferwer, left out; 'red orange' simplified to orange, 'Indonesian' left out). "
          "Parfumo 'Peach Honey' page is a different 2006 product (Florence Fouillet) – ignored. EDP 100ml unisex = Makeup.uk + Ferwer. Gourmand-oriental = Makeup.uk; amber vanilla = Ferwer. 2023 = Makeup.uk + Ferwer. "
          "No honey note listed – FAQ says so. EAN not found on retailer pages (Flavia/Sterling 6294015 prefix). Unisex = supplier + sources." + SG,
     seo_t="Flavia Peach Honey Eau de Parfum 100ml – Unisex Gourmand",
     seo_d="Shop Flavia Peach Honey 100ml Eau de Parfum, unisex. A warm, sweet gourmand with juicy peach, cardamom, vanilla and tonka. Free UK delivery over £40.",
     of=["Gourmand", "Oriental", "Fruity"], fr=["Fruity", "Vanilla", "Sandalwood"], pname="Peach Honey Eau de Parfum")

# ---------------------------------------------------------------- 10 Flavia Rose & Oud
frag(bc="6294015151770", vendor=FL, title="Flavia Rose & Oud Eau de Parfum 90ml", gender="Women", size="90", price="25.99", qty=1,
     pyr=[("Top", "Raspberry, Quince"), ("Heart", "Rose, Incense, Floral Notes"), ("Base", "Amber, Sandalwood, Woody Notes")],
     family="Floral · Woody · Amber", best_for="Evenings, celebrations and cooler months",
     hook="A rich, smoky rose – tart raspberry and quince, a rose-incense heart and a warm amber-sandalwood base.",
     opening="Flavia Rose & Oud Eau de Parfum 90ml is a warm, luxurious women's fragrance launched in 2023. "
             "It opens fruity and slightly tart with raspberry and quince. "
             "Rose takes centre stage in the heart, wrapped in smoky incense and soft florals. "
             "The name's 'oud' side comes through in the dry-down, where amber, sandalwood and dark woody notes give the rose a rich, smoky, oriental depth. "
             "As an eau de parfum, it leaves a lasting, elegant trail.",
     love=[("Rose with a dark side", "smoky incense and warm woods turn a classic rose into something rich and mysterious."),
           ("Fruity first impression", "raspberry and quince add a juicy, tart sparkle to the opening."),
           ("Evening elegance", "a luxurious scent for dinners, weddings and festive nights."),
           ("A thoughtful gift", "a 90ml eau de parfum for anyone who loves rose-and-wood fragrances.")],
     faqs=[("What does Flavia Rose & Oud smell like?", "Fruity and slightly tart at first, then a rose heart with smoky incense, settling into a warm, woody amber-sandalwood finish."),
           ("Is it very smoky?", "It has a gentle smoky warmth from incense and woods, balanced by the rose and fruit, so it feels rich rather than heavy."),
           ("Can men wear it too?", "We list it for women, but rose-and-wood scents are often shared, and some retailers describe it as unisex.")],
     note="NEEDS REVIEW: two different pyramids online. Used: Notino UK (ARF03681; EAN 6294015151770 in image file name) + ScentVerdict + FragranceNet (454955): raspberry, quince / rose, incense, florals / amber, (animalic,) sandalwood, woody notes – animalic left out. "
          "Makeup.uk (662737) + Boohooman (YDD20431) instead list labdanum / patchouli, rose, saffron / cedar, oud, sandalwood. Oud itself is not in the used pyramid – text says the 'oud side' is the woody, smoky dry-down; please check. "
          "90ml = Ferwer + Boohooman + ScentVerdict + FragranceNet (3oz); Makeup.uk + Notino say 100ml. 2023 = Ferwer + ScentVerdict + FragranceNet. Smoky/warm/luxurious = FragranceNet. "
          "GENDER: supplier Women kept (= Ferwer title, Makeup.uk, Boohooman); Notino + ScentVerdict say unisex." + SG,
     seo_t="Flavia Rose & Oud Eau de Parfum 90ml – Women's Floral Woody",
     seo_d="Shop Flavia Rose & Oud 90ml Eau de Parfum for women. A rich, smoky floral with raspberry, rose, incense, amber and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Oriental"], fr=["Rose", "Woody", "Sandalwood"], pname="Rose & Oud Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
