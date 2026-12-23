import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
CREAM = {"product-form": ["Cream"]}
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c48"

def item(bc, title, gender, qty, size, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price="13.49", cmp=None, qty=qty, form="Hair Colourant", size=size, unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf=CREAM, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SAFETY = ("This is a professional colour: carry out the skin allergy alert test and strand test described in the instructions supplied "
          "with the product before every application, and read and follow all of the pack's safety warnings.")

def perm_how(extra=None):
    steps = ["In a non-metallic bowl, mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide, choosing the developer strength for the lift and coverage you need."]
    if extra: steps.append(extra)
    steps += ["First application on natural hair: apply to the lengths and ends and leave for 20 minutes, then apply to the roots and process for a further 30 minutes (50 minutes in total).",
              "Retouch: apply to the regrowth for 20–25 minutes, then work through the lengths and ends for the final 5–10 minutes.",
              "Emulsify, rinse thoroughly, then shampoo and condition.", SAFETY]
    return how(*steps)

def mixer_how(boost):
    return how(f"Add the mixer to a Revlonissimo Colorsmetique shade to {boost}. Revlon's dosage guide uses more mixer the darker the base – from around 6ml of mixer with 54ml of colour on levels 9–10 up to equal parts (30ml + 30ml) on level 3.",
               "Mix the combined colour with Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer.",
               "Apply and process for 30 minutes, then emulsify, rinse and shampoo.", SAFETY)

CS_SRC = ("Colorsmetique facts: permanent 60ml cream colour; mix 1 colour : 1½ Creme Peroxide = revlonprofessional.com colour charts (mixers, cools/iridescent, brunettes) + Solo Salon Supplies IE; "
          "processing 20+30 = 50 min first application, retouch 20–25 + 5–10 min = brand charts (Solo: 50 / 15–40 min); Creme Peroxide = brand page + Revive Hair Artists UK + eCosmetics. "
          "Formula claims (KER-HA, metal protection) left out: EAN has the 7501 (Mexico) prefix, so the pack may be a Latin-American version – check pack wording/ingredients when photos arrive. "
          "Brand allergy-test wording not found online – generic 'follow pack skin test/strand test instructions' used; professional-use = Revive + Red Label Outlet. ")
MIX_SRC = ("Pure Colors mixer facts: shade list + dosage table (6ml mixer/54ml colour at level 9–10 up to 30/30 at level 3), 1:1½ with Creme Peroxide, 30 min = revlonprofessional.com Colorsmetique mixers colour chart; "
           "shade code/name = Solo Salon Supplies IE shade list (Pure Colours) + supplier name. ")

# ---------------------------------------------------------------- 1 Color Excel Gloss .821 Mushroom
item("8007376054714", "Revlon Revlonissimo Color Excel Gloss 70ml – .821 Mushroom", "Unisex", 5, "70",
     [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel Gloss", "Revlonissimo", "Acid Toner", "Ammonia-Free", "Cool Brown"],
     ("Revlon Color Excel Gloss 70ml .821 Mushroom – Ammonia-Free Acid Toner",
      "Shop Revlon Color Excel Gloss 70ml in .821 Mushroom, an ammonia-free acid toner for cool, earthy tones on levels 8–10. Free UK delivery over £40."),
     "A cool, earthy mushroom toner in a shine-boosting milky cream – ammonia-free, with zero lift.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .821 Mushroom is a unisex, ammonia-free acid toner from Revlon Professional, made for toning, neutralising and glossing without lightening the hair. "
     "Mushroom is a highly pigmented shade that gives natural, cool, earthy reflects and is ideal on bases from level 8 to 10. "
     "It is especially useful for cooling oxidised, brassy brown ends and is one of the range's best shades for natural grey hair. "
     "The acid pH technology helps seal the cuticle and return hair to its natural pH after a technical service, while the milky cream texture boosts shine for an even result from root to tip.",
     [keys(("Acid pH technology", "helps seal the cuticle and rebalance the hair after colouring or lightening."),
           ("Milky cream texture", "spreads easily for even toning and high shine."),
           ("Ammonia-free formula", "deposits tone with zero lift and no root effect.")),
      how("Mix with Color Excel Gloss Energizer 4 vol (1.2%) at the ratio given in the pack instructions.",
          "Apply evenly to the hair as directed by Revlon Professional.",
          "Leave for 5–10 minutes, or up to 20 minutes for more depth.",
          "Rinse thoroughly, then shampoo and condition.", SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss"), ("Shade", ".821 Mushroom (cool, earthy reflects)"),
      ("Product Type", "Ammonia-free acid toner / gloss"), ("Size", "70ml"), ("Gender", "Unisex"),
      ("Developer", "Color Excel Gloss Energizer 4 vol (1.2%)"), ("Best For", "Cooling levels 8–10 and toning natural grey")],
     [("Earthy, cool finish", "a modern mushroom tone that softens warmth without looking flat."),
      ("Fast service", "toning in as little as 5–10 minutes."),
      ("Zero lift, no root line", "refreshes colour gently, so regrowth blends naturally."),
      ("Glass-like shine", "the acid, milky-cream formula leaves hair smooth and glossy.")],
     [("Which hair suits .821 Mushroom best?", "Revlon recommends it for bases from level 8 to 10. It is also highly effective on oxidised brown ends and on natural grey hair."),
      ("Will it lighten or damage my hair?", "No. Color Excel Gloss is an ammonia-free acid toner with zero lift – it deposits tone and shine rather than lightening."),
      ("How long should I leave it on?", "Around 5–10 minutes for a soft tone, or up to 20 minutes if you want a deeper mushroom result.")],
     "done",
     "Color Excel Gloss: first ammonia-free acid toner, zero lift, acid pH cuticle sealing, milky cream, no root effect = revlonprofessional.com Color Excel Gloss blog + Coifferie (ammonia-free, acid technology, tone without lightening, milky cream, 10 min or less). "
     ".821 Mushroom: cool earthy reflects, bases 8–10, highly pigmented, oxidised brown ends, natural grey, 5–10 min / up to 20 = brand blog; shade + 70ml = Red Label Outlet UK + Coifferie. "
     "Gloss Energizer 4 vol 1.2% = brand Energizer page + Coifferie (Red Label: 'Gloss oxidant'). Mixing ratio 1:2 only on Coifferie – pack ratio referenced instead; wet/dry application only on Coifferie – kept general. "
     "EAN 8007376054714 not found online. Red Label lists it 'for women' – supplier gender Unisex kept. Brand allergy-test wording not found – generic pack-instructions line used.")

# ---------------------------------------------------------------- 2 Pure Colors 0.11 Grey
item("7501073186217", "Revlon Revlonissimo Colorsmetique Pure Colors 60ml – 0.11 Grey", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Mixer", "Pure Colors", "Grey"],
     ("Revlon Colorsmetique Pure Colors 60ml 0.11 Grey – Ash Mixer for Women",
      "Shop Revlon Colorsmetique Pure Colors 60ml in 0.11 Grey, a permanent mixer that boosts ash tones and tames warmth. Free UK delivery over £40."),
     "A concentrated grey mixer for building cooler, smokier ash tones into any Colorsmetique shade.",
     "Revlon Revlonissimo Colorsmetique Pure Colors 60ml in 0.11 Grey is a permanent colour mixer for women, designed to be added to Revlonissimo Colorsmetique shades rather than worn alone. "
     "Pure Colors are Revlon's neutralising and boosting shades, and 0.11 Grey intensifies the ash element of a formula to counteract unwanted warmth and push results towards a cooler, more muted finish. "
     "The amount you add depends on the depth of the base, giving colourists fine control over how strong the grey effect becomes. "
     "It is mixed and developed exactly like the rest of the Colorsmetique permanent range.",
     [mixer_how("boost the ash tone and neutralise warmth")],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Pure Colors"), ("Shade", "0.11 Grey (mixer)"),
      ("Product Type", "Permanent colour mixer / booster"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Intensifying ash and neutralising warm tones")],
     [("Colourist's control", "dial the cool, ashy element of a formula up or down."),
      ("Tames warmth", "helps neutralise unwanted gold and orange in the result."),
      ("Works across the range", "mixable with Revlonissimo Colorsmetique shades."),
      ("Clear dosage guide", "Revlon gives set amounts for every base depth.")],
     [("Can 0.11 Grey be used on its own?", "It is a mixer, designed to be added to a Revlonissimo Colorsmetique shade to strengthen its ash tone rather than applied alone."),
      ("How much should I add?", "It depends on the base: Revlon's guide starts at about 6ml of mixer to 54ml of colour on levels 9–10 and rises to equal parts on level 3."),
      ("How is 0.11 Grey different from 0.12 Iridescent Grey?", "0.11 boosts a pure ash/grey effect, while 0.12 combines grey with an iridescent (violet) reflect for a cooler, pearlier finish.")],
     "done",
     CS_SRC + MIX_SRC + "Grey 011 = brand mixer chart ('Grey: 011') + Solo ('0.11 Grey'). EAN 7501073186217 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Pure Colors 0.12 Iridescent Grey
item("7501073186224", "Revlon Revlonissimo Colorsmetique Pure Colors 60ml – 0.12 Iridescent Grey", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Mixer", "Pure Colors", "Iridescent Grey"],
     ("Revlon Colorsmetique Pure Colors 60ml 0.12 Iridescent Grey – Mixer",
      "Shop Revlon Colorsmetique Pure Colors 60ml in 0.12 Iridescent Grey, a permanent mixer for cool, pearly grey reflects. Free UK delivery over £40."),
     "A pearly, iridescent grey mixer that adds cool silvery-violet reflects to Colorsmetique formulas.",
     "Revlon Revlonissimo Colorsmetique Pure Colors 60ml in 0.12 Iridescent Grey is a permanent colour mixer for women that lets colourists fine-tune the coolness of a Revlonissimo Colorsmetique formula. "
     "It pairs a grey (ash) element with an iridescent reflect, so it is a natural choice when a result needs to look cooler and more pearlescent rather than simply darker. "
     "As one of the Pure Colors neutralising and boosting shades, it is dosed by base depth, using less on light blondes and more on deeper bases. "
     "Mix and process it with the standard Colorsmetique Creme Peroxide routine.",
     [mixer_how("add a cool, pearly grey-iridescent reflect")],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Pure Colors"), ("Shade", "0.12 Iridescent Grey (mixer)"),
      ("Product Type", "Permanent colour mixer / booster"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Pearly, cool-toned blondes and silvery results")],
     [("Pearly coolness", "grey plus iridescence for a silvery, polished finish."),
      ("Precise toning", "add just enough to cool a shade without muddying it."),
      ("One mixer, many looks", "combine with any Revlonissimo Colorsmetique tone."),
      ("Salon-standard routine", "same Creme Peroxide ratio as the main range.")],
     [("What does 0.12 Iridescent Grey add to a colour?", "A cool grey tone with an iridescent reflect, helping a formula look more silvery and pearlescent."),
      ("Is it suitable for light blonde bases?", "Yes – on levels 9–10 Revlon's guide uses only a small amount (about 6ml in a 60ml mix), so the effect stays soft."),
      ("Does it need a special developer?", "No. Mix the finished formula with Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer.")],
     "done",
     CS_SRC + MIX_SRC + "Iridescent Grey 012 = brand mixer chart + Solo ('0.12 Iridescent Grey'). 'Iridescent = violet reflect' is Revlon shade-naming convention (iridescent chart) – worded as reflect. EAN 7501073186224 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 4 10.1 Pale Ash Blonde
item("7501073184855", "Revlon Revlonissimo Colorsmetique 60ml – 10.1 Pale Ash Blonde", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Ash Blonde", "Level 10"],
     ("Revlon Colorsmetique 60ml 10.1 Pale Ash Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 10.1 Pale Ash Blonde, a permanent cream colour for a cool, very light ash blonde. Free UK delivery over £40."),
     "A cool, pale ash blonde at the very lightest end of the Colorsmetique range, with long-lasting shine.",
     "Revlon Revlonissimo Colorsmetique 60ml in 10.1 Pale Ash Blonde is a unisex professional permanent hair colour for a cool, airy, very light blonde. "
     "Level 10 is the palest depth in the core range, and the ash (.1) reflect keeps the result clean and cool rather than golden. "
     "It is formulated with treating agents that care for the hair while it colours, for intense, long-lasting shine. "
     "Mix it with Revlonissimo Colorsmetique Creme Peroxide, selecting the developer strength for the lift and result you need.",
     [perm_how()],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "10.1 Pale Ash Blonde (level 10, ash)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Cool, very light ash blonde results")],
     [("Cool, clean blonde", "an ash reflect that keeps very light blondes from turning yellow."),
      ("Lasting shine", "treating agents care for the hair during colouring."),
      ("Clear timings", "Revlon's step-by-step first-application and retouch times."),
      ("Unisex shade", "suits anyone after a cool, pale blonde.")],
     [("Will 10.1 Pale Ash Blonde lift dark hair to level 10?", "Lift depends on the starting colour and the Creme Peroxide strength. Very dark hair may need pre-lightening, so check Revlon's guidance and do a strand test first."),
      ("Is the result cool or warm?", "Cool. The .1 ash reflect is designed to give a pale, clean blonde without golden warmth."),
      ("How long does it take?", "On natural hair, 20 minutes on lengths and ends plus 30 minutes once the roots are applied – 50 minutes in total; retouches take about 30 minutes.")],
     "done",
     CS_SRC + "10.1 Pale Ash Blonde: shade name = Solo shade list + Revive Hair Artists UK (permanent, treating agents, intense long-lasting shine, cool pale ash blonde, mix with Creme Peroxide by result). "
     "Lift needs (pre-lightening) worded as general advice. EAN 7501073184855 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 10.2 Pale Iridescent Blonde
item("7501073184176", "Revlon Revlonissimo Colorsmetique 60ml – 10.2 Pale Iridescent Blonde", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Iridescent Blonde", "Level 10"],
     ("Revlon Colorsmetique 60ml 10.2 Pale Iridescent Blonde – Permanent",
      "Shop Revlon Colorsmetique 60ml in 10.2 Pale Iridescent Blonde, a permanent colour for a pearly, cool, very light blonde. Free UK delivery over £40."),
     "A pearly, iridescent very light blonde that brings a soft, cool shimmer to the palest shades.",
     "Revlon Revlonissimo Colorsmetique 60ml in 10.2 Pale Iridescent Blonde is a professional permanent hair colour for women, from the range's cool, iridescent family. "
     "Sitting at level 10, it delivers a very light blonde with an iridescent (.2) reflect, which gives a pearlescent, cool finish instead of yellow or golden warmth. "
     "Revlon's colour chart lists it as Lightest Iridescent Blonde, the palest of its iridescent blondes, from level 7.2 up to 10.2. "
     "Like the rest of the permanent range, it is mixed with Creme Peroxide and offers up to 100% grey coverage according to Revlon.",
     [perm_how()],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "10.2 Pale (Lightest) Iridescent Blonde (level 10, iridescent)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Pearly, cool very light blondes")],
     [("Pearlescent finish", "an iridescent reflect for a luminous, cool blonde."),
      ("Lightest of the iridescents", "the top of Revlon's 7.2–10.2 iridescent blonde scale."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for the permanent shades."),
      ("Professional results", "a precise, chart-based timing for first colour and retouch.")],
     [("What is the difference between 10.1 and 10.2?", "Both are level 10. 10.1 has an ash reflect for a clean, cool blonde, while 10.2 has an iridescent reflect for a softer, pearly finish."),
      ("Does 10.2 cover grey?", "Revlon states up to 100% grey coverage for its Colorsmetique permanent shades; very resistant grey may need a professional consultation."),
      ("Can I use it to tone pre-lightened hair?", "It is a permanent, oxidative colour rather than a toner. Follow Revlon's professional guidance on developer choice before using it on lightened hair.")],
     "done",
     CS_SRC + "10.2: 'Pale Iridescent Blonde' = Solo + supplier name; brand iridescent chart lists 10.2 as 'Lightest Iridescent Blonde' with 7.2/8.2/9.2/10.2 iridescent blondes; permanent up to 100% grey = brand charts. EAN 7501073184176 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 6 1212MN Iridescent Grey (Intense Blondes)
item("7501015904817", "Revlon Revlonissimo Colorsmetique Intense Blondes 60ml – 1212MN Iridescent Grey", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Intense Blondes", "High Lift", "Iridescent Grey"],
     ("Revlon Colorsmetique Intense Blondes 60ml 1212MN Iridescent Grey",
      "Shop Revlon Colorsmetique Intense Blondes 60ml in 1212MN Iridescent Grey, a high-lift colour for icy, cool blondes. Free UK delivery over £40."),
     "A high-lift Intense Blonde with an iridescent grey tone for icy, cool blonde results in one step.",
     "Revlon Revlonissimo Colorsmetique Intense Blondes 60ml in 1212MN Iridescent Grey is a professional permanent colour for women, designed to lift and tone at the same time. "
     "The Intense Blondes are Revlon's high-lift shades, and 1212MN combines an iridescent grey reflect with an MN (natural) base for a cool, controlled blonde that stays clear of yellow. "
     "Unlike the core shades, the Intense Blondes use a higher developer ratio – 1 part colour to 3 parts Creme Peroxide – with a longer processing time. "
     "It is part of Revlon's cool, iridescent family of Colorsmetique shades.",
     [how("In a non-metallic bowl, mix 1 part colour with 3 parts Revlonissimo Colorsmetique Creme Peroxide (Revlon's Intense Blondes ratio).",
          "Apply to the hair as directed in the Revlon Professional instructions.",
          "Process for 40–60 minutes in total, checking the lift as you go.",
          "Emulsify, rinse thoroughly, then shampoo and condition.", SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Intense Blondes"), ("Shade", "1212MN Iridescent Grey"),
      ("Product Type", "High-lift permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:3 with Creme Peroxide"), ("Processing", "40–60 minutes"), ("Best For", "Lifting and cooling natural blonde bases in one step")],
     [("Lift and tone together", "a high-lift shade that lightens and cools in one service."),
      ("Icy, iridescent grey", "a cool reflect for modern, silvery blondes."),
      ("Natural MN base", "helps keep the result balanced rather than overly blue or violet."),
      ("Fewer steps", "an alternative to bleaching and toning for suitable natural bases.")],
     [("How is an Intense Blonde different from a normal Colorsmetique shade?", "It is a high-lift shade, mixed at 1 part colour to 3 parts Creme Peroxide (rather than 1 to 1½) and processed for 40–60 minutes."),
      ("What does 1212MN look like?", "A cool, iridescent grey blonde – icy and silvery rather than golden."),
      ("Will it lift very dark hair to blonde?", "High-lift colours work best on lighter natural bases. Very dark or previously coloured hair may need lightening first, so do a strand test and follow Revlon's professional guidance.")],
     "done",
     CS_SRC + "1212MN: 'MN Iridescent Grey Intense Blonde' = brand cools/iridescent colour chart + Solo shade list (Intense Blondes, '1212MN Iridescent Grey'); Intense Blondes 1 colour : 3 Creme Peroxide + 40–60 min = brand chart; "
     "brand Creme Peroxide page lists 1212MN in the 1:3 group (wording there reversed: 'developer to colour') – chart wording used. MN = natural base is Revlon code convention (MN in brand names) – flag if wrong. "
     "Lift levels not stated by sources – kept general. EAN 7501015904817 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 33.20 Intense Dark Burgundy
item("7501073184411", "Revlon Revlonissimo Colorsmetique 60ml – 33.20 Intense Dark Burgundy", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Burgundy", "Red Hair Colour"],
     ("Revlon Colorsmetique 60ml 33.20 Intense Dark Burgundy – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 33.20 Intense Dark Burgundy, a permanent colour for deep, rich wine-violet tones. Free UK delivery over £40."),
     "A deep, intense burgundy with rich violet-wine reflects on a dark brown base.",
     "Revlon Revlonissimo Colorsmetique 60ml in 33.20 Intense Dark Burgundy is a professional permanent hair colour for women who want a bold yet sophisticated dark red-violet. "
     "The doubled 33 depth intensifies the dark base, while the .20 reflect brings in burgundy – a rich, wine-like violet tone that reads deep indoors and glows in daylight. "
     "Revlon's burgundy shades are designed for vibrant, classy mauve reflects, and the permanent range offers up to 100% grey coverage. "
     "Mix it with Creme Peroxide and follow the standard Colorsmetique timings.",
     [perm_how()],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "33.20 Intense Dark Burgundy"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Rich, dark burgundy and wine shades")],
     [("Deep wine colour", "a dark, intense burgundy that looks rich rather than brassy."),
      ("Sophisticated reflects", "violet-mauve tones give a polished, grown-up red."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for the permanent range."),
      ("Ideal for autumn and winter", "a seasonal favourite for a dramatic colour change.")],
     [("Is 33.20 more red or more purple?", "It is a burgundy – a red-violet wine tone on a dark base, with violet-mauve reflects rather than a bright, orange-based red."),
      ("Will it show on very dark hair?", "On a similar dark base it adds rich burgundy reflects; on lighter hair the effect is stronger and more visible. A strand test shows the result first."),
      ("Can I go back to brown afterwards?", "It is a permanent colour, so it grows out rather than washing out. Talk to a colourist about corrective options before switching to a lighter or cooler brown.")],
     "done",
     CS_SRC + "33.20 Intense Dark Burgundy: shade name = Solo shade list + Welzo listing title (search result; page rate-limited); burgundy range = brand burgundies page (violet/burgundy, mauve reflects, up to 100% grey) – C5 molecule claim left out as brand-only. "
     "'Glows in daylight' / seasonal wording is general styling copy. EAN 7501073184411 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 4.3 Medium Golden Brown
item("7501073185869", "Revlon Revlonissimo Colorsmetique 60ml – 4.3 Medium Golden Brown", "Women", 4, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Golden Brown", "Level 4"],
     ("Revlon Colorsmetique 60ml 4.3 Medium Golden Brown – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 4.3 Medium Golden Brown, a permanent colour for warm, golden brunette tones in one step. Free UK delivery over £40."),
     "A warm, glowing medium brown with a golden reflect for rich, sunlit brunette colour.",
     "Revlon Revlonissimo Colorsmetique 60ml in 4.3 Medium Golden Brown is a professional permanent hair colour for women, giving a level 4 medium brown warmed with a golden (.3) reflect. "
     "It suits brunettes who want depth with a soft, honeyed glow rather than a flat or ashy finish, and it provides even coverage from root to tip. "
     "The conditioning cream formula leaves hair feeling cared for after colouring. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide and follow Revlon's first-application or retouch timings.",
     [perm_how()],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "4.3 Medium Golden Brown (level 4, golden)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Warm, golden brunette colour")],
     [("Golden warmth", "a honeyed reflect that brightens a medium brown base."),
      ("Even coverage", "consistent colour from roots to ends."),
      ("Conditioning formula", "leaves hair feeling soft after colouring."),
      ("Flattering everyday brunette", "rich enough to impress, natural enough to wear daily.")],
     [("Is 4.3 a warm or cool brown?", "Warm. The .3 golden reflect gives a sunny, honey-toned medium brown."),
      ("Will it cover grey?", "Revlon states up to 100% grey coverage for its Colorsmetique permanent shades; for a high percentage of grey a colourist may advise a High Coverage shade."),
      ("Can I use it on dark brown hair?", "On hair darker than level 4 the colour will mainly add golden reflects rather than visibly lighten. Choose the developer strength according to Revlon's guidance and strand test first.")],
     "done",
     CS_SRC + "4.3 Medium Golden Brown: shade name = Solo + Red Label Outlet UK (permanent 60ml, warm golden tones, even coverage, conditioning; INCI listed) + Revive (search) + Galaxus IT ('43 medium brown gold'); "
     "High Coverage option = brand charts. EAN 7501073185869 not found online. Supplier stock 47, qty 4. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 4.41
item("7501073184688", "Revlon Revlonissimo Colorsmetique 60ml – 4.41 Medium Chestnut Ash Brown", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Chestnut Brown", "Level 4"],
     ("Revlon Colorsmetique 60ml 4.41 Medium Chestnut Ash Brown – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 4.41 Medium Chestnut Ash Brown, a permanent colour for a rich, softly ashy chestnut. Free UK delivery over £40."),
     "A rich chestnut brunette softened with a touch of ash for a balanced, natural-looking warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 4.41 is a professional permanent hair colour for women, listed by Revlon as Medium Chestnut Ash Brown and by some retailers as Deep Chestnut Medium Brown. "
     "It combines a level 4 medium brown with a chestnut (.4) reflect, then tempers it with ash (.1), so the warmth looks rich and natural rather than coppery. "
     "It belongs to Revlon's brunette colour family and, like the rest of the permanent range, offers up to 100% grey coverage. "
     "Mix with Creme Peroxide and follow the standard Colorsmetique timings for first colour or retouch.",
     [perm_how()],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "4.41 Medium Chestnut Ash Brown"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Natural-looking chestnut brunettes")],
     [("Balanced chestnut", "warm chestnut kept in check by a soft ash reflect."),
      ("Natural depth", "a level 4 brown that suits everyday, polished brunette looks."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for permanent shades."),
      ("Professional timings", "clear guidance for first application and retouch.")],
     [("Will 4.41 look coppery?", "No – the ash (.1) secondary reflect softens the chestnut warmth, giving a richer, more natural brown than a pure copper shade."),
      ("Is this the same as 'Deep Chestnut Medium Brown'?", "Yes. Shade 4.41 appears under slightly different names; Revlon's brunette colour chart calls it Medium Chestnut Ash Brown."),
      ("How long does a retouch take?", "Apply to the regrowth for 20–25 minutes, then work through the lengths and ends for the last 5–10 minutes – about 30 minutes in total.")],
     "done",
     CS_SRC + "4.41: brand brunettes colour chart = 'Medium Chestnut Ash Brown' (code from image filename); Solo = '4.41 Dark Chestnut Medium Brown'; supplier = 'Deep Chestnut Medium Brown' – title uses brand name, supplier name in FAQ. Up to 100% grey = brand charts. "
     "EAN 7501073184688 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 Pure Colors 400 Orange
item("7501015911990", "Revlon Revlonissimo Colorsmetique Pure Colors 60ml – 400 Orange", "Women", 5, "60",
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Mixer", "Pure Colors", "Orange"],
     ("Revlon Colorsmetique Pure Colors 60ml 400 Orange – Colour Mixer",
      "Shop Revlon Colorsmetique Pure Colors 60ml in 400 Orange, a permanent mixer that boosts copper and orange warmth. Free UK delivery over £40."),
     "A vivid orange booster for adding fiery copper energy to Colorsmetique formulas.",
     "Revlon Revlonissimo Colorsmetique Pure Colors 60ml in 400 Orange is a permanent colour mixer for women, used to intensify the orange and copper element of a Revlonissimo Colorsmetique formula. "
     "As part of the Pure Colors range of neutralising and boosting shades, it lets colourists push coppers brighter, warm up a result or rebalance a formula that has become too cool or ashy. "
     "The dose is set by the depth of the base shade, so the boost can be subtle on light blondes or strong on deep brunettes. "
     "It is mixed with Creme Peroxide just like the rest of the permanent range.",
     [mixer_how("intensify copper and orange warmth")],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Pure Colors"), ("Shade", "400 Orange (mixer)"),
      ("Product Type", "Permanent colour mixer / booster"), ("Size", "60ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Boosting coppers and adding warmth")],
     [("Brighter coppers", "boosts orange-copper intensity in a formula."),
      ("Warmth on demand", "counteracts results that have turned too ashy."),
      ("Tailored dosage", "Revlon's guide sets the amount for each base level."),
      ("Fully compatible", "designed to mix with Revlonissimo Colorsmetique shades.")],
     [("Can 400 Orange be applied on its own?", "It is designed as a mixer to add to Revlonissimo Colorsmetique shades rather than as a stand-alone colour."),
      ("When would a colourist use it?", "To strengthen a copper or orange result, or to warm up and balance a formula that is too cool."),
      ("How much should be added?", "Revlon's guide ranges from about 6ml in a 60ml mix on levels 9–10 to equal parts on level 3.")],
     "needs-review",
     "NEEDS REVIEW: supplier name gives only '400' – shade identified as Pure Colors 400 Orange from brand mixer chart ('Orange: 400') + Solo ('400 Orange, Pure Colours'); confirm on pack when photos arrive. "
     + CS_SRC + MIX_SRC + "EAN 7501015911990 not found online. Supplier gender Women kept.")

write_outputs(OUT)
