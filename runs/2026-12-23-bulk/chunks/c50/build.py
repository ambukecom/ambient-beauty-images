import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
CREAM = {"product-form": ["Cream"]}
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c50"
PN = "Revlonissimo Colorsmetique"

def item(bc, title, gender, size, tags, seo, hook, opening, blocks, specs, love, faqs, status, note, qty=5):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price="13.49", cmp=None, qty=qty, form="Hair Colourant", size=size, unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf=CREAM, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def how(*steps): return ("How to Use", ul(list(steps)))
SAFETY = ("Professional use: carry out the skin allergy alert test 48 hours before every application and a strand test, "
          "exactly as described in the instructions in the pack, and follow all of the pack's safety warnings.")

def perm_how():
    return how("In a non-metallic bowl, mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide, choosing the developer strength for the lift and coverage required.",
               "First application on natural hair: apply to the lengths and ends for 20 minutes, then to the roots for a further 30 minutes (50 minutes in total).",
               "Retouch: apply to the regrowth for 20–25 minutes, then work through the lengths and ends for the last 5–10 minutes (30 minutes in total).",
               "Emulsify with a little water, rinse thoroughly, then shampoo and condition.", SAFETY)

def specs(shade, gender, best):
    return [("Brand", RV), ("Product Name", PN), ("Shade", shade), ("Product Type", "Permanent cream hair colour"),
            ("Size", "60ml / 2 fl oz"), ("Gender", gender), ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", best)]

def tags(gender, *extra): return [RV, gender, "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo"] + list(extra)

CS = ("Range facts: permanent cream colour, KER-HA Complex, up to 100% grey coverage, 1 colour : 1½ Creme Peroxide, 20+30 = 50 min first application, retouch 20–25 + 5–10 = 30 min, "
      "shade numbering (first number = level, .1 ash, .2 iridescent, .3 golden, .4 copper; zero before tone = softer, zero after/double level = more intense) = revlonprofessional.com Colorsmetique digital colour charts "
      "(cools-ash-beige, goldens, coppers, mixers) + Glamot (1:1.5 with Creme Peroxide, KER-HA, up to 100% grey, 48h allergy test, not under 16). "
      "Metal-protection/hyaluronic claims left out (EAN 7501 = Mexico prefix, pack may be a regional version – check pack wording when photos arrive). ")

# ---------------------------------------------------------------- 1 7.2 Medium Iridescent Blonde
item("7501073184169", "Revlon Revlonissimo Colorsmetique 60ml – 7.2 Medium Iridescent Blonde", "Women", "60",
     tags("Women", "Permanent Colour", "Iridescent Blonde", "Level 7"),
     ("Revlon Colorsmetique 60ml 7.2 Medium Iridescent Blonde – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 7.2 Medium Iridescent Blonde, a permanent cream colour for a cool, pearly mid blonde. Free UK delivery over £40."),
     "A mid-depth blonde with a soft violet-pearl reflect that keeps warmth and brassiness in check.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.2 Medium Iridescent Blonde is a professional permanent hair colour for women, sitting at level 7 with an iridescent (.2) tone. "
     "In Revlon's numbering, the .2 reflect is violet-based, so this shade gives a medium blonde that reads cool and pearly rather than golden. "
     "It is the deepest of the core iridescent blondes, making it a natural choice for anyone who wants a darker blonde without yellow undertones. "
     "The creamy formula contains Revlon's KER-HA Complex and, according to the brand, offers up to 100% grey coverage.",
     [perm_how()],
     specs("7.2 Medium Iridescent Blonde (level 7, iridescent)", "Women", "Cool, pearly medium blonde results"),
     [("Cool without going ashy-flat", "the iridescent reflect softens yellow while keeping the blonde luminous."),
      ("Grown-up blonde depth", "level 7 suits those who prefer a richer, darker blonde."),
      ("Grey coverage", "Revlon states up to 100% grey coverage for its permanent shades."),
      ("Salon-standard timings", "clear first-application and retouch processing times.")],
     [("Is 7.2 a warm or a cool blonde?", "Cool. The .2 tone is iridescent (violet-based), which counteracts yellow and gives a pearly finish."),
      ("How does 7.2 compare with 8.2 or 9.2?", "They share the same iridescent reflect; 7.2 is the darkest of the three, while 8.2 and 9.2 are progressively lighter blondes."),
      ("Can I mix 7.2 with other Colorsmetique shades?", "Colorsmetique shades are designed to be intermixed by colourists. Keep the total colour to developer at 1 to 1½ and strand-test the custom mix first.")],
     "done",
     CS + "7.2: 'Medium Iridescent Blonde' = Glamot cools shade list; 'Iridescent Blonde' = Shop-Apotheke AT + supplier; brand cools chart numbering (.2 = iridescent/violet) and iridescent blondes 7.2–10.2 (see c48 note). "
     "EAN 7501073184169 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 7.3 Medium Golden Blonde
item("7501073184206", "Revlon Revlonissimo Colorsmetique 60ml – 7.3 Medium Golden Blonde", "Women", "60",
     tags("Women", "Permanent Colour", "Golden Blonde", "Level 7"),
     ("Revlon Colorsmetique 60ml 7.3 Medium Golden Blonde – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 7.3 Medium Golden Blonde, a permanent cream colour for a warm, sunlit honey blonde. Free UK delivery over £40."),
     "A sun-warmed, honeyed mid blonde that brings a soft golden glow to the hair.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.3 Medium Golden Blonde is a professional permanent hair colour for women from the Goldens family of the range. "
     "At level 7 with a golden (.3) tone, it creates a warm, medium blonde that flatters those who want radiance and warmth rather than a cool, ashy finish. "
     "It is a versatile in-between depth: light enough to feel bright, deep enough to look rich and natural. "
     "Like every permanent Colorsmetique shade, it is formulated with the KER-HA Complex and Revlon states up to 100% grey coverage.",
     [perm_how()],
     specs("7.3 Medium Golden Blonde (level 7, golden)", "Women", "Warm, golden medium blonde results"),
     [("Warm radiance", "a golden tone that adds glow and brightness to the complexion."),
      ("Natural-looking depth", "a medium blonde level that looks rich rather than brassy."),
      ("Part of a full golden family", "sits between 6.3 Dark Golden Blonde and 8.3 Light Golden Blonde for easy adjustments."),
      ("Reliable results", "permanent colour with up to 100% grey coverage, according to Revlon.")],
     [("Who suits 7.3 Medium Golden Blonde?", "Anyone wanting a warm, honey-toned medium blonde – it is especially flattering when cool or ashy tones look too stark."),
      ("Will 7.3 turn brassy?", "It is designed to be golden (warm) by nature. If you want warmth without orange, follow the brand timings and developer choice and strand-test first."),
      ("Can I go lighter or darker within the same tone?", "Yes – the Goldens family includes 6.3 Dark Golden Blonde and 8.3 Light Golden Blonde with the same golden reflect.")],
     "done",
     CS + "7.3: 'Medium Golden Blonde' = brand goldens chart (6.3/7.3/8.3 golden blondes); 'Golden Blonde' = Superdrug marketplace listing + supplier. EAN 7501073184206 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 7.4 Medium Copper Blonde
item("7501073185906", "Revlon Revlonissimo Colorsmetique 60ml – 7.4 Medium Copper Blonde", "Unisex", "60",
     tags("Unisex", "Permanent Colour", "Copper Blonde", "Level 7"),
     ("Revlon Colorsmetique 60ml 7.4 Medium Copper Blonde – Unisex Colour",
      "Shop Revlon Colorsmetique 60ml in 7.4 Medium Copper Blonde, a permanent cream colour for a bright, autumnal copper blonde. Free UK delivery over £40."),
     "A classic, autumn-bright copper blonde with lively warmth and long-lasting shine.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.4 Medium Copper Blonde is a unisex professional permanent hair colour from the range's Coppers family. "
     "It combines a level 7 medium blonde base with a copper (.4) tone, giving a clear, true copper that is vivid without tipping into red. "
     "It is the core mid-depth copper of the family, a dependable starting point for strawberry-to-ginger looks and for refreshing faded copper. "
     "The creamy permanent formula contains Revlon's KER-HA Complex and, according to the brand, gives up to 100% grey coverage.",
     [perm_how()],
     specs("7.4 Medium Copper Blonde (level 7, copper)", "Unisex", "True copper medium blonde and ginger looks"),
     [("True, clean copper", "a pure copper tone, neither golden-orange nor red-violet."),
      ("A family anchor", "sits between 6.4 Dark Copper Blonde and 8.4 Light Copper Blonde."),
      ("Eye-catching warmth", "lifts the whole look, especially in autumn and winter."),
      ("For anyone", "a unisex shade suited to any copper lover.")],
     [("How does 7.4 differ from 77.40 Intense Light Copper?", "7.4 is the standard copper blonde. 77.40 uses a double level and a trailing zero, which in Revlon's code means a much more intense copper result."),
      ("Will copper fade quickly?", "Copper tones are naturally the most prone to fading; colour-care shampoo and avoiding very hot water help keep them vibrant between retouches."),
      ("Does 7.4 cover grey?", "Revlon states up to 100% grey coverage for its permanent Colorsmetique shades.")],
     "done",
     CS + "7.4: 'Medium Copper Blonde' = brand coppers chart + Glamot coppers shade list + Coifferie product title. Copper-fading care tip = general haircare knowledge, worded generally. "
     "EAN 7501073185906 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 7.41 Hazel Blonde
item("7501073184800", "Revlon Revlonissimo Colorsmetique 60ml – 7.41 Hazel Blonde", "Unisex", "60",
     tags("Unisex", "Permanent Colour", "Hazel Blonde", "Chestnut Ash"),
     ("Revlon Colorsmetique 60ml 7.41 Hazel Blonde – Unisex Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 7.41 Hazel Blonde, a permanent cream colour for a soft, hazelnut-toned medium blonde. Free UK delivery over £40."),
     "A soft, hazelnut-toned medium blonde that balances gentle warmth with a cooling ash touch.",
     "Revlon Revlonissimo Colorsmetique 60ml in 7.41 Hazel Blonde is a unisex professional permanent hair colour at level 7. "
     "Its code pairs a chestnut-copper (.4) primary tone with an ash (.1) secondary tone, so the warmth is present but softened – the result is a natural, hazelnut-like medium blonde rather than a bright copper. "
     "Revlon lists the 7.41 code as Medium Chestnut Ash Blonde in its brunettes family. "
     "It is an easy-wearing shade for anyone after a warm, even blonde-brown with reliable grey coverage.",
     [how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl.",
          "Apply and process for the time stated in the pack instructions – check whether your tube is marked High Coverage (HC), as Revlon gives HC shades their own processing times.",
          "Emulsify, rinse thoroughly, then shampoo and condition.", SAFETY)],
     specs("7.41 Hazel Blonde (level 7, chestnut ash)", "Unisex", "Soft, natural hazelnut blonde and grey coverage"),
     [("Softened warmth", "the ash secondary tone keeps the chestnut warmth subtle and natural."),
      ("Low-maintenance look", "a blonde-brown depth that grows out gently."),
      ("Reliable coverage", "retailers highlight its dependable grey coverage."),
      ("Unisex appeal", "a natural tone that suits anyone.")],
     [("What colour is 7.41 Hazel Blonde?", "A warm, hazelnut-toned medium blonde: chestnut warmth softened by an ash secondary tone."),
      ("Is this the High Coverage version?", "Revlon sells 7.41 as a High Coverage shade, labelled HC on the tube. Check the tube for the HC marking, which tells you which processing times to follow."),
      ("Can I use it on grey hair?", "Yes. It is listed for reliable grey coverage; for very resistant grey, ask a colourist about pre-softening or the HC processing time.")],
     "needs-review",
     "NEEDS REVIEW: brand brunettes chart lists 7.41 only as 'HC 7.41 Medium Chestnut Ash Blonde' (High Coverage) and Shop-Apotheke AT lists 'High Coverage 7.41 Natural Chestnut Blonde' – supplier/Superdrug name has no HC; check pack for HC marking (HC timings: 30 min fine hair / 40 min normal, per brand chart) when photos arrive. "
     "'Hazel Blonde', warm hazelnut tone, reliable grey coverage, permanent cream, professional use = Superdrug marketplace listing (EAN 7501073184800 match) + supplier name. "
     + CS + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Pure Colors 700 Green
item("7501015911976", "Revlon Revlonissimo Colorsmetique Pure Colors 60ml – 700 Green", "Unisex", "60",
     tags("Unisex", "Mixer", "Pure Colors", "Green", "Colour Corrector"),
     ("Revlon Colorsmetique Pure Colors 60ml 700 Green – Colour Mixer",
      "Shop Revlon Colorsmetique Pure Colors 60ml in 700 Green, a permanent mixer colourists use to correct and fine-tune formulas. Free UK delivery over £40."),
     "A concentrated green mixer for colourists who need to tone down unwanted red in a formula.",
     "Revlon Revlonissimo Colorsmetique Pure Colors 60ml in 700 Green is a unisex permanent colour mixer, designed to be added to Revlonissimo Colorsmetique shades rather than applied on its own. "
     "Pure Colors are Revlon's range of neutralising and boosting shades for personalising every in-salon colour service. "
     "Green sits opposite red on the colour wheel, so colourists use a green mixer to soften red tones in a formula and keep a result more neutral. "
     "The amount added depends on the depth of the base shade, and the finished mix is developed with Creme Peroxide like the rest of the permanent range.",
     [how("Add the mixer to a Revlonissimo Colorsmetique shade in the amount given in Revlon's Pure Colors dosage guide – the darker the base level, the more mixer is used.",
          "Mix the combined colour with Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer.",
          "Apply and process as directed in the pack instructions, then emulsify, rinse and shampoo.", SAFETY)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Pure Colors"), ("Shade", "700 Green (mixer)"),
      ("Product Type", "Permanent colour mixer / corrector"), ("Size", "60ml / 2 fl oz"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Softening unwanted red tones in a formula")],
     [("Correction tool", "helps a colourist pull unwanted red out of a result."),
      ("Built for customisation", "part of Revlon's neutralising and boosting Pure Colors."),
      ("Dosed by depth", "Revlon's guide sets how much to add for each base level."),
      ("Range-compatible", "mixes with Revlonissimo Colorsmetique permanent shades.")],
     [("Can I apply 700 Green on its own?", "No – it is a mixer, made to be added to a Revlonissimo Colorsmetique shade, not worn as a stand-alone colour."),
      ("Why would a colourist add green?", "Green is the opposite of red on the colour wheel, so a small amount helps neutralise red tones and keep brown or blonde results more neutral."),
      ("How much should be used?", "Follow Revlon's Pure Colors dosage guide: very little on the lightest bases, more as the base gets darker.")],
     "done",
     "700 Green: shade in the Pure Colors mixer list = brand mixers chart + Glamot mixers shade list ('700 Green'); Pure Colors = 'neutralizing & boosting shades allowing personalization of every in-salon color service', 1:1½ Creme Peroxide, dosage by depth = brand mixers chart; Glamot = 1:1.5, 48h allergy test. "
     "Neither source states what Green neutralises – 'green counteracts red' is general colour-wheel theory, worded as such; processing time left to the pack (brand page shows no number). "
     "EAN 7501015911976 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 77.40 Intense Light Copper
item("7501073183964", "Revlon Revlonissimo Colorsmetique 60ml – 77.40 Intense Light Copper", "Women", "60",
     tags("Women", "Permanent Colour", "Intense Copper", "Copper Hair Colour"),
     ("Revlon Colorsmetique 60ml 77.40 Intense Light Copper – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 77.40 Intense Light Copper, a permanent cream colour for a fiery, high-impact copper. Free UK delivery over £40."),
     "A blazing, high-intensity copper built for vivid, statement-making colour.",
     "Revlon Revlonissimo Colorsmetique 60ml in 77.40 Intense Light Copper is a professional permanent hair colour for women from the Coppers family. "
     "Everything in its code points to intensity: the double level (77) signals Revlon's C5 molecule for a great lasting effect, and the trailing zero after the copper tone (40) marks an intensive result. "
     "The outcome is a saturated, radiant copper at medium blonde depth – far bolder than the standard 7.4 copper. "
     "It is made with Revlon's KER-HA Complex and, according to the brand, gives up to 100% grey coverage.",
     [perm_how()],
     specs("77.40 Intense Light Copper (double level 7, intense copper)", "Women", "Vivid, fiery copper statements"),
     [("Maximum impact", "one of the most intense coppers in the Colorsmetique palette."),
      ("Built to last", "Revlon links double-level shades to its C5 molecule for lasting colour."),
      ("Rich, even tone", "saturated copper from roots to ends."),
      ("Autumn showstopper", "a striking choice for seasonal colour changes or a bold refresh.")],
     [("What does the double '77' mean?", "In Revlon's code, a double level indicates the C5 molecule for a great lasting effect, and the zero after the tone (40) signals an intensive result."),
      ("Is 77.40 more orange or more red?", "It is a copper – a vivid orange-gold warmth – rather than a red; for red-violet tones look at Colorsmetique's reds or burgundies."),
      ("How do I keep intense copper bright?", "Use colour-care products and lukewarm water, and refresh the lengths at retouch time as directed by your colourist.")],
     "done",
     CS + "77.40: 'Intense Light Copper' = brand coppers chart (double level = C5 molecule, 'great lasting effect'; trailing zero = intensive) + Glamot coppers list + Red Label Outlet UK (60ml, permanent, women). "
     "Fade-care tip worded generally. EAN 7501073183964 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 7 8.01 Light Natural Ash Blonde
item("7501073184121", "Revlon Revlonissimo Colorsmetique 60ml – 8.01 Light Natural Ash Blonde", "Unisex", "60",
     tags("Unisex", "Permanent Colour", "Ash Blonde", "Level 8"),
     ("Revlon Colorsmetique 60ml 8.01 Light Natural Ash Blonde – Unisex",
      "Shop Revlon Colorsmetique 60ml in 8.01 Light Natural Ash Blonde, a permanent cream colour for a soft, subtly cool light blonde. Free UK delivery over £40."),
     "A light blonde with just a whisper of ash – soft, natural and gently cool.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.01 Light Natural Ash Blonde is a unisex professional permanent hair colour at level 8. "
     "The .01 code means a natural base with a soft ash tone: in Revlon's zero rule, a zero before the tone gives a softer final result, so this shade cools gently instead of looking grey or flat. "
     "It is ideal for anyone who wants a believable, light blonde that leans neither golden nor strongly ashy. "
     "The permanent formula contains the KER-HA Complex, and Revlon states up to 100% grey coverage.",
     [perm_how()],
     specs("8.01 Light Natural Ash Blonde (level 8, natural ash)", "Unisex", "Soft, natural, lightly cool blondes"),
     [("Subtle coolness", "a soft ash touch that keeps light blonde fresh without looking grey."),
      ("Believable result", "the natural base gives a lived-in, natural-looking blonde."),
      ("Grey blending", "permanent colour with up to 100% grey coverage, per Revlon."),
      ("Suits anyone", "a unisex shade for natural light blonde looks.")],
     [("What is the difference between 8.01 and 8.1?", "Both are level 8 ash blondes. The zero in 8.01 makes the ash softer and more natural, while 8.1 gives a more pronounced ash result."),
      ("Will 8.01 neutralise strong yellow?", "Its ash is deliberately soft, so it is best for natural-looking results; for stronger neutralising choose a fuller ash such as 8.1."),
      ("Is it suitable for men?", "Yes – it is a unisex shade, and a natural ash finish works well on short and long hair alike.")],
     "done",
     CS + "8.01: 'Light Natural Ash Blonde' = brand cools-ash-beige chart + Glamot cools list + Superdrug listing title (8.01 Light Natural). Zero rule = brand coppers/goldens charts numbering key. "
     "EAN 7501073184121 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 8.04 Light Natural Copper Blonde
item("7501073184008", "Revlon Revlonissimo Colorsmetique 60ml – 8.04 Light Natural Copper Blonde", "Women", "60",
     tags("Women", "Permanent Colour", "Copper Blonde", "Strawberry Blonde"),
     ("Revlon Colorsmetique 60ml 8.04 Light Natural Copper Blonde – Colour",
      "Shop Revlon Colorsmetique 60ml in 8.04 Light Natural Copper Blonde, a permanent cream colour for a soft, pale strawberry-copper. Free UK delivery over £40."),
     "A delicate, pale copper blonde – a gentle peachy warmth rather than a bold ginger.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.04 Light Natural Copper Blonde is a professional permanent hair colour for women from the Coppers family, also sold as Light Pale Copper Blonde. "
     "It pairs a level 8 light blonde with a natural base and a copper (.04) tone; because the zero comes before the tone, Revlon's code indicates a soft final result. "
     "That makes it a subtle, wearable copper – perfect for a first step into warm shades or a soft strawberry-blonde finish. "
     "The permanent formula is enriched with KER-HA Complex, and Revlon states up to 100% grey coverage.",
     [perm_how()],
     specs("8.04 Light Natural (Pale) Copper Blonde (level 8, soft copper)", "Women", "Soft strawberry-blonde and first-time copper"),
     [("Gentle introduction to copper", "warmth that looks natural rather than dramatic."),
      ("Fresh, light finish", "level 8 depth keeps the look bright."),
      ("Soft by design", "the leading zero in the code means a softer copper result."),
      ("Lasting colour", "permanent cream colour with up to 100% grey coverage, per Revlon.")],
     [("Is 8.04 the same as Light Pale Copper Blonde?", "Yes – Revlon's colour chart names 8.04 Light Natural Copper Blonde, and it is also sold as Light Pale Copper Blonde."),
      ("How strong is the copper?", "Soft. The zero before the 4 in Revlon's code means a softened copper, much gentler than 8.4 Light Copper Blonde."),
      ("Can I build it up to a brighter copper later?", "Yes – the Coppers family runs from soft 8.04 through 8.4 to the intense 77.40, so a colourist can increase warmth over time.")],
     "done",
     CS + "8.04: 'Light Natural Copper Blonde' = brand coppers chart + Glamot coppers list; 'Light Pale Copper Blonde' = supplier + Red Label Outlet UK listing. Zero rule (zero before tone = soft) = brand coppers chart. "
     "EAN 7501073184008 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 8.1 Light Ash Blonde
item("7501073184145", "Revlon Revlonissimo Colorsmetique 60ml – 8.1 Light Ash Blonde", "Women", "60",
     tags("Women", "Permanent Colour", "Ash Blonde", "Level 8"),
     ("Revlon Colorsmetique 60ml 8.1 Light Ash Blonde – Permanent Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 8.1 Light Ash Blonde, a permanent cream colour for a crisp, cool light blonde with no gold. Free UK delivery over £40."),
     "A crisp, cool light blonde with a clear ash tone that keeps golden warmth at bay.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.1 Light Ash Blonde is a professional permanent hair colour for women from the Cools family of the range. "
     "At level 8 with a full ash (.1) tone, it gives a clean, cool light blonde – a step more pronounced in coolness than the softer 8.01. "
     "It is a go-to for those who find their blonde turning yellow or golden and want a fresher, more neutral-cool look. "
     "Formulated with Revlon's KER-HA Complex, it offers up to 100% grey coverage according to the brand.",
     [perm_how()],
     specs("8.1 Light Ash Blonde (level 8, ash)", "Women", "Clean, cool light blondes"),
     [("Clean, cool tone", "a clear ash that tames unwanted gold."),
      ("Bright yet cool", "level 8 keeps the blonde light and lively."),
      ("Coverage you can trust", "up to 100% grey coverage, according to Revlon."),
      ("Part of a wide ash range", "easy to go a level lighter (9.1) or darker (7.1).")],
     [("Will 8.1 make my hair look grey?", "No – it is a light blonde with an ash tone, designed to look cool and clean, not grey."),
      ("Which is cooler, 8.1 or 8.01?", "8.1. The zero in 8.01 softens the ash, whereas 8.1 delivers a fuller ash result."),
      ("Which developer should I use?", "Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer; choose the strength for the lift and coverage you need.")],
     "done",
     CS + "8.1: 'Light Ash Blonde' = brand cools-ash-beige chart + Glamot cools list. EAN 7501073184145 not found online. Supplier gender Women kept.")

# ---------------------------------------------------------------- 10 8.13 Light Ash Golden (Frosty Beige) Blonde
item("7501073186989", "Revlon Revlonissimo Colorsmetique 60ml – 8.13 Light Frosty Beige Blonde", "Unisex", "60",
     tags("Unisex", "Permanent Colour", "Beige Blonde", "Ash Golden"),
     ("Revlon Colorsmetique 60ml 8.13 Light Frosty Beige Blonde – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 8.13 Light Frosty Beige Blonde, a permanent cream colour for a soft, sandy beige blonde. Free UK delivery over £40."),
     "A sandy, frosted beige blonde where cool ash and soft gold meet in perfect balance.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.13 Light Frosty Beige Blonde is a unisex professional permanent hair colour at level 8, listed on Revlon's current colour chart as Light Ash Golden Blonde. "
     "Its .13 code combines an ash primary tone with a golden secondary tone, which together give the cool-meets-warm beige that the frosty beige name describes. "
     "The result is a light blonde that avoids both brassiness and an icy, stark look – a natural, sandy neutral. "
     "Like the rest of the permanent range, it contains the KER-HA Complex and offers up to 100% grey coverage according to Revlon.",
     [perm_how()],
     specs("8.13 Light Frosty Beige / Light Ash Golden Blonde (level 8, ash golden)", "Unisex", "Natural, sandy beige blonde results"),
     [("Balanced beige", "ash and gold together give a neutral, sandy blonde."),
      ("Flattering for many skin tones", "neither too warm nor too icy."),
      ("Natural regrowth", "a soft beige finish that grows out discreetly."),
      ("Unisex shade", "a versatile light blonde for anyone.")],
     [("Is 8.13 Light Frosty Beige the same as Light Ash Golden Blonde?", "Yes – the 8.13 code is listed by Revlon as Light Ash Golden Blonde and has long been sold as Light Frosty Beige Blonde."),
      ("Is the result warm or cool?", "Neutral-beige: the ash tone leads and the golden tone softens it, so it sits between a cool ash and a warm golden blonde."),
      ("How long does it take to process?", "On natural hair, 20 minutes on the lengths and ends plus 30 minutes once the roots are applied (50 minutes); retouches take about 30 minutes.")],
     "done",
     CS + "8.13: 'Light Ash Golden Blonde' = brand cools-ash-beige chart + Glamot cools list; 'Light Frosty Beige Blond(e)' = supplier + Superdrug listing title ('8.13 Light Frosty') + Nutritienda ES (older Color Care 8.13 Light Frosty Beige Blond). "
     "Title keeps supplier/retail name. EAN 7501073186989 not found online. Supplier gender Unisex kept.")

write_outputs(OUT)
