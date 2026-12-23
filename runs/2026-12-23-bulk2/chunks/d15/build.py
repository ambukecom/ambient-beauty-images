import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
H = "Hayari"
SG = " Safety check: no EU Safety Gate / UK OPSS alert found for Hayari (searched 23/12/2026)."

def frag(**k):
    k["note"] = k["note"] + SG + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Amour Elegant
frag(bc="3700675120016", vendor=H, title="Hayari Amour Elegant Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=5,
     pyr=[("Top", "Bergamot"), ("Heart", "Rose, Jasmine, Clove"), ("Base", "Leather, Patchouli")],
     family="Floral · Spicy · Chypre", best_for="Romantic evenings, dinners and special occasions – autumn and spring",
     hook="A romantic floral chypre – sparkling bergamot opening onto rose and jasmine, warmed by clove and a leather-patchouli base.",
     opening="Hayari Amour Elegant Eau de Parfum 100ml is a unisex floral-spicy fragrance from the Parisian couture house Hayari, inspired by the love locks of the Pont Neuf in Paris. "
             "It opens with a bright citrus flash of bergamot before a heart of rose and jasmine unfolds, given a warm, faintly peppery edge by clove. "
             "As it settles, the composition turns deeper and more sophisticated, drying down on supple leather and earthy patchouli in the classic chypre manner. "
             "The 'Elegant' of the name comes through in that polished balance: romantic florals held in check by a refined, grown-up base.",
     love=[("Romance with structure", "a lush rose-jasmine heart that never turns sugary, thanks to its spicy clove and leathery chypre backbone."),
           ("Made to share", "a unisex composition that works on anyone who likes classic, characterful florals."),
           ("Parisian story", "created around the love-lock tradition of the Pont Neuf, which makes it a meaningful romantic gift."),
           ("Generous 100ml", "an eau de parfum bottle sized for regular wear rather than special occasions only.")],
     faqs=[("Is Amour Elegant a sweet fragrance?", "Not really. The rose and jasmine are soft and romantic, but clove, leather and patchouli give it a dry, sophisticated chypre finish rather than a sugary one."),
           ("Can men wear Amour Elegant?", "Yes. It is sold as unisex, and the leather-patchouli base gives it plenty of depth for men who enjoy floral chypres; some retailers market it mainly to women."),
           ("What is a chypre fragrance?", "A chypre pairs a fresh citrus opening with a mossy, woody or leathery base. Here bergamot lifts the opening and leather with patchouli forms the base, framing the floral heart.")],
     note="Notes: brand site hayariparis.com (bergamot / roses, jasmine, clove / patchouli, leather, chypre accord, rose absolute, Pont Neuf love locks) + The Scent City (bergamot, pink pepper, chamomile / Grasse rose, jasmine, cloves / leather, patchouli, oakmoss) – only notes both agree on used. "
          "Ecosmetics also lists rose, jasmine, leather, patchouli, floral chypre. Fragrancex gives a different pyramid (pear, freesia / rose, peony / sandalwood, musk) and Parfumo a vague one – not used. "
          "EDP 100ml = Fragrancex + Ecosmetics. Gender: kept supplier Unisex; brand lists it under both men and women, Fragrancex/Ecosmetics market it to women.",
     seo_t="Hayari Amour Elegant Eau de Parfum 100ml – Unisex Floral Chypre",
     seo_d="Shop Hayari Amour Elegant 100ml Eau de Parfum, unisex. A romantic floral chypre with bergamot, rose, jasmine, clove and leather. Free UK delivery over £40.",
     of=["Floral", "Spicy", "Leather"], fr=["Floral", "Rose", "Jasmine", "Spicy"], pname="Amour Elegant")

# ---------------------------------------------------------------- 2 Fehom
frag(bc="3700675120023", vendor=H, title="Hayari Fehom Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=5,
     pyr=[("Top", "Bergamot, Cardamom, Juniper Berries"), ("Heart", "Rose, Freesia, Sandalwood"), ("Base", "Benzoin, Amber, Vanilla")],
     family="Oriental · Gourmand · Powdery Floral", best_for="Evenings, cosy dates and cooler days – autumn and winter",
     hook="A soft, sensual oriental – spiced cardamom and juniper melting into powdery rose, then a warm amber, benzoin and vanilla glow.",
     opening="Hayari Fehom Eau de Parfum 100ml is a unisex gourmand-oriental from Hayari Paris designed to be shared by women and men. "
             "It opens with a fresh, aromatic lift of bergamot, cardamom and juniper berries. "
             "The heart is built around rose absolute, softened by airy freesia and a light touch of creamy sandalwood for a powdery, comforting floral feel. "
             "In the drydown, benzoin, amber and vanilla take over, leaving a warm, sweet and enveloping trail that sits close and inviting on the skin.",
     love=[("Cosy and sensual", "powdery rose and vanilla-amber warmth make it feel like a soft cashmere layer."),
           ("Truly shared", "a composition Hayari designed to be worn by women and men alike."),
           ("Spice without heat", "cardamom and juniper add freshness and interest, so the sweetness never becomes cloying."),
           ("Thoughtful gift", "a distinctive Parisian couture fragrance for someone who loves warm, comforting scents.")],
     faqs=[("Is Fehom unisex?", "Yes. Hayari presents it as a unisex scent, and its blend of aromatic spice, powdery rose and warm amber-vanilla sits comfortably on women and men alike."),
           ("Is Fehom a gourmand fragrance?", "It leans gourmand in the drydown, where vanilla, benzoin and amber give a sweet, warm finish, but the rose-freesia heart keeps it floral and powdery rather than edible."),
           ("Is Fehom better for day or evening?", "Its warm amber-vanilla character suits evenings and cooler weather best, although the fresh bergamot and cardamom opening keeps it wearable in the daytime too.")],
     note="Notes: The Scent City and Fragplace give the same full pyramid (bergamot, cardamom, juniper berries / rose, freesia, sandalwood / benzoin, amber, vanilla); brand site hayariparis.com confirms rose absolute heart with freesia and sandalwood, cardamom, benzoin, gourmand/powdery/oriental, unisex. "
          "Fragrancex gives a different pyramid (citrus, pink pepper / jasmine, rose / cedar, amber) – not used. EDP 100ml = Fragrancex + Tata CLiQ Luxury listing title. "
          "Gender Unisex = supplier + brand + Scent City.",
     seo_t="Hayari Fehom Eau de Parfum 100ml – Unisex Oriental Gourmand",
     seo_d="Shop Hayari Fehom 100ml Eau de Parfum, unisex. A sensual oriental gourmand with cardamom, rose, freesia, amber and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Gourmand", "Powdery"], fr=["Rose", "Vanilla", "Oriental"], pname="Fehom")

# ---------------------------------------------------------------- 3 Goldy
frag(bc="3700675100056", vendor=H, title="Hayari Goldy Eau de Parfum 100ml", gender="Women", size="100", price="48.99", qty=5,
     pyr=[("Heart", "White Jasmine, Orange Blossom"), ("Base", "Sandalwood, Cedar, Musk")],
     family="Floral · Woody · Powdery", best_for="Glamorous evenings, parties and celebrations – all year round",
     hook="A glamorous white-floral – luminous jasmine and orange blossom over a smooth, powdery bed of sandalwood, cedar and musk.",
     opening="Hayari Goldy Eau de Parfum 100ml is a women's floral-woody fragrance from the Source Joyeuse collection by Hayari Paris, conceived by Nabil Hayari as the scent for the most beautiful evening gowns. "
             "Its heart pairs spellbinding white jasmine with fresh, playful orange blossom, giving it a radiant, sensual floral glow. "
             "It settles onto creamy sandalwood, dry cedar and soft musk, which turn the finish powdery and elegant. "
             "The 'Goldy' name is reflected in its gilded, vintage-couture glamour – a scent that feels dressed up from the first spray.",
     love=[("Evening glamour", "made to accompany a beautiful gown, with a radiant white-floral character that feels special."),
           ("Soft powdery finish", "sandalwood, cedar and musk give a smooth, refined trail rather than a heavy one."),
           ("Vintage couture spirit", "inspired by the glamour of classic Parisian fashion houses."),
           ("A gift that dazzles", "a confident choice for a woman who loves elegant, feminine florals.")],
     faqs=[("What kind of floral is Goldy?", "A white floral: jasmine and orange blossom form the heart, so it is bright and sensual rather than rosy or green."),
           ("Is Goldy heavy?", "No. The woods and musk in the base are soft and powdery, giving warmth and polish without weighing the florals down."),
           ("Is there a stronger version of Goldy?", "Hayari also makes Goldy as Le Parfum in 50ml at a higher concentration; this listing is the 100ml Eau de Parfum.")],
     note="Notes: brand site hayariparis.com (white jasmine, orange blossom / sandalwood, musk, cedar; floral woody-powdery; Source Joyeuse; evening gowns; EDP 15% 100ml and Le Parfum 18% 50ml) + The Scent City (same notes, sandalwood/musk/cedar as base) + NST Perfume (jasmine, orange blossom, sandalwood, musk, cedar, plus mugwort and rosemary). "
          "No top notes agreed by 2 sources – only heart and base shown. Fragrancex gives a different pyramid (bergamot / rose, patchouli / musk, vanilla) – not used. Gender Women = supplier + brand + Fragrancex.",
     seo_t="Hayari Goldy Eau de Parfum 100ml – Women's Floral Woody",
     seo_d="Shop Hayari Goldy 100ml Eau de Parfum for women. A glamorous floral woody scent with jasmine, orange blossom and sandalwood. Free UK delivery over £40.",
     of=["Floral", "Woody", "Powdery"], fr=["Floral", "Jasmine", "Sandalwood"], pname="Goldy")

# ---------------------------------------------------------------- 4 Le Paradis de l'Homme
frag(bc="3700675104146", vendor=H, title="Hayari Le Paradis de l'Homme Eau de Parfum 100ml", gender="Men", size="100", price="48.99", qty=4,
     pyr=[("Heart", "Cedar, Vetiver"), ("Base", "Leather, Sandalwood, Musk, Oakmoss, Patchouli")],
     family="Woody · Leather · Chypre", best_for="Evenings, dinners and smart occasions – autumn and winter",
     hook="A warm, masculine woody chypre – cedar and vetiver over tender leather, sandalwood, musk and mossy patchouli.",
     opening="Hayari Le Paradis de l'Homme Eau de Parfum 100ml is a men's chypre fragrance created by Nabil Hayari with perfumer Dorothée Piot as a companion to the house's Only For Him. "
             "Its heart of cedar and vetiver evokes a lush, green garden – the 'paradise' of the name – with a dry, earthy freshness. "
             "From there it deepens into leather and musk softened by sandalwood for a warm, tender feel, while oakmoss and patchouli add the chic, slightly bitter elegance of a classic chypre. "
             "As an eau de parfum, it wears with a refined, lasting presence.",
     love=[("Classic chypre, modern man", "oakmoss and patchouli give it timeless sophistication without feeling old-fashioned."),
           ("Leather made gentle", "sandalwood and musk smooth the leather into something warm and tender rather than harsh."),
           ("Pairs with Only For Him", "designed as a counterpart to Hayari's first men's fragrance, for a wardrobe of two moods."),
           ("A refined gift", "a characterful choice for men who prefer woods and leather to fresh, sporty scents.")],
     faqs=[("What does Le Paradis de l'Homme smell like?", "Woody and earthy at heart from cedar and vetiver, then warm and mossy, with soft leather, sandalwood and musk carrying the drydown."),
           ("How is it different from Hayari Only For Him?", "Only For Him is a smoky, woody-spicy scent built on guaiac wood and black pepper, while Le Paradis de l'Homme is a leathery, mossy chypre with a greener cedar-vetiver heart."),
           ("Is it suitable for the office?", "It is best for evenings and smart occasions; applied lightly, its polished woody character can also work for the office in cooler months.")],
     note="Notes: brand site hayariparis.com (leather, musk, sandalwood, cedar, vetiver, oak moss, patchouli; chypre; perfumer Dorothé(e) Piot; companion to Only For Him; EDP 15% 100ml; men) + The Scent City (top Brazilian redwood / vetiver, papyrus, Atlas cedar / leather, moss, sandalwood, musk; description adds oak moss and patchouli; Nabil Hayari + Dorothé Piot). "
          "No top notes agreed – only heart and base shown (tiers per Scent City). Parfumo and Fragrancex give conflicting pyramids – not used. EDP = brand + Fragrancex. Title uses lower-case \"de l'Homme\" (supplier: De L'homme). Gender Men = supplier + brand + Fragrancex.",
     seo_t="Hayari Le Paradis de l'Homme Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Hayari Le Paradis de l'Homme 100ml Eau de Parfum for men. A woody leather chypre with cedar, vetiver and oakmoss. Free UK delivery over £40.",
     of=["Woody", "Leather", "Musky"], fr=["Woody", "Sandalwood"], pname="Le Paradis de l'Homme")

# ---------------------------------------------------------------- 5 New Oud
frag(bc="3700675130008", vendor=H, title="Hayari New Oud Eau de Parfum 100ml", gender="Unisex", size="100", price="48.99", qty=4,
     pyr=[("Top", "Bitter Orange, Petitgrain, Orange Blossom"), ("Heart", "Oud, Tuberose, Saffron"), ("Base", "Patchouli, Vetiver, Papyrus, Juniper")],
     family="Woody · Floral · Oriental", best_for="Evenings and statement occasions – autumn and winter",
     hook="An unexpected oud – creamy orange blossom and green tuberose wrapped around smoky agarwood and saffron.",
     opening="Hayari New Oud Eau de Parfum 100ml is a unisex floral-woody oriental created with perfumer Cécile Zarokian, and the 'New' in its name is the pairing of tuberose with oud. "
             "It opens with sparkling bitter orange, petitgrain and creamy orange blossom. "
             "The heart is where the oud arrives: leathery, slightly animalic agarwood and spicy saffron set against the green, vegetal facets of tuberose, so the wood feels lifted rather than heavy. "
             "It dries down on patchouli, vetiver, papyrus and juniper for a resinous, earthy finish with real depth.",
     love=[("Oud reimagined", "the tuberose-oud contrast gives a familiar note a fresh, floral twist."),
           ("Bright to deep", "a citrus-blossom opening that unfolds into a smoky, resinous trail."),
           ("For everyone", "balanced enough to suit both men and women who like bold, characterful scents."),
           ("Statement gift", "an original choice for someone who already loves oud and wants something different.")],
     faqs=[("Is New Oud a heavy oud fragrance?", "It is rich but not dense: orange blossom and tuberose brighten the agarwood and saffron, giving a floral-woody balance rather than a smoky wall of oud."),
           ("Who created New Oud?", "Hayari Paris developed it with perfumer Cécile Zarokian."),
           ("What season suits New Oud best?", "Its saffron, oud and resinous woods shine in autumn and winter, and it makes a strong choice for evenings at any time of year.")],
     note="Notes: Parfumo and The Scent City give the same full pyramid (bitter orange, petitgrain, orange blossom / oud, tuberose, saffron / patchouli, juniper, vetiver, papyrus); brand site hayariparis.com confirms orange blossom, tuberose, oud, saffron, green resin, floral-woody oriental, tuberose+oud as a first, EDP 20% 100ml, listed for men and women. "
          "Perfumer Cécile Zarokian = brand + Parfumo. Gender kept supplier Unisex (Parfumo unisex; some US retailers list it for men).",
     seo_t="Hayari New Oud Eau de Parfum 100ml – Unisex Woody Floral Oud",
     seo_d="Shop Hayari New Oud 100ml Eau de Parfum, unisex. A floral woody oriental of oud, saffron, tuberose and orange blossom. Free UK delivery over £40.",
     of=["Woody", "Floral", "Oriental"], fr=["Woody", "Floral", "Oriental"], pname="New Oud")

# ---------------------------------------------------------------- 6 Only For Her
frag(bc="3700675100001", vendor=H, title="Hayari Only For Her Eau de Parfum 100ml", gender="Women", size="100", price="48.99", qty=5,
     pyr=[("Top", "Grapefruit, Freesia"), ("Heart", "Peony, Magnolia"), ("Base", "Sandalwood, Patchouli, Vanilla")],
     family="Floral · Oriental · Woody", best_for="Date nights, dinners and special occasions – all year round",
     hook="A sparkling, seductive floriental – juicy grapefruit and freesia opening onto peony and magnolia, with creamy vanilla and sandalwood.",
     opening="Hayari Only For Her Eau de Parfum 100ml is a women's oriental-floral and the very first fragrance from Hayari Paris, created by Nabil Hayari with perfumer Sidonie Lancesseur. "
             "It opens sweet and sparkling, with sun-ripened grapefruit and airy freesia. "
             "A feminine bouquet of peony and magnolia follows, soft and elegant. "
             "The drydown is warm and sensual, as creamy vanilla, smooth sandalwood and a touch of patchouli wrap the florals in a lingering, seductive trail.",
     love=[("Where Hayari began", "the house's debut fragrance, the scent that started the Parisian couture perfume line."),
           ("Bright yet seductive", "a fresh, fruity opening that deepens into a creamy, warm finish."),
           ("Easy elegance", "polished enough for evenings, soft enough to wear on a special day out."),
           ("Romantic gift", "the name alone makes it a thoughtful present for a partner.")],
     faqs=[("What does Only For Her smell like?", "Fresh and fruity at first from grapefruit and freesia, then softly floral with peony and magnolia, finishing warm and creamy with vanilla and sandalwood."),
           ("Is Only For Her sweet?", "Gently. The vanilla base adds a creamy sweetness, but grapefruit and patchouli keep it balanced and elegant rather than sugary."),
           ("Is there a matching men's fragrance?", "Hayari also makes Only For Him, the house's first men's fragrance – a woody, smoky scent that pairs naturally with this one by name, making the two a lovely gift for a couple.")],
     note="Notes: brand site hayariparis.com (fruity grapefruit top / Egyptian jasmine, peony, magnolia / sandalwood, patchouli, vanilla; oriental-floral; first fragrance; Sidonie Lancesseur; EDP 15% 100ml) + NST Perfume (grapefruit, freesia, magnolia, peony, patchouli, sandalwood, vanilla; Sidonie Lancesseur; floriental) + Fragrancex (freesia, grapefruit / magnolia / sandalwood, musk, vanilla; EDP 100ml women). "
          "Jasmine is brand-only, so left out. Tiers follow brand + Fragrancex. Parfumo's 'Parfum' entry gives an unrelated pyramid – not used. Gender Women = supplier + brand + Fragrancex.",
     seo_t="Hayari Only For Her Eau de Parfum 100ml – Women's Floral Oriental",
     seo_d="Shop Hayari Only For Her 100ml Eau de Parfum for women. A sparkling floral oriental with grapefruit, peony and vanilla. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Fruity"], fr=["Floral", "Vanilla", "Fruity"], pname="Only For Her")

# ---------------------------------------------------------------- 7 Only For Him
frag(bc="3700675104078", vendor=H, title="Hayari Only For Him Eau de Parfum 100ml", gender="Men", size="100", price="48.99", qty=3,
     pyr=[("Top", "Bergamot, Black Pepper"), ("Heart", "Jasmine, Lily of the Valley"), ("Base", "Guaiac Wood, Amber")],
     family="Woody · Smoky · Spicy", best_for="Evenings, dates and smart occasions – autumn and winter",
     hook="A smoky, dandyish woody scent – bergamot and black pepper over a soft floral heart and a glowing base of guaiac wood and amber.",
     opening="Hayari Only For Him Eau de Parfum 100ml is the first men's fragrance from Hayari Paris, a woody, smoky composition inspired by a romantic Parisian rendezvous. "
             "It opens with fresh bergamot sharpened by a crack of black pepper. "
             "An unexpectedly delicate heart of jasmine and lily of the valley adds a refined, almost dandyish elegance. "
             "The base is where its smoky signature shows: guaiac wood, warmed by amber, gives a hushed, velvety and slightly smouldering finish that lingers well as an eau de parfum.",
     love=[("Smoky sophistication", "guaiac wood gives a soft, smouldering character that feels luxurious rather than loud."),
           ("A gentleman's floral touch", "jasmine and lily of the valley add polish to the woods and spice."),
           ("The original Hayari for men", "the house's first men's fragrance, sharing its name with Hayari's debut Only For Her."),
           ("Gift for him", "an elegant, distinctive alternative to mainstream designer colognes.")],
     faqs=[("What does Only For Him smell like?", "Fresh and peppery at first, then softly floral, before settling into a warm, smoky blend of guaiac wood and amber."),
           ("Is Only For Him a fresh fragrance?", "Only in the opening. Bergamot gives a bright start, but its true character is woody and smoky, suited to evenings and cooler weather."),
           ("Is there a women's version?", "Hayari's debut fragrance, Only For Her, shares the name – a sparkling floral oriental for women – so the two make a thoughtful pairing for a couple.")],
     note="Notes: brand site hayariparis.com (gaiac wood, benzoin, black pepper, amber, lily of the valley, jasmine, bergamot; woody smoky; first men's fragrance; Parisian rendezvous; EDP 15% 100ml; men) + The Scent City (bergamot, orange, grapefruit, black pepper, elemi / jasmine, lily of the valley, patchouli, papyrus / cedar, vetiver, guaiac, amber, musk, oakmoss; woody smoky, Parisian dandy). "
          "Only notes both agree on used (benzoin brand-only); tiers per Scent City. Perfumer (Cécile Zarokian, brand only) not mentioned. Gender Men = supplier + brand.",
     seo_t="Hayari Only For Him Eau de Parfum 100ml – Men's Woody Smoky",
     seo_d="Shop Hayari Only For Him 100ml Eau de Parfum for men. A smoky woody scent with bergamot, black pepper, guaiac wood and amber. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy"], pname="Only For Him")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d15")
