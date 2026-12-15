import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
CA, CO, CL, BB, ET, GV = "Christina Aguilera", "Coach", "Clarins", "Bobbi Brown", "Ellen Tracy", "Givenchy"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 Christina Aguilera Definition EDP 75ml (women)
FS("0719346265980", CA, "Christina Aguilera Definition Eau de Parfum 75ml", "Women", "75", "28.49", 1,
   [("Top", "Bergamot, Mandarin, Red Apple"), ("Heart", "Diamond Orchid, Vanilla Orchid"), ("Base", "Heliotrope, Musk, Hinoki Wood, Amber")],
   "Floral · Amber · Musky", "Evenings, dinners and confident daywear; autumn and winter",
   "A confident floral-musk scent – crisp apple and citrus over velvety orchids, settling into warm amber and musk.",
   "Christina Aguilera Definition Eau de Parfum 75ml is a women's fragrance launched in 2017 and dedicated to the strength of the modern woman – a scent built on contrasts. "
   "It opens with a sparkling burst of bergamot and mandarin, sharpened by a crisp, juicy red apple. "
   "The heart turns smooth and sensual with two orchids, one luminous and one softly vanilla-tinged. "
   "As it dries down, powdery heliotrope, hinoki wood, amber and musk give it a warm, skin-close finish – the bold yet polished character that its name promises.",
   [("A scent of contrasts", "fresh fruit and citrus up front, warm musk and amber underneath, so it feels lively and grown-up at once."),
    ("Orchid at the heart", "a soft, creamy floral centre that is elegant rather than sugary."),
    ("Day into night", "bright enough for the daytime, warm enough to carry into the evening."),
    ("Easy gift", "a generous 75ml bottle and a well-known name for any Christina Aguilera fan.")],
   [("What does Definition smell like?", "Fresh and fruity at first – bergamot, mandarin and crisp apple – then soft and creamy with orchid, finishing warm and slightly powdery with heliotrope, amber, musk and a dry touch of hinoki wood."),
    ("Is it sweet?", "Only gently. The vanilla orchid and amber add warmth, but the citrus, apple and woods keep it balanced, so it reads as a polished floral musk rather than a sugary gourmand."),
    ("When is the best time to wear Definition?", "Its warm, musky base makes it especially good in autumn and winter and for evenings, but the fresh opening means it also works for the office and daytime.")],
   "", "Christina Aguilera Definition Eau de Parfum 75ml – Women's Floral",
   "Shop Christina Aguilera Definition 75ml Eau de Parfum for women. A confident floral amber scent with bergamot, red apple, orchid, amber and musk.",
   ["Floral", "Oriental", "Musky"], ["Floral", "Fruity", "Woody"], "Definition", volume="75ml / 2.5 fl oz", **EDP)
P[-1]["note"] = ("Notes by tier, only those the sources agree on: Kaufland FR (EAN 0719346265980 match, 75ml; top red apple, Italian mandarin, Sicilian bergamot / heart vanilla orchid, diamond orchid / base heliotrope, musk, Hinoki wood, amber; floral amber) "
                 "+ Dr.Max CZ (EAN match, same notes) + Superdrug UK (top bergamot, mandarin, mountain rose apple / heart diamond orchid, vanilla orchid / base musks, hinoki wood, heliotrope, gray amber) "
                 "+ Ferwer (75ml; same tiers; 2017; floral-musky) + Notino UK (oriental floral; orchid heart). Launch 2017: Notino, Ferwer, NST. Origins (Sicilian/Italian) not used. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 2 Christina Aguilera Unforgettable EDP 75ml (women)
FS("0719346256537", CA, "Christina Aguilera Unforgettable Eau de Parfum 75ml", "Women", "75", "30.99", 1,
   [("Top", "Plum, Pomegranate"), ("Heart", "Jasmine, Rose"), ("Base", "Cashmere Wood, Vanilla, Tonka Bean")],
   "Floral · Oriental · Fruity", "Evenings, dates and special occasions; autumn and winter",
   "A rich, seductive floriental – dark plum and pomegranate, a heart of jasmine and rose, wrapped in vanilla and tonka.",
   "Christina Aguilera Unforgettable Eau de Parfum 75ml is a women's fragrance launched in 2013, created for women who want to make an impression and leave a memorable trail. "
   "It opens with deep, juicy fruit – ripe plum and tart pomegranate – that feels rich rather than sugary. "
   "At the heart, night-blooming jasmine and rose bring a classic, romantic floral bouquet. "
   "It dries down to a soft, cosy base of cashmere wood, vanilla and tonka bean, a warm and sensual finish that lingers on the skin – exactly the lasting impression its name suggests.",
   [("Made to be remembered", "a warm, sensual trail that people notice when you walk past."),
    ("Fruit meets florals", "dark plum and pomegranate give the classic jasmine-and-rose heart a modern, juicy twist."),
    ("Cosy dry-down", "vanilla, tonka and cashmere wood make it soft and comforting on cooler days and nights."),
    ("Date-night favourite", "a romantic, grown-up scent that suits dinners, parties and special occasions.")],
   [("What does Unforgettable smell like?", "Like a bowl of dark, juicy fruit beside a bouquet of jasmine and roses, settling into something soft and warm – vanilla and tonka bean over smooth cashmere wood."),
    ("Is Unforgettable a day or evening fragrance?", "It leans towards the evening: the fruity-floral opening is bright, but the warm vanilla and tonka base is at its best on dates, nights out and in the colder months."),
    ("Is it a good gift?", "Yes. It is a romantic, crowd-pleasing floriental from a well-known name, and the 75ml bottle is a generous size for a birthday or Christmas present.")],
   "", "Christina Aguilera Unforgettable Eau de Parfum 75ml – Women's Floral",
   "Shop Christina Aguilera Unforgettable 75ml Eau de Parfum for women. A seductive floral oriental with plum, pomegranate, jasmine, rose and vanilla.",
   ["Floral", "Oriental", "Fruity"], ["Floral", "Fruity", "Jasmine", "Rose", "Vanilla"], "Unforgettable", volume="75ml / 2.5 fl oz", **EDP)
P[-1]["note"] = ("Notes by tier (all sources agree): Walmart (barcode 719346256537 match, 2.5oz EDP; top plum, pomegranate / heart night-blooming jasmine, Turkish rose / base cashmere, vanilla, tonka absolute; amber floral) "
                 "+ Osmoz (top plum, pomegranate / heart jasmine, rose / base vanilla, tonka bean, cashmere wood; oriental floral; 'for women who want to impress and leave a memorable trail') "
                 "+ Ferwer (75ml, 2013, same notes) + FragranceX + makeup.uk (75ml). 2013 launch: Walmart, Osmoz, Ferwer, NST. 'Turkish' not used. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 3 Christina Aguilera Violet Noir EDP 75ml (women)
FS("0719346265997", CA, "Christina Aguilera Violet Noir Eau de Parfum 75ml", "Women", "75", "30.99", 2,
   [("Top", "Grapefruit, Passion Fruit, Nectarine Blossom"), ("Heart", "Rose, Iris, Orange Blossom"), ("Base", "Patchouli, Musk, Amber")],
   "Fruity · Floral · Amber", "Evenings and nights out; autumn and winter",
   "A mysterious, after-dark fruity floral – zesty grapefruit and passion fruit, powdery iris and rose, over patchouli and amber.",
   "Christina Aguilera Violet Noir Eau de Parfum 75ml is a women's fragrance launched in 2018, made for evenings that call for a little mystery. "
   "It opens bright and tangy with grapefruit and exotic passion fruit, softened by delicate nectarine blossom. "
   "The heart blooms with rose, powdery iris and orange blossom, giving it an elegant, feminine depth. "
   "It settles on a warm, sensual base of earthy patchouli, musk and amber – the darker, 'noir' side of the scent that lingers long into the night. "
   "The tall glass bottle with its purple floral lace pattern matches the scent's moody, romantic character.",
   [("Bright meets dark", "a zesty, fruity opening that deepens into a warm, mysterious patchouli and amber trail."),
    ("Powdery florals", "iris, rose and orange blossom give it a refined, grown-up heart."),
    ("Night-out ready", "made for evenings, parties and dates when you want to stand out."),
    ("Gift-worthy bottle", "the purple lace-patterned flacon looks beautiful on a dressing table.")],
   [("What does Violet Noir smell like?", "Juicy and tangy at first – grapefruit and passion fruit with a soft blossom note – then powdery and floral with iris and rose, drying down to warm, slightly earthy patchouli, musk and amber."),
    ("Does Violet Noir smell of violets?", "Not especially – the name refers to its dark, mysterious mood and purple bottle. The heart is a powdery mix of iris, rose and orange blossom rather than a violet soliflore."),
    ("When should I wear it?", "It is best in the evening and in the cooler months, when its warm patchouli and amber base can really shine.")],
   "", "Christina Aguilera Violet Noir Eau de Parfum 75ml – Women's Floral",
   "Shop Christina Aguilera Violet Noir 75ml Eau de Parfum for women. A mysterious fruity floral with grapefruit, passion fruit, iris, patchouli and amber.",
   ["Fruity", "Floral", "Oriental"], ["Fruity", "Floral", "Citrus", "Rose"], "Violet Noir", volume="75ml / 2.5 fl oz", **EDP)
P[-1]["note"] = ("Notes by tier (sources agree): Kaufland AT (EAN 0719346265997 match, 75ml; top grapefruit, passion fruit, nectarine blossom / heart rose, iris, orange blossom / base patchouli, musk, amber; dark red-violet bottle, floral ornaments) "
                 "+ Tesco UK (75ml; same tiers; 2018; fruity citrus amber) + JustMyLook (75ml; same; 'evenings that demand a little mystery') + makeup.uk. Bottle lace pattern: Kaufland + Zalando. "
                 "Parfumdreams gives a different pyramid (pear, lychee…) – looks like another product, not used. Women = supplier + sources." + AW)

# ---------------------------------------------------------------- 4 Coach Blue EDT 60ml (men)
FS("3386460113748", CO, "Coach Blue Eau de Toilette 60ml", "Men", "60", "41.49", 3,
   [("Top", "Lime, Absinthe"), ("Heart", "Black Pepper, Ozonic Accord"), ("Base", "Cedarwood, Amber")],
   "Aquatic · Aromatic · Fougère", "Daytime, office and weekends; spring and summer",
   "A breezy aquatic fougère – zesty lime and absinthe, a cool watery accord with black pepper, over cedar and amber.",
   "Coach Blue Eau de Toilette 60ml is a men's fragrance launched in 2020 and inspired by blue skies, open roads and cool breezes. "
   "It opens with a fresh, zesty splash of lime, given a green, herbal edge by absinthe. "
   "In the heart, an ozonic accord brings an airy, watery freshness while black pepper adds a lively spark. "
   "It dries down to cedarwood and amber, a clean, warm woody base that keeps the freshness grounded and easy to wear.",
   [("Fresh air in a bottle", "a cool, airy scent that feels like a drive with the windows down."),
    ("Effortless every day", "clean and versatile enough for the office, the gym bag or the weekend."),
    ("Subtle spice", "black pepper gives the aquatic freshness a more grown-up, masculine character."),
    ("Smart, compact bottle", "the 60ml size is a great way to try the scent or to gift it.")],
   [("What does Coach Blue smell like?", "Fresh and breezy – zesty lime with a herbal touch of absinthe, a cool, watery heart warmed by black pepper, and a clean finish of cedar and amber."),
    ("Is Coach Blue good for summer?", "Yes. Its citrus and aquatic notes make it especially refreshing in spring and summer and on warm days, though it is light enough to wear all year."),
    ("Is it suitable for the office?", "Very much so. As an Eau de Toilette with a clean, fresh profile it is easy-going and inoffensive, ideal for everyday and work wear.")],
   "", "Coach Blue Eau de Toilette 60ml – Men's Aquatic Fougère Fragrance",
   "Shop Coach Blue 60ml Eau de Toilette for men. A fresh aquatic fougère with lime, absinthe, black pepper, cedarwood and amber. Free UK delivery over £40.",
   ["Aquatic", "Aromatic", "Fougere"], ["Aquatic", "Citrus", "Woody", "Spicy"], "Coach Blue", **EDT)
P[-1]["note"] = ("Notes: the 6-note pyramid all sources share – Coach official (top lime, absinthe / heart black pepper, ozonic accord / base cedarwood, amber; 'blue skies, open roads, cool breezes') "
                 "+ Notino UK (same tiers; aromatic spicy) + Escentual / Lookfantastic 60ml (same + grapefruit, cedar leaf, sandalwood – extras not in every source, not used; aquatic fougère; perfumer Juliette Karagueuzoglou) "
                 "+ NST (April 2020 launch; aquatic aromatic fougère). EAN 3386460113748 confirmed on Superdrug marketplace + eBay (60ml). Men = supplier + sources." + AW)

# ---------------------------------------------------------------- 5 Clarins Hydra-Essentiel Silky Cream 50ml – needs review (formula / EAN)
item("Skincare", "3666057014178", "Clarins Hydra-Essentiel Silky Cream 50ml", CL, "Women", "39.99", 2,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [CL, "Women", "Skincare", "Moisturiser", "Face Cream", "Hydra-Essentiel", "Hyaluronic Acid", "Normal to Dry Skin", "Hydrating"],
     ("Clarins Hydra-Essentiel Silky Cream 50ml – Normal to Dry Skin",
      "Shop Clarins Hydra-Essentiel Silky Cream 50ml, a hydrating day moisturiser for normal to dry skin with hyaluronic acid. Free UK delivery over £40."),
     "A silky, quick-absorbing moisturiser that floods normal to dry skin with hydration for a plumped, comfortable feel.",
     "Clarins Hydra-Essentiel Silky Cream 50ml is a hydrating face moisturiser for women with normal to dry skin, from Clarins' Hydra-Essentiel range. "
     "Its fresh, silky cream texture melts into the skin and absorbs quickly, without a greasy finish. "
     "Hyaluronic acid works on the surface to help skin look plumper and smoother, while plant extracts including organic leaf of life (kalanchoe) help support the skin's own hydration. "
     "Skin is left feeling soft, supple and comfortable, with a fresh, healthy-looking glow.",
     [keys(("Hyaluronic acid", "a duo of high- and low-molecular-weight forms that helps plump the skin's surface and keep it hydrated."),
           ("Organic leaf of life (kalanchoe)", "a plant extract that helps support the skin's natural hydration.")),
      how("Apply every morning to cleansed skin, after your serum.",
          "Warm a little cream between your palms and smooth it over the face and neck, working from the centre outwards.",
          "Follow with sun protection during the day.")],
     [("Brand", CL), ("Product Name", "Hydra-Essentiel Silky Cream"), ("Product Type", "Hydrating face moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Women"), ("Skin Type", "Normal to dry skin"),
      ("Best For", "Daily morning hydration; especially in cold or dry weather")],
     [("Instant comfort", "skin feels softer and more comfortable as soon as it is applied."),
      ("Silky, never greasy", "the light cream texture sinks in quickly, so make-up goes on smoothly afterwards."),
      ("Plumped-looking skin", "hyaluronic acid helps smooth the look of dehydration lines."),
      ("A trusted name", "a French skincare classic that makes a lovely gift.")],
     [("Is Hydra-Essentiel Silky Cream suitable for dry skin?", "Yes. It is made for normal to dry skin. If your skin is very dry, apply it over a hydrating serum for extra comfort."),
      ("Can I wear it under make-up?", "Yes. The silky texture absorbs quickly and leaves no greasy film, so it makes a smooth base for foundation – just give it a minute to sink in."),
      ("Is it fragranced?", "It is softly scented and contains fragrance, so patch test first if your skin is sensitive to perfumes.")],
     "needs-review",
     "NEEDS REVIEW: formula/EAN – EAN 3666057014178 belongs to the earlier Hydra-Essentiel Silky Cream ('Crème Désaltérante', Vidal.fr: discontinued 2023; Superdrug mp-00171770 shows this EAN), "
     "but the supplier stockfile row lists both 3666057014178 and 3666057097980 (current [HA²] Silky Cream). Written for the current [HA²] formula; please check the jar – if it is the older formula, remove the hyaluronic-acid wording. "
     "Facts: Clarins UK ([HA²] Silky Cream 50ml, normal to dry skin, HA duo + organic leaf of life, every morning after serum, contains parfum) + Escentual (50ml, normal to dry, silky texture, HA + leaf of life, AM, apply centre outwards over face and neck, softly scented) "
     "+ Superdrug mp-00550474 (fresh silky texture that absorbs instantly; HA + leaf of life). Consumer-test %s not used. Women = supplier.")

# ---------------------------------------------------------------- 6 Clarins Purifying Toning Lotion 200ml
item("Skincare", "3380810378818", "Clarins Purifying Toning Lotion 200ml", CL, "Women", "22.49", 5,
     "Toning Lotion", "200", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [CL, "Women", "Skincare", "Toner", "Toning Lotion", "Combination Skin", "Oily Skin", "Mattifying", "Pore Refining"],
     ("Clarins Purifying Toning Lotion 200ml – Combination to Oily Skin",
      "Shop Clarins Purifying Toning Lotion 200ml for combination and oily skin. Meadowsweet and witch hazel help reduce shine and refine the look of pores."),
     "A fresh, lightweight toner for combination to oily skin – meadowsweet and witch hazel help reduce shine and refine the look of pores.",
     "Clarins Purifying Toning Lotion 200ml is a face toner for women with combination and oily skin, used after cleansing to complete the routine. "
     "Its lightweight, fast-absorbing lotion sweeps away the last traces of cleanser and impurities, leaving skin feeling fresh and clean. "
     "Meadowsweet helps limit excess sebum and keep skin looking matte, witch hazel tones and helps refine the look of pores, and Clarins' microbiota complex with saffron flower helps keep the skin in balance. "
     "The result is a clearer, more even-looking complexion with less shine – purified without that tight, stripped feeling.",
     [keys(("Meadowsweet", "helps limit excess sebum and keep skin looking matte and healthy."),
           ("Witch hazel", "a traditional astringent that tones and helps refine the look of pores."),
           ("Saffron flower and marine extracts", "part of Clarins' microbiota complex, helping to keep the skin's natural balance.")),
      how("Use morning and/or evening, after cleansing.",
          "Moisten two cotton pads with the lotion and sweep them gently over the face and neck.",
          "Follow with your serum and moisturiser.")],
     [("Brand", CL), ("Product Name", "Purifying Toning Lotion"), ("Product Type", "Face toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Combination to oily skin"),
      ("Best For", "Daily morning and evening cleansing routine; all year")],
     [("Less shine", "helps control excess oil so skin stays fresher and more matte."),
      ("Refined-looking pores", "witch hazel and meadowsweet help skin look smoother and clearer."),
      ("Fresh, not stripped", "a lightweight lotion that purifies without leaving skin tight."),
      ("Completes your cleanse", "removes the last traces of cleanser and preps skin for serum and moisturiser.")],
     [("Is it suitable for oily and combination skin?", "Yes – it is made specifically for combination and oily skin, to help reduce shine and refine the look of pores."),
      ("Should I use a toner after cleansing?", "Yes. A toner removes the last traces of cleanser and impurities and leaves skin fresh and balanced, so your serum and moisturiser can follow on clean skin."),
      ("Does it contain alcohol?", "Its ingredient list has no ethanol (drying alcohol), which is why it purifies without a stripped feeling. It does contain fragrance, so patch test first if your skin is sensitive.")],
     "done",
     "Clarins UK (Purifying Toning Lotion 200ml, oily and combination skin; meadowsweet limits sebum, witch hazel astringent, saffron flower polyphenols + laminaria microbiota; 'morning and/or evening on clean skin'; full INCI, no ethanol, contains parfum) "
     "+ Lookfantastic (200ml combination/oily; meadowsweet purifies, witch hazel mattifies, microbiota complex; after cleanser, two cotton pads over face and neck) "
     "+ John Lewis (combination and oily; removes cleanser residue). EAN 3380810378818 confirmed on Cherry Cosmetics + Glamourlooks. Consumer-test % not used. "
     "Supplier name 'Purifying Toning Face Lotion' – titled with the official name 'Purifying Toning Lotion'. Women = supplier.")

# ---------------------------------------------------------------- 7 Bobbi Brown Crushed Liquid Lip 5ml – Smoothie Move (needs review: size, as b1–b3)
SIZE_NR = ("NEEDS REVIEW: size – supplier says 5ml, but Lookfantastic, John Lewis, Walmart, The Beauty Look Book and Kosmetista give 6ml (0.2 oz) for Crushed Liquid Lip (same issue as the other shades 15/12 b1–b3); title kept at 5ml, please check the box. ")
item("Makeup", "0716170214818", "Bobbi Brown Crushed Liquid Lip 5ml – Smoothie Move", BB, "Unisex", "25.99", 2,
     "Liquid Lipstick", "5", "ml", "liquid-lipstick", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lipstick", "Liquid Lipstick", "Crushed Liquid Lip", "Smoothie Move", "Rose Brown"],
     ("Bobbi Brown Crushed Liquid Lip 5ml – Smoothie Move",
      "Shop Bobbi Brown Crushed Liquid Lip 5ml in Smoothie Move, a rosy brown-pink. A glossy, moisturising liquid lipstick with a soft, balm-like feel."),
     "A balm-soft liquid lip in Smoothie Move – a muted rose-brown with a glossy, comfortable finish.",
     "Bobbi Brown Crushed Liquid Lip 5ml in Smoothie Move is a moisturising liquid lipstick that combines full colour with the comfort of a balm and the plumped-up sheen of a gloss. "
     "Smoothie Move is a muted rosy brown-pink with a hint of red – a flattering, my-lips-but-better shade that looks a touch brighter in daylight. "
     "The lightweight, emollient formula is blended with a superfruit mix of cranberry, blueberry and raspberry, so lips feel nourished while the colour stays glossy and even.",
     [keys(("Superfruit blend", "cranberry, blueberry and raspberry seed oils in a nourishing, emollient base."),
           ("Vitamin E and plant oils", "help keep lips feeling soft and comfortable.")),
      how("Swipe on with the applicator, starting at the centre of the lips.",
          "Press your lips together to spread the colour.",
          "Use the tip of the wand to perfect the edges; add a second layer for more depth.")],
     [("Brand", BB), ("Product Name", "Crushed Liquid Lip"), ("Shade", "Smoothie Move – rosy brown-pink"),
      ("Volume", "5ml"), ("Gender", "Unisex"), ("Finish / Coverage", "Glossy, balm-like / full coverage"),
      ("Best For", "Everyday, polished colour; office to evening")],
     [("Everyday-easy shade", "a soft rose-brown that suits work, weekends and evenings alike."),
      ("Balm-like comfort", "an emollient, non-sticky formula that never feels tight."),
      ("Glossy, fuller look", "a juicy sheen that makes lips look plumper."),
      ("Treat-sized gift", "a Bobbi Brown favourite that slips into any make-up bag.")],
     [("What colour is Smoothie Move?", "A muted rosy brown-pink with a subtle red undertone – a natural, grown-up nude-rose with a glossy finish."),
      ("Is it a good nude for everyday?", "Yes. Its soft rose-brown tone is close enough to a natural lip colour to wear every day, but with more polish and definition than a balm."),
      ("How long does it last?", "It is designed for comfort and shine rather than all-day matte wear, so expect to reapply after eating or drinking, as with any glossy lip colour.")],
     "needs-review",
     SIZE_NR + "Formula: Lookfantastic (lightweight emollient liquid lip, balm + gloss, superfruit cranberry/blueberry/raspberry; swipe, press lips, perfect edges with wand tip) "
     "+ John Lewis (cranberry, raspberry, blueberry seed oils, tocopheryl acetate; balm-like feel, glossy plumped sheen). "
     "Shade: The Beauty Look Book ('a brown pink') + Kosmetista (muted rose-brown with red undertones, brighter in daylight). No official shade text found (shade discontinued on Bobbi Brown sites). "
     "EAN 0716170214818 not shown online. Taxonomy Liquid Lipsticks (no target-gender attribute).")

# ---------------------------------------------------------------- 8 Bobbi Brown Crushed Oil-Infused Gloss 6ml – After Party
item("Makeup", "0716170235516", "Bobbi Brown Crushed Oil-Infused Gloss 6ml – After Party", BB, "Unisex", "25.99", 2,
     "Lip Gloss", "6", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lip Gloss", "Crushed Oil-Infused Gloss", "After Party", "Deep Wine", "Hydrating"],
     ("Bobbi Brown Crushed Oil-Infused Gloss 6ml – After Party",
      "Shop Bobbi Brown Crushed Oil-Infused Gloss 6ml in After Party, a deep wine. A sheer, high-shine, non-sticky lip gloss with nourishing botanical oils."),
     "A high-shine, oil-infused gloss in After Party – a deep wine with a cushiony, non-sticky feel.",
     "Bobbi Brown Crushed Oil-Infused Gloss 6ml in After Party is a sheer, high-shine lip gloss that treats lips while it adds colour. "
     "After Party is a deep wine – a rich red with cool undertones – that gives a sophisticated, glossy flush of colour in one layer and builds for more depth. "
     "The cushiony, non-sticky formula is infused with a blend of botanical oils, including coffee seed, kukui, avocado and jojoba, plus hyaluronic acid and vitamins C and E, so lips look plumped and feel hydrated and comfortable.",
     [keys(("Botanical oil blend", "olive, apricot kernel, kukui, avocado, jojoba, coffee seed and castor seed oils help nourish and soften lips."),
           ("Hyaluronic acid", "helps lips feel hydrated and look smoother and fuller."),
           ("Vitamins C and E", "antioxidant care for soft, comfortable lips.")),
      how("Swipe the applicator across bare lips for a sheer wash of wine colour.",
          "Build up a second layer for a deeper shade.",
          "For a bolder look, layer it over Crushed Lip Color or your favourite lipstick.")],
     [("Brand", BB), ("Product Name", "Crushed Oil-Infused Gloss"), ("Shade", "After Party – deep wine"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Finish / Coverage", "High shine / sheer, buildable"),
      ("Best For", "Party and evening looks; autumn and winter")],
     [("Party-ready shine", "a glossy deep wine that instantly dresses up any look."),
      ("Care in every swipe", "nourishing oils and hyaluronic acid keep lips feeling soft and hydrated."),
      ("Non-sticky comfort", "a cushiony, smooth formula that feels good to wear."),
      ("Layer it your way", "wear it alone or over lipstick for a richer, glossier finish.")],
     [("What colour is After Party?", "A deep wine – a rich red with cool undertones. On its own it gives a sheer, glossy berry-red tint that you can build up for more depth."),
      ("Is it sticky?", "No. Bobbi Brown describes the formula as high-shine and non-sticky, with a cushiony, comfortable feel."),
      ("Can I wear it over lipstick?", "Yes – it is designed to be worn alone or layered over Crushed Lip Color or another lipstick for extra shine and a bolder look.")],
     "done",
     "Bobbi Brown UK official (Crushed Oil-Infused Lip Gloss 6ml; After Party 'A deep wine'; high shine, sheer, non-sticky; olive, apricot kernel, kukui, avocado, jojoba, coffee seed, castor seed oils, vitamin E, hyaluronic acid, vitamin C; swipe on or layer over Crushed Lip Color) "
     "+ Temptalia (After Party 'a deep red with subtle, cool undertones and a high-shine, glossy finish'; 0.2 oz) + Lyko ('12 – After Party', 6ml) + Boots / Sephora UK (6ml, same oils). "
     "6ml confirmed (supplier agrees). EAN 0716170235516 not shown online. Taxonomy Lip Gloss (hb-3-2-6-5-2, added to lib, no target-gender metafield).")

# ---------------------------------------------------------------- 9 Ellen Tracy Body Mist Gift Set Inspiring + Confident – needs review (no notes)
item("Bath & Body", "0849017007950", "Ellen Tracy Body Mist Gift Set 236ml Inspiring + 236ml Confident", ET, "Women", "18.49", 5,
     "Body Mist", "236", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fresh"], "fragrance": ["Floral", "Fresh"]},
     [ET, "Women", "Bath & Body", "Body Mist", "Gift Set", "Inspiring", "Confident", "Floral"],
     ("Ellen Tracy Body Mist Gift Set – Inspiring + Confident 2 x 236ml",
      "Shop the Ellen Tracy Body Mist Gift Set for women: Inspiring and Confident 236ml body mists. A fresh floral duo for day and evening, ready to gift."),
     "Two body mists in one set – fresh, uplifting Inspiring and bold, polished Confident, to spritz on from morning to night.",
     "The Ellen Tracy Body Mist Gift Set for women brings together two full 236ml body mists: Inspiring and Confident. "
     "Inspiring is the fresh, uplifting one – a light floral to wake up the senses during the day – while Confident is bolder and more polished, ready to carry you into the evening. "
     "Both are light, floral body mists to spray generously over the skin and clothes and refresh whenever you like, and they can be layered through the day.",
     [("What's Inside", ul(["Ellen Tracy Inspiring Body Mist 236ml", "Ellen Tracy Confident Body Mist 236ml"])),
      how("Hold at arm's length and mist over the body and clothes.",
          "Use Inspiring by day and Confident in the evening, or layer them.",
          "Reapply whenever you want a refresh; avoid the eyes and broken skin.")],
     [("Brand", ET), ("Product Name", "Body Mist Gift Set – Inspiring + Confident"), ("Product Type", "Body mist gift set"),
      ("Volume", "2 x 236ml / 2 x 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fresh"),
      ("Best For", "Day-to-evening freshening and gifting; all year")],
     [("Day and night duo", "a fresh daytime floral and a more polished evening one in a single set."),
      ("Generous sizes", "two full 236ml bottles to spray all over, every day."),
      ("Light and layerable", "softer than perfume, perfect for topping up or layering."),
      ("Gift-ready value", "an easy, affordable present for birthdays, Christmas or Secret Santa.")],
     [("What is in the Ellen Tracy Inspiring and Confident set?", "Two 236ml body mists: Inspiring and Confident."),
      ("What is the difference between Inspiring and Confident?", "Both are light floral mists. Inspiring is the fresher, more uplifting of the two, ideal for daytime, while Confident is bolder and more polished, a natural pick for the evening."),
      ("Can I layer the two mists?", "Yes. Body mists are light, so you can wear one in the morning and the other later, or spray both together for your own blend.")],
     "needs-review",
     "NEEDS REVIEW: no fragrance notes found for either mist, so none are listed – please add from the box if shown. Contents 2 x 236ml Inspiring + Confident: "
     "Superdrug marketplace (set name; 'bundles 236ml Inspiring with 236ml Confident'; 'a daytime-floral and polished evening-floral pair') "
     "+ Cosmetify (full set name; floral, woody, fresh; Inspiring 'fresh and uplifting', Confident 'bold and empowering'; spray and layer through the day). "
     "Ellen Tracy 'Inspire' EDP and Confident EDP notes exist but are not confirmed for these mists – not used. Women = supplier. EAN not shown online (0849017 = Ellen Tracy prefix).")

# ---------------------------------------------------------------- 10 Givenchy Gentleman Society Deodorant Spray 150ml (men)
item("Bath & Body", "3274872499355", "Givenchy Gentleman Society Deodorant Spray 150ml", GV, "Men", "31.49", 2,
     "Deodorant Spray", "150", "ml", "deodorant", GPC["personal-care"], {},
     [GV, "Men", "Bath & Body", "Deodorant", "Deodorant Spray", "Gentleman Society", "Woody Floral"],
     ("Givenchy Gentleman Society Deodorant Spray 150ml – Men's Deodorant",
      "Shop Givenchy Gentleman Society Deodorant Spray 150ml for men. A refreshing woody floral deodorant with sage, narcissus, vetiver and vanilla."),
     "A refreshing woody-floral deodorant – the Gentleman Society scent of sage, narcissus and vetiver over creamy sandalwood and vanilla.",
     "Givenchy Gentleman Society Deodorant Spray 150ml is a men's refreshing spray deodorant scented with Gentleman Society Eau de Parfum. "
     "It brings the fragrance's modern, unconventional character to your daily routine: aromatic sage and cardamom up front, an unexpected floral heart of narcissus with earthy vetiver, "
     "and a smooth, warm base of cedarwood, sandalwood and vanilla. "
     "It gives long-lasting deodorant freshness with a refined trail of scent, and the can is made from 100% recycled aluminium.",
     [notes(("Top", "Sage, Cardamom"), ("Heart", "Narcissus, Vetiver"), ("Base", "Cedarwood, Sandalwood, Vanilla")),
      how("Shake well and hold the can about 15cm from the skin.",
          "Spray onto clean, dry underarms.",
          "Do not use on irritated, damaged or freshly waxed skin; avoid the eyes and keep away from heat and flames.")],
     [("Brand", GV), ("Product Name", "Gentleman Society Deodorant Spray"), ("Product Type", "Perfumed deodorant spray"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Woody · Floral · Aromatic"),
      ("Best For", "Everyday freshness; layering with Gentleman Society Eau de Parfum")],
     [("Designer scent, daily ritual", "the Gentleman Society signature from the first spray of the morning."),
      ("Modern masculinity", "an unexpected floral heart makes it feel refined and contemporary."),
      ("Perfect for layering", "use it before the Eau de Parfum for a fuller, longer-lasting trail."),
      ("Considered packaging", "a sleek can made from 100% recycled aluminium.")],
     [("What does Gentleman Society deodorant smell like?", "Aromatic and warm – fresh sage and cardamom, a smooth floral-earthy heart of narcissus and vetiver, and a creamy finish of sandalwood, cedar and vanilla, just like the Eau de Parfum."),
      ("Is it an antiperspirant?", "No. It is a refreshing perfumed deodorant that keeps you feeling fresh; it is not sold as an antiperspirant to stop sweating."),
      ("Is it suitable for sensitive skin?", "It contains alcohol and fragrance, so avoid applying it straight after shaving or waxing, and patch test first if your skin is sensitive.")],
     "done",
     "Notes = Gentleman Society EDP: Givenchy UK official (Gentleman Society Spray Deodorant 150ml; top sage, cardamom / heart narcissus, vetiver / base cedarwood, sandalwood, vanilla; woody-floral; warning: not on irritated, damaged or recently waxed skin) "
     "+ Escentual (150ml deo; same notes; floral woody; spray on the underarms) + Lookfantastic (150ml, 'infused with Gentleman Society EDP', 100% recycled aluminium; woody floral aromatic; same notes). "
     "No source calls it an antiperspirant; alcohol is first ingredient. EAN 3274872499355 confirmed on Flaconi DE + ICI Paris XL (150ml). Origins (France, Madagascar…) not used. Men = supplier + sources.")

write_outputs()
