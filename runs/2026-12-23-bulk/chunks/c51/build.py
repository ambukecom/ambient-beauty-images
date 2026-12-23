import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
CREAM = {"product-form": ["Cream"]}
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c51"
ITEMS = {i["barcode"]: i for i in json.load(open(OUT + "/items.json"))}

def item(bc, shade, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    it = ITEMS[bc]
    title = f"Revlon Revlonissimo Colorsmetique 60ml – {shade}"
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=it["gender"], cat=TAXON["hair-color"],
        price=it["price"], cmp=None, qty=it["qty"], form="Hair Colourant", size="60", unit="ml", gpc=GPC["hair-care"],
        tags=[RV, it["gender"], "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour"] + tags,
        seo=seo, mf=CREAM, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
SAFETY = ("Carry out a skin allergy alert test 48 hours before every application and a strand test before colouring, exactly as described in the leaflet supplied "
          "with the product, and follow all of its safety warnings. Not for use on anyone under 16.")
def perm_how(first):
    return how(first,
               "On natural, previously uncoloured hair, apply to the lengths and ends first for 20 minutes, then to the roots for a further 30 minutes – 50 minutes in total.",
               "For a regrowth retouch, apply to the roots for 20–25 minutes and bring the colour through the lengths for the last 5–10 minutes.",
               "Add a little warm water, emulsify, rinse until the water runs clear, then shampoo and condition.", SAFETY)
MIX = "Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl"
def specs(shade, typ, best):
    return [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", shade), ("Product Type", typ),
            ("Size", "60ml / 2 fl oz"), ("Gender", "Women"), ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", best)]
PERM = "Permanent cream hair colour"

CS_SRC = ("Colorsmetique facts: permanent 60ml cream colour, mix 1:1½ with Creme Peroxide, up to 100% grey coverage = revlonprofessional.com colour charts (as used in c48) + Glamot shade-family pages (cools/goldens/coppers: 1:1.5, up to 100% grey); "
          "timings 20+30 min / retouch 20–25 + 5–10 = brand charts (Glamot gives 30–45 min – brand chart wording kept); allergy test 48 h before each use + not under 16 = Glamot + Red Label Outlet UK ('skin allergy test 48 hours before colouring'). "
          "KER-HA / metal-protection claims left out: 7501 (Mexico) EAN prefix, pack may be a Latin-American version – check pack wording when photos arrive. Supplier gender Women kept. ")

# 1 ---------------------------------------------------------------- 8.2
item("7501073184060", "8.2 Light Iridescent Blonde", ["Iridescent Blonde", "Level 8", "Cool Blonde"],
     ("Revlon Colorsmetique 60ml 8.2 Light Iridescent Blonde – Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.2 Light Iridescent Blonde, a permanent cream colour for a soft, cool, pearly light blonde shade."),
     "A light blonde with a pearly iridescent reflect that keeps warmth at bay for a soft, luminous finish.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.2 Light Iridescent Blonde is a professional permanent hair colour for women, sitting at level 8 with an iridescent (.2) primary reflect. "
     "Where a plain level 8 can turn brassy, the iridescent tone counteracts yellow-gold undertones and gives the blonde a cool, softly glowing, pearl-like sheen. "
     "It belongs to Revlon's iridescent blonde scale, which runs from 7.2 up to 10.2, and like the rest of the permanent range it offers up to 100% grey coverage. "
     "The creamy formula is mixed with Creme Peroxide for an even result from root to tip.",
     [perm_how(MIX + ", choosing the developer strength according to the starting level and the lift required.")],
     specs("8.2 Light Iridescent Blonde (level 8, iridescent)", PERM, "Cool, pearly light blonde without brassiness"),
     [("Pearly coolness", "an iridescent reflect that softens yellow tones for a polished blonde."),
      ("Wearable depth", "level 8 is light enough to look bright yet easy to maintain."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for permanent shades."),
      ("Salon-standard routine", "a simple 1:1½ mix with clear first-colour and retouch timings.")],
     [("What does the .2 in 8.2 mean?", "The first number is the depth (8 = light blonde) and .2 is the iridescent reflect, which gives a cool, pearly tone instead of golden warmth."),
      ("Is 8.2 darker than 9.2?", "Yes. 8.2 is one level deeper than 9.2 Very Light Iridescent Blonde, so it gives a slightly richer blonde with the same pearly reflect."),
      ("Will it lighten dark brown hair to level 8?", "Lift depends on your starting colour and the Creme Peroxide strength. Very dark hair may need pre-lightening, so take a strand test first.")],
     "done",
     CS_SRC + "8.2 Light Iridescent Blonde: shade name = Glamot cools list + Red Label Outlet UK + Welzo ('8.2 Light Iridescent Blonde 2 oz') + Galaxus ('8.2 Light Blonde Irisé'); iridescent scale 7.2–10.2 = brand iridescent chart (c48 research). EAN 7501073184060 not found online.")

# 2 ---------------------------------------------------------------- 8.23
item("7501073184312", "8.23 Light Pearly Beige Blonde", ["Beige Blonde", "Level 8", "Pearl Blonde"],
     ("Revlon Colorsmetique 60ml 8.23 Light Pearly Beige Blonde – Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.23 Light Pearly Beige Blonde, a permanent colour blending pearl and gold for a soft beige blonde."),
     "A soft beige blonde where a pearly reflect meets a touch of gold for a creamy, balanced finish.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.23 Light Pearly Beige Blonde is a professional permanent hair colour for women, combining a level 8 light blonde base with an iridescent (.2) primary reflect and a golden (.3) secondary reflect. "
     "Together the two tones create a beige effect – neither icy nor yellow – that flatters a wide range of skin tones and reads as natural, expensive-looking blonde. "
     "Some retailers list the same code as Light Iridescent Golden Blonde; it is the same pearl-and-gold balance described in a different way. "
     "It is mixed with Creme Peroxide and offers up to 100% grey coverage, according to Revlon.",
     [perm_how(MIX + "; select the developer volume to suit the lift you need.")],
     specs("8.23 Light Pearly Beige Blonde (level 8, iridescent-golden)", PERM, "Natural-looking beige blondes"),
     [("Balanced beige", "pearl cools the gold just enough for a soft, creamy blonde."),
      ("Flattering on most skin tones", "sits between cool and warm, so it rarely looks harsh."),
      ("Rich, even colour", "a creamy formula for consistent results root to tip."),
      ("Covers grey", "up to 100% grey coverage, according to Revlon.")],
     [("Is 8.23 warm or cool?", "Neutral-leaning. The pearly .2 reflect leads and the golden .3 adds a hint of warmth, giving a soft beige rather than a cool ash or a strong gold."),
      ("Is this the same as 'Light Iridescent Golden Blonde'?", "Yes – shade 8.23 appears under both names. 'Pearly beige' describes the result; 'iridescent golden' describes the two reflects."),
      ("How long should I leave it on for a root touch-up?", "Apply to the regrowth for 20–25 minutes, then comb through the lengths for the final 5–10 minutes.")],
     "done",
     CS_SRC + "8.23: 'Light Pearly Beige Blonde' = supplier name; same code listed as 'Light Iridescent Golden Blonde' by Glamot cools list + Promofarma ('Colorsmetique 8.23 60ml'). Beige/skin-tone wording is general styling copy. EAN 7501073184312 not found online.")

# 3 ---------------------------------------------------------------- 8.3
item("7501073184213", "8.3 Light Golden Blonde", ["Golden Blonde", "Level 8", "Warm Blonde"],
     ("Revlon Colorsmetique 60ml 8.3 Light Golden Blonde – Permanent Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.3 Light Golden Blonde, a permanent cream colour for a warm, sunny, honey-toned light blonde."),
     "A sunny, honey-gold light blonde that brings warmth and radiance back to the hair.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.3 Light Golden Blonde is a professional permanent hair colour for women, pairing a level 8 light blonde with a pure golden (.3) reflect. "
     "It is part of Revlon's golden family, designed for radiant, sun-kissed tones, and is the shade to reach for when a blonde looks flat or too ashy and needs life. "
     "The gold gives a soft honeyed glow that catches the light, while the permanent formula delivers up to 100% grey coverage. "
     "Mix it with Creme Peroxide and process according to Revlon's timings.",
     [perm_how(MIX + ", choosing the Creme Peroxide strength for the lift and coverage required.")],
     specs("8.3 Light Golden Blonde (level 8, golden)", PERM, "Warm, sun-kissed light blondes"),
     [("Sun-kissed warmth", "a pure golden reflect for a bright, honeyed blonde."),
      ("Revives flat blonde", "adds warmth and glow to hair that looks dull or ashy."),
      ("Grey coverage", "up to 100%, according to Revlon."),
      ("Year-round favourite", "a warm blonde that looks fresh in summer and cosy in winter.")],
     [("How golden is 8.3?", "It has a single golden reflect, so the result is clearly warm and honey-toned without moving into copper."),
      ("What is the difference between 8.3 and 8.31?", "8.3 is pure gold; 8.31 adds an ash secondary reflect that softens the warmth into a beige blonde."),
      ("Can 8.3 brighten brassy orange hair?", "Not on its own – gold adds warmth rather than neutralising it. For brassiness, a colourist would usually choose an ash or iridescent shade instead.")],
     "done",
     CS_SRC + "8.3 Light Golden Blonde: shade name = Glamot goldens list (radiant, sun-kissed tones) + Nutritienda ('Colorsmetique 8.3 Light Golden Blonde 60ml') + supplier name. EAN 7501073184213 not found online.")

# 4 ---------------------------------------------------------------- 8.31
item("7501073184329", "8.31 Light Beige Blonde", ["Beige Blonde", "Level 8", "Golden Ash"],
     ("Revlon Colorsmetique 60ml 8.31 Light Beige Blonde – Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.31 Light Beige Blonde, a permanent colour mixing gold and ash for a soft, sandy beige blonde."),
     "A sandy, golden-ash light blonde for a soft beige tone that looks naturally sun-lightened.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.31 Light Beige Blonde is a professional permanent hair colour for women, with a level 8 base, a golden (.3) primary reflect and an ash (.1) secondary reflect. "
     "The gold gives warmth and the ash keeps it in check, so the finish is a muted, sandy beige rather than a bright yellow-gold. "
     "Revlon's golden range lists this code as Light Golden Ash Blonde, which describes exactly how the beige effect is built. "
     "It is mixed with Creme Peroxide and gives up to 100% grey coverage, according to Revlon.",
     [perm_how(MIX + "; pick the developer strength according to the starting level of the hair.")],
     specs("8.31 Light Beige Blonde / Light Golden Ash Blonde (level 8)", PERM, "Soft, sandy beige blondes"),
     [("Sandy, natural beige", "golden warmth softened by ash for an understated blonde."),
      ("Low-maintenance tone", "muted reflects that grow out gently."),
      ("Covers grey", "up to 100% grey coverage, per Revlon."),
      ("Professional precision", "clear mixing ratio and processing guidance.")],
     [("Is 'Light Beige Blonde' the same as 'Light Golden Ash Blonde'?", "Yes. Both names are used for shade 8.31 – the golden and ash reflects combine to create the beige result."),
      ("How does 8.31 differ from 8.23?", "8.31 is built from gold and ash for a sandy beige, while 8.23 uses pearl and gold for a creamier, slightly cooler beige."),
      ("Will it cover stubborn grey?", "Revlon states up to 100% grey coverage for its permanent shades; very resistant grey is best assessed by a colourist with a strand test.")],
     "done",
     CS_SRC + "8.31: 'Light Beige Blonde' = supplier + Red Label Outlet UK ('8.31 Light Beige Blonde 60ml'); Glamot goldens list = '8.31 Light Golden Ash Blonde'. EAN 7501073184329 not found online.")

# 5 ---------------------------------------------------------------- 8.34 Coppery Gold
item("7501073184343", "8.34 Light Coppery Gold Blonde", ["Copper Blonde", "Level 8", "Golden Copper"],
     ("Revlon Colorsmetique 60ml 8.34 Light Coppery Gold Blonde – Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.34 Light Coppery Gold Blonde, a permanent colour for a warm, strawberry-gold light blonde result."),
     "A glowing strawberry-gold blonde, where rich gold leads and a hint of copper adds warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.34 Light Coppery Gold Blonde is a professional permanent hair colour for women, with a level 8 light blonde base, a golden (.3) primary reflect and a copper (.4) secondary reflect. "
     "Gold comes first, so the result stays blonde, while the touch of copper adds a warm, strawberry-blonde glow that looks vibrant in daylight. "
     "Retailers also list the code as Light Golden Copper Blonde, and Revlon offers it among its warm golden shades. "
     "It is mixed with Creme Peroxide and gives up to 100% grey coverage, according to Revlon.",
     [perm_how(MIX + ", choosing the developer strength for the result required.")],
     specs("8.34 Light Coppery Gold Blonde (level 8, golden-copper)", PERM, "Warm strawberry-gold blondes"),
     [("Strawberry-gold glow", "gold-led warmth with a subtle copper sparkle."),
      ("Vibrant shine", "warm reflects that catch the light beautifully."),
      ("Grey coverage", "up to 100%, according to Revlon."),
      ("Autumn-ready", "a cosy warm blonde for a seasonal refresh.")],
     [("Is 8.34 a copper or a blonde?", "It is a warm blonde. Gold is the main reflect and copper the secondary one, so it reads as strawberry-gold rather than a full copper."),
      ("How is it different from 8.4 Light Copper Blonde?", "8.4 has copper as its only reflect for a more obvious copper, while 8.34 leads with gold for a softer, blonder warmth."),
      ("Will the copper fade quickly?", "It is a permanent colour, so it grows out rather than washing out; using colour-care shampoo helps keep warm reflects vivid.")],
     "done",
     CS_SRC + "8.34 Light Coppery Gold Blonde: name = supplier + Red Label Outlet UK (permanent, warm undertones, 'Ideal for: Women'); same code = Glamot goldens ('8.34 Light Golden Copper Blonde') + Galaxus ('8.34 Light Blonde Gold Copper'). "
     "Note: supplier also has 8.34 'Light Hazel Blonde' under another EAN (7501073180581) – both created; check packs. EAN 7501073184343 not found online.")

# 6 ---------------------------------------------------------------- 8.34 Hazel
item("7501073180581", "8.34 Light Hazel Blonde", ["Hazel Blonde", "Level 8", "Warm Blonde"],
     ("Revlon Colorsmetique 60ml 8.34 Light Hazel Blonde – Permanent Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.34 Light Hazel Blonde, a permanent cream colour for a warm, nutty, golden light blonde with depth."),
     "A warm hazel blonde with nutty golden depth and a soft coppery glimmer.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.34 Light Hazel Blonde is a professional permanent hair colour for women, giving a level 8 light blonde with warm, golden undertones. "
     "In Revlon's numbering, .34 pairs a golden primary reflect with a copper secondary reflect, which here is described as hazel – a toasted, nutty warmth that looks natural rather than red. "
     "It suits anyone who wants a light blonde with more richness than a plain gold, especially on hair that tends to look flat. "
     "It is mixed with Creme Peroxide and processed like the rest of the permanent range.",
     [perm_how(MIX + "; the developer strength depends on the lift and coverage needed.")],
     specs("8.34 Light Hazel Blonde (level 8, golden-copper)", PERM, "Warm, nutty light blondes"),
     [("Toasted warmth", "a hazel tone that adds depth to light blonde."),
      ("Natural-looking", "warm without tipping into obvious red."),
      ("Shine and vibrancy", "salon-quality colour with a glossy finish."),
      ("Professional permanent colour", "long-lasting results from a familiar 1:1½ mix.")],
     [("What does 'hazel' blonde look like?", "A light blonde with warm golden undertones and a soft coppery hint, giving a nutty, toasted finish."),
      ("Is this the same shade as 8.34 Light Coppery Gold Blonde?", "Both carry the 8.34 code (golden-copper on level 8) but are sold under different names and barcodes; check the pack shade name to match an existing formula."),
      ("Do I need to do an allergy test?", "Yes – carry out a skin allergy alert test 48 hours before every application, as the instructions leaflet in the box describes.")],
     "needs-review",
     "NEEDS REVIEW: same shade code 8.34 as 'Light Coppery Gold Blonde' (EAN 7501073184343) but different name and EAN – possibly a newer pack/formula version (7501073180xxx range); not a store duplicate (no product with either EAN). "
     "Shade: 'Light Hazel Blonde', warm golden undertones, for women, 48h allergy test = Red Label Outlet UK (only source with this name); .34 = gold + copper = Glamot goldens + Galaxus 8.34. Confirm name/pack when photos arrive. " + CS_SRC + "EAN 7501073180581 not found online.")

# 7 ---------------------------------------------------------------- 8.4
item("7501073183940", "8.4 Light Copper Blonde", ["Copper Blonde", "Level 8", "Copper Hair Colour"],
     ("Revlon Colorsmetique 60ml 8.4 Light Copper Blonde – Permanent Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8.4 Light Copper Blonde, a permanent colour for a vivid, glowing copper on a light blonde base."),
     "A bright, light copper blonde that delivers vivid, fiery warmth with plenty of shine.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.4 Light Copper Blonde is a professional permanent hair colour for women, from Revlon's copper family. "
     "It combines a level 8 light blonde depth with a pure copper (.4) reflect, so the result is a clear, luminous copper – lighter and brighter than the level 7 and 6 coppers. "
     "Revlon designs its coppers for vibrant, rich tones that stay intense wash after wash, and the permanent range offers up to 100% grey coverage. "
     "Mix with Creme Peroxide and follow the standard Colorsmetique timings.",
     [perm_how(MIX + ", choosing the developer strength for the lift you need.")],
     specs("8.4 Light Copper Blonde (level 8, copper)", PERM, "Bright, light copper and ginger looks"),
     [("Vivid copper", "a pure copper reflect for a clear, fiery result."),
      ("Light and luminous", "level 8 depth keeps the copper bright rather than dark."),
      ("Long-lasting intensity", "Revlon's coppers are designed to stay rich after washing."),
      ("Grey coverage", "up to 100%, according to Revlon.")],
     [("How bright is 8.4?", "It is a light, vivid copper – think ginger or light auburn-blonde – with copper as its only reflect."),
      ("Can I make it softer?", "A colourist may mix it with a natural or golden level 8 for a gentler copper; always strand test a custom mix."),
      ("Is it suitable for covering grey?", "Revlon states up to 100% grey coverage for its permanent shades, though grey hair can take bright coppers more vividly than pigmented hair.")],
     "done",
     CS_SRC + "8.4 Light Copper Blonde: shade code in brand coppers chart PDF (revlonprofessional.com) + Glamot coppers list ('8.4 Light Copper Blonde'; vibrant, long-lasting copper) + Galaxus ('8.4 Light Blonde Copper'). C5 molecule claim left out. EAN 7501073183940 not found online.")

# 8 ---------------------------------------------------------------- 8SN
item("7501073184640", "8SN Light Blonde", ["Natural Blonde", "Level 8", "Light Blonde"],
     ("Revlon Colorsmetique 60ml 8SN Light Blonde – Permanent Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 8SN Light Blonde, a permanent cream colour for an even, natural-looking level 8 light blonde shade."),
     "A clean, natural light blonde for even colour with a soft, conditioned feel.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8SN Light Blonde is a professional permanent hair colour for women, giving a level 8 light blonde from the natural-toned side of the range. "
     "It is designed to deposit even colour and contains a conditioning complex that leaves hair feeling softer, shinier and easier to manage after colouring. "
     "As a natural level 8, it is a versatile base for refreshing a light blonde without strong warm or cool reflects. "
     "Mix it with Revlonissimo Colorsmetique Creme Peroxide and follow the pack instructions for processing.",
     [perm_how(MIX + ", choosing the developer strength according to your starting level.")],
     specs("8SN Light Blonde (level 8)", PERM, "Even, natural-looking light blonde"),
     [("Even colour", "deposits consistent colour from roots to ends."),
      ("Conditioning complex", "hair feels softer and shinier after colouring."),
      ("Versatile natural tone", "an easy, everyday light blonde."),
      ("Fewer touch-ups", "long-lasting permanent colour.")],
     [("What tone is 8SN?", "It is a level 8 light blonde without strong warm or cool reflects, for a natural-looking result."),
      ("Is 8SN the same as plain shade 8?", "It is sold as a separate shade with its own code; check the pack shade chart before swapping it into an existing formula."),
      ("Will it leave my hair dry?", "It contains a conditioning complex intended to leave hair softer, shinier and more manageable; follow with conditioner after rinsing.")],
     "needs-review",
     "NEEDS REVIEW: only one source found – Welzo (EAN 7501073184640 match: 'Colorsmetique 8 SN Light Blonde 60ml for women', even colour, conditioning complex, softer/shinier/manageable, longer-lasting, metal-contaminant protection). "
     "Meaning of 'SN' not confirmed (brand naturals chart lists 8, HC 8, 8.7 MN, 8 DN – no SN) – described only as level 8 natural-looking light blonde; confirm on pack. Grey-coverage claim left out. " + CS_SRC)

# 9 ---------------------------------------------------------------- 9.01
item("7501073184138", "9.01 Very Light Natural Ash Blonde", ["Ash Blonde", "Level 9", "Natural Ash"],
     ("Revlon Colorsmetique 60ml 9.01 Very Light Natural Ash Blonde",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 9.01 Very Light Natural Ash Blonde, a permanent colour for a fresh, softly cool very light blonde."),
     "A very light blonde with a gentle natural-ash balance for a fresh, understated coolness.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9.01 Very Light Natural Ash Blonde is a professional permanent hair colour for women, from Revlon's cool family of shades. "
     "The 0 after the level adds a natural base and the 1 adds a soft ash reflect, so the result is a very light blonde that is cool but not stark – ideal when a pure ash would look too grey. "
     "Revlon's cool shades are designed to neutralise warm undertones, from subtle to intense, and 9.01 sits at the subtle end. "
     "It is mixed with Creme Peroxide and offers up to 100% grey coverage, according to Revlon.",
     [perm_how(MIX + "; choose the developer strength for the lift required.")],
     specs("9.01 Very Light Natural Ash Blonde (level 9, natural-ash)", PERM, "Soft, natural-looking cool blondes"),
     [("Subtle coolness", "a natural base softens the ash for a believable blonde."),
      ("Tames mild warmth", "gently neutralises golden undertones."),
      ("Grey blending", "up to 100% grey coverage, per Revlon."),
      ("Versatile", "a reliable base for very light, everyday blondes.")],
     [("What is the difference between 9.01 and 9.1?", "9.01 has a natural base with a soft ash reflect, giving a gentler coolness; 9.1 is a pure ash for a more noticeably cool result."),
      ("Will 9.01 look grey or flat?", "The natural base is there to prevent that – the ash cools the blonde while the natural tone keeps it soft and dimensional."),
      ("Can it be used on pre-lightened hair?", "It is a permanent oxidative colour, not a toner. Ask a colourist about the right developer before applying it over lightened hair.")],
     "done",
     CS_SRC + "9.01 Very Light Natural Ash Blonde: shade name = Glamot cools list (cool shades neutralise warm undertones, subtle to intense) + supplier name; sibling 8.01 'Light Natural Ash' = Superdrug + Galaxus (same naming pattern); level 9 = Galaxus 'Colorsmetique 9 Very Light Blonde'. EAN 7501073184138 not found online.")

# 10 --------------------------------------------------------------- 9.1
item("7501073184152", "9.1 Very Light Ash Blonde", ["Ash Blonde", "Level 9", "Cool Blonde"],
     ("Revlon Colorsmetique 60ml 9.1 Very Light Ash Blonde – Hair Colour",
      "Shop Revlon Revlonissimo Colorsmetique 60ml in 9.1 Very Light Ash Blonde, a permanent colour for a crisp, cool, very light ash blonde free of brass."),
     "A crisp, cool very light ash blonde that keeps yellow and gold undertones firmly in check.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9.1 Very Light Ash Blonde is a professional permanent hair colour for women, with a level 9 base and a pure ash (.1) reflect. "
     "Ash is the classic tone for neutralising warmth, so 9.1 gives a clean, bright, cool blonde that avoids brassiness on hair that naturally pulls yellow. "
     "It belongs to Revlon's cool family of shades and is one level deeper than the palest 10.1, giving a little more depth while staying very light. "
     "Mix with Creme Peroxide; Revlon states up to 100% grey coverage for its permanent shades.",
     [perm_how(MIX + ", choosing the developer strength according to the starting level and lift needed.")],
     specs("9.1 Very Light Ash Blonde (level 9, ash)", PERM, "Clean, cool very light blondes"),
     [("Crisp, cool blonde", "a pure ash reflect for a clean, bright result."),
      ("Anti-brass", "neutralises yellow and golden undertones."),
      ("Up to 100% grey coverage", "according to Revlon."),
      ("Clear guidance", "set timings for first colour and retouches.")],
     [("Is 9.1 good for hair that turns yellow?", "Yes – the ash reflect is designed to neutralise warm, yellow undertones for a cleaner blonde."),
      ("How does 9.1 compare with 10.1?", "Both are pure ash blondes; 9.1 is one level deeper than 10.1 Pale Ash Blonde, so it is slightly richer."),
      ("How long does a full first application take?", "About 50 minutes: 20 minutes on the lengths and ends, then a further 30 minutes once the roots are applied.")],
     "done",
     CS_SRC + "9.1 Very Light Ash Blonde: shade name = Glamot cools list ('9.1 Very Light Ash Blonde') + Galaxus AT ('Colorsmetique 9.1 Very Light Blonde Ash') + supplier name. EAN 7501073184152 not found online.")

write_outputs(OUT)
