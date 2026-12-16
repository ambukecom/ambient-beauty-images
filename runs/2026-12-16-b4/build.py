import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
DG, ES, EA, CX, BB, YL = "Dolce & Gabbana", "Elie Saab", "Elizabeth Arden", "COSRX", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 Dolce & Gabbana Q Parfum 100ml
FS("8054754405057", DG, "Dolce & Gabbana Q Parfum 100ml", "Women", "100", "64.49", 5,
   [("Top", "Candied Cherry"), ("Heart", "Jasmine Sambac"), ("Base", "Vanilla")],
   "Woody · Amber", "Evenings, dates and special occasions; especially autumn and winter",
   "A rich, sensual take on Q – glossy candied cherry, warm jasmine sambac and a deep, creamy vanilla trail.",
   "Q by Dolce&Gabbana Parfum is a 100ml Parfum for women and the most intense expression of the Q fragrance, created by perfumer Daphné Bugey. "
   "It opens on a juicy, candied cherry that feels glossy and indulgent rather than sharp. "
   "At its heart, jasmine sambac adds a warm, sunny floral richness, and the scent then melts into a deep, enveloping vanilla. "
   "As a Parfum, it is the most concentrated version of Q, so the woody amber character feels fuller, warmer and closer to the skin than the Eau de Parfum.",
   [("Bold and sensual", "a warm woody amber built for when you want your fragrance to be noticed."),
    ("Parfum concentration", "the richest, deepest version of Q, made to linger on skin and clothes."),
    ("Evening-ready", "the cherry and vanilla pairing suits dinners, dates and nights out in the cooler months."),
    ("A statement bottle", "Q's signature crowned bottle makes it a striking gift and a beautiful dressing-table piece.")],
   [("How is Q Parfum different from Q Eau de Parfum?", "Q Parfum is the more intense version. Instead of the bright citrus opening of the Eau de Parfum, it centres on candied cherry, jasmine sambac and vanilla, giving a deeper, warmer woody amber scent."),
    ("When is the best time to wear Q Parfum?", "Its warm cherry and vanilla make it ideal for evenings, celebrations and the autumn and winter months, though a light application works for special daytime occasions too."),
    ("Is Q Parfum a good gift?", "Yes – it is a confident, glamorous fragrance in Q's crowned bottle, a lovely choice for someone who enjoys rich, sweet and sensual perfumes.")],
   "", "Dolce & Gabbana Q Parfum 100ml – Women's Woody Amber Fragrance",
   "Shop Dolce & Gabbana Q Parfum 100ml for women. A rich woody amber Parfum with candied cherry, jasmine sambac and vanilla. Free UK delivery over £40.",
   ["Woody", "Oriental"], ["Fruity", "Jasmine", "Vanilla"], "Q by Dolce&Gabbana Parfum",
   conc="Parfum", concl="Parfum", abbr="Parfum")
P[-1]["desc"] = P[-1]["desc"].replace("Parfum (Parfum)", "Parfum")
P[-1]["note"] = ("Parfum 100ml = Sephora UK + Lookfantastic + Sephora US + Tendance Parfums. EAN 8054754405057 only on Sharaf DG (as 'model number', page wrongly says EDP) – weak match. "
                 "Notes candied cherry / jasmine sambac / vanilla = Sephora UK + Tendance + McCabes (+ Sephora FR, Ulta); Lookfantastic + Sharaf DG show the Q EDP pyramid – ignored. "
                 "Woody amber = Sephora UK + Ulta + Sephora FR + Tendance (McCabes 'floral fruity gourmand'). Perfumer Daphné Bugey = Sephora UK + Tendance + McCabes. Crowned bottle = Sephora UK + Tendance. Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 2 Elie Saab Le Parfum Eau de Parfum Intense 90ml
FS("7640233341025", ES, "Elie Saab Le Parfum Eau de Parfum Intense 90ml", "Women", "90", "46.99", 5,
   [("Top", "Orange Blossom"), ("Heart", "Ylang-Ylang, Rose"), ("Base", "Patchouli, Amber")],
   "Floral · Amber", "Evenings, formal events and celebrations; autumn and winter",
   "A deeper, warmer Le Parfum – radiant orange blossom, honeyed rose and ylang-ylang, and a rich patchouli-amber glow.",
   "Elie Saab Le Parfum Eau de Parfum Intense is a 90ml Eau de Parfum for women, the richer, more opulent interpretation of Elie Saab's signature Le Parfum, composed by Francis Kurkdjian and launched in 2013. "
   "It opens with the luminous orange blossom that defines the Le Parfum family. "
   "The heart turns lush and sensual with ylang-ylang, rose and a honeyed sweetness, and the fragrance dries down to a warm base of patchouli and amber. "
   "That is where the Intense name comes through: the same radiant floral is wrapped in deeper, ambery warmth, giving a more enveloping trail than the original.",
   [("Luminous but intense", "the radiance of orange blossom with a warmer, more sensual amber depth."),
    ("Made for evening", "a refined floral amber that suits black-tie events, dinners and celebrations."),
    ("Recognisable elegance", "presented in the heavy, faceted bottle of the Le Parfum collection."),
    ("A gift with presence", "a sophisticated choice for anyone who loves rich, feminine florals.")],
   [("How is Le Parfum Intense different from the original Le Parfum?", "Both are built around orange blossom, but the Intense version is deeper and warmer, with ylang-ylang, rose and honey in the heart and a richer patchouli and amber base."),
    ("What does it smell like?", "Like a glowing, honey-warmed bouquet: bright orange blossom first, then creamy ylang-ylang and rose, settling into a smooth, ambery, slightly earthy warmth from patchouli."),
    ("When should I wear it?", "It shines on evenings and special occasions, and its warmth makes it especially lovely in autumn and winter.")],
   "", "Elie Saab Le Parfum Intense EDP 90ml – Women's Floral Amber",
   "Shop Elie Saab Le Parfum Eau de Parfum Intense 90ml for women. A warm floral amber with orange blossom, ylang-ylang, rose, patchouli and amber.",
   ["Floral", "Oriental"], ["Floral", "Rose", "Oriental"], "Le Parfum Eau de Parfum Intense",
   conc="Eau De Parfum", concl="Eau de Parfum Intense", abbr="EDP")
P[-1]["note"] = ("Name/EDP Intense 90ml = Osmoz + Shop Apotheke + Galaxus + Tendance; GTIN 7640233341025 = Galaxus ('Le Parfum Intense EDP 90ml, Women'); older EAN 3423473983255 on Shop Apotheke. "
                 "Launch 2013 = Osmoz + Tendance + Galaxus + Cosmetics Business; perfumer Francis Kurkdjian = Osmoz + Tendance + Cosmetics Business. "
                 "Notes: top orange blossom (all); heart ylang-ylang (4) + rose (Osmoz, Tendance, Cosmetics Business); base patchouli + amber (4). Honey tier disputed (heart 3 / base 2) – mentioned in text only; jasmine (2, heart) left out. "
                 "Floral amber/oriental floral = Osmoz + Tendance + Shop Apotheke. Faceted bottle = Osmoz + Tendance + Cosmetics Business. Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 3 Elizabeth Arden 5th Avenue NYC Dream EDP 75ml
FS("0085805260637", EA, "Elizabeth Arden 5th Avenue NYC Dream Eau de Parfum 75ml", "Women", "75", "25.49", 2,
   [("Top", "Pink Pepper, Blackcurrant Bud"), ("Heart", "Orange Blossom, Rose, Tuberose, Jasmine"), ("Base", "Cedarwood, Sandalwood, Ambertonic")],
   "Floral · Amber", "Everyday wear, the office and evenings out; all year round",
   "A lighthearted floral amber – sparkling pink pepper, a heart of orange blossom and tuberose, and soft woods.",
   "Elizabeth Arden 5th Avenue NYC Dream is a 75ml Eau de Parfum for women and a new rendition of the brand's classic 5th Avenue, celebrating the freedom to pursue your dreams. "
   "It opens with a bright, slightly spicy sparkle of pink pepper and blackcurrant bud. "
   "The heart is a generous white-floral bouquet of orange blossom, rose, tuberose and jasmine, feminine and optimistic. "
   "It dries down to a smooth base of cedarwood and sandalwood warmed by an ambery accord, leaving a soft, polished floral amber on the skin.",
   [("Modern 5th Avenue", "the spirit of the classic, reimagined as a lighter, more carefree floral amber."),
    ("Easy to wear", "bright enough for daytime, warm enough to take into the evening."),
    ("Sleek city style", "a modern bottle inspired by the energy of New York City."),
    ("Thoughtful gift", "a polished, crowd-pleasing floral for birthdays and Christmas.")],
   [("Is 5th Avenue NYC Dream like the original 5th Avenue?", "It is a new rendition of 5th Avenue rather than a copy: still a feminine floral, but with a modern pink-pepper sparkle and a warm, ambery woods base."),
    ("What does NYC Dream smell like?", "Fresh and lightly spicy at first, then a lush bouquet of orange blossom, rose, tuberose and jasmine, settling into soft cedar and sandalwood – bright, romantic and polished."),
    ("Is it suitable for everyday wear?", "Yes. As an Eau de Parfum it has good presence, but its light-hearted floral character makes it easy to wear at work, at weekends and on evenings out.")],
   "", "Elizabeth Arden 5th Avenue NYC Dream EDP 75ml – Women's Floral Amber",
   "Shop Elizabeth Arden 5th Avenue NYC Dream 75ml Eau de Parfum for women. A floral amber with pink pepper, orange blossom, tuberose and sandalwood.",
   ["Floral", "Oriental"], ["Floral", "Jasmine", "Rose", "Sandalwood"], "5th Avenue NYC Dream", **EDP)
P[-1]["note"] = ("Barcode 085805260637 = Elizabeth Arden UK + US sites; 75ml EDP = brand UK + brand US + The Perfume Shop. "
                 "Notes = brand UK + brand US + The Perfume Shop (identical; origins such as Burgundy/Morocco/Egypt/New Caledonia/Virginia left out per standard); Scent Advice confirms pink pepper/orange blossom/cedar. "
                 "Floral amber = brand + The Perfume Shop + Scent Advice. 'New rendition of 5th Avenue', freedom/dreams = brand + The Perfume Shop. NYC-inspired bottle = brand sites only. Launch 2024 (Scent Advice + Parfumo title) – not used. Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 4 Elizabeth Arden 5th Avenue NYC Vibe EDP 125ml
FS("0085805378622", EA, "Elizabeth Arden 5th Avenue NYC Vibe Eau de Parfum 125ml", "Women", "125", "25.49", 2,
   [("Top", "Pear, Nectarine, Red Currant"), ("Heart", "Jasmine, Freesia, Rose, Violet"), ("Base", "Musk, Patchouli, Coconut, Woody Notes")],
   "Floral · Fruity", "Daytime, weekends and summer evenings; spring and summer",
   "A juicy, upbeat floral – crisp pear and nectarine, a bouquet of jasmine and freesia, and a soft coconut-musk finish.",
   "Elizabeth Arden 5th Avenue NYC Vibe is a 125ml Eau de Parfum for women, a bright, energetic member of the 5th Avenue family created by perfumer Gabriela Chelariu. "
   "It opens with a burst of juicy pear, nectarine and red currant that feels fresh and playful. "
   "The heart blooms with jasmine, freesia, rose and violet for a light, feminine floral bouquet. "
   "As it dries down, soft musk, patchouli, a creamy touch of coconut and gentle woods give the fruit and flowers a smooth, comfortable finish.",
   [("Fun and fruity", "a lively floral fruity that lifts the mood on busy days."),
    ("Generous 125ml size", "plenty to spray freely every day."),
    ("Soft, creamy finish", "coconut and musk round off the fruit and flowers beautifully."),
    ("Easy gift choice", "an approachable scent for anyone who loves bright, feminine fragrances.")],
   [("What does 5th Avenue NYC Vibe smell like?", "Like a basket of ripe summer fruit and fresh flowers: juicy pear and nectarine, then jasmine, freesia and rose, softened by creamy coconut and musk."),
    ("Is it a summer fragrance?", "Its fruity, airy character makes it perfect for spring and summer, but it is light and cheerful enough to wear all year for daytime and weekends."),
    ("How is it different from classic 5th Avenue?", "Classic 5th Avenue is a more traditional floral; NYC Vibe is fruitier and more playful, with pear and nectarine up front and a soft coconut-musk base.")],
   "", "Elizabeth Arden 5th Avenue NYC Vibe EDP 125ml – Women's Floral Fruity",
   "Shop Elizabeth Arden 5th Avenue NYC Vibe 125ml Eau de Parfum for women. A floral fruity with pear, nectarine, jasmine, freesia, coconut and musk.",
   ["Floral", "Fruity"], ["Floral", "Fruity", "Jasmine", "Rose"], "5th Avenue NYC Vibe", volume="125ml / 4.2 fl oz", **EDP)
P[-1]["note"] = ("125ml EDP = Superdrug + Galaxus + Proshop + Lloyds + Tesco + FragranceNet; EAN 085805378622 = Galaxus + Proshop. Superdrug/Proshop show it unavailable, Parfumo/Galaxus call it limited edition. "
                 "Notes = Parfumo + FragranceNet + Lloyds + Proshop + Galaxus (Perfume.com and generic Superdrug/Tesco copy differ – ignored). Floral fruity = Proshop + Galaxus. Perfumer Gabriela Chelariu = Parfumo + Lloyds. "
                 "Qty 2 (Clean Variant now 2; plan said 3). Women = supplier + retailers." + AW)

# ---------------------------------------------------------------- 5 COSRX The Peptide Collagen Hydrogel Eye Patch 60
item("Skincare", "8809598456983", "COSRX The Peptide Collagen Hydrogel Eye Patch – 60 Patches", CX, "Unisex", "25.49", 3,
     "Eye Patches", "60", "pcs", "eye-cream", GPC["skin-care"], {"product-form": ["Gel"]},
     [CX, "Unisex", "Skincare", "Eye Care", "Eye Patches", "Peptide Collagen", "Peptides", "Depuffing", "Korean Skincare"],
     ("COSRX Peptide Collagen Hydrogel Eye Patch – 60 Patches",
      "Shop COSRX The Peptide Collagen Hydrogel Eye Patch, 60 patches. Pink hydrogel patches with peptides, collagen and caffeine for puffy, tired eyes."),
     "Cooling pink hydrogel patches packed with peptides, collagen and caffeine – a ten-minute refresh for puffy, tired-looking eyes.",
     "COSRX The Peptide Collagen Hydrogel Eye Patch is a jar of 60 patches (30 pairs) for all skin types, designed to target puffiness, dark circles and the look of fine lines around the eyes. "
     "Each pink hydrogel patch is infused with a blend of four peptides and low-molecular collagen to support firmness and elasticity, while caffeine helps reduce the look of puffiness. "
     "Niacinamide helps brighten the look of dark circles, and hyaluronic acid keeps the delicate eye area hydrated, so skin looks smoother and more awake after about ten minutes.",
     [keys(("Four peptides and low-molecular collagen", "support firmness and elasticity around the eyes."),
           ("Caffeine", "helps reduce the look of under-eye puffiness."),
           ("Niacinamide", "helps brighten the appearance of dark circles."),
           ("Hyaluronic acid", "hydrates the delicate eye area.")),
      how("Cleanse and dry your skin.",
          "Place a patch under each eye – or on the outer corners for crow's feet.",
          "Leave on for 10–20 minutes, then remove.",
          "Gently pat any remaining essence into the skin. Use 3–5 times a week.")],
     [("Brand", CX), ("Product Name", "The Peptide Collagen Hydrogel Eye Patch"), ("Product Type", "Hydrogel eye patches"),
      ("Quantity", "60 patches (30 pairs)"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Best For", "Puffy mornings, tired eyes and a quick pre-event refresh")],
     [("Ten-minute refresh", "a quick way to look brighter and more awake before work or an event."),
      ("Firming peptide blend", "four peptides plus collagen focus on the look of fine lines."),
      ("Depuffing and brightening", "caffeine and niacinamide work together on puffiness and dark circles."),
      ("Great value jar", "60 patches give you weeks of regular use.")],
     [("How long should I leave the patches on?", "COSRX recommends 10–20 minutes. Remove them and pat in any leftover essence – there is no need to rinse."),
      ("Can I use them on areas other than under the eyes?", "Yes. As well as under the eyes, they can be placed on the outer corners of the eyes to target crow's feet."),
      ("Are they suitable for sensitive skin?", "They are designed for all skin types and are free from parabens and phthalates. They do contain a small amount of fragrance, so patch test first if you are sensitive to it.")],
     "done",
     "Official name 'The Peptide Collagen Hydrogel Eye Patch' (supplier's 'Pink' = reseller name only; patches are pink) = cosrx.com + Ulta + Sephora + Cult Beauty. 60 patches / 30 pairs = COSRX + Ulta + Cult Beauty + Sephora. "
     "Barcode 8809598456983 not found online. Peptides+collagen firming, caffeine depuffing, hyaluronic acid = COSRX + Cult Beauty; niacinamide = COSRX + Sephora + Cult Beauty; all skin types = COSRX + Ulta; "
     "how to use = COSRX + Ulta + Cult Beauty; paraben/phthalate free = Sephora + Ulta; contains <1% fragrance = Sephora. Clinical % figures brand-only – not used. Unisex = supplier.")

# ---------------------------------------------------------------- 6 Elizabeth Arden Advanced Ceramide Capsules 30
item("Skincare", "0085805197865", "Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum – 30 Capsules", EA, "Women", "28.49", 1,
     "Anti-Ageing Serum", "30", "capsules", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [EA, "Women", "Skincare", "Face Serum", "Ceramide Capsules", "Ceramides", "Anti-Ageing", "Firming"],
     ("Elizabeth Arden Advanced Ceramide Capsules Serum – 30 Capsules",
      "Shop Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum, 30 capsules. A silky ceramide serum for smoother, firmer-looking skin."),
     "Single-dose capsules of silky ceramide serum that help smooth, firm and hydrate – fresh every time you twist one open.",
     "Elizabeth Arden Advanced Ceramide Capsules Daily Youth Restoring Serum comes as 30 single-dose capsules of a lightweight, silky serum for face and neck. "
     "Each capsule is sealed against light and air, so the formula is fresh with every use. "
     "At its heart are ceramides 1, 3 and 6 II – skin-identical lipids that help support and fortify the skin's moisture barrier – so skin feels hydrated and looks smoother and firmer, with the appearance of lines and wrinkles reduced. "
     "The capsules themselves are biodegradable.",
     [keys(("Ceramides 1, 3 and 6 II", "skin-identical lipids that help support and fortify the moisture barrier."),
           ("Supporting lipids and oils", "including cholesterol, phytosphingosine, vitamin E and tsubaki (camellia) oil."),
           ("Retinyl palmitate", "a vitamin A derivative included in the formula.")),
      how("Twist the tab of one capsule twice to open it.",
          "Squeeze the serum onto your fingertips.",
          "Smooth over cleansed face and neck, morning and night.",
          "Follow with your moisturiser. Avoid the eye area.")],
     [("Brand", EA), ("Product Name", "Advanced Ceramide Capsules Daily Youth Restoring Serum"), ("Product Type", "Single-dose face serum capsules"),
      ("Quantity", "30 capsules"), ("Gender", "Women"), ("Skin Type", "All skin types"),
      ("Best For", "A morning and evening anti-ageing step for smoother, firmer-looking skin")],
     [("Fresh in every dose", "sealed capsules protect the serum from light and air until you open them."),
      ("Barrier-supporting ceramides", "skin-identical lipids help skin hold on to moisture."),
      ("Smoother, firmer look", "helps reduce the appearance of lines and wrinkles with regular use."),
      ("Travel-friendly", "pre-measured capsules are mess-free and easy to pack.")],
     [("How many capsules do I use?", "One capsule per application is enough for face and neck. Used morning and night, a pack of 30 lasts around two weeks."),
      ("Is it suitable for sensitive skin?", "Elizabeth Arden says it suits all skin types, including sensitive. Keep it away from the eyes and patch test first if your skin is very reactive."),
      ("Where does it go in my routine?", "Apply it after cleansing and before moisturiser – and, in the morning, before your SPF.")],
     "done",
     "Barcode 085805197865 = 30 caps on elizabetharden.co.uk (SKU A0142111; 60 caps = 085805574598). Name + 30 caps = brand + Boots + Sephora UK + Cult Beauty. "
     "Ceramides 1, 3, 6 II barrier = brand + Sephora UK + Boots + Cult Beauty; other INCI (cholesterol, phytosphingosine, vitamin E, tsubaki oil, retinyl palmitate) = brand + Ulta + Escentual (functions brand-only – kept neutral). "
     "Sealed against light/air = brand + Cult Beauty; biodegradable capsules = brand + Ulta; smoother/firmer/hydrated = Boots + Cult Beauty + Escentual; all skin types = brand + Ulta; how to use = brand + Sephora UK + Cult Beauty + Escentual. "
     "Clinical % claims, fragrance/preservative-free (brand-only) not used. Not gender-marketed (trials on women) – supplier Women kept. Not the 'Gold' Ceramide Capsules.")

# ---------------------------------------------------------------- 7 Bobbi Brown Intensive Skin Serum Concealer 7ml Sand
item("Makeup", "0716170145686", "Bobbi Brown Intensive Skin Serum Concealer 7ml – Sand", BB, "Unisex", "24.99", 2,
     "Concealer", "7", "ml", "concealer", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Concealer", "Under-Eye", "Serum Concealer", "Intensive Skin Serum", "Sand"],
     ("Bobbi Brown Intensive Skin Serum Concealer 7ml – Sand",
      "Shop Bobbi Brown Intensive Skin Serum Concealer 7ml in Sand: a lightweight under-eye concealer that brightens and hydrates for a natural, luminous look."),
     "A lightweight, skincare-infused concealer that brightens tired under-eyes with natural-looking luminosity.",
     "Bobbi Brown Intensive Skin Serum Concealer 7ml in Sand is an under-eye concealer for everyone that combines weightless coverage with skincare benefits. "
     "Its fluid serum texture glides on with a doe-foot applicator and blends easily, brightening the eye area for a fresh, natural-looking finish rather than a heavy, cakey one. "
     "The formula features Indian tree root and bamboo grass, chosen to help counteract the look of dark circles and imperfections, alongside cordyceps mushroom extract to boost moisture and nourishment.",
     [keys(("Indian tree root and bamboo grass", "help counteract the look of dark circles and imperfections."),
           ("Cordyceps mushroom extract", "part of the blend that boosts moisture and nourishment."),
           ("Serum base", "a lightweight, hydrating texture that brightens without feeling heavy.")),
      how("Apply a thin layer under the eye, up to the lash line, with the doe-foot applicator.",
          "Pat gently with your fingertips.",
          "Blend with a concealer brush (sold separately), building up only where needed.",
          "For deeper shadows, apply over a corrector.")],
     [("Brand", BB), ("Product Name", "Intensive Skin Serum Concealer"), ("Shade", "Sand"), ("Product Type", "Serum concealer"),
      ("Volume", "7ml"), ("Gender", "Unisex"), ("Finish", "Natural, luminous"),
      ("Best For", "Brightening dark circles and tired-looking eyes, every day")],
     [("Instantly brighter eyes", "lifts the under-eye area so you look more rested."),
      ("Weightless feel", "a serum texture that blends in easily and feels comfortable."),
      ("Natural luminosity", "a radiant finish that looks like skin, not makeup."),
      ("Skincare inside", "botanical extracts help hydrate and nourish the delicate eye area.")],
     [("What finish does it give?", "A natural, luminous finish with weightless coverage – it brightens and evens rather than masking the skin."),
      ("How do I get the best result under the eyes?", "Use a thin layer, pat with your fingertips, then blend with a concealer brush. Add a second thin layer only where shadows are deepest."),
      ("Can I wear it over a corrector?", "Yes. For darker circles, apply a corrector first to neutralise the shadow, then this concealer on top to brighten and blend.")],
     "needs-review",
     "NEEDS REVIEW: size/version – 7ml = older 'Intensive Skin Serum Concealer' (Selfridges only; current reformulation is 6ml per John Lewis + Zalando + Notino + Lookfantastic). Barcode 0716170145686 not found online; "
     "shade number '05' not confirmed (Zalando contradicts itself) – titled 'Sand'. Please check the pack for size and shade number. "
     "Indian tree root + bamboo grass, brightens/hydrates, weightless = Selfridges + Lookfantastic (old version); cordyceps = Lookfantastic + John Lewis; how to use = Selfridges + Lookfantastic + John Lewis + Bluemercury. "
     "Free-from claims and skin-type claims are for the new version only – not used. Shade description not found. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Bobbi Brown Lip Gloss 7ml Petal
item("Makeup", "0716170090924", "Bobbi Brown Lip Gloss 7ml – Petal", BB, "Women", "23.49", 1,
     "Lip Gloss", "7", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Women", "Makeup", "Lip Gloss", "Classic Lip Gloss", "Petal", "High Shine", "Hydrating"],
     ("Bobbi Brown Lip Gloss 7ml – Petal",
      "Shop Bobbi Brown Lip Gloss 7ml in Petal: a classic high-shine gloss with avocado, jojoba and chamomile oils and aloe to keep lips soft and hydrated."),
     "Bobbi Brown's classic high-shine gloss, softened with nourishing oils for comfortable, glossy lips.",
     "Bobbi Brown Lip Gloss 7ml in Petal is the brand's classic high-shine lip gloss, made to be worn on its own or layered over lipstick. "
     "It gives lips a glossy, polished finish with comfortable colour, while avocado, jojoba and chamomile oils and aloe extract help keep them soft and hydrated and resist dryness. "
     "It has a light vanilla scent.",
     [keys(("Avocado, jojoba and chamomile oils", "help keep lips soft and comfortable."),
           ("Aloe extract", "helps keep lips hydrated and resist dryness.")),
      how("Apply to clean, bare lips for a glossy wash of colour.",
          "Or layer over lipstick or lip liner to add shine.",
          "Reapply through the day as you like.")],
     [("Brand", BB), ("Product Name", "Lip Gloss"), ("Shade", "Petal"), ("Product Type", "Lip gloss"),
      ("Volume", "7ml"), ("Gender", "Women"), ("Finish", "High shine"),
      ("Best For", "Everyday shine on its own, or topping lipstick for evenings")],
     [("High-shine finish", "a glossy, polished look that catches the light."),
      ("Comfortable wear", "nourishing oils and aloe keep lips soft rather than sticky-dry."),
      ("Wear it two ways", "alone for a quick, easy look or over lipstick for extra shine."),
      ("A Bobbi Brown classic", "the brand's signature gloss – a lovely little gift or stocking filler.")],
     [("Can I wear it over lipstick?", "Yes. It works on bare lips or layered over lipstick or lip liner to add shine."),
      ("Does it keep lips moisturised?", "It contains avocado, jojoba and chamomile oils and aloe extract to help keep lips soft and hydrated and resist dryness."),
      ("Is it scented?", "Yes, it has a light vanilla scent.")],
     "needs-review",
     "NEEDS REVIEW: barcode 0716170090924 and shade number '03' not found online; Petal shade descriptions only from reviewers (baby pink / pinky nude) – colour not described. Classic Lip Gloss looks discontinued at Macy's + Lookfantastic. "
     "7ml = Lookfantastic (+ Macy's 0.24oz); high shine, avocado/jojoba/chamomile oils + aloe = Macy's + Beautylish + Lookfantastic; vanilla scent = Macy's + Beautylish; how to use = Macy's + Lookfantastic. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Yardley Fig Leaf & Juniper Botanical Hand Wash 500ml
HWASH = ("hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]})
item("Bath & Body", "5056179303515", "Yardley Fig Leaf & Juniper Botanical Hand Wash 500ml", YL, "Unisex", "13.99", 5,
     "Hand Wash", "500", "ml", *HWASH,
     [YL, "Unisex", "Bath & Body", "Hand Wash", "Fig Leaf & Juniper", "Botanical", "Liquid Soap"],
     ("Yardley Fig Leaf & Juniper Botanical Hand Wash 500ml – Unisex",
      "Shop Yardley Fig Leaf & Juniper Botanical Hand Wash 500ml. A gentle, refreshing everyday hand wash that leaves hands soft. Free UK delivery over £40."),
     "A fresh, green botanical hand wash – the crisp scent of fig leaf and juniper at every sink.",
     "Yardley Fig Leaf & Juniper Botanical Hand Wash 500ml is a gentle, unisex hand wash for everyday use. "
     "It cleanses without fuss and leaves hands feeling soft and nourished, with a light, refreshing scent of green fig leaf and crisp juniper. "
     "The generous 500ml pump bottle is made for busy kitchens and bathrooms.",
     [("Scent", "<p>Green fig leaf and fresh juniper – light, refreshing and invigorating.</p>"),
      how("Pump a little into wet hands.", "Lather well.", "Rinse thoroughly.")],
     [("Brand", YL), ("Product Name", "Fig Leaf & Juniper Botanical Hand Wash"), ("Product Type", "Liquid hand wash"),
      ("Volume", "500ml"), ("Gender", "Unisex"), ("Scent", "Fig leaf & juniper"),
      ("Best For", "Everyday use in the kitchen, bathroom or guest cloakroom")],
     [("Refreshing scent", "fig leaf and juniper bring a clean, green lift to hand washing."),
      ("Gentle for daily use", "leaves hands feeling soft rather than stripped."),
      ("Generous size", "a 500ml pump bottle that lasts."),
      ("Looks good by the sink", "a smart Yardley bottle for bathroom or kitchen.")],
     [("What does Fig Leaf & Juniper smell like?", "Fresh and green: the leafy, slightly sweet note of fig leaf with the crisp, clean lift of juniper."),
      ("Is it gentle enough for frequent hand washing?", "It is designed as a gentle botanical hand wash for everyday use, leaving hands feeling soft and nourished."),
      ("Who is it for?", "Everyone – it is a unisex scent that suits a shared family bathroom, kitchen or guest cloakroom.")],
     "done",
     "GTIN 5056179303515 = Welzo ('Yardley London Deluxe Fig Leaf and Juniper Botanical Hand Wash 500ml'); Yardley UK URL slug 'fig-leaf-juniper-botanical-hand-wash-500ml' (page did not load). Supplier/resellers say 'Milk Botanical Hand Wash' (McGrocer, Cosmetify, The Beauty Store, Red Label) – titled without 'Milk' per barcode + brand slug. "
     "Gentle, daily use, soft/nourished hands = Cosmetify + The Beauty Store + Welzo; scent fig leaf + juniper, refreshing = same. No ingredient list found; 96% natural, cruelty-free, made in UK single-source – not used. Unisex = supplier + Red Label.")

# ---------------------------------------------------------------- 10 Yardley Gardenia & Cassis Body Spray 75ml
MIST = ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
        "olfactory-family": ["Floral", "Fruity"], "fragrance": ["Floral", "Fruity", "Jasmine", "Rose", "Sandalwood"]})
item("Bath & Body", "5056179305373", "Yardley Gardenia & Cassis Body Spray 75ml", YL, "Women", "12.99", 5,
     "Body Spray", "75", "ml", *MIST,
     [YL, "Women", "Bath & Body", "Body Spray", "Gardenia & Cassis", "Fruity Floral"],
     ("Yardley Gardenia & Cassis Body Spray 75ml – Women's Fruity Floral",
      "Shop Yardley Gardenia & Cassis Body Spray 75ml for women. A light fruity floral body spray with blackcurrant, gardenia, jasmine, rose and sandalwood."),
     "A light, fruity floral body spray – juicy blackcurrant and mandarin over creamy gardenia and soft sandalwood.",
     "Yardley Gardenia & Cassis Body Spray 75ml is a body spray for women, carrying the same fruity white-floral scent as the Gardenia & Cassis Eau de Toilette. "
     "It opens bright and juicy with blackcurrant (cassis), mandarin peel and pear flowers. "
     "Creamy gardenia leads the heart alongside jasmine, rose and plum, and the scent settles on a soft, warm base of ambergris, patchouli and sandalwood. "
     "The handbag-sized can makes it easy to refresh through the day.",
     [("Fragrance Notes", kd([("Top", "Blackcurrant, Mandarin Peel, Pear Flowers"), ("Heart", "Gardenia, Jasmine, Plum, Rose"),
                              ("Base", "Ambergris, Patchouli, Sandalwood")])),
      how("Hold the can a short distance from the body and spray onto the neck, wrists and body.", "Reapply whenever you want a refresh.")],
     [("Brand", YL), ("Product Name", "Gardenia & Cassis Body Spray"), ("Product Type", "Body spray"),
      ("Volume", "75ml"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Everyday freshness, the gym bag and top-ups on the go; spring and summer")],
     [("Matches the EDT", "the same Gardenia & Cassis scent, ideal for layering or wearing on its own."),
      ("Light and uplifting", "a juicy fruity floral that feels fresh rather than heavy."),
      ("Handbag-sized", "a 75ml can for quick refreshes at work, the gym or on the go."),
      ("Little treat or stocking filler", "an affordable gift for anyone who loves Yardley.")],
     [("What does Gardenia & Cassis smell like?", "Juicy and bright at first with blackcurrant and mandarin, then a creamy bouquet of gardenia, jasmine and rose, drying down to soft sandalwood and patchouli."),
      ("Can I layer it with the Eau de Toilette?", "Yes – it shares the scent of the Gardenia & Cassis Eau de Toilette, so you can use the spray all over and add the EDT to pulse points for a longer-lasting trail."),
      ("Is it a good gift?", "Yes – it is an affordable, pretty fruity floral that makes a lovely stocking filler or little treat, especially for someone who already enjoys Yardley.")],
     "done",
     "EAN 5056179305373 = Superdrug (marketplace, 'Yardley Ladies Gardenia & Cassis Body Spray Women's Mist 75ml') + Qogita; Notino image code matches. Same scent as EDT, handbag-sized = Superdrug ('deodorises' single-source – not used); light fruity floral = Superdrug + Afro Hair Boutique + Qogita. "
     "Notes = Cosmetify + Afro Hair Boutique (body-spray pages; EDT notes on Yardley blog differ slightly). Vegan/cruelty-free stated for EDT only – not claimed. Women = supplier + Superdrug + Notino.")

write_outputs()
