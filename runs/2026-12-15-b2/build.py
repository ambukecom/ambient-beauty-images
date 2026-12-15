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
BH, BV, BIO, BB, CA = "Beverly Hills Polo Club", "Bvlgari", "Biotherm", "Bobbi Brown", "Christina Aguilera"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")

# ---------------------------------------------------------------- 1 BHPC Sport 9 EDT 100ml (men)
FS("6291107168210", BH, "Beverly Hills Polo Club Sport 9 Eau de Toilette 100ml", "Men", "100", "23.49", 5,
   [("Top", "Citrus"), ("Heart", "Cedarwood"), ("Base", "Musk")],
   "Citrus · Woody · Fresh", "Daytime, work and the gym; spring and summer",
   "A clean, energising men's scent – bright citrus over cedarwood, finished with soft musk.",
   "Beverly Hills Polo Club Sport 9 Eau de Toilette 100ml is a men's fragrance from the numbered Sport collection, and it is the fresh, citrus-woody choice of the range. "
   "It opens with a lively splash of citrus that feels instantly awake and clean. "
   "Cedarwood comes through in the heart, giving the freshness a dry, polished backbone so it never turns sharp or thin. "
   "As it settles, a soft musk rounds everything off, leaving a smooth, close-to-the-skin trail that suits busy days.",
   [("Fresh without fuss", "a crisp citrus-and-cedar scent that is easy to wear from morning meetings to after-work plans."),
    ("Built for warm days", "light and energising, ideal for spring, summer and post-gym freshness."),
    ("Generous and affordable", "a full 100ml bottle you can spray freely every day."),
    ("Easy stocking filler", "a safe, crowd-pleasing pick for dads, brothers and older teens.")],
   [("What does Beverly Hills Polo Club Sport 9 smell like?", "Like a fresh shower-and-go scent: zesty citrus first, then clean cedarwood, settling into a soft musk – fresh and woody rather than sweet."),
    ("How is Sport 9 different from the other Sport numbers?", "Each number is a different scent. Sport 9 is the citrus-woody, everyday-fresh option, while Sport 2, for example, is warm and spicy with oud and leather."),
    ("Is it a good fragrance for the gym or office?", "Yes. As a light, clean Eau de Toilette it is unlikely to overpower a room, which makes it well suited to the office, the gym and warm weather; reapply later in the day if you want more.")],
   "", "Beverly Hills Polo Club Sport 9 Eau de Toilette 100ml – Men's Citrus",
   "Shop Beverly Hills Polo Club Sport 9 100ml Eau de Toilette for men. A fresh citrus-woody everyday scent with cedarwood and musk. Free UK delivery over £40.",
   ["Citrus", "Woody", "Fresh"], ["Citrus", "Woody", "Fresh"], "Sport 9", **EDT)
P[-1]["note"] = ("Notes: only tiers both sources agree on – McCabe's (Sport No 9 EDT 100ml: top citrus + marine accords / heart white cedar + spices / base green nuances + musk) "
                 "and Nahdi KSA (Sport 9 EDT for Men 100ml, 'Citrus Woody': top bergamot, lemon, mandarin / middle cedar, vetiver, patchouli / base ambergris, musk) → Top Citrus / Heart Cedarwood / Base Musk. "
                 "Cosmetify ('citrus, woody, fresh and musk') agrees. Carrefour UAE lists different notes on a 50ml page – not used. "
                 "Men = supplier + all retailers. EAN 6291107168210 not shown online (stockfile also lists 8718719850053)." + AW)

# ---------------------------------------------------------------- 2 BHPC Sport 9 Pour Femme EDP 100ml (women)
FS("6291107162720", BH, "Beverly Hills Polo Club Sport 9 Pour Femme Eau de Parfum 100ml", "Women", "100", "23.49", 5,
   [("Top", "Raspberry, Blood Orange"), ("Heart", "Honeysuckle, Orange Blossom"), ("Base", "Cashmere Wood, Vanilla, Amber")],
   "Floral · Fruity · Sweet", "Daytime, weekends and dates; spring and summer",
   "A sparkling, sweet fruity floral – juicy raspberry and blood orange over honeysuckle and soft vanilla.",
   "Beverly Hills Polo Club Sport 9 Pour Femme Eau de Parfum 100ml is a women's fragrance and the feminine partner to Sport 9 for men. "
   "It opens playfully with sorbet-like raspberry and tangy blood orange, bright and mouth-watering from the first spray. "
   "Honeysuckle and orange blossom then bloom in the heart, turning the fruit into a soft, sunny bouquet. "
   "The dry-down is warm and cosy: cashmere wood, vanilla and a touch of amber give it a smooth, gently sweet finish that stays close to the skin.",
   [("Fun and fruity", "a cheerful raspberry-and-orange opening that feels like summer in a bottle."),
    ("Soft, cosy finish", "vanilla and cashmere wood keep the sweetness smooth rather than sugary."),
    ("Eau de Parfum strength", "a richer concentration that lasts better than a body mist or Eau de Toilette."),
    ("Great-value gift", "a full 100ml bottle at a price that makes it an easy present for a friend, sister or teenager.")],
   [("What does Sport 9 Pour Femme smell like?", "Like a raspberry sorbet with a twist of blood orange, softened by honeysuckle and orange blossom and finished with creamy vanilla and warm woods."),
    ("Is it very sweet?", "It is sweet and fruity, but the floral heart and woody, amber base keep it balanced – more juicy and bright than sugary or gourmand."),
    ("Is it the same scent as Sport 9 for men?", "No. They are designed as a pair, but the men's Sport 9 is fresh citrus-woody, while Pour Femme is a separate fruity floral Eau de Parfum for women.")],
   "", "Beverly Hills Polo Club Sport 9 Pour Femme EDP 100ml – Women's Floral",
   "Shop Beverly Hills Polo Club Sport 9 Pour Femme 100ml Eau de Parfum for women. A sweet fruity floral with raspberry, blood orange, honeysuckle and vanilla.",
   ["Floral", "Fruity"], ["Floral", "Fruity", "Vanilla"], "Sport 9 Pour Femme", **EDP)
P[-1]["note"] = ("Notes by tier: McCabe's (Pour Femme No. 9 EDP 100ml: top raspberry sorbet, blood orange / heart honeysuckle, orange blossom / base cashmere wood, vanilla, amber; 'sparkling floral', 'fruity and floral') "
                 "+ Supamart (Sport 9 Pour Femme EDP 100ml, 'Floral • Fruity': same notes plus osmanthus and musk – extras not used). "
                 "Women = supplier + both retailers. EAN 6291107162720 not shown online." + AW)

# ---------------------------------------------------------------- 3 Bvlgari Man Terrae Essence EDP 100ml (men)
FS("0783320416101", BV, "Bvlgari Man Terrae Essence Eau de Parfum 100ml", "Men", "100", "57.99", 2,
   [("Top", "Citron"), ("Heart", "Vetiver, Orris"), ("Base", "Terrae Accord, Styrax")],
   "Woody · Vetiver · Earthy", "Autumn and winter; office, dinners and evenings",
   "A warm, earthy woody vetiver – sunny citron over smoky vetiver, grounded by Bvlgari's own Terrae accord.",
   "Bvlgari Man Terrae Essence Eau de Parfum 100ml is a men's fragrance created by master perfumer Alberto Morillas and launched in 2021 as part of the BVLGARI Man collection. "
   "Its name means 'of the earth', and the scent delivers exactly that: it opens with a bright, sun-warmed citron before turning deeper and drier. "
   "In the heart, two vetivers – one smoky, one earthy – meet powdery orris, giving the fragrance its rich, rooty character. "
   "The dry-down rests on the exclusive Terrae accord and resinous styrax, a warm, soil-like finish that feels instinctive and grounded.",
   [("Earth in a bottle", "a genuinely earthy vetiver scent, built around an accord created exclusively for Bvlgari."),
    ("Refined, not rugged", "citron brightness and smooth orris keep the earthiness polished enough for the office."),
    ("Made for cooler months", "warm and woody, at its best in autumn and winter."),
    ("A luxury gift", "a statement Bvlgari bottle for the man who prefers quiet, sophisticated scents.")],
   [("What does Bvlgari Man Terrae Essence smell like?", "Like warm earth after sunshine: a fresh burst of citron, then dry, smoky vetiver and soft iris, settling into a rich, resinous and slightly mineral woody base."),
    ("Who would like Terrae Essence?", "Men who enjoy natural, woody scents such as vetiver and cedar rather than sweet or aquatic fragrances – it is understated but distinctive."),
    ("When is the best time to wear it?", "Its warm woody vetiver character suits autumn and winter best, and it is versatile enough for the office, dinners and evenings out.")],
   "", "Bvlgari Man Terrae Essence Eau de Parfum 100ml – Men's Woody Vetiver",
   "Shop Bvlgari Man Terrae Essence 100ml Eau de Parfum for men. A warm, earthy woody vetiver fragrance with citron, orris and styrax by Alberto Morillas.",
   ["Woody", "Citrus"], ["Woody", "Citrus"], "Man Terrae Essence", **EDP)
P[-1]["note"] = ("Notes: Bulgari HK (ref 41610, 100ml, 'Woody Vetiver'; opening citron essence + calamansi accord / heart two vetivers + orris concrete / dry-down Terrae accord + styrax; Alberto Morillas) "
                 "+ Notino IE (Terrae Essence EDP 100ml for men, top lemon / middle vetiver / base earthy notes; 2021, Morillas; EAN 783320416101 in image file names) "
                 "+ Escentual review (citrus opening, vetiver, orris, terrae accord, styrax; 2021). Men = supplier + Notino + Lookfantastic." + AW)

# ---------------------------------------------------------------- 4 Bvlgari Man Wood Essence EDP 60ml (men)
FS("0783320461019", BV, "Bvlgari Man Wood Essence Eau de Parfum 60ml", "Men", "60", "53.99", 5,
   [("Top", "Coriander, Italian Citrus Zest"), ("Heart", "Cypress"), ("Base", "Cedarwood, Benzoin")],
   "Woody · Citrus · Aromatic", "Daytime and office wear; spring through autumn",
   "A green, natural woody scent – Italian citrus and coriander over cypress and warm cedarwood.",
   "Bvlgari Man Wood Essence Eau de Parfum 60ml is a men's fragrance from the BVLGARI Man collection, inspired by the life force of wood and made for the modern city man who feels connected to nature. "
   "It opens with sparkling Italian citrus zest sharpened by aromatic coriander. "
   "The heart turns green and woody with cypress, which carries the 'Wood' promise of the name from the very first minutes. "
   "It dries down on cedarwood softened by a warm, balsamic touch of benzoin, leaving a clean, natural woody trail.",
   [("Wood, the fresh way", "a crisp, green take on woody fragrance rather than a heavy or smoky one."),
    ("Everyday elegance", "clean citrus and cypress make it easy to wear to work and through the day."),
    ("Handy 60ml size", "a smart, travel-friendly bottle of a Bvlgari signature."),
    ("A gift with class", "a refined designer scent for the man in your life who likes understated freshness.")],
   [("What does Bvlgari Man Wood Essence smell like?", "Fresh and green to begin, with zesty citrus and spicy coriander, then the outdoorsy, slightly resinous feel of cypress, drying down to clean cedarwood with a soft, warm sweetness."),
    ("Is it the same as Man Wood Essence Parfum?", "No. This is the original Eau de Parfum. Bvlgari also makes a newer Parfum version, which is a different, more intense concentration."),
    ("Is it suitable for daytime and the office?", "Yes. Its fresh citrus-woody character makes it one of the easiest Bvlgari Man scents to wear by day, from the office to weekends.")],
   "", "Bvlgari Man Wood Essence Eau de Parfum 60ml – Men's Woody Citrus",
   "Shop Bvlgari Man Wood Essence 60ml Eau de Parfum for men. A fresh, natural woody fragrance with Italian citrus, coriander, cypress and cedarwood.",
   ["Woody", "Citrus", "Aromatic"], ["Woody", "Citrus"], "Man Wood Essence", volume="60ml / 2 fl oz", **EDP)
P[-1]["note"] = ("Notes: only those both sources agree on – Harrods (Man Wood Essence EDP 60ml: top Italian citrus zests, coriander / middle cypress wood, Haitian vetiver / base cedarwood, ambergris, benzoin) "
                 "+ Dillard's (EDP 2/3.4/5 oz, 'Woody Aromatic': top coriander, Italian citrus zest / heart cypress, guaiac wood / dry-down cedarwood, benzoin; Morillas; 'inspired by the life force of wood'). "
                 "Vetiver, ambergris and guaiac wood (one source each) not used. Lookfantastic (summary) lists the 60ml EDP and calls it 'Floral Woody'. "
                 "Men = supplier + Harrods ('the man in your life'). EAN 0783320461019 not found online." + AW)

# ---------------------------------------------------------------- 5 Biotherm Aquasource Cica Nutri Cream 50ml
item("Skincare", "3614273393546", "Biotherm Aquasource Cica Nutri Cream 50ml", BIO, "Unisex", "32.99", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [BIO, "Unisex", "Skincare", "Face Cream", "Moisturiser", "Aquasource", "Cica", "Centella Asiatica", "Dry Skin", "Hydration"],
     ("Biotherm Aquasource Cica Nutri Cream 50ml – Soothing Moisturiser",
      "Shop Biotherm Aquasource Cica Nutri Cream 50ml, a comforting Life Plankton and centella moisturiser to soothe tight, dry skin. Free UK delivery over £40."),
     "A comforting cica moisturiser – Life Plankton and centella asiatica soothe tight, dry skin and leave it soft.",
     "Biotherm Aquasource Cica Nutri Cream 50ml is a nourishing face moisturiser for everyone whose skin feels dry, tight or easily uncomfortable. "
     "It pairs Biotherm's signature Life Plankton, a probiotic extract that supports skin regeneration and the skin barrier, with centella asiatica (cica), known for helping skin hold on to moisture and calming redness. "
     "The light cream melts into the skin without stickiness, relieving the feeling of tightness straight away and leaving the face softer, suppler and soothed. "
     "Use it morning and evening as the last step of your routine.",
     [keys(("Life Plankton", "Biotherm's probiotic extract, helping skin regenerate and strengthening the skin barrier."),
           ("Centella asiatica (cica)", "helps the skin barrier retain moisture and reduces the look of redness."),
           ("Shea butter, apricot kernel oil and panthenol", "nourish and comfort dry skin.")),
      how("Apply to clean skin, morning and/or evening, as the last step of your skincare routine and before make-up.",
          "Dot a small amount over the face and neck, avoiding the eye area.",
          "Massage gently from the centre of the face outwards until absorbed.")],
     [("Brand", BIO), ("Product Name", "Aquasource Cica Nutri Cream"), ("Product Type", "Nourishing face moisturiser"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry and dehydrated skin, including skin that feels tight or sensitive"),
      ("Best For", "Daily comfort and hydration; colder months and dry, tight skin")],
     [("Instant comfort", "relieves the feeling of tightness as soon as it goes on."),
      ("Light but nourishing", "a soft cream that sinks in quickly with no sticky feel, so it works under make-up."),
      ("Barrier-friendly", "Life Plankton and cica help keep the skin strong, calm and hydrated."),
      ("For everyone", "a simple, comforting moisturiser that suits any routine.")],
     [("Is it suitable for sensitive skin?", "It is designed to soothe and comfort, with centella to calm redness, and is well suited to dry skin that feels tight or reactive. As with any new skincare, patch test first if your skin is very sensitive."),
      ("How is Cica Nutri different from the original Aquasource Cream?", "The Cica Nutri version is richer and more comforting, adding centella asiatica to Life Plankton – a better choice for dry or tight skin than the lighter, purely hydrating textures in the range."),
      ("Can I use it under make-up?", "Yes. Biotherm recommends it as the last step of your morning routine before make-up, and the light texture absorbs without leaving the skin sticky.")],
     "done",
     "Biotherm UK (int.biotherm.com BIO111056: 'comforting light cream', moisturiser for dry skin, Life Plankton + centella asiatica, reduces tight feelings, softer soothed skin; full INCI incl. shea butter, apricot kernel oil, panthenol, ceramide NP; how-to; EAN in packshot file name) "
     "+ Lookfantastic (Centella Asiatica + Life Plankton, plumps and nourishes, long-lasting hydration, apply to cleansed face AM/PM; INCI first 10 match). "
     "'500 hours hydration' (Biotherm) and '48h' (Cocooncenter summary) claims not used – they conflict. Unisex = supplier.")

# ---------------------------------------------------------------- 6 Biotherm Homme Sensitive Shaving Foam 3 x 50ml set
item("Skincare", "3367729022599", "Biotherm Homme Sensitive Shaving Foam Gift Set 3 x 50ml", BIO, "Men", "31.49", 5,
     "Shaving Foam", "50", "ml", "shaving-cream", GPC["personal-care"], {},  # shaving-cream category has no age-group attribute
     [BIO, "Men", "Skincare", "Shaving Foam", "Shaving", "Gift Set", "Travel Size", "Sensitive Skin", "Men's Grooming"],
     ("Biotherm Homme Sensitive Shaving Foam Gift Set 3 x 50ml – Men's Shave",
      "Shop the Biotherm Homme Sensitive Shaving Foam Gift Set, 3 x 50ml travel-size cans of foam for sensitive skin, for a comfortable shave at home or away."),
     "Three travel-size cans of Biotherm Homme shaving foam for sensitive skin – a comfortable shave wherever you are.",
     "The Biotherm Homme Sensitive Shaving Foam Gift Set brings together three 50ml cans of shaving foam for men, sized for the gym bag, wash bag or weekend away. "
     "The foam is made for sensitive skin: it helps the razor glide smoothly to reduce the risk of irritation and leaves the skin feeling comfortable after shaving. "
     "Like the rest of the Biotherm Homme range, it contains the brand's thermal plankton extract, alongside glycerin and soothing allantoin. "
     "Three compact cans mean you always have one to hand – or one to share.",
     [("What's Inside", ul(["3 x Biotherm Homme Sensitive Shaving Foam 50ml"])),
      keys(("Thermal plankton extract (Vitreoscilla ferment)", "Biotherm's signature ingredient, included to care for the skin."),
           ("Glycerin and allantoin", "help keep the skin comfortable and soothed during and after shaving.")),
      how("Wet the face with warm water.",
          "Shake the can and dispense a small amount of foam into your hand, then apply evenly over the beard area.",
          "Shave in the direction of hair growth, rinsing the blade often.",
          "Rinse the skin thoroughly when you have finished and follow with a moisturiser.")],
     [("Brand", BIO), ("Product Name", "Homme Sensitive Shaving Foam Gift Set"), ("Product Type", "Men's shaving foam set"),
      ("Volume", "3 x 50ml"), ("Gender", "Men"), ("Skin Type", "Sensitive skin"),
      ("Best For", "Travel, the gym and gifting; daily shaving")],
     [("Kind to sensitive skin", "a foam designed for skin that is prone to razor discomfort."),
      ("Travel-ready", "50ml cans are small enough for a wash bag or carry-on."),
      ("Three for one", "keep one at home, one at the gym and one for trips."),
      ("Easy gift", "a practical stocking filler for any man who shaves.")],
     [("Is this shaving foam suitable for sensitive skin?", "Yes. The set is made for sensitive skin, with a foam that helps the razor glide and leaves skin comfortable. Avoid applying to cut or irritated skin."),
      ("Can I take the 50ml cans in hand luggage?", "Each can is 50ml, which is within the usual 100ml limit for liquids, but it is a pressurised aerosol – check your airline's rules on aerosols before you fly."),
      ("How long does a 50ml can last?", "It depends on your beard and how often you shave; you only need a small amount of foam per shave, so each travel can covers a good number of shaves.")],
     "done",
     "Set 3 x 50ml sensitive shaving foam: Cosmetify ('Biotherm Homme Gift Set Sensitive Shaving Foam 3 x 50ml', sensitive skin, dermatologically tested) "
     "+ Worldshop ('Homme Shaving Essentials Travel Size Shaving Foam Set 3 x 50 ml'; INCI glycerin, allantoin, menthol, Vitreoscilla ferment). "
     "Heathrow WDF (summary: mini trio, sensitive skins, thermal plankton) + Notino 200ml Homme foam (sensitive, rinse after) agree on sensitive/plankton. "
     "Aloe vera / green tea (Cosmetify only) not used. EAN 3367729022599 not found online. Men = supplier. Category Skincare per supplier tab.")

# ---------------------------------------------------------------- 7/8 Bobbi Brown Crushed Liquid Lip
CLL_SRC = ("Formula: Lyko (5ml, 'look of a liquid lipstick meets the comfortable feel of a balm', emollient-rich full coverage, superfruit cranberry/blueberry/raspberry; how-to; marked discontinued) "
           "+ Temptalia / John Lewis (same superfruit blend, INCI cranberry, raspberry, bilberry, sunflower seed oils, tocopheryl acetate). ")
def CLL(bc, shade, colour, price, hook, opening, love, faqs, seo_d, tag2, note):
    item("Makeup", bc, f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", BB, "Unisex", price, 2,
         "Liquid Lipstick", "5", "ml", "liquid-lipstick", GPC["lipstick"], {},
         [BB, "Unisex", "Makeup", "Lipstick", "Liquid Lipstick", "Crushed Liquid Lip", shade, tag2],
         (f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", seo_d), hook, opening,
         [keys(("Superfruit blend", "cranberry, blueberry and raspberry extracts in a nourishing, emollient base."),
               ("Vitamin E and plant oils", "help keep lips feeling soft and comfortable.")),
          how("Swipe on with the applicator, starting at the centre of the lips.",
              "Press your lips together to spread the colour.",
              "Use the tip of the wand to perfect the edges; add a second layer for more intensity.")],
         [("Brand", BB), ("Product Name", "Crushed Liquid Lip"), ("Shade", f"{shade}" + (f" – {colour}" if colour else "")),
          ("Volume", "5ml"), ("Gender", "Unisex"), ("Finish / Coverage", "Glossy, balm-like / full coverage"),
          ("Best For", "Comfortable everyday colour; buildable from soft to bold")],
         love, faqs, "needs-review", note)

CLL("0716170214894", "In A Jam", "muted deep rose-pink", "25.99",
    "A glossy, balm-soft liquid lip in In A Jam – a muted, deep rose-pink with a juicy, comfortable finish.",
    "Bobbi Brown Crushed Liquid Lip 5ml in In A Jam is a moisturising liquid lipstick that pairs the colour of a liquid lipstick with the comfort of a balm and the plumped-up sheen of a gloss. "
    "In A Jam is a muted, darker rose-pink – a jammy, berry-tinted pink that looks polished without trying too hard. "
    "The emollient, full-coverage formula is blended with cranberry, blueberry and raspberry extracts, so it keeps lips feeling nourished while the colour stays rich and glossy.",
    [("Wearable deep pink", "a muted rose that flatters many skin tones and works from desk to dinner."),
     ("Balm-like comfort", "an emollient formula that feels soft and cushioning, not tight or dry."),
     ("Glossy, fuller look", "a juicy sheen that makes lips look plumper."),
     ("Stocking-filler sized", "a Bobbi Brown treat that slips into any make-up bag.")],
    [("What colour is In A Jam?", "A muted, deeper rose-pink – think berry jam rather than bubblegum – with a glossy, creamy finish."),
     ("Is it a matte liquid lipstick?", "No. It is glossy, with a balm-like feel, so it is far more comfortable than a long-wear matte."),
     ("Is it good for dry lips?", "It is formulated to feel moisturising, with an emollient base and superfruit extracts; for very dry lips, smooth on a lip balm first and let it sink in.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in In A Jam, a muted deep rose-pink. A glossy, moisturising liquid lipstick with a comfortable, balm-like feel.",
    "Pink",
    "NEEDS REVIEW: size – supplier and Lyko/ASOS/Purplle say 5ml, Temptalia lists 0.2 oz and John Lewis 6ml for Crushed Liquid Lip (same issue as Bitter Sweet / Cool Beets on 15/12 b1); title kept at 5ml, please check the box. "
    + CLL_SRC + "Shade: Temptalia ('a muted, darker pink with moderate, warm undertones and a glossy, cream finish') + ASOS ('a deep blue-rose shade'). Lyko marks the shade discontinued. "
      "EAN 0716170214894 not shown online. Taxonomy Liquid Lipsticks (no target-gender attribute).")

CLL("0716170214870", "Haute Cocoa", "", "25.99",
    "Bobbi Brown's balm-soft Crushed Liquid Lip in Haute Cocoa – glossy, full-coverage colour with a cushiony, comfortable feel.",
    "Bobbi Brown Crushed Liquid Lip 5ml in Haute Cocoa is a moisturising liquid lipstick that pairs the colour of a liquid lipstick with the comfort of a balm and the plumped-up sheen of a gloss. "
    "Its emollient, full-coverage formula is blended with a superfruit mix of cranberry, blueberry and raspberry extracts, giving nourishing comfort both straight away and over time. "
    "Swipe it on for bold, glossy colour, or press it in with a fingertip for a softer wash.",
    [("Balm-like comfort", "an emollient formula that feels soft and cushioning rather than drying."),
     ("Full coverage, one swipe", "rich colour with a juicy, glossy finish."),
     ("Superfruit care", "cranberry, blueberry and raspberry extracts in every swipe."),
     ("Lovely little gift", "a Bobbi Brown favourite that fits any stocking or make-up bag.")],
    [("What finish does Crushed Liquid Lip have?", "A glossy, balm-like finish with full coverage – comfortable like a balm, with the sheen of a gloss."),
     ("Will it feel drying?", "It is designed not to: the formula is emollient and moisturising, so it feels comfortable rather than tight like a long-wear matte."),
     ("How do I get a softer look?", "Dab a little on and press it in with your fingertip, or blot with a tissue, for a sheer, stained effect; layer it for full intensity.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in Haute Cocoa. A glossy, moisturising liquid lipstick with full coverage, a balm-like feel and fruit extracts.",
    "Glossy",
    "NEEDS REVIEW: (1) shade colour not confirmed – Lyko and John Lewis list Haute Cocoa with no colour words and no other source describes it, so no colour is stated; please add it from the box. "
    "(2) size – supplier and Lyko say 5ml, Temptalia 0.2 oz, John Lewis 6ml (same as b1); title kept at 5ml. "
    + CLL_SRC + "Lyko marks the shade discontinued. EAN 0716170214870 not shown online. Taxonomy Liquid Lipsticks (no target-gender attribute).")

# ---------------------------------------------------------------- 9 Christina Aguilera Secret Potion Body Lotion 150ml
SP_NOTES = notes(("Top", "Passion Fruit, Lemon, Mandarin"), ("Heart", "Jasmine, Lotus, Orange Blossom"), ("Base", "Tonka Bean, Musk, Amber"))
SP_SRC = ("Secret Potion notes by tier: Parfumdreams (EDP: top lemon, mandarin, passion fruit / heart jasmine, lotus flower, orange / base amber, musk, tonka bean – from page summary) "
          "+ NST Perfume (2011 launch, women's 'floriental': passion fruit, lemon, mandarin, lotus, jasmine, orange blossom, tonka bean, ebony, musk) "
          "+ Shop-Apotheke lotion page (same notes incl. amber). Ebony not used (one tier source). ")
item("Bath & Body", "0737052456164", "Christina Aguilera Secret Potion Body Lotion 150ml", CA, "Women", "17.49", 5,
     "Body Lotion", "150", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     [CA, "Women", "Bath & Body", "Body Lotion", "Secret Potion", "Fruity Floral", "Fragranced"],
     ("Christina Aguilera Secret Potion Body Lotion 150ml – Women's",
      "Shop Christina Aguilera Secret Potion Body Lotion 150ml for women. A fruity floral lotion with passion fruit, jasmine and tonka. Free UK delivery over £40."),
     "A silky, scented body lotion – juicy passion fruit and citrus over jasmine and lotus, warmed by tonka and musk.",
     "Christina Aguilera Secret Potion Body Lotion 150ml is a women's fragranced body lotion scented with Secret Potion, the singer's fruity floral perfume first launched in 2011. "
     "The lightweight formula absorbs quickly, leaving skin soft and smooth with a delicate veil of fragrance. "
     "The scent opens with passion fruit, lemon and mandarin, blooms into jasmine, lotus and orange blossom, and settles on a warm, sensual base of tonka bean, musk and amber – the 'potion' of the name.",
     [SP_NOTES,
      how("Smooth over clean, dry skin after a bath or shower, massaging until absorbed.",
          "Use daily, paying extra attention to dry areas such as elbows and knees.",
          "Layer under Secret Potion Eau de Parfum for a longer-lasting scent.")],
     [("Brand", CA), ("Product Name", "Secret Potion Body Lotion"), ("Product Type", "Fragranced body lotion"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Oriental"),
      ("Best For", "Everyday after-shower care; layering with the perfume")],
     [("Soft skin, light scent", "moisturises and leaves a subtle, pretty fragrance on the skin."),
      ("Quick to absorb", "a lightweight lotion you can dress straight after applying."),
      ("Perfect for layering", "wear it under the Eau de Parfum to help the scent last longer."),
      ("Sweet little gift", "an affordable treat for fans of Christina Aguilera fragrances.")],
     [("What does Secret Potion smell like?", "Fruity and floral with a warm, sensual edge: juicy passion fruit and citrus first, then jasmine and lotus, finishing with creamy tonka bean and soft musk."),
      ("Can I wear it with the perfume?", "Yes – that is the ideal way to use it. Applying the lotion first gives the Eau de Parfum a moisturised base and helps the fragrance linger."),
      ("Is it greasy?", "No. It has a lightweight formula that absorbs quickly, so skin feels soft rather than sticky.")],
     "done",
     SP_SRC + "Lotion: Shop-Apotheke (EAN 0737052456164 match, 150ml Körperlotion, Coty; fruity floral, recalls the perfume) + Cosmetify (Secret Potion Body Lotion 150ml, 'lightweight formula absorbs quickly'). "
     "How-to kept generic (no brand how-to found). Women = supplier + all sources.")

# ---------------------------------------------------------------- 10 Christina Aguilera Secret Potion Shower Gel 150ml
item("Bath & Body", "0737052456133", "Christina Aguilera Secret Potion Shower Gel 150ml", CA, "Women", "16.49", 5,
     "Shower Gel", "150", "ml", "body-wash", GPC["body-wash"], {"product-form": ["Gel"]},
     [CA, "Women", "Bath & Body", "Shower Gel", "Body Wash", "Secret Potion", "Fruity Floral", "Fragranced"],
     ("Christina Aguilera Secret Potion Shower Gel 150ml – Women's Body Wash",
      "Shop Christina Aguilera Secret Potion Shower Gel 150ml for women. A fruity floral body wash with passion fruit and jasmine. Free UK delivery over £40."),
     "A bright, fruity floral shower – passion fruit and lemon lift the senses, with jasmine and soft musk lingering after.",
     "Christina Aguilera Secret Potion Shower Gel 150ml is a women's fragranced body wash that turns an everyday shower into a little ritual. "
     "Its rich lather gently cleanses the skin while releasing the Secret Potion scent: a zesty, refreshing burst of passion fruit, lemon and mandarin, "
     "followed by a floral heart of jasmine, lotus and orange blossom. "
     "As you step out, the warm base of tonka bean, musk and amber leaves skin delicately scented and ready for the matching lotion.",
     [SP_NOTES,
      how("Squeeze a little onto a wet sponge, puff or your hands.",
          "Work into a lather over the body.",
          "Rinse thoroughly, then follow with Secret Potion Body Lotion for longer-lasting fragrance.")],
     [("Brand", CA), ("Product Name", "Secret Potion Shower Gel"), ("Product Type", "Fragranced shower gel"),
      ("Volume", "150ml / 5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Oriental"),
      ("Best For", "Morning showers and pampering routines; layering with the lotion and perfume")],
     [("Wake-up freshness", "juicy passion fruit and citrus make it an energising start to the day."),
      ("Rich, gentle lather", "cleanses the skin while filling the bathroom with fragrance."),
      ("First step of a scent ritual", "pairs with the Secret Potion lotion and perfume for a fuller, longer-lasting trail."),
      ("Easy add-on gift", "a pretty, affordable extra alongside the perfume.")],
     [("What does the Secret Potion shower gel smell like?", "Fresh and fruity as you lather – passion fruit, lemon and mandarin – with a soft floral heart of jasmine and lotus and a warm hint of tonka and musk."),
      ("Does the scent stay on the skin?", "A shower gel leaves only a light trace of fragrance. For a longer-lasting scent, follow with Secret Potion Body Lotion and the Eau de Parfum."),
      ("Can I use it every day?", "Yes. It is a gentle everyday shower gel; rinse well and moisturise afterwards, especially if your skin tends to be dry.")],
     "done",
     SP_SRC + "Shower gel: Cosmetify (Secret Potion Shower Gel 150ml, 'refreshing and invigorating', 'rich lather gently cleanses'; citrus, floral, sweet) + supplier name. "
     "EAN 0737052456133 not found online. How-to kept generic. Women = supplier + sources.")

write_outputs()
