import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c49"

def item(bc, title, gender, price, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price=price, cmp=None, qty=5, form="Hair Colourant", size="60", unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf={"product-form": ["Cream"]}, desc=std_body(hook, opening, blocks, specs, love, faqs),
        status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
SAFETY = ("Professional use: before every application, carry out the skin allergy alert test and strand test explained in the leaflet "
          "packed with the colour, and follow every safety warning on the pack.")
def perm_how(tip):
    return how("Combine 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl, picking the developer volume that suits the lift and coverage required.",
               tip,
               "Virgin hair: apply to mid-lengths and ends first for 20 minutes, then add the roots and process for another 30 minutes – 50 minutes overall.",
               "Regrowth: colour the roots for 20–25 minutes, then comb through the lengths for the last 5–10 minutes.",
               "Emulsify with a little water, rinse until clear, then shampoo and condition.", SAFETY)
def spec(shade, gender, best):
    return [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", shade),
            ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", gender),
            ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", best)]
def T(*x): return [RV, x[0], "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo"] + list(x[1:])

CS_SRC = ("Colorsmetique facts: permanent 60ml cream colour; 1 colour : 1½ Creme Peroxide and processing 20+30 = 50 min first application, retouch 20–25 + 5–10 min = revlonprofessional.com Colorsmetique brunettes digital colour chart + Solo Salon Supplies IE (1:1.5, 50 min / 15–40 min retouch); "
          "level/tone numbering (.1 ash, .2 iridescent, .4 copper, .5 mahogany) = brand brunettes chart key. Formula claims (KER-HA, hyaluronic acid, metal protection) left out as in chunk c48: EAN has the 7501 (Mexico) prefix, pack may be a Latin-American version – check pack wording when photos arrive. "
          "Brand allergy-test wording not confirmed online – generic 'follow pack skin/strand test' wording used. ")

# 1 ---------------------------------------------------------------- 5.12
item("7501073184695", "Revlon Revlonissimo Colorsmetique 60ml – 5.12 Light Pearly Brown", "Women", "13.49",
     T("Women", "Permanent Colour", "Light Brown", "Cool Brown", "Level 5"),
     ("Revlon Colorsmetique 60ml 5.12 Light Pearly Brown – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 5.12 Light Pearly Brown, a permanent cream colour for a cool, pearly light brown. Free UK delivery over £40."),
     "A soft, cool light brown with a pearly ash-iridescent sheen that keeps brunette shades from looking brassy.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.12 Light Pearly Brown is a professional permanent hair colour for women, giving a level 5 light brown with a cool finish. "
     "Its double reflect pairs ash (.1) with iridescent (.2), so the brown looks smoky and pearlescent rather than red or golden. "
     "It belongs to the Colorsmetique cool family, used to calm unwanted warmth in brunette results. "
     "Mix it with Colorsmetique Creme Peroxide at the strength that fits the client's starting colour.",
     [perm_how("For a cooler brunette over natural warm undertones, a strand test helps judge how much warmth 5.12 will neutralise.")],
     spec("5.12 Light Pearly Brown (level 5, ash-iridescent)", "Women", "Cool, anti-brass light brown results"),
     [("Brass control", "the ash-iridescent reflect softens red and orange undertones in brown hair."),
      ("Modern cool brunette", "a muted, pearly light brown that looks expensive rather than flat."),
      ("Clear salon timings", "Revlon sets out first-application and retouch times step by step."),
      ("Generous 60ml tube", "enough for a full mix with 90ml of developer.")],
     [("What does 'pearly' mean on 5.12?", "It refers to the .2 iridescent reflect, combined here with .1 ash, giving a cool, slightly pearlescent light brown."),
      ("Will 5.12 look warm on my hair?", "It is designed to look cool. Very warm or previously red hair may still show some warmth, so test a strand first."),
      ("Which developer should I use?", "Revlonissimo Colorsmetique Creme Peroxide, mixed 1 part colour to 1½ parts developer; choose the volume for the lift and coverage needed.")],
     "done",
     CS_SRC + "5.12 Light Pearly Brown: name = Solo shade list + Red Label Outlet UK (permanent, 60ml, light pearly brown); ash-iridescent reading = Glamot cools page ('5.12 Light Ash Iridescent Brown', neutralises warmth). EAN 7501073184695 not found online. Supplier gender Women kept.")

# 2 ---------------------------------------------------------------- 5.24
item("7501073184718", "Revlon Revlonissimo Colorsmetique 60ml – 5.24 Light Coppery Pearl Brown", "Women", "17.99",
     T("Women", "Permanent Colour", "Light Brown", "Chestnut Brown", "Iridescent Copper"),
     ("Revlon Colorsmetique 60ml 5.24 Light Coppery Pearl Brown – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 5.24 Light Coppery Pearl Brown, a permanent colour for a luminous, iridescent chestnut brown. Free UK delivery over £40."),
     "A luminous light brown where a pearly iridescent reflect meets a gentle copper glow.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.24 Light Coppery Pearl Brown is a professional permanent hair colour for women that creates a level 5 brown with dimension. "
     "The primary iridescent (.2) reflect is warmed by a secondary copper (.4), giving a chestnut-style brown with soft, glowing light rather than a bright red. "
     "Revlon groups it with its Iridescent Chestnut shades, which run from this light brown up to light blonde. "
     "It is developed with Colorsmetique Creme Peroxide like the rest of the permanent range.",
     [perm_how("Apply evenly with a tint brush in fine sections so the iridescent-copper reflect develops uniformly.")],
     spec("5.24 Light Coppery Pearl Brown (Light Iridescent Chestnut Brown – level 5)", "Women", "Glowing, dimensional chestnut browns"),
     [("Warm yet refined", "copper adds glow while the iridescent base keeps it soft and sophisticated."),
      ("Chestnut depth", "part of Revlon's Iridescent Chestnut family of brunettes."),
      ("Light-catching shine", "a luminous finish that flatters brunette hair."),
      ("Salon-standard mixing", "the same 1:1½ Creme Peroxide routine as the core shades.")],
     [("Is 5.24 a red shade?", "No. It is a light brown with an iridescent main reflect and a secondary copper tone – warm and glowing rather than red."),
      ("How is it different from 5.12?", "5.12 combines ash and iridescent for a cool brown, while 5.24 pairs iridescent with copper for a warmer, chestnut result."),
      ("How long does the first application take?", "About 50 minutes on natural hair: 20 minutes on lengths and ends, then 30 minutes once the roots are added.")],
     "done",
     CS_SRC + "5.24: name 'Light Coppery Pearl Brown' = Solo shade list + Superdrug marketplace listing with EAN 7501073184718 match (coppery-pearl undertone, light brown base, warm luminous shine); brand brunettes chart names it 'Light Iridescent Chestnut Brown' in the Iridescent Chestnut group (5.24–8.24). Price 17.99 used as supplied. Supplier gender Women kept.")

# 3 ---------------------------------------------------------------- 5.4
item("7501073185890", "Revlon Revlonissimo Colorsmetique 60ml – 5.4 Light Copper Brown", "Women", "13.49",
     T("Women", "Permanent Colour", "Copper Brown", "Copper Hair Colour", "Level 5"),
     ("Revlon Colorsmetique 60ml 5.4 Light Copper Brown – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 5.4 Light Copper Brown, a permanent cream colour for a rich, warm copper-toned brown. Free UK delivery over £40."),
     "A warm, spicy light brown lit by a clear copper reflect – the deepest copper in the Colorsmetique coppers.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.4 Light Copper Brown is a professional permanent hair colour for women, delivering a level 5 brown with a single, pure copper (.4) reflect. "
     "The result is an autumnal, cinnamon-like brunette with plenty of warmth but more depth than a true copper blonde. "
     "It is the darkest shade in Revlon's Colorsmetique coppers chart, which climbs through levels 6, 7 and 8. "
     "Mix with Creme Peroxide according to the starting colour and the coverage needed.",
     [perm_how("Copper tones can look brighter on lighter or pre-lightened lengths, so check the strand test before applying to the ends.")],
     spec("5.4 Light Copper Brown (level 5, copper)", "Women", "Warm, copper-rich brunette shades"),
     [("Rich warmth", "a pure copper reflect that brings brunette hair to life."),
      ("Depth with glow", "darker and more wearable than a bright copper blonde."),
      ("Part of a full family", "combine with other Colorsmetique coppers for custom results."),
      ("Professional control", "developer strength chosen to suit each client.")],
     [("Will 5.4 turn my hair orange?", "It gives a copper-toned light brown, not a vivid orange. How bright it looks depends on your base and any previous colour."),
      ("Can it be used on grey hair?", "It is a permanent oxidative colour; how fully grey is covered depends on the amount of grey and developer used, so take professional advice and test a strand."),
      ("Which shade is lighter in the same family?", "The coppers continue at level 6 (6.4), level 7 (7.4) and level 8 (8.4) for progressively lighter results.")],
     "done",
     CS_SRC + "5.4 Light Copper Brown: name = Solo shade list + supplier name; brand Colorsmetique coppers PDF lists 5.4 as first (darkest) copper with 6.4/7.4/8.4. Grey coverage not claimed. EAN 7501073185890 not found online. Supplier gender Women kept.")

# 4 ---------------------------------------------------------------- 5.65
item("7501073184466", "Revlon Revlonissimo Colorsmetique 60ml – 5.65 Light Mahogany Red Brown", "Women", "13.49",
     T("Women", "Permanent Colour", "Red Brown", "Mahogany", "Red Hair Colour"),
     ("Revlon Colorsmetique 60ml 5.65 Light Mahogany Red Brown – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 5.65 Light Mahogany Red Brown, a permanent colour for a deep red-mahogany brown. Free UK delivery over £40."),
     "A sultry, wine-tinged light brown where vibrant red leads and mahogany adds depth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 5.65 Light Mahogany Red Brown is a professional permanent hair colour for women, giving a level 5 brown that is clearly red. "
     "Red (.6) is the main reflect and mahogany (.5) the secondary, so the colour reads as a rich, berry-red brunette rather than a copper. "
     "Revlon lists it in its Colorsmetique reds as Light Red Mahogany Brown, between the medium 4.65 and the dark blonde 6.65. "
     "It mixes with Colorsmetique Creme Peroxide just like the rest of the range.",
     [perm_how("Work in fine sections; at a retouch keep the colour on the regrowth until the final minutes so the lengths are not overloaded with red.")],
     spec("5.65 Light Mahogany Red Brown (Light Red Mahogany Brown – level 5)", "Women", "Rich red-mahogany brunettes"),
     [("Statement red", "a brown with real red intensity and a cool mahogany edge."),
      ("Wearable depth", "level 5 keeps it rich and grown-up rather than bright."),
      ("From the Colorsmetique reds", "sits between 4.65 and 6.65 for easy adjustment."),
      ("Precise retouch", "timings that refresh the ends without overloading them.")],
     [("Is 5.65 more red or more purple?", "Red leads (.6) with mahogany (.5) as the secondary reflect, so it reads as a deep red-brown with a hint of plum depth."),
      ("Can I go lighter or darker in this tone?", "Yes – Revlon offers 4.65 Medium Red Mahogany Brown and 6.65 Dark Red Mahogany Blonde in the same family."),
      ("How do I keep the red from fading?", "Rinse with cool water and use colour-care shampoo and conditioner; reds generally fade fastest, so retouches refresh the lengths.")],
     "done",
     CS_SRC + "5.65: 'Light Mahogany Red Brown' = Solo shade list + supplier; brand Colorsmetique reds page lists 'Light Red Mahogany Brown' (565) with 4.65 and 6.65. Red-fade care tip = general advice. EAN 7501073184466 not found online. Supplier gender Women kept.")

# 5 ---------------------------------------------------------------- 55.20
item("7501073184442", "Revlon Revlonissimo Colorsmetique 60ml – 55.20 Intense Light Burgundy", "Unisex", "13.49",
     T("Unisex", "Permanent Colour", "Burgundy", "Violet Red", "Intense Colour"),
     ("Revlon Colorsmetique 60ml 55.20 Intense Light Burgundy – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 55.20 Intense Light Burgundy, a permanent colour for a vivid violet-burgundy light brown. Free UK delivery over £40."),
     "A bold, jewel-toned burgundy on a light brown base, saturated with intense violet reflect.",
     "Revlon Revlonissimo Colorsmetique 60ml in 55.20 Intense Light Burgundy is a unisex professional permanent hair colour for a vibrant burgundy at level 5. "
     "The doubled level number marks an intensified shade, and the .20 iridescent reflect gives a deep, violet-led burgundy rather than a copper or orange red. "
     "It suits anyone wanting a striking, plum-wine colour with real impact on brunette hair. "
     "Like the other Colorsmetique shades it is mixed with Creme Peroxide.",
     [perm_how("For the most vivid burgundy, apply to clean, dry hair and saturate well, as intense shades rely on even coverage.")],
     spec("55.20 Intense Light Burgundy (level 5, intense iridescent)", "Unisex", "Vivid burgundy and plum-red looks"),
     [("High-impact colour", "an intensified burgundy made to stand out."),
      ("Violet-led tone", "a cool, wine-like red rather than a warm copper."),
      ("Unisex appeal", "a statement shade for anyone after deep jewel tones."),
      ("Familiar routine", "the standard 1:1½ Colorsmetique mix.")],
     [("What does the double number 55 mean?", "In Revlon's numbering a repeated level number marks an intense shade, so 55.20 is a more saturated burgundy at level 5 (light brown)."),
      ("Will it show on dark hair?", "It gives the most visible burgundy on hair around level 5 or lighter; on very dark hair the result will be a subtler violet-red glow."),
      ("Is it suitable for men?", "Yes – it is listed as a unisex shade, and the professional application and test steps are the same for everyone.")],
     "needs-review",
     "NEEDS REVIEW: only Solo Salon Supplies IE (shade list '55.20 Intense Light Burgundy', out of stock) + supplier name confirm the Colorsmetique 55.20 shade; brand burgundies page shows 3.22/4.22/5.22 only, so double-digit = intense and .20 = iridescent/violet are read from brand numbering conventions (brunettes chart key) – confirm on pack. "
     + CS_SRC + "EAN 7501073184442 not found online. Supplier gender Unisex kept.")

# 6 ---------------------------------------------------------------- 6.12
item("7501073184732", "Revlon Revlonissimo Colorsmetique 60ml – 6.12 Dark Pearly Blonde", "Women", "13.49",
     T("Women", "Permanent Colour", "Dark Blonde", "Cool Blonde", "Level 6"),
     ("Revlon Colorsmetique 60ml 6.12 Dark Pearly Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 6.12 Dark Pearly Blonde, a permanent cream colour for a cool, smoky dark blonde. Free UK delivery over £40."),
     "A smoky, cool dark blonde with a pearlescent glint – ideal for a sophisticated 'bronde' look.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.12 Dark Pearly Blonde is a professional permanent hair colour for women, creating a level 6 dark blonde with a cool double reflect. "
     "Ash (.1) mutes warmth while iridescent (.2) adds a soft pearl shimmer, so the result sits between light brown and blonde with no yellow cast. "
     "It is part of the Colorsmetique cools, designed to neutralise warm undertones for refined, cool results. "
     "Mix with Creme Peroxide at the strength suited to the client's base.",
     [perm_how("On hair with strong natural warmth, a higher developer volume may be needed to reach level 6 – confirm with a strand test.")],
     spec("6.12 Dark Pearly Blonde (level 6, ash-iridescent)", "Women", "Cool, smoky dark blonde and bronde shades"),
     [("Effortless bronde", "a cool dark blonde that bridges brunette and blonde."),
      ("No yellow cast", "ash and iridescent reflects calm warmth."),
      ("Pearly finish", "subtle shimmer for a polished result."),
      ("Professional precision", "clear Revlon timings for virgin hair and regrowth.")],
     [("Is 6.12 closer to brown or blonde?", "Level 6 is a dark blonde – lighter than light brown (level 5) but deeper than a medium blonde."),
      ("Will it neutralise brassiness?", "Its ash-iridescent reflect is designed to counteract warmth for a cooler dark blonde, though very orange hair may need extra correction."),
      ("Is there a lighter version?", "Yes – 7.12 gives a similar cool ash-iridescent effect at level 7, a medium blonde.")],
     "done",
     CS_SRC + "6.12 Dark Pearly Blonde: name = Solo shade list + supplier; ash-iridescent/cool family = Glamot cools page ('6.12 Dark Ash Iridescent Blonde', neutralises warm undertones). 'Bronde' wording is descriptive. EAN 7501073184732 not found online. Supplier gender Women kept.")

# 7 ---------------------------------------------------------------- 6.3
item("7501073184190", "Revlon Revlonissimo Colorsmetique 60ml – 6.3 Dark Golden Blonde", "Women", "12.99",
     T("Women", "Permanent Colour", "Golden Blonde", "Dark Blonde", "Warm Blonde"),
     ("Revlon Colorsmetique 60ml 6.3 Dark Golden Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 6.3 Dark Golden Blonde, a permanent cream colour for a sunny, warm dark blonde. Free UK delivery over £40."),
     "A honeyed dark blonde with a pure golden reflect for warm, sunlit brightness.",
     "Revlon Revlonissimo Colorsmetique 60ml in 6.3 Dark Golden Blonde is a professional permanent hair colour for women that gives a level 6 blonde warmed by a single gold (.3) reflect. "
     "The effect is a toffee-and-honey dark blonde that adds warmth and brightness without tipping into copper. "
     "It is one of Revlon's Colorsmetique goldens, a family that also includes golden browns, golden ash and golden copper shades. "
     "Mix with Creme Peroxide at the strength the client's base requires.",
     [perm_how("Golden tones flatter warm complexions; use the strand test to check the depth of warmth before full application.")],
     spec("6.3 Dark Golden Blonde (level 6, golden)", "Women", "Warm, honey-toned dark blondes"),
     [("Sunny warmth", "a pure golden reflect for a bright, glowing dark blonde."),
      ("Flattering on warm skin tones", "honeyed shades add radiance."),
      ("Goldens family", "pairs with Revlon's golden ash and golden copper shades."),
      ("Great value", "a full 60ml professional tube.")],
     [("Will 6.3 look brassy?", "It is intentionally warm – golden rather than ashy. If you prefer a cooler result, choose an ash or iridescent shade instead."),
      ("What is the difference between 6.3 and 6.4?", "6.3 has a golden reflect, while 6.4 is copper – warmer and redder."),
      ("Can I mix it with other Colorsmetique shades?", "Shades in the range share the same Creme Peroxide ratio, so colourists can intermix them for custom tones.")],
     "done",
     CS_SRC + "6.3 Dark Golden Blonde: name = Solo shade list + brand Colorsmetique goldens page ('Dark Golden Blonde', 63) incl. golden ash/golden copper shades; 6.4 copper exists = brand coppers PDF. Intermixing shades = general professional practice (Solo: 'mixable with Revlonissimo permanent shades'). Price 12.99 used as supplied. EAN 7501073184190 not found online. Supplier gender Women kept.")

# 8 ---------------------------------------------------------------- 6.42
item("7501073180536", "Revlon Revlonissimo Colorsmetique High Coverage 60ml – 6.42 Dark Pearly Chestnut Blonde", "Unisex", "13.49",
     T("Unisex", "Permanent Colour", "High Coverage", "Chestnut Blonde", "Grey Coverage"),
     ("Revlon Colorsmetique High Coverage 60ml 6.42 Dark Pearly Chestnut",
      "Shop Revlon Colorsmetique High Coverage 60ml in 6.42 Dark Pearly Chestnut Blonde, a permanent colour for pearly chestnut tones. Free UK delivery over £40."),
     "A warm chestnut dark blonde with a pearly sheen, from Revlon's High Coverage line for greyer hair.",
     "Revlon Revlonissimo Colorsmetique High Coverage 60ml in 6.42 Dark Pearly Chestnut Blonde is a unisex professional permanent hair colour at level 6. "
     "A copper (.4) main reflect gives chestnut warmth, while the iridescent (.2) secondary reflect softens it with a pearl glow. "
     "As part of the High Coverage shades it is intended for hair with a higher proportion of grey and follows its own shorter processing times. "
     "Mix it with Colorsmetique Creme Peroxide.",
     [how("Combine 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl.",
          "Apply evenly from roots to ends as directed in the pack instructions.",
          "Process for 30 minutes on fine or fragile hair, or 40 minutes on normal hair (Revlon's High Coverage timings).",
          "Emulsify, rinse thoroughly, then shampoo and condition.", SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique High Coverage"), ("Shade", "6.42 Dark Pearly Chestnut Blonde (level 6, copper-iridescent)"),
      ("Product Type", "Permanent cream hair colour – High Coverage"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Processing", "30 min fine/fragile, 40 min normal hair"),
      ("Best For", "Warm chestnut dark blonde on greyer hair")],
     [("Made for grey", "from the High Coverage line developed for greyer hair."),
      ("Chestnut warmth with polish", "copper warmth softened by a pearly reflect."),
      ("Quicker service", "30–40 minutes processing depending on hair condition."),
      ("Unisex shade", "a natural-looking warm dark blonde for anyone.")],
     [("What makes a High Coverage shade different?", "High Coverage shades are aimed at hair with more grey and use Revlon's own timings: 30 minutes on fine or fragile hair and 40 minutes on normal hair."),
      ("Is 6.42 a copper?", "Copper is the main reflect, balanced by iridescence, so it looks like a soft chestnut dark blonde rather than a bright copper."),
      ("Can it be used on hair with little grey?", "Yes, but the result may look deeper; a colourist can advise whether a standard Colorsmetique shade suits better.")],
     "needs-review",
     "NEEDS REVIEW: supplier name gives '6.42 Dark Pearly Chestnut Blonde' with no line; Solo Salon Supplies IE lists 6.42 only as 'High Coverage 6.42 Dark Pearl Chestnut' and brand brunettes chart lists 642 as High Coverage ('Dark Copper Iridescent Blonde') – listed as High Coverage, confirm on pack. "
     "HC timings 30 min fine/fragile, 40 min normal = brand brunettes chart. 'Intended for greyer hair' is inferred from the line name – check pack. " + CS_SRC + "EAN 7501073180536 not found online (different EAN series from the core shades). Supplier gender Unisex kept.")

# 9 ---------------------------------------------------------------- 66.40
item("7501073184022", "Revlon Revlonissimo Colorsmetique 60ml – 66.40 Intense Copper", "Women", "13.49",
     T("Women", "Permanent Colour", "Copper Hair Colour", "Intense Colour", "Dark Blonde"),
     ("Revlon Colorsmetique 60ml 66.40 Intense Copper – Permanent Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 66.40 Intense Copper, a permanent cream colour for a vivid, fiery copper at level 6. Free UK delivery over £40."),
     "A blazing, saturated copper built on a dark blonde base for unmistakable warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 66.40 Intense Copper is a professional permanent hair colour for women, delivering a level 6 copper with extra pigment. "
     "The repeated level number signals an intensified shade, and the pure copper (.40) reflect gives a bright, fiery result that goes beyond the standard 6.4. "
     "It sits in the Colorsmetique coppers alongside the lighter intense copper 77.40. "
     "Mix it with Creme Peroxide as for the rest of the permanent range.",
     [perm_how("Intense coppers are most vibrant on clean hair; saturate thoroughly and keep sections fine for an even, bright result.")],
     spec("66.40 Intense Copper (level 6, intense copper)", "Women", "Bold, fiery copper looks"),
     [("Maximum warmth", "an intensified copper for a striking, fiery result."),
      ("Stronger than 6.4", "extra saturation for clients who want real impact."),
      ("Copper family partner", "pairs with 77.40 for a lighter intense copper."),
      ("Professional standard", "the familiar Colorsmetique mixing and timings.")],
     [("How does 66.40 differ from 6.4?", "Both are level 6 coppers, but 66.40 is the intensified version with a more saturated, vivid copper."),
      ("Will it suit dark brown hair?", "It shows best on hair around level 6 or lighter; on darker hair it gives a deep copper glow rather than full brightness."),
      ("How can I keep the copper bright?", "Use colour-safe shampoo, rinse in cool water and limit heat styling, as copper tones are prone to fading.")],
     "done",
     CS_SRC + "66.40 Intense Copper: name = Solo shade list + supplier; brand Colorsmetique coppers PDF lists 66.40 and 77.40 with 6.4; 'double digit = intense' = Revlon naming (Intense Copper in name). Fade care tip = general advice. EAN 7501073184022 not found online. Supplier gender Women kept.")

# 10 --------------------------------------------------------------- 7.12
item("7501073184770", "Revlon Revlonissimo Colorsmetique 60ml – 7.12 Pearly Beige Blonde", "Women", "13.49",
     T("Women", "Permanent Colour", "Beige Blonde", "Cool Blonde", "Level 7"),
     ("Revlon Colorsmetique 60ml 7.12 Pearly Beige Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 7.12 Pearly Beige Blonde, a permanent cream colour for a soft, cool beige medium blonde. Free UK delivery over £40."),
     "A soft beige medium blonde with a pearly, cool sheen for natural-looking, brass-free blondes.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.12 Pearly Beige Blonde is a professional permanent hair colour for women, giving a level 7 medium blonde with a cool ash-iridescent reflect. "
     "The combination creates a muted, sandy-beige blonde with a pearlescent finish, balancing warmth without looking grey. "
     "It belongs to the Colorsmetique cools, which are designed to neutralise warm undertones from subtle to intense. "
     "Mix with Creme Peroxide according to the starting level and the lift required.",
     [perm_how("Reaching level 7 from a darker natural base needs the right developer volume – check the lift on a test strand.")],
     spec("7.12 Pearly Beige Blonde (level 7, ash-iridescent)", "Women", "Soft, cool beige medium blondes"),
     [("Natural beige tone", "a sandy, understated blonde that never looks harsh."),
      ("Warmth under control", "ash and iridescent reflects soften yellow."),
      ("Pearlescent shine", "a subtle sheen that lifts the whole colour."),
      ("Versatile level 7", "a wearable medium blonde for many skin tones.")],
     [("Is 7.12 Pearly Beige Blonde warm or cool?", "It is cool-leaning: ash (.1) and iridescent (.2) reflects give a soft beige blonde without golden warmth."),
      ("Can it lift dark hair to blonde?", "Lift depends on the starting colour and developer. Dark bases may not reach level 7 in one step, so test a strand first."),
      ("Which shade is the darker version?", "6.12 Dark Pearly Blonde offers the same cool, pearly reflect one level deeper.")],
     "done",
     CS_SRC + "7.12 Pearly Beige Blonde: name = Solo shade list + supplier; Farma2go lists 'Colorsmetique 7.12 60ml'; ash-iridescent/cool family = Glamot cools page ('7.12 Medium Ash Iridescent Blonde', neutralises warm undertones). 'Beige' wording from supplier/Solo name. EAN 7501073184770 not found online. Supplier gender Women kept.")

write_outputs(OUT)
