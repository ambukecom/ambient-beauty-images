import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
UM = "Umbro"

def item(bc, title, gender, price, qty, form, size, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=UM, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit="ml", gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
def feats(*x): return ("Key Features", ul(list(x)))
DEO = ("deodorant", GPC["personal-care"], {})
AP = ("antiperspirant", GPC["personal-care"], {})
GEL = ("body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]})
ROLL_HOW = how("Shake the bottle and roll a thin layer onto clean, dry underarms.",
               "Allow it to dry before dressing.",
               "Do not apply to broken or irritated skin; stop using if irritation occurs.")
SPRAY_HOW = how("Shake well before use.",
                "Hold about 15cm away and spray onto clean, dry underarms or the body.",
                "Extremely flammable aerosol: keep away from heat and flames, do not pierce or burn even when empty, and do not spray near the eyes or on broken skin.")
GS = {"Women": "Women's", "Men": "Men's", "Unisex": "Unisex"}

# ---------------------------------------------------------------- roll-ons
def roll(bc, scent, gender, price, qty, hook, opening, love, faqs, meta, status, note, feat_extra=()):
    item(bc, f"Umbro {scent} Alcohol-Free Anti-Perspirant Roll-On 50ml", gender, price, qty,
         "Deodorant Roll On", "50", *AP,
         [UM, gender, "Bath & Body", "Anti-Perspirant", "Roll-On", "Alcohol Free", scent],
         (f"Umbro {scent} Alcohol-Free Anti-Perspirant Roll-On 50ml – {GS[gender]}", meta), hook, opening,
         [feats("Alcohol-free formula", "Anti-perspirant roll-on for sweat and odour protection", "50ml roll-on bottle",
                *feat_extra), ROLL_HOW],
         [("Brand", UM), ("Product Name", f"{scent} Anti-Perspirant Roll-On"),
          ("Product Type", "Alcohol-free anti-perspirant roll-on"), ("Volume", "50ml / 1.7 fl oz"), ("Gender", gender),
          ("Best For", "Everyday use, school, work and gym bags")],
         love, faqs, status, note)

roll("5013692281515", "Inspire", "Unisex", "12.49", 4,
     "Umbro Inspire is a straightforward, alcohol-free anti-perspirant roll-on for dependable everyday freshness.",
     "Umbro Inspire Alcohol-Free Anti-Perspirant Roll-On 50ml is a unisex underarm roll-on from Umbro's alcohol-free range. "
     "It is made to help control both sweat and odour, so it works as a daily essential rather than just a quick cover-up. "
     "Because there is no alcohol in the formula, it avoids the sharp sting some sprays can leave on freshly shaved skin, "
     "and the roll-on ball lays down a thin, even layer with no aerosol cloud to fill the bathroom.",
     [("Sweat and odour in one", "an anti-perspirant formula rather than a fragrance-only deodorant."),
      ("Gentle routine", "alcohol-free, so it is comfortable to apply straight after shaving."),
      ("Goes with the spray", "Umbro also makes Inspire as a 150ml deodorant spray if you like a top-up through the day.")],
     [("Is Umbro Inspire roll-on an anti-perspirant or a deodorant?", "It is an anti-perspirant roll-on, designed to help with sweat as well as odour. The Inspire spray, by contrast, is a deodorant focused on freshness."),
      ("Who can use Umbro Inspire?", "We list it as unisex. One retailer files it with men's products, so if you prefer a softer scent, check the pack first."),
      ("Why choose alcohol-free?", "Alcohol can feel stingy or drying on just-shaved underarms, so an alcohol-free roll-on is often the more comfortable everyday option.")],
     "Shop Umbro Inspire Alcohol-Free Anti-Perspirant Roll-On 50ml, a unisex roll-on that helps control sweat and odour. Free UK delivery over £40.",
     "needs-review",
     "Inspire roll-on 50ml: Cosmetify product page (alcohol free, sweat + odour, aluminium chlorohydrate on label) + Cosmetify range page; EAN 5013692281515 not matched. NEEDS REVIEW: single retailer source; GENDER – supplier Unisex kept, Cosmetify lists it as men's (owner to confirm). Scent not confirmed – left out. Otto.de 'Inspire Unisex' is the 150ml spray, not used for the roll-on.")

roll("5013692272360", "Motion", "Women", "12.49", 3,
     "A light, no-fuss alcohol-free roll-on for women, made to keep sweat and odour in check through busy days.",
     "Umbro Motion Alcohol-Free Anti-Perspirant Roll-On 50ml is a women's anti-perspirant roll-on, named for days spent on the move. "
     "It helps protect against both sweat and odour, so it suits workdays, school runs and training sessions alike. "
     "The alcohol-free formula is kind-feeling on underarm skin, and the roll-on applicator puts a precise, even layer exactly where you need it, with no overspray and nothing to breathe in.",
     [("Made for moving", "everyday sweat and odour protection for active, busy days."),
      ("Mess-free", "a precise roll-on with no spray cloud – easy in a shared changing room."),
      ("Handbag-sized", "the compact 50ml bottle slips easily into a gym bag or handbag."),
      ("Purse-friendly", "an affordable everyday essential from a well-known sports brand.")],
     [("Is Umbro Motion for women?", "Yes – Motion is part of Umbro's women's roll-on line-up."),
      ("Does Umbro Motion contain alcohol?", "No. It is an alcohol-free anti-perspirant roll-on."),
      ("When is the best time to apply it?", "Roll it onto clean, completely dry underarms – after a shower in the morning is ideal – and let it dry before you get dressed.")],
     "Shop Umbro Motion Alcohol-Free Anti-Perspirant Roll-On 50ml for women: everyday sweat and odour protection, mess-free. Free UK delivery over £40.",
     "done",
     "Motion 50ml: Onlinepoundstore (women's roll-ons, alcohol free, sweat + odour) + Bargain Chemist NZ ('For Women', alcohol free) + Maison des Fragrances (sweat + odour, apply to clean dry skin); Cosmetify range page. EAN not matched (Onlinepoundstore SKU 272360 suggestive). Women = supplier + 2 sources. 24h, dermatologically tested, sensitive skin, no-marks claims single-source – not used. Scent not used.")

roll("5013692272445", "Power", "Unisex", "12.49", 4,
     "Umbro Power – an alcohol-free anti-perspirant roll-on that keeps things simple and gets the job done.",
     "Umbro Power Alcohol-Free Anti-Perspirant Roll-On 50ml is an everyday underarm roll-on from Umbro, the football and sportswear brand. "
     "As the name suggests, it is built for hard-working days: an anti-perspirant formula that helps protect against sweat and odour from the first class or shift through to training. "
     "It is alcohol-free and gentle enough for daily use, and the roll-on ball applies a neat layer with no spray mist.",
     [("Ready for hard days", "sweat and odour protection for training, matches and long shifts."),
      ("Gentle daily use", "an alcohol-free formula that is comfortable to use every morning."),
      ("Kit-bag essential", "a small, leak-resistant 50ml roll-on for lockers and sports bags.")],
     [("What makes Umbro Power different from a body spray?", "It is a roll-on anti-perspirant, so it targets underarm sweat as well as odour, and it goes on precisely with no aerosol cloud."),
      ("Is Umbro Power aimed at men?", "We list it as unisex, but retailers generally place Power in Umbro's men's roll-on range."),
      ("Can I use it every day?", "Yes – it is an alcohol-free formula designed for daily use. Avoid applying it to broken or irritated skin.")],
     "Shop Umbro Power Alcohol-Free Anti-Perspirant Roll-On 50ml, a gentle everyday roll-on for sweat and odour protection. Free UK delivery over £40.",
     "needs-review",
     "EAN 5013692272445 matched Galaxus ('Umbro Power Antiperspirant Roll-on Deodorant 50ml', alcohol free, gentle, sweat + odour); Onlinepoundstore same claims (men's roll-ons). NEEDS REVIEW: GENDER – supplier Unisex kept, but Galaxus, Onlinepoundstore and Bargain Chemist all market Power for MEN (owner to confirm). 'Spicy' scent single-source – not used.")

roll("5013692272377", "Tempo", "Women", "12.49", 3,
     "Keep pace with your day: Umbro Tempo is an alcohol-free women's roll-on for sweat and odour protection.",
     "Umbro Tempo Alcohol-Free Anti-Perspirant Roll-On 50ml is a women's anti-perspirant roll-on from Umbro's alcohol-free range. "
     "It helps protect against sweat and odour from the morning commute to an evening workout, making it an easy staple for the bathroom shelf. "
     "The alcohol-free formula avoids the sting that sprays can cause on freshly shaved skin, and the compact roll-on gives clean, targeted application without overspray.",
     [("Everyday staple", "dependable sweat and odour protection to start each day."),
      ("Comfortable on shaved skin", "no alcohol, so no sting after shaving."),
      ("No overspray", "targeted roll-on application that is tidy and easy to control.")],
     [("Is Umbro Tempo a women's roll-on?", "Yes – Tempo is sold as part of Umbro's ladies' anti-perspirant roll-on range."),
      ("Is there a Tempo spray as well?", "Umbro has also sold Tempo as a 150ml women's spray; this listing is the 50ml alcohol-free roll-on."),
      ("How should I apply it for best results?", "Use it on clean, dry underarms and let it dry fully before dressing. Do not apply to broken or irritated skin.")],
     "Shop Umbro Tempo Alcohol-Free Anti-Perspirant Roll-On 50ml for women: comfortable, targeted sweat and odour protection. Free UK delivery over £40.",
     "done",
     "EAN 5013692272377 matched Regal Sales ('UMBRO LADIES ANTI-PERSP ROLL ON DEO - TEMPO', 50ml, made in India); Onlinepoundstore (women's roll-ons, alcohol free, sweat + odour); Bargain Chemist NZ title 'For Women'. Women = supplier + 2 sources. Alcohol-free from supplier name + Onlinepoundstore. Tempo 150ml women's spray (Galaxus) mentioned only in FAQ.")

# ---------------------------------------------------------------- deodorant sprays
def spray(bc, scent, gender, price, qty, hook, opening, feat, love, faqs, best, meta, status, note, seo_tail):
    item(bc, f"Umbro {scent} Deodorant Spray 150ml", gender, price, qty, "Deodorant Spray", "150", *DEO,
         [UM, gender, "Bath & Body", "Deodorant", "Body Spray", scent],
         (f"Umbro {scent} Deodorant Spray 150ml – {seo_tail}", meta), hook, opening,
         [feats(*feat), SPRAY_HOW],
         [("Brand", UM), ("Product Name", f"{scent} Deodorant Spray"), ("Product Type", "Deodorant body spray"),
          ("Volume", "150ml / 5 fl oz"), ("Gender", gender), ("Best For", best)],
         love, faqs, status, note)

spray("5013692281362", "Balance", "Unisex", "12.99", 4,
      "An easy-going, everyday deodorant spray from Umbro – fresh, wearable and made for sharing.",
      "Umbro Balance Deodorant Spray 150ml is a unisex deodorant body spray with a sporty, uncomplicated character. "
      "Its wearable everyday scent is designed to help you feel fresh through the day, with a quick all-over mist that takes seconds before school, work or the gym. "
      "As the name suggests, Balance is about the steady middle ground: not a heavy cologne, just a clean, reliable spray to keep on the shelf.",
      ["Deodorant body spray for odour protection", "Everyday wearable scent", "150ml aerosol can"],
      [("Wearable every day", "a light, uncomplicated scent that suits most occasions."),
       ("Family bathroom friendly", "listed as unisex, so anyone in the house can use it."),
       ("Pairs with the roll-on", "Umbro also makes Balance as an alcohol-free anti-perspirant roll-on.")],
      [("Is Umbro Balance a deodorant or an anti-perspirant?", "It is a deodorant body spray for freshness and odour; it is not described as reducing sweat. For sweat control, Umbro's Balance roll-on is an anti-perspirant."),
       ("Is Balance for men or women?", "It is positioned as a sporty unisex spray, so it suits anyone who likes a fresh, everyday scent."),
       ("How often can I use it?", "Spray as needed through the day – after showering, after sport or for a quick refresh. Use in a well-ventilated room.")],
      "Everyday wear, school, work and the gym",
      "Shop Umbro Balance Deodorant Spray 150ml, a sporty unisex body spray with a wearable everyday scent for all-day freshness. Free UK delivery over £40.",
      "needs-review",
      "Balance 150ml: Cosmetify only (unisex positioning, everyday scent, odour protection, no AP claim); EAN 5013692281362 not matched; not on Superdrug. NEEDS REVIEW: single source – listing kept general; scent notes not available.",
      "Unisex Body Spray")

spray("0761828009933", "Energy", "Men", "12.49", 4,
      "Invigorating and refreshing – a men's deodorant spray with long-lasting freshness and no sticky residue.",
      "Umbro Energy Deodorant Spray 150ml is a men's deodorant body spray that lives up to its name with an invigorating, refreshing fragrance. "
      "It gives long-lasting freshness for busy days and training sessions, and it goes on without leaving a sticky residue on skin or clothes. "
      "The 150ml can is a practical size for the bathroom shelf or the kit bag, and the Energy name links it to Umbro's Energy eau de toilette for anyone who likes to match their scents.",
      ["Invigorating, refreshing fragrance", "Long-lasting freshness", "No sticky residue", "150ml aerosol can"],
      [("Wakes you up", "an invigorating scent that feels like a fresh start, morning or post-match."),
       ("Clean finish", "no sticky residue, so you can get dressed straight away."),
       ("Lasting freshness", "keeps you feeling fresh through long days."),
       ("Easy gift", "a simple stocking filler for teenagers and sport-loving men.")],
      [("What does Umbro Energy smell like?", "Fresh and invigorating – an energising, clean scent rather than a heavy aftershave."),
       ("Will it mark my clothes?", "It is described as leaving no sticky residue, so it is easy to wear under a kit or shirt. As with any spray, let it dry before dressing."),
       ("Is there a matching fragrance?", "Yes, Umbro also makes Energy as an eau de toilette, if you want a stronger version of the scent for going out.")],
      "Sport, the gym and everyday wear",
      "Shop Umbro Energy Deodorant Spray 150ml for men: an invigorating, refreshing scent with long-lasting freshness and no residue. Free UK delivery over £40.",
      "done",
      "Energy 150ml: Cosmetify + Bargain Chemist NZ (invigorating/refreshing, long-lasting freshness, no residue; deodorant, no AP claim) + Superdrug brand page (Mens Aerosol Deodorants). EAN matched eBay.de (761828009933, Men). Men = supplier + Superdrug + eBay. Citrus opening (eBay only) and sweat claim (Bargain Chemist only) not used. Energy EDT exists (Superdrug).",
      "Men's Fresh Body Spray")

spray("0761828009957", "Ice", "Men", "12.49", 2,
      "Crisp, cool and revitalising – Umbro Ice is a men's deodorant spray made for active days.",
      "Umbro Ice Deodorant Spray 150ml is a men's deodorant body spray with a crisp, refreshing scent that matches its cool name. "
      "It is made for active lifestyles, giving long-lasting protection against odour from the training ground to the end of the working day. "
      "The cool, clean character makes it a natural partner for Umbro Ice shower gel and the Ice roll-on, so you can keep the same scent from shower to finish.",
      ["Crisp, refreshing scent", "Long-lasting odour protection", "Made for active lifestyles", "150ml aerosol can"],
      [("Cool and crisp", "a clean, revitalising scent that feels instantly refreshing."),
       ("Built for sport", "long-lasting odour protection for training and match days."),
       ("Complete the routine", "pairs with Umbro Ice shower gel and the Ice roll-on."),
       ("Kit-bag size", "the 150ml can fits neatly into a locker or sports bag.")],
      [("What does Umbro Ice smell like?", "Crisp and cool – a refreshing, clean scent, true to the Ice name."),
       ("Is Umbro Ice an anti-perspirant?", "No, it is a deodorant body spray for odour protection. If you want sweat control too, the Umbro Ice alcohol-free roll-on is an anti-perspirant."),
       ("Is it good after the gym?", "Yes – it is made for active lifestyles, and the cool, crisp scent is refreshing after exercise.")],
      "Sport, the gym and everyday wear",
      "Shop Umbro Ice Deodorant Spray 150ml for men: a crisp, cool and refreshing body spray with long-lasting odour protection. Free UK delivery over £40.",
      "done",
      "Ice 150ml: Cosmetify + Bargain Chemist NZ (crisp/refreshing, cool, long-lasting odour protection, active lifestyles; deodorant, no AP claim) + Superdrug brand page (Mens Aerosol Deodorants). Men = supplier + Superdrug + Cosmetify nav (Bargain Chemist 'masculine undertones'; Amazon.com title says Unisex – ignored). EAN not matched.",
      "Men's Fresh Body Spray")

spray("5013692281355", "Ignite", "Unisex", "12.99", 4,
      "A quick, easy body deodorant from Umbro's Ignite line, made to keep you fresh on active days.",
      "Umbro Ignite Deodorant Spray 150ml is a body deodorant in a handy spray format, designed to help control odour throughout the day. "
      "It suits an active lifestyle – a fast spritz onto clean, dry underarms before school, work or training and you are ready to go. "
      "Ignite is also available as an alcohol-free anti-perspirant roll-on, so you can pair the spray with a roll-on for a fuller routine.",
      ["Body deodorant in spray format", "Helps control odour through the day", "150ml aerosol can"],
      [("Fast and easy", "a quick spritz and you are ready to go."),
       ("For active days", "made to keep odour under control from morning to evening."),
       ("Two-step routine", "pair it with the Umbro Ignite alcohol-free roll-on.")],
      [("How do I use Umbro Ignite spray?", "Shake the can and spritz onto clean, dry underarm skin from about 15cm away. Reapply as needed."),
       ("Does Ignite stop sweating?", "The spray is a deodorant for odour control. For sweat protection, the Umbro Ignite roll-on is an anti-perspirant."),
       ("Who is Ignite for?", "We list the spray as unisex. Some retailers place the Ignite roll-on with men's products, so it may lean masculine.")],
      "Everyday wear, sport and busy days",
      "Shop Umbro Ignite Deodorant Spray 150ml, a quick and easy body deodorant spray that helps control odour on active days. Free UK delivery over £40.",
      "needs-review",
      "EAN 5013692281355 matched Qogita ('Umbro Ignite Deodorant Spray 150ml', Deodorant & Anti-Perspirant, no gender/description); Cosmetify (body deodorant spray, odour control, active lifestyle, spritz on clean dry underarms). NEEDS REVIEW: description facts single-source (Cosmetify); no gender stated anywhere – supplier Unisex kept (Cosmetify files the Ignite roll-on as men's). No scent notes.",
      "Unisex Body Spray")

spray("5013692281539", "Inspire", "Unisex", "12.99", 4,
      "A fresh, everyday deodorant spray from Umbro that puts odour control first.",
      "Umbro Inspire Deodorant Spray 150ml is a unisex deodorant body spray with a fresh, everyday scent. "
      "It is focused on fighting body odour rather than reducing sweat, which makes it a light, easy layer to use after a shower or as a top-up through the day. "
      "The 150ml can sits alongside the Inspire alcohol-free roll-on for anyone who wants both odour and sweat covered.",
      ["Fights body odour", "Fresh, everyday scent", "Unisex", "150ml aerosol can"],
      [("Fresh all day", "an easy top-up spray to keep odour at bay."),
       ("For everyone", "a unisex scent the whole household can share."),
       ("Mix and match", "pair with the Inspire roll-on for sweat protection too.")],
      [("Is Umbro Inspire spray an anti-perspirant?", "No. It is a deodorant focused on odour control rather than reducing sweat. Umbro's Inspire roll-on is the anti-perspirant option."),
       ("Is it unisex?", "Yes – Inspire spray is sold as a unisex deodorant."),
       ("Is it safe to use in a changing room?", "Yes, but as it is an aerosol, use it in a well-ventilated space, keep it away from flames and avoid spraying near the face.")],
      "Everyday wear and quick top-ups",
      "Shop Umbro Inspire Deodorant Spray 150ml, a unisex body spray with a fresh, everyday scent that helps fight body odour. Free UK delivery over £40.",
      "done",
      "Inspire 150ml: Cosmetify (fresh everyday scent; odour control rather than sweat reduction) + Otto.de ('Umbro … Inspire Deodorant Spray, Unisex', 150ml, fights odour, aerosol H222/H229 warnings, maker Corsair Toiletries Ltd). Unisex = supplier + Otto. EAN not matched.",
      "Unisex Body Spray")

# ---------------------------------------------------------------- Ice shower gel
item("0761828223902", "Umbro Ice Shower Gel 400ml", "Men", "12.99", 5, "Shower Gel", "400", *GEL,
     [UM, "Men", "Bath & Body", "Shower Gel", "Body Wash", "Ice"],
     ("Umbro Ice Shower Gel 400ml – Men's Cooling Body Wash",
      "Shop Umbro Ice Shower Gel 400ml for men: a cooling, invigorating body wash with a rich lather that washes away sweat and dirt. Free UK delivery over £40."),
     "Cool, crisp and invigorating – a men's shower gel that washes away sweat and dirt after a hard day.",
     "Umbro Ice Shower Gel 400ml is a men's body wash designed for active men, with a cooling, invigorating feel that lives up to the Ice name. "
     "It works into a rich lather that lifts away sweat and dirt after training, a match or a long shift, leaving the skin feeling refreshed. "
     "It is suitable for daily use, and the large 400ml bottle makes it an easy everyday staple – with matching Umbro Ice deodorant spray and roll-on to finish the routine.",
     [feats("Cooling, invigorating feel", "Rich lather", "Washes away sweat and dirt", "Large 400ml bottle"),
      how("Wet the body and apply a small amount of gel to your hands or a sponge.",
          "Work into a rich lather over the body.",
          "Rinse thoroughly with warm water.",
          "For external use only. Avoid contact with the eyes; if this happens, rinse immediately with water. Keep out of reach of children.")],
     [("Brand", UM), ("Product Name", "Ice Shower Gel"), ("Product Type", "Shower gel / body wash"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Men"), ("Skin Type", "Suitable for daily use"),
      ("Best For", "Post-training showers and everyday use")],
     [("Instant cool-down", "an invigorating shower that feels like a reset after sport."),
      ("Properly clean", "a rich lather that lifts sweat and dirt."),
      ("Big bottle", "400ml lasts, at an everyday price."),
      ("Full Ice routine", "pairs with Umbro Ice deodorant spray and roll-on.")],
     [("What does Umbro Ice shower gel feel like?", "Cool and invigorating – a crisp, energising shower that leaves you feeling refreshed rather than heavily perfumed."),
      ("Is it good after the gym or football?", "Yes. It is made for active men and works into a rich lather that washes away sweat and dirt."),
      ("Can I use it every day?", "Yes, it is suitable for daily use. If you have very sensitive skin, check the ingredients on the bottle first.")],
     "done",
     "Ice Shower Gel 400ml: Superdrug ('Umbro Bodywash Ice 400ml', men's, now unavailable) + Medino ('Umbro Ice Body Wash 400ml', active men) + Bargain Chemist NZ + Cosmetify. Cooling/invigorating (Superdrug, BC, Cosmetify); rich lather (Superdrug, Cosmetify); removes sweat + dirt (Superdrug, BC); how-to (Superdrug + Medino); warnings Superdrug only (standard wording). Men = supplier + Superdrug + Medino. Medino notes (citrus, wood, amber, sandalwood, musk) single-source – not used. EAN not matched.")

write_outputs()
