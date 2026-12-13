import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*x): return ("Key Ingredients", ul(list(x)))
def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
AF, ADP, AC, BM = "Abercrombie & Fitch", "Acqua di Parma", "American Crew", "bareMinerals"
ESSENZA = (("Top", "Lemon, Orange, Bergamot, Mandarin, Grapefruit, Neroli, Petitgrain"),
           ("Heart", "Rosemary, Lily of the Valley, Rose Accord, Jasmine Accord, Clove"),
           ("Base", "Vetiver, Patchouli, White Musk, Amber"))

# ---------------------------------------------------------------- 1 A&F Away Tonight Woman EDP 100ml
FS("0085715169907", AF, "Abercrombie & Fitch Away Tonight Woman Eau de Parfum 100ml", "Women", "100", "29.99", 5,
   [("Top", "Pink Pepper, Pink Grapefruit, Freesia"), ("Heart", "Jasmine, Lily of the Valley, Heliotrope"),
    ("Base", "Benzoin, Cashmere Woods, Tonka Bean")],
   "Amber · Fruity · Floral", "Evenings out, dinners and parties; autumn and winter",
   "A sparkling, ambery night-out scent – pink pepper and grapefruit fizz over jasmine and a warm tonka finish.",
   "Abercrombie & Fitch Away Tonight Woman Eau de Parfum 100ml is a women's fragrance inspired by the buzz of a night out with friends in the city. "
   "It opens bright and lively, with pink pepper and juicy pink grapefruit lifted by airy freesia. "
   "Jasmine, lily of the valley and powdery heliotrope build a soft floral heart, before benzoin, cashmere woods and tonka bean settle it into a warm, ambery glow – "
   "the \"tonight\" in the name is that shift from a sparkling first spray to a cosy, magnetic trail that lasts into the evening.",
   [("Made for going out", "a fizzy, upbeat opening that sets the mood while you get ready."),
    ("Warm, not heavy", "the ambery tonka base is soft and wearable rather than overpowering."),
    ("Easy to wear", "a fruity floral that suits anyone who likes their fragrance friendly and a little sweet."),
    ("Gift-ready", "a generous 100ml bottle that makes a thoughtful present.")],
   [("What does Away Tonight Woman smell like?", "Like getting ready for a night out: a sparkle of pink grapefruit and pepper, a bouquet of white flowers, then a warm, creamy amber and tonka finish."),
    ("Is it the same as Away Tonight Man?", "No – Away Tonight Man is a separate men's eau de toilette. This is the women's eau de parfum, with its own fruity, floral and ambery character."),
    ("When is the best time to wear it?", "It shines in the evening and on cooler days, but the bright opening keeps it easy enough for daytime too. As an eau de parfum it wears longer than an eau de toilette.")],
   "EAN 0085715169907 not found online – matched by name/size/concentration. Notes: Interparfums (A&F licensee) + Beauty Bay + Escentual review + ScentVerdict agree on all 3 tiers. Family amber fruity: Interparfums + Beauty Bay. Night-out inspiration: Interparfums + LookFantastic. Superdrug marketplace notes conflict (pear/citrus) – not used. Women = supplier." + AW,
   "Abercrombie & Fitch Away Tonight Woman Eau de Parfum 100ml – Women's",
   "Shop Abercrombie & Fitch Away Tonight Woman 100ml Eau de Parfum for women. A warm amber fruity scent of pink pepper, jasmine and tonka. Free UK delivery.",
   ["Oriental", "Fruity", "Floral"], ["Fruity", "Floral", "Jasmine"], "Away Tonight Woman")

# ---------------------------------------------------------------- 2 A&F First Instinct Blue EDT 50ml
FS("0085715167026", AF, "Abercrombie & Fitch First Instinct Blue Eau de Toilette 50ml", "Men", "50", "28.49", 4,
   [("Top", "Apple, Cardamom, Bergamot"), ("Heart", "Lavender, Rosemary, Pepper"), ("Base", "Amber, Tonka Bean, Sandalwood")],
   "Fresh · Aromatic · Woody", "Everyday wear, work and weekends; spring and summer",
   "A cool, confident blue – crisp apple and cardamom over aromatic lavender and a smooth sandalwood base.",
   "Abercrombie & Fitch First Instinct Blue Eau de Toilette 50ml is a fresh men's fragrance made for those who follow their instincts. "
   "It opens with a crisp, chilled apple brightened by bergamot and a touch of cardamom spice. "
   "Lavender, rosemary and pepper give the heart a clean, aromatic edge, then amber, tonka bean and sandalwood add warmth as it dries down, "
   "so the \"blue\" freshness of the opening is balanced by a smooth, slightly sweet trail.",
   [("Fresh from the first spray", "the cool apple and bergamot opening feels clean and energising."),
    ("Goes anywhere", "an easy everyday scent for the office, the weekend or after the gym."),
    ("Handy 50ml size", "a compact bottle that is easy to keep in a bag or take travelling."),
    ("A striking bottle", "the deep blue, angular flacon looks great on a shelf and makes a ready-made gift.")],
   [("What does First Instinct Blue smell like?", "Crisp and fresh – cold green apple and citrus first, then clean lavender and herbs, settling into soft amber and sandalwood."),
    ("Is this the same as First Instinct Blue for Her?", "No – this is the men's eau de toilette. First Instinct Blue for Her is a separate women's eau de parfum with different, berry-and-floral notes."),
    ("Is it a good everyday fragrance?", "Yes – its fresh, aromatic character makes it easy to wear day to day. As an eau de toilette it is lighter than an eau de parfum, so you can reapply through the day if you like.")],
   "EAN 0085715167026 not found online – matched by name/size. Notes: Notino UK + LookFantastic + Diary Directory agree on all 3 tiers. Launch 2018: Notino + Parfumo. Aromatic fougère family single source (Notino) – family given as fresh/aromatic/woody from the notes. Men = supplier (separate 'for Her' version exists – do not mix photos)." + AW,
   "Abercrombie & Fitch First Instinct Blue Eau de Toilette 50ml – Men's",
   "Shop Abercrombie & Fitch First Instinct Blue 50ml Eau de Toilette for men. A fresh aromatic scent with crisp apple, lavender and smooth sandalwood.",
   ["Fresh", "Aromatic", "Woody"], ["Fresh", "Lavender", "Sandalwood"], "First Instinct Blue", conc="Eau De Toilette",
   concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 3 AdP Barbiere Soft Shaving Cream
item("Skincare", "8028713520051", "Acqua di Parma Barbiere Soft Shaving Cream for Brush 125ml", ADP, "Men", "43.99", 5,
     "Shaving Cream", "125", "ml", "shaving-cream", GPC["personal-care"], {"product-form": ["Cream"]},
     [ADP, "Men", "Skincare", "Shaving Cream", "Collezione Barbiere", "Shaving", "Hyaluronic Acid"],
     ("Acqua di Parma Barbiere Soft Shaving Cream 125ml – Men's Shaving Cream",
      "Shop Acqua di Parma Barbiere Soft Shaving Cream for Brush 125ml for men. Rich shaving cream with pomegranate, lemon and hyaluronic acid for a smooth glide."),
     "A rich, cushioning shaving cream from the Italian barbershop tradition – for a smooth, comfortable glide.",
     "Acqua di Parma Barbiere Soft Shaving Cream for Brush 125ml is a men's shaving cream from the Collezione Barbiere grooming line. "
     "Its soft, rich texture whips up with a brush to lift and soften the beard, helping the razor glide for a close, precise shave. "
     "A blend of pomegranate seed oil, lemon oil and basil extract helps protect against razor burn and irritation, while hyaluronic acid keeps skin feeling hydrated afterwards.",
     [keys("<strong>Pomegranate seed oil, lemon oil and basil extract:</strong> a blend that helps protect against razor burn and irritation",
           "<strong>Hyaluronic acid:</strong> helps keep skin hydrated"),
      how("Wet the face with warm water to cleanse and soften the beard.",
          "Apply the cream with a shaving brush (or fingertips), working it in with circular movements to lift the hairs.",
          "Shave in the direction of hair growth, then rinse with cool water. Avoid contact with the eyes.")],
     [("Brand", ADP), ("Product Name", "Collezione Barbiere Soft Shaving Cream for Brush"), ("Product Type", "Shaving cream"),
      ("Volume", "125ml (as supplied)"), ("Gender", "Men"), ("Key Ingredients", "Pomegranate seed oil, lemon oil, basil extract, hyaluronic acid"),
      ("Best For", "Wet shaving with a brush; daily or occasional shaving")],
     [("Barbershop ritual at home", "made to be lathered with a brush for a proper traditional shave."),
      ("Smooth, comfortable glide", "the cushioning texture helps the blade move easily over the skin."),
      ("Kinder to skin", "helps protect against razor burn and leaves skin feeling hydrated."),
      ("A refined gift", "Italian luxury grooming that makes a memorable present.")],
     [("Do I need a shaving brush to use it?", "It is designed for a brush, which helps build a rich lather and lift the hairs, but you can also apply it with your fingertips."),
      ("Will it help with razor burn?", "It contains a blend of pomegranate seed oil, lemon oil and basil extract that helps protect against razor burn and irritation, plus hyaluronic acid to keep skin hydrated."),
      ("Can I use it with any razor?", "Yes – it works with safety razors, straight razors and cartridge razors alike.")],
     "needs-review",
     "NEEDS REVIEW: size – supplier 125ml, LookFantastic + Escentual list 125g, brand site shows 100ml; listed as supplier 125ml, please check the pack. Facts: brand site (acquadiparma.com/en-gb) + Escentual (glide, razor burn, pomegranate/lemon/basil, hyaluronic acid, men); LookFantastic agrees on glide/softening. How-to (circular movements) Escentual only; sensitive-skin claim single-source – not used. Men = supplier + brand.")

# ---------------------------------------------------------------- 4 American Crew Ultra Gliding Shave Oil
item("Skincare", "0669316406076", "American Crew Ultra Gliding Shave Oil 50ml", AC, "Men", "21.49", 3,
     "Pre-Shave Oil", "50", "ml", "pre-shave-oil", GPC["personal-care"], {"product-form": ["Liquid"]},
     [AC, "Men", "Skincare", "Shave Oil", "Pre-Shave", "Shaving", "Sensitive Skin"],
     ("American Crew Ultra Gliding Shave Oil 50ml – Men's Pre-Shave Oil",
      "Shop American Crew Ultra Gliding Shave Oil 50ml for men. A non-greasy pre-shave oil that softens the beard for a close, smooth shave. Free UK delivery."),
     "A light pre-shave oil that softens the beard for a closer, more comfortable shave.",
     "American Crew Ultra Gliding Shave Oil 50ml is a men's pre-shave oil that prepares the beard before the razor touches the skin. "
     "Massaged into damp stubble, it softens the hair and helps the blade glide for a close, comfortable shave without a greasy feel. "
     "It can be used on its own or under your usual shave cream or gel, and suits all beard types, including men with sensitive skin.",
     [keys("<strong>Rosemary leaf oil</strong>", "<strong>Clove</strong>",
           "<strong>Eucalyptus and peppermint oils</strong> (listed in the ingredients)"),
      how("Wet the face with warm water.", "Massage a few drops of oil into the beard.",
          "Shave as usual – on its own or under shave cream or gel.")],
     [("Brand", AC), ("Product Name", "Ultra Gliding Shave Oil"), ("Product Type", "Pre-shave oil"), ("Volume", "50ml / 1.7 fl oz"),
      ("Gender", "Men"), ("Suits", "All beard types, including sensitive skin"), ("Best For", "Daily shaving and tough or dense stubble")],
     [("Closer, smoother shave", "softens the beard so the razor glides with less drag."),
      ("Non-greasy", "a light oil that does its job without leaving skin slick."),
      ("Works with your routine", "use it alone or layer it under your favourite shave cream or gel."),
      ("Small bottle, many shaves", "only a few drops are needed each time.")],
     [("Do I still need shaving cream?", "Not necessarily – you can shave with the oil on its own, or apply it first and add shave cream or gel on top for extra cushioning."),
      ("Is it suitable for sensitive skin?", "Yes – it is made for all beard types and is suitable for sensitive skin. As with any product, stop using it if irritation occurs."),
      ("How much should I use?", "Just a few drops, massaged into a damp beard, is enough for a full shave.")],
     "done",
     "EAN 0669316406076 matched Superdrug UK. Brand site (americancrew.com, 'Men's Pre-Shave Oil') + LookFantastic: softens beard, close comfortable non-greasy shave, use alone or under cream/gel, all beard types; sensitive skin LookFantastic + Superdrug. How-to identical on brand + LookFantastic. Rosemary + clove named by both; eucalyptus/peppermint in both INCIs. Ingredient roles single-source – not used. Superdrug INCI conflicts – not used. Men = supplier + brand.")

# ---------------------------------------------------------------- 5 American Crew 3-in-1 Chamomile Pine 450ml
item("Haircare", "0738678003329", "American Crew 3-in-1 Chamomile + Pine Shampoo, Conditioner & Body Wash 450ml", AC, "Unisex", "22.49", 4,
     "Shampoo", "450", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [AC, "Unisex", "Haircare", "Shampoo", "3-in-1", "Body Wash", "Chamomile Pine"],
     ("American Crew 3-in-1 Chamomile + Pine 450ml – Shampoo & Body Wash",
      "Shop American Crew 3-in-1 Chamomile + Pine 450ml: shampoo, conditioner and body wash in one, with a calming chamomile and pine scent. Free UK delivery."),
     "One bottle for hair and body – a rich, cleansing lather with a calming chamomile and pine scent.",
     "American Crew 3-in-1 Chamomile + Pine 450ml is a shampoo, conditioner and body wash in one, for a quick and simple shower routine. "
     "Its rich lather lifts away dirt, sweat and styling products from hair and skin, while conditioning the hair and helping skin hold on to its moisture. "
     "The relaxing chamomile and pine scent is inspired by aromachology to help you feel calm, and the bottle is made with 80% post-consumer recycled plastic.",
     [keys("<strong>Panthenol</strong>", "<strong>Hydrolysed jojoba esters</strong>",
           "<strong>Chamomile and pine</strong> scent"),
      how("Apply to wet hair and body.", "Massage gently into a lather.", "Rinse thoroughly. Avoid contact with the eyes.")],
     [("Brand", AC), ("Product Name", "3-in-1 Chamomile + Pine"), ("Product Type", "Shampoo, conditioner and body wash"),
      ("Volume", "450ml / 15.2 fl oz"), ("Gender", "Unisex"), ("Scent", "Chamomile · Pine"),
      ("Best For", "Everyday showers, gym bags and travel")],
     [("Three steps in one", "cleanse and condition hair and wash your body with a single product."),
      ("Washes out the day", "removes dirt, sweat and styling product build-up."),
      ("Calming scent", "chamomile and pine give the shower a relaxed, outdoorsy feel."),
      ("Better bottle", "made with 80% post-consumer recycled plastic.")],
     [("Can I really use it on hair and body?", "Yes – it is designed as a shampoo, conditioner and body wash in one, so a single product covers your whole shower."),
      ("Will it remove styling products?", "Yes – its rich lather helps wash away styling product along with dirt and sweat."),
      ("What does it smell like?", "A relaxing blend of soft chamomile and fresh pine – clean and calming rather than sweet.")],
     "needs-review",
     "NEEDS REVIEW: gender – supplier Unisex kept, but brand (americancrew.com 'Men's Shampoo, Conditioner & Body Wash') + LookFantastic (Men's Haircare) market it for men. Facts: brand site + SalonCentric (3-in-1, rich lather, removes dirt/sweat/styling product, moisture barrier, chamomile + pine aromachology scent, 80% PCR plastic, how-to); LookFantastic 450ml + how-to. Panthenol/jojoba esters in both INCIs, no roles claimed. EAN only in SalonCentric image URL (weak).")

# ---------------------------------------------------------------- 6 American Crew Alternator 100ml
item("Haircare", "0669316388327", "American Crew Alternator Styling Spray 100ml", AC, "Men", "19.49", 5,
     "Hair Spray", "100", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [AC, "Men", "Haircare", "Hair Spray", "Styling Spray", "Medium Hold", "Alternator"],
     ("American Crew Alternator Styling Spray 100ml – Men's Medium Hold Spray",
      "Shop American Crew Alternator Styling Spray 100ml for men. A flexible medium-hold, medium-shine spray to style, finish and restyle through the day."),
     "A flexible styling and finishing spray – medium hold and medium shine you can rework all day.",
     "American Crew Alternator Styling Spray 100ml is a men's flexible styling and finishing spray with medium hold and medium shine for a natural look. "
     "Spray it on damp hair to build a style or on dry hair to finish one, then rework it with your hands whenever you want a change – the hold stays flexible rather than stiff. "
     "Acrylate polymers give the flexible hold, and it washes out easily with shampoo.",
     [keys("<strong>Acrylate polymers:</strong> give a flexible, reworkable hold"),
      how("Spray generously onto damp or dry hair.", "Style as desired.",
          "Rework with your hands during the day to refresh the style; reapply to maintain it.")],
     [("Brand", AC), ("Product Name", "Alternator"), ("Product Type", "Styling and finishing spray"), ("Volume", "100ml / 3.3 fl oz"),
      ("Gender", "Men"), ("Hold / Shine", "Medium hold · Medium shine"), ("Best For", "Everyday natural styles; short to medium hair")],
     [("Restyle any time", "rework your hair with your hands through the day without reapplying."),
      ("Natural finish", "medium shine that looks healthy, not wet or crunchy."),
      ("Damp or dry", "use it to build a style or to finish one."),
      ("Easy wash-out", "rinses out with shampoo, with no stubborn build-up.")],
     [("How strong is the hold?", "Medium – enough to keep a style in place while staying flexible, so you can rework it with your hands."),
      ("Can I use it as a finishing spray?", "Yes – it works as both a styling spray on damp hair and a finishing spray on dry hair."),
      ("Will it leave my hair stiff or sticky?", "No – it is designed for a flexible, natural-looking hold with medium shine, and it washes out easily with shampoo.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0669316388327 not verified (Superdrug shows 0669316068663, Harris Teeter 0066931638833 for Alternator 100ml) – identity by name/size, please check the barcode on the can. Facts: brand site (2 pages) + LookFantastic + Superdrug: medium hold, flexible styling/finishing spray, restyle with hands, damp or dry hair, washes out, acrylates polymers, 100ml; medium shine both brand pages. Men = supplier + brand.")

# ---------------------------------------------------------------- 7 bareMinerals BarePro 27 Espresso
item("Makeup", "0098132563463", "bareMinerals BarePro Performance Wear Liquid Foundation SPF20 30ml - 27 Espresso", BM, "Unisex", "15.99", 5,
     "Foundation", "30", "ml", "foundation", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Foundation", "BarePro", "Full Coverage", "SPF20", "Vegan"],
     ("bareMinerals BarePro Liquid Foundation SPF20 30ml – 27 Espresso",
      "Shop bareMinerals BarePro Performance Wear Liquid Foundation SPF20 30ml in 27 Espresso: full, buildable coverage with a natural matte, soft-focus finish."),
     "Full, buildable coverage with a natural matte, soft-focus finish that stays put.",
     "bareMinerals BarePro Performance Wear Liquid Foundation SPF20 30ml in 27 Espresso is a long-wearing liquid foundation suitable for all skin types. "
     "One pump gives medium coverage and a second builds to full, with a natural matte, soft-focus finish that blurs the look of pores. "
     "It is made to resist heat, humidity, water and sweat and to resist transfer, while mineral SPF 20 (titanium dioxide) adds everyday sun protection. Shade 27 Espresso is a deep shade.",
     [keys("<strong>Mineral Lock:</strong> mineral pigments and lipids that help the formula adhere to skin",
           "<strong>Bamboo stem extract:</strong> gives a soft-focus effect that blurs the look of pores",
           "<strong>Papaya enzyme (papain):</strong> helps improve skin texture over time",
           "<strong>Titanium dioxide:</strong> mineral SPF 20"),
      how("Pump onto the back of your hand.", "Pick up with a foundation brush and start at the centre of the face.",
          "Blend outwards with short, downward strokes into the jawline and hairline. Add a second pump for fuller coverage.")],
     [("Brand", BM), ("Product Name", "BarePro Performance Wear Liquid Foundation SPF20"), ("Shade", "27 Espresso"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage / Finish", "Medium to full, buildable · Natural matte"),
      ("Best For", "All skin types; long days, warm weather and events")],
     [("Built to last", "up to 24-hour wear that resists transfer, heat, humidity, water and sweat."),
      ("Coverage your way", "one pump for medium coverage, two for full."),
      ("Skin-friendly formula", "vegan, non-comedogenic, oil-free and fragrance-free."),
      ("SPF in your base", "mineral SPF 20 for everyday protection.")],
     [("How much coverage does it give?", "Medium with one pump and full with two, so you can build it to suit your skin and the occasion."),
      ("Is it good for oily skin?", "It is oil-free with a natural matte finish and is suitable for all skin types, including oily skin."),
      ("Will it clog pores?", "It is non-comedogenic, so it is formulated not to clog pores.")],
     "done",
     "EAN matched galaxus.at + John Lewis shade URL '27-espresso'. Line discontinued (replaced by BAREPRO 24HR Skin-Perfecting Matte) – current brand/Ulta copy NOT used. Coverage/finish/24hr/transfer/sweat/SPF20 TiO2/key ingredients/vegan/non-comedogenic: John Lewis + Escentual + Well.ca + Macy's + LookFantastic (2+ each); oil-free/fragrance-free Escentual + Well.ca; how-to LookFantastic + Escentual + Well.ca. Shade undertone not confirmed (single marketplace source) – described only as deep. Unisex = supplier.")

# ---------------------------------------------------------------- 8 bareMinerals Complexion Rescue Luminizer Champagne
item("Makeup", "0194248097622", "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml - Champagne", BM, "Unisex", "15.99", 5,
     "Tinted Moisturiser", "35", "ml", "foundation", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Tinted Moisturiser", "Highlighter", "Complexion Rescue", "SPF20", "Vegan"],
     ("bareMinerals Complexion Rescue All Over Luminizer 35ml – Champagne",
      "Shop bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml in Champagne: a glowing skin tint and highlighter with hyaluronic acid and mineral SPF."),
     "Glow in one step – a luminous skin tint, highlighter and moisturiser with mineral SPF 20.",
     "bareMinerals Complexion Rescue All Over Luminizer SPF20 35ml in Champagne is a glowing highlighter, skin tint and moisturiser in one. "
     "Smoothed over the face it gives sheer-to-light coverage with a radiant, dewy finish from a custom pearl blend, while hyaluronic acid helps hydrate and smooth the skin. "
     "Mineral SPF 20 (titanium dioxide) adds everyday protection. Champagne is the range's golden-champagne shimmer shade.",
     [keys("<strong>Hyaluronic acid:</strong> helps hydrate and smooth the skin",
           "<strong>Sugar:</strong> helps protect skin against everyday pollutants",
           "<strong>Pearl blend:</strong> gives the luminous glow",
           "<strong>Titanium dioxide:</strong> mineral SPF 20"),
      how("Smooth all over the face on its own for an all-over glow, like a tinted moisturiser.",
          "Mix with foundation or tinted moisturiser for a subtler glow.",
          "Or press onto the high points of the face, such as the cheekbones, and build by pressing on more.")],
     [("Brand", BM), ("Product Name", "Complexion Rescue All Over Luminizer SPF20"), ("Shade", "Champagne"),
      ("Volume", "35ml / 1.1 fl oz"), ("Gender", "Unisex"), ("Coverage / Finish", "Sheer to light · Radiant, dewy"),
      ("Best For", "No-makeup days, summer glow and party highlighting")],
     [("Three products in one", "highlighter, skin tint and moisturiser with SPF in a single tube."),
      ("Lit-from-within glow", "a dewy, radiant finish that catches the light."),
      ("Hydrating", "hyaluronic acid helps skin look smooth and plump."),
      ("Vegan and cruelty-free", "a glow you can feel good about.")],
     [("Is it a highlighter or a tinted moisturiser?", "Both – wear it all over as a sheer, glowing skin tint, or tap it onto your cheekbones as a highlighter."),
      ("Can I mix it with my foundation?", "Yes – blending it into foundation or tinted moisturiser gives a subtler, all-over glow."),
      ("Does it have SPF?", "Yes, it has mineral SPF 20 from titanium dioxide. Use a dedicated sunscreen for long periods in the sun.")],
     "needs-review",
     "NEEDS REVIEW: EAN 0194248097622 not found online; retail shade name is 'Champagne Shimmer' (Cult Beauty lists 5 shades), shade look 'golden-champagne' only from Tesco + Superdrug marketplace copy (probably shared). Limited edition, discontinued. Facts: bareMinerals US + Mecca + Ulta + Cult Beauty + Tesco: highlighter + skin tint + moisturiser, sheer-light coverage, radiant/dewy, mineral SPF20 TiO2, pearl blend, hyaluronic acid, sugar vs pollutants, vegan, cruelty-free, how-to; 35ml Cult Beauty + Tesco. Hydration % claims not used (panel sizes conflict). Non-comedogenic single-source – not used. Unisex = supplier.")

# ---------------------------------------------------------------- 9 AdP Colonia Essenza Deodorant Spray 150ml
item("Bath & Body", "8028713220234", "Acqua di Parma Colonia Essenza Deodorant Spray 150ml", ADP, "Men", "32.99", 5,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [ADP, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Colonia Essenza", "Citrus"],
     ("Acqua di Parma Colonia Essenza Deodorant Spray 150ml – Men's Deo",
      "Shop Acqua di Parma Colonia Essenza Deodorant Spray 150ml for men. Long-lasting freshness with citrus, neroli, rosemary and vetiver. Free UK delivery."),
     "Italian freshness in a deodorant – bright citrus and neroli over rosemary and smooth vetiver.",
     "Acqua di Parma Colonia Essenza Deodorant Spray 150ml is a men's deodorant scented with the Colonia Essenza fragrance. "
     "A burst of lemon, orange, bergamot and neroli opens it, rosemary and clove add an aromatic heart, and vetiver, patchouli, white musk and amber leave a clean, refined trail. "
     "It keeps you feeling fresh with a long-lasting effect and pairs naturally with the Colonia Essenza eau de cologne.",
     [notes(*ESSENZA),
      how("Hold the can about 15cm from the skin and spray onto clean, dry underarms or the body.",
          "Do not use on irritated or damaged skin or straight after hair removal. Contains alcohol – keep away from heat and flames.")],
     [("Brand", ADP), ("Product Name", "Colonia Essenza Deodorant Spray"), ("Product Type", "Deodorant spray (not an antiperspirant)"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aromatic · Woody"),
      ("Best For", "Daily freshness; layering with Colonia Essenza")],
     [("Signature scent, everyday ritual", "the Colonia Essenza fragrance in an easy daily deodorant."),
      ("Long-lasting freshness", "keeps you feeling fresh through the day."),
      ("Perfect for layering", "wear it under the Colonia Essenza cologne for a fuller scent."),
      ("Luxury grooming gift", "a refined Italian classic for the man who has everything.")],
     [("Is it an antiperspirant?", "No – it is a deodorant that keeps you smelling fresh; it is not designed to stop perspiration."),
      ("Is it alcohol-free?", "No – the spray contains alcohol. If you prefer an alcohol-free option, the Colonia Essenza Deodorant Stick is alcohol-free."),
      ("Does it smell like Colonia Essenza cologne?", "Yes – it carries the same citrus, aromatic and woody Colonia Essenza fragrance, so the two layer together naturally.")],
     "done",
     "Brand UK site + LookFantastic: same Colonia Essenza pyramid, Alcohol Denat. first in INCI (not alcohol-free), no aluminium salts (no 'aluminium-free' claim made), long-lasting; 150ml brand + John Lewis. LookFantastic calls it antiperspirant – brand + John Lewis say deodorant (used). Usage warning (irritated skin/after hair removal) John Lewis + Harrods ADP deo pages; spray-distance + flame caution generic aerosol wording. Men = supplier + John Lewis (Men's Grooming); brand gives no gender. Family citrus/aromatic/woody from notes.")

# ---------------------------------------------------------------- 10 AdP Colonia Essenza Deodorant Stick 75ml
item("Bath & Body", "8028713220210", "Acqua di Parma Colonia Essenza Deodorant Stick 75ml", ADP, "Men", "32.49", 5,
     "Deodorant Stick", "75", "ml", "deodorant", GPC["personal-care"], {},
     [ADP, "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Colonia Essenza", "Alcohol Free"],
     ("Acqua di Parma Colonia Essenza Deodorant Stick 75ml – Alcohol-Free",
      "Shop Acqua di Parma Colonia Essenza Deodorant Stick 75ml for men. An alcohol-free stick for sensitive skin, scented with citrus, neroli and vetiver."),
     "An alcohol-free deodorant stick with the bright, refined scent of Colonia Essenza – citrus, neroli and vetiver.",
     "Acqua di Parma Colonia Essenza Deodorant Stick 75ml is an alcohol-free men's deodorant stick made to suit sensitive skin. "
     "It carries the Colonia Essenza fragrance: lemon, bergamot, orange and neroli at the top, an aromatic heart of rosemary and clove, and a clean base of vetiver, patchouli, white musk and amber. "
     "It glides on easily and keeps you feeling fresh all day, without the sting of alcohol.",
     [notes(*ESSENZA),
      how("Swipe onto clean, dry underarms.", "Allow a moment to settle before dressing.",
          "Do not use on irritated or damaged skin.")],
     [("Brand", ADP), ("Product Name", "Colonia Essenza Deodorant Stick"), ("Product Type", "Alcohol-free deodorant stick (not an antiperspirant)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aromatic · Woody"),
      ("Best For", "Sensitive skin; everyday use and travel")],
     [("Alcohol-free comfort", "a gentle option that suits sensitive skin."),
      ("All-day freshness", "long-lasting freshness from morning to evening."),
      ("Signature Italian scent", "the citrus-bright, woody Colonia Essenza fragrance in a stick."),
      ("Travel-friendly", "a solid stick with no spray, easy to pack.")],
     [("Is it suitable for sensitive skin?", "Yes – it is alcohol-free and made to suit sensitive skin. As with any product, avoid irritated or broken skin."),
      ("Does it stop sweating?", "No – it is a deodorant, not an antiperspirant, so it keeps you smelling fresh rather than blocking perspiration."),
      ("How is it different from the spray?", "Both carry the same Colonia Essenza scent, but the stick is alcohol-free and applied directly, while the spray contains alcohol.")],
     "done",
     "EAN 8028713220210 matched Superdrug (marketplace, Men's deodorant sticks). Alcohol-free: brand + Harrods (no alcohol in LookFantastic INCI). Deodorant not antiperspirant: brand + Harrods + LookFantastic. Sensitive skin: brand + LookFantastic. Long-lasting/all-day: brand + Harrods + Superdrug. How-to: LookFantastic + Superdrug. 75ml Harrods + LookFantastic + Superdrug. Pyramid as Colonia Essenza (brand + LookFantastic). Men = supplier + Superdrug; brand gives no gender.")

write_outputs()
