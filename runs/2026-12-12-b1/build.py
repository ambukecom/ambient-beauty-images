import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(*x): return ("What's Inside", ul(list(x)))
def feats(*x): return ("Key Features", ul(list(x)))
def MIST(of, fr): return ("body-mist", GPC["fragrance"], {"product-form": ["Spray"], "dispenser-type": ["Spray"],
                                                          "olfactory-family": of, "fragrance": fr})
DEO = ("deodorant", GPC["personal-care"], {})
AP = ("antiperspirant", GPC["personal-care"], {})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
GIFT = ("bath-gift-set", GPC["body-wash"], {"age-group": ["Adults"]})
TOL = "Taylor of London"; TB = "Ted Baker"; UM = "Umbro"
AEROSOL = "Aerosol: shake well, keep away from heat and flames, and do not spray near the eyes or on broken skin."
ROLL_HOW = how("Shake the bottle and roll a thin layer onto clean, dry underarms.",
               "Allow it to dry before dressing.",
               "Do not apply to broken or irritated skin; stop using if irritation occurs.")
RO_NOTE = ("Umbro roll-ons are a 50ml alcohol-free anti-perspirant range (Cosmetify range page + Bargain Chemist Defiant page). "
           "No Umbro/licensee page found; scent, hours of protection, ingredients and warnings NOT confirmed – read from the pack. ")

# 1 Taylor of London White Satin Body Spray 75ml
item("0025929180480", "Taylor of London White Satin Body Spray 75ml", TOL, "Women", "13.99", 5,
     "Body Spray", "75", "ml", *MIST(["Floral"], ["Floral", "Rose"]),
     [TOL, "Women", "Bath & Body", "Body Spray", "White Satin", "Floral"],
     ("Taylor of London White Satin Body Spray 75ml – Women's Soft Floral",
      "Shop Taylor of London White Satin Body Spray 75ml for women. A soft, powdery floral body spray with fresh grapefruit, rose and delicate cherry blossom."),
     "Soft and gently powdery – a fresh grapefruit lift over a tender heart of rose and cherry blossom.",
     "Taylor of London White Satin Body Spray 75ml is a women's body spray with a soft floral character, as smooth and understated as its name. "
     "It opens with a bright, clean touch of grapefruit that keeps the start light and fresh. "
     "The heart is where White Satin shows its personality: rose and cherry blossom blend into a gentle, feminine bouquet. "
     "As it settles, the scent becomes softer and more powdery, staying close to the skin as a delicate, comforting veil rather than a bold trail.",
     [notes(("Top", "Grapefruit"), ("Heart", "Rose, Cherry Blossom")),
      how("Hold about 15cm from the skin and mist onto pulse points or all over the body.",
          "Reapply through the day whenever you want a refresh.",
          AEROSOL.replace("shake well, ", ""))],
     [("Brand", TOL), ("Product Name", "White Satin Body Spray"), ("Product Type", "Perfumed body spray"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Powdery"),
      ("Best For", "Everyday wear and quick top-ups; spring and all year round")],
     [("Softly feminine", "a gentle rose and blossom bouquet that feels pretty without being overpowering."),
      ("Handbag-friendly", "the slim 75ml can is easy to carry for a refresh after the gym or before an evening out."),
      ("A classic British name", "from Taylor of London, a long-established fragrance house known for affordable everyday scents."),
      ("Matches the perfume", "White Satin is also made as a Parfum de Toilette, so you can layer the two.")],
     [("What does White Satin smell like?", "Clean and soft – a quick zing of grapefruit, then a tender floral heart of rose and cherry blossom that turns gently powdery on the skin."),
      ("Is it suitable for daytime?", "Yes. It is light and soft rather than heavy, which makes it easy to wear to work, school runs or daytime plans."),
      ("Is this a deodorant?", "It is sold as a perfumed body spray to scent the skin; it is not described as an antiperspirant.")],
     "needs-review",
     "Name/75ml/Women: Superdrug (Women's Body Sprays) + Rackhams (For Her); also Glow Empire, Fragrance London. Top grapefruit + heart rose, cherry blossom agreed by Superdrug + Rackhams. NEEDS REVIEW: base notes conflict (Superdrug powdery musk vs Rackhams amber/patchouli/vanilla/cedarwood) – base tier left out; Parfumo lists oud/suede (ignored). EAN not matched online. How-to-use only Superdrug. Floral family from descriptions (soft floral).")

# 2 Ted Baker Enigmatic Gift Set
item("5060412679763", "Ted Baker Enigmatic Gift Set – Body Spray Deodorant 200ml & Cardholder", TB, "Men", "23.99", 3,
     "Gift Set", "200", "ml", *GIFT,
     [TB, "Men", "Bath & Body", "Gift Set", "Deodorant", "Fusion Enigmatic", "Cardholder"],
     ("Ted Baker Enigmatic Gift Set – Deodorant 200ml & Cardholder for Men",
      "Shop the Ted Baker Enigmatic Gift Set for men: Fusion Enigmatic Body Spray Deodorant 200ml plus a cardholder. Citrus, spice and woods, ready to gift."),
     "A ready-made men's gift – citrus, plum and cardamom over patchouli and dry amber, paired with a smart Ted Baker cardholder.",
     "The Ted Baker Enigmatic Gift Set for men pairs a 200ml Fusion Enigmatic Body Spray Deodorant with a Ted Baker cardholder. "
     "The fragrance opens bright and juicy, with lemon, grapefruit and a dark-fruit twist of blackberry. "
     "Warm cardamom and plum give the heart its intriguing, slightly spicy depth – the 'enigmatic' side of the scent – while sandalwood smooths it out. "
     "It dries down to a grounded base of patchouli, tree moss and dry amber, so the fresh start finishes on a warmer, woody note.",
     [inside("Ted Baker Fusion Enigmatic Body Spray Deodorant 200ml", "Ted Baker cardholder with foil logo detailing"),
      notes(("Top", "Lemon, Blackberry, Grapefruit"), ("Heart", "Cardamom, Plum, Sandalwood"),
            ("Base", "Patchouli, Tree Moss, Dry Amber")),
      how("Shake well and hold about 15cm from the body.",
          "Spray onto the underarms or body and let it dry before dressing.",
          "Aerosol: keep away from heat and flames and do not spray near the eyes or on broken skin.")],
     [("Brand", TB), ("Product Name", "Enigmatic Gift Set"), ("Product Type", "Body spray deodorant gift set"),
      ("Contents", "Body Spray Deodorant 200ml + cardholder"), ("Gender", "Men"),
      ("Fragrance Family", "Citrus · Fruity · Woody · Spicy"), ("Best For", "Birthdays, Christmas and Father's Day gifting")],
     [("Gift-ready", "a useful everyday deodorant and a stylish cardholder together, with no wrapping dilemmas."),
      ("Fresh to warm", "citrus and dark fruit up front, settling into a cosy patchouli and amber finish."),
      ("Something to keep", "the cardholder lasts long after the can is finished."),
      ("Ted Baker style", "the British brand's playful, well-dressed look at an easy price.")],
     [("What is in the Ted Baker Enigmatic Gift Set?", "A 200ml Fusion Enigmatic Body Spray Deodorant and a Ted Baker cardholder with foil logo detailing."),
      ("What does Enigmatic smell like?", "Zesty lemon and grapefruit with a juicy blackberry twist, then warm cardamom and plum, finishing on patchouli, tree moss and dry amber."),
      ("Who is this gift good for?", "It suits men who like a fresh but warm, slightly spicy scent – a practical gift for a teenager, partner, dad or colleague.")],
     "needs-review",
     "Spray = Ted Baker Fusion Enigmatic Body Spray Deodorant 200ml (Superdrug, EAN 5060412678988 for the single can). Notes by tier agreed by Superdrug + Next duo set (Cosmetify set page same minus grapefruit). Helps reduce odour-causing bacteria: Next + Cosmetify (not used as a claim). NEEDS REVIEW: set contents (spray + cardholder with foil logo) only on Cosmetify; set EAN 5060412679763 not matched online; 200ml from supplier name. Men (Superdrug, Next).")

# 3 Ted Baker Fusion Graphite
item("5060412679008", "Ted Baker Fusion Graphite Body Spray Deodorant 200ml", TB, "Men", "15.99", 5,
     "Deodorant Spray", "200", "ml", *DEO,
     [TB, "Men", "Bath & Body", "Deodorant", "Body Spray", "Fusion Graphite"],
     ("Ted Baker Fusion Graphite Body Spray Deodorant 200ml – Men's Aromatic",
      "Shop Ted Baker Fusion Graphite Body Spray Deodorant 200ml for men. Fresh citrus, aromatic lavender and fig, then warm cedarwood, amber and leather."),
     "Crisp and modern – bergamot and eucalyptus over fig and lavender, finishing on cedarwood, amber and a hint of leather.",
     "Ted Baker Fusion Graphite Body Spray Deodorant 200ml is a men's deodorant from Ted Baker's Fusion collection, with a fresh citrus, aromatic and woody scent. "
     "It starts cool and clean, with bergamot and grapefruit sharpened by a breezy hit of eucalyptus. "
     "The heart turns herbal and smooth as fig, geranium and lavender come through, giving the scent its polished, aromatic feel. "
     "It then settles into a warmer base of cedarwood, amber and leather – the darker, 'graphite' edge that keeps it from feeling like a simple sports spray.",
     [notes(("Top", "Bergamot, Grapefruit, Eucalyptus"), ("Heart", "Fig, Geranium, Lavender"),
            ("Base", "Amber, Cedarwood, Leather")),
      how("Shake well and hold about 15cm from the body.",
          "Spray onto the underarms or body as needed.",
          "Extremely flammable aerosol: keep away from heat and flames and do not spray near the eyes or on broken skin.")],
     [("Brand", TB), ("Product Name", "Fusion Graphite Body Spray Deodorant"), ("Product Type", "Body spray deodorant"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Citrus · Aromatic · Woody"),
      ("Best For", "Everyday wear, the gym and the office; all year round")],
     [("Clean, grown-up scent", "aromatic lavender and fig give it more character than a typical deodorant."),
      ("Fresh start", "bergamot and eucalyptus feel cool and awake first thing in the morning."),
      ("Big can", "200ml lasts, and fits neatly in a gym bag or bathroom cabinet."),
      ("Easy gift", "a smart Ted Baker name that makes a simple stocking filler or add-on present.")],
     [("What does Fusion Graphite smell like?", "Fresh and slightly herbal – citrus and eucalyptus at first, then lavender and soft fig, drying down to warm woods, amber and a touch of leather."),
      ("Is it an antiperspirant?", "No. It is a body spray deodorant to keep you smelling fresh; it is not described as stopping sweat."),
      ("Is it good for the gym?", "Yes – the cool citrus and eucalyptus opening is refreshing after exercise, and the large can is easy to keep in a sports bag.")],
     "done",
     "EAN 5060412679008 exact match Superdrug. Notes by tier agreed by Superdrug, Next and Ocado. Citrus/aromatic/woody: Superdrug + Next. Odour-bacteria claim Next + Ocado (not used); contains alcohol denat (Superdrug, Ocado); not an antiperspirant (no AP claim anywhere). How to use: Superdrug + Ocado. Men: Superdrug men's deodorants.")

# 4 Umbro Action Shower Gel 400ml
item("0761828223889", "Umbro Action Shower Gel 400ml", UM, "Men", "12.99", 5,
     "Shower Gel", "400", "ml", *GEL,
     [UM, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Action"],
     ("Umbro Action Shower Gel 400ml – Men's Fresh Sport Body Wash",
      "Shop Umbro Action Shower Gel 400ml for men. A fresh, sport-inspired body wash with a rich, creamy lather that rinses clean. Big 400ml bottle."),
     "A fresh, sport-inspired wash with a rich, creamy lather – made for after training and busy days.",
     "Umbro Action Shower Gel 400ml is a men's body wash from the football brand Umbro, made with active lifestyles in mind. "
     "It has a fresh, sporty scent that wakes you up in the morning or after a match or gym session. "
     "The gel works up into a rich, creamy lather that cleans the skin and rinses away easily, leaving you feeling refreshed. "
     "The large 400ml bottle is ideal as an everyday shower staple for the bathroom or the kit bag.",
     [feats("Fresh, sport-inspired scent", "Rich, creamy lather that rinses clean", "Gentle formula", "Large 400ml bottle"),
      how("Wet the skin and squeeze a small amount onto your hands, a sponge or a washcloth.",
          "Massage over the body to a lather.",
          "Rinse with warm water and pat dry.",
          "For external use only. Avoid the eyes; if contact occurs, rinse well with water. Keep out of reach of children.")],
     [("Brand", UM), ("Product Name", "Action Shower Gel"), ("Product Type", "Shower gel / body wash"),
      ("Volume", "400ml"), ("Gender", "Men"), ("Skin Type", "Most skin types"),
      ("Best For", "Daily showers, post-gym and post-match")],
     [("Feels like a reset", "the fresh, sporty scent is a quick pick-me-up after training."),
      ("Creamy lather", "a little goes a long way and it rinses off cleanly."),
      ("Great value", "a big 400ml bottle at an everyday price."),
      ("Kit-bag ready", "a familiar sports brand for teens and men who are always on the move.")],
     [("What does Umbro Action smell like?", "Fresh and sporty – a clean, energising shower scent rather than a heavy cologne-style fragrance."),
      ("Can I use it every day?", "Yes. It is a gentle everyday body wash designed for regular showers."),
      ("Is it suitable for all skin types?", "Retailers describe it as suitable for most skin types. If you have very sensitive skin, check the ingredients on the pack first.")],
     "done",
     "Name: Superdrug ('Umbro Bodywash Action 400ml', mens, now unavailable) + Medino ('Umbro Action Body Wash 400ml'); McGrocer also. Fresh sport-inspired scent, rich creamy lather, rinses clean, gentle: Superdrug + McGrocer. Most skin types: Superdrug + Bargain Chemist NZ. How to use + warnings: Superdrug + McGrocer. Men: Superdrug, Medino, McGrocer. EAN not matched (sibling Energy 400ml 0761828223896 on eBay, same series). Citrus (Medino only) not used.")

# 5 Umbro Active Deodorant Spray 150ml
item("5013692281348", "Umbro Active Deodorant Spray 150ml", UM, "Unisex", "12.99", 2,
     "Deodorant Spray", "150", "ml", *DEO,
     [UM, "Unisex", "Bath & Body", "Deodorant", "Body Spray", "Active"],
     ("Umbro Active Deodorant Spray 150ml – Unisex Body Spray Deodorant",
      "Shop Umbro Active Deodorant Spray 150ml, a body spray deodorant from the sports brand Umbro for a quick, easy refresh at home, at school or at the gym."),
     "A light, easy body spray deodorant from Umbro, made for a quick refresh on active days.",
     "Umbro Active Deodorant Spray 150ml is a body spray deodorant from Umbro's Active range, named for the busy, on-the-go days it is made for. "
     "A quick all-over mist helps you feel fresh after sport, a long day at school or college, or a commute. "
     "The 150ml can is a handy size for the bathroom shelf, a locker or a sports bag, and the familiar Umbro name makes it an easy, affordable everyday choice.",
     [feats("Body spray deodorant", "Part of Umbro's Active range", "Handy 150ml can"),
      how("Shake well before use.", "Hold about 15cm away and spray onto clean, dry underarms or the body.",
          "Reapply during the day as needed.",
          "Aerosol: keep away from heat and flames and do not spray near the eyes or on broken skin.")],
     [("Brand", UM), ("Product Name", "Active Deodorant Spray"), ("Product Type", "Body spray deodorant"),
      ("Volume", "150ml"), ("Gender", "Unisex"), ("Range", "Umbro Active"),
      ("Best For", "Sport, PE kits, gym bags and busy days")],
     [("Quick refresh", "an all-over spray that takes seconds after training or a long day."),
      ("Bag-sized", "the 150ml can fits easily in a locker or kit bag."),
      ("Pocket-money price", "an affordable everyday deodorant from a well-known sports brand.")],
     [("Is Umbro Active a deodorant or an antiperspirant?", "It is sold as a deodorant body spray, so it is for freshness rather than stopping sweat. Umbro also makes alcohol-free anti-perspirant roll-ons."),
      ("Is it for men or women?", "We list it as unisex. Some wholesalers file the Umbro Active range under ladies' toiletries, so check the scent suits you."),
      ("Is it suitable for teenagers?", "It is a simple everyday body spray that is popular for PE kits and sports bags; as with any aerosol, use it in a ventilated room and avoid the face.")],
     "needs-review",
     "EAN 5013692281348 matched on Qogita as 'Umbro Ladies Deodorant Body Spray Active' (no size/description); Cosmetify 'Umbro Active Deodorant Spray' 150ml. NEEDS REVIEW: GENDER – supplier Unisex kept, but Qogita markets it as LADIES (owner to confirm); scent, claims and ingredients not confirmed (Cosmetify copy generic, single source) – listing kept general; how-to-use generic aerosol directions.")

# 6-10 Umbro roll-ons
def roll(bc, scent, gender, price, qty, hook, opening, love, faqs, note, extra_tags=()):
    item(bc, f"Umbro {scent} Alcohol-Free Anti-Perspirant Roll-On 50ml", UM, gender, price, qty,
         "Deodorant Roll On", "50", "ml", *AP,
         [UM, gender, "Bath & Body", "Anti-Perspirant", "Roll-On", "Alcohol Free", scent] + list(extra_tags),
         (f"Umbro {scent} Alcohol-Free Anti-Perspirant Roll-On 50ml – " + {"Women": "Women's", "Men": "Men's"}.get(gender, gender),
          None), hook, opening,
         [feats("Alcohol-free formula", "Anti-perspirant roll-on", "50ml roll-on bottle", f"{scent} variant in the Umbro roll-on range"),
          ROLL_HOW],
         [("Brand", UM), ("Product Name", f"{scent} Anti-Perspirant Roll-On"), ("Product Type", "Alcohol-free anti-perspirant roll-on"),
          ("Volume", "50ml"), ("Gender", gender), ("Range", "Umbro roll-ons"), ("Best For", "Everyday use, sport and school bags")],
         love, faqs, "needs-review", RO_NOTE + note)

def seo_d(s):  # helper to set meta for the last item
    P[-1]["seo"] = (P[-1]["seo"][0], s)

roll("5013692281287", "Active", "Women", "12.49", 3,
     "A no-fuss, alcohol-free anti-perspirant roll-on from Umbro's Active range for everyday freshness.",
     "Umbro Active Alcohol-Free Anti-Perspirant Roll-On 50ml is a women's roll-on from the Umbro Active range. "
     "Its alcohol-free formula is a good fit if you find spray deodorants harsh or prefer not to use alcohol on your underarms, and the anti-perspirant format is designed to help you feel drier through the day. "
     "The roll-on ball gives precise, mess-free application with no aerosol cloud, which makes it easy to use in a shared changing room.",
     [("Alcohol-free", "a gentler choice than many aerosol sprays for underarm skin."),
      ("No spray cloud", "precise roll-on application that is easy in changing rooms and at school."),
      ("Small and leak-resistant", "a compact 50ml bottle for handbags and gym bags.")],
     [("Why choose an alcohol-free roll-on?", "Alcohol can feel stingy or drying on freshly shaved underarms; an alcohol-free formula is often preferred for comfort."),
      ("Is this the same as Umbro Active Deodorant Spray?", "It is from the same Active range, but this is a roll-on anti-perspirant rather than a body spray deodorant."),
      ("Who is it for?", "It is sold as part of Umbro's women's roll-on line-up and suits teens and adults looking for an affordable everyday anti-perspirant.")],
     "EAN 5013692281287 matched on Qogita as 'Umbro Ladies Roll On Deodorant Active' (category Deodorant & Anti-Perspirant); Cosmetify 'Umbro Active Alcohol Free Anti Perspirant Roll On' 50ml. Women: Qogita + supplier.")
seo_d("Shop Umbro Active Alcohol-Free Anti-Perspirant Roll-On 50ml for women: a compact, mess-free roll-on for everyday freshness. Free UK delivery over £40.")

roll("5013692281300", "Balance", "Unisex", "12.49", 4,
     "An easy everyday anti-perspirant roll-on from Umbro, alcohol-free and simple to use.",
     "Umbro Balance Alcohol-Free Anti-Perspirant Roll-On 50ml is a unisex roll-on from Umbro's range of alcohol-free anti-perspirants. "
     "As its name suggests, it is meant as a steady, everyday option – a dependable roll-on to use each morning rather than an occasional spray. "
     "The alcohol-free formula is kinder-feeling on underarm skin, and the 50ml roll-on bottle gives precise application without an aerosol cloud.",
     [("Everyday staple", "a simple roll-on to keep by the sink or in a wash bag."),
      ("Alcohol-free comfort", "no alcohol sting on freshly shaved skin."),
      ("Shareable", "listed as unisex, so it can sit in a family bathroom.")],
     [("Does it contain alcohol?", "No. Balance is part of Umbro's alcohol-free anti-perspirant roll-on range."),
      ("How is a roll-on different from a spray?", "A roll-on applies a thin, targeted layer directly to the underarm with no aerosol mist, so there is less waste and nothing to inhale."),
      ("Can men and women use it?", "Yes – we list Balance as unisex.")],
     "Balance listed only on Cosmetify ('Umbro Alcohol Free Anti Perspirant Roll On Balance 50ml'); EAN not matched. Unisex = supplier.")
seo_d("Shop Umbro Balance Alcohol-Free Anti-Perspirant Roll-On 50ml, a unisex everyday roll-on with precise, spray-free application. Free UK delivery over £40.")

roll("5013692272353", "Defiant", "Unisex", "12.49", 2,
     "A bold name for a practical essential: Umbro's alcohol-free Defiant anti-perspirant roll-on.",
     "Umbro Defiant Alcohol-Free Anti-Perspirant Roll-On 50ml is an alcohol-free roll-on anti-perspirant from Umbro. "
     "It is made for everyday use, with a roll-on ball that puts a thin, even layer exactly where you need it. "
     "Being alcohol-free, it is a comfortable option for anyone who finds sprays drying, and the compact 50ml bottle is easy to carry for top-ups on long days.",
     [("Targeted application", "the roll-on ball gives an even layer with no overspray."),
      ("Alcohol-free", "a comfortable choice for underarm skin."),
      ("Compact", "a 50ml bottle that slips into a bag or locker.")],
     [("Is Umbro Defiant alcohol-free?", "Yes – it is sold as an alcohol-free roll-on."),
      ("Is Defiant for women?", "We list it as unisex. Some retailers place Defiant in Umbro's women's roll-on line-up, so it may lean feminine."),
      ("How do I get the best results?", "Apply to clean, completely dry underarms and let it dry before dressing; anti-perspirants generally work best on dry skin.")],
     "Defiant: Cosmetify (alcohol-free anti-perspirant roll-on) + Bargain Chemist NZ (alcohol-free, 50ml). EAN not matched. GENDER: supplier Unisex kept; Bargain Chemist markets Defiant 'For Women' – owner to confirm. Floral/fruity scent + sensitive-skin claims (Bargain Chemist only) not used.")
seo_d("Shop Umbro Defiant Alcohol-Free Anti-Perspirant Roll-On 50ml: an everyday roll-on with targeted, spray-free application. Free UK delivery over £40.")

roll("5013692272438", "Ice", "Unisex", "12.49", 2,
     "Cool by name – Umbro Ice is a simple, alcohol-free anti-perspirant roll-on for everyday wear.",
     "Umbro Ice Alcohol-Free Anti-Perspirant Roll-On 50ml is an alcohol-free roll-on from Umbro, sharing its name with the Umbro Ice body spray and shower gel. "
     "It is designed for daily use, applied straight to the underarm with no aerosol mist, so it is quick, tidy and easy to use in a changing room. "
     "The alcohol-free formula avoids the sting some people feel from sprays, and the 50ml bottle is a handy size for sports bags.",
     [("Part of the Ice line", "pairs naturally with Umbro Ice shower gel and body spray."),
      ("Changing-room friendly", "no aerosol cloud and no overspray."),
      ("Alcohol-free", "comfortable on freshly shaved or sensitive-feeling underarms.")],
     [("Is there a matching shower gel?", "Yes, Umbro also makes Ice as a shower gel and a deodorant body spray, so you can use the same line from shower to finish."),
      ("Is Umbro Ice for men?", "We list it as unisex; retailers often place Umbro Ice in the men's range."),
      ("Is it an anti-perspirant or a deodorant?", "It is sold as an alcohol-free anti-perspirant roll-on, designed to help keep underarms drier as well as fresher.")],
     "Ice: Cosmetify (alcohol-free) + Medino (Umbro Ice roll-on anti-perspirant 50ml). EAN not matched. GENDER: supplier Unisex kept; Cosmetify + Medino market it for MEN – owner to confirm. 'Long-lasting dryness'/masculine scent (Medino only) not used.")
seo_d("Shop Umbro Ice Alcohol-Free Anti-Perspirant Roll-On 50ml, a simple everyday roll-on that matches the Umbro Ice line. Free UK delivery over £40.")

roll("5013692281294", "Ignite", "Unisex", "12.49", 4,
     "Umbro Ignite – an alcohol-free anti-perspirant roll-on for a confident start to the day.",
     "Umbro Ignite Alcohol-Free Anti-Perspirant Roll-On 50ml is an alcohol-free roll-on anti-perspirant from Umbro, part of the same Ignite line as the Umbro Ignite deodorant spray. "
     "Roll it on each morning for targeted, mess-free application with no spray cloud. "
     "The alcohol-free formula is comfortable on the skin, and the 50ml bottle is small enough to keep in a school, gym or work bag.",
     [("Matches Ignite spray", "use alongside Umbro Ignite Deodorant Spray for a consistent routine."),
      ("Mess-free", "the roll-on ball applies a thin layer exactly where you need it."),
      ("Everyday value", "an affordable essential from a well-known sports brand.")],
     [("Is there an Ignite body spray too?", "Yes – Umbro makes Ignite as a 150ml deodorant spray as well as this alcohol-free roll-on."),
      ("Who is Umbro Ignite for?", "We list it as unisex, so anyone can use it; some retailers file Ignite with Umbro's men's products."),
      ("When should I apply it?", "Apply to clean, dry underarms, ideally in the morning after showering, and let it dry before getting dressed.")],
     "Ignite listed only on Cosmetify ('Umbro Ignite Alcohol Free Anti Perspirant Roll On 50ml', men's); EAN not matched. GENDER: supplier Unisex kept; Cosmetify labels men's – owner to confirm. Ignite Deodorant Spray 150ml exists in supplier stockfile (5013692281355).")
seo_d("Shop Umbro Ignite Alcohol-Free Anti-Perspirant Roll-On 50ml, a mess-free everyday roll-on that pairs with Ignite spray. Free UK delivery over £40.")

write_outputs()
