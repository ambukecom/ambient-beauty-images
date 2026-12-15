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
BH, BOJ, BB, BIO, CA = "Beverly Hills Polo Club", "Beauty of Joseon", "Bobbi Brown", "Biotherm", "Christina Aguilera"
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
SPORT2 = [("Top", "Saffron, Cardamom, Nutmeg, Pink Pepper"), ("Heart", "Myrrh, Geranium"),
          ("Base", "Oud, Patchouli, Leather, Incense")]
S2SRC = ("Notes by tier: Dr Max RO (Sport No.2 set listing: top saffron, cardamom, nutmeg, pink pepper / heart myrrh, geranium / base oud, patchouli, leather, incense) "
         "+ Cosmetify (Sport 2 EDT: same notes in the same order, 'woody, oriental, leather and spicy'). Carrefour UAE lists a different pyramid "
         "(bergamot, lemon / lavender, geranium / amber, musk, sandalwood, 'Woody Aromatic') – not used. ")

# ---------------------------------------------------------------- 1 BHPC Sport 2 EDT 100ml (men)
FS("6291107168234", BH, "Beverly Hills Polo Club Sport 2 Eau de Toilette 100ml", "Men", "100", "23.49", 5,
   SPORT2, "Woody · Oriental · Spicy", "Evenings, autumn and winter; cooler days all year",
   "A warm, spicy-woody scent for men – saffron and cardamom up front, with smoky oud and leather underneath.",
   "Beverly Hills Polo Club Sport 2 Eau de Toilette 100ml is a men's fragrance from the Beverly Hills Polo Club Sport line, and it is the darker, spicier side of the range. "
   "It opens with a smooth burst of saffron, cardamom, nutmeg and pink pepper that feels warm rather than sharp. "
   "Resinous myrrh and green geranium follow in the heart, giving the spice a richer, slightly smoky depth. "
   "The dry-down is where it earns its oriental character: oud, patchouli, leather and incense settle into a deep, woody trail that sits close and lingers.",
   [("Spice with substance", "warm saffron and cardamom give it a confident, grown-up feel – more evening than gym bag."),
    ("Oud at an easy price", "a woody oud-and-leather base usually found in far pricier bottles."),
    ("Made for cooler months", "rich enough to stand out on cold evenings, dinners and nights out."),
    ("Easy gift", "a smart 100ml bottle that suits a dad, partner or brother who prefers warm, spicy scents.")],
   [("What does Beverly Hills Polo Club Sport 2 smell like?", "Like warm spice wrapped in wood and smoke – saffron, cardamom and pepper first, then a resinous heart, finishing with oud, leather and incense."),
    ("How is Sport 2 different from Sport 1?", "Sport 1 is fresh and herbal with rosemary and vetiver, while Sport 2 is warmer and spicier, with an oriental base of oud, leather and incense – the better pick for evenings and winter."),
    ("Is it suitable for daytime wear?", "It can be, with a light hand: as an Eau de Toilette it is lighter than a parfum, but the spicy, smoky character shines most in the evening and in cooler weather.")],
   "", "Beverly Hills Polo Club Sport 2 Eau de Toilette 100ml – Men's Woody",
   "Shop Beverly Hills Polo Club Sport 2 100ml Eau de Toilette for men. A warm woody oriental scent with saffron, cardamom, oud, leather and incense.",
   ["Woody", "Oriental", "Spicy", "Leather"], ["Woody", "Spicy", "Oriental"], "Sport 2", status="needs-review", **EDT)
P[-1]["note"] = (S2SRC + "Men = supplier + Cosmetify + Carrefour. NEEDS REVIEW: EAN 6291107168234 appears on Dr Max RO on a 3-piece Sport No.2 set "
                 "(EDT 50ml + 175ml deo spray + 50ml roll-on), not on a 100ml EDT page; Carrefour's different pyramid – please check the box (same issue as Sport 1 on 14/12)." + AW)

# ---------------------------------------------------------------- 2 BHPC Sport 2 gift set
FS("6291107166568", BH, "Beverly Hills Polo Club Sport 2 Eau de Toilette 100ml Gift Set with 175ml Deodorant", "Men", "100", "25.99", 5,
   SPORT2, "Woody · Oriental · Spicy", "Christmas, birthdays and Father's Day; autumn and winter wear",
   "A boxed men's set pairing the spicy, oud-laced Sport 2 Eau de Toilette with a matching deodorant spray.",
   "The Beverly Hills Polo Club Sport 2 Gift Set brings together a 100ml Eau de Toilette for men and a 175ml Sport 2 deodorant spray in one gift box. "
   "The fragrance starts warm and spicy, with saffron, cardamom, nutmeg and pink pepper, before myrrh and geranium add a resinous, slightly smoky heart. "
   "It settles on a deep base of oud, patchouli, leather and incense. "
   "Spraying the deodorant first and the Eau de Toilette over it carries that same warm, woody character from morning to night.",
   [("Matching layers", "deodorant and fragrance share one scent, so the oud-and-spice trail feels fuller and lasts through the day."),
    ("Wrapped and ready", "arrives boxed, which makes it a no-fuss present for Christmas, birthdays or Father's Day."),
    ("Full-size bottle", "a complete 100ml Eau de Toilette, not a travel mini, plus a generous 175ml spray."),
    ("Warm, grown-up scent", "spicy and smoky rather than sporty-fresh – ideal for someone who likes richer fragrances.")],
   [("What is in the Beverly Hills Polo Club Sport 2 Gift Set?", "A 100ml Sport 2 Eau de Toilette spray and a 175ml Sport 2 deodorant spray, presented in a gift box."),
    ("Who would like this set?", "Men who enjoy warm, spicy and woody scents – it is a good-value gift for a dad, partner, brother or older teen who has outgrown fresh sporty fragrances."),
    ("How should I use the deodorant and fragrance together?", "Apply the deodorant after showering, let it dry, then spray the Eau de Toilette on the neck and chest so the two layers of the same scent work together.")],
   "", "Beverly Hills Polo Club Sport 2 EDT 100ml Gift Set – Men's Gift",
   "Shop the Beverly Hills Polo Club Sport 2 Gift Set for men: 100ml Eau de Toilette and 175ml deodorant spray. A warm, spicy oud scent ready to gift.",
   ["Woody", "Oriental", "Spicy", "Leather"], ["Woody", "Spicy", "Oriental"], "Sport 2 Gift Set", **EDT,
   volume="100ml EDT + 175ml deodorant spray",
   extra_blocks=[("What's Inside", ul(["Beverly Hills Polo Club Sport 2 Eau de Toilette 100ml", "Beverly Hills Polo Club Sport 2 Deodorant Spray 175ml"]))])
P[-1]["form"] = "Eau de Toilette Gift Set"
P[-1]["note"] = ("Contents 100ml EDT + 175ml deodorant spray: Cosmetify ('Sport 2 Gift Set 100ml Eau De Toilette + 175ml Deodorant Spray') + supplier name. "
                 + S2SRC + "Men = supplier + Cosmetify. Set EAN 6291107166568 not found online; Dr Max RO sells a different 3-piece Sport No.2 set (EDT 50ml) – not this one." + AW)

# ---------------------------------------------------------------- 3 BHPC Sport 8 EDT 100ml (men) – notes unconfirmed
FS("8718719850060", BH, "Beverly Hills Polo Club Sport 8 Eau de Toilette 100ml", "Men", "100", "23.49", 5,
   [], "Woody · Spicy", "Everyday wear, work and weekends",
   "A woody-spicy men's Eau de Toilette from the Beverly Hills Polo Club Sport line, in its sporty blue bottle.",
   "Beverly Hills Polo Club Sport 8 Eau de Toilette 100ml is a men's fragrance from the numbered Sport collection, presented in a sporty blue bottle. "
   "It sits in the woody-spicy family: warm spice gives it character, while a woody backbone keeps it grounded and easy to wear. "
   "As an Eau de Toilette it is a lighter concentration, made for spraying generously as part of an everyday routine rather than saving for special occasions.",
   [("Everyday woody-spicy", "a familiar, easy-going scent style that works for the office, the weekend and nights out."),
    ("Sporty look", "the blue Sport 8 bottle looks smart on a shelf or in a gym bag."),
    ("Big bottle, small price", "a full 100ml Eau de Toilette at an affordable price."),
    ("Simple present", "a dependable stocking filler or birthday gift for men and older teens.")],
   [("What kind of scent is Beverly Hills Polo Club Sport 8?", "A woody-spicy men's fragrance – warm spice over a woody base, rather than a sweet or purely fresh scent."),
    ("Is Sport 8 a strong fragrance?", "It is an Eau de Toilette, so it is lighter than an Eau de Parfum and suits everyday wear; reapply later in the day if you want it stronger."),
    ("Which Beverly Hills Polo Club Sport number should I choose?", "Each number is a different scent: Sport 8 is the woody-spicy option, while others in the range lean fresher or more oriental, so pick by the style you enjoy most.")],
   "", "Beverly Hills Polo Club Sport 8 Eau de Toilette 100ml – Men's Woody",
   "Shop Beverly Hills Polo Club Sport 8 100ml Eau de Toilette for men. A woody-spicy everyday scent in a sporty blue bottle, at an affordable price.",
   ["Woody", "Spicy"], ["Woody", "Spicy"], "Sport 8", status="needs-review", **EDT)
P[-1]["note"] = ("NEEDS REVIEW: notes not confirmed – McCabe's (top grapefruit, mandarin, marigold / heart vanilla, geranium, cinnamon, clove / base amber, musk, cedar, sandalwood) "
                 "and Supamart ('Precious Woods / Spices / Smoke', 'Woody • Spicy', 'sporty blue bottle') disagree, so no pyramid shown. "
                 "Woody-spicy: Supamart family + consistent with McCabe's notes. EAN 8718719850060 not found online. Men = supplier + both retailers." + AW)

# ---------------------------------------------------------------- 4 BHPC Sport 8 Pour Femme EDP 100ml – notes from one source only
FS("6291107162737", BH, "Beverly Hills Polo Club Sport 8 Pour Femme Eau de Parfum 100ml", "Women", "100", "23.49", 5,
   [], "Floral · Fruity", "Daytime and casual wear; spring and summer",
   "A light, feminine floral-fruity Eau de Parfum from the Beverly Hills Polo Club Sport line.",
   "Beverly Hills Polo Club Sport 8 Pour Femme Eau de Parfum 100ml is a women's fragrance and the feminine partner to Sport 8 for men. "
   "It is a refreshing floral-fruity scent: bright and easy at first, then softly floral as it settles on the skin. "
   "As an Eau de Parfum it has more depth and staying power than an Eau de Toilette, while still feeling fresh enough for everyday wear.",
   [("Fresh and pretty", "a floral-fruity style that feels light and uplifting rather than heavy."),
    ("Eau de Parfum strength", "a richer concentration that lasts better than a body mist or Eau de Toilette."),
    ("Everyday friendly", "suits work, weekends and warm days."),
    ("Thoughtful little gift", "a full 100ml bottle at a price that makes it an easy present for a friend, sister or teenager.")],
   [("What does Sport 8 Pour Femme smell like?", "Fresh, fruity and floral – a clean, cheerful scent rather than a sweet gourmand or heavy oriental."),
    ("Is it the same as Sport 8 for men?", "No. They are designed as a pair, but Sport 8 for men is woody-spicy, while Pour Femme is a separate floral-fruity Eau de Parfum for women."),
    ("When is the best time to wear it?", "It is at its best in daytime and in spring and summer, when a fresh floral-fruity scent feels most natural.")],
   "", "Beverly Hills Polo Club Sport 8 Pour Femme EDP 100ml – Women's Floral",
   "Shop Beverly Hills Polo Club Sport 8 Pour Femme 100ml Eau de Parfum for women. A fresh, floral fruity everyday scent at an affordable price.",
   ["Floral", "Fruity"], ["Floral", "Fruity"], "Sport 8 Pour Femme", status="needs-review", **EDP)
P[-1]["note"] = ("NEEDS REVIEW: only one source found – McCabe's Pharmacy ('Sport 8 Pour Femme EDP 100ml': 'refreshing Floral Fruity', top citruses, passionfruit / heart water jasmine, water lily, violet leaves / base cedar, vanilla, musk; launched 2018). "
                 "No second source for the notes, so no pyramid shown; description kept general. EAN 6291107162737 not found online. Women = supplier + McCabe's." + AW)

# ---------------------------------------------------------------- 5 BoJ Revive Firming Moisturiser 60ml
item("Skincare", "8809968133179", "Beauty of Joseon Revive Firming Moisturiser 60ml", BOJ, "Women", "25.49", 2,
     "Face Cream", "60", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Cream"]},
     [BOJ, "Women", "Skincare", "Face Cream", "Moisturiser", "Revive", "Retinol", "Ginseng", "Firming", "Korean Skincare"],
     ("Beauty of Joseon Revive Firming Moisturiser 60ml – Retinol Cream",
      "Shop Beauty of Joseon Revive Firming Moisturiser 60ml, a gentle retinol and ginseng cream for firmer, smoother-looking skin. Free UK delivery over £40."),
     "A gentle retinol moisturiser – encapsulated retinol and ginseng ceramide for firmer, smoother-looking skin.",
     "Beauty of Joseon Revive Firming Moisturiser 60ml is a Korean face cream designed as an easy first step into retinol. "
     "Its retinol is fermented and encapsulated so it releases gently, helping to improve the look of fine lines, pores and dullness with a low risk of irritation. "
     "Ginseng ceramide supports the skin barrier while hyaluronic acid adds moisture, and the lightweight cream absorbs easily for morning and evening use. "
     "Over time skin looks firmer, smoother and more even.",
     [keys(("Fermented retinol", "an encapsulated form of retinol that works gradually to refine lines, texture and firmness."),
           ("Ginseng ceramide and Panax ginseng root extract", "help strengthen the skin barrier and keep skin resilient."),
           ("Sodium hyaluronate and adenosine", "hydrate and help smooth the look of fine lines.")),
      how("After cleansing, toner and serum, scoop a fingertip-sized amount with clean hands.",
          "Apply over the face and neck and pat gently to help it absorb; add a little more for extra hydration.",
          "Use morning and evening, and always follow with sunscreen during the day.",
          "New to retinol? Start every other evening and build up; patch test first if your skin is sensitive.")],
     [("Brand", BOJ), ("Product Name", "Revive Firming Moisturiser"), ("Product Type", "Retinol face cream"),
      ("Volume", "60ml / 2 fl oz"), ("Gender", "Women"), ("Skin Type", "All skin types, including sensitive; ideal for retinol beginners"),
      ("Best For", "Firmness, fine lines, pores and dullness; morning and evening")],
     [("Retinol made gentle", "an encapsulated, fermented retinol designed for beginners and sensitive skin."),
      ("Barrier-friendly", "ginseng ceramide helps keep skin comfortable while retinol does its work."),
      ("Light and quick to absorb", "a lightweight cream that layers well under sunscreen and makeup."),
      ("Hypoallergenic and non-comedogenic", "formulated not to clog pores.")],
     [("Is this a good first retinol?", "Yes. It is made for retinol beginners: the retinol is fermented and encapsulated to release gradually. Start slowly, a few evenings a week, and build up as your skin gets used to it."),
      ("Can I use it in the morning?", "Yes, it is designed for morning and evening routines, but retinol makes skin more sun-sensitive, so always wear sunscreen over it during the day."),
      ("Is it suitable for sensitive skin?", "It is described as suitable for all skin types, including sensitive. As with any retinol, do a 24-hour patch test first and reduce use if you notice irritation.")],
     "done",
     "M&S (60ml, fermented retinol, liposome-encapsulated, ginseng ceramide, lightweight, all skin types incl. sensitive, beginners, non-comedogenic, hypoallergenic) "
     "+ Superdrug (EAN 8809968133179, 60ml, INCI retinol, ceramide NP, sodium hyaluronate, adenosine, Panax ginseng root extract; firming/anti-ageing/hydration; how to use word for word, AM+PM under sunscreen, patch test, retinol beginners) "
     "+ Lookfantastic (60ml, gentle retinol cream, daily use). '1% / 100ppm' and '1.95% elasticity' are M&S only – not used. Women = supplier (brand markets to all).")

# ---------------------------------------------------------------- 6 Biotherm Aquasource+ Vitamin Glow Gel 50ml
item("Skincare", "3614274506433", "Biotherm Aquasource+ Vitamin Glow Gel 50ml", BIO, "Unisex", "36.99", 2,
     "Face Gel", "50", "ml", "face-moisturizer", GPC["skin-care"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [BIO, "Unisex", "Skincare", "Face Gel", "Moisturiser", "Aquasource", "Niacinamide", "Radiance", "Hydration"],
     ("Biotherm Aquasource+ Vitamin Glow Gel 50ml – Radiance Moisturiser",
      "Shop Biotherm Aquasource+ Vitamin Glow Gel 50ml. A light vitamin B3 and astaxanthin gel for 48h hydration and brighter skin. Free UK delivery over £40."),
     "A water-light glow gel – vitamin B3 and astaxanthin hydrate and brighten for fresher-looking skin.",
     "Biotherm Aquasource+ Vitamin Glow Gel 50ml is a moisturising and radiance gel for everyone who wants hydration without heaviness. "
     "Its lightweight, silicone-free texture breaks into water as you apply it and absorbs quickly, leaving no residue. "
     "The formula combines 2500mg of vitamin B3 (niacinamide) with astaxanthin from Haematococcus pluvialis and Biotherm's Life Plankton, to keep skin hydrated for up to 48 hours, "
     "even out tone and help reduce the look of imperfections, with brighter-looking skin in around two weeks.",
     [keys(("Vitamin B3 (niacinamide), 2500mg", "helps even skin tone, refine imperfections and support the skin barrier."),
           ("Astaxanthin (Haematococcus pluvialis extract)", "a powerful antioxidant that also gives the gel its natural tint."),
           ("Life Plankton", "Biotherm's signature ingredient, included to support and revitalise the skin.")),
      how("Cleanse and tone, then take a small amount onto your fingertips.",
          "Press and spread evenly over the cheeks, forehead and chin.",
          "Smooth outwards towards the hairline and down the neck with upward strokes.",
          "Use morning and evening, avoiding the eye area.")],
     [("Brand", BIO), ("Product Name", "Aquasource+ Vitamin Glow Gel (Moisturising and Radiance Gel 48H)"), ("Product Type", "Hydrating face gel"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, including sensitive; especially normal to combination"),
      ("Best For", "Dull, thirsty skin; morning and evening, alone or under makeup")],
     [("Hydration that feels like nothing", "a silicone-free gel that turns to water on the skin and sinks in instantly."),
      ("Glow in two weeks", "vitamin B3 and astaxanthin work on dullness and uneven tone for a brighter look."),
      ("Clearer-looking skin", "helps reduce the appearance of imperfections over time."),
      ("Great under makeup", "no sticky film, so it layers easily under SPF and foundation.")],
     [("Is it suitable for oily or combination skin?", "Yes. It is a light, quick-absorbing gel suited to all skin types, and especially comfortable for normal to combination skin that dislikes heavy creams."),
      ("How long does it hydrate for?", "Biotherm states up to 48 hours of hydration from its instrumental testing. Apply morning and evening for the best results."),
      ("Why is the gel slightly coloured?", "The astaxanthin in the formula naturally tints the gel. Because it is a natural pigment, the colour may change slightly over time or with light and heat – this does not affect the product.")],
     "done",
     "EAN 3614274506433: Cocooncenter UK ('Aquasource + Moisturizing and Radiance Gel 48H 50 ml', EAN in details, 2500mg vitamin B3 + astaxanthin, sensitive skin, AM/PM avoid eye contour, silicone-free) "
     "+ Biotherm INT 'Aquasource+ Vitamin Glow Gel' 50ml (EAN in share link + packshot; 2500mg B3, astaxanthin from Haematococcus, Biotech Plankton, 48H hydration instrumental, brighter in 2 weeks, all skin types incl. sensitive, how-to, natural tint/discolouration note). "
     "Normal-combination: Galeries Lafayette + Notino. Life Plankton: Notino. Title uses the brand's current name. Unisex = supplier.")

# ---------------------------------------------------------------- 7/8 Bobbi Brown Crushed Liquid Lip
CLL_SRC = ("Formula: Galaxus (Cool Beets GTIN 716170214948; 'envelops the lips in moisture', superfruit oils acai, cranberry, blueberry; 14 blendable shades) "
           "+ Temptalia (superfruit cranberry/blueberry/raspberry, emollient, full coverage, glossy balm feel; INCI cranberry, raspberry, bilberry seed oils, acai fruit oil). ")
def CLL(bc, shade, colour, price, hook, opening, love, faqs, seo_d, tag2, note):
    item("Makeup", bc, f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", BB, "Unisex", price, 2,
         "Liquid Lipstick", "5", "ml", "liquid-lipstick", GPC["lipstick"], {},
         [BB, "Unisex", "Makeup", "Lipstick", "Liquid Lipstick", "Crushed Liquid Lip", shade, tag2],
         (f"Bobbi Brown Crushed Liquid Lip 5ml – {shade}", seo_d), hook, opening,
         [keys(("Superfruit oils", "cranberry, blueberry and raspberry seed oils with acai fruit oil to cushion and moisturise the lips."),
               ("Emollient, full-coverage colour", "a balm-like base that gives rich, glossy colour without a dry feel.")),
          how("Apply straight from the applicator, starting at the centre of the lips and working outwards.",
              "For a softer stain, blot with a tissue or press a little on with a fingertip.",
              "For more definition, apply over a lip liner and add a second layer.")],
         [("Brand", BB), ("Product Name", "Crushed Liquid Lip"), ("Shade", f"{shade} – {colour}"),
          ("Volume", "5ml"), ("Gender", "Unisex"), ("Finish / Coverage", "Glossy, balm-like / buildable to full"),
          ("Best For", "Everyday colour with comfort; layering from stain to full colour")],
         love, faqs, "needs-review", note)

CLL("0716170214900", "Bitter Sweet", "medium-dark rosy plum", "24.99",
    "A juicy, balm-soft liquid lip in Bitter Sweet – a medium-dark rosy plum with a glossy, comfortable finish.",
    "Bobbi Brown Crushed Liquid Lip 5ml in Bitter Sweet is a moisturising liquid lipstick for anyone who wants bold colour with the feel of a balm. "
    "Bitter Sweet is a medium-dark, rosy plum with subtle cool undertones – deep enough for evenings, soft enough to blot down for daytime. "
    "The formula is described as a smoothie of superfruit oils, including cranberry, blueberry and acai, that wraps the lips in moisture while delivering rich, glossy colour.",
    [("Plum without the drama", "a rosy, wearable plum that flatters many skin tones and can be sheered out or built up."),
     ("Feels like a balm", "superfruit oils keep lips cushioned and comfortable rather than tight."),
     ("Glossy, juicy finish", "a fresh shine that makes lips look fuller and softer."),
     ("Gift-friendly", "a Bobbi Brown classic that slips easily into a stocking or make-up bag.")],
    [("What colour is Bitter Sweet?", "A medium-dark rosy plum with subtle cool undertones – a berry-plum shade that reads polished by day and richer at night."),
     ("Is it a matte or glossy liquid lipstick?", "Glossy. It has a soft, balm-like feel and a juicy shine rather than a flat matte finish."),
     ("Can I wear it as a lip stain?", "Yes. Dab it on and blot with a tissue or press it in with a fingertip for a softer, stained effect, or layer it for full colour.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in Bitter Sweet, a rosy plum. A moisturising, glossy liquid lipstick with superfruit oils and balm-like comfort.",
    "Plum",
    "NEEDS REVIEW: size – supplier says 5ml, Temptalia lists 0.2 oz and Walmart '0.2oz/6ml' for Crushed Liquid Lip; title kept at the supplier's 5ml, please check the box. "
    + CLL_SRC + "Shade colour 'medium-dark rosy plum with subtle cool undertones' from Temptalia only (Galaxus lists the shade, no colour words). EAN 0716170214900 not shown online. "
      "No brand how-to found – application tips kept generic. Taxonomy Liquid Lipsticks (no target-gender attribute).")

CLL("0716170214948", "Cool Beets", "deep burgundy", "24.99",
    "A deep, glossy burgundy liquid lip in Cool Beets – rich wine colour with a soft, balm-like feel.",
    "Bobbi Brown Crushed Liquid Lip 5ml in Cool Beets is a moisturising liquid lipstick that gives deep colour without the dryness of a long-wear matte. "
    "Cool Beets is a deep, reddened burgundy with subtle cool undertones, made for anyone who loves a vampy, wine-stained lip. "
    "Its emollient formula is blended with superfruit oils such as cranberry, blueberry and acai, so it wraps the lips in moisture while laying down rich, glossy colour you can blot down to a stain.",
    [("Statement burgundy", "a deep wine shade that instantly finishes an evening look."),
     ("Comfortable all evening", "the superfruit-oil formula feels cushioning rather than drying."),
     ("Stain or full colour", "blot it for a just-bitten wash, or layer for full intensity."),
     ("Party-season ready", "a festive dark red that suits autumn and winter.")],
    [("What colour is Cool Beets?", "A deep, reddened burgundy with subtle cool undertones – a dark wine-red rather than a bright red."),
     ("How do I stop a dark liquid lipstick looking uneven?", "Line and fill the lips with a lip liner first, apply a thin layer from the centre outwards, then add a second layer once it has settled."),
     ("Will it dry out my lips?", "It is designed not to: the formula is emollient and full of superfruit oils, with a balm-like feel and glossy finish rather than a dry matte.")],
    "Shop Bobbi Brown Crushed Liquid Lip 5ml in Cool Beets, a deep burgundy. A moisturising, glossy liquid lipstick with superfruit oils for rich colour.",
    "Burgundy",
    "NEEDS REVIEW: size – supplier says 5ml, Temptalia lists 0.2 oz and Walmart '0.2oz/6ml' for Crushed Liquid Lip; title kept at the supplier's 5ml, please check the box. "
    + CLL_SRC + "EAN matches Galaxus GTIN. Shade colour 'deep, reddened burgundy with subtle cool undertones' from Temptalia (review + product page). "
      "No brand how-to found – application tips kept generic. Taxonomy Liquid Lipsticks (no target-gender attribute).")

# ---------------------------------------------------------------- 9 Biotherm Lait Corporel Active Recovery 400ml (supplier: Intense Repair Body Milk)
item("Bath & Body", "3614274170429", "Biotherm Lait Corporel Active Recovery Body Milk 400ml", BIO, "Unisex", "31.49", 3,
     "Body Milk", "400", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     [BIO, "Unisex", "Bath & Body", "Body Lotion", "Body Milk", "Lait Corporel", "Sensitive Skin", "Barrier Repair"],
     ("Biotherm Lait Corporel Active Recovery Body Milk 400ml",
      "Shop Biotherm Lait Corporel Active Recovery Body Milk 400ml, a soothing niacinamide and panthenol lotion for irritated skin. Free UK delivery over £40."),
     "A soothing repair body milk – niacinamide, panthenol and vitamin E to comfort dry, tight and irritated skin.",
     "Biotherm Lait Corporel Active Recovery Body Milk 400ml is a body lotion for everyone, made to help repair the skin barrier and calm skin that feels dry, irritated or itchy. "
     "It is built around vitamin B3 (niacinamide), pro-vitamin B5 (panthenol) and vitamin E, with shea butter and glycerin for lasting moisture and Biotherm's plankton-derived ferment. "
     "The texture changes from a balm to a light milk as you smooth it in, and it carries a subtle almond fragrance with Biotherm's signature citrus freshness.",
     [keys(("Niacinamide (vitamin B3)", "helps support and restore the skin's protective barrier."),
           ("Panthenol (pro-vitamin B5) and vitamin E", "soothe, soften and help skin feel comfortable."),
           ("Shea butter and glycerin", "nourish and keep skin moisturised."),
           ("Vitreoscilla ferment", "Biotherm's biotech plankton ingredient.")),
      how("Pump the bottle 10–15 times before first use.",
          "Warm a small amount between your palms.",
          "Smooth over clean skin morning and evening, focusing on dry or tight areas.")],
     [("Brand", BIO), ("Product Name", "Lait Corporel Active Recovery"), ("Product Type", "Body milk / lotion"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Dry, sensitive, irritated or itchy skin"),
      ("Scent", "Subtle almond with a fresh citrus touch"), ("Best For", "Daily body care, especially in cold, drying weather")],
     [("Comfort for stressed skin", "made for skin that feels tight, itchy or irritated."),
      ("Balm-to-milk texture", "rich as you apply, then light and quick to absorb."),
      ("Family-size bottle", "a 400ml pump that lasts, for everyone in the house."),
      ("Soft, clean scent", "a gentle almond and citrus fragrance that doesn't clash with perfume.")],
     [("Is it suitable for sensitive skin?", "Yes – it is designed for sensitive, irritated and itchy skin. As with any new product, try it on a small area first if your skin reacts easily."),
      ("How is it different from the original Lait Corporel?", "The original is a classic daily moisturising milk; Active Recovery is the barrier-repair version, with niacinamide, panthenol and vitamin E to soothe and restore skin that feels damaged or irritated."),
      ("Does it have a fragrance?", "Yes, a light one: a subtle almond scent with Biotherm's familiar citrus freshness.")],
     "needs-review",
     "NEEDS REVIEW: supplier name 'Biotherm Intense Repair Body Milk 400ml' – EAN 3614274170429 belongs to 'Lait Corporel Active Recovery' 400ml on Galaxus (GTIN, 'Corporel Active body milk 400ml', sensitive skin) "
     "and Biotherm CA (EAN in share link; barrier-repair body milk for irritated, damaged, itchy skin; INCI niacinamide, panthenol, tocopherol, glycerin, shea butter, vitreoscilla ferment; balm-to-milk texture; almond + citrus scent; how-to). "
     "Titled by the EAN's real name – please check the box. Cosmetify sells an 'Intense Repair Body Milk 400ml' with no EAN. Biotherm CA clinical %s not used (single source). Unisex = supplier.")

# ---------------------------------------------------------------- 10 Christina Aguilera Moonlight Bloom Fragrance Mist 236ml
item("Bath & Body", "0719346260404", "Christina Aguilera Moonlight Bloom Fragrance Mist 236ml", CA, "Women", "17.99", 5,
     "Body Mist", "236", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fruity", "Musky"], "fragrance": ["Floral", "Fruity", "Rose", "Jasmine", "Sandalwood"]},
     [CA, "Women", "Bath & Body", "Body Mist", "Moonlight Bloom", "Fruity Floral"],
     ("Christina Aguilera Moonlight Bloom Fragrance Mist 236ml – Women's",
      "Shop Christina Aguilera Moonlight Bloom Fragrance Mist 236ml for women. A fruity floral body mist with blackcurrant, plum, night jasmine and rose."),
     "A soft, night-blooming fruity floral – dark blackcurrant and plum over night jasmine and rose, on a musky sandalwood base.",
     "Christina Aguilera Moonlight Bloom Fragrance Mist 236ml is a women's body mist that carries the Moonlight Bloom scent, launched in 2021, in a light, all-over spray. "
     "It opens with juicy blackcurrant and ripe plum, lifted by the bright petals of dahlia. "
     "As it settles, night jasmine, rose and narcissus bloom into a romantic floral heart that lives up to the 'Moonlight Bloom' name. "
     "It dries down softly on ambrette (musk mallow), musk and sandalwood, leaving a delicate, skin-close trail.",
     [notes(("Top", "Blackcurrant, Plum, Dahlia"), ("Heart", "Night Jasmine, Rose, Narcissus"), ("Base", "Ambrette, Musk, Sandalwood"))],
     [("Brand", CA), ("Product Name", "Moonlight Bloom Fragrance Mist"), ("Product Type", "Body mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Fruity · Musky"),
      ("Best For", "All-over freshening, evenings and layering; all year")],
     [("Spritz all over", "a generous 236ml mist for body, hair and clothes whenever you want a lift."),
      ("Romantic evening florals", "night jasmine and rose give it a dreamy, after-dark feel."),
      ("Layer with the perfume", "wear it with Moonlight Bloom Eau de Parfum for a longer-lasting trail."),
      ("Easy gift", "a pretty, affordable treat for fans of Christina Aguilera fragrances.")],
     [("What does Moonlight Bloom smell like?", "Like a garden at night – dark, juicy fruit (blackcurrant and plum) melting into jasmine and rose, then a soft musky sandalwood finish."),
      ("How is a fragrance mist different from the perfume?", "A mist is lighter, so you can spray it generously over the body and reapply through the day; it fades sooner than the Eau de Parfum but is perfect for refreshing or layering."),
      ("Is it suitable for all skin types?", "It is described as suitable for all skin types. Spray onto skin or clothes from a short distance and avoid broken or irritated skin.")],
     "done",
     "Notes by tier: Ferwer (Moonlight Bloom Body Mist 236ml: top blackcurrant, plum, dahlia / heart night jasmine, rose, narcissus / base ambrette, musk, sandalwood; launched 2021; all skin types) "
     "+ Parfumdreams (Moonlight Bloom EDP: same notes) agree. Perfume.com lists different EDP notes – not used. 236ml/8oz: Ferwer, FragranceNet, Notino. Women = supplier. EAN not shown online.")

write_outputs()
