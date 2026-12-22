import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
CHL, CR, CRO, CU, DA, EL, AV = "Chloé", "Clean Reserve", "Cristiano Ronaldo", "Cuba", "Davidoff", "Elemis", "Aveda"

# ---------------------------------------------------------------- 1 Chloé Nomade Jasmin Naturel Intense 50ml
frag(bc="3616303459666", vendor=CHL, title="Chloé Nomade Jasmin Naturel Eau de Parfum Intense 50ml", gender="Women", size="50", price="50.99", qty=5,
     pyr=[("Top", "Jasmine"), ("Heart", "Date Accord"), ("Base", "Patchouli")],
     family="Floral · Gourmand", best_for="Days out, dinners and evenings, all year round – especially spring and summer evenings",
     hook="A radiant, sun-warmed jasmine softened by a sweet date accord and grounded in earthy patchouli.",
     opening="Chloé Nomade Jasmin Naturel Eau de Parfum Intense 50ml is a floral fragrance for women by perfumer Caroline Dumur, and a richer, deeper take on the Nomade line. "
             "It opens directly on jasmine – luminous and generous rather than sharp – so the flower the name promises is there from the very first spray. "
             "As it settles, a soft, fruity-sweet date accord brings a gourmand glow to the heart, rounding the jasmine out with warmth. "
             "It dries down on patchouli, which gives the floral an earthy, sensual base and keeps it close to the skin. "
             "The formula is made with 100% natural-origin fragrance and, as an intense eau de parfum, it is designed to be long-lasting.",
     love=[("Jasmine at its most natural", "a 100% natural-origin fragrance that puts real floral radiance front and centre."),
           ("Warm, not heady", "the date accord turns classic jasmine into something soft, sweet and easy to wear."),
           ("Made to last", "the intense eau de parfum concentration gives a rich, lasting trail."),
           ("The Nomade bottle", "the signature rounded bottle with its braided neck, made with 15% recycled glass.")],
     faqs=[("What does Nomade Jasmin Naturel Intense smell like?", "Like jasmine warmed by the sun: bright and floral at first, then softly sweet as the date accord comes through, settling into earthy patchouli."),
           ("Is it a good gift?", "Yes. It suits someone who loves white flowers and soft, warm sweetness, and the Nomade bottle makes it feel special to unwrap."),
           ("Is it vegan?", "Chloé describes the formula as vegan, with a 100% natural-origin fragrance.")],
     note="EAN 3616303459666 = The Perfume Shop (50ml). Name 'Nomade Jasmin Naturel Eau de Parfum Intense' = chloe.com + Sephora FR. Perfumer Caroline Dumur = Chloé + TPS + Sephora FR + Notino. "
          "Notes agreed (jasmine / date accord / patchouli) = TPS + Sephora FR + Notino; Chloé puts date in the top and adds vanilla + sandalwood as heart – left out of the notes list. "
          "Floral = TPS + Sephora FR (gourmand facet Notino/TPS). 100% natural origin = Chloé + TPS + Sephora; vegan = Chloé + Sephora FR; 15% recycled glass = Chloé + TPS. Launch year not confirmed – left out. Women = supplier + Notino.",
     seo_t="Chloé Nomade Jasmin Naturel Eau de Parfum Intense 50ml – Women's",
     seo_d="Shop Chloé Nomade Jasmin Naturel Eau de Parfum Intense 50ml for women. A radiant floral of jasmine, sweet date and patchouli. Free UK delivery over £40.",
     of=["Floral", "Gourmand"], fr=["Jasmine", "Floral"], pname="Nomade Jasmin Naturel Intense", concl="Eau de Parfum Intense")

# ---------------------------------------------------------------- 2 Clean Reserve H2Eau Musk Noir 100ml
H2 = ("Water-based, alcohol-free formula",)
frag(bc="0874034013745", vendor=CR, title="Clean Reserve H2Eau Musk Noir Eau de Parfum 100ml", gender="Unisex", size="100", price="30.99", qty=5,
     pyr=[("Top", "Lily, Violet, Musk"), ("Heart", "Musk, Vanilla, Amber"), ("Base", "Sandalwood, Patchouli, Musk")],
     family="Amber · Musk", best_for="Evenings, cosy nights in and cooler months – or close, comforting everyday wear",
     hook="A soft, dark musk where lily and violet melt into vanilla, amber and creamy sandalwood.",
     opening="Clean Reserve H2Eau Musk Noir Eau de Parfum 100ml is a unisex amber musk fragrance from Clean Reserve's H2Eau collection. "
             "It opens with a delicate floral veil of lily and violet, already threaded with musk. "
             "The heart deepens the 'noir' side of the name, as musk wraps around warm vanilla and amber for a smooth, enveloping feel. "
             "It dries down on sandalwood and patchouli, with musk running all the way through to keep it soft and skin-like. "
             "Unlike most perfumes, H2Eau scents use a water-based, alcohol-free formula, so the fragrance feels gentle on the skin.",
     love=[("Musk from start to finish", "it appears in every stage, giving a seamless, second-skin warmth."),
           ("Gentle, water-based formula", "alcohol-free, so it feels soft rather than sharp when sprayed."),
           ("Shareable scent", "a unisex musk that suits anyone who likes warm, understated fragrance."),
           ("Cosy evening wear", "vanilla, amber and sandalwood make it a comforting choice for cooler nights.")],
     faqs=[("What does Musk Noir smell like?", "Like a warm, soft blanket of musk – a touch of lily and violet at first, then vanilla and amber, settling into creamy sandalwood."),
           ("What does H2Eau mean?", "H2Eau is Clean Reserve's water-based collection: the fragrances are made without alcohol, using water as the base instead."),
           ("Can men wear it?", "Yes. It is a unisex scent, and its musky, woody warmth works equally well on everyone.")],
     note="Supplier 'Clean H2Eau Musk Noir' = Clean Reserve H2Eau Musk Noir (cleanbeauty.com + Lyko + Kohl's). EAN 0874034013745 not found online. "
          "Notes = cleanbeauty.com + Lyko (identical tiers; Lyko copy may repeat the brand) + Kohl's key notes lily/musk/sandalwood; Parfumo lists a completely different flat list (ambroxan, bergamot, coconut…) – not used, please check box. "
          "Amber Musk = Clean + Lyko. Water-based alcohol-free = Lyko + Cosmetics & Toiletries (Dec 2023) + Clean. Vendor written as 'Clean Reserve' (brand line). Unisex = supplier (brand states no gender).",
     seo_t="Clean Reserve H2Eau Musk Noir Eau de Parfum 100ml – Unisex Amber Musk",
     seo_d="Shop Clean Reserve H2Eau Musk Noir 100ml Eau de Parfum, unisex. A water-based amber musk of lily, vanilla and sandalwood. Free UK delivery over £40.",
     of=["Musky", "Oriental"], fr=["Vanilla", "Sandalwood"], pname="H2Eau Musk Noir",
     extra_specs=[("Formula", "Water-based, alcohol-free")])

# ---------------------------------------------------------------- 3 Clean Reserve H2Eau Nectarine Petal 100ml
frag(bc="0874034013752", vendor=CR, title="Clean Reserve H2Eau Nectarine Petal Eau de Parfum 100ml", gender="Unisex", size="100", price="30.99", qty=5,
     pyr=[("Top", "Nectarine, Golden Chamomile, Bergamot"), ("Heart", "Peach Blossom, Osmanthus, Maracuja"), ("Base", "Musk, White Wood, Amber")],
     family="Fruity · Musk", best_for="Daytime, weekends and holidays, spring and summer",
     hook="A juicy, sunlit fruity musk of ripe nectarine, peach blossom and soft white woods.",
     opening="Clean Reserve H2Eau Nectarine Petal Eau de Parfum 100ml is a unisex fruity musk fragrance from Clean Reserve's water-based H2Eau collection. "
             "True to its name, it opens on luscious nectarine, brightened by bergamot and a gentle, honeyed touch of golden chamomile. "
             "The heart turns petal-soft as peach blossom and apricot-like osmanthus bloom alongside a tangy hint of maracuja. "
             "It settles into a clean, comforting base of musk, white wood and amber that keeps the fruit smooth rather than sugary. "
             "Its alcohol-free, water-based formula gives it a light, gentle feel on the skin.",
     love=[("Fruit that feels fresh", "nectarine and maracuja are juicy and bright without tipping into sweetness."),
           ("Soft on skin", "a water-based, alcohol-free formula for a gentle spritz."),
           ("Warm-weather favourite", "made for sunny days, holidays and relaxed weekends."),
           ("Easy to share", "a unisex scent that suits anyone who loves a light, fruity musk.")],
     faqs=[("What does Nectarine Petal smell like?", "Like biting into a ripe nectarine on a summer morning – juicy and bright, then softly floral with peach blossom, finishing on clean musk and white woods."),
           ("Is it very sweet?", "Not overly. The fruit is fresh and juicy, and the musk, white wood and amber base keeps it smooth and balanced."),
           ("Is it alcohol-free?", "Yes. Like all H2Eau fragrances, it uses a water-based formula instead of alcohol.")],
     note="Supplier 'Clean Reserve H2Eau Nectarine Petal' = cleanbeauty.com + Lyko + Kohl's. EAN 0874034013752 not found online. "
          "Notes = cleanbeauty.com + Lyko (identical tiers; Lyko may repeat the brand) + Kohl's key notes nectarine/peach blossom/musk. Fruity Musk = Clean + Lyko (Kohl's 'fruity florals'). "
          "Water-based alcohol-free = Lyko + Cosmetics & Toiletries + Clean INCI (Aqua first). Vendor 'Clean Reserve'. Unisex = supplier (no source states gender).",
     seo_t="Clean Reserve H2Eau Nectarine Petal Eau de Parfum 100ml – Unisex",
     seo_d="Shop Clean Reserve H2Eau Nectarine Petal 100ml Eau de Parfum, unisex. A water-based fruity musk with nectarine, peach blossom and amber. Free UK delivery.",
     of=["Fruity", "Musky"], fr=["Fruity", "Floral"], pname="H2Eau Nectarine Petal",
     extra_specs=[("Formula", "Water-based, alcohol-free")])

# ---------------------------------------------------------------- 4 CR7 Game On Gift Set
frag(bc="5060524511012", vendor=CRO, title="Cristiano Ronaldo CR7 Game On Eau de Toilette 50ml Gift Set with 150ml Shower Gel", gender="Men", size="50", price="29.99", qty=5,
     pyr=[("Top", "Apple, Papaya, Cardamom, Icy Accord"), ("Heart", "Elemi, Violet, Lavender"), ("Base", "Cedarwood, Cashmere Wood, Guaiac Wood, Tonka Bean")],
     family="Aromatic · Woody · Fruity", best_for="Evenings and nights out, all year round – and Christmas or birthday gifting",
     hook="An icy, fruity-spiced aromatic woody scent – crisp apple and cardamom over lavender, cedar and tonka – boxed with a matching shower gel.",
     opening="The Cristiano Ronaldo CR7 Game On Gift Set pairs a 50ml Eau de Toilette for men with a 150ml shower gel in the same scent. "
             "Game On opens with a cool burst of apple and papaya, sharpened by cardamom and an icy accord for an energising, fresh start. "
             "The heart becomes aromatic and smooth as elemi, violet and lavender come through. "
             "It finishes warm and woody, with cedarwood, cashmere wood and guaiac wood softened by sweet tonka bean. "
             "Using the shower gel first and then the fragrance is an easy way to build the scent for a night out.",
     love=[("Ready-made present", "fragrance and shower gel together in one gift box."),
           ("Cool start, warm finish", "an icy, fruity opening that dries down to smooth, sweet woods."),
           ("Night-out energy", "a confident, sporty-meets-evening character."),
           ("Layer the scent", "shower with the gel, then spray, for a fuller trail.")],
     faqs=[("What is in the CR7 Game On Gift Set?", "A 50ml CR7 Game On Eau de Toilette spray and a 150ml CR7 Game On shower gel."),
           ("What does CR7 Game On smell like?", "Fresh and cool at first, with apple, papaya and an icy, spicy cardamom edge, then aromatic lavender and violet, settling into warm woods and sweet tonka."),
           ("Who would this gift suit?", "A man who likes fresh but warm, modern fragrances – a fan of Cristiano Ronaldo or anyone wanting a ready-wrapped Christmas or birthday present.")],
     note="EAN 5060524511012 = Superdrug (50ml EDT + 150ml shower gel); contents also = Cosmetify. Notes = Notino UK + Ferwer agree (apple, papaya, cardamom, icy accord / elemi, violet, lavender / cedar, cashmere wood, guaiac, tonka); "
          "juniper (tier differs) and sugar (Notino only) left out. Superdrug set page + FragranceNet give different notes – not used, please check box. Aromatic woody = Notino; fruity = Ferwer. "
          "Launch year / perfumer not confirmed (2017 vs 2020) – left out. Men = supplier + sources.",
     seo_t="Cristiano Ronaldo CR7 Game On Eau de Toilette 50ml Gift Set – Men's",
     seo_d="Shop the CR7 Game On Gift Set for men: 50ml Eau de Toilette + 150ml shower gel. An aromatic woody scent with apple, cardamom, lavender and tonka.",
     of=["Aromatic", "Woody", "Fruity"], fr=["Woody", "Fruity", "Lavender"], pname="CR7 Game On Gift Set",
     volume="50ml Eau de Toilette + 150ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 5 Cuba Authentic Tasty 100ml
frag(bc="5425039222073", vendor=CU, title="Cuba Authentic Tasty Eau de Parfum 100ml", gender="Women", size="100", price="18.99", qty=1,
     pyr=[("Top", "Pear, Ambrette"), ("Heart", "Iris, Rose"), ("Base", "Cedarwood, Musk")],
     family="Floral · Woody · Musky", best_for="Everyday wear, the office and daytime outings, all year round",
     hook="A soft, clean floral musk – juicy pear and ambrette over powdery iris, rose and warm cedar.",
     opening="Cuba Authentic Tasty Eau de Parfum 100ml is a floral woody musk fragrance for women from Cuba Paris. "
             "It opens with a light, fruity freshness of pear, given a clean, musky softness by ambrette. "
             "The heart is velvety and gently powdery, where iris meets rose for a classic, feminine floral character. "
             "It dries down on cedarwood and musk, leaving a warm, skin-close finish that stays soft rather than heavy. "
             "Generous in size and easy to wear, it is an affordable everyday signature.",
     love=[("Soft and clean", "pear and ambrette give a fresh, musky lift that never feels loud."),
           ("Powdery florals", "iris and rose add a polished, feminine touch."),
           ("Big bottle, small price", "a 100ml eau de parfum that is easy to wear every day."),
           ("Easy gift", "a safe, pretty choice for someone who likes soft floral scents.")],
     faqs=[("What does Cuba Authentic Tasty smell like?", "A gentle, clean floral: a juicy hint of pear at first, then soft, powdery iris and rose, ending in warm cedar and musk."),
           ("Is it suitable for everyday wear?", "Yes. It is soft and musky rather than overpowering, so it works well for the office, daytime and casual evenings."),
           ("Is it a good gift?", "Yes – a 100ml eau de parfum with an easy-to-love floral musk scent makes an affordable present for birthdays or Christmas.")],
     note="Supplier 'Cuba Paris AuthenticTasty' = Cuba Authentic Tasty for Women EDP 100ml: EAN 5425039222073 = Superdrug; name/size also TJ Hughes + Ferwer. "
          "Notes = Parfumo + TJ Hughes + Ferwer agree (pear, ambrette / iris, rose / cedar, musk); Makeup.uk top differs; Superdrug's notes match no other source – not used. "
          "Floral woody musk = TJ Hughes + Ferwer. Launch 2022 (TJ Hughes + Ferwer) not used. Women = supplier + sources.",
     seo_t="Cuba Authentic Tasty Eau de Parfum 100ml – Women's Floral Musk",
     seo_d="Shop Cuba Authentic Tasty 100ml Eau de Parfum for women. A soft floral woody musk with pear, ambrette, iris, rose and cedar. Free UK delivery over £40.",
     of=["Floral", "Woody", "Musky"], fr=["Floral", "Rose", "Fruity"], pname="Authentic Tasty")

# ---------------------------------------------------------------- 6 Davidoff Cool Water EDT 75ml
frag(bc="3414202000565", vendor=DA, title="Davidoff Cool Water Eau de Toilette 75ml", gender="Men", size="75", price="24.49", qty=5,
     pyr=[("Top", "Mint, Rosemary, Lavender"), ("Heart", "Jasmine, Geranium, Neroli"), ("Base", "Oakmoss, Cedarwood, Musk")],
     family="Aromatic · Aquatic · Fresh", best_for="Daytime, the gym, the office and holidays – spring and summer",
     hook="The classic fresh aquatic for men – cool mint and rosemary over a clean heart of neroli and a mossy, woody base.",
     opening="Davidoff Cool Water Eau de Toilette 75ml is the iconic fresh aquatic fragrance for men, created in 1988 by Pierre Bourdon. "
             "It opens with a cool, invigorating rush of mint, rosemary and lavender that feels like a sea breeze. "
             "The heart stays bright and clean as jasmine, geranium and neroli add a subtle floral freshness. "
             "It dries down on oakmoss, cedarwood and musk, giving the watery freshness a smooth, masculine finish. "
             "Decades on, it remains one of the most recognisable fresh scents a man can wear.",
     love=[("A true classic", "the fresh aquatic that has stayed a favourite since 1988."),
           ("Instant freshness", "cool, minty and herbal – perfect after a shower or the gym."),
           ("Warm-weather hero", "light enough for hot days, holidays and the office."),
           ("Trusted gift", "an easy, crowd-pleasing present for men of any age.")],
     faqs=[("What does Davidoff Cool Water smell like?", "Like a fresh sea breeze: cool mint, rosemary and lavender up front, a clean floral heart, and a smooth oakmoss and cedar base."),
           ("When is the best time to wear Cool Water?", "It shines in spring and summer and in the daytime – after the gym, at the office or on holiday – though many men wear it all year round."),
           ("Is this the original Cool Water for men?", "Yes. This is the original 1988 Cool Water Eau de Toilette for men, not the Woman, Reborn, Wave or Oceanic Edition versions.")],
     note="EAN 3414202000565 = Superdrug (75ml) + Qogita (Cool Water Man EDT 75ml). 1988 = Wikipedia + Parfumo; Pierre Bourdon = Wikipedia (Parfumo only in reviews). "
          "Pyramids differ widely between Superdrug, Parfumo and Wikipedia: shown only notes 2+ sources place in the same tier (mint, rosemary, lavender / jasmine, geranium, neroli / oakmoss, cedar, musk); lavender is heart on Wikipedia; sandalwood (tier conflict) left out. "
          "Aromatic aquatic = Superdrug + Parfumo. Men = supplier + sources.",
     seo_t="Davidoff Cool Water Eau de Toilette 75ml – Men's Fresh Aquatic",
     seo_d="Shop Davidoff Cool Water 75ml Eau de Toilette for men. The classic fresh aquatic fragrance of mint, rosemary and oakmoss. Free UK delivery over £40.",
     of=["Aquatic", "Aromatic", "Fresh"], fr=["Aquatic", "Fresh", "Lavender"], pname="Cool Water", **EDT)

# ---------------------------------------------------------------- 7 Elemis Herbal Lavender Repair Mask 75ml
item("Skincare", "0641628501304", "Elemis Herbal Lavender Repair Mask 75ml", EL, "Women", "36.99", 1,
     "Face Mask", "75", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     [EL, "Women", "Skincare", "Face Mask", "Clay Mask", "Oily Skin", "Combination Skin", "Purifying"],
     ("Elemis Herbal Lavender Repair Mask 75ml – Purifying Face Mask",
      "Shop Elemis Herbal Lavender Repair Mask 75ml, a purifying herbal face mask with lavender, rosemary and thyme oils for oily and combination skin."),
     "A lightweight purifying mask that soaks up excess oil and helps clarify congested, blemish-prone skin.",
     "Elemis Herbal Lavender Repair Mask 75ml is a purifying herbal face mask for women with oily or combination skin. "
     "Its lightweight formula absorbs excess oil to help rebalance the skin and leave it feeling clean and clarified. "
     "Kaolin clay draws out impurities, while essential oils of lavender, rosemary and thyme give the mask its herbal character. "
     "Used once or twice a week, it is a simple treatment for skin that tends to look shiny or congested.",
     [keys(("Kaolin", "a gentle clay that helps absorb excess oil and impurities."),
           ("Lavender essential oil", "part of the herbal blend that gives the mask its name."),
           ("Rosemary and thyme essential oils", "herbal oils traditionally used in purifying skincare.")),
      how("Cleanse the skin first.",
          "Apply an even layer over the face and neck, avoiding the eye area.",
          "Leave on for 10–15 minutes.",
          "Rinse off with warm water. Use once or twice a week.")],
     [("Brand", EL), ("Product Name", "Herbal Lavender Repair Mask"), ("Product Type", "Purifying clay face mask"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Skin Type", "Oily, combination and blemish-prone skin"),
      ("Key Ingredients", "Kaolin; lavender, rosemary and thyme essential oils"), ("Best For", "A weekly purifying treatment")],
     [("Shine control", "absorbs excess oil for a fresher, more balanced look."),
      ("Clearer-feeling skin", "helps purify congested, blemish-prone areas."),
      ("Herbal ritual", "lavender, rosemary and thyme oils make it a calming at-home treatment."),
      ("Quick to use", "just 10–15 minutes, once or twice a week.")],
     [("Which skin types is it for?", "It is designed for oily and combination skin, including skin that is prone to blemishes or congestion."),
      ("How often should I use it?", "Once or twice a week, leaving it on for 10–15 minutes before rinsing with warm water."),
      ("Is it suitable for dry or sensitive skin?", "It is formulated to absorb oil, so it is best suited to oily and combination skin; those with dry or sensitive skin may prefer a hydrating mask. It contains essential oils, so patch test first if you are sensitive.")],
     "done",
     "EAN 0641628501304 not found online. Name/75ml = Lookfantastic + Superdrug + Escentual. Oil-absorbing/purifying/rebalancing = LF + Superdrug; lavender, rosemary, thyme oils = LF + Superdrug; kaolin = Superdrug + Escentual INCI. "
     "Oily/combination = Superdrug + Escentual + LF (blemish-prone LF). How to use (10–15 min, rinse warm water) = LF + Superdrug + Escentual; 1–2x week + avoid eyes = Escentual only. "
     "Superdrug says no longer available online (may be discontinued). Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Elemis Men Daily Moisture Boost 50ml
item("Skincare", "0641628002207", "Elemis Men Daily Moisture Boost 50ml", EL, "Men", "35.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [EL, "Men", "Skincare", "Moisturiser", "Men's Skincare", "Post-Shave", "Hydrating", "Daily Moisture Boost"],
     ("Elemis Men Daily Moisture Boost 50ml – Men's Daily Moisturiser",
      "Shop Elemis Men Daily Moisture Boost 50ml, a lightweight men's moisturiser with green tamanu oil that hydrates and soothes skin after shaving."),
     "A lightweight daily moisturiser for men that hydrates, soothes after shaving and helps defend against daily pollutants.",
     "Elemis Men Daily Moisture Boost 50ml is a lightweight daily moisturiser for men, made to keep skin hydrated and comfortable. "
     "It is especially welcome after shaving, helping to soothe the skin as it moisturises. "
     "Green tamanu oil and cactus flower extract care for the skin, while chestnut and bamboo help protect against everyday pollutants and free radicals. "
     "It absorbs easily, so it fits into a quick morning and evening routine.",
     [keys(("Green tamanu oil", "helps nourish and soothe the skin."),
           ("Cactus flower extract", "helps keep skin hydrated."),
           ("Chestnut and bamboo", "help defend against daily pollutants and free radicals.")),
      how("Use morning and evening on clean skin.",
          "Smooth a pea-sized amount over the face and neck.",
          "Apply after shaving to help soothe and rehydrate.")],
     [("Brand", EL), ("Product Name", "Men Daily Moisture Boost"), ("Product Type", "Lightweight daily face moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Men"), ("Texture", "Lightweight cream"),
      ("Key Ingredients", "Green tamanu oil, cactus flower extract, chestnut, bamboo"), ("Best For", "Daily hydration and post-shave comfort")],
     [("Post-shave comfort", "soothes and rehydrates freshly shaved skin."),
      ("Light and fast", "absorbs quickly with no heavy feel."),
      ("Everyday defence", "chestnut and bamboo help shield skin from daily pollutants."),
      ("Simple routine", "one pea-sized amount, morning and night.")],
     [("Can I use it straight after shaving?", "Yes. It is designed to hydrate and soothe the skin after shaving, so it makes an ideal post-shave step."),
      ("How much should I use?", "A pea-sized amount smoothed over the face and neck, morning and evening, is enough."),
      ("Is it heavy or greasy?", "No. It is a lightweight daily moisturiser that absorbs easily, so skin feels hydrated rather than oily.")],
     "done",
     "EAN 0641628002207 = upcitemdb (Elemis Daily Moisture Boost 50ml). Name/50ml = Cult Beauty + Escentual (LF now titles it 'Elemis TFM Daily Moisture Boost'). "
     "Lightweight, hydrates/soothes after shaving, pollutants + free radicals = LF + Cult + Escentual. Green tamanu oil = LF + Escentual ('Polynesian' Cult only – not used); cactus flower = Cult + Escentual; chestnut + bamboo = LF + Cult + Escentual. "
     "How to use = LF + Cult + Escentual. Skin type ('all' Escentual only) and scent left out. Sold out at LF/Cult. Supplier gender Men kept.")

# ---------------------------------------------------------------- 9 Aveda Light Elements Texturizing Crème 75ml
item("Haircare", "0018084875896", "Aveda Light Elements Texturizing Crème 75ml", AV, "Unisex", "29.49", 5,
     "Hair Styling", "75", "ml", "hair-wax", GPC["hair-care"], {},
     [AV, "Unisex", "Haircare", "Styling Cream", "Light Elements", "Light Hold", "Texture", "Vegan"],
     ("Aveda Light Elements Texturizing Crème 75ml – Light Hold Styling Wax",
      "Shop Aveda Light Elements Texturizing Crème 75ml, a vegan creamy styling wax with candelilla wax for weightless texture and light, flexible hold."),
     "A creamy styling wax for weightless texture and light, flexible hold – soft and natural, never crunchy.",
     "Aveda Light Elements Texturizing Crème 75ml is a unisex creamy styling wax that adds weightless texture with a light, flexible hold, for all hair types. "
     "It moisturises as it styles, helping to tame flyaways and static while keeping hair soft and natural to the touch rather than stiff or sticky. "
     "Plant-derived candelilla wax gives it pliable control, alongside jojoba and Sasa veitchii extract. "
     "Easy to layer, it works for piecey definition on short styles or a little polish on longer lengths.",
     [keys(("Candelilla wax", "a plant-derived wax that gives light, flexible hold."),
           ("Jojoba", "helps keep hair soft and moisturised."),
           ("Sasa veitchii extract", "a plant extract included in the formula.")),
      how("Rub a small amount between your palms to warm and emulsify.",
          "Work through dry hair with your fingertips to add texture and definition.",
          "Layer a little more as needed to smooth static or flyaways.")],
     [("Brand", AV), ("Product Name", "Light Elements Texturizing Crème"), ("Product Type", "Creamy styling wax"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types"),
      ("Hold / Finish", "Light, flexible hold; soft, natural finish"), ("Best For", "Everyday texture and taming flyaways")],
     [("Weightless texture", "definition without stiffness, crunch or stickiness."),
      ("Flyaway control", "smooths static and frizzy ends in seconds."),
      ("Moisturising wax", "styles while keeping hair soft."),
      ("Vegan and cruelty-free", "styling with Aveda's plant-based approach.")],
     [("What kind of hold does it give?", "A light, flexible hold with a soft, natural finish – ideal for relaxed, touchable styles."),
      ("Should I use it on wet or dry hair?", "On dry hair. Emulsify a small amount between your palms and work it through with your fingertips."),
      ("Is it vegan?", "Yes. Aveda states the formula is vegan, and it is cruelty-free.")],
     "done",
     "EAN 0018084875896 not found online. Name/75ml = aveda.co.uk + aveda.com + John Lewis. Creamy styling wax, weightless texture, light flexible hold, moisturises, all hair types = aveda.co.uk + aveda.com + Liberty + JL + LF; "
     "natural not crunchy/sticky = JL + LF. Candelilla = JL + LF + brand INCI; Sasa veitchii = JL + aveda.co.uk INCI; jojoba = JL + aveda.com INCI. "
     "'Organic beeswax' (JL/LF) contradicts vegan claim and INCI – left out. How to use = aveda.co.uk + aveda.com + LF + Liberty. Vegan = aveda.com + JL + Liberty; cruelty-free = aveda.co.uk + Liberty. "
     "92% naturally derived and aroma notes single-source – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aveda Men Pure-Formance Grooming Clay 75ml
item("Haircare", "0018084851036", "Aveda Men Pure-Formance Grooming Clay 75ml", AV, "Men", "28.49", 5,
     "Hair Wax", "75", "ml", "hair-wax", GPC["hair-care"], {},
     [AV, "Men", "Haircare", "Hair Clay", "Men's Grooming", "Strong Hold", "Matte Finish", "Pure-Formance"],
     ("Aveda Men Pure-Formance Grooming Clay 75ml – Strong Hold Matte Clay",
      "Shop Aveda Men Pure-Formance Grooming Clay 75ml, a lightweight hair clay with kaolin and rice bran wax for strong, pliable hold and a matte finish."),
     "A lightweight grooming clay for strong, pliable hold and textured, matte styles that look thicker.",
     "Aveda Men Pure-Formance Grooming Clay 75ml is a lightweight hair clay for men that creates texture with a strong, pliable hold and no shine. "
     "Kaolin clay and rice bran wax give it grip and help add a look of thickness, so short and medium styles feel fuller and stay in place. "
     "It is scented with certified organic essential oils, including spearmint, vetiver and lavender, for an aroma that is rich, spicy and refreshing. "
     "It can be worked through damp or dry hair, making it easy to build anything from a messy crop to a defined, matte quiff.",
     [keys(("Kaolin", "a natural clay that gives grip and a matte finish."),
           ("Rice bran wax", "helps provide strong, pliable hold."),
           ("Certified organic essential oils", "spearmint, vetiver and lavender give a rich, spicy, refreshing aroma.")),
      how("Work a small amount between your palms.",
          "Apply evenly through damp or dry hair.",
          "Shape with your fingers; add more for extra hold and texture.")],
     [("Brand", AV), ("Product Name", "Men Pure-Formance Grooming Clay"), ("Product Type", "Hair clay"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Hair Type", "Short to medium hair"),
      ("Hold / Finish", "Strong, pliable hold; matte, no-shine finish"), ("Best For", "Textured, matte everyday styles")],
     [("Hold that moves", "strong enough to last, pliable enough to restyle."),
      ("No shine", "a natural, matte finish for modern, textured looks."),
      ("Fuller-looking hair", "kaolin and rice bran wax help add a look of thickness."),
      ("Fresh grooming aroma", "a rich, spicy and refreshing blend of organic essential oils.")],
     [("What finish does it give?", "A matte, no-shine finish with strong but pliable hold, so styles look natural and can be reworked."),
      ("Can I use it on damp hair?", "Yes. Work a small amount between your palms and apply through damp or dry hair, then shape with your fingers."),
      ("Will it make fine hair look thicker?", "It is designed to add a look of thickness while it texturises, which helps short and medium styles look fuller.")],
     "done",
     "EAN 0018084851036 = upcitemdb (Pure-Formance Grooming Clay 2.6oz/75ml). Name/75ml = aveda.co.uk. Strong pliable hold, matte/no shine = aveda.co.uk + LF + Sephora UK; adds thickness = LF + Sephora. "
     "Kaolin + rice bran wax = aveda.co.uk + LF + Sephora; organic spearmint, vetiver, lavender oils + 'rich, spicy, refreshing' aroma = LF + Sephora. How to use = aveda.co.uk + LF + Sephora. "
     "Hair type: aveda.co.uk short-to-medium (LF says all) – brand used. Vegan claim weak – left out. Supplier gender Men kept.")

import lib
for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
write_outputs()
