import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def inside(*pairs): return ("What's Inside", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
SK, RX, LB, LJ = "Sunkissed", "Revox", "Lifebuoy", "Liu Jo"

# ---------------------------------------------------------------- 1 Sunkissed Waterproof Eye Make-Up Remover 130ml
item("Skincare", "5055193550196", "Sunkissed Waterproof Eye Make-Up Remover 130ml", SK, "Unisex", "13.99", 5,
     "Makeup Remover", "130", "ml", "makeup-remover", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Makeup Remover", "Eye Make-Up Remover", "Waterproof", "Vegan", "Cruelty Free"],
     ("Sunkissed Waterproof Eye Make-Up Remover 130ml – Vegan Eye Cleanser",
      "Shop Sunkissed Waterproof Eye Make-Up Remover 130ml, a vegan, cruelty-free eye cleanser that lifts stubborn waterproof mascara and liner with ease."),
     "A gentle, vegan eye make-up remover that lifts even stubborn waterproof mascara and eyeliner, leaving the eye area clean and refreshed.",
     "Sunkissed Waterproof Eye Make-Up Remover 130ml is a unisex eye cleanser made for the end of a long day, when waterproof mascara and smudge-proof liner refuse to budge. "
     "Pressed gently against closed eyes on a cotton pad, the lightweight formula is given a few seconds to loosen make-up, so it wipes away without harsh rubbing. "
     "It leaves the delicate eye area feeling clean and refreshed rather than greasy, and is light enough to use every day as part of your cleansing routine. "
     "It is vegan and cruelty-free, formulated without alcohol, parabens, phthalates, silicones or sulphates.",
     [inside(("Formula", "a lightweight, vegan eye make-up remover with no animal-derived ingredients."),
             ("Formulated without", "alcohol, parabens, phthalates, silicones and sulphates.")),
      how("Apply a small amount to a cotton pad.",
          "Hold it gently over the closed eye for a few seconds to loosen make-up.",
          "Sweep away, repeating if needed. Avoid direct contact with the eyes.")],
     [("Brand", SK), ("Product Name", "Waterproof Eye Make-Up Remover"), ("Product Type", "Eye make-up remover"),
      ("Volume", "130ml / 4.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Suitable for everyday use around the eye area"),
      ("Formula", "Vegan, cruelty-free; without alcohol, parabens, phthalates, silicones, sulphates"),
      ("Best For", "Removing waterproof mascara and eyeliner, every evening")],
     [("Waterproof make-up, sorted", "designed to shift long-wear mascara and liner without scrubbing."),
      ("Kind to the eye area", "a lightweight formula that leaves skin clean and refreshed."),
      ("Vegan and cruelty-free", "made without alcohol, parabens, phthalates, silicones or sulphates."),
      ("Generous 130ml bottle", "plenty for daily use at a friendly price.")],
     [("Will it remove waterproof mascara?", "Yes. It is made to take off even stubborn waterproof eye make-up – hold the soaked pad on the closed eye for a few seconds before wiping."),
      ("Is it vegan?", "Yes. It is suitable for vegans, cruelty-free and contains no animal-derived ingredients."),
      ("Can I use it every day?", "Yes. The lightweight formula is designed for everyday use as part of your evening cleanse; keep it out of the eyes themselves.")],
     "done",
     "EAN 5055193550196 + 130ml + removes eye makeup, clean/refreshed, lightweight everyday, how to use, 95% naturally derived, suitable for vegans = Superdrug (no INCI). "
     "Waterproof name + removes stubborn waterproof eye makeup, hold over closed eye, vegan, cruelty free, without alcohol/parabens/phthalates/silicone/sulphates = Cosmetify. "
     "Superdrug title has no 'Waterproof' (supplier + Cosmetify do). No INCI found on any page. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Sunkissed Under-Eye Serum 6ml
item("Skincare", "5055193545659", "Sunkissed Under-Eye Serum 6ml", SK, "Unisex", "13.49", 5,
     "Eye Contour Serum", "6", "ml", "eye-cream", GPC["skin-care"], {"product-form": ["Liquid"]},
     [SK, "Unisex", "Skincare", "Eye Serum", "Under-Eye", "Hyaluronic Acid", "Hydrating", "Vegan"],
     ("Sunkissed Under-Eye Serum 6ml – Hydrating Hyaluronic Eye Serum",
      "Shop Sunkissed Under-Eye Serum 6ml, a lightweight vegan eye serum with hyaluronic acid and ectoin to hydrate and refresh the delicate under-eye area."),
     "A featherlight under-eye serum with hyaluronic acid and ectoin that hydrates, refreshes and sits comfortably under make-up.",
     "Sunkissed Under-Eye Serum 6ml is a unisex eye contour serum made for the thin, delicate skin under the eyes, helping it feel hydrated and refreshed. "
     "Its lightweight, water-based texture pats in quickly, so it sits comfortably under concealer or the rest of your skincare. "
     "Sodium hyaluronate, a form of hyaluronic acid, draws in moisture, while ectoin and rice lees extract round out a formula designed to target the look of puffiness and tired-looking dark circles. "
     "It is vegan, cruelty-free and made with over 95% naturally derived ingredients, in a compact 6ml size that is easy to keep in a make-up bag.",
     [keys(("Sodium hyaluronate (hyaluronic acid)", "helps hydrate and plump the under-eye area."),
           ("Ectoin", "a skin-conditioning ingredient included in the hydrating formula."),
           ("Rice lees extract", "a rice-derived extract that completes the formula."),
           ("Glycerin", "a humectant that helps skin hold on to moisture.")),
      how("Apply to cleansed skin morning and evening.",
          "Dot a small amount around the eye contour and gently pat until absorbed.",
          "Follow with make-up or the rest of your routine. Avoid contact with the eyes.")],
     [("Brand", SK), ("Product Name", "Under-Eye Serum"), ("Product Type", "Eye contour serum"),
      ("Volume", "6ml / 0.2 fl oz"), ("Gender", "Unisex"), ("Skin Type", "The delicate under-eye area"),
      ("Formula", "Lightweight, water-based; vegan, cruelty-free, over 95% naturally derived"),
      ("Best For", "Morning and evening routines, all year round")],
     [("Wakes up tired eyes", "a hydrating step aimed at the look of puffiness and dark circles."),
      ("Make-up friendly", "the light texture sits comfortably under concealer."),
      ("Simple, clean formula", "vegan, cruelty-free and over 95% naturally derived."),
      ("Pocket-sized", "a 6ml tube that slips into any make-up bag.")],
     [("Can I wear it under concealer?", "Yes. The texture is lightweight and sits comfortably under make-up – pat it in and let it absorb first."),
      ("When should I apply it?", "Morning and evening on cleansed skin, patting a small amount around the eye contour."),
      ("Is it suitable for vegans?", "Yes. It is suitable for vegans and cruelty-free, with over 95% naturally derived ingredients.")],
     "done",
     "EAN 5055193545659 + 6ml + hydrated/refreshed, lightweight under makeup, how to use, 95% naturally derived, vegan, warnings, full INCI = Superdrug. "
     "EAN 5055193545659 + 6ml hyaluronic eye serum, reduces puffiness/dark circles, vegan & cruelty free, morning and evening = Haarspullen.nl; dark circles/puffiness, vegan, cruelty free = Cosmetify. "
     "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Revox B77 Plex Step 7 Bond Repairing Oil 30ml
item("Haircare", "5060565104952", "Revox B77 Plex Step 7 Bond Repairing Oil 30ml", RX, "Unisex", "17.49", 5,
     "Hair Oil", "30", "ml", "hair-oil", GPC["hair-care"],
     {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged", "Colored"], "conditioner-effect": ["Shine"]},
     [RX, "Unisex", "Haircare", "Hair Oil", "B77 Plex", "Bond Repair", "Anti-Frizz", "Damaged Hair", "Heat Protection"],
     ("Revox B77 Plex Step 7 Bond Repairing Oil 30ml – Lightweight Hair Oil",
      "Shop Revox B77 Plex Step 7 Bond Repairing Oil 30ml, a lightweight finishing oil with grape seed and macadamia oils to tame frizz and add silky shine."),
     "A concentrated yet weightless finishing oil with grape seed, macadamia and moringa oils for a silky, salon-style shine.",
     "Revox B77 Plex Step 7 Bond Repairing Oil 30ml is a unisex hair oil and the seventh and final step of the B77 Plex hair rebuilding system. "
     "Just a drop or two worked through the lengths and ends gives hair a smooth, luxurious, silky finish without weighing it down or leaving it greasy. "
     "A blend of grape seed, macadamia, moringa and sunflower seed oils with vitamin E and beta-carotene helps nourish the damaged hair structure, reduce the risk of breakage and split ends, and keep frizz under control. "
     "It also helps protect hair from hot air and styling tools, is colour-safe and suits all hair types – on wet, damp or dry hair, every day.",
     [keys(("Grape seed and macadamia oils", "nourish the lengths and add a silky shine."),
           ("Moringa and sunflower seed oils", "help soften and smooth the hair."),
           ("Vitamin E and beta-carotene", "antioxidants that complete the nourishing blend."),
           ("Lightweight emollients", "give a smooth, non-greasy finish that does not weigh hair down.")),
      how("Use on wet, damp or dry hair.",
          "Dispense 1–3 drops into your palm and work through the lengths and ends, avoiding the roots.",
          "Style as usual. Do not rinse. For extra smoothing, mix with Step 6 Bond Smoothing Crème.")],
     [("Brand", RX), ("Product Name", "B77 Plex Step 7 Bond Repairing Oil"), ("Product Type", "Leave-in hair oil"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including dry, damaged, treated and coloured hair"),
      ("Formula", "Vegan, alcohol-free, colour-safe; contains fragrance"), ("Best For", "Daily finishing and heat styling, all year round")],
     [("Salon-style finish", "a silky, glossy result from just a drop or two."),
      ("Frizz without the weight", "smooths flyaways and does not leave hair greasy."),
      ("Ready for styling", "helps protect hair from hot air and styling tools."),
      ("Completes the system", "the final step after Revox B77 Plex Steps 1 to 6.")],
     [("Will it make my hair greasy?", "Not when used sparingly. It is a lightweight oil – start with one drop on the lengths and ends and add more only if needed."),
      ("Can I use it on coloured hair?", "Yes. It is colour-safe and suitable for all hair types, including treated and coloured hair."),
      ("Do I need the rest of the B77 Plex system?", "No. It works on its own as a finishing oil, but it is designed as Step 7 and pairs well with Step 6 Bond Smoothing Crème.")],
     "done",
     "Brand site revoxb77.com: 30ml, step 7, lightweight silky finish, repairs damaged structure/breakage/split ends, frizz without weighing down, heat protection, colour-safe all hair types, full INCI, how to use, vegan/alcohol free. "
     "Notino (EAN 5060565104952 in image path): 30ml, same INCI, shine/split ends/frizz, do not rinse, daily, all hair types. Lyko + Promofarma: 1-3 drops (brand site says 1 drop). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Lifebuoy (thin sources – all needs-review)
LBN = (" NEEDS REVIEW: Lifebuoy pages are thin and disagree on alcohol % (64/65/69/75%) – no % or kill-rate claim made; "
       "description kept general. Please check the pack (EAN, alcohol %, claims, warnings). Supplier gender Unisex kept.")
GEL_MF = {"age-group": ["Adults"], "product-form": ["Gel"], "dispenser-type": ["Bottle"]}

# 4 Lifebuoy Antibacterial Hand Sanitiser Gel 100ml
item("Bath & Body", "8886467049811", "Lifebuoy Antibacterial Hand Sanitiser Gel 100ml", LB, "Unisex", "13.49", 5,
     "Hand Sanitiser", "100", "ml", "hand-sanitizer", GPC["personal-care"], GEL_MF,
     [LB, "Unisex", "Bath & Body", "Hand Sanitiser", "Hand Hygiene", "Antibacterial", "Gel", "On The Go"],
     ("Lifebuoy Antibacterial Hand Sanitiser Gel 100ml – Hand Hygiene Gel",
      "Shop Lifebuoy Antibacterial Hand Sanitiser Gel 100ml, a quick-drying, non-sticky alcohol gel for clean-feeling hands at home, at work or on the move."),
     "A quick-drying, non-sticky hand sanitiser gel from Lifebuoy for clean-feeling hands whenever soap and water are out of reach.",
     "Lifebuoy Antibacterial Hand Sanitiser Gel 100ml is a unisex, alcohol-based hand hygiene gel from one of the best-known names in hand care. "
     "A small squeeze spreads easily over palms, the backs of the hands and between the fingers, then dries quickly without leaving a sticky film. "
     "It needs no water or towel, which makes it a handy back-up to hand washing on the commute, at the office or when travelling. "
     "The 100ml bottle is big enough to last but small enough to sit in a handbag, glovebox or desk drawer.",
     [inside(("Formula", "an alcohol-based hand sanitiser gel."),
             ("Finish", "quick-drying and non-sticky, with no rinsing needed.")),
      how("Squeeze a small amount into your palm.",
          "Rub over the palms, backs of the hands and between the fingers until dry.",
          "Avoid the eyes; if contact occurs rinse well with water. Keep out of reach of children. Flammable – keep away from flames.")],
     [("Brand", LB), ("Product Name", "Antibacterial Hand Sanitiser Gel"), ("Product Type", "Hand sanitiser gel"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Formula", "Alcohol-based gel; no water needed"), ("Best For", "Bags, desks and travel, all year round")],
     [("Clean-feeling hands anywhere", "no sink, soap or towel required."),
      ("No sticky residue", "a fast-drying gel that lets you get straight back to things."),
      ("Bag-friendly size", "100ml that fits a handbag, glovebox or desk drawer."),
      ("A trusted name", "from Lifebuoy, a long-standing hand hygiene brand.")],
     [("Does it replace washing my hands?", "It is a convenient back-up when soap and water are not available; wash with soap and water when hands are visibly dirty."),
      ("Will it leave my hands sticky?", "No. It is a quick-drying gel designed to leave hands feeling clean without a sticky film."),
      ("Can I take it on a plane?", "The 100ml bottle is within the usual 100ml limit for liquids in hand luggage, but check your airline's current rules before you fly.")],
     "needs-review",
     "Supplier name + 100ml. Lifebuoy hand hygiene gel: alcohol formula, quick-drying non-sticky, apply to palm/backs/between fingers, warnings = Superdrug 500ml page (796518); alcohol gel claims = Well.co.uk, Trolley. "
     "No page found for this EAN or the 100ml size." + LBN)

# 5 Lifebuoy Hand Hygiene Sanitiser Gel 500ml with Pump
item("Bath & Body", "8031447231131", "Lifebuoy Antibacterial Hand Sanitiser Gel 500ml with Pump", LB, "Unisex", "15.99", 5,
     "Hand Sanitiser", "500", "ml", "hand-sanitizer", GPC["personal-care"], GEL_MF,
     [LB, "Unisex", "Bath & Body", "Hand Sanitiser", "Hand Hygiene", "Antibacterial", "Pump Bottle", "Workplace"],
     ("Lifebuoy Antibacterial Hand Sanitiser Gel 500ml with Pump",
      "Shop Lifebuoy Antibacterial Hand Sanitiser Gel 500ml with Pump, a quick-drying hand hygiene gel for reception desks, kitchens, offices and shared spaces."),
     "A big 500ml pump bottle of quick-drying Lifebuoy hand sanitiser gel, made to sit by the door, on the desk or at reception.",
     "Lifebuoy Antibacterial Hand Sanitiser Gel 500ml with Pump is a unisex, alcohol-based hand hygiene gel in a large dispenser bottle for busy homes and shared spaces. "
     "One press of the pump gives a measured amount of gel with no fiddly caps, so everyone can sanitise their hands quickly on the way in or out. "
     "The gel rubs in over the palms, backs of the hands and fingertips and dries fast without a sticky feel. "
     "It is a practical choice for offices, salons, waiting rooms, kitchens and family hallways where lots of hands come and go.",
     [inside(("Formula", "an alcohol-based hand hygiene gel."),
             ("Dispenser", "a 500ml bottle with a pump for quick, mess-free dosing.")),
      how("Press the pump once to dispense gel into your palm.",
          "Rub over the palms, backs of the hands and between the fingers until dry.",
          "Avoid the eyes. Keep out of reach of children. Flammable – keep away from heat and flames.")],
     [("Brand", LB), ("Product Name", "Antibacterial Hand Sanitiser Gel with Pump"), ("Product Type", "Hand sanitiser gel, pump dispenser"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Formula", "Alcohol-based gel; no water needed"), ("Best For", "Reception desks, offices, kitchens and entrances, all year round")],
     [("Made for shared spaces", "a pump bottle everyone can use on the way in."),
      ("Mess-free dosing", "one press dispenses the gel with no caps to lose."),
      ("Fast and fuss-free", "dries quickly without a sticky finish."),
      ("Large 500ml size", "lasts through busy days at home or at work.")],
     [("Is this good for an office or reception desk?", "Yes. The 500ml pump bottle is designed to stand on a counter so visitors and staff can sanitise their hands quickly."),
      ("How much gel should I use?", "One press is usually enough to cover both hands – rub it in until your hands feel dry."),
      ("Can I refill the pump bottle?", "Refilling is not covered by the maker's information; we recommend using it as supplied and replacing it when empty.")],
     "needs-review",
     "Supplier name + 500ml with pump. Tesco 325420093 'Lifebuoy Hand Hygeine Gel 500ml With Pump' (name/size only, no EAN). Superdrug 796518 Hand Hygiene Gel 500ml: alcohol formula, quick-drying non-sticky, directions, warnings (EAN not shown)." + LBN)

# 6 Lifebuoy Antibacterial Hand Sanitiser Gel 50ml
item("Bath & Body", "8886467049828", "Lifebuoy Antibacterial Hand Sanitiser Gel 50ml", LB, "Unisex", "12.49", 5,
     "Hand Sanitiser", "50", "ml", "hand-sanitizer", GPC["personal-care"], GEL_MF,
     [LB, "Unisex", "Bath & Body", "Hand Sanitiser", "Hand Hygiene", "Antibacterial", "Travel Size", "Pocket Size"],
     ("Lifebuoy Antibacterial Hand Sanitiser Gel 50ml – Pocket Size",
      "Shop Lifebuoy Antibacterial Hand Sanitiser Gel 50ml, a pocket-size alcohol hand gel that dries fast and fits in a pocket, school bag or wash bag."),
     "A pocket-sized Lifebuoy hand sanitiser gel that goes wherever you go and dries in moments.",
     "Lifebuoy Antibacterial Hand Sanitiser Gel 50ml is a unisex, alcohol-based hand gel in a compact size made for life on the move. "
     "Slip it into a coat pocket, gym bag, school bag or wash bag and you always have a way to freshen up your hands after public transport, shopping trolleys or a day out. "
     "A small amount spreads easily across the hands and dries fast, with no water, towel or sticky after-feel. "
     "At 50ml it is light to carry and easy to pack for weekends away.",
     [inside(("Formula", "an alcohol-based hand sanitiser gel."),
             ("Size", "a compact 50ml bottle for pockets and bags.")),
      how("Squeeze a pea-sized amount into your palm.",
          "Rub over both hands, including the backs and between the fingers, until dry.",
          "Avoid the eyes. Children should use it under adult supervision. Flammable – keep away from flames.")],
     [("Brand", LB), ("Product Name", "Antibacterial Hand Sanitiser Gel"), ("Product Type", "Hand sanitiser gel, travel size"),
      ("Volume", "50ml / 1.7 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Formula", "Alcohol-based gel; no water needed"), ("Best For", "Pockets, school bags, gym bags and travel, all year round")],
     [("Goes everywhere", "small enough for a coat pocket or school bag."),
      ("Quick freshen-up", "ideal after buses, trains, trolleys and door handles."),
      ("Dries in moments", "no water, towel or sticky feel."),
      ("Easy to stock up", "handy to keep one in every bag.")],
     [("Is it small enough for travel?", "Yes. At 50ml it fits easily in a pocket or wash bag and within the usual hand-luggage liquid limit – check your airline's rules."),
      ("Can children use it?", "Children can use it with adult supervision; keep it out of reach of young children and away from the eyes."),
      ("Does it need water?", "No. Rub it over your hands until dry – there is nothing to rinse off.")],
     "needs-review",
     "Supplier name + 50ml. Tesco 306804284 'Lifebuoy Hygienic Gel 50ml' (name/size only). Well.co.uk 50ml Lifebuoy sanitiser (alcohol 65g/100g, vitamins B3/E – different variant? not used). "
     "Superdrug 796518 for gel directions/warnings. No page found for this EAN." + LBN)

# 7 Lifebuoy Hand Sanitiser Gel 500ml (8886467049750)
item("Bath & Body", "8886467049750", "Lifebuoy Hand Sanitiser Gel 500ml", LB, "Unisex", "15.99", 5,
     "Hand Sanitiser", "500", "ml", "hand-sanitizer", GPC["personal-care"], GEL_MF,
     [LB, "Unisex", "Bath & Body", "Hand Sanitiser", "Hand Hygiene", "Large Bottle", "Family Size", "Gel"],
     ("Lifebuoy Hand Sanitiser Gel 500ml – Large Hand Hygiene Gel",
      "Shop Lifebuoy Hand Sanitiser Gel 500ml, a large bottle of quick-drying alcohol hand gel to keep at home, in the car or to top up smaller bottles."),
     "A large 500ml bottle of Lifebuoy hand sanitiser gel – a fast-drying, no-rinse way to clean hands for the whole household.",
     "Lifebuoy Hand Sanitiser Gel 500ml is a unisex, alcohol-based hand hygiene gel in a generous family-size pump bottle. "
     "Keep it by the front door, in the kitchen or in the car so hands can be freshened up after the school run, the shops or a trip to the park. "
     "The clear gel spreads easily and dries quickly without leaving hands tacky, so there is no need to reach for water or a towel. "
     "One big bottle goes a long way for busy households and small workplaces.",
     [inside(("Formula", "an alcohol-based hand sanitiser gel."),
             ("Bottle", "a large 500ml family-size bottle with a pump dispenser.")),
      how("Press the pump to dispense a small amount into your palm.",
          "Spread over the backs of the hands and between the fingers, rubbing until dry.",
          "Avoid contact with the eyes. Keep out of reach of children. Flammable – store away from heat.")],
     [("Brand", LB), ("Product Name", "Hand Sanitiser Gel"), ("Product Type", "Hand sanitiser gel, large bottle"),
      ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Formula", "Alcohol-based gel; no water needed"), ("Best For", "Family homes, cars and small workplaces, all year round")],
     [("Family-size value", "one 500ml bottle for the whole household."),
      ("Fast-drying gel", "hands feel clean without a tacky finish."),
      ("No rinse needed", "freshen up hands without water or a towel."),
      ("Keep it where you need it", "by the door, in the kitchen or in the car.")],
     [("Does it have a pump?", "Yes. The 500ml bottle has a pump dispenser, so one press gives a measured amount of gel without a cap to unscrew."),
      ("Where is the best place to keep it?", "Somewhere cool and away from heat and flames, such as a hallway shelf or kitchen cupboard – not in direct sun."),
      ("Is it suitable for the whole family?", "Yes for adults; children should use it under supervision, and it should be kept away from the eyes.")],
     "needs-review",
     "EAN 8886467049750 = eBay ePID 23037919526 'Lifebuoy Hand Hygiene GEL Total 10 500ml' (lists both 65% and 75% alcohol). Superdrug 796518 Hand Hygiene Gel 500ml for formula/directions/warnings. "
     "Owner's photo shows a pump bottle labelled 'Total 10', 500ml – description updated to say pump. 'Total 10' not used in title." + LBN)

# 8 Lifebuoy Professional Hand Wipes 150 Sheets
WIPE_MF = {"age-group": ["Adults"]}
item("Bath & Body", "8886467015588", "Lifebuoy Professional Antibacterial Hand Wipes 150 Sheets", LB, "Unisex", "15.99", 5,
     "Wipes", "150", "sheets", "hand-sanitizer", GPC["personal-care"], WIPE_MF,
     [LB, "Unisex", "Bath & Body", "Hand Wipes", "Hand Hygiene", "Professional", "Wet Wipes", "Workplace"],
     ("Lifebuoy Professional Antibacterial Hand Wipes 150 Sheets",
      "Shop Lifebuoy Professional Antibacterial Hand Wipes, a 150-sheet pack of hand hygiene wet wipes for workplaces, vehicles, kitchens and busy family homes."),
     "A 150-sheet pack of Lifebuoy Professional hand wipes for cleaning up hands quickly at work, in the van or at home.",
     "Lifebuoy Professional Antibacterial Hand Wipes 150 Sheets are unisex hand hygiene wet wipes in a large pack from Lifebuoy's Professional range. "
     "Pull out a sheet to wipe away the grime of the day when a sink is not to hand – on site, at a market stall, in the cab or after changing a tyre. "
     "Each pre-moistened wipe is ready to use straight from the pack, so there is nothing to measure and nothing to rinse. "
     "With 150 sheets, it is a practical stock-up for workplaces, vehicles, reception areas and busy households.",
     [inside(("Wipes", "150 pre-moistened hand hygiene wipes."),
             ("Range", "Lifebuoy Professional, made for workplace and heavy everyday use.")),
      how("Take a wipe from the pack and reseal it to keep the rest moist.",
          "Wipe over the palms, backs of the hands and between the fingers.",
          "Dispose of the used wipe in a bin – do not flush. Avoid the eyes and broken skin.")],
     [("Brand", LB), ("Product Name", "Professional Antibacterial Hand Wipes"), ("Product Type", "Hand hygiene wet wipes"),
      ("Pack Size", "150 sheets"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Format", "Pre-moistened wet wipes"), ("Best For", "Workplaces, vehicles, trades and busy homes, all year round")],
     [("Built for busy days", "a big 150-sheet pack from the Professional range."),
      ("No sink needed", "wipe hands clean on site, in the van or on the go."),
      ("Ready to use", "pre-moistened sheets with nothing to rinse."),
      ("Stock-up size", "keeps a team or household going for longer.")],
     [("Who are these wipes for?", "They are from Lifebuoy's Professional range, so they suit workplaces, trades, vehicles and shared spaces as well as busy homes."),
      ("Can I flush them?", "No. Put used wipes in the bin to avoid blocking drains."),
      ("How do I stop them drying out?", "Close the pack properly after taking each wipe and store it away from heat and direct sun.")],
     "needs-review",
     "Supplier name + 150 sheets. Tesco 325420094 'Lifebuoy 150's Hand Wipes Professional' (name only, no EAN/claims). Tesco 325420088 (75 sheets) says formulated with alcohol, antibacterial, "
     "but its ingredient list shows no antiseptic – no germ-kill claim made. NEEDS REVIEW: please check the pack for claims, ingredients and pack format (tub/flow pack). Supplier gender Unisex kept.")

# 9 Lifebuoy Professional Hand Wipes 75 Sheets
item("Bath & Body", "8886467015571", "Lifebuoy Professional Antibacterial Hand Wipes 75 Sheets", LB, "Unisex", "15.99", 5,
     "Wipes", "75", "sheets", "hand-sanitizer", GPC["personal-care"], WIPE_MF,
     [LB, "Unisex", "Bath & Body", "Hand Wipes", "Hand Hygiene", "Professional", "Antibacterial", "Wet Wipes"],
     ("Lifebuoy Professional Antibacterial Hand Wipes 75 Sheets",
      "Shop Lifebuoy Professional Antibacterial Hand Wipes 75 Sheets, alcohol-formulated wet wipes to clean hands at work, in the car or out and about."),
     "Lifebuoy Professional antibacterial hand wipes in a 75-sheet pack – a quick, no-water way to clean your hands wherever the day takes you.",
     "Lifebuoy Professional Antibacterial Hand Wipes 75 Sheets are unisex wet wipes formulated with alcohol to help fight germs on the hands. "
     "Sized between a pocket pack and a bulk tub, the 75-sheet pack is easy to keep in a car door, desk drawer, toolbox or changing bag. "
     "Each wipe is pre-moistened, so you can clean up after lunch on the go, a day in the garden or a shift at work without needing a sink. "
     "The formula also contains glycerin and niacinamide, skin-conditioning ingredients often found in hand care.",
     [inside(("Formula", "pre-moistened wipes formulated with alcohol to help fight germs."),
             ("Skin-conditioning ingredients", "glycerin, niacinamide and tocopheryl acetate (vitamin E) are listed in the ingredients."),
             ("Pack", "75 sheets.")),
      how("Take one wipe and close the pack straight away.",
          "Wipe thoroughly over the palms, backs of the hands and fingertips.",
          "Bin after use – do not flush. Avoid the eyes and broken skin.")],
     [("Brand", LB), ("Product Name", "Professional Antibacterial Hand Wipes"), ("Product Type", "Antibacterial hand wet wipes"),
      ("Pack Size", "75 sheets"), ("Gender", "Unisex"), ("Skin Type", "Hands"),
      ("Format", "Pre-moistened wet wipes"), ("Best For", "Cars, desks, toolboxes and days out, all year round")],
     [("The in-between size", "75 sheets that fit a car door, desk or toolbox."),
      ("Hands clean without a sink", "ideal after eating on the go or a day's work."),
      ("Professional range", "from Lifebuoy's line made for heavy daily use."),
      ("Conditioning touch", "glycerin and niacinamide are in the formula.")],
     [("Are these the same as the 150-sheet pack?", "They are from the same Lifebuoy Professional range in a smaller 75-sheet pack that is easier to carry."),
      ("Can I use them on my face?", "They are made for hands; keep them away from the eyes and do not use on broken or irritated skin."),
      ("Are the wipes flushable?", "No. Please dispose of used wipes in a bin.")],
     "needs-review",
     "Tesco 325420088 'Lifebuoy 75's Hand Wipes Professional': formulated with alcohol, antibacterial, help protect from bacteria, full ingredient list (no EAN). Supplier name + 75 sheets. "
     "NEEDS REVIEW: single retailer source; its ingredient list shows no ethanol despite the alcohol claim – please check the pack. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Liu Jo Divine Poppy Fragrance Mist 200ml
item("Bath & Body", "0810876033060", "Liu Jo Divine Poppy Fragrance Mist 200ml", LJ, "Women", "18.49", 4,
     "Body Mist", "200", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Citrus", "Floral", "Oriental"], "fragrance": ["Citrus", "Floral"]},
     [LJ, "Women", "Bath & Body", "Body Mist", "Fragrance Mist", "Divine Poppy", "Citrus", "Amber"],
     ("Liu Jo Divine Poppy Fragrance Mist 200ml – Women's Citrus Amber Mist",
      "Shop Liu Jo Divine Poppy Fragrance Mist 200ml for women, a bright citrus mist with poppy and patchouli on a warm amber base. Free UK delivery over £40."),
     "A bright yet sensual mist where sparkling bergamot and lemon meet poppy and incense on a warm amber and myrrh base.",
     "Liu Jo Divine Poppy Fragrance Mist 200ml is a women's body mist inspired by the poppy – fragile and delicate, yet fearless and strong. "
     "It opens with a sunny burst of bergamot, lemon and mandarin that feels instantly energising. "
     "The heart brings the poppy itself, wrapped in smoky frankincense and earthy patchouli, giving the freshness a more grown-up, sensual edge. "
     "As it settles, amber, labdanum, myrrh and Peru balsam leave a warm, resinous trail that is lighter than a perfume, so you can spray it over skin, hair and clothes through the day.",
     [notes(("Top", "Bergamot, Lemon, Mandarin"), ("Heart", "Frankincense, Patchouli, Poppy"), ("Base", "Amber, Labdanum, Myrrh, Peru Balsam")),
      how("Spray over the body, through the hair or lightly onto clothing from a short distance.",
          "Reapply during the day for a refresh.",
          "Avoid the eyes and irritated skin. Flammable until dry.")],
     [("Brand", LJ), ("Product Name", "Divine Poppy Fragrance Mist"), ("Product Type", "Body fragrance mist"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Citrus · Floral · Amber"),
      ("Best For", "Daytime wear and evenings out, spring into autumn")],
     [("Fresh with a warm heart", "sparkling citrus that dries down to cosy amber and resins."),
      ("Head-to-toe scent", "made to be sprayed on skin, hair and clothes."),
      ("Lighter than perfume", "a softer veil of fragrance you can top up freely."),
      ("Italian style", "from the Italian fashion house Liu Jo, in a generous 200ml bottle.")],
     [("What does Divine Poppy smell like?", "Bright and energising at first, with zesty bergamot and lemon, then softer and more sensual as poppy, incense and patchouli give way to warm amber and myrrh."),
      ("Can I spray it in my hair?", "Yes. It is designed for the body, hair and clothing – spray from a short distance and avoid the eyes."),
      ("Is it a good gift?", "Yes – a 200ml mist from an Italian fashion brand makes an easy, generous gift for anyone who likes fresh scents with a warm finish.")],
     "done",
     "Notes top bergamot/lemon/tangerine, heart frankincense/patchouli/poppy, base ambergris/labdanum/myrrh/Peru balsam, women, 200ml, body/clothes/hair, lighter than perfume, maker Angelini Beauty Milan = makeup.ie. "
     "Same notes (amber, incense) + ingredients = McCabes Pharmacy; same pyramid = Moodnose; 'fragile and delicate but fearless and strong' + INCI = Superdrug; citrus floral fresh, body/hair/clothing = Cosmetify. "
     "Amber used (makeup.ie says ambergris). Origins (Calabrian/Sicilian/Indonesian) left out per standard. EAN not shown on any page. Supplier gender Women kept.")

write_outputs()
