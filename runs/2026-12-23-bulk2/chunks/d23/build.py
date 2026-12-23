import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
LC = "Louis Cardin"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d23"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Original Oud EDP 100ml (Men)
frag(bc="6299800201456", vendor=LC, title="Louis Cardin Original Oud Eau de Parfum 100ml", gender="Men", size="100", price="25.49", qty=1,
     pyr=[("Top", "Cedar, Olibanum"), ("Heart", "Agarwood (Oud), Leather, Patchouli"), ("Base", "Amber, Sandalwood, Vetiver")],
     family="Woody · Leather · Resinous", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A dark, resinous oud for men – smoky olibanum and dry cedar leading into agarwood and supple leather.",
     opening="Louis Cardin Original Oud Eau de Parfum 100ml is a woody fragrance for men, first released in 2016. "
             "It opens dry and slightly smoky, as cedar meets the incense-like glow of olibanum. "
             "Agarwood then takes centre stage – the oud the name promises – wrapped in soft leather and earthy patchouli, so the heart feels deep and textured rather than sweet. "
             "The drydown settles into warm amber, creamy sandalwood and a rooty vetiver edge that keeps it grounded. "
             "As an eau de parfum, it is made to last well on skin and leave a noticeable trail.",
     love=[("Oud at its core", "agarwood sits right in the heart, giving a true oud character rather than a passing hint."),
           ("Smoke and leather", "olibanum and leather add a sultry, slightly rugged depth that suits colder evenings."),
           ("Warm, grounded finish", "amber and sandalwood soften the woods, while vetiver keeps the base dry and masculine."),
           ("Easy to gift", "a full 100ml bottle that makes a generous present for anyone who loves Arabian-style woods.")],
     faqs=[("Is Original Oud a sweet oud?", "No. It leans woody, smoky and leathery; the amber in the base adds warmth, but it is not a sugary or gourmand oud."),
           ("Is it suitable for daytime wear?", "It is rich, so it is at its best in the evening or on cooler days. For daytime, one or two sprays is plenty."),
           ("How does it compare with other Louis Cardin ouds?", "Original Oud is one of the drier, more traditional ouds in the range, built around agarwood, incense and leather rather than florals or sweet notes.")],
     note="EAN 6299800201456 = Superdrug (mp-00021335, Original Oud EDP 100ml) + McGrocer (same EAN). Notes = Superdrug + Rackhams + McGrocer (identical: cedar, olibanum / agarwood, leather, patchouli / amber, sandalwood, vetiver); "
          "Scentverdict gives a different pyramid (bergamot, saffron / oud, rose / amber, musk, sandalwood) – majority used. Woody = Superdrug + Rackhams + McGrocer; leather/resinous from the notes. 2016 = Superdrug + Scentverdict. "
          "Men = supplier + Superdrug + Scentverdict (Rackhams title says unisex, description says men). No EU Safety Gate / BMHCA alert found for Louis Cardin.",
     seo_t="Louis Cardin Original Oud Eau de Parfum 100ml – Men's Woody Oud",
     seo_d="Shop Louis Cardin Original Oud 100ml Eau de Parfum for men. A smoky woody oud with olibanum, leather and sandalwood. Free UK delivery over £40.",
     of=["Woody", "Leather"], fr=["Woody", "Sandalwood"], pname="Original Oud Eau de Parfum")

# ---------------------------------------------------------------- 2 Oud Forever EDP 80ml (Men) – tiers unconfirmed
frag(bc="6299800202231", vendor=LC, title="Louis Cardin Oud Forever Eau de Parfum 80ml", gender="Men", size="80", price="25.49", qty=1,
     pyr=[("Key Notes", "Green Notes, Coffee, Tobacco, Incense, Oud, Woods")],
     family="Woody · Oriental", best_for="Evenings out and winter nights",
     hook="A dry, smoky woody oriental – herbal greenery, roasted coffee and tobacco curling into incense and oud.",
     opening="Louis Cardin Oud Forever Eau de Parfum 80ml is a woody oriental fragrance for men. "
             "It begins with an herbal, green freshness that quickly gives way to a darker character, where the roasted bitterness of coffee and the warmth of tobacco come forward. "
             "Underneath, incense and resinous woods build a smoke-like haze, and oud runs through the whole composition – which is how it earns its name, with the wood lingering long after the brighter notes fade. "
             "The overall feel is dry rather than sweet. "
             "As an eau de parfum, it has good presence and staying power for an evening.",
     love=[("Coffee meets tobacco", "an unusual, moody pairing that sets it apart from simple oud-and-rose blends."),
           ("Smoky and dry", "incense and woods give it a sophisticated, unsweetened character."),
           ("Night-time signature", "made for dinners, winter evenings and occasions where a deeper scent fits."),
           ("Compact 80ml bottle", "a practical size that is easy to keep on the dresser or give as a gift.")],
     faqs=[("What is Oud Forever like to wear?", "Warm, dry and smoky: a short green opening, then coffee and tobacco, settling into incense and oud woods."),
           ("Is Oud Forever very strong?", "It is an eau de parfum with a dense, woody character, so a couple of sprays is usually enough, especially indoors."),
           ("Is it only for men?", "It is sold as a men's fragrance. Its smoky, dry style is also enjoyed by people who like unisex oud scents.")],
     status="needs-review",
     note="NEEDS REVIEW: notes are confirmed but not their top/heart/base tiers, so they are shown as 'Key Notes'. EAN 6299800202231 = Anabis (Oud Forever EDP 80ml) + Welzo (GTIN, EDP 80ml). 80ml EDP = Anabis + Welzo + Rackhams + Cosmetify. "
          "Notes agreed by Anabis (herbal, incense, coffee, moss, oud, tobacco, grasses, woods; cannabis/resins/smoke in text) + Scentverdict (cannabis, green / coffee, tobacco, resins, woods / incense); Welzo + Cosmetify confirm oud, tobacco. "
          "Rackhams pyramid differs (bergamot, cannabis / cashmere wood / sandalwood, amber, cedar). Cannabis note left out of the copy on purpose. Woody oriental = Anabis + Cosmetify (+ Rackhams, Welzo 'Oriental'). "
          "Parfumo 'Oud Forever' page describes an unrelated product – ignored. Launch 2018 = Scentverdict only – left out. Men = supplier + Rackhams + Cosmetify + Scentverdict (Anabis/Welzo also tag unisex). No EU Safety Gate alert found.",
     seo_t="Louis Cardin Oud Forever Eau de Parfum 80ml – Men's Woody Oriental",
     seo_d="Shop Louis Cardin Oud Forever 80ml Eau de Parfum for men. A smoky woody oriental with coffee, tobacco, incense and oud. Free UK delivery over £40.",
     of=["Woody", "Oriental"], fr=["Woody", "Oriental"], pname="Oud Forever Eau de Parfum")

# ---------------------------------------------------------------- 3 Pink Cloud EDP 100ml (Women)
frag(bc="6299800202576", vendor=LC, title="Louis Cardin Pink Cloud Eau de Parfum 100ml", gender="Women", size="100", price="34.99", qty=1,
     pyr=[("Key Notes", "Strawberry, Jasmine, Caramel, Patchouli, Musk")],
     family="Fruity · Gourmand · Floral", best_for="Everyday wear, dates and weekends – autumn, winter and spring",
     hook="A soft, sweet cloud of fragrance – juicy strawberry and jasmine melting into caramel and musk.",
     opening="Louis Cardin Pink Cloud Eau de Parfum 100ml is a fruity, lightly gourmand fragrance for women. "
             "Ripe strawberry gives it a bright, playful start, and jasmine adds a delicate floral softness that keeps the sweetness airy. "
             "As it warms on the skin, caramel brings a cosy, dessert-like note, true to the fluffy, comforting feel of the name. "
             "Patchouli and musk then ground the blend, leaving a smooth, skin-close finish. "
             "As an eau de parfum, it lasts comfortably through the day.",
     love=[("Sweet but light", "strawberry and caramel are balanced by jasmine, so it feels pretty rather than heavy."),
           ("Cosy finish", "musk and patchouli leave a soft, comforting trail."),
           ("Day-to-night", "easy to wear for work, weekends and evenings out."),
           ("A lovely gift", "a fun, feminine scent in a generous 100ml bottle.")],
     faqs=[("Is Pink Cloud a gourmand perfume?", "It is a fruity scent with a gourmand touch: strawberry and caramel give the sweetness, while jasmine and musk keep it soft and wearable."),
           ("Is this the same as Pink Cloud body spray?", "No. This is the 100ml eau de parfum, a more concentrated spray for skin. Louis Cardin also makes a Pink Cloud perfumed deodorant body spray, which is lighter."),
           ("Who would enjoy Pink Cloud?", "Anyone who likes sweet, fruity fragrances with a soft floral side – it suits younger and older wearers alike.")],
     note="EAN 6299800202576 = Anabis (Pink Cloud EDP 100ml) + McGrocer (mp-00163021). 100ml EDP = Anabis + Rackhams + Cosmetify. "
          "Notes: strawberry, jasmine, patchouli = Anabis + McGrocer + Scentverdict + Rackhams; caramel = Anabis + Scentverdict; musk = Anabis + Rackhams. Tiers disagree (Scentverdict strawberry top, Rackhams heart) so shown as Key Notes. "
          "Rackhams also lists bergamot, neroli, rose, peach, coconut, amber – single source, left out. Fruity = Anabis + Rackhams + McGrocer; gourmand = Scentverdict; floral = Anabis. Women = supplier + all sources. No EU Safety Gate alert found.",
     seo_t="Louis Cardin Pink Cloud Eau de Parfum 100ml – Women's Fruity",
     seo_d="Shop Louis Cardin Pink Cloud 100ml Eau de Parfum for women. A sweet fruity scent with strawberry, jasmine, caramel and musk. Free UK delivery over £40.",
     of=["Fruity", "Gourmand", "Floral"], fr=["Fruity", "Jasmine", "Floral"], pname="Pink Cloud Eau de Parfum")

# ---------------------------------------------------------------- 4 Safar EDP 100ml (Men)
frag(bc="6299800203733", vendor=LC, title="Louis Cardin Safar Eau de Parfum 100ml", gender="Men", size="100", price="29.49", qty=1,
     pyr=[("Top", "Apple, Bergamot, Lemon, Cinnamon"), ("Heart", "Aquatic Notes, Cardamom, Orange Blossom, Plum"), ("Base", "Ambergris, Musk, Patchouli, Woody Notes")],
     family="Fresh · Woody · Aquatic · Spicy", best_for="Daytime, travel and the office – spring and summer especially",
     hook="A fresh, travel-ready woody scent – crisp apple and lemon, a sea-breeze heart and a warm ambergris finish.",
     opening="Louis Cardin Safar Eau de Parfum 100ml is a fresh woody fragrance for men. "
             "It opens with crunchy apple, bergamot and lemon, given a gentle warmth by cinnamon. "
             "The heart turns breezy with aquatic notes, softened by cardamom, orange blossom and a touch of plum, giving it an easy, holiday-ready mood. "
             "It settles on ambergris, musk, patchouli and woods for a clean yet warm skin scent. "
             "As an eau de parfum, it keeps its freshness well through the day.",
     love=[("Fresh with a twist", "a hint of cinnamon and cardamom stops the citrus-aquatic freshness from feeling generic."),
           ("Office-friendly", "clean and easy-going enough to wear every day."),
           ("Warm drydown", "ambergris and musk give the fresh notes a smooth, lasting base."),
           ("Great travel companion", "an uplifting scent that suits holidays and warm weather.")],
     faqs=[("Is Safar the same as Safar Silver?", "No. Safar Silver is a separate Louis Cardin fragrance. This is the original Safar eau de parfum with its apple, aquatic and ambergris profile."),
           ("Is Safar a fresh or a warm fragrance?", "Mainly fresh – citrus, apple and aquatic notes lead – with a gentle spicy warmth and a musky, woody base."),
           ("When is Safar best worn?", "It shines in spring and summer and during the day, but its woody base also makes it easy to wear year round.")],
     note="EAN 6299800203733 = Superdrug (mp-00163081, Safar EDP 100ml). Notes = Superdrug + Rackhams + Scentverdict (identical pyramid; 'aqua/aquatic accord/sea water' = aquatic notes); McGrocer agrees on a subset. "
          "Fresh woody = Superdrug + Rackhams + McGrocer; fresh aquatic spicy = Scentverdict. 2023 launch = Scentverdict only – left out. Not Safar Silver (separate product already in Shopify). Men = supplier + all sources. No EU Safety Gate alert found.",
     seo_t="Louis Cardin Safar Eau de Parfum 100ml – Men's Fresh Woody",
     seo_d="Shop Louis Cardin Safar 100ml Eau de Parfum for men. A fresh woody aquatic with apple, bergamot, cardamom and ambergris. Free UK delivery over £40.",
     of=["Fresh", "Woody", "Aquatic"], fr=["Fresh", "Aquatic", "Citrus", "Woody"], pname="Safar Eau de Parfum")

# ---------------------------------------------------------------- 5 Sama Al Emarat EDP 100ml (Men)
frag(bc="6299800202620", vendor=LC, title="Louis Cardin Sama Al Emarat Eau de Parfum 100ml", gender="Men", size="100", price="25.49", qty=1,
     pyr=[("Top", "Pink Pepper, Lemon, Caramel"), ("Heart", "Leather, Orris, Ylang-Ylang"), ("Base", "Oud, Amber, Sandalwood, Cashmere Wood, Vetiver")],
     family="Woody · Oriental · Spicy", best_for="Evenings, celebrations and special occasions – autumn and winter",
     hook="A rich, spiced woody oriental – pink pepper and caramel over leather and orris, finishing on oud and amber.",
     opening="Louis Cardin Sama Al Emarat Eau de Parfum 100ml is a woody oriental fragrance for men. "
             "It opens with a lively mix of pink pepper and lemon, rounded by a sweet touch of caramel. "
             "The heart is smooth and refined, with supple leather, powdery orris and the creamy floral warmth of ylang-ylang. "
             "It dries down to a deep base of oud, amber, sandalwood, cashmere wood and vetiver, giving it a lasting, Gulf-style woodiness. "
             "As an eau de parfum, it wears richly and lingers.",
     love=[("Spice meets sweetness", "pink pepper and caramel make a bright, inviting opening."),
           ("Polished leather heart", "leather and orris add an elegant, refined texture."),
           ("Deep oud base", "oud, amber and woods create a lasting, luxurious trail."),
           ("Occasion-ready", "a confident choice for evenings, Eid, weddings and celebrations.")],
     faqs=[("What does Sama Al Emarat smell like?", "Warm and spicy-sweet at first, then smooth leather and powdery orris, ending in a deep, ambery oud-and-wood base."),
           ("Is Sama Al Emarat unisex?", "It is sold as a men's fragrance, but its sweet, ambery oud style is often enjoyed by women too."),
           ("Is it a good choice for special occasions?", "Yes. Its rich oud and amber drydown is ideal for evenings, festive gatherings and celebrations.")],
     note="EAN 6299800202620 = Superdrug (mp-00021327, Sama Al Emarat EDP 100ml) + Anabis (EDP 100ml). Notes = Superdrug + Parfumo (identical; Parfumo adds musk – left out); Anabis lists amber, oud, sandalwood, vanilla; "
          "Rackhams gives a different short pyramid (rose, cashmere / sandalwood, amber / oud, vanilla) – majority used. Woody = Superdrug + Rackhams + Anabis; oriental/spicy = Parfumo. 2013 launch = Parfumo only – left out. "
          "Men = supplier + Superdrug + Rackhams + Anabis text (Superdrug URL sits under women's perfume; Anabis/Parfumo tag unisex). No EU Safety Gate alert found.",
     seo_t="Louis Cardin Sama Al Emarat Eau de Parfum 100ml – Men's Woody",
     seo_d="Shop Louis Cardin Sama Al Emarat 100ml Eau de Parfum for men. A spicy woody oriental with pink pepper, leather, oud and amber. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Oriental", "Spicy", "Sandalwood"], pname="Sama Al Emarat Eau de Parfum")

# ---------------------------------------------------------------- 6 Spicy Vetiver EDP 100ml (Unisex)
frag(bc="6299800205324", vendor=LC, title="Louis Cardin Spicy Vetiver Eau de Parfum 100ml", gender="Unisex", size="100", price="22.99", qty=1,
     pyr=[("Top", "Fig Leaf, Cardamom"), ("Heart", "Black Tea, Iris"), ("Base", "Vetiver, Sandalwood, Tonka Bean")],
     family="Woody · Spicy", best_for="Everyday wear and the office – all year round",
     hook="A clean, modern woody spice – green fig leaf and cardamom over black tea, iris and earthy vetiver.",
     opening="Louis Cardin Spicy Vetiver Eau de Parfum 100ml is a woody spicy unisex fragrance. "
             "It opens green and aromatic, as fig leaf meets the cool spice of cardamom – the 'spicy' of the name. "
             "Black tea and iris form a smooth, slightly powdery heart. "
             "The base brings the vetiver forward, earthy and dry, softened by creamy sandalwood and a gentle sweetness of tonka bean. "
             "As an eau de parfum, it lasts well while staying relaxed and easy to wear.",
     love=[("Vetiver made modern", "fig, tea and iris give the earthy root a fresh, contemporary feel."),
           ("Made for sharing", "a unisex scent that suits anyone who likes clean woods."),
           ("Understated warmth", "cardamom and tonka add warmth without heaviness."),
           ("Everyday versatility", "subtle enough for work, interesting enough for the weekend.")],
     faqs=[("How spicy is Spicy Vetiver?", "Gently spicy. Cardamom gives an aromatic warmth in the opening, but the overall feel is clean and woody rather than hot or peppery."),
           ("Can both men and women wear it?", "Yes. It is a unisex fragrance designed to be shared."),
           ("Is it a good office fragrance?", "Yes. Its tea, iris and vetiver character is polished and calm, so it works well in close spaces.")],
     note="Notes = TJ Hughes (Spicy Vetiver EDP 100ml, SKU 6164454) + Scentverdict (identical: fig leaf, cardamom / black tea (tea), iris (orris) / sandalwood, tonka, vetiver). "
          "Clearchemist gives a looser description (citrus/pepper, vetiver/cardamom, cedar/sandalwood/amber/musk); Parfumo lists aldehydes, marine, ozone, soil (differs) – majority used. "
          "Woody spicy = TJ Hughes + Clearchemist. 2024 launch = Scentverdict only – left out. EDP 100ml = TJ Hughes + Clearchemist. EAN 6299800205324 not found on any retailer page (Louis Cardin 6299800 prefix matches). "
          "Unisex = supplier + all sources. No EU Safety Gate alert found.",
     seo_t="Louis Cardin Spicy Vetiver Eau de Parfum 100ml – Unisex Woody Spicy",
     seo_d="Shop Louis Cardin Spicy Vetiver 100ml Eau de Parfum, a unisex woody spicy scent with fig leaf, cardamom, black tea and vetiver. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy", "Sandalwood"], pname="Spicy Vetiver Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
