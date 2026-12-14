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
AH, AR, BOJ, AC, BM, ATC = "Andrew Hilfiger", "Aramis", "Beauty of Joseon", "American Crew", "bareMinerals", "Atelier Cologne"

# ---------------------------------------------------------------- 1 Andrew Hilfiger Scottish Antique EDT 100ml
FS("0840881132038", AH, "Andrew Hilfiger Scottish Antique Eau de Toilette 100ml", "Men", "100", "17.99", 5,
   [("Top", "Bergamot, citrus"), ("Heart", "Lavender, cedarwood"), ("Base", "Amber")],
   "Woody · Aromatic", "Day-to-evening wear; spring and autumn",
   "A woody-aromatic scent inspired by the Scottish Highlands – crisp bergamot and lavender over cedarwood and warm amber.",
   "Andrew Hilfiger Scottish Antique Eau de Toilette 100ml is a men's fragrance that takes its mood from the rugged landscapes of the Scottish Highlands. "
   "It opens bright and brisk, with bergamot and zesty citrus giving the first spray a clean lift. "
   "As it settles, aromatic lavender and dry cedarwood come forward, giving the scent its outdoorsy, well-groomed character. "
   "The dry-down rests on warm amber, which rounds off the woods and leaves a smooth, quietly masculine trail on the skin.",
   [("Fresh air in a bottle", "a brisk, aromatic opening that feels like a walk across open hills."),
    ("Classic but not old-fashioned", "lavender and cedar give a timeless barbershop edge, softened by warm amber."),
    ("Easy to wear", "an eau de toilette that is relaxed enough for the office and smart enough for an evening out."),
    ("A thoughtful gift", "a generous 100ml bottle at a friendly price for anyone who likes woody scents.")],
   [("What does Scottish Antique smell like?", "Like a crisp morning in the Highlands: a burst of bergamot and citrus first, then aromatic lavender and dry cedarwood, settling into soft, warm amber."),
    ("Is Scottish Antique related to American Tobacco and Irish Chestnut?", "Yes. It belongs to the same Andrew Hilfiger collection, sold in the US as Andrew Charles by Andy Hilfiger. Where American Tobacco is warm and spicy, Scottish Antique is fresher and more aromatic."),
    ("When should I wear it?", "Its fresh-woody character suits spring and autumn days especially well, and it is versatile enough for daytime and relaxed evenings. As an eau de toilette it is lighter than an eau de parfum, so you may want to reapply later in the day.")],
   "EAN 0840881132038 matched eBay catalogue (GTIN, 'Andrew Charles by Andy Hilfiger Scottish Antique' EDT 100ml, men) + The Perfume Spot (UPC, 3.3oz EDT men). UK name 'Andrew Hilfiger Scottish Antique 100ml EDT': Superdrug marketplace + Cosmetify (no EAN shown). Pyramids differ widely between retailers – only notes 2+ sources agree on used: top bergamot (FragranceX, Perfume.com, Perfume Spot, FragranceNet), citrus (FragranceX, FragranceNet, Superdrug, Cosmetify); heart lavender (Perfume.com + FragranceX; FragranceNet top), cedarwood (Perfume.com + Perfume Spot; FragranceX base); base amber (FragranceX, Perfume.com, Superdrug). UK retailers also mention leather/tobacco/berry (Superdrug, Cosmetify) – not used. Family woody aromatic: FragranceX, Perfume.com, Perfume Spot. Highlands inspiration: FragranceX, Perfume.com, FragranceNet. Spring/autumn: FragranceX + Perfume Spot. Men = supplier + all retailers.",
   "Andrew Hilfiger Scottish Antique Eau de Toilette 100ml – Men's Woody",
   "Shop Andrew Hilfiger Scottish Antique 100ml Eau de Toilette for men. A woody aromatic scent with bergamot, lavender, cedarwood and warm amber.",
   ["Woody", "Aromatic"], ["Woody", "Citrus", "Lavender"], "Scottish Antique",
   conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 2 Aramis EDT 110ml
FS("0022548006719", AR, "Aramis Eau de Toilette 110ml", "Men", "110", "42.49", 3,
   [("Top", "Bergamot, artemisia, thyme"), ("Heart", "Jasmine, patchouli, sage"), ("Base", "Leather, oakmoss, sandalwood")],
   "Woody · Chypre · Leather", "Evenings, the office and special occasions; autumn and winter",
   "The original leather chypre – herbal artemisia and thyme over patchouli, rich leather and mossy woods.",
   "Aramis Eau de Toilette 110ml is the brand's signature men's fragrance, a classic woody chypre first launched in 1966 and created by perfumer Bernard Chant. "
   "It opens with a sharp, aromatic burst of bergamot, bitter artemisia and thyme that feels confident and dry. "
   "The heart turns deeper and more sensual, with jasmine, earthy patchouli and herbal sage. "
   "Then the famous base takes over: smooth leather, green oakmoss and sandalwood that give Aramis its polished, unmistakably masculine signature and a warm trail that lingers.",
   [("A true icon", "one of the defining men's fragrances since the 1960s, still worn and loved today."),
    ("Character with confidence", "a bold leather-and-moss signature for men who like a scent with presence."),
    ("Made for cooler days", "its rich, mossy depth is at its best on autumn and winter days and evenings."),
    ("A classic gift", "the generous 110ml bottle is a reliable present for fathers, grandfathers and anyone who appreciates a timeless scent.")],
   [("What does Aramis smell like?", "Like a well-worn leather armchair in a wood-panelled study: dry herbs and bergamot at first, then patchouli and sage, settling into smooth leather and mossy sandalwood."),
    ("Is Aramis an old-fashioned scent?", "It is a classic rather than a trend – a chypre built on leather and oakmoss. Fans love it for exactly that: a refined, grown-up character that stands apart from today's sweet or aquatic scents."),
    ("When is the best time to wear Aramis?", "It shines on cooler days and in the evening, in autumn and winter, and suits formal occasions and the office. Apply sparingly – its rich character goes a long way.")],
   "EAN 0022548006719 matched Superdrug marketplace ('Aramis Eau de Toilette 110ml', For Him) + eBay.de ('Aramis Men EDT 110 ml') + Merkandi (3.7oz/110ml). 110ml size: M&S, Argos, Boots, Superdrug, Notino, Lookfantastic (Boots/Lookfantastic name it 'Aramis Classic'). Notes – only those independent sources agree on: top bergamot, artemisia, thyme (Superdrug/Notino, Boots, Osmoz, FragranceX); heart jasmine, patchouli, sage (Boots, Superdrug/Notino, M&S, Osmoz, FragranceX); base leather, oakmoss (almost all sources), sandalwood (Superdrug, Boots; heart in Osmoz/FragranceX). Aldehydes/myrrh/clover/coconut only in the Superdrug/Notino database set – not used. Family woody chypre: Superdrug, Notino, Osmoz; leather chypre ScentVerdict. 1966: Superdrug, Notino, ScentVerdict, Osmoz. Bernard Chant: Notino, ScentVerdict, FragranceX. Cooler days/autumn-winter: Notino + ScentVerdict. Men = supplier + all retailers. (Fragrantica not reached.)",
   "Aramis Eau de Toilette 110ml – Men's Woody Chypre Fragrance",
   "Shop Aramis Eau de Toilette 110ml for men. The classic 1966 woody chypre fragrance with bergamot, artemisia, patchouli, smooth leather and oakmoss.",
   ["Woody", "Leather", "Aromatic"], ["Woody", "Spicy"], "Aramis",
   conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT", volume="110ml / 3.7 fl oz")

# ---------------------------------------------------------------- 3 Beauty of Joseon Revive Serum Ginseng + Snail Mucin 30ml
item("Skincare", "8809738316139", "Beauty of Joseon Revive Serum Ginseng + Snail Mucin 30ml", BOJ, "Unisex", "20.99", 2,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Face Serum", "Ginseng", "Snail Mucin", "Firming", "Korean Skincare"],
     ("Beauty of Joseon Revive Serum Ginseng + Snail Mucin 30ml – Firming",
      "Shop Beauty of Joseon Revive Serum 30ml. A lightweight firming serum with 63% ginseng root water and snail mucin to hydrate and plump tired skin."),
     "A lightweight, bouncy serum for tired skin – 63% ginseng root water and snail mucin to hydrate, firm and revive.",
     "Beauty of Joseon Revive Serum Ginseng + Snail Mucin 30ml is a Korean face serum for everyone, suitable for all skin types and ideal for dry, tired skin that has lost its bounce. "
     "Its lightweight texture sinks in quickly, flooding the skin with hydration and leaving it refreshed, plumper and firmer-looking. "
     "Ginseng root water makes up 63% of the formula to revitalise a dull, weary complexion, while 3% snail mucin helps soothe and restore suppleness, supported by niacinamide, hyaluronic acid, centella and mushroom extracts. "
     "It is fragrance-free and alcohol-free, and the brand describes it as pregnancy-safe.",
     [keys(("Ginseng root water, 63%", "revitalises and hydrates tired-looking skin"),
           ("Snail mucin, 3%", "helps soothe and improve the look of elasticity"),
           ("Niacinamide and hyaluronic acid", "support hydration and a smoother, more even look"),
           ("Centella asiatica and mushroom extracts", "help calm and condition the skin")),
      how("After cleansing and toning, dispense 2–3 drops onto clean hands.",
          "Gently pat into the face and neck until absorbed.",
          "Follow with moisturiser. Use morning and night.")],
     [("Brand", BOJ), ("Product Name", "Revive Serum: Ginseng + Snail Mucin"), ("Product Type", "Hydrating, firming face serum"),
      ("Volume", "30ml / 1.01 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially dry and tired skin"),
      ("Free From", "Fragrance and alcohol"), ("Best For", "Restoring bounce and glow; morning and night, all year round")],
     [("Bounce back", "helps tired, dry skin look plumper, firmer and more elastic."),
      ("Weightless feel", "a light serum that layers easily under moisturiser and make-up."),
      ("Gentle formula", "fragrance-free and alcohol-free, and clinically tested to be non-irritating according to the brand."),
      ("A K-beauty favourite", "traditional ginseng meets modern snail mucin in a handy 30ml dropper bottle.")],
     [("Is snail mucin good for dry skin?", "Yes. Snail mucin is valued for its soothing, hydrating feel, and here it is paired with 63% ginseng root water and hyaluronic acid, making the serum especially suited to dry, tired skin."),
      ("Can I use it with other serums?", "Yes. Its lightweight texture layers well. Apply it after toner and before thicker serums or creams, then seal with moisturiser."),
      ("Is it suitable for sensitive skin?", "It is fragrance-free and alcohol-free, and the brand reports it was clinically tested to be non-irritating. As with any new product, patch test first if your skin is very reactive.")],
     "done",
     "EAN 8809738316139 matched Space NK UK/US/AU (30ML, SKU UK200062559) – only EAN source found; name/size confirmed by brand (30ml/1.01 fl oz) + LookFantastic + Cult Beauty (30ml). Ginseng root water 63% + snail mucin 3%: brand, LookFantastic, Cult Beauty, Myer. Niacinamide + hyaluronic acid: Space NK INCI + LookFantastic; centella + mushroom extracts: brand, Space NK, Cult Beauty. Hydrates/firms/elasticity: brand, LookFantastic, Cult Beauty, Space NK. All skin types / dry, tired skin: brand + Space NK. Lightweight: LookFantastic + Cult Beauty. How to use: brand, Space NK, Cult Beauty. Fragrance-free, alcohol-free, pregnancy-safe: brand + Space NK. Non-irritating test claim: brand (+ Space NK 'non-irritating'). INCI differs slightly between Space NK and LookFantastic (possible formula update) – no other percentages quoted. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Beauty of Joseon Ginseng Cleansing Oil 210ml
item("Skincare", "8809968130130", "Beauty of Joseon Ginseng Cleansing Oil 210ml", BOJ, "Unisex", "22.49", 5,
     "Cleansing Oil", "210", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Cleanser", "Cleansing Oil", "Double Cleanse", "Ginseng", "Korean Skincare"],
     ("Beauty of Joseon Ginseng Cleansing Oil 210ml – First-Step Cleanser",
      "Shop Beauty of Joseon Ginseng Cleansing Oil 210ml. A lightweight first-step oil that melts away make-up, SPF and excess sebum, then rinses clean."),
     "A silky first cleanse that melts away make-up, sunscreen and excess oil – with ginseng seed oil to leave skin soft, never stripped.",
     "Beauty of Joseon Ginseng Cleansing Oil 210ml is a lightweight Korean cleansing oil for everyone, suitable for various skin types including oily, blemish-prone and acne-prone skin. "
     "Massaged onto a dry face, it dissolves make-up, SPF, dirt and excess sebum, then turns milky when you add water so it rinses away cleanly without a greasy film. "
     "A base of soybean oil does the dissolving, while Panax ginseng seed oil helps condition the skin and support its moisture barrier, leaving it comfortable and soft. "
     "It has a subtle, calming scent and comes in a handy pump bottle, ready for the first step of a double cleanse.",
     [keys(("Panax ginseng seed oil", "helps condition the skin and support its moisture barrier"),
           ("Soybean oil", "the oil base that lifts make-up, sunscreen and sebum"),
           ("Emulsifying formula", "turns milky with water and rinses away cleanly")),
      how("Pump 1–2 times into dry hands and massage over a dry face.",
          "Add a little water and keep massaging until the oil turns milky.",
          "Rinse with lukewarm water, then follow with a water-based or foam cleanser. Use morning and night.")],
     [("Brand", BOJ), ("Product Name", "Ginseng Cleansing Oil"), ("Product Type", "Emulsifying cleansing oil (first cleanse)"),
      ("Volume", "210ml / 7.1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Various skin types, including oily, blemish- and acne-prone"),
      ("Best For", "Removing make-up and SPF; the first step of a double cleanse, every day")],
     [("Make-up off in seconds", "dissolves foundation, sunscreen and the day's grime with a gentle massage."),
      ("Clean, not tight", "rinses away fully and leaves skin soft and comfortable, never stripped."),
      ("Friendly to oily skin", "a lightweight oil the brand recommends even for oily and blemish-prone skin."),
      ("Lasts and lasts", "a generous 210ml pump bottle for months of double cleansing.")],
     [("Can I use a cleansing oil if I have oily or acne-prone skin?", "Yes. Oil dissolves oil, so a cleansing oil is great at lifting excess sebum and sunscreen. The brand recommends this one for oily and blemish-prone skin – just follow with a gentle water-based cleanser."),
      ("Does it remove waterproof make-up and sunscreen?", "It is designed to dissolve make-up and SPF as a first cleanse. Massage it in for a little longer over areas with heavier make-up, then emulsify and rinse."),
      ("Do I need a second cleanser afterwards?", "It is made for double cleansing: after rinsing, follow with a water-based or foam cleanser to remove any remaining residue and leave skin fresh.")],
     "done",
     "EAN 8809968130130 matched Superdrug ('Beauty of Joseon Ginseng Cleansing Oil 210ml', code 843980) + Space NK IE (SKU UK200062554). 210ml: brand (210ml/7.10 fl oz), Superdrug, LookFantastic. Emulsifies, removes make-up/SPF/dirt/sebum: brand, Space NK, Superdrug, LookFantastic. Moisture barrier/conditioning: brand, Space NK, Superdrug. Soybean oil base + ginseng seed oil: brand, Space NK, Superdrug, LookFantastic INCI. Oily/blemish/acne-prone: brand, LookFantastic, Space NK. Lightweight + pump: brand + LookFantastic. How to use: brand, Space NK, Superdrug. Calming scent: brand + Superdrug – fragrance-free NOT claimed (Space NK contradicts itself). Vegan single-source – not claimed. A 2024 reformulation is reported – check pack INCI. Unisex = supplier.")

# ---------------------------------------------------------------- 5 American Crew Fiber 50g
item("Haircare", "0738678002773", "American Crew Fiber 50g", AC, "Men", "17.49", 5,
     "Styling Paste", "50", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Styling Paste", "Fiber", "High Hold", "Matte", "Travel Size"],
     ("American Crew Fiber 50g – Men's High Hold Matte Styling Paste",
      "Shop American Crew Fiber 50g for men. A pliable high-hold, low-shine styling paste with lanolin and beeswax for texture and fuller-looking hair."),
     "High hold, low shine, total control – the cult fibrous paste that thickens and textures short hair, in a handy 50g tin.",
     "American Crew Fiber 50g is a men's styling paste with high, pliable hold and a low-shine, matte finish, best on short hair up to about 3 inches, including fine or thinning hair. "
     "Its stretchy, fibre-like texture spreads easily through damp or dry hair, building thickness, fullness and texture so your style looks natural and touchable. "
     "Lanolin and beeswax give the hold while staying workable, so you can rework your hair through the day, and cetyl palmitate gives it a smooth feel. "
     "The compact 50g size is ideal for travel, the gym bag or trying Fiber for the first time.",
     [keys(("Lanolin", "gives flexible, long-lasting hold and helps condition"),
           ("Beeswax", "adds hold and helps protect against moisture loss"),
           ("Cetyl palmitate", "gives a smooth, easy-to-spread texture")),
      how("Take a fingertip amount and rub it between your palms.",
          "Work it through damp or dry hair.",
          "Shape your style with your fingers; add a little more for extra texture.")],
     [("Brand", AC), ("Product Name", "Fiber"), ("Product Type", "Hair styling paste"),
      ("Size", "50g / 1.75 oz"), ("Gender", "Men"), ("Hold / Shine", "High hold, low shine (matte)"),
      ("Hair Type", "Short hair up to about 3 inches, including fine or thinning hair"),
      ("Best For", "Textured, natural-looking everyday styles, all year round")],
     [("The original matte look", "a natural, low-shine finish that looks like great hair rather than product."),
      ("Fuller-looking hair", "the fibrous texture builds thickness and body, even on fine hair."),
      ("Hold that moves with you", "pliable enough to restyle with your fingers through the day."),
      ("Pocket-friendly size", "50g is perfect for travel, the gym or keeping a spare.")],
     [("Is American Crew Fiber good for thin hair?", "Yes. Its fibrous texture adds thickness and fullness, and the brand recommends it for fine or thinning short hair as well as thicker hair."),
      ("Does Fiber leave hair shiny or greasy?", "No. It has a matte, low-shine finish, so hair looks natural rather than wet or greasy, and it washes out easily."),
      ("Is the 50g the same product as the larger tin?", "Yes. It is the same Fiber styling paste, just in the smaller 50g (1.75 oz) size – handy for travel or trying it out.")],
     "done",
     "Supplier calls it 'Fibre' (Hair Gel); it is the Fiber styling paste (brand 'Fiber'; Superdrug 'pliable texturising paste', filed as hair wax) – titled 'American Crew Fiber 50g'. EAN 0738678002773 matched Marlo Beauty ('Fiber 1.7 oz', MFG# 738678002773) + Pasteur Pharmacy ('Fiber 1.75 oz') = the 50g size. NB Superdrug's 'Fiber 50g' shows EAN 0738678174074 (likely newer pack) – check barcode on stock. High hold/low shine/matte: brand, Ulta, Marlo. Thickens/texture/fullness: brand + Superdrug. Lanolin, beeswax, cetyl palmitate: brand, Marlo, Ulta. Short hair <3in incl. fine/thinning: brand + Ulta. How to use: brand, Ulta, Superdrug. Washes out easily: Ulta. Contains parfum (Superdrug INCI) – no free-from claims. Men = supplier + brand.")

# ---------------------------------------------------------------- 6 American Crew Firm Hold Styling Gel 390ml
item("Haircare", "0669316076026", "American Crew Firm Hold Styling Gel 390ml", AC, "Men", "22.49", 2,
     "Hair Gel", "390", "ml", "hair-gel", GPC["hair-care"], {"product-form": ["Gel"]},
     [AC, "Men", "Haircare", "Hair Gel", "Firm Hold", "High Shine", "Alcohol-Free", "Salon Size"],
     ("American Crew Firm Hold Styling Gel 390ml – Men's High Shine Gel",
      "Shop American Crew Firm Hold Styling Gel 390ml for men. An alcohol-free gel with firm, all-day hold and high shine, with panthenol and ginseng."),
     "Firm, all-day hold with a high-shine finish – the classic alcohol-free men's gel that won't dry out hair or flake.",
     "American Crew Firm Hold Styling Gel 390ml is a men's hair gel giving firm, long-lasting hold and a high-shine finish, in a large 390ml (13.1 fl oz) size. "
     "Worked through towel-dried hair, it locks styles in place from slicked-back looks to sharp, defined finishes, and helps hair look thicker. "
     "The formula is alcohol-free with a low pH, so it doesn't dry out the hair or scalp and doesn't leave flakes. "
     "Panthenol (vitamin B5), ginseng root extract, sage leaf extract and allantoin are added to help keep hair and scalp in good condition.",
     [keys(("Panthenol (vitamin B5)", "helps condition the hair"),
           ("Panax ginseng root extract", "a conditioning botanical"),
           ("Sage leaf extract", "a soothing botanical for the scalp"),
           ("Allantoin", "helps keep the scalp comfortable")),
      how("Apply a small amount to towel-dried or wet hair.",
          "Work it through from the scalp to the ends.",
          "Comb or push into place and leave it to set.")],
     [("Brand", AC), ("Product Name", "Firm Hold Styling Gel"), ("Product Type", "Hair styling gel"),
      ("Volume", "390ml / 13.1 fl oz"), ("Gender", "Men"), ("Hold / Shine", "Firm hold, high shine"),
      ("Free From", "Alcohol"), ("Best For", "Slick, sharp and structured styles that last all day")],
     [("Hold that lasts", "firm control that keeps your style in place from morning to night."),
      ("Polished shine", "a high-shine finish for sleek, groomed looks."),
      ("Kind to your scalp", "alcohol-free and low-pH, so no dryness and no white flakes."),
      ("Big-bottle value", "390ml of a barbershop classic, so you won't run out any time soon.")],
     [("Does American Crew Firm Hold Gel flake?", "No. It is formulated not to flake, and because it is alcohol-free with a low pH it won't dry out your hair or scalp."),
      ("What styles is it best for?", "It is ideal for styles that need firm, lasting control with shine – slick-backs, side partings, spikes and other structured looks on short to medium hair."),
      ("Should I apply it to wet or dry hair?", "Apply it to towel-dried or wet hair, work it through from roots to ends, then style and leave it to set for the firmest hold.")],
     "done",
     "EAN 0669316076026 matched Superdrug marketplace x2 ('Firm Hold Styling Gel 390ml' / 'Firm Hold Gel 390 ml') + Pasteur Pharmacy (13.1 oz) + Food4Less (UPC). 390ml = 13.1 fl oz: Superdrug, Ulta, Rite Aid, brand size list. Firm/high hold + high shine: brand, Ulta, Superdrug. Alcohol-free, low pH, no flaking, thicker-looking, all-day hold: brand, Ulta, Rite Aid. Panthenol, ginseng root extract, sage leaf extract, allantoin: brand, Ulta, Superdrug, Rite Aid. How to use: brand/Ulta + Superdrug/Rite Aid. Short-medium hair: Superdrug only (used loosely in FAQ). Men = supplier + brand.")

# ---------------------------------------------------------------- 7 bareMinerals Original Liquid Mineral Foundation 30 Deepest Deep
item("Makeup", "0098132578191", "bareMinerals Original Liquid Mineral Foundation SPF20 30ml – 30 Deepest Deep", BM, "Unisex", "15.99", 5,
     "Foundation", "30", "ml", "foundation", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Foundation", "Liquid Foundation", "SPF20", "30 Deepest Deep", "Vegan"],
     ("bareMinerals Original Liquid Mineral Foundation – 30 Deepest Deep",
      "Shop bareMinerals Original Liquid Mineral Foundation SPF20 in 30 Deepest Deep. Medium, buildable coverage and a luminous finish for very deep skin."),
     "A luminous liquid foundation for the deepest skin tones – medium, buildable coverage with mineral SPF 20 and a skin-caring formula.",
     "bareMinerals Original Liquid Mineral Foundation SPF20 30ml in shade 30 Deepest Deep brings the brand's signature mineral foundation to a fluid formula, here in one of its deepest shades for very deep skin tones. "
     "It blends to a medium, buildable coverage with a naturally radiant, luminous finish, so the complexion looks even but still like real skin. "
     "Alongside a mineral-based SPF 20, the formula contains the brand's Healthy Mineral Complex, olive-derived squalane, a peptide and prickly pear extract, and is made with 88% naturally derived ingredients. "
     "It is vegan and non-comedogenic, and free from parabens, talc, gluten, synthetic fragrance and chemical sunscreens.",
     [keys(("Healthy Mineral Complex", "the brand's signature blend of minerals"),
           ("Olive-derived squalane", "helps keep skin comfortable and smooth"),
           ("Peptide (dipeptide-15)", "a skin-conditioning peptide"),
           ("Prickly pear extract", "a skin-caring botanical"),
           ("Mineral SPF 20", "everyday broad-spectrum sun protection")),
      how("Shake well, then pump one to two pumps onto the back of your hand.",
          "Dot over the face and sweep outwards with fingertips, then press to blend.",
          "Use fingertips, a brush or a damp sponge, and build in thin layers where you want more coverage.")],
     [("Brand", BM), ("Product Name", "Original Liquid Mineral Foundation SPF20"), ("Shade", "30 Deepest Deep"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage / Finish", "Medium, buildable / luminous, natural radiance"),
      ("Skin Type", "Normal, dry, combination and sensitive skin"), ("Best For", "Everyday wear with built-in SPF, all year round")],
     [("A true deep shade", "made for very deep skin tones, so you don't have to compromise on colour."),
      ("Skin, but better", "medium coverage that evens tone while keeping a healthy, radiant glow."),
      ("Sun protection built in", "mineral SPF 20 for everyday wear."),
      ("Clean-minded formula", "vegan, non-comedogenic and free from talc, parabens and synthetic fragrance.")],
     [("Who is shade 30 Deepest Deep for?", "It is one of the deepest shades in the Original Liquid Mineral Foundation range, made for very deep skin tones. If you are between shades, swatch along the jawline in daylight."),
      ("Is it suitable for sensitive skin?", "Yes. It is free from parabens, talc and synthetic fragrance, uses a mineral SPF and is non-comedogenic, and retailers describe it as suitable for sensitive skin. Patch test first if your skin is very reactive."),
      ("How much coverage does it give?", "One pump gives medium coverage with a natural finish; add a second pump or a thin extra layer where you want more.")],
     "done",
     "EAN 0098132578191 matched Superdrug ('30 Deepest Deep') + Shop-Apotheke + Galaxus (GTIN); a 2nd Superdrug page calls it '30 Deepest Dark' – 'Deepest Deep' used (3 sources). Undertone (cool/red) only weakly sourced (Lyko) – not stated. Medium buildable coverage: brand, John Lewis, Superdrug, Lyko (Galaxus 'light' ignored). Luminous/radiant: brand, John Lewis, Lyko, Superdrug. Mineral SPF 20 / chemical-SPF-free: John Lewis + Lyko (active not named – single source). Healthy Mineral Complex, squalane, dipeptide-15, prickly pear: Lyko + John Lewis/INCI. 88% naturally derived: brand + John Lewis. Vegan + free-from list: brand + Superdrug. Non-comedogenic: brand + Lyko. Skin types: John Lewis + Superdrug (sensitive). How to apply: Lyko + Superdrug. Clinical pore/redness figures differ between sources – not used. Shade appears discontinued at several retailers. Unisex = supplier.")

# ---------------------------------------------------------------- 8 bareMinerals Strength & Length Brow Gel Honey
item("Makeup", "0098132573936", "bareMinerals Strength & Length Serum-Infused Brow Gel 5ml – Honey", BM, "Unisex", "14.49", 5,
     "Brow Gel", "5", "ml", "eyebrow", GPC["makeup"], {"product-form": ["Gel"]},
     [BM, "Unisex", "Makeup", "Brow Gel", "Eyebrows", "Strength & Length", "Honey", "Vegan"],
     ("bareMinerals Strength & Length Brow Gel 5ml – Honey",
      "Shop bareMinerals Strength & Length Serum-Infused Brow Gel in Honey. A tinted, flexible-hold brow gel with red clover and peptides for fuller brows."),
     "Tint, tame and care in one sweep – a light, warm tinted brow gel infused with a peptide serum for fuller-looking brows.",
     "bareMinerals Strength & Length Serum-Infused Brow Gel 5ml in Honey is a tinted eyebrow gel for everyone, in a light, warm shade for blonde to light-brown brows. "
     "It fills, shapes and sets in one step, with buildable colour that mimics natural brow hair and a flexible hold that never feels stiff or flaky. "
     "The plant-based serum inside combines red clover flower extract with a peptide, plus black currant seed oil, panthenol and squalane, to condition brows as you wear it. "
     "The formula is transfer- and smudge-resistant, ophthalmologist-tested, suitable for contact lens wearers and vegan.",
     [keys(("Red clover flower extract", "part of the plant-based conditioning serum"),
           ("Peptide (acetyl tetrapeptide-3)", "helps brows look fuller over time"),
           ("Black currant seed oil, panthenol and squalane", "condition and soften brow hairs"),
           ("Mineral pigments", "give buildable, natural-looking colour")),
      how("Starting at the inner edge of the brow, brush through with short upward strokes in the direction of hair growth.",
          "Work outwards to the tail, adding a second layer for more colour.",
          "For a more defined look, fill sparse areas with a brow pencil first, then set with the gel.")],
     [("Brand", BM), ("Product Name", "Strength & Length Serum-Infused Brow Gel"), ("Shade", "Honey (light, warm tone)"),
      ("Volume", "5ml / 0.16 fl oz"), ("Gender", "Unisex"), ("Suits", "Blonde to light-brown brows; contact lens wearers"),
      ("Free From", "Parabens, talc, gluten, synthetic fragrance, PEGs and SLS"), ("Best For", "Natural, groomed brows every day")],
     [("Fuller-looking brows", "tints and volumises sparse brows for a natural, filled-in look."),
      ("Stays put", "flexible hold that resists smudging and transfer, with no crunch or flakes."),
      ("Care while you wear", "a serum with red clover and peptides works on brows every time you apply."),
      ("Quick and easy", "one wand to colour, shape and set in under a minute.")],
     [("What colour is Honey?", "Honey is a light, warm shade designed for blonde to light-brown brows. It looks brighter when wet and dries down to a soft, natural tint."),
      ("Can I wear it with contact lenses?", "Yes. The brow gel is ophthalmologist-tested and suitable for contact lens wearers."),
      ("Will it make my brows feel stiff?", "No. It gives a flexible hold that keeps brows in place without stiffness, flaking or clumping.")],
     "needs-review",
     "NEEDS REVIEW: shade + barcode – EAN 0098132573936 matched only Galaxus ('Strength & Length serum-infused brow gel #honey 5 ml'); Honey described as 'light brown' (Zalando) vs 'Soft Blonde' (Lyko) – written as 'light, warm shade for blonde to light-brown brows'; please check the tube. Honey seems discontinued (brand now lists Taupe/Chestnut/Coffee/Clear). Brand name 'Strength & Length Eyebrow Gel' (brand US/UK); retailers 'Serum Infused Brow Gel'. Red clover + peptide: brand US/UK + Ulta; black currant oil, panthenol, squalane: Ulta, Escentual, Well.ca. Buildable tint, flexible hold, no flaking: brand, Ulta, Zalando. Transfer/smudge-proof: Ulta + brand UK. Ophthalmologist-tested/contact lenses: Ulta + Lyko. Vegan + free-from: brand + Ulta. How to use: brand, Ulta, Lyko, Zalando. 5ml/0.16 fl oz: brand, Zalando, Galaxus, Harvey Norman. Clinical % claims not used. Unisex = supplier.")

# ---------------------------------------------------------------- 9 Atelier Cologne Fleur de Tanger Candle 180g
item("Bath & Body", "3614273656306", "Atelier Cologne Fleur de Tanger Candle 180g", ATC, "Unisex", "37.49", 2,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Citrus", "Orange Blossom"],
     ("Atelier Cologne Fleur de Tanger Candle 180g – Citrus Floral",
      "Shop Atelier Cologne Fleur de Tanger Candle 180g. A sunny citrus-floral scented candle of juicy tangerine and orange blossom for a bright home."),
     "Sunshine for your home – juicy tangerine and fresh orange blossom in a bright, uplifting citrus-floral candle.",
     "Atelier Cologne Fleur de Tanger Candle 180g is a scented candle from the French house's home fragrance range, for anyone who loves bright, citrus-led scents. "
     "Once lit, it fills the room with sparkling tangerine, as juicy and cheerful as a basket of fresh fruit. "
     "Behind the citrus, a soft orange blossom heart adds a delicate floral note, keeping the scent fresh and elegant rather than sharp. "
     "It is a lovely way to bring a sunny, holiday feeling into a living room, kitchen or hallway at any time of year.",
     [("Scent", kd([("Character", "Citrus · Floral"), ("Signature notes", "Tangerine and orange blossom")])),
      ("Candle Care", ul(["Trim the wick to about 5mm before each use.",
                          "Never leave a burning candle unattended; keep away from children, pets and anything flammable."]))],
     [("Brand", ATC), ("Product Name", "Fleur de Tanger Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.4 oz"), ("Gender", "Unisex"), ("Scent Family", "Citrus · Floral"),
      ("Best For", "Living rooms and kitchens; brightening the home all year round")],
     [("Instant mood-lifter", "a sparkling tangerine scent that makes any room feel brighter."),
      ("Fresh, not sharp", "orange blossom softens the citrus for an elegant, rounded fragrance."),
      ("Parisian perfumer's touch", "from Atelier Cologne, the house known for its sophisticated citrus colognes."),
      ("Ready to give", "a stylish 180g candle that makes an easy housewarming or birthday gift.")],
     [("What does Fleur de Tanger smell like?", "Like a sunny garden in North Africa: juicy, sparkling tangerine first, softened by delicate orange blossom for a fresh, uplifting citrus-floral scent."),
      ("Which room is it best for?", "Its bright, clean citrus scent suits living rooms, kitchens and hallways – anywhere you want a fresh, cheerful atmosphere."),
      ("Is it a good gift?", "Yes. Its universally appealing citrus scent and elegant 180g size make it a safe, stylish choice for housewarmings, birthdays or a thank-you.")],
     "done",
     "Supplier name 'Fleur De Tange' is truncated – real name 'Fleur de Tanger'. EAN 3614273656306 matched ModeSens ('Fleur De Tanger 6.4 oz Scented Candle') + Jomashop + Qogita (GTIN). 180g: Cosmetify, The Beauty Store, Papique (6.4oz in US listings). Notes – only those 2+ agree on: tangerine/mandarin citrus + orange blossom (Cosmetify, The Beauty Store, Papique). Amber (Cosmetify + Beauty Store) vs cedarwood (Papique) base conflict – base not stated. Burn time (50h) single-source – not used. Trim wick 5mm: Papique + onebioshop. Home fragrance range: onebioshop (Cologne Absolue NOT claimed). Unisex = supplier.")

# ---------------------------------------------------------------- 10 Atelier Cologne Oolang Wuyi Candle 180g
item("Bath & Body", "3614273475709", "Atelier Cologne Oolang Wuyi Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Tea", "Woody"],
     ("Atelier Cologne Oolang Wuyi Candle 180g – Smoky Tea & Wood",
      "Shop Atelier Cologne Oolang Wuyi Candle 180g. A cosy scented candle of smoky oolang tea, bright neroli and guaiac wood for a calm, warm home."),
     "A cocooning tea-house candle – smoky oolang tea lifted by neroli and wrapped in soft guaiac wood.",
     "Atelier Cologne Oolang Wuyi Candle 180g is a scented candle from the French house's home fragrance range, made in France, for lovers of calm, smoky-woody scents. "
     "It opens on the comforting, slightly smoky aroma of oolang tea, like leaves steeping in a warm pot. "
     "A touch of neroli brightens the tea with a fresh, gently floral note, while guaiac wood adds a soft, smoky, woody warmth with a musky edge. "
     "The result recreates the atmosphere of a cocooning home interior – perfect for slow evenings, reading or winding down.",
     [("Scent", kd([("Character", "Tea · Woody · Smoky"), ("Signature notes", "Oolang tea, neroli and guaiac wood")])),
      ("Candle Care", ul(["Trim the wick before each use and burn for no more than 4 hours at a time.",
                          "Never leave a burning candle unattended; keep away from children, pets and anything flammable."]))],
     [("Brand", ATC), ("Product Name", "Oolang Wuyi Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.4 oz"), ("Gender", "Unisex"), ("Scent Family", "Tea · Woody · Smoky"),
      ("Best For", "Living rooms, bedrooms and reading corners; cosy autumn and winter evenings")],
     [("Instant calm", "the soothing aroma of smoky tea turns any room into a quiet retreat."),
      ("Cosy but fresh", "neroli keeps the warm, woody scent light and elegant."),
      ("Made in France", "a refined candle from a Parisian fragrance house."),
      ("A gift for tea lovers", "a thoughtful 180g present for anyone who loves a slow cup of tea.")],
     [("What does Oolang Wuyi smell like?", "Like a quiet afternoon with a pot of tea: smoky oolang leaves, a fresh lift of neroli and a soft, warm base of guaiac wood with a musky touch."),
      ("Is it a smoky or a fresh candle?", "It balances both: the oolang tea and guaiac wood give a gentle, cosy smokiness, while neroli adds a fresh, light floral edge, so it never feels heavy."),
      ("Is Oolang Wuyi the same scent as Oolang Infini?", "It shares the same signature of oolang tea, neroli and guaiac wood that Atelier Cologne is known for in Oolang Infini, created here as a candle for the home.")],
     "done",
     "Name 'Oolang Wuyi' (sic, not Oolong) per Space NK, Selfridges, Notino, Beautylish. EAN 3614273475709 matched Jomashop ('Oolang Wuyi 6.4 oz Scented Candle') + Notino 180g page (EAN in image paths, code ATC04431). 180g: Space NK, Selfridges, Notino, Beautylish, Cosmetify. Notes oolang tea, neroli, guaiac wood: Space NK, Beautylish, Cult Beauty ('Oolang Infini Candle' – same notes). 'Cocooning home interior, musky and smoky': Space NK + Beautylish. Made in France: Selfridges + Beautylish. Max 4h burn: Notino only (care advice). No burn time / wax facts with 2 sources – not used. Unisex = supplier.")

write_outputs()
