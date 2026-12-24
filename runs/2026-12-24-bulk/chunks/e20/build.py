import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
RL, RP = "Ralph Lauren", "Replay"

# ---------------------------------------------------------------- 1 Polo Red Gift Set 75ml EDT + 50ml Hair & Body Wash
frag(bc="3605972888365", vendor=RL, title="Ralph Lauren Polo Red Eau de Toilette 75ml Gift Set with Hair and Body Wash", gender="Men", size="75", price="63.49", qty=5,
     pyr=[("Top", "Red Grapefruit, Cedrat, Lemon, Cranberry"), ("Heart", "Red Saffron, Lavandin, Clary Sage"), ("Base", "Redwood, Amber Woods, Coffee")],
     family="Woody · Spicy · Citrus", best_for="Nights out, weekends and confident everyday wear – autumn and winter especially, and Christmas or birthday gifting",
     hook="A fiery, fast-paced men's scent – sparkling red grapefruit, hot red saffron and a deep redwood finish – paired with a matching hair and body wash.",
     opening="The Ralph Lauren Polo Red Gift Set for men pairs a 75ml Polo Red Eau de Toilette spray with a 50ml Polo Red hair and body wash, the fragrance Ralph Lauren created around the thrill of driving and his own classic car collection. "
             "The scent bursts open with juicy red grapefruit, cedrat and lemon, sharpened by a tart cranberry accord. "
             "As it warms on the skin, a fiery red saffron heart comes through, cooled by aromatic lavandin and clary sage. "
             "It drives home on a warm, smooth base of redwood, ambery woods and a roasted coffee accord – the 'red' energy of the name carried from the first spray to the dry down. "
             "Starting with the hair and body wash in the shower is an easy way to layer the scent.",
     extra_blocks=[("What's Inside", ul(["Ralph Lauren Polo Red Eau de Toilette spray, 75ml",
                                         "Ralph Lauren Polo Red hair and body wash, 50ml"]))],
     love=[("Built for speed", "inspired by Ralph Lauren's classic cars, with a bold, adrenaline-charged character."),
           ("Layer it up", "the hair and body wash shares the same scent, so the fragrance starts in the shower."),
           ("The iconic red bottle", "the glossy red flacon with the Polo Pony logo looks striking on any shelf."),
           ("A gift that's ready to go", "a two-piece set that is easy to give for Christmas, birthdays or Father's Day.")],
     faqs=[("What is in the Polo Red Gift Set?", "A 75ml Polo Red Eau de Toilette spray and a 50ml Polo Red hair and body wash."),
           ("What is Polo Red like to wear?", "Bright and zesty at first, with grapefruit and cranberry, then warm and spicy as the saffron comes through, settling into a smooth woody finish with a hint of coffee."),
           ("Is Polo Red the same as Polo Red Parfum or Polo Red Intense?", "No. This set contains the original Polo Red Eau de Toilette from 2013. Polo Red Parfum and Polo Red Intense are separate, richer versions of the fragrance.")],
     note="EAN 3605972888365 = Galaxus CH (Polo Red EDT 75ml Gift Set 2023). Contents 75ml EDT + 50ml hair & body wash = John Lewis (2-piece set p110933464, no longer available) + Boots deal (latestdeals.co.uk) + Cosmetify (75ml EDT + 50ml SG). "
          "Supplier says 'shower gel'; JL/Boots call it hair and body wash – title uses that. Not the 75ml + 10ml travel spray set (The Perfume Shop). "
          "Notes = John Lewis set page (grapefruit, cedrat, cranberry, lemon / red saffron, lavandin, clary sage / redwood, ambery woods, coffee berry) + Lookfantastic (grapefruit, lemon, cranberry / saffron, lavender, sage / redwood, amber, coffee) + TPS description. "
          "Spicy woody = Lookfantastic; citrus woody = John Lewis. Classic car inspiration = John Lewis + Lookfantastic. 2013 = John Lewis only (used in FAQ). Red bottle + Polo Pony = John Lewis. Perfumer not confirmed. "
          "Gift-set contents can change year to year – please check the box against the photos. Men = supplier + sources.",
     seo_t="Ralph Lauren Polo Red Eau de Toilette 75ml Gift Set – Men's Woody",
     seo_d="Shop the Ralph Lauren Polo Red gift set for men: 75ml Eau de Toilette and 50ml hair and body wash. Grapefruit, saffron, redwood. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Citrus"], fr=["Citrus", "Spicy", "Woody", "Lavender"], pname="Polo Red Eau de Toilette Gift Set",
     volume="75ml / 2.5 fl oz Eau de Toilette + 50ml Hair and Body Wash", **EDT)

# ---------------------------------------------------------------- 2 #Tank For Her EDT 50ml
frag(bc="0679602951616", vendor=RP, title="Replay #Tank For Her Eau de Toilette 50ml", gender="Women", size="50", price="22.49", qty=5,
     pyr=[("Top", "Bitter Orange, Apple"), ("Heart", "Tuberose, Jasmine, Rose"), ("Base", "Praline, Vanilla, Sandalwood, Musk")],
     family="Floral · Fruity · Gourmand", best_for="Everyday wear, casual days out and cosy evenings – autumn and winter especially",
     hook="A playful, sweet floral – crisp apple and bitter orange, a bouquet of tuberose and jasmine, and a creamy praline-vanilla finish.",
     opening="Replay #Tank For Her Eau de Toilette 50ml is a joyful, sensual women's fragrance from the Italian denim brand's #Tank line, launched in 2017. "
             "It opens fresh and juicy with crisp apple and a zesty twist of bitter orange. "
             "The heart turns softly floral with tuberose, jasmine and rose, giving the scent a feminine, slightly heady glow. "
             "It dries down to a warm, gourmand base of praline and vanilla, smoothed by sandalwood and musk – the sweet, cosy finish that makes it so easy to love. "
             "As an eau de toilette, it is light enough to wear every day.",
     love=[("Sweet but not heavy", "a fruity-floral opening keeps the vanilla-praline base feeling bright and youthful."),
           ("Cosy comfort", "the creamy gourmand dry down feels warm and snug on cooler days."),
           ("Handy 50ml size", "a practical bottle for everyday use or to keep in your bag."),
           ("A fun gift", "a great-value present for anyone who loves sweet, easy-to-wear scents.")],
     faqs=[("Is #Tank For Her a sweet fragrance?", "Yes, gently so. Fresh apple and orange open it up, but the base of praline and vanilla gives it a soft, sweet, gourmand character."),
           ("When is the best time to wear it?", "It works for everyday wear, and its warm vanilla finish makes it especially nice in autumn and winter."),
           ("Is this the same as #Tank Custom or #Tank Plate For Her?", "No. This is the original #Tank For Her Eau de Toilette; #Tank Custom and #Tank Plate are separate fragrances in the Replay #Tank family.")],
     note="EAN 0679602951616 not found online (TJ Hughes shows 679602951111 for the 100ml – this 50ml code fits the same 6796029516xx/951xxx family but is unconfirmed; please check the pack). "
          "50ml EDT = Lyko. Notes = Superdrug (100ml) + Lyko (50ml) + FragranceNet – identical pyramid. Floral fruity gourmand = Superdrug + FragranceNet (Lyko: woody amber). 2017 = Superdrug + FragranceNet. "
          "Lyko and Superdrug list it as discontinued/unavailable. Bottle details (Lyko only) left out. Women = supplier + sources.",
     seo_t="Replay #Tank For Her Eau de Toilette 50ml – Women's Floral Gourmand",
     seo_d="Shop Replay #Tank For Her 50ml Eau de Toilette for women. A sweet fruity floral with apple, tuberose, praline and vanilla. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Gourmand"], fr=["Floral", "Fruity", "Vanilla", "Jasmine"], pname="#Tank For Her Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 #Tank For Him EDT 50ml
frag(bc="0679602940610", vendor=RP, title="Replay #Tank For Him Eau de Toilette 50ml", gender="Men", size="50", price="21.49", qty=5,
     pyr=[("Top", "Cardamom, Tea Leaf, Bergamot, Mandarin Orange"), ("Heart", "Mint, Ginger, Green Notes, Jasmine"), ("Base", "Leather, Tonka Bean, Amberwood, Musk, Cedar")],
     family="Citrus · Aromatic · Spicy", best_for="Daytime, work and weekends – spring and summer, with enough warmth for cooler evenings",
     hook="A fresh, spicy men's scent – zesty bergamot and cardamom, cool mint and ginger, and a warm leather-tonka base.",
     opening="Replay #Tank For Him Eau de Toilette 50ml is a citrus aromatic fragrance for men from Replay's #Tank line, launched in 2017. "
             "It opens fresh and invigorating with bergamot and mandarin orange, given a spicy, slightly smoky edge by cardamom and tea leaf. "
             "The heart is crisp and lively, with cooling mint, zingy ginger and green notes softened by a touch of jasmine. "
             "It settles on a warm, deeper base of leather, tonka bean, amberwood, musk and cedar, so the freshness never feels thin. "
             "As an eau de toilette, it is easy to wear from morning to evening.",
     love=[("Fresh with backbone", "bright citrus and mint up top, with leather and tonka giving it a grown-up finish."),
           ("Versatile everyday scent", "clean enough for the office, relaxed enough for the weekend."),
           ("Good-sized 50ml", "a practical bottle for daily wear at a great price."),
           ("Easy to gift", "a crowd-pleasing fresh-spicy style that suits most men.")],
     faqs=[("What does #Tank For Him smell like?", "Fresh and spicy: zesty citrus and cardamom first, then a cool burst of mint and ginger, finishing warm with soft leather, tonka and woods."),
           ("Is it a good office fragrance?", "Yes. It is a fresh citrus aromatic eau de toilette, so it is clean and unobtrusive enough for work."),
           ("How is it different from #Tank For Her?", "#Tank For Her is a sweet fruity floral with praline and vanilla, while #Tank For Him is a fresh, spicy citrus aromatic with a leather and tonka base.")],
     note="EAN 0679602940610 = Superdrug (Tank For Him EDT 50ml, mp-00032946) + Galaxus CH (GTIN 679602940610, 50ml EDT). "
          "Notes = Superdrug + FragranceNet (identical pyramid, probably shared copy). Galaxus gives a different pyramid (yuzu, elemi, lavender, plum, patchouli, sandalwood…) – shared notes only bergamot, ginger, cardamom, jasmine, tonka, amber, musk; Superdrug (EAN match) used. "
          "Citrus aromatic = Superdrug + FragranceNet. 2017 = Superdrug + FragranceNet. Men = supplier + sources.",
     seo_t="Replay #Tank For Him Eau de Toilette 50ml – Men's Citrus Aromatic",
     seo_d="Shop Replay #Tank For Him 50ml Eau de Toilette for men. A fresh citrus aromatic with bergamot, cardamom, mint and leather. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Spicy"], fr=["Citrus", "Fresh", "Spicy", "Woody"], pname="#Tank For Him Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Essential for Him EDT 50ml
frag(bc="0679602636964", vendor=RP, title="Replay Essential for Him Eau de Toilette 50ml", gender="Men", size="50", price="14.49", qty=5,
     pyr=[("Top", "Bergamot, Mandarin, Cardamom, Ginger"), ("Heart", "Sea Notes, Lily, Magnolia, Cedar, Cashmere Wood"), ("Base", "Sandalwood, Tonka Bean, Amber, Patchouli, Musk")],
     family="Woody · Aquatic · Aromatic", best_for="Everyday wear, work and casual weekends – all year round",
     hook="A clean, woody-marine scent for men – citrus and spice up top, a breezy sea accord with cedar, and a warm sandalwood-tonka finish.",
     opening="Replay Essential for Him Eau de Toilette 50ml is an energetic, confident men's fragrance launched in 2014 and created by perfumer Céline Ripert. "
             "It opens with fresh bergamot and mandarin, warmed by a spicy hint of cardamom and ginger. "
             "The heart brings a modern marine accord together with soft lily and magnolia and the dry, smooth woods of cedar and cashmere wood. "
             "It dries down to a warm, comforting base of sandalwood, tonka bean, amber, patchouli and musk. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("Easy everyday freshness", "a clean marine-woody scent that suits almost any occasion."),
           ("Warm finish", "sandalwood, tonka and amber give the fresh opening a smooth, lasting base."),
           ("Great value", "an affordable, well-made fragrance from the Italian denim brand."),
           ("Simple to gift", "an uncomplicated, likeable style for teens and men alike.")],
     faqs=[("What does Replay Essential for Him smell like?", "Fresh and clean at first with citrus and a light spice, then breezy and woody, finishing on a soft, warm blend of sandalwood, tonka and amber."),
           ("Is it a fresh or a warm fragrance?", "Both: the opening and heart are fresh and marine, while the base turns warm and woody, which makes it a good all-rounder."),
           ("Who created Replay Essential for Him?", "It was composed by perfumer Céline Ripert and launched by Replay in 2014.")],
     note="EAN 0679602636964 not found on any retailer page (searched) – please check the pack. 50ml exists = NST (30/50/75ml). "
          "Notes = makeup.uk + FragranceNet agree on bergamot, mandarin, cardamom, ginger / lily, magnolia, cedar / musk, tonka, patchouli, sandalwood; sea notes = FragranceNet + NST ('Marin' accord); cashmere wood = makeup.uk + NST; amber = FragranceNet + NST (woody amber) + makeup.uk (ambergris). "
          "Woody/aquatic = makeup.uk ('water, woody'); woody aromatic = FragranceNet. 2014 = makeup.uk + FragranceNet (+ NST Dec 2014). Perfumer Céline Ripert = makeup.uk + NST. Men = supplier + sources.",
     seo_t="Replay Essential for Him Eau de Toilette 50ml – Men's Woody Aquatic",
     seo_d="Shop Replay Essential for Him 50ml Eau de Toilette for men. A fresh woody-marine scent with bergamot, cedar and tonka. Free UK delivery over £40.",
     of=["Woody", "Aquatic", "Aromatic"], fr=["Woody", "Aquatic", "Fresh", "Sandalwood"], pname="Essential for Him Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 5 Jeans Original for Him EDT 50ml
frag(bc="0737052582078", vendor=RP, title="Replay Jeans Original for Him Eau de Toilette 50ml", gender="Men", size="50", price="13.99", qty=5,
     pyr=[("Top", "Bergamot, Coriander, Lemon"), ("Heart", "Artemisia, Lime, Mint, Nutmeg"), ("Base", "Amber, Rosewood")],
     family="Citrus · Aromatic · Fougère", best_for="Casual daytime wear, the gym bag and warm weather – spring and summer especially",
     hook="An easy-going, invigorating citrus for men – sharp lemon and bergamot, cool mint and artemisia, and a soft amber-rosewood base.",
     opening="Replay Jeans Original for Him Eau de Toilette 50ml is a relaxed, refreshing men's fragrance launched by Replay in 2012, made in the laid-back spirit of the brand's denim. "
             "It opens bright and zesty with bergamot and lemon, lifted by a peppery touch of coriander. "
             "The heart is green and aromatic, with artemisia, lime and mint warmed by a hint of nutmeg spice. "
             "It settles on a light base of amber and rosewood that keeps the freshness smooth rather than sharp. "
             "As an eau de toilette, it is easy to spritz on whenever you need a lift.",
     love=[("Effortless and casual", "a fresh, uncomplicated scent that goes with jeans and a T-shirt."),
           ("Instant lift", "zesty citrus and cool mint make it feel invigorating on warm days."),
           ("Low-key everyday wear", "pleasant and clean without shouting for attention."),
           ("Pocket-friendly price", "a great-value 50ml bottle for daily use.")],
     faqs=[("What does Jeans Original for Him smell like?", "Fresh, citrusy and green: lemon and bergamot first, then cool mint and herbs with a little spice, drying down to soft amber and rosewood."),
           ("Is it good for summer?", "Yes. Its light citrus aromatic character is ideal for warm weather and casual daytime wear."),
           ("Is this the same as Jeans Spirit! for Him?", "No. Jeans Original for Him and Jeans Spirit! for Him are two different fragrances in Replay's Jeans range.")],
     note="EAN 0737052582078 = Superdrug (Jeans Original For Him EDT 50ml, mp-00033686). Notes = Superdrug + makeup.uk (makeup.uk lists 'musk nut' in heart but nutmeg in its description; 'ambergris' vs Superdrug 'amber'; rosewood/palisander). "
          "Citrus aromatic = Superdrug; citrus fougère = makeup.uk. 2012 = Superdrug + makeup.uk (+ moodnose/scentverdict titles). Casual, easy to wear = Superdrug. Men = supplier + sources.",
     seo_t="Replay Jeans Original for Him Eau de Toilette 50ml – Men's Citrus",
     seo_d="Shop Replay Jeans Original for Him 50ml Eau de Toilette for men. An easy-going citrus aromatic with lemon, mint and amber. Free UK delivery over £40.",
     of=["Citrus", "Aromatic", "Fougere"], fr=["Citrus", "Fresh"], pname="Jeans Original for Him Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 6 Signature for Man EDT 30ml
frag(bc="0679602197120", vendor=RP, title="Replay Signature for Men Eau de Toilette 30ml", gender="Men", size="30", price="13.49", qty=5,
     pyr=[("Top", "Pink Pepper, Bergamot"), ("Heart", "Cedar, Nutmeg"), ("Base", "Precious Woods")],
     family="Woody · Spicy", best_for="Everyday wear and smart-casual occasions – autumn and winter especially",
     hook="A crisp, classic woody-spicy scent for men – pink pepper and bergamot, warm cedar and nutmeg, and a smooth woody finish.",
     opening="Replay Signature for Men Eau de Toilette 30ml is a confident, easy-to-wear woody spicy fragrance for men with a clean, classic barbershop elegance. "
             "It opens with a fresh spark of pink pepper and bergamot. "
             "The heart warms up with cedar and nutmeg, with touches of cinnamon, rose and geranium adding a gentle, polished spice. "
             "It dries down on a base of precious woods for a smooth, masculine finish. "
             "As an eau de toilette in a compact 30ml bottle, it is light, versatile and easy to take anywhere.",
     love=[("Classic barbershop feel", "clean, crisp and well-groomed, with a refined spicy edge."),
           ("Ideal for cooler months", "warm cedar and nutmeg make it a natural choice for autumn and winter."),
           ("Compact 30ml", "a neat size to try the scent or keep in a gym bag or desk drawer."),
           ("Budget-friendly gift", "a smart, affordable stocking filler for men.")],
     faqs=[("What does Replay Signature for Men smell like?", "Fresh and peppery at first, then warm and gently spicy with cedar and nutmeg, finishing on smooth woods – clean and classic rather than sweet."),
           ("Is it suitable for everyday wear?", "Yes. It is an easy-to-wear eau de toilette that works for the office as well as evenings out."),
           ("Is this the same as Signature Re-verse or Signature Lovers?", "No. This is the original Replay Signature for Man; Signature Re-verse and Signature Lovers are separate fragrances in the range.")],
     note="EAN 0679602197120 = Superdrug (Signature For Man EDT 30ml, mp-00032930) + Galaxus CH (GTIN 679602197120, 30ml EDT). "
          "Notes: both agree pink pepper + bergamot (top), cedar + nutmeg (heart), precious/noble woods (base); cinnamon (Superdrug top / Galaxus heart) and rose + geranium (Superdrug heart / Galaxus base) disagree on tier, so mentioned in the text, not the pyramid. "
          "Woody spicy = Superdrug + Galaxus. Barbershop elegance, autumn/winter = Superdrug. Launch year left out (Superdrug 2017, Parfumo 2020 with an unrelated pyramid). Supplier title 'for Men' kept (brand calls it 'for Man'). Men = supplier + sources.",
     seo_t="Replay Signature for Men Eau de Toilette 30ml – Men's Woody Spicy",
     seo_d="Shop Replay Signature for Men 30ml Eau de Toilette. A classic woody spicy scent with pink pepper, bergamot, cedar and nutmeg. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy", "Citrus"], pname="Signature for Men Eau de Toilette", **EDT)

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e20")
