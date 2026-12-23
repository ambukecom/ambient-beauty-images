import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MG = "Missguided"
NSG = " No EU Safety Gate / UK OPSS alert found for this product."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def mist_fix():
    P[-1]["cat"] = TAXON["body-mist"]
    P[-1]["desc"] = P[-1]["desc"].replace("Body Mist (Body Mist)", "Body Mist")

MIST = dict(conc="Body Mist", concl="Body Mist", abbr="Body Mist")

# ---------------------------------------------------------------- 1 Babe Dreams EDP 80ml
frag(bc="5056528409998", vendor=MG, title="Missguided Babe Dreams Eau de Parfum 80ml", gender="Women", size="80", price="28.99", qty=5,
     pyr=[("Top", "Bergamot, Pink Pepper, Red Fruits"), ("Heart", "Rose, Orris, Violet"), ("Base", "Patchouli, Amber, Vanilla")],
     family="Chypre · Floral · Sweet", best_for="Date nights, evenings out and weekend plans – autumn and winter especially",
     hook="A sweet, dreamy chypre – juicy red fruits and pink pepper over velvety rose and violet, resting on patchouli and vanilla.",
     opening="Missguided Babe Dreams Eau de Parfum 80ml is a sweet chypre fragrance for women from the fashion brand's Babe collection, made for dreamy, feminine moments. "
             "It opens with sparkling bergamot, a pinch of pink pepper and a juicy red-fruit accord. "
             "The heart turns soft and romantic, with velvety rose framed by powdery orris and violet. "
             "It settles on a cushion of patchouli, rich amber and vanilla, which gives the chypre structure a warm, sweet finish that lives up to the 'dreams' in its name. "
             "As an eau de parfum, it gives good presence for an evening out.",
     love=[("Powdery and pretty", "orris and violet give the rose heart a soft, make-up-bag elegance."),
           ("Sweet but grown-up", "the patchouli-amber base keeps the sweetness polished rather than sugary."),
           ("Statement bottle", "the playful, can-inspired Babe bottle looks great on a dressing table."),
           ("Affordable treat", "a generous 80ml eau de parfum that makes an easy gift for a friend or sister.")],
     faqs=[("What does Babe Dreams smell like?", "Fruity and floral at first, with red fruits and a peppery sparkle, then powdery rose and violet, drying down to a warm, sweet patchouli-vanilla."),
           ("Is Babe Dreams a chypre or a gourmand?", "Retailers describe it as a sweet chypre: the patchouli base gives it a chypre backbone, while the vanilla and amber add a softly sweet, almost gourmand warmth."),
           ("Is it better for day or night?", "It works for both, but its powdery rose and warm base really come alive in the evening and in cooler months.")],
     note="Notes = The Perfume Shop + Superdrug (identical: bergamot, pink pepper, red fruity accord / rose, orris, violet / patchouli, amber, vanilla); Notino agrees (omits red fruits). "
          "'Sweet chypre' = TPS + Superdrug; Notino 'chypre, gourmand, powdery'. Bottle 'shaped like an energy drink tin' = Superdrug. EDP 80ml = TPS + Superdrug + Notino. "
          "Supplier EAN 5056528409998 not found online (Notino images use 5055654034906 – likely older code); please check the box. Parfumo page for this name shows an unrelated woody-smoky pyramid – ignored. "
          "Widely shown as discontinued/unavailable online. Women = supplier + sources." + NSG,
     seo_t="Missguided Babe Dreams Eau de Parfum 80ml – Women's Sweet Chypre",
     seo_d="Shop Missguided Babe Dreams 80ml Eau de Parfum for women. A sweet floral chypre with red fruits, rose, violet and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Powdery"], fr=["Floral", "Rose", "Vanilla"], pname="Babe Dreams Eau de Parfum")

# ---------------------------------------------------------------- 2 Babe Heat EDP 80ml
frag(bc="5056528422591", vendor=MG, title="Missguided Babe Heat Eau de Parfum 80ml", gender="Women", size="80", price="28.99", qty=5,
     pyr=[("Top", "Tequila Sunrise Accord, Coconut, Pear"), ("Heart", "Floral Notes"), ("Base", "Patchouli, Vanilla, Tonka Bean")],
     family="Fruity · Floral · Woody", best_for="Summer holidays, festivals and nights out – spring and summer especially",
     hook="A sunny, party-ready fruity floral – a Tequila Sunrise accord with coconut and pear, warmed by vanilla and tonka.",
     opening="Missguided Babe Heat Eau de Parfum 80ml is a fruity floral fragrance for women, launched in 2023 and made to feel like the start of a hot summer night. "
             "It opens with a cocktail-inspired Tequila Sunrise accord, splashed with creamy coconut and juicy pear. "
             "A bright floral heart keeps it fresh and feminine as it develops. "
             "The dry-down is where the 'heat' comes in: earthy patchouli, swirls of vanilla and tonka bean give the scent a warm, sultry glow on the skin. "
             "As an eau de parfum, it carries comfortably from day into evening.",
     love=[("Holiday in a bottle", "coconut and a cocktail accord bring instant beach-bar energy."),
           ("Warm finish", "vanilla and tonka leave a cosy, sensual trail after the fruit fades."),
           ("Sunset ombre bottle", "a pink-to-orange ombre bottle that matches the mood of the scent."),
           ("Vegan and cruelty-free", "a feel-good choice for gifting to a friend who loves fun, fruity scents.")],
     faqs=[("What is the Tequila Sunrise note in Babe Heat?", "It is a cocktail-inspired accord that gives the opening a juicy, fruity, sunny sparkle – it does not smell boozy, more like a fruity summer drink."),
           ("Does Babe Heat smell of coconut?", "Coconut is part of the opening alongside pear, so there is a creamy, tropical touch, but it blends into florals and a warm vanilla-tonka base rather than dominating."),
           ("When is the best time to wear it?", "It is made for warm weather – holidays, festivals, summer evenings and parties – though the warm base also suits a night out all year.")],
     note="Notes = The Perfume Shop + Card Factory + Notino + TJ Hughes (Tequila Sunrise, coconut, pear / floral notes / patchouli, vanilla, tonka). Fruity floral = TPS + Card Factory; Notino adds woody. "
          "2023 + vegan & cruelty-free = TPS (single source each). Pink/orange ombre bottle = TJ Hughes (single source). EDP 80ml = TPS + Card Factory + TJ Hughes. "
          "Supplier EAN 5056528422591 (also 5056528444661) not found online; Notino images use 5056528405358. Women = supplier + sources." + NSG,
     seo_t="Missguided Babe Heat Eau de Parfum 80ml – Women's Fruity Floral",
     seo_d="Shop Missguided Babe Heat 80ml Eau de Parfum for women. A sunny fruity floral with coconut, pear, vanilla and tonka bean. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="Babe Heat Eau de Parfum")

# ---------------------------------------------------------------- 3 Babe Night EDP 80ml
frag(bc="5055654036849", vendor=MG, title="Missguided Babe Night Eau de Parfum 80ml", gender="Women", size="80", price="29.99", qty=5,
     pyr=[("Top", "Lemon, Orange, Green Apple"), ("Heart", "Orange Blossom, Jasmine, Pink Pepper"), ("Base", "Vanilla, Musk, Cedar, Patchouli")],
     family="Chypre · Floral · Citrus", best_for="Going out after work, weekend nights and parties – all year round",
     hook="A lively day-to-night chypre floral – zesty lemon and green apple, a heady orange blossom heart and a musky vanilla finish.",
     opening="Missguided Babe Night Eau de Parfum 80ml is a chypre floral fragrance for women, created for the girl who works hard all week and lives for the weekend. "
             "It opens fresh and zesty with lemon, orange and crisp green apple. "
             "The heart becomes heady and a little daring, with orange blossom and jasmine sharpened by spicy pink pepper. "
             "As it dries down, musky vanilla, cedar and patchouli add warmth and depth – the point where it shifts from daytime freshness into a seductive evening scent, just as the name promises. "
             "As an eau de parfum, it is made to last through a night out.",
     love=[("Day into night", "the citrus start feels fresh at work, while the musky base is ready for later."),
           ("Daring floral heart", "orange blossom, jasmine and pink pepper give it a confident, flirty edge."),
           ("Easy to love", "bright, sweet and warm in balance, so it suits lots of different tastes."),
           ("Pre-drinks essential", "an 80ml bottle that is easy to keep on the dressing table for every weekend.")],
     faqs=[("What does Babe Night smell like?", "Zesty and fresh to start, with lemon and green apple, then a heady orange-blossom and jasmine heart with a peppery kick, finishing warm with vanilla, musk and woods."),
           ("Is Babe Night only for evenings?", "Not at all. The fresh citrus opening works in the daytime – it was designed to take you from day into the evening."),
           ("How is it different from Babe Power?", "Babe Power is a sweeter fruity floral with candy floss in the base, while Babe Night is a fresher citrus chypre floral with a warmer musk, cedar and patchouli finish.")],
     note="EAN 5055654036849 = Argos 3064902 (Babe Night EDP 80ml) + Notino image code. Notes = Argos + Notino + Superdrug 794507 (identical pyramid). "
          "Chypre floral = Argos + Notino; 'day into evening' = Superdrug + Argos. Stockfile also lists 5056528422546. Launch 2019 = Notino only (left out). Women = supplier + sources." + NSG,
     seo_t="Missguided Babe Night Eau de Parfum 80ml – Women's Chypre Floral",
     seo_d="Shop Missguided Babe Night 80ml Eau de Parfum for women. A day-to-night chypre floral with lemon, orange blossom, jasmine and vanilla. Free UK delivery.",
     of=["Floral", "Citrus", "Musky"], fr=["Floral", "Citrus", "Jasmine", "Vanilla"], pname="Babe Night Eau de Parfum")

# ---------------------------------------------------------------- 4 Babe Oud EDP 80ml
frag(bc="5055654034920", vendor=MG, title="Missguided Babe Oud Eau de Parfum 80ml", gender="Women", size="80", price="31.49", qty=5,
     pyr=[("Top", "Red Fruits, Pink Pepper, Bergamot, Neroli"), ("Heart", "Agarwood (Oud), Saffron, Rose, Jasmine"), ("Base", "Amber, Tonka Bean, Patchouli, Musk")],
     family="Amber · Oriental · Woody", best_for="Evenings, special occasions and winter nights out – autumn and winter especially",
     hook="A rich, exotic take on oud – red fruits and pink pepper, a smoky oud and saffron heart with rose, and a warm amber-tonka base.",
     opening="Missguided Babe Oud Eau de Parfum 80ml is an amber oriental fragrance for women, launched in 2018 as the Babe collection's warmer, more opulent side. "
             "It opens with juicy red fruits and pink pepper, brightened by bergamot and neroli. "
             "At the heart, agarwood – oud – meets saffron, rose and jasmine; this is where the name delivers, the smoky, woody depth of oud softened by florals so it feels feminine rather than heavy. "
             "It dries down on amber, tonka bean, patchouli and musk for a sweet, warm, lingering finish. "
             "As an eau de parfum, it is a long-wearing choice for evenings and occasions.",
     love=[("Oud made easy", "a fruity, floral way into oud that is approachable even if you are new to it."),
           ("Spice and warmth", "saffron and pink pepper add sparkle, while amber and tonka keep it cosy."),
           ("Occasion-ready", "rich enough for weddings, dinners and festive nights out."),
           ("Great-value oud", "an affordable 80ml eau de parfum and a thoughtful gift for lovers of warm scents.")],
     faqs=[("Is Babe Oud a strong fragrance?", "It is one of the richest scents in the Babe range: warm, spicy and woody, so a couple of sprays is usually enough, especially for evenings."),
           ("What does the oud smell like in Babe Oud?", "The oud (agarwood) gives a smoky, woody depth, but it is wrapped in rose, jasmine and red fruits, so it feels sweet and feminine rather than sharp or medicinal."),
           ("When should I wear Babe Oud?", "It shines in autumn and winter and for evenings or special occasions, when its amber-tonka warmth feels most at home.")],
     note="EAN 5055654034920 = Glow Empire (Babe Oud EDP 80ml). Notes = TJ Hughes + FragranceNet (identical full pyramid: red fruits, pink pepper, lemon, neroli, bergamot, orange / agarwood, geranium, rose, black pepper, saffron, jasmine / vetiver, patchouli, musk, cashmere wood, cedar, tonka, amber) – trimmed for the listing. "
          "Glow Empire gives a shorter, different-tiered pyramid (pink pepper, saffron / jasmine, rose / oud, amber, vanilla, tonka) – overlap confirms oud, saffron, rose, jasmine, amber, tonka. "
          "2018 = TJ Hughes + FragranceNet. Amber/oriental = TJ Hughes ('amber'), FragranceNet ('oriental'), Glow Empire ('gourmand-woody'). Women = supplier + sources." + NSG,
     seo_t="Missguided Babe Oud Eau de Parfum 80ml – Women's Amber Oriental",
     seo_d="Shop Missguided Babe Oud 80ml Eau de Parfum for women. A warm amber oriental with red fruits, oud, saffron, rose and tonka. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Woody", "Rose", "Spicy"], pname="Babe Oud Eau de Parfum")

# ---------------------------------------------------------------- 5 Babe Power EDP 80ml  (needs-review: UK recall of 10ml)
frag(bc="5056528422539", vendor=MG, title="Missguided Babe Power Eau de Parfum 80ml", gender="Women", size="80", price="29.99", qty=5,
     pyr=[("Top", "Grapefruit, Sour Cherry, Apple, Pink Pepper"), ("Heart", "Orange Blossom, Peony, Jasmine"), ("Base", "Vanilla, Musk, Candy Floss, Amber")],
     family="Fruity · Floral · Sweet", best_for="Everyday wear, nights out and parties – all year round",
     hook="The scent that started the Babe range – zesty grapefruit and sour cherry, a peony and orange blossom heart, and a candy-floss-sweet finish.",
     opening="Missguided Babe Power Eau de Parfum 80ml is a sweet fruity floral fragrance for women and the brand's debut scent, launched in 2017 to capture strength, confidence and femininity. "
             "It opens with a vibrant splash of grapefruit zest and sour cherry, sharpened with crisp apple and pink pepper. "
             "The heart is softly floral, with orange blossom accented by peony and jasmine. "
             "It dries down to vanilla, creamy musk, playful candy floss and amber, leaving a sweet, confident trail – the 'power' boost the name is all about. "
             "As an eau de parfum, it is made to keep up with a long day and a night out.",
     love=[("Where it all began", "the original Babe fragrance that launched the whole Missguided scent collection."),
           ("Fun and sweet", "candy floss and vanilla give a playful, feel-good finish."),
           ("Drink-can bottle", "the rose-gold, drink-can-inspired bottle is instantly recognisable."),
           ("Vegan and cruelty-free", "a feel-good pick to gift to a friend who loves sweet, fruity scents.")],
     faqs=[("What does Babe Power smell like?", "Juicy and zesty at first, with grapefruit and sour cherry, then soft orange blossom and peony, drying down to a sweet, musky vanilla with a candy-floss twist."),
           ("Is Babe Power very sweet?", "It is on the sweet side thanks to the candy floss and vanilla base, but the grapefruit, sour cherry and pink pepper opening keeps it bright rather than sugary."),
           ("Why is the bottle shaped like a can?", "The Babe range is known for its playful drink-can-inspired bottle, in rose gold for Babe Power – part of the brand's fun, fashion-led style.")],
     note="NEEDS REVIEW – SAFETY: UK OPSS product recall 2605-0070 (18/05/2026, sold by Savers) lists 'Missguided Babe Power EDP 10ml Boxed', barcode 5055654037600, batch 95E2L, for butylphenyl methylpropional (BMHCA/lilial) and/or HICC – both banned in cosmetics. "
          "Our item is the 80ml (EAN 5056528422539), not the recalled barcode, but it is the same fragrance: please check the INCI on the box/batch for butylphenyl methylpropional before activating. "
          "EAN 5056528422539 = Superdrug 734693 (Babe Power EDP 80ml) + The Perfume Shop (also lists 5055654026123). Notes = Superdrug + Notino + Glossybox blog (grapefruit, sour cherry, apple, pink pepper / orange blossom, peony, jasmine / vanilla, musk, candy floss; amber = Superdrug + Notino); "
          "TPS lists a different pyramid (lemon, orange, green apple / orange blossom, jasmine, pink pepper / vanilla, coffee, cedarwood, musk) – not used. 2017 = TPS + Notino; debut scent = Glossybox + Superdrug; drink-can bottle = Superdrug + Glossybox (rose gold = Glossybox); vegan & cruelty-free = Superdrug. Women = supplier + sources.",
     seo_t="Missguided Babe Power Eau de Parfum 80ml – Women's Fruity Floral",
     seo_d="Shop Missguided Babe Power 80ml Eau de Parfum for women. A sweet fruity floral with grapefruit, sour cherry, peony and vanilla. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Gourmand"], fr=["Fruity", "Floral", "Vanilla"], pname="Babe Power Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 Chill Babe EDP 80ml
frag(bc="5055654042932", vendor=MG, title="Missguided Chill Babe Eau de Parfum 80ml", gender="Women", size="80", price="24.49", qty=5,
     pyr=[("Top", "Raspberry, Pear, Sorbet, Citrus"), ("Heart", "Rose, Cyclamen, Jasmine"), ("Base", "Musk, Amber, Patchouli")],
     family="Chypre · Floral · Fruity", best_for="Relaxed weekends, brunch and everyday wear – spring and summer especially",
     hook="A feisty but laid-back floral – raspberry and pear sorbet over sparkling citrus, a rose and cyclamen heart, and a warm musky base.",
     opening="Missguided Chill Babe Eau de Parfum 80ml is a chypre floral fragrance for women with a fresh, fruity personality and an easy-going mood. "
             "It opens with raspberry and pear sorbet over sparkling citrus, cool and juicy like a summer treat. "
             "The heart is a bouquet of rose, cyclamen and jasmine that keeps it soft and pretty. "
             "It settles into a warm, musky base of amber and patchouli, giving the fresh fruit a smooth, relaxed finish that suits the 'chill' in its name. "
             "As an eau de parfum, it is a dependable everyday scent.",
     love=[("Fruity sorbet opening", "raspberry and pear feel cool, juicy and refreshing on the skin."),
           ("Soft, easy florals", "rose, cyclamen and jasmine keep it pretty without being heavy."),
           ("Laid-back everyday scent", "fresh enough for daytime yet warm enough for a casual evening."),
           ("Budget-friendly gift", "an 80ml eau de parfum that is easy to give to a friend who loves fruity florals.")],
     faqs=[("What does Chill Babe smell like?", "Fresh and fruity to begin, like raspberry and pear sorbet with citrus, then softly floral with rose and jasmine, finishing warm and musky with amber and patchouli."),
           ("Is Chill Babe a light scent?", "It is fresh and fruity rather than heavy, which makes it easy for daytime, though the musky amber base gives it more depth than a body mist."),
           ("Who would like Chill Babe?", "Anyone who enjoys juicy fruity florals with a relaxed, playful character – a great everyday choice for spring and summer.")],
     note="EAN 5055654042932 = Argos 4707323 + Galaxus CH (Chill Babe EDP 80ml). Notes = Argos + TJ Hughes (identical: sorbet, citruses, pear, raspberry / rose, cyclamen, jasmine / musk, crystal amber, patchouli); Galaxus agrees. "
          "Chypre floral = Argos + TJ Hughes; Galaxus 'fruity'. Argos also mentions vanilla, incense, white patchouli in prose (single source – left out). Stockfile also lists 5056528422577. Women = supplier + sources." + NSG,
     seo_t="Missguided Chill Babe Eau de Parfum 80ml – Women's Chypre Floral",
     seo_d="Shop Missguided Chill Babe 80ml Eau de Parfum for women. A fruity chypre floral with raspberry, pear, rose, jasmine and amber. Free UK delivery.",
     of=["Floral", "Fruity", "Musky"], fr=["Fruity", "Floral", "Rose", "Jasmine"], pname="Chill Babe Eau de Parfum")

# ---------------------------------------------------------------- 7 Real Babe EDP 80ml (supplier gender Unisex)
frag(bc="5056528402876", vendor=MG, title="Missguided Real Babe Eau de Parfum 80ml", gender="Unisex", size="80", price="29.99", qty=5,
     pyr=[("Top", "Citrus, Pink Pepper, Pineapple"), ("Heart", "Jasmine, Ambrette"), ("Base", "Amber, Musk, Tonka Bean")],
     family="Citrus · Spicy · Musky", best_for="Everyday wear, daytime and casual evenings – all year round",
     hook="A bright, self-love scent – citrus and pink peppercorn bursting into frosted pineapple, with jasmine, ambrette and a dry amber-musk base.",
     opening="Missguided Real Babe Eau de Parfum 80ml is a citrus-spicy fragrance from the Babe collection, created around the idea of self-love and confidence. "
             "It opens with a burst of citrus and pink peppercorn that mingles with frosted pineapple for a sparkling, juicy start. "
             "At the heart, fresh jasmine meets ambrette, a soft, musky seed note that gives the scent a skin-like warmth. "
             "It dries down to a dry amber, musk and tonka base – clean, warm and quietly sensual. "
             "As an eau de parfum, it lasts well through the day.",
     love=[("Juicy and fresh", "frosted pineapple and citrus give an instant feel-good lift."),
           ("Skin-close warmth", "ambrette, musk and tonka leave a soft, comforting trail."),
           ("Easy everyday scent", "bright enough for daytime, warm enough for evenings."),
           ("A self-love gift", "a fun, affordable 80ml eau de parfum to treat yourself or someone else.")],
     faqs=[("What does Real Babe smell like?", "Sparkling and juicy first, with citrus, pink pepper and pineapple, then a soft jasmine and ambrette heart, finishing on a dry, warm amber-musk with tonka."),
           ("What is ambrette?", "Ambrette comes from musk mallow seeds and gives a soft, musky, slightly fruity warmth – here it makes the heart feel smooth and skin-like."),
           ("Is Real Babe unisex?", "We list it as unisex. It is sold mainly as a women's fragrance, but its citrus, pepper and amber-musk character is fresh and easy for anyone to wear.")],
     note="EAN 5056528402876 = Superdrug 807945 (Real Babe EDP 80ml). Notes = Superdrug + Notino + Argos 4228888 (citrus, pink pepper, pineapple / jasmine, ambrette / amber, musk, tonka). "
          "Self-love = Superdrug. Citrus-spicy family = Notino only. Parfumo lists a different men's pyramid – ignored. Argos/Notino use 5055654089456; stockfile also lists 5056528422584. "
          "GENDER: supplier Unisex kept; all retailers market it for women (Superdrug, Notino, Argos)." + NSG,
     seo_t="Missguided Real Babe Eau de Parfum 80ml – Unisex Citrus Spicy",
     seo_d="Shop Missguided Real Babe 80ml Eau de Parfum. A bright citrus-spicy scent with pink pepper, pineapple, jasmine and amber musk. Free UK delivery.",
     of=["Citrus", "Spicy", "Musky"], fr=["Citrus", "Fruity", "Jasmine"], pname="Real Babe Eau de Parfum")

# ---------------------------------------------------------------- 8 Vibe Enhancer Body Mist 290ml (needs-review: no notes)
frag(bc="5055654098137", vendor=MG, title="Missguided Vibe Enhancer Body Mist 290ml", gender="Unisex", size="290", price="18.49", qty=5,
     pyr=[], family="Light · Fresh body mist", best_for="Everyday spritzing, after the gym and quick refreshes – spring and summer especially",
     volume="290ml / 9.8 fl oz", **MIST,
     hook="A big, fun-to-use body mist from Missguided's playful mist collection, made for a light, fresh spritz whenever you need a mood boost.",
     opening="Missguided Vibe Enhancer Body Mist 290ml is an all-over body mist from the Missguided body mist collection, launched in 2018 alongside Boy Tears, Unicorn Dreams and Instant Feels. "
             "The collection was created to give a lighter, fresher way to wear scent than a perfume. "
             "Its name says it all: a quick spray is meant to lift your mood and freshen you up, whether that is after a shower, at the gym or before heading out. "
             "As a body mist it is softer than an eau de parfum, so it is made to be sprayed generously and topped up through the day.",
     love=[("Generous 290ml bottle", "plenty of mist for everyday use and lots of top-ups."),
           ("Light and fresh", "a softer way to wear fragrance that never feels heavy."),
           ("Playful name", "part of the cult Missguided mist range with its fun, cheeky names."),
           ("Stocking filler", "an easy, affordable gift for anyone who loves a body mist.")],
     faqs=[("How do I use Vibe Enhancer Body Mist?", "Spray all over the body from about 20cm after showering or whenever you want to freshen up. Avoid the eyes and broken or irritated skin."),
           ("Will a body mist last as long as a perfume?", "No – a mist is lighter than an eau de parfum, so it gives a softer scent that is best reapplied through the day."),
           ("Can I layer it with a perfume?", "Yes. Many people spray a body mist first and add a perfume on pulse points for a fuller, longer-lasting scent.")],
     note="NEEDS REVIEW: product confirmed only generally – Cosmetics Business (26/01/2018: Missguided Body Mist Collection Boy Tears, Unicorn Dreams, Instant Feels, Vibe Enhancer; £10 each; launch 1 March 2018 at missguided.com, Superdrug, Boots, The Fragrance Shop; 'lighter, fresher scent') + Trend Hunter (same four names) + eBay listing 'Missguided Vibe Enhancer Body Mist 290ml' (UPC 0689721002717, not ours). "
          "Scent notes/family NOT found in any source – description kept general, no notes listed; fragrance labels Fresh only. Supplier EAN 5055654098137 not found online. Supplier gender Unisex kept (range sold to women). Filed under Fragrances with body-mist taxonomy hb-3-2-8-1. Please check the bottle for scent description." + NSG,
     seo_t="Missguided Vibe Enhancer Body Mist 290ml – Unisex Body Mist",
     seo_d="Shop Missguided Vibe Enhancer Body Mist 290ml. A light, fresh all-over body mist from Missguided's playful mist range. Free UK delivery over £40.",
     of=["Fresh"], fr=["Fresh"], pname="Vibe Enhancer Body Mist", status="needs-review")
mist_fix()

# ---------------------------------------------------------------- 9 Weekend Plans Gift Set 3x100ml (needs-review: contents unconfirmed)
frag(bc="5055654096713", vendor=MG, title="Missguided Weekend Plans Body Mist Gift Set 3 x 100ml", gender="Unisex", size="100", price="24.99", qty=5,
     pyr=[], family="Body mist trio", best_for="Gifting, weekends away and handbag top-ups – all year round",
     volume="3 x 100ml / 3 x 3.4 fl oz", **MIST,
     extra_blocks=[("What's Inside", ul(["3 x Missguided body mist, 100ml each"]))],
     hook="A trio of Missguided body mists in a ready-to-give set, sized for weekend bags and quick refreshes on the go.",
     opening="The Missguided Weekend Plans Body Mist Gift Set contains three 100ml body mists, a fun way to try different Missguided scents or swap between them through the week. "
             "Each 100ml bottle is a practical size for a handbag, gym bag or weekend case. "
             "Body mists are lighter than an eau de parfum, so they are made to be sprayed generously all over and topped up whenever you fancy a refresh. "
             "Presented as a set, it makes an easy, ready-wrapped present.",
     love=[("Three mists in one", "switch scents to suit your mood or your plans."),
           ("Travel-friendly size", "100ml bottles that slip into a weekend bag."),
           ("Light, easy wear", "body mists you can spritz all over without overdoing it."),
           ("Ready to gift", "a fun present for birthdays, Christmas or a Secret Santa.")],
     faqs=[("What is in the Weekend Plans gift set?", "Three Missguided body mists, each 100ml. Please check the product photos for the scents included."),
           ("Are 100ml mists allowed in hand luggage?", "Liquids in hand luggage are usually limited to 100ml per container, so each bottle generally fits that limit – always check your airline and airport rules before you fly."),
           ("How should I use the mists?", "Spray over the body from about 20cm after showering or whenever you want a refresh. Avoid the eyes and broken skin.")],
     note="NEEDS REVIEW: no online source found for 'Missguided Weekend Plans' gift set or EAN 5055654096713 (searched name + barcode). Only supplier data used: 3 x 100ml body mist set. Contents/scent names NOT confirmed – description kept general, no notes. "
          "Please check the box for the three scents and ingredients, then update What's Inside. Supplier gender Unisex kept. Filed under Fragrances with body-mist taxonomy hb-3-2-8-1." + NSG,
     seo_t="Missguided Weekend Plans Body Mist Gift Set 3 x 100ml – Gift Set",
     seo_d="Shop the Missguided Weekend Plans Body Mist Gift Set: three 100ml body mists, ideal for gifting and weekend bags. Free UK delivery over £40 at our store.",
     of=["Fresh"], fr=["Fresh"], pname="Weekend Plans Body Mist Gift Set", status="needs-review")
mist_fix()

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d24")
