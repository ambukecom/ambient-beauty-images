import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
CREAM = {"product-form": ["Cream"]}
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c55"

def item(bc, title, gender, qty, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price="13.49", cmp=None, qty=qty, form="Hair Colourant", size="60", unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf=CREAM, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))

def perm_how(first, extra=None):
    steps = [first]
    if extra: steps.append(extra)
    steps += ["Natural (uncoloured) hair: work the mix through the lengths and ends for 20 minutes, then apply to the root area and leave for a further 30 minutes – about 50 minutes in all.",
              "Regrowth retouch: colour the roots for 20–25 minutes, then comb through to the lengths and ends for the last 5–10 minutes.",
              "Add a little warm water to emulsify, rinse until the water runs clear, then shampoo and condition.",
              "Carry out the skin allergy alert test 48 hours before every colour service and a strand test as directed in the leaflet supplied, and follow all of the pack's warnings. Not for use on anyone under 16."]
    return how(*steps)

def specs(shade, gender, best):
    return [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", shade),
            ("Product Type", "Permanent cream hair colour"), ("Size", "60ml / 2 fl oz"), ("Gender", gender),
            ("Mixing Ratio", "1 part colour : 1½ parts Creme Peroxide"), ("Best For", best)]

BASE_SRC = ("Range facts: permanent 60ml cream colour, 1 : 1½ with Creme Peroxide, first application 20 + 30 min, retouch 20–25 + 5–10 min, up to 100% grey coverage = "
            "revlonprofessional.com Colorsmetique digital colour chart (brunettes page) + Glamot (1:1.5, up to 100% grey, allergy test 48h, not under 16). "
            "KER-HA / metal-protection / hyaluronic acid claims left out: EAN has the 7501 (Mexico) prefix, so the pack may be the Latin-American version – check pack wording when photos arrive. ")

# ---------------------------------------------------------------- 1 7.32
item("7501073184299", "Revlon Revlonissimo Colorsmetique 60ml – 7.32 Medium Golden Pearl Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Golden Blonde", "Level 7"],
     ("Revlon Colorsmetique 60ml 7.32 Medium Golden Pearl Blonde – Colour",
      "Shop Revlon Colorsmetique 60ml in 7.32 Medium Golden Pearl Blonde, a permanent colour for a soft, sunlit beige-gold blonde. Free UK delivery over £40."),
     "A soft, sunlit medium blonde where honeyed gold meets a gentle pearly sheen.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.32 Medium Golden Pearl Blonde is a unisex professional permanent hair colour built on a level 7 medium blonde. "
     "The main golden (.3) reflect brings warmth and glow, while the secondary pearl (.2) tone softens it, so the finish reads as a refined, beige-leaning gold rather than a brassy yellow. "
     "Its cream formula gives rich, long-lasting colour while keeping hair soft and shiny. "
     "It is mixed with Revlonissimo Colorsmetique Creme Peroxide, with the developer strength chosen by your colourist for the lift and coverage needed.",
     [perm_how("Mix 1 part 7.32 with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply to dry, unwashed hair.")],
     specs("7.32 Medium Golden Pearl Blonde (level 7, golden + pearl)", "Unisex", "Warm, softened golden blondes"),
     [("Gold without brass", "the pearl secondary tone tempers the warmth for a polished finish."),
      ("Natural-looking depth", "a level 7 base that suits dark blonde and light brown starting points."),
      ("Soft, glossy result", "a creamy formula that leaves hair feeling cared for."),
      ("Salon reliability", "Revlon's clear mixing ratio and timings for consistent results.")],
     [("What does the '32' in 7.32 mean?", "In Revlon's numbering the first digit after the point is the main reflect (3 = golden) and the second is the secondary reflect (2 = pearl/iridescent), on a level 7 medium blonde base."),
      ("Will 7.32 look very warm?", "It is warm, but the pearl tone takes the edge off the gold, giving a softer, beige-gold blonde rather than a strong yellow."),
      ("Can it go over previously coloured hair?", "Yes – use the retouch method on the regrowth and only bring it through the lengths for the final 5–10 minutes to refresh the tone.")],
     "done",
     BASE_SRC + "7.32 Medium Golden Pearl Blonde: shade name = Red Label Outlet UK (permanent, 60ml, rich long-lasting coverage, softness and shine; skin test 48h) + Naturitas ('732 golden pearl blonde 60 ml'). "
     "Reflect numbering (.3 golden/.2 pearl) per Revlon chart naming (7.3 Golden Blonde, 7.23 Pearl Blonde on Superdrug). Supplier typo 'Meduim' corrected. EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 7.43
item("7501073183971", "Revlon Revlonissimo Colorsmetique 60ml – 7.43 Medium Golden Copper Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Copper Blonde", "Level 7"],
     ("Revlon Colorsmetique 60ml 7.43 Medium Golden Copper Blonde – Coppers",
      "Shop Revlon Colorsmetique 60ml in 7.43 Medium Golden Copper Blonde, a permanent colour for a glowing strawberry-gold copper. Free UK delivery over £40."),
     "A glowing copper blonde lifted with golden light – think autumn leaves in late sunshine.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.43 Medium Golden Copper Blonde is a unisex professional permanent colour from Revlon's Coppers family. "
     "On a level 7 medium blonde base, the copper (.4) reflect leads, and a golden (.3) secondary tone brightens it into a warm, luminous copper-gold that flatters warm and neutral skin tones. "
     "Revlon states up to 100% grey coverage for its permanent Colorsmetique shades, so it works for vibrant fashion copper and for blending grey alike. "
     "Mix with Revlonissimo Colorsmetique Creme Peroxide and follow the first-application or retouch timings.",
     [perm_how("Combine 1 part 7.43 with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl; apply to dry hair that has not just been washed.")],
     specs("7.43 Medium Golden Copper Blonde (level 7, copper + golden)", "Unisex", "Bright, warm copper-gold looks"),
     [("Luminous copper", "a golden secondary tone gives the copper extra light and sparkle."),
      ("Part of the Coppers range", "can be combined with neighbouring copper shades for custom formulas."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for permanent shades."),
      ("Clear processing guide", "set timings for virgin hair and for root retouches.")],
     [("How is 7.43 different from 7.44?", "7.43 softens the copper with golden light for a brighter, strawberry-gold look; 7.44 doubles the copper for a deeper, more saturated result."),
      ("Will it show on dark brown hair?", "On hair much darker than level 7 it will mostly add a copper glow rather than reach a true medium copper blonde – pre-lightening may be needed, so consult a colourist."),
      ("Does copper fade quickly?", "Copper tones are naturally more prone to fading; colour-care shampoo and lukewarm rinsing help keep the result vivid for longer.")],
     "done",
     BASE_SRC + "7.43: shade in brand Coppers ingredient sheet (revlonprofessional.com coppers PDF lists 7.43); name = eBay listing (EAN 7501073183971 match, 'Medium Golden Copper Blonde', up to 100% gray coverage) + Glamot ('7.43 Medium Copper Golden Blonde'). "
     "Fading advice is general hair-colour guidance. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 7.44
item("7501073183988", "Revlon Revlonissimo Colorsmetique 60ml – 7.44 Medium Intense Copper Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Intense Copper", "Level 7"],
     ("Revlon Colorsmetique 60ml 7.44 Medium Intense Copper Blonde – Copper",
      "Shop Revlon Colorsmetique 60ml in 7.44 Medium Intense Copper Blonde, a permanent colour for a bold, saturated copper blonde. Free UK delivery over £40."),
     "A bold, fiery copper blonde with a double dose of copper for maximum saturation.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.44 Medium Intense Copper Blonde is a unisex professional permanent hair colour for anyone who wants copper that makes a statement. "
     "The repeated copper digit (.44) signals an intensified copper reflect on a level 7 medium blonde, giving a deep, vivid ginger tone with real richness rather than a subtle warm wash. "
     "It belongs to Revlon's Coppers family and offers the range's stated up to 100% grey coverage. "
     "Use it with Revlonissimo Colorsmetique Creme Peroxide at the standard ratio.",
     [perm_how("Blend 1 part 7.44 with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply straight away to dry hair.")],
     specs("7.44 Medium Intense Copper Blonde (level 7, intense copper)", "Unisex", "Vivid, statement copper"),
     [("Double copper", "an intensified reflect for a rich, eye-catching ginger."),
      ("Strong on grey", "Revlon states up to 100% grey coverage across its permanent shades."),
      ("Even, glossy finish", "a creamy colour that spreads easily from roots to ends."),
      ("Mixes with the Coppers family", "pair with other copper shades to fine-tune depth.")],
     [("What does 'intense' mean on 7.44?", "The doubled 4 shows the copper reflect is concentrated, so the result is more saturated than a single-copper shade such as 7.4."),
      ("Is 7.44 a red or a copper?", "It is a copper – a vivid orange-ginger tone rather than a cherry or violet red."),
      ("How can I keep the copper bright?", "Wash with a colour-safe shampoo, avoid very hot water and refresh the lengths with the retouch method when the tone starts to soften.")],
     "done",
     BASE_SRC + "7.44: shade in brand Coppers ingredient sheet (7.44 listed) + Glamot ('7.44 Medium Intense Copper Blonde') + Red Label Outlet UK ('Medium Intensive Copper Blonde', permanent 60ml, full grey coverage, skin test 48h). "
     "Supplier 'Intensive' → 'Intense' per Glamot. EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 7.45
item("7501073183995", "Revlon Revlonissimo Colorsmetique 60ml – 7.45 Medium Mahogany Copper Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Mahogany Copper", "Level 7"],
     ("Revlon Colorsmetique 60ml 7.45 Medium Mahogany Copper Blonde – Coppers",
      "Shop Revlon Colorsmetique 60ml in 7.45 Medium Mahogany Copper Blonde, a permanent colour for rich copper with red-brown depth. Free UK delivery over £40."),
     "A rich, multi-dimensional copper blonde deepened with a warm mahogany undertone.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.45 Medium Mahogany Copper Blonde is a unisex professional permanent hair colour that pairs copper with mahogany on a level 7 medium blonde base. "
     "Copper (.4) is the dominant reflect, giving vibrant warmth, while the secondary mahogany (.5) adds a red-brown richness that makes the result look deeper and more dimensional than a plain copper. "
     "It is one of the shades in Revlon's Coppers family, with up to 100% grey coverage as stated for the permanent range. "
     "Mix it with Creme Peroxide and process as directed.",
     [perm_how("Mix 1 part 7.45 with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl; apply to dry hair.")],
     specs("7.45 Medium Mahogany Copper Blonde (level 7, copper + mahogany)", "Unisex", "Deep, dimensional copper-red"),
     [("Copper with depth", "a mahogany undertone gives warmth a rich, red-brown base."),
      ("Multi-tonal finish", "catches the light differently from roots to ends."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for permanent shades."),
      ("Professional consistency", "fixed ratio and timings for predictable results.")],
     [("How does 7.45 compare with 7.43?", "7.43 brightens copper with gold, while 7.45 deepens it with mahogany for a richer, more red-brown copper."),
      ("Will it suit cooler skin tones?", "The mahogany adds a hint of red-violet depth that can sit more easily on neutral complexions than a pure golden copper – a strand test helps judge the result."),
      ("Can it be used to warm up faded red hair?", "Yes, many colourists use mahogany-copper shades to revive faded warm tones; apply to the lengths only for the final minutes of a retouch.")],
     "done",
     BASE_SRC + "7.45: shade in brand Coppers ingredient sheet (7.45 listed) + Glamot ('7.45 Medium Copper Mahogany Blonde') + Red Label Outlet UK ('Medium Mahogany Copper Blonde', rich multi-dimensional mahogany and copper hues, full grey coverage) + Galaxus CH (7.45 copper-mahogany, EU EAN 8007376057425). "
     "EAN 7501073183995 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 7SN (needs review)
item("7501073184633", "Revlon Revlonissimo Colorsmetique 60ml – 7SN Medium Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Natural Blonde", "Level 7"],
     ("Revlon Colorsmetique 60ml 7SN Medium Blonde – Permanent Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 7SN Medium Blonde, a permanent cream colour for a balanced, natural-looking dark blonde. Free UK delivery over £40."),
     "An easy-to-wear natural medium blonde with a balanced, neutral finish.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7SN Medium Blonde is a unisex professional permanent hair colour at level 7 – the depth often described as dark blonde. "
     "As a natural shade it is designed to give a believable, neutral blonde without obvious gold, ash or copper reflects, which makes it a dependable base for blending grey or deepening lighter hair. "
     "It is used with Revlonissimo Colorsmetique Creme Peroxide following the range's standard ratio and timings.",
     [perm_how("Mix 1 part 7SN with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply to dry hair.")],
     specs("7SN Medium Blonde (level 7, natural)", "Unisex", "Natural, neutral dark blonde"),
     [("Natural result", "a neutral level 7 that looks like your own colour."),
      ("Versatile base", "suits grey blending and toning down lighter hair."),
      ("Permanent wear", "a cream colour mixed with Creme Peroxide for lasting results."),
      ("Unisex shade", "a classic medium blonde for anyone.")],
     [("What depth is 7SN?", "Level 7, a medium (often called dark) blonde on the professional 1–10 depth scale."),
      ("Does 7SN have a warm or cool tone?", "It is a natural shade, so it aims for a neutral blonde rather than a pronounced warm or cool reflect – check the shade card on the pack when you buy."),
      ("Can it lighten my hair?", "A permanent colour lifts a limited amount depending on the developer strength and starting colour; for a big change ask a colourist and strand test first.")],
     "needs-review",
     "NEEDS REVIEW: 'SN' suffix not explained by any source and 7SN not found in Revlon's own Naturals chart (which lists 7, HC 7, 7 DN) or any retailer – listing kept general as a level 7 natural; confirm pack wording when photos arrive. "
     "Sibling 9SN found only on Red Label Outlet UK. " + BASE_SRC + "EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 8 Light Blonde
item("7501073184589", "Revlon Revlonissimo Colorsmetique 60ml – 8 Light Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Naturals", "Level 8"],
     ("Revlon Colorsmetique 60ml 8 Light Blonde – Natural Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 8 Light Blonde, a permanent natural shade for a clean, bright and believable light blonde. Free UK delivery over £40."),
     "A clean, bright light blonde from Revlon's Naturals family – pure depth, no added reflect.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8 Light Blonde is a unisex professional permanent hair colour from the Naturals collection, giving a level 8 blonde with a pure natural tone. "
     "Because it carries no secondary reflect, it delivers authentic, dimensional colour and is the shade colourists reach for when they want lightness that still looks like it grew that way. "
     "Natural shades are also the go-to for covering grey, and Revlon states up to 100% grey coverage for the permanent range. "
     "Pair it with Revlonissimo Colorsmetique Creme Peroxide.",
     [perm_how("Mix 1 part 8 Light Blonde with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl; apply to dry hair.")],
     specs("8 Light Blonde (level 8, natural)", "Unisex", "Natural light blonde and grey coverage"),
     [("Pure natural tone", "a level 8 with no added gold or ash."),
      ("Grey coverage", "natural shades are ideal for covering grey; up to 100% stated by Revlon."),
      ("Mixing base", "combine with reflect shades to build bespoke blondes."),
      ("Professional results", "clear ratio and timings from Revlon.")],
     [("Is there a High Coverage version of 8?", "Yes – Revlon also makes HC 8 for hair with more than 70% grey; standard 8 suits lower grey percentages or general colouring."),
      ("Will 8 Light Blonde turn brassy?", "It is a natural shade, so warmth that appears usually comes from the underlying pigment of darker hair being lifted; a colourist may add an ash shade if needed."),
      ("What is the difference between 8 and 8DN?", "DN (Deep Natural) shades have stronger neutralising power than the standard natural shade, which keeps its lighter, more transparent finish.")],
     "done",
     BASE_SRC + "8 Light Blonde: brand Naturals ingredient sheet (revlonprofessional.com naturals PDF lists 8, HC 8, 8 DN) + Glamot ('8 Light Blonde', naturals) + Roamans listing ('Colorsmetique 8 Light Blonde, unisex, 2 oz'). "
     "HC = >70% grey and DN = stronger neutralisation per brand digital colour chart. Brassiness answer = general colour theory. EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 8.32
item("7501073184336", "Revlon Revlonissimo Colorsmetique 60ml – 8.32 Light Golden Pearl Blonde", "Unisex", 1,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Golden Pearl", "Level 8"],
     ("Revlon Colorsmetique 60ml 8.32 Light Golden Pearl Blonde – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 8.32 Light Golden Pearl Blonde, a permanent colour for a luminous champagne-gold blonde. Free UK delivery over £40."),
     "A luminous champagne blonde – golden warmth on a light base, softened by a pearly glow.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.32 Light Golden Pearl Blonde is a unisex professional permanent hair colour that sets golden-pearl warmth on a level 8 light blonde. "
     "Gold (.3) gives the shade its brightness, and pearl (.2) adds a delicate, light-reflecting sheen, so the result feels airy and expensive rather than yellow. "
     "It is a salon-grade colour with full grey coverage, mixed with Revlonissimo Colorsmetique Creme Peroxide in the usual ratio.",
     [perm_how("Mix 1 part 8.32 with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply to dry, unwashed hair.")],
     specs("8.32 Light Golden Pearl Blonde (level 8, golden + pearl)", "Unisex", "Soft, warm champagne blondes"),
     [("Champagne glow", "gold and pearl combine for a bright yet soft light blonde."),
      ("Full grey coverage", "a salon-grade permanent formula."),
      ("Flattering warmth", "lifts the complexion without looking brassy."),
      ("Lighter sister of 7.32", "choose 8.32 for a brighter, lighter version of the same tone.")],
     [("Who suits 8.32?", "It flatters anyone with light brown to dark blonde hair who wants a warm but refined blonde, especially with warm or neutral skin tones."),
      ("How is it different from a plain golden blonde?", "The pearl secondary reflect softens the gold and adds sheen, so it looks more champagne than yellow."),
      ("How long does processing take?", "About 50 minutes on uncoloured hair (20 minutes on lengths, then 30 more once the roots are applied) and around 30 minutes for a regrowth retouch.")],
     "done",
     BASE_SRC + "8.32 Light Golden Pearl Blonde: Superdrug marketplace listing (EAN 7501073184336 match; salon-grade permanent colour, golden-pearl warmth on a light blonde base, full grey coverage) + supplier name; .3/.2 reflect naming per Revlon/Superdrug shade names. "
     "Supplier typo 'Peral' corrected. Supplier stock 3, qty 1. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 8.7MN
item("7501015912010", "Revlon Revlonissimo Colorsmetique 60ml – 8.7MN Light Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Naturals", "Grey Coverage"],
     ("Revlon Colorsmetique 60ml 8.7MN Light Blonde – Natural Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 8.7MN Light Blonde, a permanent natural shade for long-lasting light blonde and grey cover. Free UK delivery over £40."),
     "A luminous, long-lasting light blonde from the MN shades of Revlon's Naturals collection.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.7MN Light Blonde is a unisex professional permanent hair colour from the Colorsmetique Naturals collection, which Revlon offers in standard, High Coverage, DN and MN versions. "
     "8.7MN sits at level 8 for a bright, light blonde and is sold for long-lasting colour that covers grey from root to tip while keeping tones balanced rather than brassy. "
     "The creamy texture applies easily for full-head colour or regrowth touch-ups, and it is mixed with Revlonissimo Colorsmetique Creme Peroxide.",
     [perm_how("Mix 1 part 8.7MN with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl; apply to dry hair.")],
     specs("8.7MN Light Blonde (level 8, Naturals MN shade)", "Unisex", "Light blonde with grey coverage"),
     [("Grey coverage", "made to cover grey from roots to ends."),
      ("Balanced blonde", "helps keep a level 8 result from turning brassy."),
      ("Creamy application", "easy to apply for full-head colour or quick root touch-ups."),
      ("Part of the Naturals family", "pairs naturally with Revlon's 8, HC 8 and 8 DN shades.")],
     [("Is 8.7MN the same as '8.7MN Light Blonde Maximum'?", "Yes – some suppliers add 'Maximum' to the name; the shade code 8.7MN identifies the same Colorsmetique colour."),
      ("Is it good for touch-ups?", "Yes. Apply to the regrowth for 20–25 minutes, then comb through the lengths for the final 5–10 minutes."),
      ("Which developer should I use?", "Revlonissimo Colorsmetique Creme Peroxide, mixed 1 part colour to 1½ parts developer; the strength depends on how much lift and coverage you need.")],
     "done",
     BASE_SRC + "8.7MN: brand Naturals ingredient sheet lists 8.7 MN; Glamot ('8.7 MN Light Blonde', naturals); Welzo (EAN 7501015912010 match; long-lasting, covers grey roots to ends, creamy, touch-ups, reduces brassiness) + Red Label Outlet UK ('8.7MN Light Blonde', permanent). "
     "Welzo 'ammonia-free' and 'ash blonde' claims NOT used (conflict with permanent cream range / unconfirmed). Meaning of 'MN' not stated anywhere – not explained. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 9SN (needs review)
item("7501073184657", "Revlon Revlonissimo Colorsmetique 60ml – 9SN Very Light Blonde", "Unisex", 5,
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Very Light Blonde", "Level 9"],
     ("Revlon Colorsmetique 60ml 9SN Very Light Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 9SN Very Light Blonde, a permanent cream colour for a soft, airy, natural pale blonde. Free UK delivery over £40."),
     "An airy, very light natural blonde that brightens without looking artificial.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9SN Very Light Blonde is a unisex professional permanent hair colour at level 9, one step below the palest blondes in the range. "
     "As a natural shade it focuses on clean, believable lightness rather than a strong warm or cool reflect, giving vibrant, long-lasting colour with depth and shine. "
     "It is mixed with Revlonissimo Colorsmetique Creme Peroxide; on darker starting colours a higher-strength developer or pre-lightening may be needed, so a strand test is essential.",
     [perm_how("Mix 1 part 9SN with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply to dry hair.")],
     specs("9SN Very Light Blonde (level 9, natural)", "Unisex", "Bright, natural-looking pale blonde"),
     [("Natural brightness", "a level 9 that reads as sunny lightness, not dye."),
      ("Depth and shine", "long-lasting permanent colour with a glossy finish."),
      ("Grey blending", "a light natural shade that softens the look of regrowth."),
      ("Professional control", "Revlon's standard ratio and timings.")],
     [("How light is level 9?", "Very light blonde – lighter than 8 Light Blonde and just below level 10, the palest depth."),
      ("Will 9SN lift brown hair to very light blonde?", "Not reliably in one step: lift depends on your starting colour and the developer used, and dark brown hair usually needs lightening first."),
      ("Is the result warm or cool?", "It is a natural shade aiming for a neutral blonde; underlying warmth from lifted dark hair can show, which a colourist can correct with a toner.")],
     "needs-review",
     "NEEDS REVIEW: 9SN found only on Red Label Outlet UK ('9SN Very Light Blonde', 60ml permanent, vibrant long-lasting colour, depth and shine; skin test 48h) – not in Revlon's own Naturals chart (9, HC 9, 9 DN); 'SN' meaning unknown; kept general. Confirm pack when photos arrive. "
     + BASE_SRC + "EAN not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Very Light Beige Blonde (needs review)
item("7501073184367", "Revlon Revlonissimo Colorsmetique 60ml – Very Light Beige Blonde", "Women", 5,
     [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Beige Blonde", "Level 9"],
     ("Revlon Colorsmetique 60ml Very Light Beige Blonde – Colour for Women",
      "Shop Revlon Colorsmetique 60ml in Very Light Beige Blonde, a permanent colour for women wanting a creamy, sandy pale blonde. Free UK delivery over £40."),
     "A soft, creamy beige blonde – pale, understated and quietly sophisticated.",
     "Revlon Revlonissimo Colorsmetique 60ml in Very Light Beige Blonde is a professional permanent hair colour for women, at the very light blonde (level 9) depth. "
     "Beige blondes sit between warm and cool, so the result is a sandy, creamy pale blonde that avoids both obvious yellow and stark ash. "
     "It is mixed with Revlonissimo Colorsmetique Creme Peroxide and processed using the range's standard timings; very dark hair may need pre-lightening to reach this depth.",
     [perm_how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl and apply to dry hair.")],
     specs("Very Light Beige Blonde (level 9, beige)", "Women", "Soft, sandy pale blondes"),
     [("Understated tone", "a creamy beige that is neither brassy nor icy."),
      ("Pale and polished", "very light depth for a fresh, bright look."),
      ("Permanent results", "lasting colour mixed with Creme Peroxide."),
      ("Salon routine", "Revlon's step-by-step first-colour and retouch timings.")],
     [("Is a beige blonde warm or cool?", "Beige sits in between – soft enough to avoid ashy greyness but more muted than a golden blonde."),
      ("Which shade number is this?", "The supplier lists it without a shade number. Check the code printed on the tube before mixing, especially if you are matching an existing formula."),
      ("Can I reach this shade from dark brown hair?", "Not in one step with a permanent colour alone – dark hair usually needs lightening first, so consult a colourist and strand test.")],
     "needs-review",
     "NEEDS REVIEW: supplier name has no shade number; EAN 7501073184367 not found online. Likely 9.23 Very Light Pearly Beige Blonde (Red Label Outlet UK) or similar, but not confirmable – title kept as supplier name, level 9 inferred from 'Very Light'. "
     "Identify code from the pack photos and retitle. " + BASE_SRC + "Supplier gender Women kept.")

write_outputs(OUT)
