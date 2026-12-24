import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-24-bulk/chunks/e03"

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
M = "Moschino"

# ---------------------------------------------------------------- 1 Montana Black Edition EDT 125ml
frag(bc="3700573885017", vendor="Montana", title="Montana Black Edition Eau de Toilette 125ml", gender="Men", size="125", price="28.49", qty=3,
     pyr=[("Top", "Lavender, Mandarin, Orange, Cinnamon, Pepper"), ("Heart", "Jasmine, Rose, Sage, Pine Needles"), ("Base", "Leather, Cedar, Sandalwood, Incense")],
     family="Spicy · Woody · Leather", best_for="Evenings and cooler days – autumn and winter especially",
     hook="A bold, smoky spice scent for men – cinnamon and pepper over lavender, drying down to leather, incense and cedar.",
     opening="Montana Black Edition Eau de Toilette 125ml is a warm, spicy men's fragrance from the French house Montana, first released in 2011. "
             "It opens with a bright flash of mandarin and orange, quickly warmed by cinnamon and pepper, while lavender keeps the start clean and aromatic. "
             "The heart turns herbal and gently floral, with sage and pine needles set against jasmine and rose. "
             "It settles into a darker base of leather, cedar, sandalwood and incense, which gives the 'Black Edition' its smoky, brooding character. "
             "As an eau de toilette, it wears comfortably without being overpowering.",
     love=[("Smoky and masculine", "spice, leather and incense give it a confident, after-dark personality."),
           ("Fresh enough to start", "citrus and lavender in the opening stop the warmth feeling heavy."),
           ("Generous 125ml", "a large bottle that makes a signature scent easy to keep up with."),
           ("Great value", "a characterful spicy-leather fragrance at an everyday price – an easy gift.")],
     faqs=[("What does Montana Black Edition smell like?", "Warm and smoky: a citrus-and-spice opening of orange, cinnamon and pepper, a herbal heart of sage and pine, and a dry base of leather and incense."),
           ("Is it better for winter or summer?", "Its spicy, smoky warmth comes into its own in autumn and winter and on cooler evenings, though the citrus top keeps it wearable on milder days."),
           ("Is this the same as the original Montana Parfum d'Homme?", "No. Black Edition is a separate 2011 men's fragrance with a darker, spicier, leathery profile.")],
     note="EAN 3700573885017 = Galaxus CH (Montana Black Edition EDT 125ml) + Qogita/Faire/eBay DE titles (EDT 125ml). "
          "Notes = Galaxus + FragranceNet (identical pyramid: lavender, mandarin, orange, cinnamon, pepper / jasmine, rose, sage, pine / leather, cedar, sandalwood, incense) + FragranceX description; FragranceX attribute table differs (oakmoss, patchouli etc.) – majority used. "
          "2011 = FragranceX + FragranceNet + perfume.com. Spicy/woody = perfume.com; leathery/woody/spicy = Galaxus. Smoky, cold-weather character = perfume.com. "
          "Bottle not described (Serge Mansau Tower of Babel claim only on FragranceX). Men = supplier + sources.",
     seo_t="Montana Black Edition Eau de Toilette 125ml – Men's Spicy Leather",
     seo_d="Shop Montana Black Edition 125ml Eau de Toilette for men. A smoky, spicy scent with cinnamon, pepper, leather and incense. Free UK delivery over £40.",
     of=["Spicy", "Woody", "Leather"], fr=["Spicy", "Woody"], pname="Black Edition Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 2 Fresh Couture EDT 100ml
frag(bc="8011003826711", vendor=M, title="Moschino Fresh Couture Eau de Toilette 100ml", gender="Women", size="100", price="42.99", qty=5,
     pyr=[("Top", "Bergamot, Mandarin, Ylang-Ylang"), ("Heart", "Peony, Raspberry, Osmanthus"), ("Base", "Woody Notes, Patchouli, Ambroxan")],
     family="Floral · Fruity · Woody", best_for="Daytime, work and weekends – spring and summer especially",
     hook="A bright, tongue-in-cheek fruity floral – sparkling mandarin and bergamot, juicy raspberry and peony, on a clean woody base.",
     opening="Moschino Fresh Couture Eau de Toilette 100ml is a playful fruity-floral fragrance for women, famous for a bottle that cheekily mimics a household cleaning spray. "
             "It opens fresh and zesty with bergamot and mandarin, softened by a creamy touch of ylang-ylang. "
             "The heart is a bouquet of peony and osmanthus brightened by sweet raspberry. "
             "It dries down to light woody notes, patchouli and ambroxan, leaving a clean, modern trail – the 'fresh' in the name comes through in its sparkling citrus and airy, uncomplicated feel. "
             "As an eau de toilette, it is light and easy to wear every day.",
     love=[("Fashion with a wink", "the cleaning-spray-style bottle is pure Moschino humour and looks great on a dressing table."),
           ("Bright and uplifting", "citrus and raspberry give it an energetic, feel-good mood."),
           ("Everyday easy", "a light, clean fruity floral that suits the office and the weekend alike."),
           ("A fun gift", "a talking-point present for anyone with a playful sense of style.")],
     faqs=[("What does Moschino Fresh Couture smell like?", "Fresh, fruity and floral: a sparkling citrus start, a soft peony-and-raspberry heart and a clean, lightly woody finish."),
           ("Why does the bottle look like a cleaning product?", "It is a deliberate Moschino joke – the design plays with the look of a household spray bottle while the fragrance inside is a polished, wearable floral."),
           ("Is this the same as Fresh Couture Pink?", "No. Pink Fresh Couture is a separate flanker in a pink bottle with its own scent; this is the original Fresh Couture eau de toilette.")],
     note="EAN 8011003826711 = Carrefour UAE product code (Fresh Couture EDT for women 100ml). EDT 100ml = Lookfantastic + Escentual + Carrefour + Notino. "
          "Notes = Lookfantastic + Escentual + Carrefour + Notino (bergamot, mandarin, ylang-ylang / peony, raspberry, osmanthus / woods, patchouli, ambroxan). "
          "Floral woody = LF; fruity floral = Escentual + Carrefour + Notino. Cleaning-product bottle = LF + Carrefour + Notino. Launch year (2015, Notino only) and perfumer (Morillas, Escentual only) left out. Women = supplier + sources.",
     seo_t="Moschino Fresh Couture Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Moschino Fresh Couture 100ml Eau de Toilette for women. A bright fruity floral with mandarin, raspberry and peony. Free UK delivery over £40.",
     of=["Floral", "Fruity", "Woody"], fr=["Floral", "Fruity", "Citrus"], pname="Fresh Couture Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 3 Toujours Glamour EDT 100ml
frag(bc="8011003100033", vendor=M, title="Moschino Toujours Glamour Eau de Toilette 100ml", gender="Women", size="100", price="35.99", qty=5,
     pyr=[("Top", "Red Berries, Violet Leaves, Cardamom"), ("Heart", "Jasmine, Lily of the Valley, Almond"), ("Base", "Heliotrope, Benzoin, Musk")],
     family="Floral · Oriental · Powdery", best_for="Daytime, the office and romantic evenings – all year round",
     hook="A soft, powdery floral with a romantic side – red berries and violet leaf, jasmine and bitter almond, on a cosy heliotrope-musk base.",
     opening="Moschino Toujours Glamour Eau de Toilette 100ml is a gentle, romantic women's fragrance, launched in 2010 as a follow-up to the original Moschino Glamour. "
             "It opens with juicy red berries and green violet leaves, warmed by a hint of cardamom. "
             "The heart is softly floral, with jasmine and lily of the valley given a subtle twist by bitter almond. "
             "It settles into a warm, powdery base of heliotrope, benzoin and musk that feels clean and comforting on the skin. "
             "As an eau de toilette, it stays light and wearable – an easy, polished kind of glamour rather than a loud one.",
     love=[("Clean and powdery", "a soft, cosmetic-style finish that many people find comforting and elegant."),
           ("A touch of the unexpected", "bitter almond and cardamom keep the florals from feeling ordinary."),
           ("Easy to wear", "light enough for the office, pretty enough for a date."),
           ("Large 100ml bottle", "plenty for everyday spritzing.")],
     faqs=[("What does Toujours Glamour smell like?", "Soft and powdery-floral: a fruity, slightly green start, a jasmine and lily of the valley heart with a hint of almond, and a warm heliotrope and musk drydown."),
           ("How is it different from the original Moschino Glamour?", "Toujours Glamour is a gentler, more romantic flanker – lighter and more powdery, with berry and almond notes rather than the original's bolder character."),
           ("Is it a strong fragrance?", "No. It is an eau de toilette with a soft, close-to-the-skin character, which makes it a good choice if you prefer subtle scents.")],
     note="EAN 8011003100033 not matched to a retailer page (search shows no hit) – identity from supplier name. EDT 100ml = FragranceX + thebeautystore + NST (30/50/100ml). "
          "Notes = Osmoz + FragranceX + Scentbird + NST (red berries/currant, violet leaves, cardamom / jasmine, lily of the valley, bitter almond / heliotrope, benzoin, musk). "
          "Oriental floral = Osmoz + Scentbird; powdery/clean = Scentbird + FragranceX reviews. 2010 = Osmoz + FragranceX + Scentbird + NST; flanker of Glamour = NST + Scentbird. "
          "Bottle not described (sources disagree). Women = supplier + sources.",
     seo_t="Moschino Toujours Glamour Eau de Toilette 100ml – Women's Floral",
     seo_d="Shop Moschino Toujours Glamour 100ml Eau de Toilette for women. A soft, powdery floral with red berries, jasmine and musk. Free UK delivery over £40.",
     of=["Floral", "Oriental", "Powdery"], fr=["Floral", "Jasmine", "Fruity"], pname="Toujours Glamour Eau de Toilette", **EDT)

# ---------------------------------------------------------------- 4 Toy 2 Gummy EDP 100ml
frag(bc="8011003909827", vendor=M, title="Moschino Toy 2 Gummy Eau de Parfum 100ml", gender="Women", size="100", price="68.99", qty=5,
     pyr=[("Top", "Bergamot, Blood Orange, Wine Lees, Hazelnut"), ("Heart", "Praline, Milky Cream, Akigalawood"), ("Base", "Myrrh, Benzoin, Vanilla, Musk")],
     family="Amber · Gourmand", best_for="Evenings, parties and cosy days – autumn and winter especially",
     hook="A sweet, sparkling gourmand – blood orange and hazelnut, creamy praline and milk, and a warm vanilla-myrrh glow.",
     opening="Moschino Toy 2 Gummy Eau de Parfum 100ml is a 2026 women's addition to the Toy collection, an ambery gourmand created by perfumer Jordi Fernández. "
             "It opens bright and juicy with bergamot and blood orange, given an intriguing twist by a wine lees accord and toasted hazelnut. "
             "The heart turns creamy and indulgent, with praline and a milky cream accord grounded by woody akigalawood. "
             "It dries down to resinous myrrh and benzoin with vanilla and musk, a warm, sweet trail that lives up to the candy-shop name. "
             "As an eau de parfum, it has a fuller, longer-lasting presence than the Toy 2 eau de toilette flankers.",
     love=[("Candy-shop fun", "the teddy bear bottle is reimagined as a gummy bear in fuchsia, red and yellow with gold Moschino lettering."),
           ("Gourmand, not sugary", "citrus and wine notes lift the praline and cream so it stays bright rather than cloying."),
           ("Warm and cosy", "vanilla, benzoin and myrrh give it a comforting, evening-ready finish."),
           ("A standout gift", "a collectable bottle for Toy fans and anyone with a sweet tooth.")],
     faqs=[("What does Toy 2 Gummy smell like?", "Sweet and juicy at first, with blood orange and hazelnut, then creamy praline and milk, settling into a warm vanilla, benzoin and myrrh base."),
           ("How is it different from Toy 2 Yummy?", "They were launched as a pair: Gummy is the warm, ambery gourmand, while Yummy is a fresh, citrus-floral scent with pepper and vetiver."),
           ("Is it suitable for daytime?", "Yes, a light spritz works by day, but its creamy, resinous warmth really shines in the evening and in colder months.")],
     note="EAN 8011003909827 not found online (TPS lists 8011003916863 for its default size) – identity from supplier name. EDP 30/50/100ml = Escentual + TPS + Moodie Davitt + Justmylook (100ml). "
          "Notes = Escentual + TPS + Moodie Davitt + Justmylook (bergamot, blood orange, wine lees, hazelnut / praline, milky cream, akigalawood / myrrh, benzoin, vanilla, musk); Ambrofix in heart only TPS/JML – left out; origin words omitted. "
          "Amber gourmand = Escentual + Moodie ('ambery') + JML. Perfumer Jordi Fernández = Moodie Davitt only (kept, trade press). Gummy-bear bottle colours = TPS + Moodie. 2026 = TPS + Moodie. "
          "Women = supplier + TPS + Moodie + JML (Escentual calls it unisex).",
     seo_t="Moschino Toy 2 Gummy Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Moschino Toy 2 Gummy 100ml Eau de Parfum for women. An ambery gourmand with blood orange, praline and vanilla. Free UK delivery over £40.",
     of=["Gourmand", "Oriental"], fr=["Vanilla", "Citrus"], pname="Toy 2 Gummy Eau de Parfum")

# ---------------------------------------------------------------- 5 Toy 2 Yummy EDP 100ml
frag(bc="8011003908134", vendor=M, title="Moschino Toy 2 Yummy Eau de Parfum 100ml", gender="Men", size="100", price="68.99", qty=5,
     pyr=[("Top", "Mandarin, Bergamot, Incense"), ("Heart", "Geranium, Jasmine Sambac, Timut Pepper, Black Pepper"), ("Base", "Rose, Vetiver, Musk")],
     family="Citrus · Floral · Spicy", best_for="Daytime and everyday wear – spring and summer especially",
     hook="A zesty, candy-bright citrus – juicy mandarin and bergamot, a peppery geranium heart and a clean vetiver-musk finish.",
     opening="Moschino Toy 2 Yummy Eau de Parfum 100ml is a fresh citrus fragrance launched in 2026 alongside Toy 2 Gummy, created by perfumer Calice Becker; we list it in our men's range. "
             "It opens with sparkling yellow mandarin and bergamot, given a subtle smoky edge by an incense note. "
             "The heart is green-floral and spicy, with geranium and jasmine sambac lifted by tingling timut and black pepper. "
             "It settles on rose, vetiver and soft musk for a clean, radiant trail – 'yummy' in the sense of citrus sweets rather than sugar. "
             "As an eau de parfum, it carries more presence than a typical fresh citrus.",
     love=[("Lollipop bottle", "the Moschino teddy bear flacon in green, blue and red reflections with a bear-head cap and gold lettering."),
           ("Fresh with a kick", "pepper and incense give the bright citrus real character."),
           ("Easy to share", "its citrus, peppery, woody style is easy to wear for anyone who likes fresh scents."),
           ("Fun to give", "a playful, collectable bottle that makes an instant gift.")],
     faqs=[("What does Toy 2 Yummy smell like?", "Fresh and zesty: juicy mandarin and bergamot with a hint of incense, a peppery geranium and jasmine heart, and a clean rose, vetiver and musk drydown."),
           ("Is Toy 2 Yummy sweet?", "Not in a gourmand way. The name refers to citrus candy – it is bright and juicy rather than sugary, unlike its sister scent Toy 2 Gummy."),
           ("Is it a men's or women's fragrance?", "Moschino launched it as part of the Toy 2 line, which many retailers sell for women or as unisex; its fresh, peppery citrus style is easy for anyone to wear.")],
     note="GENDER CONFLICT: supplier says Men (kept per rule), but TPS + Moodie Davitt market it for women and Escentual calls it unisex – owner to decide gender. "
          "EAN 8011003908134 not found online (TPS lists 8011003908127 for its default size) – identity from supplier name. EDP 30/50/100ml = Escentual + TPS + Moodie Davitt. "
          "Notes = Escentual + TPS + Moodie Davitt (mandarin, bergamot, Mystikal incense / geranium, jasmine sambac, timut pepper, black pepper / rose, vetiver, Serenolide musk); origin words omitted. "
          "Citrus = Escentual + Moodie ('citrus fresh'); citrus floral spicy = TPS. Perfumer Calice Becker = Moodie only (trade press). Lollipop bottle with bear-head cap = TPS + Moodie. 2026 = TPS + Moodie.",
     seo_t="Moschino Toy 2 Yummy Eau de Parfum 100ml – Men's Fresh Citrus",
     seo_d="Shop Moschino Toy 2 Yummy 100ml Eau de Parfum for men. A fresh, zesty citrus with mandarin, pepper, vetiver and musk. Free UK delivery over £40.",
     of=["Citrus", "Floral", "Spicy"], fr=["Citrus", "Spicy", "Fresh"], pname="Toy 2 Yummy Eau de Parfum", status="needs-review")

# ---------------------------------------------------------------- 6 Toy Boy Gift Set
frag(bc="8011003900152", vendor=M, title="Moschino Toy Boy Eau de Parfum 100ml Gift Set with Bath & Shower Gel", gender="Men", size="100", price="59.49", qty=5,
     pyr=[("Top", "Bergamot, Pink Berries, Nutmeg, Pear, Elemi"), ("Heart", "Rose, Magnolia, Flax Flowers"), ("Base", "Cashmeran, Vetiver, Ambermax, Sylkolide")],
     family="Woody · Spicy · Amber", best_for="Evenings, nights out and gifting – autumn and winter especially",
     hook="A spicy, unexpectedly floral men's scent – bergamot, pink berries and nutmeg with a rose heart and a soft woody base – in a ready-to-give set.",
     opening="The Moschino Toy Boy Gift Set for men pairs a 100ml Toy Boy Eau de Parfum spray with a 100ml Toy Boy Bath & Shower Gel and a 10ml Eau de Parfum travel spray. "
             "The fragrance, by perfumer Yann Vasnier, opens with bergamot, pink berries and nutmeg, softened by pear and resinous elemi. "
             "Its heart brings a twist for a men's scent: rose and magnolia with dry flax flowers. "
             "It settles into a warm, woody base of cashmeran, vetiver and smooth ambery musks. "
             "Using the shower gel first, then the eau de parfum, lets the scent build in layers.",
     extra_blocks=[("What's Inside", ul(["Moschino Toy Boy Eau de Parfum spray, 100ml",
                                         "Moschino Toy Boy Bath & Shower Gel, 100ml",
                                         "Moschino Toy Boy Eau de Parfum travel spray, 10ml"]))],
     love=[("The bear bottle", "the full-size eau de parfum comes in Moschino's playful teddy bear flacon."),
           ("Spice with a rose twist", "a confident woody-spicy scent with a modern floral heart."),
           ("Home and away", "the 10ml travel spray fits a pocket or gym bag for top-ups on the go."),
           ("Ready to give", "a three-piece set that makes an easy, generous present.")],
     faqs=[("What is in the Toy Boy Gift Set?", "A 100ml Toy Boy Eau de Parfum spray, a 100ml Toy Boy Bath & Shower Gel and a 10ml Toy Boy Eau de Parfum travel spray."),
           ("What does Toy Boy smell like?", "Spicy-woody with a floral twist: fresh bergamot, pink berries and nutmeg up top, a rose and magnolia heart, and a soft cashmeran and vetiver base."),
           ("Is a rose note too feminine for men?", "Not here – the rose is wrapped in nutmeg, vetiver and woods, so it reads as a modern, spicy-woody men's fragrance with extra character.")],
     note="SET CONTENTS UNCONFIRMED: EAN 8011003900152 not found online; contents (100ml EDP + 100ml bath & shower gel + 10ml EDP) taken from supplier name. UK retailers (LF 17921078, Escentual, TPS, Next, Harvey Nichols) sell a 4-piece set that also has a 100ml after shave balm – check the box before publishing. "
          "Notes = Lookfantastic set page + Escentual set page + Selfridges set + NST review (bergamot, pink berries, nutmeg, pear, elemi / rose, magnolia, flax / cashmeran, vetiver, Ambermax, Sylkolide); clove left out (top vs heart conflict); origin words omitted. "
          "Woody spicy = LF + Selfridges; amber spicy woody = Escentual. Perfumer Yann Vasnier = Escentual + NST. Bear bottle = NST + Moodie Davitt (Toy line). Men = supplier + sources.",
     seo_t="Moschino Toy Boy Eau de Parfum 100ml Gift Set – Men's Woody Spicy",
     seo_d="Shop the Moschino Toy Boy gift set for men: 100ml Eau de Parfum, 100ml bath & shower gel and a 10ml travel spray. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Spicy", "Woody", "Rose"], pname="Toy Boy Eau de Parfum Gift Set",
     volume="100ml / 3.4 fl oz Eau de Parfum + 100ml Bath & Shower Gel + 10ml Eau de Parfum", status="needs-review")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
