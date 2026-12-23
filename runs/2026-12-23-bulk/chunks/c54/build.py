import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
CREAM = {"product-form": ["Cream"]}
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c54"
FREE = " Free UK delivery over £40."

def item(bc, shade, gender, qty, tags, seo_t, seo_d, hook, opening, specs_extra, love, faqs, status, note, extra_step=None):
    title = f"Revlon Revlonissimo Colorsmetique 60ml – {shade}"
    specs = [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", specs_extra[0]),
             ("Product Type", "Permanent cream hair colour"), ("Size", "60ml / 2 fl oz"), ("Gender", gender),
             ("Mixing Ratio", "1 part colour : 1½ parts Creme Peroxide"), ("Best For", specs_extra[1])]
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price="13.49", cmp=None, qty=qty, form="Hair Colourant", size="60", unit="ml", gpc=GPC["hair-care"],
        tags=[RV, gender, "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour"] + tags,
        seo=(seo_t, seo_d + FREE), mf=CREAM,
        desc=std_body(hook, opening, [how_to(extra_step)], specs, love, faqs), status=status, note=note + AW)

def how_to(extra=None):
    steps = ["Using a non-metallic bowl and brush, combine 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide; pick the developer volume to suit the lift and grey coverage required."]
    if extra: steps.append(extra)
    steps += ["Natural (uncoloured) hair: apply to mid-lengths and ends first and leave for 20 minutes, then apply to the root area and develop for another 30 minutes – 50 minutes in total.",
              "Regrowth touch-ups: apply to the new growth for 20–25 minutes, then comb through to the lengths for the last 5–10 minutes if they need refreshing.",
              "Add a little warm water and massage to emulsify, rinse until the water runs clear, then shampoo and condition.",
              "Before every use, carry out the skin allergy alert test and strand test explained in the enclosed instructions and follow all safety warnings on the pack."]
    return ("How to Use", ul(steps))

CS_SRC = ("Colorsmetique facts: permanent 60ml cream colour, mix 1 : 1½ Creme Peroxide, first application 50 min / retouch times = Solo Salon Supplies IE (1 + 1.5, 50 min, retouch 15–40 min) + revlonprofessional.com colour charts as used by worker c48 (20+30 / 20–25 + 5–10 min); "
          "up to 100% grey coverage = revlonprofessional.com reds page + brand charts. Formula claims (KER-HA, hyaluronic acid, metal protection seen on Red Label Outlet / Welzo) left out: 7501 (Mexico) EAN prefix may be a Latin-American pack – check pack wording when photos arrive. "
          "Allergy wording kept general (Red Label Outlet: skin allergy test 48 h before colouring, per leaflet). ")

# 1 ---------------------------------------------------------------- 5.3 Light Golden Brown
item("7501073184183", "5.3 Light Golden Brown", "Women", 5, ["Golden Brown", "Level 5"],
     "Revlon Colorsmetique 60ml 5.3 Light Golden Brown – Permanent Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 5.3 Light Golden Brown, a permanent cream colour for a warm, sunlit light brown.",
     "A warm, honeyed light brown with a golden glow that catches the light.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.3 Light Golden Brown is a salon-grade permanent cream hair colour for women from Revlon Professional. "
     "Level 5 gives a light brown depth, while the .3 golden reflect adds warmth so the finish looks rich and luminous rather than flat. "
     "It is a flattering choice for brunettes who want to brighten their natural shade or soften cool, dull tones, and the Colorsmetique range can cover up to 100% grey. "
     "It is mixed with Revlonissimo Colorsmetique Creme Peroxide, so the developer strength can be matched to the result you are aiming for.",
     ("5.3 Light Golden Brown (level 5, golden reflect)", "Warm, glowing light brown results"),
     [("Sunny warmth", "the golden reflect lifts a light brown base with a soft, honeyed glow."),
      ("Permanent results", "a cream colour built to last wash after wash, with grey coverage of up to 100%."),
      ("Colourist favourite", "part of Revlon Professional's Revlonissimo Colorsmetique salon range."),
      ("Easy to tailor", "choose the Creme Peroxide strength for the lift or coverage you need.")],
     [("Will 5.3 look orange?", "It is designed as a golden light brown – warm but not coppery. The final result depends on your starting colour, so a strand test is the best way to preview it."),
      ("Can it cover grey hair?", "Yes. Revlonissimo Colorsmetique shades offer up to 100% grey coverage when mixed and processed as the brand directs."),
      ("Is 5.3 lighter or darker than my natural brown?", "Level 5 is a light brown. If your hair is a medium or dark brown, it may need a higher-volume Creme Peroxide to lift to this depth – check the instructions first.")],
     "done",
     CS_SRC + "5.3 Light Golden Brown: shade name = Solo shade list + Red Label Outlet UK listing ('5 3 Light Golden Brown 60ml') + Promofarma ('53 Light Golden Brown 60ml'). EAN 7501073184183 not found online. Supplier gender Women kept.")

# 2 ---------------------------------------------------------------- 5.5 Light Mahogany Brown
item("7501073184671", "5.5 Light Mahogany Brown", "Unisex", 5, ["Mahogany", "Level 5"],
     "Revlon Colorsmetique 60ml 5.5 Light Mahogany Brown – Permanent Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 5.5 Light Mahogany Brown, a permanent cream colour for a rich, red-violet brown.",
     "A deep, wine-tinted light brown with an elegant mahogany richness.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.5 Light Mahogany Brown is a unisex professional permanent hair colour that gives a light brown base a sophisticated mahogany reflect. "
     "Mahogany sits between red and violet, so this shade reads as a polished, berry-tinged brunette that shows its colour most in daylight. "
     "Revlon places it in its Colorsmetique reds family, which is designed to deliver anything from full grey coverage – up to 100% – to vivid results. "
     "Mix it with Revlonissimo Colorsmetique Creme Peroxide at the developer strength that suits the hair you are colouring.",
     ("5.5 Light Mahogany Brown (level 5, mahogany reflect)", "Rich, red-violet brunette tones"),
     [("Refined colour", "a mahogany reflect that adds depth and richness without turning bright red."),
      ("Light-catching", "the red-violet tone glows in sunlight and looks deeper indoors."),
      ("Grey coverage", "from Revlon's reds family, made to cover up to 100% grey."),
      ("For everyone", "a unisex shade for anyone wanting a richer brown.")],
     [("What is the difference between mahogany and red?", "Mahogany is a red-violet tone, giving a deeper, wine-like brown; a pure red reflect looks brighter and warmer."),
      ("Which reds family does 5.5 belong to?", "Revlon lists 5.5 Light Mahogany Brown among its Revlonissimo Colorsmetique reds, alongside shades such as 4.5 Medium Mahogany Brown."),
      ("Will it fade quickly?", "It is a permanent colour, so it grows out rather than washing out. Red-family tones can soften over time, so colour-care shampoo helps keep them rich.")],
     "done",
     CS_SRC + "5.5 Light Mahogany Brown: shade name = revlonprofessional.com Colorsmetique reds page (5.5 Light Mahogany Brown, with 4.5) + Solo shade list. EAN 7501073184671 not found online. Supplier gender Unisex kept.")

# 3 ---------------------------------------------------------------- 5SN Light Brown
item("7501073184619", "5SN Light Brown", "Unisex", 5, ["Natural Brown", "Level 5", "SN Shades"],
     "Revlon Colorsmetique 60ml 5SN Light Brown – Permanent Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 5SN Light Brown, a permanent cream colour for a soft, natural light brown.",
     "An easy-going, natural-looking light brown for understated, everyday colour.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5SN Light Brown is a unisex professional permanent hair colour that delivers a level 5 light brown from the SN group of Colorsmetique shades. "
     "It is aimed at clients who want believable, natural-looking brunette colour rather than an obvious warm or cool reflect. "
     "Like the rest of the permanent range, it is mixed with Revlonissimo Colorsmetique Creme Peroxide and processed on a timed routine for an even result from root to tip. "
     "Choose the developer volume for the lift and coverage you require.",
     ("5SN Light Brown (level 5)", "Natural-looking light brown colour"),
     [("Natural finish", "a light brown designed to look like your own colour, only fresher."),
      ("Professional range", "from Revlon Professional's Revlonissimo Colorsmetique line."),
      ("Clear routine", "simple 1:1½ mix and step-by-step timings."),
      ("Unisex shade", "a subtle brown that suits anyone.")],
     [("What does SN stand for?", "Retailer shade lists group 5SN under Revlon's 'Super Naturals' – shades meant for a natural-looking result. Check the pack for the brand's own description."),
      ("Is 5SN the same as shade 5?", "It is the same depth (level 5 light brown) but belongs to the separate SN group, so the tone may differ slightly from the standard 5."),
      ("Which developer should I use?", "Revlonissimo Colorsmetique Creme Peroxide, mixed 1 part colour to 1½ parts developer, in the volume that suits the lift and coverage needed.")],
     "needs-review",
     "NEEDS REVIEW: '5SN Super Naturals Light Brown' found only on Solo Salon Supplies IE shade list (plus supplier name '5SN Light Brown'); no second retailer/brand listing or EAN match found – SN meaning kept as retailer wording, tone described generally. "
     + CS_SRC + "EAN 7501073184619 not found online. Supplier gender Unisex kept.")

# 4 ---------------------------------------------------------------- 6.41 Dark Chestnut Blonde
item("7501073184763", "6.41 Dark Chestnut Blonde", "Unisex", 5, ["Chestnut", "Level 6", "Brunettes"],
     "Revlon Colorsmetique 60ml 6.41 Dark Chestnut Blonde – Permanent Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6.41 Dark Chestnut Blonde, a permanent colour for a soft chestnut dark blonde.",
     "A cosy chestnut dark blonde where gentle copper warmth is softened by a cool ash note.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.41 Dark Chestnut Blonde is a unisex salon permanent hair colour from Revlon's Colorsmetique brunettes family. "
     "The level 6 base gives a dark blonde depth, the primary .4 copper reflect brings a chestnut warmth, and the secondary .1 ash tempers it so the result stays natural and wearable rather than brassy. "
     "It is a versatile shade for anyone moving between light brown and dark blonde, with grey coverage of up to 100% across the range. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide at the strength your hair needs.",
     ("6.41 Dark Chestnut Blonde (level 6, copper-ash reflect)", "Soft, natural chestnut warmth"),
     [("Balanced warmth", "copper for richness, ash to keep it soft and natural."),
      ("Brunette-friendly", "part of Revlon's dedicated Colorsmetique brunettes shades."),
      ("Lasting colour", "a permanent cream colour with up to 100% grey coverage."),
      ("Year-round shade", "a warm, low-maintenance tone that flatters most complexions.")],
     [("Is 6.41 a blonde or a brown?", "Level 6 is a dark blonde – the depth just above light brown – so it reads as a light, chestnut-tinted brunette on many people."),
      ("Why does it have two numbers after the point?", "The first (.4) is the main copper reflect and the second (.1) is a softer ash secondary tone that keeps the chestnut from looking too warm."),
      ("Will it cover grey?", "Yes – Revlonissimo Colorsmetique shades can cover up to 100% grey when mixed and timed as directed.")],
     "done",
     CS_SRC + "6.41 Dark Chestnut Blonde: shade name = Solo shade list + Red Label Outlet UK ('6 41 Dark Chestnut Blonde 60ml'); listed in revlonprofessional.com brunettes PDF (6.41). Reflect reading (.4 copper / .1 ash) = Revlon numbering convention (c48 4.41 'Chestnut Ash'). EAN 7501073184763 not found online. Supplier gender Unisex kept.")

# 5 ---------------------------------------------------------------- 6.34 Dark Coppery Gold Blonde
item("7501073184275", "6.34 Dark Coppery Gold Blonde", "Unisex", 5, ["Golden Copper", "Level 6"],
     "Revlon Colorsmetique 60ml 6.34 Dark Coppery Gold Blonde – Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6.34 Dark Coppery Gold Blonde, a permanent colour for a warm, golden-copper glow.",
     "A radiant dark blonde that blends burnished gold with a hint of copper spice.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.34 Dark Coppery Gold Blonde is a unisex professional permanent hair colour that pairs a level 6 dark blonde base with a golden primary reflect and a copper secondary reflect. "
     "Gold leads, giving a bright, sun-warmed finish, while the touch of copper adds depth so the colour looks rich, almost amber, in natural light. "
     "It is ideal for warming up mousy dark blonde or light brown hair, and the Colorsmetique range is designed to cover up to 100% grey. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide at your chosen volume.",
     ("6.34 Dark Coppery Gold Blonde (level 6, gold-copper reflect)", "Warm, golden-copper dark blonde"),
     [("Golden radiance", "gold-led warmth that brightens dull, mousy tones."),
      ("Copper depth", "a secondary copper note gives a richer, amber-like finish."),
      ("Grey coverage", "covers up to 100% grey as part of the permanent range."),
      ("Autumn-ready", "a cosy shade that suits the season – and stays flattering all year.")],
     [("Is 6.34 more gold or more copper?", "More gold. The first digit after the point (.3) is the main golden reflect; the .4 copper is secondary, adding depth rather than turning the hair red."),
      ("Will it suit fair skin?", "Golden-copper blondes often flatter warm and neutral skin tones; if you have very cool, pink undertones, a strand test will help you judge the result."),
      ("Can I use it on previously coloured hair?", "Yes, on the regrowth, using the retouch timings, and refreshing the lengths only in the final minutes. Permanent colour cannot lighten previous artificial colour.")],
     "done",
     CS_SRC + "6.34 Dark Coppery Gold Blonde: shade name = Solo shade list + Red Label Outlet UK ('6 34 Dark Coppery Gold Blonde 60ml'). Note: Red Label also has a '6 34 Dark Hazel Blonde' listing and Promofarma/Shop-Apotheke list a 'High Coverage 6.34' – supplier name used; check pack for HC wording when photos arrive. EAN 7501073184275 not found online. Supplier gender Unisex kept.")

# 6 ---------------------------------------------------------------- 6.46 Dark Red Copper Blonde
item("7501073183957", "6.46 Dark Red Copper Blonde", "Unisex", 5, ["Copper Red", "Level 6"],
     "Revlon Colorsmetique 60ml 6.46 Dark Red Copper Blonde – Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6.46 Dark Red Copper Blonde, a permanent colour for a fiery, copper-red finish.",
     "A bold, fiery dark blonde where vivid copper meets a vibrant red undertone.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.46 Dark Red Copper Blonde is a unisex salon permanent hair colour for anyone after a confident copper-red look. "
     "On a level 6 dark blonde base, the .4 copper reflect leads and the .6 red reflect intensifies it, creating a lively, autumn-leaf shade that stands out in every light. "
     "It is a statement colour for warm redheads or brunettes ready to switch to copper, with permanent coverage of up to 100% grey across the Colorsmetique range. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide at the volume your hair needs.",
     ("6.46 Dark Red Copper Blonde (level 6, copper-red reflect)", "Vivid, statement copper-red hair"),
     [("Head-turning colour", "a vivid copper with red energy for a striking result."),
      ("Rich, even tone", "a cream formula that spreads easily for consistent coverage."),
      ("Permanent wear", "grows out rather than washing out, with up to 100% grey coverage."),
      ("Seasonal statement", "a natural fit for autumn and winter looks.")],
     [("How red will 6.46 look?", "It is copper-led with a red secondary reflect, so it looks like a bright copper-red rather than a cherry or burgundy red."),
      ("Will it show up on dark brown hair?", "On hair darker than level 6, the shade may need a higher-volume Creme Peroxide or pre-lightening to show fully – check the instructions and do a strand test."),
      ("How can I keep copper-red vibrant?", "Wash with a colour-safe shampoo, use cooler water and protect hair from strong sun, as red and copper tones can soften over time.")],
     "done",
     CS_SRC + "6.46 Dark Red Copper Blonde: shade name = Solo shade list + Red Label Outlet UK ('6 46 Dark Red Copper Blonde 60ml') + Galaxus CH ('646 dark blonde copper red'). EAN 7501073183957 not found online. Supplier gender Unisex kept.")

# 7 ---------------------------------------------------------------- 6.65 Dark Red Mahogany Blonde
item("7501073184480", "6.65 Dark Red Mahogany Blonde", "Unisex", 5, ["Red Mahogany", "Level 6", "Reds"],
     "Revlon Colorsmetique 60ml 6.65 Dark Red Mahogany Blonde – Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6.65 Dark Red Mahogany Blonde, a permanent colour for a deep, ruby-toned red.",
     "A deep, jewel-toned red with the plush, berry depth of mahogany.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.65 Dark Red Mahogany Blonde is a unisex professional permanent hair colour from Revlon's Colorsmetique reds collection. "
     "A level 6 dark blonde base carries an intense .6 red reflect, deepened by a .5 mahogany secondary tone, for a rich, ruby-like red that looks luxurious rather than bright orange. "
     "Revlon designs its reds to go from up to 100% grey coverage to vivid, eye-catching results. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide at the developer strength that suits the base you are working on.",
     ("6.65 Dark Red Mahogany Blonde (level 6, red-mahogany reflect)", "Deep, jewel-toned reds"),
     [("Jewel-toned richness", "red-led with mahogany depth for a ruby-like finish."),
      ("Vivid yet wearable", "intense enough to stand out, deep enough to stay sophisticated."),
      ("From Revlon's reds", "a colour family made for vivid results and up to 100% grey coverage."),
      ("Party-season pick", "a festive red that works beautifully through winter.")],
     [("Is this the same as 'Dark Mahogany Red Blonde'?", "Yes – retailers and suppliers sometimes list 6.65 as Dark Mahogany Red Blonde; Revlon's own reds page calls it Dark Red Mahogany Blonde."),
      ("Will it look purple?", "The main reflect is red, with mahogany (a red-violet) as a secondary tone, so it reads as a deep ruby red rather than purple."),
      ("Does it cover grey?", "Yes. Revlon's Colorsmetique reds are designed to cover up to 100% grey when used as directed.")],
     "done",
     CS_SRC + "6.65: brand reds page = 'Dark Red Mahogany Blonde' (code from image filename '665'); Red Label Outlet UK = '6 65 Dark Mahogany Red Blonde 60ml' (= supplier name); Galaxus IT '665 dark blonde red mahogany'; Superdrug lists 60ml 6.65. Title uses brand name, supplier name in FAQ. EAN 7501073184480 not found online. Supplier gender Unisex kept.")

# 8 ---------------------------------------------------------------- 6.7MN Dark Blonde
item("7501015912003", "6.7MN Dark Blonde", "Unisex", 5, ["Dark Blonde", "Level 6", "MN Shades"],
     "Revlon Colorsmetique 60ml 6.7MN Dark Blonde – Permanent Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6.7MN Dark Blonde, a professional permanent cream colour from the MN shade group.",
     "A dark blonde from Colorsmetique's MN shades, made for a controlled, even result.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.7MN Dark Blonde is a unisex professional permanent hair colour at level 6, the dark blonde depth of the range. "
     "It belongs to Revlon's MN group of Colorsmetique naturals, which the brand lists alongside 4.7 MN, 8.7 MN and 1200 MN. "
     "Colourists use it when they want a dark blonde result with the tone held in check, and it is mixed and processed with the same Creme Peroxide routine as the rest of the permanent range. "
     "Select the developer volume for the lift and coverage required.",
     ("6.7MN Dark Blonde (level 6, MN shade)", "Controlled, even dark blonde results"),
     [("Professional control", "an MN shade for colourists who want a measured, even dark blonde."),
      ("Part of a family", "sits with 4.7 MN and 8.7 MN, so it is easy to build a formula across depths."),
      ("Familiar routine", "the standard 1:1½ Colorsmetique mix and timings."),
      ("Unisex shade", "suitable for anyone after a dark blonde.")],
     [("What does MN mean?", "Some retailers describe 6.7 as 'Maximum Neutralisation'. Revlon lists it among its Colorsmetique naturals as 6.7 MN; check the pack leaflet for the brand's description."),
      ("Which other MN shades are there?", "Revlon's naturals chart also lists 4.7 MN, 8.7 MN and 1200 MN."),
      ("How is it mixed?", "Combine 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide, choosing the volume for the lift you need.")],
     "needs-review",
     "NEEDS REVIEW: shade 6.7 MN confirmed by EAN match on Welzo (GTIN 7501015912003, '6.7 MN 60ml') + revlonprofessional.com naturals PDF (6.7 MN with 4.7 MN, 8.7 MN, 1200 MN); 'MN = Maximum Neutralisation' only on Solo shade list ('6.7 Maximum Neutralisation') – kept as retailer wording, tone described generally; 'Dark Blonde' = supplier name. "
     + CS_SRC + "Welzo lists it 'for women' – supplier gender Unisex kept.")

# 9 ---------------------------------------------------------------- 6SN Dark Blonde
item("7501073184626", "6SN Dark Blonde", "Unisex", 1, ["Natural Blonde", "Level 6", "SN Shades"],
     "Revlon Colorsmetique 60ml 6SN Dark Blonde – Permanent Hair Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 6SN Dark Blonde, a permanent cream colour for a soft, natural dark blonde.",
     "A believable, softly natural dark blonde that looks like your own colour, refreshed.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6SN Dark Blonde is a unisex salon permanent hair colour at level 6 from the SN group of Colorsmetique shades. "
     "It suits anyone who wants to deepen, refresh or blend their natural dark blonde without an obvious golden, copper or ash reflect. "
     "Mixed with Revlonissimo Colorsmetique Creme Peroxide, it can also blend grey into a natural-looking finish, as the permanent range covers up to 100% grey. "
     "Choose the developer strength that matches the lift and coverage you need.",
     ("6SN Dark Blonde (level 6)", "Natural-looking dark blonde and grey blending"),
     [("Understated colour", "a natural dark blonde for subtle, everyday results."),
      ("Grey coverage", "part of a permanent range that covers up to 100% grey."),
      ("Salon heritage", "from Revlon Professional's Revlonissimo Colorsmetique line."),
      ("Simple to use", "one mixing ratio and clear step-by-step timings.")],
     [("Is 6SN a blonde or light brown?", "Level 6 is a dark blonde – the shade between light brown and medium blonde – giving a soft, natural-looking result."),
      ("What does SN mean?", "Retailer shade lists group 6SN under 'Super Naturals', meaning shades intended to look natural; the pack leaflet gives Revlon's own description."),
      ("Can I use it on my roots only?", "Yes. Use the retouch timing: apply to the regrowth for 20–25 minutes and only comb through the lengths for the final 5–10 minutes if needed.")],
     "done",
     CS_SRC + "6SN Dark Blonde: shade name = Solo shade list ('6SN Super Naturals Dark Blonde') + Red Label Outlet UK ('6SN Dark Blonde 60ml'). 'Super Naturals' wording only on Solo – kept as retailer wording. EAN 7501073184626 not found online. Supplier gender Unisex kept; qty 1 per supplier stock 2.")

# 10 ---------------------------------------------------------------- 7.24 Coppery Pearl Blonde
item("7501073184794", "7.24 Coppery Pearl Blonde", "Unisex", 4, ["Pearl Blonde", "Level 7", "Brunettes"],
     "Revlon Colorsmetique 60ml 7.24 Coppery Pearl Blonde – Permanent Colour",
     "Shop Revlon Revlonissimo Colorsmetique 60ml in 7.24 Coppery Pearl Blonde, a permanent colour for a soft, rosy-copper blonde.",
     "A pretty medium blonde with a pearly sheen and a soft, rose-gold copper warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.24 Coppery Pearl Blonde is a unisex professional permanent hair colour that sits at level 7, a medium blonde depth. "
     "The .2 pearl (iridescent) reflect leads, giving the hair a soft, light-reflecting sheen, while the .4 copper secondary reflect adds a gentle warmth that reads as rosy rather than brassy. "
     "Revlon includes 7.24 in its Colorsmetique brunettes chart alongside its lighter and deeper pearl-copper siblings, and the permanent range covers up to 100% grey. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide at the strength your hair requires.",
     ("7.24 Coppery Pearl Blonde (level 7, pearl-copper reflect)", "Soft, rosy, pearlescent blonde"),
     [("Rose-gold mood", "pearl and copper combine for a soft, modern warmth."),
      ("Luminous finish", "the pearl reflect gives a light-catching sheen."),
      ("Lasting colour", "a permanent cream with up to 100% grey coverage."),
      ("Gift-worthy shade", "a pretty, on-trend choice for a festive colour refresh.")],
     [("Is 7.24 a rose gold shade?", "It combines a pearl (iridescent) primary reflect with a copper secondary reflect, which gives a soft, rosy-copper blonde often described as rose-gold in feel."),
      ("Which depth is level 7?", "Level 7 is a medium blonde – lighter than 6 (dark blonde) and darker than 8 (light blonde)."),
      ("Are there similar shades?", "Revlon's brunettes chart lists pearl-copper tones at other depths, such as 5.24, 6.24 and 8.24, so you can go lighter or deeper.")],
     "done",
     CS_SRC + "7.24 Coppery Pearl Blonde: shade name = Solo shade list + Red Label Outlet UK ('7 24 Coppery Pearl Blonde 60ml') + Galaxus DE ('coppery pearl blonde'); 7.24 with 5.24/6.24/8.24 listed in revlonprofessional.com brunettes PDF. '.2 = iridescent' = Revlon naming convention (c48). 'Rose-gold' only as descriptive wording, not a brand claim. EAN 7501073184794 not found online. Supplier gender Unisex kept; qty 4 as given.")

write_outputs(OUT)
