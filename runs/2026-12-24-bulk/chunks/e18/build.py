import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
PC = "Prime Collection"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e18"

def frag(**k):
    k["note"] = k["note"] + AW
    k.setdefault("status", "needs-review")
    FS(**k)

NR = ("NEEDS REVIEW: no top/heart/base pyramid confirmed by 2 sources (UK retailers Superdrug marketplace, mcgrocer, Cosmetify, Rackhams give no notes or only scent-family tags), "
      "so the description is kept general. Maker Sterling Perfumes = Superdrug + mcgrocer. ")

# 1 Al Malik EDP 100ml (Men)
frag(bc="3587925403323", vendor=PC, title="Prime Collection Al Malik Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5, pyr=[],
     family="Woody · Spicy", best_for="Evenings out and smart daytime wear – autumn and winter especially",
     hook="A confident, warm men's scent from Sterling Perfumes' Prime Collection, with a lively opening that settles into a woody, slightly earthy finish.",
     opening="Prime Collection Al Malik Eau de Parfum 100ml is a men's fragrance from Sterling Perfumes' Prime Collection, a range created to offer a luxury-style scent at an everyday price. "
             "It starts fresh and lively, then moves into a richer, warmer heart before drying down smooth and gently earthy, with the woody, spiced character that suits its regal name. "
             "As an eau de parfum it has more depth and staying power than a lighter eau de toilette, so a few sprays carry well through the day or evening.",
     love=[("A regal feel for less", "a confident, grown-up woody scent without the designer price tag."),
           ("Day-to-night wear", "fresh enough to start the day, warm enough for dinner later."),
           ("Generous 100ml", "a large bottle for anyone who wants an everyday signature."),
           ("An easy present", "a smart gift for a brother, dad or partner who likes warm, woody fragrances.")],
     faqs=[("What kind of scent is Al Malik?", "A warm woody fragrance for men: it opens fresh, becomes richer and warmer, and finishes smooth and slightly earthy."),
           ("Who makes Prime Collection?", "Prime Collection is a fragrance line from Sterling Perfumes, designed to give a luxury-style experience at an affordable price."),
           ("Is Al Malik better for day or night?", "It works for both. Its fresh start suits the daytime, while the warmer, woody dry-down really comes into its own in the evening and in cooler months.")],
     note=NR + "Product + EDP 100ml = Cosmetify + Rackhams + mcgrocer (no EAN match found online; supplier EAN kept). Fresh opening / warmer heart / slightly earthy dry-down + woody = Rackhams; "
          "Cosmetify tags citrus, floral, spicy, oud – family Woody · Spicy from these two. Men = supplier + Cosmetify (Rackhams male/unisex).",
     seo_t="Prime Collection Al Malik Eau de Parfum 100ml – Men's Woody Spicy",
     seo_d="Shop Prime Collection Al Malik 100ml Eau de Parfum for men by Sterling Perfumes. A warm woody fragrance for day to night. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy"], pname="Al Malik Eau de Parfum")

# 2 Amber Absolute EDP 100ml (Men) – supplier says EDT
frag(bc="3587925403545", vendor=PC, title="Prime Collection Amber Absolute Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5, pyr=[],
     family="Oriental · Woody · Spicy", best_for="Cold evenings, dinners and winter occasions",
     hook="A rich, resinous amber for men that balances sweetness and warmth and lingers softly on the skin.",
     opening="Prime Collection Amber Absolute Eau de Parfum 100ml is a men's fragrance from Sterling Perfumes, built around a warm, resinous amber accord. "
             "True to its name, amber is the heart of the scent: sweet, glowing warmth is set against woody and spicy tones, and the fragrance develops on the skin through the day rather than staying flat. "
             "It is an oriental-style scent made for cosy, close wear, and as an eau de parfum it gives a fuller, longer-lasting trail than a light cologne.",
     love=[("Amber at its centre", "a warm, resinous scent for anyone who loves rich, comforting fragrances."),
           ("Evolves as you wear it", "the balance of sweetness and warmth shifts gently over the day."),
           ("Made for colder months", "an ideal companion for winter evenings and festive plans."),
           ("Great value", "a full 100ml eau de parfum at an affordable price.")],
     faqs=[("What does amber smell like in a fragrance?", "Amber is a warm, resinous and slightly sweet accord. In Amber Absolute it is paired with woody and spicy tones for a cosy, oriental character."),
           ("Is Amber Absolute too heavy for daytime?", "It is warm rather than fresh, so it shines most in the evening and in cooler weather. For daytime, one or two sprays are plenty."),
           ("Is this an eau de parfum or eau de toilette?", "Retailers listing this barcode sell it as an eau de parfum, which is how it is listed here.")],
     note="NEEDS REVIEW: CONCENTRATION – supplier name says Eau de Toilette, but EAN 3587925403545 = Superdrug marketplace 'Amber Absolute Eau De Parfum 100ml' and Cosmetify lists EDP 100ml; titled EDP – please check the box. "
          + NR + "Warm resinous amber, balance of sweetness and warmth, evolves through the day = Cosmetify; tags floral, woody, oriental, spicy = Cosmetify (single source). Men = supplier + Superdrug (Fragrance for Him) + Cosmetify.",
     seo_t="Prime Collection Amber Absolute Eau de Parfum 100ml – Men's Amber",
     seo_d="Shop Prime Collection Amber Absolute 100ml Eau de Parfum for men. A warm, resinous amber with woody, spicy depth for evenings. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Spicy"], pname="Amber Absolute Eau de Parfum")

# 3 Ameera Al Arab EDP 100ml (Unisex)
frag(bc="3587925403347", vendor=PC, title="Prime Collection Ameera Al Arab Eau de Parfum 100ml", gender="Unisex", size="100", price="17.99", qty=5, pyr=[],
     family="Floral · Spicy · Woody", best_for="Everyday wear and evening occasions all year round",
     hook="An elegant, Arabian-style unisex perfume where layered floral and woody tones meet a spicy warmth.",
     opening="Prime Collection Ameera Al Arab Eau de Parfum 100ml is a unisex fragrance from Sterling Perfumes' Prime Collection, inspired by the Middle Eastern perfume tradition its name evokes. "
             "It blends floral and woody tones with a touch of spice, building layers that linger on the skin rather than fading quickly. "
             "The result is a versatile, graceful scent that moves easily from everyday wear to evenings, and as an eau de parfum it offers good depth and presence.",
     love=[("Arabian-style elegance", "a graceful, layered scent in the tradition of Middle Eastern perfumery."),
           ("Shareable", "a unisex fragrance that suits anyone who loves floral and woody warmth."),
           ("Lingers beautifully", "floral and woody tones stay close to the skin for a soft, lasting trail."),
           ("Everyday luxury", "a 100ml eau de parfum at a price that makes it easy to wear daily.")],
     faqs=[("Is Ameera Al Arab for men or women?", "It is a unisex fragrance, so it can be worn by anyone who enjoys a floral, woody and gently spicy scent."),
           ("What is the scent like?", "Elegant and layered: floral tones with woody depth and a hint of spice, designed to linger softly on the skin."),
           ("Is it the same as Ameerat Al Arab by Asdaaf?", "No. Ameera Al Arab is Prime Collection's own fragrance by Sterling Perfumes, a separate product from the similarly named Asdaaf perfume.")],
     note=NR + "EAN 3587925403347 = Superdrug marketplace (Ameera Al Arab EDP 100ml, Unisex Perfume) + Cosmetify (EDP 100ml). Layered floral and woody tones that linger = Cosmetify; tags citrus, floral, spicy, oud = Cosmetify (single source). "
          "Not the Asdaaf 'Ameerat Al Arab' already in the store. Unisex = supplier + Superdrug (Cosmetify files it under men).",
     seo_t="Prime Collection Ameera Al Arab Eau de Parfum 100ml – Unisex Floral",
     seo_d="Shop Prime Collection Ameera Al Arab 100ml Eau de Parfum, a unisex fragrance with layered floral, woody and spicy warmth. Free UK delivery over £40.",
     of=["Floral", "Spicy"], fr=["Floral", "Spicy"], pname="Ameera Al Arab Eau de Parfum")

# 4 Angelic EDP 100ml (Unisex supplier)
frag(bc="3587925403521", vendor=PC, title="Prime Collection Angelic Eau de Parfum 100ml", gender="Unisex", size="100", price="17.99", qty=5, pyr=[],
     family="Floral · Woody · Musky", best_for="Casual days, dates and evening events – spring through autumn",
     hook="A soft, sweet floral with warm woody undertones and a gentle musky glow.",
     opening="Prime Collection Angelic Eau de Parfum 100ml is a unisex fragrance from Sterling Perfumes that pairs floral notes with warm, woody undertones. "
             "Its name hints at its character: soft and luminous rather than loud, with a touch of sweetness and a clean musk that keeps the floral heart close to the skin. "
             "It has a lingering yet not overpowering presence, and the eau de parfum strength helps it last comfortably from day into evening.",
     love=[("Soft and luminous", "a gentle floral that feels light and graceful, true to its name."),
           ("Not overpowering", "a lingering but polite trail that suits the office as well as evenings."),
           ("Warm finish", "woody and musky undertones give the flowers a cosy depth."),
           ("A sweet gift", "an affordable 100ml eau de parfum that is easy to give.")],
     faqs=[("What does Angelic smell like?", "A soft floral with a hint of sweetness, resting on warm woods and musk – gentle and luminous rather than heavy."),
           ("Is Angelic strong?", "It is an eau de parfum with a lingering but not overpowering projection, so it is easy to wear every day."),
           ("Is it a dupe of Mugler Angel?", "No designer inspiration is stated for Angelic by the brand or its retailers; it is Prime Collection's own floral woody fragrance.")],
     note=NR + "EAN 3587925403521 = Superdrug marketplace (Angelic EDP 100ml, filed under women's perfume) + mcgrocer + Cosmetify (EDP 100ml). Floral notes with warm undertones, lingering not overpowering = Cosmetify; tags floral, woody, sweet, musk = Cosmetify (single source). "
          "Gender: supplier Unisex kept; Superdrug lists it for women, Cosmetify under men.",
     seo_t="Prime Collection Angelic Eau de Parfum 100ml – Unisex Floral Woody",
     seo_d="Shop Prime Collection Angelic 100ml Eau de Parfum, a unisex soft floral with warm woody undertones and gentle musk by Sterling. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody"], pname="Angelic Eau de Parfum")

# 5 Avalon EDP 100ml (Men) – supplier says EDT
frag(bc="3587925403491", vendor=PC, title="Prime Collection Avalon Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5, pyr=[],
     family="Citrus · Fresh · Musky", best_for="Daytime, work and warm-weather wear – spring and summer especially",
     hook="A fresh, citrus-bright men's fragrance balanced with a soft floral touch and clean musk.",
     opening="Prime Collection Avalon Eau de Parfum 100ml is a men's fragrance from Sterling Perfumes that balances freshness with warmth. "
             "It feels crisp and citrusy at the start, with a light floral touch, and settles into a clean, musky finish that stays smooth on the skin. "
             "Elegant and easy-going, it suits daily wear as well as special occasions, and the eau de parfum strength gives it a longer-lasting presence than a splash of cologne.",
     love=[("Clean and fresh", "a bright citrus-and-musk character that feels effortless every day."),
           ("Office-friendly", "smart and understated enough for work, meetings and travel."),
           ("Warm-weather favourite", "a fresh choice for spring and summer days."),
           ("Simple gifting", "a 100ml eau de parfum that suits most men who like fresh scents.")],
     faqs=[("What type of fragrance is Avalon?", "A fresh men's fragrance: citrusy and clean, with a soft floral touch and a musky finish."),
           ("Can Avalon be worn in the evening?", "Yes. It is fresh at heart, but its musky warmth makes it smart enough for evenings and special occasions too."),
           ("Is Avalon an eau de parfum or eau de toilette?", "The retailers listing this barcode sell it as an eau de parfum, which is how it is listed here.")],
     note="NEEDS REVIEW: CONCENTRATION – supplier name says Eau de Toilette, but EAN 3587925403491 = Superdrug marketplace + Galaxus CH (both 'Avalon Eau de Parfum 100ml') and Cosmetify/mcgrocer also say EDP; titled EDP – please check the box. "
          + NR + "Balance of freshness and warmth, day or night = Cosmetify; long-lasting, daily wear or special occasions = Galaxus; tags citrus, floral, fresh, musk = Cosmetify (single source). Men = supplier + Superdrug (Fragrance for Him) + Cosmetify.",
     seo_t="Prime Collection Avalon Eau de Parfum 100ml – Men's Fresh Citrus",
     seo_d="Shop Prime Collection Avalon 100ml Eau de Parfum for men by Sterling. A fresh, clean citrus scent with soft musk for every day. Free UK delivery over £40.",
     of=["Citrus", "Fresh", "Musky"], fr=["Citrus", "Fresh"], pname="Avalon Eau de Parfum")

# 6 Dahlia EDP 100ml (Women)
frag(bc="3587925403477", vendor=PC, title="Prime Collection Dahlia Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=5, pyr=[],
     family="Floral · Fruity · Woody", best_for="Daily wear and special occasions – spring and summer especially",
     hook="A fruity floral for women inspired by the grace of a blooming dahlia, finishing warm, sweet and softly woody.",
     opening="Prime Collection Dahlia Eau de Parfum 100ml is a women's fragrance from Sterling Perfumes, inspired by the grace of blooming flowers. "
             "It opens fresh and fruity, blossoms into a floral heart that gives the dahlia of its name a full, feminine character, and develops into a warmer, sweeter, gently woody base as the day goes on. "
             "Pretty and wearable, it suits daily wear as well as special occasions, with the depth and staying power of an eau de parfum.",
     love=[("A flower in full bloom", "a fruity, feminine floral inspired by the dahlia."),
           ("Warm, sweet dry-down", "the scent softens into a cosy, gently woody finish."),
           ("From desk to dinner", "versatile enough for everyday wear and special plans."),
           ("Lovely to give", "an affordable 100ml eau de parfum for anyone who loves florals.")],
     faqs=[("What does Dahlia smell like?", "Fresh and fruity at first, then a full floral heart, settling into a sweeter, warmer and softly woody base."),
           ("Is it related to Givenchy Dahlia Divin?", "No. Dahlia is Prime Collection's own fragrance by Sterling Perfumes, and no designer link is stated by the brand or its retailers."),
           ("When is the best time to wear Dahlia?", "Its fresh, floral character shines on spring and summer days, but its warm base also makes it pretty for evenings.")],
     note=NR + "EAN 3587925403477 = Superdrug marketplace (Dahlia EDP 100ml, filed unisex) + Cosmetify + TJC + mcgrocer (EDP 100ml). Inspired by the grace of blooming flowers, daily wear or special occasions = TJC; fresh top, floral heart, warmer base = Cosmetify; "
          "tags fruity, floral, woody, sweet = Cosmetify. TJC lists notes (black currant, bergamot, cinnamon / jasmine, rose, patchouli / amber, musk, vanilla) but no second source – not used. Women = supplier + TJC + Cosmetify (Superdrug files it unisex).",
     seo_t="Prime Collection Dahlia Eau de Parfum 100ml – Women's Fruity Floral",
     seo_d="Shop Prime Collection Dahlia 100ml Eau de Parfum for women. A fruity floral inspired by blooming flowers, warm and sweet. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity"], pname="Dahlia Eau de Parfum")

# 7 Divine EDP 100ml (Women)
frag(bc="3587925403514", vendor=PC, title="Prime Collection Divine Eau de Parfum 100ml", gender="Women", size="100", price="17.99", qty=5, pyr=[],
     family="Floral · Citrus · Musky", best_for="Everyday wear, work and special occasions – all year round",
     hook="An elegant women's floral with a fresh citrus lift and a warm, smooth musky base.",
     opening="Prime Collection Divine Eau de Parfum 100ml is a women's fragrance from Sterling Perfumes for those who love elegance and sophistication. "
             "It opens fresh with citrus accents, unfolds into a soft floral heart and settles on a warm, smooth base with a touch of sweetness and musk. "
             "Easy to wear yet polished, it moves from everyday wear to special occasions, and as an eau de parfum it keeps a graceful presence through the day.",
     love=[("Polished femininity", "a sophisticated floral made for women who like understated elegance."),
           ("Fresh to warm", "a bright citrus start that softens into a smooth, cosy finish."),
           ("Easy every day", "graceful enough for work, lunches and evenings alike."),
           ("A generous size", "100ml of eau de parfum at an affordable price.")],
     faqs=[("What does Divine smell like?", "A fresh, citrusy opening, a soft floral heart and a warm, smooth musky finish – elegant rather than heavy."),
           ("Is Divine a good everyday perfume?", "Yes. Its soft floral character and smooth base make it easy to wear daily, while still feeling special for occasions."),
           ("Is it the same as Rayhaan or Orchid Divine?", "No. This is Prime Collection's own Divine by Sterling Perfumes, a different fragrance from other perfumes with the same name.")],
     note=NR + "EAN 3587925403514 = Superdrug marketplace (Divine EDP 100ml, women's perfume) + Cosmetify + Rackhams + TJC (EDP 100ml). Floral with citrus accents, soft floral heart, warm smooth base = Rackhams; citrus, floral, sweet, musk = Cosmetify (2 sources agree floral + citrus). "
          "TJC says 'inspired by Burberry Goddess' and lists saffron/leather/metal accord notes that contradict the others – not used. Elegance and sophistication = TJC. Women = supplier + Superdrug + Rackhams + Cosmetify.",
     seo_t="Prime Collection Divine Eau de Parfum 100ml – Women's Floral Citrus",
     seo_d="Shop Prime Collection Divine 100ml Eau de Parfum for women. An elegant floral with a fresh citrus lift and smooth musk. Free UK delivery over £40.",
     of=["Floral", "Citrus", "Musky"], fr=["Floral", "Citrus"], pname="Divine Eau de Parfum")

# 8 Fahd EDP 100ml (Men)
frag(bc="3587925403354", vendor=PC, title="Prime Collection Fahd Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5, pyr=[],
     family="Oriental · Spicy · Woody", best_for="Evenings, special occasions and cooler days",
     hook="A refined, Arabian-style men's scent where a citrus opening gives way to deeper spicy, oud-tinged layers.",
     opening="Prime Collection Fahd Eau de Parfum 100ml is a men's fragrance from Sterling Perfumes' Prime Collection, made to bring a designer-style scent to daily wear. "
             "It begins with a bright citrus lift, then develops into deeper oriental layers of spice and oud for a bold, luxurious character in the Middle Eastern style. "
             "Refined enough for the day and rich enough for the night, it has the depth and lasting power you expect from an eau de parfum.",
     love=[("Bold oriental character", "spice and oud give it a confident, Arabian-inspired depth."),
           ("Unfolds in layers", "a fresh opening that grows richer as you wear it."),
           ("Day or night", "refined enough for work, rich enough for evenings out."),
           ("Gift-ready value", "a 100ml eau de parfum that makes a generous present.")],
     faqs=[("What kind of fragrance is Fahd?", "An oriental, spicy men's fragrance with a citrus opening and deeper oud-tinged layers."),
           ("Is Fahd suitable for daytime?", "Yes. Its citrus start keeps it wearable by day, though its spicy, oud character comes alive in the evening and cooler weather."),
           ("How many sprays should I use?", "As an eau de parfum with a rich character, two or three sprays on the neck and wrists are usually enough.")],
     note=NR + "EAN 3587925403354 = mcgrocer (Fahd EDP 100ml, Sterling Perfumes, code MP00137572 = Superdrug mp-00137572) + Cosmetify (EDP 100ml, men). Refined, opening that develops into deeper layers, day or night = Cosmetify; tags citrus, oriental, spicy, oud = Cosmetify (single source). "
          "Men = supplier + Cosmetify (Superdrug URL files it unisex).",
     seo_t="Prime Collection Fahd Eau de Parfum 100ml – Men's Oriental Spicy",
     seo_d="Shop Prime Collection Fahd 100ml Eau de Parfum for men. A refined oriental with a citrus opening and spicy, oud-tinged depth. Free UK delivery over £40.",
     of=["Oriental", "Spicy"], fr=["Oriental", "Spicy"], pname="Fahd Eau de Parfum")

# 9 Habibi EDP 100ml (Men)
frag(bc="3587925403385", vendor=PC, title="Prime Collection Habibi Eau de Parfum 100ml", gender="Men", size="100", price="17.99", qty=5, pyr=[],
     family="Oriental · Spicy · Floral", best_for="Date nights, evenings and gifting – autumn and winter especially",
     hook="A warm, elegant men's fragrance blending oriental spice, a floral touch and soft musk.",
     opening="Prime Collection Habibi Eau de Parfum 100ml is a men's fragrance from Sterling Perfumes with a warm, elegant character. "
             "It combines oriental spice with a floral touch and a soft musky finish, so it feels both inviting and refined – fitting for a name that is an Arabic term of affection. "
             "It suits daytime as well as evening wear, and as an eau de parfum it leaves a lasting, warm trail.",
     love=[("Warm and inviting", "spice and musk create a close, affectionate scent."),
           ("Elegant edge", "a floral touch keeps it refined rather than heavy."),
           ("Perfect for date night", "a natural choice for evenings out and special moments."),
           ("A thoughtful present", "an affordable 100ml eau de parfum with a meaningful name.")],
     faqs=[("What does Habibi smell like?", "Warm and elegant: oriental spice softened by a floral touch, finishing on a smooth, musky warmth."),
           ("Is it a good gift?", "Yes. Its warm, romantic character and its affectionate name make it a lovely present for a partner."),
           ("Can I wear Habibi in summer?", "It is a warm, spicy scent best suited to evenings and cooler months, but a light spray works on summer nights.")],
     note=NR + "EAN 3587925403385 = mcgrocer (Habibi EDP 100ml, Sterling Perfumes) + Cosmetify (EDP 100ml, men). Warm and elegant, day or evening, gift idea = Cosmetify; tags floral, oriental, spicy, musk = Cosmetify (single source). "
          "'Habibi' as an Arabic term of affection is general language knowledge. Men = supplier + Cosmetify.",
     seo_t="Prime Collection Habibi Eau de Parfum 100ml – Men's Oriental Spicy",
     seo_d="Shop Prime Collection Habibi 100ml Eau de Parfum for men. A warm, elegant oriental with spice, a floral touch and soft musk. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Musky"], fr=["Oriental", "Spicy"], pname="Habibi Eau de Parfum")

# 10 Madawi Al Lail EDP 100ml (Unisex)
frag(bc="3587925403330", vendor=PC, title="Prime Collection Madawi Al Lail Eau de Parfum 100ml", gender="Unisex", size="100", price="17.99", qty=5, pyr=[],
     family="Woody · Floral · Spicy", best_for="Nights out and evening occasions – autumn and winter especially",
     hook="A warm, elegant unisex scent that evokes an evening under the stars, with woody, floral and spicy tones over soft musk.",
     opening="Prime Collection Madawi Al Lail Eau de Parfum 100ml is a unisex fragrance from Sterling Perfumes, created to evoke the mood of an evening under the stars. "
             "It weaves floral and woody tones with a gentle spice and a soft musky warmth, giving the night-time feel its name suggests. "
             "It is made for nights out but stays easy enough for relaxed days, and as an eau de parfum it has a lasting, enveloping presence.",
     love=[("Night-time mood", "a warm, evocative scent inspired by evenings under the stars."),
           ("Unisex appeal", "woody, floral and spicy tones that suit anyone."),
           ("Soft, lasting warmth", "a musky base that wraps the skin through the evening."),
           ("Affordable indulgence", "a 100ml eau de parfum at a friendly price.")],
     faqs=[("What is Madawi Al Lail like?", "Warm and elegant, with woody and floral tones, a touch of spice and a soft musky finish – designed with evenings in mind."),
           ("Is Madawi Al Lail unisex?", "Yes, it is a unisex fragrance that can be enjoyed by anyone."),
           ("Is it only for the evening?", "It is inspired by night-time and shines after dark, but its balanced character means it also works on casual days.")],
     note=NR + "EAN 3587925403330 = Superdrug marketplace ('Madawia Al Lail' EDP 100ml, Unisex Perfume) + Cosmetify (EDP 100ml). Warm, elegant, evening under the stars, nights out or casual days = Cosmetify; tags floral, woody, spicy, musk = Cosmetify (single source). "
          "Superdrug spells it 'Madawia' – supplier spelling 'Madawi' kept (also Cosmetify). Unisex = supplier + Superdrug (Cosmetify files it under men).",
     seo_t="Prime Collection Madawi Al Lail Eau de Parfum 100ml – Unisex Woody",
     seo_d="Shop Prime Collection Madawi Al Lail 100ml Eau de Parfum, a unisex woody floral scent with spice and musk for evenings. Free UK delivery over £40.",
     of=["Woody", "Floral", "Spicy"], fr=["Woody", "Floral"], pname="Madawi Al Lail Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
