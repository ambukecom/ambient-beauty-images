import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
Z = "Zimaya"

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MB = "Molton Brown"; V300 = "300ml / 10.1 fl oz"
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})

# 1 Zimaya Bouquet Red
FS("6290171073482", Z, "Zimaya Bouquet Red Eau de Parfum 100ml", "Unisex", "100", "25.49", 1,
   [("Top", "Saffron, Jasmine, Musk"), ("Heart", "Amberwood, Ambergris"), ("Base", "Lavender, Cedar, Fir Resin")],
   "Woody · Amber · Spicy", "Evenings and special occasions; autumn and winter",
   "A glowing amber-woody scent where saffron and jasmine melt into ambergris, cedar and fir resin.",
   "Zimaya Bouquet Red Eau de Parfum 100ml is a unisex fragrance from Zimaya, the house created by Afnan. "
   "It opens with a warm shimmer of saffron and jasmine wrapped in soft musk. The heart turns radiant and mineral-sweet with amberwood and ambergris, "
   "and the dry-down settles into a resinous base of cedar and fir balsam with a herbal touch of lavender – a polished, luminous trail that feels far richer than its price.",
   [("Radiant warmth", "saffron and ambergris give it a glowing, almost burnished quality on skin."),
    ("Evening confidence", "rich enough for dinners and nights out, especially in cooler months."),
    ("Made to share", "a balanced unisex blend of spice, amber and woods."),
    ("Striking red bottle", "a bold, jewel-toned design that makes a memorable gift.")],
   [("What does Bouquet Red smell like?", "Warm and luminous – saffron and jasmine first, then a sweet, airy amber glow, settling on resinous cedar and fir with a hint of lavender."),
    ("Is it like Baccarat Rouge 540?", "Some retailers describe it as being in the same saffron, jasmine and amberwood style. Zimaya does not present it as a copy, so think of it as a similar mood at a very different price."),
    ("Is Bouquet Red for men or women?", "It is sold as unisex. One retailer lists it for women, but its spicy amber-wood character suits anyone.")],
   "Pyramid agreed by FragranceNet + Notino FR (Anabis UK, EAN 6290171073482 match, agrees on saffron, jasmine, amberwood, ambergris, cedar, fir resin). Woody (Anabis); aromatic woody (Notino). Supplier Unisex kept – FragranceNet/Anabis unisex, Notino FR lists it for women. Baccarat Rouge comparison = FragranceNet description only (worded as retailer comparison)." + AW,
   "Zimaya Bouquet Red Eau de Parfum 100ml – Unisex Amber Woody",
   "Shop Zimaya Bouquet Red 100ml Eau de Parfum, unisex. A radiant amber woody scent with saffron, jasmine, ambergris and cedar. Free UK delivery over £40.",
   ["Woody", "Oriental", "Spicy"], ["Woody", "Spicy", "Jasmine"], "Bouquet Red", **EDP)

# 2 Zimaya Brave Heart
FS("6290171071037", Z, "Zimaya Brave Heart Eau de Parfum 100ml", "Men", "100", "26.49", 1,
   [("Top", "Bergamot, Black Pepper, Cardamom"), ("Heart", "Sage, Leather, Cedarwood"), ("Base", "Amber, Musk, Sandalwood, Vanilla")],
   "Woody · Spicy · Leather", "Day to evening; autumn and winter",
   "A warm, spicy leather scent: peppery cardamom and bergamot over sage, cedar and smooth vanilla-amber.",
   "Zimaya Brave Heart Eau de Parfum 100ml is a men's fragrance from Zimaya by Afnan. "
   "It opens fresh and lively, with bergamot sharpened by black pepper and aromatic cardamom. The heart is earthier and more rugged – herbal sage, dry cedarwood and a supple leather accord – "
   "before the scent softens into a sensual base of amber, musk, creamy sandalwood and a touch of vanilla that rounds off the spice with quiet warmth.",
   [("Bold but wearable", "the spice and leather feel confident without being overpowering."),
    ("Day-to-night versatility", "fresh enough for daytime, warm enough for the evening."),
    ("Smooth finish", "vanilla and sandalwood take the edge off the leather as it dries down."),
    ("A gift with character", "a good choice for someone who likes spicy, woody scents.")],
   [("What does Brave Heart smell like?", "Fresh and peppery at first, then herbal and leathery with dry cedar, finishing warm and smooth with amber, sandalwood and a hint of vanilla."),
    ("Is it a good autumn and winter fragrance?", "Yes. Its spice, leather and amber come alive in cooler weather, though the bright bergamot opening keeps it easy to wear on milder days too."),
    ("Can women wear Brave Heart?", "It is presented as a men's fragrance, but some retailers list it as unisex – anyone who enjoys spicy leather scents can wear it.")],
   "Pyramid agreed by FragranceNet + Anabis UK (EAN 6290171071037 match); FragranceX describes citrus, cardamom, woods (consistent). Woody Oriental / spicy (FragranceX). Supplier gender Men kept – FragranceNet text says for men; FragranceNet tag and FragranceX say unisex." + AW,
   "Zimaya Brave Heart Eau de Parfum 100ml – Men's Spicy Leather",
   "Shop Zimaya Brave Heart 100ml Eau de Parfum for men. A warm spicy leather fragrance with black pepper, cardamom, sage, cedar and soft vanilla.",
   ["Woody", "Spicy", "Leather"], ["Spicy", "Woody", "Vanilla"], "Brave Heart", **EDP)

# 3 Zimaya Charisma Pour Homme (base unconfirmed)
FS("6290171074908", Z, "Zimaya Charisma Pour Homme Eau de Parfum 100ml", "Men", "100", "26.49", 1,
   [("Top", "Lavender, Mint"), ("Heart", "Benzoin, Vanilla")],
   "Aromatic · Gourmand · Sweet", "Evenings, dates and cooler months",
   "A sweet aromatic scent where cool lavender and mint melt into creamy benzoin and vanilla.",
   "Zimaya Charisma Pour Homme Eau de Parfum 100ml is a men's fragrance from Zimaya by Afnan, launched in 2024. "
   "It opens crisp and aromatic, with classic lavender lifted by a cool breath of mint. As it settles, the heart turns soft and gourmand: resinous benzoin and smooth vanilla "
   "give the freshness a warm, slightly sweet glow, so the scent moves from barbershop-clean to cosy and inviting – the easy-going magnetism its name suggests.",
   [("Fresh meets sweet", "the lavender-mint opening keeps the vanilla from ever feeling heavy."),
    ("Made for close moments", "a warm, approachable trail that suits dates and evenings out."),
    ("Modern classic", "a familiar lavender-vanilla pairing given a cool minty twist."),
    ("Easy present", "a crowd-pleasing style that is simple to gift.")],
   [("What does Charisma Pour Homme smell like?", "Like fresh lavender and a hint of mint, warming into smooth, creamy vanilla and soft resin – clean at first, then cosy and lightly sweet."),
    ("Is it suitable for the office?", "Yes, with a light hand. The fresh lavender opening is office-friendly, and one or two sprays keep the sweeter vanilla heart discreet."),
    ("When is the best time to wear it?", "It is at its best in the evening and in autumn and winter, when its vanilla-benzoin warmth really shows.")],
   "NEEDS REVIEW: notes conflict between sources. Top lavender + mint and heart benzoin + vanilla agreed by Parfumo + Carrefour UAE (URL contains EAN 6290171074908); base not confirmed (Parfumo: honey, musk, tobacco, tonka; FilledWithBarakah: lavender / tonka / benzoin) – only agreed tiers shown. 2024 + men (Parfumo). EDP 100ml (FilledWithBarakah, Carrefour)." + AW,
   "Zimaya Charisma Pour Homme Eau de Parfum 100ml – Men's Aromatic",
   "Shop Zimaya Charisma Pour Homme 100ml Eau de Parfum for men. A sweet aromatic fragrance of lavender and mint warming into benzoin and vanilla.",
   ["Aromatic", "Gourmand"], ["Lavender", "Vanilla"], "Charisma Pour Homme", status="needs-review", **EDP)

# 4 Zimaya Cult
FS("6290171074465", Z, "Zimaya Cult Eau de Parfum 100ml", "Unisex", "100", "24.99", 1,
   [("Top", "Pineapple, Iris, Wild Lavender"), ("Heart", "Apple, Coconut, Woody Notes"), ("Base", "Amber, Sandalwood, Tonka Bean")],
   "Fruity · Woody · Fresh", "Daytime and summer evenings; spring and summer",
   "A juicy, playful fruity-woody scent with pineapple, apple and creamy coconut over sandalwood.",
   "Zimaya Cult Eau de Parfum 100ml is a unisex fragrance from Zimaya by Afnan. "
   "It opens fresh and sunny with ripe pineapple, softened by powdery iris and a herbal hint of wild lavender. The heart brings crisp apple and creamy coconut on a bed of woods, "
   "and the dry-down turns smooth and warm with amber, sandalwood and almond-sweet tonka – sophisticated yet playful, as bright as a holiday cocktail but grounded enough to wear every day.",
   [("Holiday mood in a bottle", "pineapple and coconut bring an instant sunny lift."),
    ("Not just sweet", "iris, lavender and woods keep the fruit polished and grown-up."),
    ("Shareable", "a unisex blend that suits anyone who likes fresh, fruity scents."),
    ("Easy everyday wear", "light enough for daytime, creamy enough to last into the evening.")],
   [("What does Zimaya Cult smell like?", "Bright and juicy: fresh pineapple and crisp apple, a soft creamy coconut heart, then a smooth, gently sweet finish of sandalwood, amber and tonka."),
    ("Is Cult a summer fragrance?", "It shines in spring and summer and on holiday, but the creamy woody base means it also works on milder autumn days."),
    ("Is it unisex?", "Yes. It is sold as unisex, and the fruity-woody balance suits men and women alike.")],
   "Pyramid agreed by Triple Traders (UPC 6290171074465 match) + Cosmetify. Fruity, woody, fresh, sweet (Cosmetify). Unisex (supplier, Cosmetify). Parfumo 'Cult' (2020) lists different notes (bergamot, fig milk, ginger, gaiac) – likely an older release, ignored." + AW,
   "Zimaya Cult Eau de Parfum 100ml – Unisex Fruity Woody Fragrance",
   "Shop Zimaya Cult 100ml Eau de Parfum, unisex. A juicy fruity woody scent with pineapple, apple, creamy coconut and sandalwood. Free UK delivery over £40.",
   ["Fruity", "Woody", "Fresh"], ["Fruity", "Woody", "Sandalwood"], "Cult", **EDP)

# 5 Zimaya Impulse Oud
FS("6290171073499", Z, "Zimaya Impulse Oud Eau de Parfum 100ml", "Men", "100", "23.99", 1,
   [("Top", "Rose, Vanilla, Violet"), ("Heart", "Oud, Benzoin, Rose"), ("Base", "Amber, Musk, Woody Notes")],
   "Woody · Floral · Oriental", "Evenings and special occasions; autumn and winter",
   "A smooth rose-oud scent with violet and vanilla on top and a warm amber-musk trail.",
   "Zimaya Impulse Oud Eau de Parfum 100ml is a men's fragrance from Zimaya by Afnan. "
   "It opens soft and subtly sweet, with rose and powdery violet brushed with vanilla. In the heart the oud arrives – woody and slightly smoky – "
   "wrapped in more rose and the resinous warmth of benzoin, so it reads as a smooth, velvety oud rather than a harsh one. The dry-down settles into amber, musk and woods that linger warmly on skin and clothes.",
   [("Oud made approachable", "rose, violet and vanilla soften the oud for an elegant, easy-to-wear take."),
    ("Rich evening presence", "a warm amber-musk trail suited to dinners and celebrations."),
    ("Classic pairing", "rose and oud, the signature duo of Middle Eastern perfumery."),
    ("Great value", "a 100ml Eau de Parfum that feels far more luxurious than its price.")],
   [("What does Impulse Oud smell like?", "Like a velvety rose and violet bouquet with a touch of vanilla, deepening into smooth woody oud and resin, and finishing on warm amber and musk."),
    ("Is the oud strong?", "No. The oud sits in the heart, rounded off by rose, benzoin and vanilla, so it feels smooth and polished – a good starting point if you are new to oud."),
    ("Can women wear Impulse Oud?", "We list it as a men's fragrance, but most retailers sell it as unisex, and its rose and violet notes suit anyone who loves oud.")],
   "Pyramid agreed by Notino FR, Lyko and Beautyhouse (FragranceNet description matches; 'Bulgarian rose' origin left out). Perfume.com and Parfumo list different arrangements – ignored. Oriental woody (Notino FR). Supplier gender Men kept – Notino/Lyko/Beautyhouse/Perfume.com say unisex; FragranceNet text 'for men'. EAN 6290171073499 not shown on any page (name/size match)." + AW,
   "Zimaya Impulse Oud Eau de Parfum 100ml – Men's Rose Oud Fragrance",
   "Shop Zimaya Impulse Oud 100ml Eau de Parfum for men. A smooth rose oud fragrance with violet, vanilla, benzoin and warm amber. Free UK delivery over £40.",
   ["Woody", "Floral", "Oriental"], ["Rose", "Woody", "Oriental"], "Impulse Oud", **EDP)

# 6 Zimaya Noor Jazz
FS("6290171074458", Z, "Zimaya Noor Jazz Eau de Parfum 100ml", "Unisex", "100", "29.49", 1,
   [("Top", "Saffron, Jasmine, Amberwood"), ("Heart", "Orange Blossom, Ambergris, Cedar"), ("Base", "Musk, Woody Notes")],
   "Floral · Amber · Woody", "Evenings out and special occasions; all year round",
   "A luminous, sultry floral-amber scent of saffron, jasmine and orange blossom over soft musk.",
   "Zimaya Noor Jazz Eau de Parfum 100ml is a unisex fragrance from Zimaya by Afnan – 'noor' means light, and the scent has a glowing quality to match. "
   "It opens with saffron and jasmine lifted by the airy sweetness of amberwood. The heart is bright and slightly salty, with orange blossom and ambergris over dry cedar, "
   "and the dry-down melts into smooth musk and soft woods that leave a warm, radiant trail.",
   [("Glowing floral warmth", "jasmine and orange blossom shine through a warm amber haze."),
    ("A touch of the unexpected", "ambergris adds a subtle salty, skin-like nuance."),
    ("Evening-ready", "sultry enough for nights out, refined enough for special occasions."),
    ("Unisex appeal", "floral, amber and woods balanced for anyone to wear.")],
   [("What does Noor Jazz smell like?", "Warm and radiant: saffron and jasmine at first, then bright orange blossom with a slightly salty amber glow, settling on soft musk and woods."),
    ("Is it a floral fragrance?", "It is a floral amber – jasmine and orange blossom are clearly there, but saffron, ambergris and woods make it warm and sultry rather than light and powdery."),
    ("Who would Noor Jazz suit as a gift?", "Anyone who enjoys glowing amber scents with a floral heart. It is unisex, so it works for him or her.")],
   "EAN 6290171074458 matched on Superdrug (EDP 100ml, unisex). Pyramid agreed by FilledWithBarakah + FragranceNet; Superdrug description lists the same notes. Oriental-floral (Superdrug); woody warm spicy (FragranceNet). Unisex (Superdrug, FragranceNet, supplier). 'Noor' = light (general Arabic meaning)." + AW,
   "Zimaya Noor Jazz Eau de Parfum 100ml – Unisex Floral Amber",
   "Shop Zimaya Noor Jazz 100ml Eau de Parfum, unisex. A glowing floral amber scent with saffron, jasmine, orange blossom and musk. Free UK delivery over £40.",
   ["Floral", "Oriental", "Woody"], ["Floral", "Jasmine", "Woody"], "Noor Jazz", **EDP)

# 7 Zimaya Noor Oud
FS("6290171073642", Z, "Zimaya Noor Oud Eau de Parfum 100ml", "Unisex", "100", "26.99", 1,
   [("Top", "Saffron, Rose"), ("Heart", "Agarwood (Oud), Rose"), ("Base", "Praline, Vanilla, Amber")],
   "Oriental · Woody · Gourmand", "Evenings and cold weather; autumn and winter",
   "A sweet, glowing rose-oud scent with saffron on top and a praline-vanilla finish.",
   "Zimaya Noor Oud Eau de Parfum 100ml is a unisex fragrance from Zimaya by Afnan. "
   "It opens with spicy saffron and a rich rose. In the heart, agarwood (oud) brings a woody, resinous depth, softened by more rose so it stays smooth, "
   "and the dry-down turns indulgent with praline, vanilla and amber – a sweet, gourmand glow that delivers the 'light' of its name around a warm oud core.",
   [("Oud with a sweet side", "praline and vanilla make the oud feel cosy rather than smoky."),
    ("Rose and saffron richness", "a classic Middle Eastern pairing that feels luxurious."),
    ("Cold-weather comfort", "warm and enveloping on chilly evenings."),
    ("Shareable luxury", "unisex and a lovely gift for anyone who likes sweet oud.")],
   [("What does Noor Oud smell like?", "Spicy saffron and lush rose at first, then smooth woody oud, finishing on sweet praline, vanilla and amber – like rose and oud dipped in caramel."),
    ("Is Noor Oud too sweet?", "It is on the sweeter side thanks to praline and vanilla, but the saffron, rose and oud give it depth, so it reads as rich and warm rather than sugary."),
    ("Is it for men or women?", "It is sold as unisex. Some retailers describe it for men, but the rose and gourmand base suit anyone.")],
   "Pyramid agreed by Notino UK + FragranceNet (Justmylook agrees). Oriental woody gourmand (Notino). Supplier Unisex kept – Notino unisex; FragranceNet text says for men. Justmylook 'inspired by Shaghaf Oud' = single source, not used. EAN 6290171073642 not shown on any page (name/size match)." + AW,
   "Zimaya Noor Oud Eau de Parfum 100ml – Unisex Sweet Oud Fragrance",
   "Shop Zimaya Noor Oud 100ml Eau de Parfum, unisex. A sweet oriental oud with saffron, rose, agarwood, praline and vanilla. Free UK delivery over £40.",
   ["Oriental", "Woody", "Gourmand"], ["Rose", "Vanilla", "Woody"], "Noor Oud", **EDP)

# 8 Zimaya Oud Is Great (Extrait)
FS("6290171070269", Z, "Zimaya Oud Is Great Extrait de Parfum 100ml", "Unisex", "100", "26.49", 1,
   [("Top", "Saffron, Nutmeg, Lavender"), ("Heart", "Agarwood (Oud)"), ("Base", "Patchouli, Musk")],
   "Woody · Oriental · Spicy", "Evenings and cooler months; autumn and winter",
   "A bold, smoky oud scent where saffron, nutmeg and lavender lead into deep agarwood and patchouli.",
   "Zimaya Oud Is Great Extrait de Parfum 100ml is a unisex fragrance from Zimaya by Afnan, and it lives up to its name with oud firmly at its centre. "
   "It opens spicy and aromatic, with saffron and nutmeg brightened by lavender. The heart is pure agarwood – dark, woody and resinous – "
   "and the dry-down grounds it in earthy patchouli and soft musk, giving a smoky, lingering trail that suits those who want their oud to be noticed.",
   [("Oud-forward", "a true oud lover's scent, with agarwood as the star rather than a background note."),
    ("Extrait strength", "a concentrated formula – one or two sprays are plenty."),
    ("Cold-weather companion", "smoky and resinous, it is at its best on cooler evenings."),
    ("For everyone", "unisex, for any oud lover.")],
   [("What does Oud Is Great smell like?", "Spicy and aromatic at first with saffron, nutmeg and lavender, then deep, smoky agarwood, settling into earthy patchouli and soft musk."),
    ("Is it suitable for oud beginners?", "It is a bold, oud-forward fragrance, so newcomers may prefer a single spray at first. If you already love oud, it delivers exactly what the name promises."),
    ("When should I wear it?", "It suits evenings, special occasions and autumn and winter days, when its smoky warmth can really unfold.")],
   "Concentration: Extrait de Parfum per McGrocer (EAN 6290171070269 match), myperfumeshop title and the plan/supplier product name; supplier form column says EDP and Notino URL says EDP (page failed) – Extrait used. Pyramid agreed by McGrocer + myperfumeshop.com.au. Woody & Oriental (myperfumeshop); amber woody (McGrocer). Unisex (both, supplier). Parfumo lists a different fruity-floral pyramid – ignored." + AW,
   "Zimaya Oud Is Great Extrait de Parfum 100ml – Unisex Woody Oud",
   "Shop Zimaya Oud Is Great 100ml Extrait de Parfum, unisex. A bold, smoky oud fragrance with saffron, nutmeg, lavender, agarwood and earthy patchouli.",
   ["Woody", "Oriental", "Spicy"], ["Woody", "Spicy", "Oriental"], "Oud Is Great", **EXT)

# 9 Molton Brown Pink Pepperpod Nourishing Body Lotion
item("5030805003000", "Molton Brown Pink Pepperpod Nourishing Body Lotion 300ml", MB, "Women", "30.49", 2,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Women", "Bath & Body", "Body Lotion", "Pink Pepperpod", "Moisturising", "Spicy"],
     ("Molton Brown Pink Pepperpod Body Lotion 300ml – Spicy Body Lotion",
      "Shop Molton Brown Pink Pepperpod Nourishing Body Lotion 300ml. A shea butter body lotion with a warm scent of pink pepper, ginger and patchouli."),
     "A velvety body lotion with a warming, spicy scent of pink pepper, ginger and patchouli.",
     "Molton Brown Pink Pepperpod Nourishing Body Lotion 300ml is a women's body lotion from the London brand Molton Brown, now also sold as Fiery Pink Pepper. "
     "Its fast-absorbing, velvety texture is enriched with shea butter to give lasting hydration and leave skin soft and smooth, "
     "while the fragrance opens with zesty pink pepper and tangerine, warms through nutmeg and ginger, and settles on patchouli and cedarwood for a spicy, lingering scent on the skin.",
     [notes(("Top", "Pink Pepper, Tangerine, Elemi"), ("Heart", "Nutmeg, Ginger, Jasmine"), ("Base", "Patchouli, Cedarwood, Oakmoss")),
      keys(("Shea butter", "nourishes and softens dry skin"),
           ("Castor seed and crambe seed oils", "help skin feel supple and smooth"),
           ("Glycerin and sodium hyaluronate", "help skin hold on to moisture")),
      how("Apply after a bath or shower.",
          "Massage into the skin in circular motions until absorbed.",
          "Layer with the matching Pink Pepper body wash for a longer-lasting scent.")],
     [("Brand", MB), ("Product Name", "Pink Pepperpod Nourishing Body Lotion"), ("Product Type", "Body lotion (bottle)"),
      ("Volume", V300), ("Gender", "Women"), ("Skin Type", "All skin types, especially dry"), ("Fragrance Family", "Spicy · Woody"),
      ("Best For", "After the bath or shower; autumn and winter")],
     [("Warming scent", "pink pepper and ginger leave skin with a cosy, spicy glow."),
      ("Soft, hydrated skin", "shea butter and plant oils keep skin comfortable all day."),
      ("Absorbs quickly", "a velvety texture that sinks in without stickiness."),
      ("Luxury gift", "a generous 300ml bottle from a much-loved British brand.")],
     [("What does Pink Pepperpod smell like?", "Spicy and warming – fizzy pink pepper and tangerine, then nutmeg and ginger, drying down to earthy patchouli and cedar."),
      ("Is it suitable for dry skin?", "Yes. It is made to moisturise, with shea butter, plant oils and glycerin; John Lewis lists it for all skin types, including dry and sensitive."),
      ("Is Pink Pepperpod the same as Fiery Pink Pepper?", "Yes, Molton Brown now sells this scent as Fiery Pink Pepper; retailers list the 300ml lotion under both names.")],
     "done",
     "EAN 5030805003000 matched on Superdrug (now titled Fiery Pink Pepper Body Lotion 300ml). Pyramid agreed by John Lewis + Lookfantastic. Shea butter, castor/crambe oils, glycerin, sodium hyaluronate: Superdrug INCI + Lookfantastic. Directions: Superdrug + Lookfantastic. Skin types: John Lewis. Supplier gender Women kept; retailers state no gender.")

# 10 Molton Brown Sunlit Clementine & Vetiver Body Lotion (EAN not found)
item("5030805024036", "Molton Brown Sunlit Clementine & Vetiver Body Lotion 300ml", MB, "Unisex", "30.49", 2,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Unisex", "Bath & Body", "Body Lotion", "Sunlit Clementine & Vetiver", "Moisturising", "Citrus"],
     ("Molton Brown Sunlit Clementine & Vetiver Body Lotion 300ml",
      "Shop Molton Brown Sunlit Clementine & Vetiver Body Lotion 300ml. A hydrating vegan body lotion with zesty clementine, fig leaf and Bourbon vetiver."),
     "A sunny, zesty body lotion where ripe clementine meets green fig leaf and earthy vetiver.",
     "Molton Brown Sunlit Clementine & Vetiver Body Lotion 300ml is a unisex body lotion from the London brand Molton Brown. "
     "Its hydrating, 100% vegan formula with shea butter, plant oils and glycerin is made for after the shower, leaving skin soft and comfortable, "
     "while the scent bursts open with ripe clementine, turns green and fresh with fig leaves, and settles on smooth, earthy vetiver – like a Mediterranean afternoon in the sun.",
     [notes(("Signature notes", "Clementine, Fig Leaf, Vetiver")),
      keys(("Shea butter", "nourishes and softens skin"),
           ("Crambe seed and castor seed oils", "help leave skin supple"),
           ("Glycerin and sodium hyaluronate", "help skin hold on to moisture")),
      how("Smooth over skin after showering or bathing.",
          "Massage in until fully absorbed.",
          "Pair with the matching Sunlit Clementine & Vetiver fragrance or body wash to layer the scent.")],
     [("Brand", MB), ("Product Name", "Sunlit Clementine & Vetiver Body Lotion"), ("Product Type", "Body lotion (bottle)"),
      ("Volume", V300), ("Gender", "Unisex"), ("Use On", "Body, after showering or bathing"), ("Fragrance Family", "Citrus · Green · Woody"),
      ("Best For", "Post-shower ritual; spring and summer")],
     [("Instant sunshine", "zesty clementine brings a bright, uplifting lift to your routine."),
      ("Fresh but grounded", "green fig leaf and vetiver keep the citrus from feeling fleeting."),
      ("Vegan formula", "100% vegan, cruelty-free and paraben-free."),
      ("For everyone", "a unisex citrus scent that the whole household can share.")],
     [("What does Sunlit Clementine & Vetiver smell like?", "Juicy and bright – ripe clementine first, then green fig leaves, finishing on smooth, slightly smoky vetiver."),
      ("Is it vegan?", "Yes. Molton Brown's retailers describe the formula as 100% vegan, cruelty-free and free from parabens."),
      ("Does it match the Sunlit Clementine & Vetiver fragrance?", "Yes, it shares the same scent, so it is ideal for layering under the matching eau de toilette for a longer-lasting citrus trail.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 5030805024036 not found online (John Lewis, Lookfantastic, Sephora UK show none) – please check the box barcode. Notes clementine, fig leaf, vetiver: John Lewis + Sephora UK (mandarin, lime, hazelnut, moss in Lookfantastic/Sephora summaries only – left out). Ingredients: Lookfantastic + Sephora UK. Vegan/cruelty-free/paraben-free: John Lewis + Sephora. Skin type not stated by retailers (left out). Unisex (supplier).")

write_outputs(".")
