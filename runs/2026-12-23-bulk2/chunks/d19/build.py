import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
JB = "Jacques Bogart"
SG = " No EU Safety Gate / recall notice seen on any retailer page checked."

def frag(**k):
    k["note"] = k["note"] + SG + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 1 One Man Show 24K Edition EDP 100ml
frag(bc="3355991005976", vendor=JB, title="Jacques Bogart One Man Show 24K Edition Eau de Parfum 100ml", gender="Men", size="100", price="27.49", qty=1,
     pyr=[("Top", "Mandarin, Pink Pepper, Cardamom"), ("Heart", "Rose, Saffron, Geranium"), ("Base", "Oud, Amber, Sandalwood, Cypriol")],
     family="Woody · Amber · Spicy", best_for="Evenings, nights out and special occasions – autumn and winter especially",
     hook="A golden, opulent take on One Man Show – peppery mandarin and saffron-laced rose over a warm bed of oud and sandalwood.",
     opening="Jacques Bogart One Man Show 24K Edition Eau de Parfum 100ml is a rich, amber-woody fragrance for men and a luxurious, gilded chapter in the One Man Show line. "
             "It opens with juicy mandarin sharpened by pink pepper and the aromatic warmth of cardamom. "
             "The heart turns plush and spiced, with rose and geranium threaded through with saffron. "
             "It settles into a deep base of oud, amber, sandalwood and smoky cypriol – this is where the '24K' idea comes alive, in a glowing, resinous finish that feels precious and warm rather than fresh. "
             "As an eau de parfum, it is made for a confident, lasting presence.",
     love=[("Gold-standard warmth", "saffron, amber and oud give the One Man Show signature a richer, more luxurious mood."),
           ("Made for after dark", "a dense, glowing scent that comes into its own at dinners, parties and winter evenings."),
           ("Eau de parfum strength", "a more concentrated format than the original eau de toilette for a fuller trail."),
           ("A striking gift", "an easy present for a man who likes bold, oriental-leaning fragrances.")],
     faqs=[("How is the 24K Edition different from the original One Man Show?", "The original is a classic green, leathery chypre eau de toilette. The 24K Edition is an eau de parfum built around saffron, rose, oud and amber, so it is warmer, sweeter and more opulent."),
           ("Does it contain oud?", "Yes. Oud sits in the base alongside amber, sandalwood and cypriol, giving the drydown its smoky, resinous depth."),
           ("Is it suitable for daytime wear?", "It can be worn by day in cooler weather with a light hand, but its spicy, amber-woody character is at its best in the evening.")],
     note="EAN 3355991005976 = Glow Empire UK (One Man Show 24K Edition EDP 100ml) + Notino UK image path. EDP 100ml men = Notino UK + PerfumeNZ + Glow Empire. "
          "Notes = Notino UK + PerfumeNZ (identical: mandarin/tangerine, pink pepper, cardamom / rose, saffron, geranium(pelargonium) / amber, oud, sandalwood, cypriol(nagarmotha)); "
          "Glow Empire gives a different generic pyramid (lavender, cinnamon, vetiver) – majority used. Amber-woody = Notino; woody/oud = PerfumeNZ. 2022 = Notino + PerfumeNZ (Parfumo has a different 2005 '24K' entry – year left out). Men = supplier + sources.",
     seo_t="Jacques Bogart One Man Show 24K Edition Eau de Parfum 100ml – Men's",
     seo_d="Shop Jacques Bogart One Man Show 24K Edition 100ml Eau de Parfum for men. A warm amber-woody scent with saffron, rose and oud. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Woody", "Spicy", "Rose", "Sandalwood"], pname="One Man Show 24K Edition Eau de Parfum")

# ---------------------------------------------------------------- 2 One Man Show EDT 100ml
frag(bc="3355991000223", vendor=JB, title="Jacques Bogart One Man Show Eau de Toilette 100ml", gender="Men", size="100", price="20.49", qty=5,
     pyr=[("Top", "Artemisia, Galbanum, Basil, Bergamot, Rosewood"), ("Heart", "Nutmeg, Geranium, Jasmine, Rose, Patchouli, Vetiver, Pine Needles"),
          ("Base", "Leather, Sandalwood, Cedar, Oakmoss, Tonka Bean, Vanilla, Amber, Styrax, Castoreum")],
     family="Chypre · Woody · Leather", best_for="Cooler days, evenings and dressed-up occasions – autumn and winter especially",
     hook="A bold, old-school masculine chypre – green artemisia and galbanum, a spiced floral heart and a deep leather-and-oakmoss base.",
     opening="Jacques Bogart One Man Show Eau de Toilette 100ml is the house's signature men's fragrance, a powerful chypre in the classic French tradition. "
             "It opens green and sharp, with bitter artemisia, galbanum and basil lifted by bergamot and the soft woodiness of rosewood. "
             "The heart is aromatic and spicy: nutmeg and geranium with jasmine and rose, grounded by patchouli, vetiver and resinous pine. "
             "The drydown is where it earns its name – a commanding blend of leather, sandalwood, cedar and oakmoss, warmed by tonka, vanilla, amber, styrax and castoreum, that announces itself in a room. "
             "Despite the eau de toilette label, it is a rich, full-bodied scent.",
     love=[("A true classic", "a confident, unapologetically masculine chypre for men who like fragrance with character."),
           ("Big personality", "a complex, layered formula that evolves from green and herbal to warm, smoky leather."),
           ("Generous 100ml bottle", "plenty to wear as a signature scent through the colder months."),
           ("Great value", "a heritage French fragrance at an everyday price – a thoughtful gift for fans of vintage-style scents.")],
     faqs=[("What does One Man Show smell like?", "Green, herbal and spicy at first, then a warm, woody-floral heart, drying down to rich leather, oakmoss and resins – a classic, assertive gentleman's scent."),
           ("Is One Man Show a strong fragrance?", "Yes. It is a dense, full-bodied chypre, so one or two sprays are usually enough."),
           ("Is it a good choice for summer?", "It is at its best in autumn and winter or in the evening; on hot days a lighter touch works better.")],
     note="NEEDS REVIEW (barcode): supplier EAN 3355991000223 not shown on any retailer page found; Notino UK One Man Show EDT 100ml uses 3355991000230 (also in stockfile_barcodes) – please check the pack. "
          "EDT 100ml men = Notino UK + Centrepoint + Debenhams IE titles. Notes = Notino UK + makeup.ie (artemisia/wormwood, galbanum, basil, bergamot, rosewood / nutmeg(musk nut), geranium, jasmine, rose, patchouli, vetiver, pine / leather(skin), sandalwood, cedar, oakmoss, tonka, vanilla, amber(ambergris), styrax, castoreum); "
          "cumin/caraway, carnation/cloves, coconut, labdanum (tier conflict) left out. Chypre = Notino + makeup.ie. Launch 1980 + perfumer Roger Pellegrino only on makeup.ie (FragranceNet says 2019) – left out. Men = supplier + sources.",
     seo_t="Jacques Bogart One Man Show Eau de Toilette 100ml – Men's Chypre",
     seo_d="Shop Jacques Bogart One Man Show 100ml Eau de Toilette for men. A bold, classic chypre with artemisia, leather and oakmoss. Free UK delivery over £40.",
     of=["Woody", "Leather", "Aromatic"], fr=["Woody", "Spicy", "Floral"], pname="One Man Show Eau de Toilette", status="needs-review", **EDT)

# ---------------------------------------------------------------- 3 One Man Show Emerald Edition EDT 100ml
frag(bc="3355991005297", vendor=JB, title="Jacques Bogart One Man Show Emerald Edition Eau de Toilette 100ml", gender="Men", size="100", price="35.99", qty=5,
     pyr=[("Top", "Elemi, Basil, Violet"), ("Heart", "Nutmeg, Tonka Bean, Cedar"), ("Base", "Labdanum, Patchouli, Leather")],
     family="Oriental · Fougère", best_for="Daytime and casual evenings – spring and autumn especially",
     hook="A green, gem-bright twist on One Man Show – resinous elemi, basil and violet over nutmeg, cedar and soft leather.",
     opening="Jacques Bogart One Man Show Emerald Edition Eau de Toilette 100ml is a men's oriental fougère and a fresher, greener special edition of the One Man Show line, introduced in 2018. "
             "It opens with peppery, resinous elemi, crisp basil and cool violet – the green facet that gives the 'Emerald' its name. "
             "Nutmeg adds a warm spice to the heart, rounded by creamy tonka bean and dry cedar. "
             "It finishes on labdanum, patchouli and a supple leather accord, keeping a hint of the One Man Show character beneath the brighter opening. "
             "As an eau de toilette, it is easy to wear from day into evening.",
     love=[("Green and refined", "violet and basil give a fresh, modern lift to a warm, woody-leather base."),
           ("Day-to-night versatile", "polished enough for the office, warm enough for an evening out."),
           ("A special edition", "a collectable variation on the One Man Show line for fans of the original."),
           ("Thoughtful gift", "a smart choice for a man who likes fresh fragrances with a little depth.")],
     faqs=[("What does One Man Show Emerald smell like?", "Fresh and green at first, with resinous elemi, basil and violet, warming into spicy nutmeg and cedar, then a soft leather and patchouli drydown."),
           ("Is it lighter than the original One Man Show?", "Yes. The original is a dense, leathery chypre, while the Emerald Edition is a greener, more modern oriental fougère that feels brighter and easier to wear."),
           ("When is the best time to wear it?", "It suits spring and autumn days and casual evenings, when its green freshness and warm base are both in balance.")],
     note="EAN 3355991005297 = Superdrug UK (One Man Show Emerald Edition 100ml EDT). EDT 100ml men = Superdrug + TJ Hughes + Alshaya. "
          "Notes = TJ Hughes + makeup.uk + Alshaya (elemi(resin), basil, violet / nutmeg(musk nut), tonka, cedar / labdanum, patchouli, leather(skin)); Alshaya lists oud instead of labdanum – majority used. "
          "Oriental fougère = TJ Hughes + makeup.uk + Alshaya. 2018 = TJ Hughes + makeup.uk. Green = Superdrug. Superdrug shows it no longer available online. Men = supplier + sources.",
     seo_t="Jacques Bogart One Man Show Emerald Edition Eau de Toilette 100ml",
     seo_d="Shop Jacques Bogart One Man Show Emerald Edition 100ml Eau de Toilette for men. A green oriental fougère with basil and leather. Free UK delivery over £40.",
     of=["Oriental", "Fougere", "Leather"], fr=["Woody", "Spicy", "Fresh"], pname="One Man Show Emerald Edition Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Bogart Pour Homme EDT 100ml
frag(bc="3355991002074", vendor=JB, title="Jacques Bogart Pour Homme Eau de Toilette 100ml", gender="Men", size="100", price="24.49", qty=5,
     pyr=[("Top", "Lavender, Bergamot"), ("Heart", "Orange Blossom, Lily"), ("Base", "Tonka Bean, Patchouli")],
     family="Aromatic · Floral · Woody", best_for="Everyday wear and relaxed evenings – autumn and winter especially",
     hook="A relaxed, aromatic men's classic – calming lavender and bergamot, a clean orange-blossom heart and a soft tonka finish.",
     opening="Jacques Bogart Pour Homme Eau de Toilette 100ml is an easy-going aromatic fragrance for men, launched in 2004. "
             "It opens with herbal lavender brightened by citrusy bergamot, a familiar barbershop freshness. "
             "The heart is clean and luminous, with orange blossom and lily softening the aromatic start. "
             "It dries down to a gentle, sweet warmth of tonka bean with an earthy touch of patchouli. "
             "As an eau de toilette, it sits close and comfortable rather than loud, making it a dependable everyday scent.",
     love=[("Effortlessly wearable", "a calm, clean lavender-and-tonka profile that never feels overpowering."),
           ("Fresh with warmth", "citrus and white flowers up top, a soft sweet base underneath."),
           ("Everyday signature", "a 100ml bottle made for daily spraying, at work or at the weekend."),
           ("Easy gift", "a safe, crowd-pleasing choice for a man who likes classic, understated fragrances.")],
     faqs=[("What does Bogart Pour Homme smell like?", "Clean and aromatic: lavender and bergamot first, then a soft orange-blossom heart, settling into a sweet, warm tonka finish."),
           ("Is it the same as One Man Show?", "No. One Man Show is a dense, leathery chypre, while Bogart Pour Homme is a lighter, more relaxed aromatic fragrance."),
           ("Is it suitable for the office?", "Yes. Its clean lavender and gentle tonka make it a comfortable, inoffensive choice for work.")],
     note="EAN 3355991002074 = Superdrug UK (Jacques Bogart Pour Homme 100ml EDT Spray). EDT 100ml men = Superdrug + Notino FR + Cosmetify. "
          "Notes = Notino FR + FragranceNet (lavender, bergamot / orange blossom, lily(-of-the-valley per FN) / tonka); patchouli base = Notino FR + Cosmetify; Notino musk/moss/cedar and rose not confirmed – left out. "
          "Aromatic = Notino FR + FragranceNet; woody oriental = Cosmetify. 2004 = Notino FR + FragranceNet (Parfumo's 2016 'Bogart pour Homme' entry is a different limited edition). Autumn/winter = FragranceNet. Men = supplier + sources.",
     seo_t="Jacques Bogart Pour Homme Eau de Toilette 100ml – Men's Aromatic",
     seo_d="Shop Jacques Bogart Pour Homme 100ml Eau de Toilette for men. A relaxed aromatic scent with lavender, orange blossom and tonka. Free UK delivery over £40.",
     of=["Aromatic", "Floral"], fr=["Lavender", "Floral", "Citrus"], pname="Pour Homme Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Silver Scent Aqua EDP 100ml
frag(bc="3355991006003", vendor=JB, title="Jacques Bogart Silver Scent Aqua Eau de Parfum 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=[("Top", "Grapefruit, Marine Notes, Violet Leaf"), ("Heart", "Melon, Orange Blossom"), ("Base", "Suede, Amber, Patchouli")],
     family="Aquatic · Aromatic · Fresh", best_for="Daytime, holidays and warm weather – spring and summer especially",
     hook="A crisp, oceanic Silver Scent – zesty grapefruit and sea air over juicy melon and a smooth suede finish.",
     opening="Jacques Bogart Silver Scent Aqua Eau de Parfum 100ml is a fresh aquatic fragrance for men, created by perfumer Leonardo Lucheze as a watery new chapter in the Silver Scent family. "
             "It opens with bright grapefruit and salty marine notes, sharpened by green violet leaf. "
             "Melon and orange blossom bring a juicy, gently floral heart. "
             "The base softens into suede, amber and patchouli, so the freshness of the 'Aqua' name is carried on a smooth, understated warmth rather than fading away. "
             "As an eau de parfum, it gives the breezy style more staying power than a typical aquatic eau de toilette.",
     love=[("Clean and breezy", "a sea-fresh, citrusy scent that feels instantly refreshing."),
           ("Fresh with substance", "suede and amber give the aquatic opening a soft, grown-up finish."),
           ("Summer-ready", "an easy choice for hot days, holidays and the gym bag."),
           ("Silver Scent, reimagined", "a lighter, watery alternative for fans of the original's warm style.")],
     faqs=[("What does Silver Scent Aqua smell like?", "Fresh and watery: grapefruit and marine notes first, then a juicy melon and orange-blossom heart, drying down to soft suede and amber."),
           ("How is it different from the original Silver Scent?", "The original is a warm, spicy oriental-woody eau de toilette, while Aqua is a cool, aquatic eau de parfum made for warmer days."),
           ("Is it suitable for everyday wear?", "Yes. Its clean, fresh character is easy to wear to work, at the weekend and on holiday.")],
     note="EAN 3355991006003 = Superdrug UK (Silver Scent Aqua EDP 100ml). EDP 100ml men = Superdrug + FragranceNet + scentverdict. "
          "Notes = FragranceNet + scentverdict majority (grapefruit, marine/sea water, violet leaf / melon, orange blossom / suede, amber, patchouli); Superdrug splits tiers differently (melon + orange blossom top, juniper heart, cashmere wood base) and scentverdict adds lavender – left out. "
          "Aquatic = Superdrug + FragranceNet + scentverdict. Perfumer Leonardo Lucheze = Superdrug + scentverdict. Launch year left out (2023 vs 2024). Men = supplier + sources.",
     seo_t="Jacques Bogart Silver Scent Aqua Eau de Parfum 100ml – Men's Aquatic",
     seo_d="Shop Jacques Bogart Silver Scent Aqua 100ml Eau de Parfum for men. A fresh aquatic scent with grapefruit, melon and suede. Free UK delivery over £40.",
     of=["Aquatic", "Aromatic", "Fresh"], fr=["Aquatic", "Fresh", "Citrus"], pname="Silver Scent Aqua Eau de Parfum")

# ---------------------------------------------------------------- 6 Silver Scent EDT 100ml
frag(bc="3355991002319", vendor=JB, title="Jacques Bogart Silver Scent Eau de Toilette 100ml", gender="Men", size="100", price="25.49", qty=5,
     pyr=[("Top", "Orange Blossom, Lemon"), ("Heart", "Lavender, Cardamom, Nutmeg, Rosemary, Coriander"), ("Base", "Lychee, Tonka Bean, Teak Wood, Vetiver")],
     family="Oriental · Woody · Spicy", best_for="Evenings, dates and nights out – autumn and winter especially",
     hook="A warm, spicy men's favourite – lemon and orange blossom, an aromatic spice heart and a sweet tonka-and-teak drydown.",
     opening="Jacques Bogart Silver Scent Eau de Toilette 100ml is an oriental-woody fragrance for men, introduced in 2006 and still one of the house's best-known scents. "
             "It opens with sparkling lemon and orange blossom. "
             "The heart is aromatic and spiced, with lavender, cardamom, nutmeg, rosemary and coriander giving it its distinctive warmth. "
             "The base mixes a fruity hint of lychee with creamy tonka bean, teak wood and earthy vetiver for a sweet, enveloping finish. "
             "It is a rich eau de toilette with a noticeable trail.",
     love=[("Warm and inviting", "spice and tonka make it a cosy, attention-catching scent for cooler evenings."),
           ("A modern classic", "a long-standing Jacques Bogart bestseller with a loyal following."),
           ("Strong, noticeable trail", "a rich eau de toilette that makes its presence felt without needing to reapply constantly."),
           ("Great value gift", "a much-loved men's fragrance at an easy price point.")],
     faqs=[("What does Silver Scent smell like?", "Fresh citrus and orange blossom at first, then a spicy, aromatic heart of lavender and cardamom, finishing sweet and woody with tonka and teak."),
           ("Is Silver Scent good for daytime?", "It can be, in cooler weather, but its warm, spicy character really shines in the evening and on nights out."),
           ("How is it different from Silver Scent Intense?", "Silver Scent Intense adds bitter orange, agarwood and lichen for a deeper, darker, more resinous version of the same spicy aromatic style.")],
     note="EAN 3355991002319 = Notino FR image path (Silver Scent EDT 100ml) – no labelled EAN found. EDT 100ml men = Notino FR + Perfumania + OnBuy/Kaufland titles. "
          "Notes = Notino FR + Perfumania + my-origines (identical: orange blossom, lemon / lavender, cardamom, nutmeg, rosemary, coriander (+geranium Perfumania/my-origines – left out of trimmed list) / lychee, tonka, teak, vetiver); Parfumo gives a different pyramid – not used. "
          "Oriental woody = Notino FR + my-origines + Perfumania (warm & spicy oriental). 2006 = Notino FR + my-origines. Men = supplier + sources.",
     seo_t="Jacques Bogart Silver Scent Eau de Toilette 100ml – Men's Oriental",
     seo_d="Shop Jacques Bogart Silver Scent 100ml Eau de Toilette for men. A warm oriental-woody scent with lemon, cardamom and tonka. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Spicy", "Woody", "Lavender"], pname="Silver Scent Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 7 Silver Scent Infinite Silver EDT 100ml
frag(bc="3355991005846", vendor=JB, title="Jacques Bogart Silver Scent Infinite Silver Eau de Toilette 100ml", gender="Men", size="100", price="26.49", qty=5,
     pyr=[("Top", "Cinnamon, Lemon, Violet Leaf"), ("Heart", "Lavender, Geranium, Orange Blossom, Orris"), ("Base", "Cedar, Patchouli, Vanilla")],
     family="Fougère · Citrus · Woody", best_for="Daytime and everyday wear – spring, autumn and winter",
     hook="A polished, modern fougère – a spark of cinnamon and lemon, a lavender-and-orris heart and a creamy cedar-vanilla base.",
     opening="Jacques Bogart Silver Scent Infinite Silver Eau de Toilette 100ml is a refined fougère for men and one of the more recent additions to the Silver Scent collection. "
             "It opens with an unexpected pairing of warm cinnamon and zesty lemon, freshened by green violet leaf. "
             "Lavender and geranium form the classic fougère heart, softened by orange blossom and powdery orris. "
             "It dries down to cedar, patchouli and vanilla, giving a smooth, lasting warmth that reflects the 'Infinite' in its name. "
             "As an eau de toilette, it is versatile enough to wear every day.",
     love=[("Classic made modern", "a traditional lavender fougère updated with spice, citrus and a soft vanilla finish."),
           ("Elegant and easy", "smart enough for the office, relaxed enough for weekends."),
           ("Three-season wear", "works in spring, autumn and winter."),
           ("A considered gift", "a stylish choice for a man who already loves the Silver Scent range.")],
     faqs=[("What does Infinite Silver smell like?", "Lightly spiced and citrusy at first, then a clean lavender and orris heart, settling on smooth cedar, patchouli and vanilla."),
           ("Is it similar to the original Silver Scent?", "It shares the range's warm, aromatic DNA, but Infinite Silver is a cleaner, more polished fougère, while the original is spicier and sweeter."),
           ("Is it a good office fragrance?", "Yes. Its balanced, refined character makes it a comfortable choice for daytime and work.")],
     note="EAN 3355991005846 = Superdrug UK (Silver Scent Infinite Silver EDT 100ml) + Carrefour UAE product ID + Notino UK image path. EDT 100ml men = Superdrug + Notino UK. "
          "Notes = Superdrug + Notino UK (identical apart from base: frankincense (Superdrug) vs labdanum (Notino) – both left out). Fougère = Superdrug; citrus woody = Notino. "
          "2022 = Superdrug only, so 'recent addition' used; perfumer Maïa Lernout = Notino only – left out. Day wear / spring-autumn-winter = Superdrug. Men = supplier + sources.",
     seo_t="Jacques Bogart Silver Scent Infinite Silver Eau de Toilette 100ml",
     seo_d="Shop Jacques Bogart Silver Scent Infinite Silver 100ml Eau de Toilette for men. A modern fougère with lemon, lavender, vanilla. Free UK delivery over £40.",
     of=["Fougere", "Citrus", "Woody"], fr=["Lavender", "Citrus", "Woody", "Vanilla"], pname="Silver Scent Infinite Silver Eau de Toilette", **EDT)

# ---------------------------------------------------------------- Silver Scent Intense shared facts
SSI_PYR = [("Top", "Orange Blossom, Bitter Orange"), ("Heart", "Lavender, Geranium, Rosemary, Nutmeg, Cardamom, Coriander"),
           ("Base", "Agarwood, Teak Wood, Vetiver, Tonka Bean, Lichen")]
SSI_NOTE = ("Notes = Notino UK + TJ Hughes (200ml) + Carrefour UAE highlights (orange blossom, bitter orange / lavender, geranium, rosemary, nutmeg, cardamom, coriander / agarwood(oud), teak, vetiver, tonka, lichen (oakmoss on TJ Hughes)); "
            "Amalfi/frosted lemon on only TJH/Carrefour, Carrefour's second spec list differs – left out. Oriental fougère = TJ Hughes + Notino (oriental, fougère). 2009 = TJ Hughes only – left out. Men = supplier + sources.")

# ---------------------------------------------------------------- 8 Silver Scent Intense EDT 100ml
frag(bc="3355991003019", vendor=JB, title="Jacques Bogart Silver Scent Intense Eau de Toilette 100ml", gender="Men", size="100", price="26.99", qty=5,
     pyr=SSI_PYR, family="Oriental · Fougère · Woody", best_for="Evenings and special nights out – autumn and winter especially",
     hook="A darker, deeper Silver Scent – bitter orange and orange blossom, a spiced lavender heart and a smoky agarwood base.",
     opening="Jacques Bogart Silver Scent Intense Eau de Toilette 100ml is a richer oriental fougère for men, built on the spicy aromatic signature of the original Silver Scent. "
             "It opens with orange blossom and the sharp, zesty bite of bitter orange. "
             "The heart is a warm aromatic blend of lavender, geranium and rosemary, spiced with nutmeg, cardamom and coriander. "
             "The 'Intense' comes through in the base, where agarwood, teak wood, vetiver, tonka bean and lichen create a smoky, resinous and more lingering trail than the original. "
             "It is a full-bodied eau de toilette made to be noticed.",
     love=[("More depth, more drama", "agarwood and lichen take the Silver Scent style somewhere darker and more seductive."),
           ("Evening-ready", "a confident, warm scent for dinners, dates and winter nights."),
           ("Spiced aromatic heart", "lavender, cardamom and nutmeg give it a rich, classic barbershop warmth."),
           ("Everyday-size bottle", "the 100ml size is easy to keep on the shelf or give as a present.")],
     faqs=[("What does Silver Scent Intense smell like?", "Citrusy and floral at the start, then warm and spicy with lavender and cardamom, finishing dark and woody with agarwood, teak and tonka."),
           ("How is it different from the original Silver Scent?", "It keeps the same spicy aromatic heart but swaps the sweeter lychee finish for a deeper, smokier base of agarwood and lichen."),
           ("When should I wear it?", "It is best in the evening and in cooler months, when its warm, resinous depth really comes through.")],
     note="EAN 3355991003019 = Carrefour UAE product ID + Notino UK image path (Silver Scent Intense EDT 100ml). EDT 100ml men = Notino UK + Carrefour + Catch AU. " + SSI_NOTE,
     seo_t="Jacques Bogart Silver Scent Intense Eau de Toilette 100ml – Men's",
     seo_d="Shop Jacques Bogart Silver Scent Intense 100ml Eau de Toilette for men. A rich oriental fougère with orange, lavender and oud. Free UK delivery over £40.",
     of=["Oriental", "Fougere", "Woody"], fr=["Woody", "Spicy", "Lavender"], pname="Silver Scent Intense Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 9 Silver Scent Intense EDT 200ml
frag(bc="3355991004672", vendor=JB, title="Jacques Bogart Silver Scent Intense Eau de Toilette 200ml", gender="Men", size="200", price="37.49", qty=4,
     pyr=SSI_PYR, family="Oriental · Fougère · Woody", best_for="Cold-weather evenings and occasions – autumn and winter especially",
     hook="The big-bottle Silver Scent Intense – zesty bitter orange, warm spices and a resinous agarwood drydown in a generous 200ml.",
     opening="Jacques Bogart Silver Scent Intense Eau de Toilette 200ml is the large-format edition of this spicy oriental fougère for men, ideal for anyone who wears it as their signature. "
             "Orange blossom and bitter orange give it a bright, slightly bitter citrus start. "
             "Lavender, geranium and rosemary then mingle with nutmeg, cardamom and coriander for a warm, aromatic heart. "
             "Its intensity lies in the drydown – agarwood, teak wood and vetiver over tonka bean and lichen leave a deep, smoky and long-lingering trail. "
             "The 200ml bottle means plenty of wear through the colder months.",
     love=[("Twice the size", "a 200ml bottle for men who reach for it every day – great value per ml."),
           ("Smoky and warm", "agarwood and teak wood give a resinous, masculine finish."),
           ("Spice that lasts", "cardamom, nutmeg and lavender keep the heart rich and inviting."),
           ("Generous gift", "an impressive present for a dedicated Silver Scent fan.")],
     faqs=[("Is the 200ml the same fragrance as the 100ml Silver Scent Intense?", "Yes. It is the same eau de toilette in a larger bottle, so it suits anyone who already knows and loves the scent."),
           ("What are the main notes?", "Bitter orange and orange blossom open it, a spiced lavender heart follows, and agarwood, teak and tonka form the base."),
           ("Is the larger bottle practical for travel?", "Not really – at 200ml it is a home or dressing-table bottle; it is too large for hand luggage.")],
     note="EAN 3355991004672 = Superdrug UK 'Silver Scent Intense 200ml EDT' returned for an exact EAN search (page not readable) + Qogita/eBay result titles – please confirm on pack. EDT 200ml men = TJ Hughes + Superdrug title + Qogita. " + SSI_NOTE,
     seo_t="Jacques Bogart Silver Scent Intense Eau de Toilette 200ml – Men's",
     seo_d="Shop Jacques Bogart Silver Scent Intense 200ml Eau de Toilette for men. A spicy oriental fougère with lavender, oud and tonka. Free UK delivery over £40.",
     of=["Oriental", "Fougere", "Woody"], fr=["Woody", "Spicy", "Lavender"], pname="Silver Scent Intense Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 10 Silver Scent Midnight EDT 100ml
frag(bc="3355991005259", vendor=JB, title="Jacques Bogart Silver Scent Midnight Eau de Toilette 100ml", gender="Men", size="100", price="26.49", qty=5,
     pyr=[("Top", "Cardamom, Grapefruit, Sage"), ("Heart", "Nutmeg, Orange Blossom, Artemisia"), ("Base", "Guaiac Wood, Tonka Bean, Cedar")],
     family="Aromatic · Fougère · Woody", best_for="Evenings and nights out – autumn and winter especially",
     hook="A smooth, after-dark Silver Scent – cardamom, grapefruit and sage over nutmeg and a smoky guaiac wood base.",
     opening="Jacques Bogart Silver Scent Midnight Eau de Toilette 100ml is an aromatic woody fougère for men and the evening-minded member of the Silver Scent family. "
             "It opens with fresh grapefruit, herbal sage and a cool, spicy hint of cardamom. "
             "The heart brings warm nutmeg and orange blossom with the bitter-green edge of artemisia. "
             "It settles on smoky guaiac wood, dry cedar and sweet tonka bean – the darker, softer finish that suits its 'Midnight' name. "
             "As an eau de toilette, it is easy to wear but has enough depth for the evening.",
     love=[("Night-time sophistication", "a smooth, smoky-woody scent designed for evenings out."),
           ("Fresh meets warm", "grapefruit and sage keep it lively while guaiac wood and tonka add depth."),
           ("Easy to wear", "an aromatic fougère that is never too heavy."),
           ("A stylish gift", "a great pick for a man who likes the Silver Scent range but wants something smoother.")],
     faqs=[("What does Silver Scent Midnight smell like?", "Fresh and aromatic at first, with grapefruit, sage and cardamom, turning warm and spicy with nutmeg, then smoky and sweet with guaiac wood and tonka."),
           ("How is Midnight different from Silver Scent Intense?", "Midnight is a fresher, smoother aromatic woody fougère, while Intense is richer and more resinous, with agarwood and lichen in the base."),
           ("Can I wear it during the day?", "Yes, especially in cooler weather – but its smoky woods make it a natural choice for evenings.")],
     note="EAN 3355991005259 = Notino UK image path (Silver Scent Midnight EDT 100ml) – no labelled EAN found. EDT 100ml men = Notino UK + Swedishface + Perfumeforever titles. "
          "Notes = Notino UK + makeup.uk (identical: cardamom, grapefruit, sage / nutmeg(musk nut), orange blossom, artemisia(sagebrush) / guaiac wood, tonka, cedar). "
          "Citrus aromatic woody = Notino; fougère = makeup.uk. Perfumer Pierre-Constantin Guéros = Notino only – left out. 2017 = makeup.uk only – left out. Notino marks it discontinued. Men = supplier + sources.",
     seo_t="Jacques Bogart Silver Scent Midnight Eau de Toilette 100ml – Men's",
     seo_d="Shop Jacques Bogart Silver Scent Midnight 100ml Eau de Toilette for men. An aromatic fougère with grapefruit, sage and tonka. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Woody"], fr=["Woody", "Spicy", "Citrus"], pname="Silver Scent Midnight Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk2/chunks/d19")
