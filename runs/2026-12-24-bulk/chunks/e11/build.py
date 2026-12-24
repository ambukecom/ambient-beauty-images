import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
V = "Orchid"
MAKER = ("Maker: sold under the Orchid brand (Rotana and Signature are Orchid ranges; EAN prefix 6291105 shared with the other Orchid items); "
         "other workers in this run identified the maker as probably Gulf Orchid (UAE) – vendor kept as 'Orchid' per run instruction. ")
RMK = "Retailers (Welzo, Cosmetify, Splash) list this one under the brand name 'Rotana' – title kept to the supplier pattern 'Orchid Rotana …'. "

def frag(**k):
    k["note"] = MAKER + k["note"] + AW
    FS(**k)

# ---------------------------------------------------------------- 1 Rotana Shaza 100ml (Unisex)
frag(bc="6291105874175", vendor=V, title="Orchid Rotana Shaza Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Floral · Woody", best_for="Everyday wear that carries easily into the evening – all year round",
     hook="A refined, easy-going floral woody scent from Orchid's Rotana range – polished florals resting on a smooth woody base.",
     opening="Orchid Rotana Shaza Eau de Parfum 100ml is a unisex fragrance from the Rotana collection, also sold by some retailers simply as Rotana Shaza. "
             "It has a refined yet approachable character: a soft floral impression comes through first, then gradually gives way to a warmer, woody depth. "
             "The balance is gentle rather than loud, so it never overwhelms the people around you. "
             "As an eau de parfum, it is concentrated enough that a few sprays go a long way.",
     love=[("Quietly elegant", "a balanced floral woody blend that feels considered without being showy."),
           ("Made to share", "a unisex scent that suits anyone who prefers a soft, refined signature."),
           ("Day into night", "smooth enough for the office and warm enough for a dinner out."),
           ("Gift-ready", "a full 100ml eau de parfum that makes an easy, thoughtful present.")],
     faqs=[("Is Orchid Rotana Shaza the same as Rotana Shaza?", "Yes. Rotana is a range sold under the Orchid name, and some retailers list this 100ml eau de parfum just as Rotana Shaza."),
           ("Is Shaza a heavy fragrance?", "No. It is a balanced floral woody scent with a gentle presence, so it works for daytime as well as evenings."),
           ("Who would enjoy Shaza?", "Anyone who likes soft florals with a little woody warmth – it is unisex, so it suits men and women alike.")],
     status="needs-review",
     note=RMK + "EAN 6291105874175 = Welzo (Rotana Shaza EDP 100ml, unisex, 'refined floral and woody notes', floral woody family). 100ml EDP also = Cosmetify (Rotana Shaza EDP 100ml; tags citrus, floral, woody, fresh). "
          "No notes pyramid found on any source – Notes section left out, general floral woody wording used (floral + woody = both sources). "
          "Gender: supplier Unisex kept; Welzo unisex, Cosmetify files it under men's. ",
     seo_t="Orchid Rotana Shaza Eau de Parfum 100ml – Unisex Floral Woody",
     seo_d="Shop Orchid Rotana Shaza 100ml Eau de Parfum, unisex. A refined floral woody fragrance with a gentle, polished presence. Free UK delivery over £40.",
     of=["Floral", "Woody"], fr=["Floral", "Woody"], pname="Rotana Shaza Eau de Parfum")

# ---------------------------------------------------------------- 2 Rotana Wajd 100ml (Unisex)
frag(bc="6291105874182", vendor=V, title="Orchid Rotana Wajd Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Floral · Fresh", best_for="Everyday wear and special occasions alike – spring and summer especially",
     hook="A fresh, gently mysterious floral from Orchid's Rotana collection – airy at first, softly floral at heart.",
     opening="Orchid Rotana Wajd Eau de Parfum 100ml is a unisex fragrance from the Rotana line, a floral scent with a clean, fresh edge. "
             "It opens bright and fresh before settling into a floral heart, and its dry-down keeps a soft warmth that adds a hint of mystique. "
             "The overall feel is elegant and balanced – fresh enough for daytime, yet with enough character for a special evening. "
             "As an eau de parfum, it is made for lasting wear. "
             "Not to be confused with Swiss Arabian Wajd, which is a different fragrance.",
     love=[("Fresh with a twist", "a clean floral that carries a subtle, intriguing warmth underneath."),
           ("Versatile", "works for a weekday routine just as well as for a celebration."),
           ("Generous 100ml", "a large eau de parfum bottle at a very approachable price."),
           ("Easy to give", "a crowd-pleasing, unisex floral that suits most tastes.")],
     faqs=[("Is this the same as Swiss Arabian Wajd?", "No. This is Wajd from the Rotana range sold under the Orchid name. Swiss Arabian Wajd is a separate fragrance from another house."),
           ("What kind of scent is Rotana Wajd?", "A fresh floral – bright at first, softly floral as it develops, with a gentle warmth in the dry-down."),
           ("Can it be worn in summer?", "Yes. Its fresh, floral character feels light in warm weather, while the eau de parfum strength keeps it lasting.")],
     status="needs-review",
     note=RMK + "Identity/100ml/EDP = Cosmetify (Rotana Wajd EDP 100ml; tags floral, fresh, oriental) + Welzo (Rotana EDP 100ml page with Walhan and Wajd variants; citrus top, floral heart, woody base, generic). "
          "No EAN match online for 6291105874182 (Welzo shows only Walhan's GTIN). No named notes on any source – Notes section left out; floral = both, fresh = Cosmetify + Welzo citrus opening. "
          "Not Swiss Arabian Wajd (different product, already in store as 50ml). Gender: supplier Unisex kept; Cosmetify files under men's. ",
     seo_t="Orchid Rotana Wajd Eau de Parfum 100ml – Unisex Fresh Floral",
     seo_d="Shop Orchid Rotana Wajd 100ml Eau de Parfum, unisex. A fresh, elegant floral scent with a soft and mysterious warmth. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Rotana Wajd Eau de Parfum")

# ---------------------------------------------------------------- 3 Rotana Walhan 100ml (Unisex)
frag(bc="6291105874038", vendor=V, title="Orchid Rotana Walhan Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Woody · Floral", best_for="Daytime wear and special occasions – autumn and winter especially",
     hook="A bright-to-warm woody fragrance from Orchid's Rotana range – a citrus lift, a floral heart and a lasting woody finish.",
     opening="Orchid Rotana Walhan Eau de Parfum 100ml is a unisex fragrance from the Rotana collection, sold by some retailers as Rotana Walhan. "
             "It opens with a fresh, citrusy brightness, then moves into a floral heart before drying down to a warm, woody base that gives it depth and staying power. "
             "The result feels sophisticated and grounded, with a gently spicy warmth noted by some retailers. "
             "As an eau de parfum, it has a lasting, confident presence.",
     love=[("Bright start, warm finish", "a citrus opening that settles into a comforting woody trail."),
           ("Grown-up character", "a balanced, sophisticated scent that feels polished rather than sweet."),
           ("For him or her", "a unisex fragrance that suits anyone who likes woody scents."),
           ("Long-lasting EDP", "the eau de parfum strength helps it stay with you through the day.")],
     faqs=[("What does Rotana Walhan smell like?", "Fresh and citrusy at first, softly floral in the middle and warm and woody in the dry-down."),
           ("Is Walhan more suited to men or women?", "It is a unisex scent. Its woody base gives it a slightly more classic, grounded feel that many men enjoy, but it is easy for anyone to wear."),
           ("When is the best time to wear it?", "It is versatile enough for daytime, and its warm woody finish makes it especially nice in cooler months and for evenings.")],
     status="needs-review",
     note=RMK + "EAN 6291105874038 = Welzo (Rotana Walhan EDP 100ml: citrus top, floral heart, warm woody base, no named notes). 100ml EDP also = Splash (Rotana Walhan EDP 100ml; woody & spicy) + Cosmetify (floral, woody, oriental). "
          "Named notes only on Splash (bergamot, saffron, cardamom, ginger / violet, white flowers, patchouli, cypriol / vanilla, cedarwood, amber, musk) – not confirmed by a 2nd source, Notes section left out. "
          "Citrus opening = Welzo + Splash bergamot; floral heart = Welzo + Splash; woody base = all three; spicy = Splash only (worded as 'noted by some retailers'). "
          "Gender: supplier Unisex kept; Splash/Cosmetify list men's (Splash text says for both). ",
     seo_t="Orchid Rotana Walhan Eau de Parfum 100ml – Unisex Woody",
     seo_d="Shop Orchid Rotana Walhan 100ml Eau de Parfum, unisex. A warm woody fragrance with a bright citrus opening and floral heart. Free UK delivery over £40.",
     of=["Woody", "Floral"], fr=["Woody", "Floral"], pname="Rotana Walhan Eau de Parfum")

# ---------------------------------------------------------------- 4 Rubinia 100ml (Women)
frag(bc="6291105873857", vendor=V, title="Orchid Rubinia Eau de Parfum 100ml", gender="Women", size="100", price="25.49", qty=5,
     pyr=[("Top", "Saffron, Berries, Black Pepper"), ("Heart", "Rose, Jasmine, Clove"), ("Base", "Leather, Vetiver, Amber, Incense")],
     family="Spicy · Floral · Woody", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A bold, opulent spiced floral – saffron and black pepper, a lush rose heart and a smoky leather-incense finish.",
     opening="Orchid Rubinia Eau de Parfum 100ml is a rich women's fragrance with a Middle Eastern influence, built on a balance of spice, flowers and woods. "
             "It opens warm and vivid, with saffron and black pepper sharpened by a juicy touch of berries. "
             "The heart turns plush and floral as rose and jasmine bloom, warmed by a hint of clove. "
             "It dries down to a smoky, earthy trail of leather, vetiver, amber and incense that gives the scent its depth. "
             "As an eau de parfum, it is made for a confident, lasting presence.",
     love=[("Opulent and bold", "a statement scent that feels luxurious from the first spray."),
           ("Spice meets roses", "the warmth of saffron and clove wrapped around a romantic floral heart."),
           ("Made for evenings", "its smoky, resinous finish comes into its own on cool nights and special occasions."),
           ("Striking value", "a full 100ml eau de parfum with real character at an accessible price.")],
     faqs=[("What does Orchid Rubinia smell like?", "Rich and spicy at first, then lushly floral, finishing smoky and earthy – a warm, Middle Eastern-style rose with a leather and incense base."),
           ("Is Rubinia only for women?", "It is listed here as a women's fragrance, but several retailers sell it as unisex, so anyone who loves spicy florals can enjoy it."),
           ("Is it suitable for daytime?", "It is quite bold, so a light application works in the day, but its smoky depth is at its best for evenings and colder months.")],
     note="EAN 6291105873857 = Welzo (Orchid Rubinia EDP 100ml, marketed for women; Welzo wrongly attributes it to Xerjoff – ignored; no notes). "
          "Notes = TJ Hughes + Rackhams + Splash (identical pyramid: saffron, berries, black pepper / rose, jasmine, clove / leather, vetiver, amber, incense; probably shared supplier copy). "
          "Spicy/floral/woody = TJ Hughes + Rackhams; warm & spicy = Splash. Evening/Middle Eastern = TJ Hughes + Rackhams + Splash. 100ml EDP = all four. "
          "Gender: supplier Women kept; Welzo women, TJ Hughes says women and unisex, Rackhams + Splash unisex. ",
     seo_t="Orchid Rubinia Eau de Parfum 100ml – Women's Spicy Floral",
     seo_d="Shop Orchid Rubinia 100ml Eau de Parfum for women. A bold, opulent spicy floral with saffron, rose, leather and incense. Free UK delivery over £40.",
     of=["Spicy", "Floral", "Woody"], fr=["Spicy", "Rose", "Floral"], pname="Rubinia Eau de Parfum")

# ---------------------------------------------------------------- 5 Serenity Pour Femme 100ml (Women)
frag(bc="6291105874991", vendor=V, title="Orchid Serenity Pour Femme Eau de Parfum 100ml", gender="Women", size="100", price="26.99", qty=5,
     pyr=[], family="Floral · Fresh", best_for="Daytime, the office and calm evenings – spring and summer especially",
     hook="A calm, elegant women's floral – soft, fresh and inspired by the grace of the orchid.",
     opening="Orchid Serenity Pour Femme Eau de Parfum 100ml is a women's fragrance that lives up to its name: a peaceful, graceful floral designed to feel soft rather than overpowering. "
             "It begins fresh and light, blossoms into a delicate floral heart that evokes orchids, and settles into a gentle, smooth finish. "
             "Its moderate presence makes it a natural everyday scent that still feels polished enough for an evening. "
             "As an eau de parfum, it gives a lasting but discreet trail.",
     love=[("Serene by design", "a soft, calming floral for days when you want something quietly beautiful."),
           ("Never overpowering", "a moderate trail that is comfortable in close spaces and at work."),
           ("Everyday elegance", "easy to reach for daily, and refined enough for dinner plans."),
           ("A gentle gift", "a lovely choice for someone who prefers delicate, feminine florals.")],
     faqs=[("What does Serenity Pour Femme smell like?", "A soft, fresh floral that evokes orchid blossoms – light at first, gently floral at heart and smooth in the finish."),
           ("Is it a strong perfume?", "No. It has a moderate projection, so it stays close and calm rather than filling a room."),
           ("Is Serenity Pour Femme good for work?", "Yes. Its soft, clean floral style is discreet enough for the office and pleasant all day.")],
     status="needs-review",
     note="EAN 6291105874991 = Welzo (Orchid Serenity Pour Femme EDP 100ml, women; notes galbanum, hyacinth / vanilla orchid, lily of the valley / vanilla; 'floral-vanilla'; moderate projection). "
          "100ml EDP women = Cosmetify (tags floral, woody, fresh; 'calm, elegant, evokes orchids, not overpowering'). Named notes only on Welzo – not confirmed by a 2nd source, Notes section left out. "
          "Floral = both, fresh = Cosmetify + Welzo pyramid; orchid theme + soft/not overpowering = both. Women = supplier + both sources. ",
     seo_t="Orchid Serenity Pour Femme Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Orchid Serenity Pour Femme 100ml Eau de Parfum for women. A calm, soft and elegant floral inspired by the orchid. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="Serenity Pour Femme Eau de Parfum")

# ---------------------------------------------------------------- 6 Rotana Shouq Qalbi 100ml (Unisex)
frag(bc="6291105874113", vendor=V, title="Orchid Rotana Shouq Qalbi Eau de Parfum 100ml", gender="Unisex", size="100", price="33.49", qty=5,
     pyr=[], family="Oriental · Floral · Woody", best_for="Evenings and special occasions – autumn and winter especially",
     hook="A warm, heartfelt oriental from Orchid's Rotana range – floral softness wrapped in a cosy woody warmth.",
     opening="Orchid Rotana Shouq Qalbi Eau de Parfum 100ml is a unisex fragrance from the Rotana collection, a warm and inviting scent with an oriental richness. "
             "It opens with a bright, floral lift, develops into a softly floral heart and dries down to a warm, woody finish. "
             "It leaves a subtle but memorable trail that suits both daytime and evening, with special appeal for occasions. "
             "As an eau de parfum, it is designed to last.",
     love=[("Warm and inviting", "a comforting oriental character that feels like a close embrace."),
           ("Subtle but memorable", "a refined trail that people notice without it ever feeling heavy."),
           ("For special moments", "a natural choice for gatherings, celebrations and evenings out."),
           ("Boxed for gifting", "a 100ml eau de parfum that makes a heartfelt present.")],
     faqs=[("When is Shouq Qalbi best worn?", "It suits both daytime and evening, and its warm, inviting character makes it especially good for gatherings and special occasions."),
           ("What kind of fragrance is Shouq Qalbi?", "A warm oriental with a floral heart and a woody dry-down – inviting and refined rather than sharp or fresh."),
           ("Is it the same as Al Wataniah Shouq?", "No. This is Shouq Qalbi from the Rotana range sold under the Orchid name; Al Wataniah Shouq is a different fragrance.")],
     status="needs-review",
     note=RMK + "EAN 6291105874113 = Welzo (Rotana Shouq Qalbi EDP 100ml; bright floral opening, floral heart, warm woody dry-down; floral woody; listed women's). "
          "100ml EDP also = Cosmetify (tags floral, woody, oriental; men's) + Splash (Shouq Qalbi Oriental EDP 100ml; oriental; men's, text says both). "
          "Named notes only on Splash (cinnamon, nutmeg, bergamot / dates, praline, tuberose / vanilla, tonka bean, amberwood, akigalawood) – not confirmed, Notes section left out. "
          "Floral + woody = Welzo + Cosmetify; oriental = Cosmetify + Splash. "
          "Gender conflict across retailers (women/men/both); supplier Unisex kept. ",
     seo_t="Orchid Rotana Shouq Qalbi Eau de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Orchid Rotana Shouq Qalbi 100ml Eau de Parfum, unisex. A warm oriental with a soft floral heart and woody dry-down. Free UK delivery over £40.",
     of=["Oriental", "Floral", "Woody"], fr=["Oriental", "Floral", "Woody"], pname="Rotana Shouq Qalbi Eau de Parfum")

SIG = ("Signature Collection: Rackhams + Splash give only accords, no named notes (floral opening, aromatic herbs and soft woods in the heart, musk base) – Notes section left out, accords described in the text. "
       "Splash lists the Signature Collection as 90ml; Rackhams, Cosmetify, Welzo and supplier say 100ml – 100ml kept, check bottle. ")

# ---------------------------------------------------------------- 7 Signature Chaillot 100ml (Unisex)
frag(bc="6291105873864", vendor=V, title="Orchid Signature Chaillot Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[], family="Floral · Woody · Musky", best_for="Work, weekends and relaxed evenings – all year round",
     hook="A close, skin-soft unisex scent from Orchid's Signature Collection – light florals and herbs turning warm and woody.",
     opening="Orchid Signature Chaillot Eau de Parfum 100ml is a unisex fragrance from the Orchid Signature Collection, a soft, versatile scent for everyday wear. "
             "It starts softly, with light floral tones that sit close to the skin. "
             "As it develops, aromatic herbs and soft woods give it more texture, and it becomes warmer and more grounding as it settles into a musky, woody base. "
             "As an eau de parfum, it gives steady, lasting wear.",
     love=[("Skin-close comfort", "a soft opening that feels personal rather than loud."),
           ("Grows warmer", "the herbal, woody heart and musky base give it depth as the day goes on."),
           ("Office to evening", "understated enough for work, cosy enough for a quiet night out."),
           ("Easy to share", "a unisex scent that suits both partners in a household.")],
     faqs=[("What does Orchid Signature Chaillot smell like?", "Soft florals at first, then aromatic herbs and gentle woods, settling into a warm, musky finish."),
           ("What is the Orchid Signature Collection?", "A unisex line of Orchid eaux de parfum – Chaillot, Charonne, Montparnasse and Pantheon – that share a floral, woody and musky style, each with its own character."),
           ("Is Chaillot a strong fragrance?", "It starts close to the skin and builds gentle warmth, so it is comfortable for all-day wear rather than overpowering.")],
     status="needs-review",
     note="No EAN match online for 6291105873864 (Welzo Signature page shows only Pantheon's GTIN). Identity/EDP/unisex = Rackhams (Signature Chaillot EDP 100ml Unisex; floral, woody, musky; close to the skin then warmer and grounding) "
          "+ Splash (Signature Collection Chaillot EDP; floral notes, aromatic herbs / soft woods / warm musk; woody & earthy) + Welzo variant list. " + SIG +
          "Unisex = supplier + Rackhams + Splash. ",
     seo_t="Orchid Signature Chaillot Eau de Parfum 100ml – Unisex Woody Musk",
     seo_d="Shop Orchid Signature Chaillot 100ml Eau de Parfum, unisex. Soft florals and herbs that turn warm, woody and musky. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody"], pname="Signature Chaillot Eau de Parfum")

# ---------------------------------------------------------------- 8 Signature Charonne 100ml (Unisex)
frag(bc="6291105873871", vendor=V, title="Orchid Signature Charonne Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[], family="Floral · Woody · Musky", best_for="Day or evening, whenever you want something understated – all year round",
     hook="A poised, contemplative unisex scent from the Orchid Signature Collection – a fresh floral start with a warm musky heart.",
     opening="Orchid Signature Charonne Eau de Parfum 100ml is a unisex fragrance with a calm, poised character from Orchid's Signature Collection. "
             "It opens with a fresh, soft floral impression, then reveals aromatic nuances and gentle woods that add quiet sophistication. "
             "The dry-down is warm and musky, a smooth, lasting base that keeps the scent understated and versatile. "
             "As an eau de parfum, it holds well on the skin from morning to evening.",
     love=[("Quiet confidence", "a thoughtful, understated scent for people who don't want to shout."),
           ("Balanced blend", "floral, woody and musky tones held in an easy, harmonious balance."),
           ("Wear it anywhere", "as at home in a meeting as at a weekend dinner."),
           ("Great value", "a full 100ml eau de parfum at an everyday price.")],
     faqs=[("What does Orchid Signature Charonne smell like?", "A fresh, soft floral opening, an aromatic and gently woody heart, and a warm musky finish."),
           ("How is Charonne different from Chaillot?", "Both share the collection's floral, woody and musky style; Charonne is described as more poised and contemplative, with a fresher opening, while Chaillot starts very close to the skin and grows warmer."),
           ("Is Charonne suitable for men?", "Yes. It is a unisex fragrance, and its woody, musky base makes it easy for men and women to wear.")],
     status="needs-review",
     note="No EAN match online for 6291105873871. Identity/EDP/unisex = Rackhams (Signature Charonne EDP 100ml Unisex; floral, woody, musk; poised, contemplative, understated) "
          "+ Splash (Signature Collection Charonne EDP; floral / aromatic herbs, soft woods / grounding musk; fresh floral opening) + Cosmetify (100ml; floral, woody, fresh; men's) + Welzo variant list. " + SIG +
          "Gender: supplier Unisex kept; Cosmetify says men's. ",
     seo_t="Orchid Signature Charonne Eau de Parfum 100ml – Unisex Floral Musk",
     seo_d="Shop Orchid Signature Charonne 100ml Eau de Parfum, unisex. A poised floral woody scent with a warm, musky dry-down. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Woody"], pname="Signature Charonne Eau de Parfum")

# ---------------------------------------------------------------- 9 Signature Montparnasse 100ml (Unisex)
frag(bc="6291105873888", vendor=V, title="Orchid Signature Montparnasse Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[], family="Musky · Floral · Woody", best_for="A year-round signature for day and evening",
     hook="A refined, polished unisex scent from the Orchid Signature Collection – a delicate floral lift over smooth woods and warm musk.",
     opening="Orchid Signature Montparnasse Eau de Parfum 100ml is a unisex fragrance with an understated, polished feel, part of Orchid's Signature Collection. "
             "A delicate floral lift opens the scent, followed by aromatic herbs and soft woods that give it a smooth, elegant middle. "
             "Warm musks and grounding base notes round it off, leaving a refined trail. "
             "As an eau de parfum, it is designed to carry you comfortably from day to evening.",
     love=[("Polished signature", "a smooth, refined scent that works as your everyday go-to."),
           ("Year-round wear", "neither too heavy for summer nor too light for winter."),
           ("Seamless day to night", "elegant enough to take straight from work to dinner."),
           ("Unisex appeal", "a balanced blend that suits any wardrobe.")],
     faqs=[("What does Orchid Signature Montparnasse smell like?", "A soft floral lift, then aromatic herbs and smooth woods, finishing with warm, grounding musk."),
           ("Can I wear Montparnasse all year?", "Yes. Its balanced musky, floral and woody character is versatile enough for any season."),
           ("Is it a good everyday fragrance?", "Yes. It is understated and polished, which makes it an easy daily signature that still feels refined.")],
     status="needs-review",
     note="No EAN match online for 6291105873888. Identity/100ml/EDP/unisex = Rackhams (Signature Montparnasse EDP 100ml Unisex; musk, floral, woody; refined, understated, year-round, day and evening) "
          "+ Cosmetify (Signature Montparnasse EDP 100ml; floral, woody, fresh; elegant, day to evening; men's breadcrumb) + Welzo variant list. " + SIG +
          "Splash Montparnasse page not checked. Gender: supplier Unisex kept; Cosmetify men's. ",
     seo_t="Orchid Signature Montparnasse Eau de Parfum 100ml – Unisex Musky",
     seo_d="Shop Orchid Signature Montparnasse 100ml Eau de Parfum, unisex. A refined musky floral woody scent for day and evening. Free UK delivery over £40.",
     of=["Musky", "Floral", "Woody"], fr=["Floral", "Woody"], pname="Signature Montparnasse Eau de Parfum")

# ---------------------------------------------------------------- 10 Signature Pantheon 100ml (Unisex)
frag(bc="6291105873895", vendor=V, title="Orchid Signature Pantheon Eau de Parfum 100ml", gender="Unisex", size="100", price="25.49", qty=5,
     pyr=[], family="Woody · Floral · Musky", best_for="Day or evening, smart and casual occasions – all year round",
     hook="A clean, elegant unisex scent from the Orchid Signature Collection – soft florals deepening into woods and a musky finish.",
     opening="Orchid Signature Pantheon Eau de Parfum 100ml is a unisex fragrance from Orchid's Signature Collection that balances floral softness with woody depth. "
             "It opens clean and elegant with delicate florals, grows more contemplative as aromatic and woody tones emerge, and settles into a smooth, grounding musky base. "
             "The result is versatile and long-lasting, easy to wear for casual days or more special occasions. "
             "As an eau de parfum, it keeps a steady presence through the day.",
     love=[("Clean elegance", "a fresh, refined start that feels instantly polished."),
           ("Depth as it wears", "woody, musky warmth builds gently as the hours pass."),
           ("Not to be confused", "an affordable Orchid eau de parfum, not the Pantheon Roma niche extraits."),
           ("Sleek bottle", "a smart 100ml flacon that makes an easy present.")],
     faqs=[("What does Orchid Signature Pantheon smell like?", "Clean, delicate florals at first, then aromatic woods, finishing with a smooth, grounding musk."),
           ("Is this Pantheon Roma perfume?", "No. This is the Pantheon scent from the Orchid Signature Collection. Pantheon Roma is a separate Italian niche house."),
           ("Is Pantheon suitable for everyday wear?", "Yes. Its clean floral opening and smooth woody, musky base make it easy to wear for work and casual days as well as evenings.")],
     status="needs-review",
     note="EAN 6291105873895 = Welzo (Orchid Signature EDP 100ml, Pantheon variant; citrus top, orchid + jasmine heart, amber + sandalwood base – generic page shared by 4 variants). "
          "Identity/EDP/unisex also = Rackhams (Signature Pantheon EDP 100ml Unisex; floral, woody, musky; clean, elegant, contemplative heart, grounding base) + Splash (90ml; bergamot, lemon, pink pepper / lavender, jasmine, nutmeg / cedarwood, sandalwood, amber, musk; woody & earthy) "
          "+ Cosmetify (100ml; fruity, floral, woody, fresh; men's). Named notes conflict between Welzo and Splash; only jasmine/sandalwood/amber overlap – Notes section left out. "
          "Woody + floral = all four; musk = Rackhams + Splash. Splash lists 90ml; 100ml kept. "
          "Not Pantheon Roma (Harrods results). Gender: supplier Unisex kept; Cosmetify men's. ",
     seo_t="Orchid Signature Pantheon Eau de Parfum 100ml – Unisex Woody Floral",
     seo_d="Shop Orchid Signature Pantheon 100ml Eau de Parfum, unisex. A clean floral woody fragrance with a smooth, musky finish. Free UK delivery over £40.",
     of=["Woody", "Floral", "Musky"], fr=["Woody", "Floral"], pname="Signature Pantheon Eau de Parfum")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e11")
