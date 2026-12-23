import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c52"
CREAM = {"product-form": ["Cream"]}

def item(bc, title, gender, qty, size, tags, seo, hook, opening, blocks, specs, love, faqs, status, note, price="13.49"):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price=price, cmp=None, qty=qty, form="Hair Colourant", size=size, unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf=CREAM, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))

# ---------------- Colorsmetique (permanent, 60ml)
CS_SAFE = ("Carry out a skin allergy alert test 48 hours before every colour service, as the pack instructions direct, "
           "wear gloves, and read and follow every warning supplied with the product.")
def cs_how(note=None):
    s = ["Combine 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl, picking the peroxide strength to suit the lift and coverage required."]
    if note: s.append(note)
    s += ["Virgin hair: apply to mid-lengths and ends, leave 20 minutes, then apply to the roots and develop for another 30 minutes.",
          "Regrowth: apply to the roots for 20–25 minutes, then comb through to the ends for the final 5–10 minutes.",
          "Emulsify with a little water, rinse until clear, then shampoo and condition.", CS_SAFE]
    return how(*s)
CS_SRC = ("Colorsmetique facts: permanent 60ml cream colour, 1 colour : 1½ Creme Peroxide = Glamot (brand goldens page) + revlonprofessional.com colour charts (per c48 research) + Solo Salon Supplies IE; "
          "timings 20+30 min first application / 20–25 + 5–10 min retouch = brand charts (per c48; Glamot gives 30–45 min – brand chart used); up to 100% grey coverage = Glamot + brand charts; "
          "48-hour allergy test = Glamot (pack warnings) + Red Label Outlet UK. KER-HA / metal-protection claims left out: 7501 (Mexico) EAN prefix may mean a Latin-American pack – check pack text when photos arrive. ")
CS_SPECS = lambda shade: [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", shade),
                          ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Women"),
                          ("Mixing Ratio", "1:1½ with Creme Peroxide")]
CS_TAGS = [RV, "Women", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour"]

# ---------------- Color Excel tone on tone (70ml)
CE_SAFE = "Do a skin allergy test 48 hours before each use, wear gloves, and follow all the safety instructions supplied with the product."
def ce_how(dev):
    return how("Mix 1 part Color Excel with 2 parts Color Excel Energizer, choosing 6, 10 or 15 volume for the intensity required.",
               "Apply evenly to dry, unwashed hair with a tint brush.", dev,
               "Emulsify with warm water, rinse until the water runs clear, then shampoo and condition.", CE_SAFE)
CE_SRC = ("Color Excel facts (as c45/c47 research): ammonia-free tone-on-tone creme gel, 1:2 with Color Excel Energizer 6/10/15 vol, dry unwashed hair = revlonprofessional.com + Solo Salon Supplies IE + Caretobeauty; "
          "up to 20 washes / up to 70% grey blending = brand + Caretobeauty + eCosmetics; care complex + cotton extract = Welzo + Caretobeauty; C5 for intense reds/coppers = Solo + Caretobeauty. "
          "aio.lv calls Color Excel 'permanent' with 100% coverage – contradicts brand, not used. Processing time left to pack. 48-h allergy test = aio.lv (2 pages) + Glamot Revlon warnings. ")
CE_SPECS = lambda shade: [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", shade),
                          ("Product Type", "Ammonia-free tone-on-tone creme gel hair colour"), ("Size", "70ml"), ("Gender", "Women"),
                          ("Mixing Ratio", "1:2 with Color Excel Energizer")]
CE_TAGS = [RV, "Women", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone"]

GL_SRC = ("Color Excel Gloss Energizer facts: 4 vol (1.2%), sizes 70ml and 900ml, hydrogen peroxide, developer for Color Excel Gloss, deposit-only, no lift, ~10-min service, ammonia-free/vegan = revlonprofessional.com Gloss Energizer page; "
          "1:2 ratio, up to 10 min, non-lightening = Coifferie (900ml) + c47 research (Solo Gloss Energizer page); 4x shine/8 weeks claims = brand + Coifferie (not used in copy beyond 'long-lasting shine'). ")

# ======================================================= 1 Colorsmetique 9.2
item("7501073184077", "Revlon Revlonissimo Colorsmetique 60ml – 9.2 Very Light Iridescent Blonde", "Women", 5, "60",
     CS_TAGS + ["Iridescent Blonde", "Level 9"],
     ("Revlon Colorsmetique 60ml 9.2 Very Light Iridescent Blonde – Women",
      "Shop Revlon Colorsmetique 60ml in 9.2 Very Light Iridescent Blonde, a permanent colour for luminous, pearly-cool blondes. Free UK delivery over £40."),
     "A luminous very light blonde with a soft iridescent shimmer that keeps the finish bright and cool.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9.2 Very Light Iridescent Blonde is a professional permanent cream colour for women who want a light, airy blonde with a pearlescent edge. "
     "Level 9 places it just below the palest blondes in the range, and the .2 iridescent reflect gives a silky, cool sheen that helps counter the yellowness light hair can show. "
     "It belongs to Revlon's iridescent blonde family alongside 7.2, 8.2 and 10.2, and like the rest of the permanent range it is formulated for up to 100% grey coverage. "
     "Mix it with Creme Peroxide and follow Revlon's professional timings for a long-lasting, high-shine result.",
     [cs_how()],
     CS_SPECS("9.2 Very Light Iridescent Blonde (level 9, iridescent)") + [("Best For", "Bright, pearly very light blondes")],
     [("Pearly brightness", "an iridescent reflect that makes very light blonde look clean and luminous."),
      ("Grey coverage", "Revlon states up to 100% coverage for its permanent shades."),
      ("Salon-proven method", "a clear mix ratio and step-by-step timings for first colour and retouch."),
      ("Easy to tailor", "sits in a full family of iridescent blondes for darker or lighter variations.")],
     [("How does 9.2 compare with 10.2?", "Both carry the same iridescent reflect; 9.2 is one level deeper, so it reads as a very light rather than a pale blonde and is a touch richer on the hair."),
      ("Will 9.2 remove yellow tones?", "The iridescent reflect helps the result look cooler and less yellow, but very warm or orange bases may need pre-lightening or toning first – a strand test shows how your hair responds."),
      ("Which developer strength should I choose?", "That depends on the starting level and how much lift is needed. Use Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer and choose the volume following Revlon's professional guidance.")],
     "done",
     CS_SRC + "Shade 9.2 Very Light Iridescent Blonde = Red Label Outlet UK + Galaxus CH/AT ('92 Very Light Blonde Irisé'); iridescent family 7.2–10.2 = brand iridescent chart (per c48). EAN 7501073184077 not found online. Supplier gender Women kept.")

# ======================================================= 2 Colorsmetique 9.3
item("7501073184220", "Revlon Revlonissimo Colorsmetique 60ml – 9.3 Very Light Golden Blonde", "Women", 5, "60",
     CS_TAGS + ["Golden Blonde", "Level 9"],
     ("Revlon Colorsmetique 60ml 9.3 Very Light Golden Blonde – Permanent",
      "Shop Revlon Colorsmetique 60ml in 9.3 Very Light Golden Blonde, a permanent cream colour for sunny, honey-warm light blondes. Free UK delivery over £40."),
     "A sunny, honey-warm very light blonde that brings a soft golden glow to light hair.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9.3 Very Light Golden Blonde is a professional permanent hair colour for women, built around a level 9 very light blonde with a golden (.3) reflect. "
     "Where ash and iridescent blondes aim for coolness, this shade leans into warmth, giving a buttery, sunlit blonde that flatters warm and neutral complexions. "
     "It sits in Revlon's goldens family, between deeper golden blondes such as 8.3 and the golden-ash 9.31, and offers up to 100% grey coverage. "
     "Mix with Creme Peroxide and follow the brand's timings for warm, long-lasting colour with shine.",
     [cs_how()],
     CS_SPECS("9.3 Very Light Golden Blonde (level 9, golden)") + [("Best For", "Warm, sunlit very light blondes")],
     [("Golden glow", "a warm reflect that gives very light blonde a sun-kissed, healthy look."),
      ("Flattering warmth", "a soft, honeyed blonde that suits warm and neutral skin tones."),
      ("Covers grey", "formulated for up to 100% grey coverage, according to Revlon."),
      ("Part of a full goldens range", "easy to intermix with neighbouring golden shades for a custom tone.")],
     [("Is 9.3 a warm or cool blonde?", "Warm. The .3 golden reflect gives a sunny, honey-toned very light blonde rather than an ashy or pearly finish."),
      ("What is the difference between 9.3 and 9.31?", "9.31 adds an ash secondary reflect that softens the gold, while 9.3 is a purer golden blonde with more visible warmth."),
      ("Can it be used on grey hair?", "Yes – Revlon states up to 100% grey coverage for its permanent Colorsmetique shades. On a high percentage of resistant grey a colourist may mix in a natural shade for depth.")],
     "done",
     CS_SRC + "Shade 9.3 Very Light Golden Blonde = Glamot goldens shade list (brand range incl. 8.3, 9.31) + Promofarma ('Colorsmetique Color 9.3 60ml'). 'Mix natural shade for resistant grey' = general professional practice, worded as 'may'. EAN 7501073184220 not found online. Supplier gender Women kept.")

# ======================================================= 3 Colorsmetique 9.23 Pearly Beige
item("7501073184350", "Revlon Revlonissimo Colorsmetique 60ml – 9.23 Very Light Pearly Beige Blonde", "Women", 5, "60",
     CS_TAGS + ["Beige Blonde", "Pearl Blonde", "Level 9"],
     ("Revlon Colorsmetique 60ml 9.23 Very Light Pearly Beige Blonde",
      "Shop Revlon Colorsmetique 60ml in 9.23 Very Light Pearly Beige Blonde, a permanent colour for soft, creamy beige blondes. Free UK delivery over £40."),
     "A soft, creamy beige blonde that blends a pearly shimmer with gentle golden warmth.",
     "Revlon Revlonissimo Colorsmetique 60ml in 9.23 Very Light Pearly Beige Blonde is a professional permanent colour for women who want a blonde that is neither icy nor brassy. "
     "The iridescent (.2) primary reflect brings a pearly lustre, and the golden (.3) secondary reflect warms it just enough to create a refined, sandy-beige result on a level 9 base. "
     "That balance makes it a popular choice for natural-looking, expensive-looking blondes, and it carries the permanent range's up to 100% grey coverage. "
     "Mix it with Creme Peroxide and follow Revlon's professional timings.",
     [cs_how()],
     CS_SPECS("9.23 Very Light Pearly Beige Blonde (level 9, iridescent-golden)") + [("Best For", "Soft, natural beige blondes")],
     [("Balanced beige", "pearl and gold reflects combine for a blonde that is soft rather than icy or brassy."),
      ("Refined finish", "a creamy, sandy tone that reads natural in daylight."),
      ("Grey coverage", "permanent colour with up to 100% grey coverage, per Revlon."),
      ("Reliable salon routine", "the familiar Colorsmetique mix ratio and timings.")],
     [("What does 'pearly beige' mean?", "The first reflect (.2, iridescent) gives a pearly sheen and the second (.3, golden) adds warmth – together they create a soft beige blonde."),
      ("Who suits 9.23?", "It is a good choice for anyone after a natural, understated very light blonde – warmer than an ash shade but cooler than a pure golden blonde."),
      ("Is there a lighter version?", "Yes, Revlon also makes 10.23 Pale Pearly Beige Blonde for an even lighter result, and 7.23 for a deeper pearl blonde.")],
     "needs-review",
     "NEEDS REVIEW: supplier name gives no shade number ('Very Light Pearly Beige Blonde') – identified as 9.23 from Red Label Outlet UK ('9.23 Very Light Pearly Beige Blonde') + Galaxus AT ('923 Very Light Blonde Pearl Beige'); confirm code on pack when photos arrive. "
     "10.23 Pale Pearly Beige = Red Label; 7.23 Pearl Blonde = Superdrug + Red Label. " + CS_SRC + "EAN 7501073184350 not found online. Supplier gender Women kept.")

# ======================================================= 4 Colorsmetique 8.21
item("7501015915813", "Revlon Revlonissimo Colorsmetique 60ml – 8.21 Light Iridescent Ash Blonde", "Women", 5, "60",
     CS_TAGS + ["Ash Blonde", "Iridescent Blonde", "Level 8"],
     ("Revlon Colorsmetique 60ml 8.21 Light Iridescent Ash Blonde – Women",
      "Shop Revlon Colorsmetique 60ml in 8.21 Light Iridescent Ash Blonde, a permanent colour for a cool, smoky light blonde. Free UK delivery over £40."),
     "A cool, smoky light blonde that pairs a pearly iridescent reflect with a crisp touch of ash.",
     "Revlon Revlonissimo Colorsmetique 60ml in 8.21 Light Iridescent Ash Blonde is a professional permanent cream colour for women seeking a cool, modern light blonde. "
     "On a level 8 base, the iridescent (.2) primary reflect brings a pearly coolness and the ash (.1) secondary reflect adds a muted, smoky edge, so warmth is held firmly in check. "
     "It is a go-to for clients who find golden blondes too brassy but want more depth than a very light or pale blonde. "
     "Like all Colorsmetique permanent shades, it is mixed with Creme Peroxide and offers up to 100% grey coverage.",
     [cs_how()],
     CS_SPECS("8.21 Light Iridescent Ash Blonde (level 8, iridescent-ash)") + [("Best For", "Cool, brass-free light blondes")],
     [("Double cool reflects", "iridescent plus ash for a smoky, brass-free light blonde."),
      ("Wearable depth", "level 8 gives more richness than the palest blondes."),
      ("Grey coverage", "Revlon states up to 100% for its permanent shades."),
      ("Professional control", "a defined mix ratio and timings for predictable results.")],
     [("Will 8.21 neutralise brassiness?", "Its iridescent and ash reflects are designed to keep the result cool, which helps counter golden and yellow warmth. Very orange bases may need extra neutralising – strand test first."),
      ("How does 8.21 differ from 9.21 or 10.21?", "All share the same cool iridescent-ash reflects; 8.21 is the deepest of the three, at a light blonde level."),
      ("Can I use it on dark brown hair?", "A permanent colour lifts only a limited amount depending on the Creme Peroxide strength. Dark brown hair will usually need pre-lightening to reach level 8, so seek professional advice.")],
     "done",
     CS_SRC + "Shade 8.21 Light Iridescent Ash Blonde = Red Label Outlet UK ('8.21 Light Iridescent Ash Blonde Hair Cream 60') + Galaxus CH ('821 Light Blonde Irisé Ash') + Shop-Apotheke AT + Promofarma; 9.21 = Galaxus, 10.21 = Modern Beauty. Supplier name says 'Cream' (cream colour). "
     "EAN 7501015915813 not found online. Supplier gender Women kept.")

# ======================================================= 5 Color Excel 5.24
item("8007376007857", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 5.24 Light Iridescent Copper Brown", "Women", 5, "70",
     CE_TAGS + ["Copper Brown", "Light Brown"],
     ("Revlon Color Excel 70ml 5.24 Light Iridescent Copper Brown – Women",
      "Shop Revlon Color Excel 70ml in 5.24 Light Iridescent Copper Brown, an ammonia-free tone-on-tone colour for rosy copper brown. Free UK delivery over £40."),
     "A rosy, light copper brunette with an iridescent sheen, in Revlon's ammonia-free tone-on-tone creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 5.24 Light Iridescent Copper Brown is a professional creme gel colour for women, formulated without ammonia for gentle, no-commitment colour. "
     "The shade starts from a level 5 light brown, layers an iridescent (.2) reflect for a pearly, rose-tinted lustre and finishes with copper (.4) warmth, creating a soft, autumnal brunette rather than a bright red. "
     "Because it is tone on tone, it refreshes and enriches the hair's existing depth instead of lightening it, blending up to 70% grey. "
     "The colour fades gently over up to 20 washes.",
     [keys(("Ammonia-free creme gel", "deposits tone with minimal lift for a gentle service."),
           ("Care complex with cotton extract", "helps leave hair soft and manageable."),
           ("Multi-reflective pigments", "for an even, shiny copper-brown finish.")),
      ce_how("Develop for the time stated in the Revlon Professional instructions, according to hair condition and the intensity you want.")],
     CE_SPECS("5.24 Light Iridescent Copper Brown (level 5, iridescent-copper)") + [("Best For", "Rosy copper warmth on light brown hair")],
     [("Rose-copper glow", "an iridescent first reflect softens the copper into a flattering, rosy brunette."),
      ("Ammonia-free", "a gentle tone-on-tone formula with minimal lift."),
      ("Blends early grey", "softens up to 70% grey for a natural, dimensional finish."),
      ("Low commitment", "lasts up to 20 washes, so it's an easy way to try copper.")],
     [("Is 5.24 more brown or more copper?", "It is a light brown first, with an iridescent reflect and copper warmth on top – rosy and coppery, but still clearly a brunette."),
      ("Will it show on darker hair?", "Color Excel does not lighten, so on hair darker than level 5 it will add a warm copper sheen rather than a visible change of colour."),
      ("How long will the colour last?", "Revlon designs Color Excel to fade gradually over up to 20 washes, so there is no harsh regrowth line.")],
     "done",
     "Shade 5.24 Light Iridescent Copper Brown + EAN 8007376007857 = Welzo ('Color Excel 5.24 Light Brown Irised Copper 70ml', GTIN match) + Red Label Outlet UK ('Color Excel 5.24 Light Iridescent Copper Brown') + Galaxus CH ('Colour Excel GLOWin 5.24 Light Brown Irisé Copper'). "
     "Welzo/Galaxus mention newer GLOWin system – formula claims kept to older-formula wording; check pack. " + CE_SRC + "Supplier gender Women kept.")

# ======================================================= 6 Color Excel Gloss .31 Sand
item("8007376055094", "Revlon Revlonissimo Color Excel Gloss 70ml – .31 Sand", "Women", 5, "70",
     [RV, "Women", "Haircare", "Hair Toner", "Color Excel Gloss", "Revlonissimo", "Ammonia-Free", "Toner", "Beige Blonde"],
     ("Revlon Color Excel Gloss 70ml .31 Sand – Ammonia-Free Beige Toner",
      "Shop Revlon Color Excel Gloss 70ml in .31 Sand, an ammonia-free acid toner for elegant beige blondes with a golden-ash glow. Free UK delivery over £40."),
     "An elegant beige toner that balances warm and cool reflects for a soft, golden-ash glow on light blondes.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .31 Sand is an ammonia-free acid toning gloss for women, made to refine lightened and natural blonde hair without lifting it. "
     "Sand was introduced as one of the range's newer toning shades, and Revlon describes it as balancing warm and cool reflections to give an elegant beige result with a golden-ash glow. "
     "It is recommended on bases from level 9 upwards, where it softens harsh yellow while keeping the blonde from looking flat or grey. "
     "Its acid technology deposits tone only, helps seal the cuticle and leaves a glossy, smooth finish.",
     [keys(("Acid technology", "helps rebalance the hair's pH after lightening and close the cuticle for shine."),
           ("Deposit-only pigments", "tone the blonde without any lift."),
           ("Milky cream texture", "spreads easily for even application by bowl and brush or bottle.")),
      how("Mix 1 part Color Excel Gloss with 2 parts Color Excel Gloss Energizer 4 vol (1.2%).",
          "Apply to damp, towel-dried hair using a tint brush or applicator bottle.",
          "Leave for 5–10 minutes, or up to 20 minutes for a deeper beige, checking the tone as it develops.",
          "Emulsify, rinse, shampoo and finish with a conditioning treatment.", CE_SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss"), ("Shade", ".31 Sand (beige, golden-ash glow)"),
      ("Product Type", "Ammonia-free acid toning gloss"), ("Size", "70ml"), ("Gender", "Women"),
      ("Developer", "Color Excel Gloss Energizer 4 vol (1.2%), 1:2"), ("Best For", "Beige toning on level 9+ blondes")],
     [("Expensive-looking beige", "warm and cool reflects in balance for a refined, natural blonde."),
      ("Quick service", "tones in as little as 5–10 minutes."),
      ("No lift, no root line", "deposit-only colour that grows out softly."),
      ("Gloss and smoothness", "acid technology leaves hair glossy and silky.")],
     [("What level should hair be for .31 Sand?", "Revlon recommends it for bases from level 9 and up – pre-lightened or naturally very light blonde hair."),
      ("Will Sand make my blonde look grey or ashy?", "No – it is designed to balance warm and cool reflects, so the finish is a soft beige with a golden-ash glow rather than a stark ash."),
      ("How long should I leave it?", "5–10 minutes is usually enough; Revlon allows up to 20 minutes for a deeper result. Check visually as it develops.")],
     "done",
     "Sand .31: beige result, golden-ash glow, balances warm/cool, level 9+, 5–10 / up to 20 min = revlonprofessional.com blog (two new toning shades); EAN 8007376055094 = aio.lv ('Color Excel Gloss N 31 Arena 70ml' – Arena = Spanish 'sand'; damp towel-dried hair, strand/allergy test). "
     "Acid technology / zero lift / 1:2 with Gloss Energizer 4 vol / damp hair = revlonprofessional.com + Solo + Coifferie (per c47/c48 research). Supplier name '31 Sand' – brand code '.31'. Supplier gender Women kept.")

# ======================================================= 7 Gloss Energizer 900ml
item("8007376050549", "Revlon Revlonissimo Color Excel Gloss Energizer 4 Vol 1.2% Developer 900ml", "Unisex", 4, "900",
     [RV, "Unisex", "Haircare", "Developer", "Color Excel Gloss", "Revlonissimo", "Energizer", "4 Volume", "Salon Size"],
     ("Revlon Color Excel Gloss Energizer 4 Vol 1.2% 900ml – Developer",
      "Shop Revlon Color Excel Gloss Energizer 4 Vol 1.2% 900ml, the salon-size low-volume developer for Color Excel Gloss toners. Free UK delivery over £40."),
     "The salon-size, low-strength 4 volume developer that activates Color Excel Gloss toners for gentle, no-lift glossing.",
     "Revlon Revlonissimo Color Excel Gloss Energizer 4 Vol 1.2% Developer 900ml is the unisex professional activator made specifically for Revlon's Color Excel Gloss acid toners. "
     "At just 1.2% (4 volume) hydrogen peroxide, it is designed for deposit-only services: it develops the gloss shades without lightening the natural base, so there is no visible root line as the colour fades. "
     "Mixed at 1 part Gloss to 2 parts Energizer, it supports quick toning, correcting, refreshing and glossing services of around 10 minutes. "
     "The large 900ml bottle is ideal for busy salons and colourists who tone frequently.",
     [("What's Inside", "<p>One 900ml bottle of Color Excel Gloss Energizer, a 4 volume (1.2%) hydrogen peroxide cream developer.</p>"),
      how("Mix 1 part Color Excel Gloss shade with 2 parts Gloss Energizer in a bowl or applicator bottle.",
          "Apply to damp, towel-dried hair and process for up to around 10 minutes, checking the tone visually.",
          "Rinse, shampoo and condition.",
          "Use only with Color Excel Gloss as directed, keep away from eyes, and follow every warning on the pack.")],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss Energizer"), ("Strength", "4 vol (1.2%)"),
      ("Product Type", "Cream developer / activator"), ("Size", "900ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1 part Gloss : 2 parts Energizer"), ("Best For", "Toning, glossing and refreshing services")],
     [("Made for Color Excel Gloss", "the dedicated low-volume partner for Revlon's acid toners."),
      ("No lift", "1.2% strength deposits tone without lightening the base."),
      ("Fast services", "supports toning and glossing in around 10 minutes."),
      ("Salon value", "a 900ml bottle for frequent toning appointments.")],
     [("Can I use this Energizer with Color Excel tone-on-tone colours?", "No – it is formulated for Color Excel Gloss. The tone-on-tone Color Excel range uses its own Color Excel Energizers in 6, 10 or 15 volume."),
      ("Will 4 volume lighten my hair?", "No. At 1.2% it is a deposit-only developer, so the gloss tones and adds shine without lifting the natural colour."),
      ("How much Energizer do I need per tube?", "Use twice as much Energizer as Gloss – for a full 70ml tube of Gloss that is 140ml of Energizer.")],
     "done",
     "EAN 8007376050549 = Welzo ('Color Excel Gloss Energizer Activator 1.2% 4Vol 900ml', GTIN match). " + GL_SRC +
     "Also listed 900ml by Solo IE, Revive Hair Artists UK, Promofarma. Supplier '900ml 4 Vol 1.2% Developer'. 140ml per tube = arithmetic from 1:2. Supplier gender Unisex kept.", price="14.49")

# ======================================================= 8 Gloss Energizer 70ml
item("8007376054721", "Revlon Revlonissimo Color Excel Gloss Energizer 4 Vol 1.2% Developer 70ml", "Women", 5, "70",
     [RV, "Women", "Haircare", "Developer", "Color Excel Gloss", "Revlonissimo", "Energizer", "4 Volume", "Travel Size"],
     ("Revlon Color Excel Gloss Energizer 4 Vol 1.2% 70ml – Developer",
      "Shop Revlon Color Excel Gloss Energizer 4 Vol 1.2% 70ml, a low-volume developer for Color Excel Gloss toning and gloss services. Free UK delivery over £40."),
     "A handy 70ml bottle of the gentle 4 volume activator behind every Color Excel Gloss toning service.",
     "Revlon Revlonissimo Color Excel Gloss Energizer 4 Vol 1.2% Developer 70ml is a professional activator for women, sized for single services with Revlon's Color Excel Gloss acid toners. "
     "Its low 1.2% hydrogen peroxide strength develops the gloss shades without lightening, so the tone sits on top of the natural base and fades out gently with no hard regrowth line. "
     "Combined with a Color Excel Gloss shade at 1 part colour to 2 parts Energizer, it is used for quick toning and shine services of around 10 minutes. "
     "The compact bottle is useful for occasional toning, trial services or keeping a spare on the trolley.",
     [("What's Inside", "<p>One 70ml bottle of Color Excel Gloss Energizer, a 4 volume (1.2%) hydrogen peroxide developer.</p>"),
      how("Mix 1 part Color Excel Gloss with 2 parts Energizer – for example 35ml of Gloss with this 70ml bottle.",
          "Apply to damp, towel-dried hair and leave for up to around 10 minutes, watching the tone develop.",
          "Rinse thoroughly, then shampoo and condition.",
          "Use only as directed with Color Excel Gloss, avoid contact with eyes and follow the pack warnings.")],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss Energizer"), ("Strength", "4 vol (1.2%)"),
      ("Product Type", "Low-volume developer / activator"), ("Size", "70ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1 part Gloss : 2 parts Energizer"), ("Best For", "Single toning or gloss services")],
     [("Right-sized", "70ml is ideal for a half-tube toning service or a spare."),
      ("Gentle strength", "1.2% develops tone without lightening the hair."),
      ("Quick toning", "pairs with Color Excel Gloss for services of around 10 minutes."),
      ("Brand-matched", "made for Revlon's Color Excel Gloss shades.")],
     [("Is this the same Energizer as the 900ml bottle?", "Yes – it is the same Color Excel Gloss Energizer 4 vol (1.2%), in a smaller 70ml size."),
      ("How much Gloss can I mix with one bottle?", "At the 1:2 ratio, 70ml of Energizer activates 35ml of Color Excel Gloss – half a tube."),
      ("Does it work with other brands' toners?", "It is formulated for Revlon's Color Excel Gloss and should be used with that range as directed.")],
     "done",
     "Identified as Color Excel Gloss Energizer 4 vol 70ml (supplier name 'Colour Excel 70ml 1.2% 4Vol Developer'): EAN 8007376054721 = Welzo ('Color Excel Gloss Oxidant 4 Vol (1.2%) 70ml', GTIN match); 70ml size = revlonprofessional.com Gloss Energizer page (70ml and 900ml). " + GL_SRC +
     "35ml per bottle = arithmetic from 1:2. Supplier gender Women kept.")

# ======================================================= 9 Color Excel 5.34
item("8007376007932", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 5.34 Light Golden Copper Brown", "Women", 3, "70",
     CE_TAGS + ["Golden Copper", "Light Brown"],
     ("Revlon Color Excel 70ml 5.34 Light Golden Copper Brown – Women",
      "Shop Revlon Color Excel 70ml in 5.34 Light Golden Copper Brown, an ammonia-free tone-on-tone colour for warm, spiced brunettes. Free UK delivery over £40."),
     "A warm, spiced light brown where golden light meets copper fire, in a gentle ammonia-free creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 5.34 Light Golden Copper Brown is a professional ammonia-free creme gel colour for women who want a cosy, cinnamon-like brunette. "
     "On a level 5 light brown base, the golden (.3) primary reflect brightens the colour and the copper (.4) secondary reflect adds glowing warmth, so the hair looks sunlit rather than red. "
     "As a tone-on-tone colour it enriches and refreshes existing depth rather than lightening, and it blends up to 70% grey for a soft, natural result. "
     "It lasts for up to 20 washes before fading gently.",
     [keys(("Ammonia-free creme gel", "for a gentle, low-lift colour service."),
           ("Conditioning care complex", "with cotton extract, for softness after colouring."),
           ("Warm reflective pigments", "for a glossy, even golden-copper tone.")),
      ce_how("Leave to develop for the time set out in the Revlon Professional instructions, adjusting for hair type and desired intensity.")],
     CE_SPECS("5.34 Light Golden Copper Brown (level 5, golden-copper)") + [("Best For", "Warm, glowing light brunettes")],
     [("Spiced warmth", "golden and copper reflects for a cinnamon-toned brunette."),
      ("Gentle colour", "ammonia-free tone on tone with minimal lift."),
      ("Natural grey blending", "softens up to 70% grey."),
      ("Easy refresh", "ideal for reviving faded warm brown lengths between services.")],
     [("How is 5.34 different from 5.24?", "5.34 leads with gold, giving a brighter, sunnier copper brown; 5.24 leads with an iridescent reflect for a rosier, pearlier copper."),
      ("Will 5.34 turn my hair red?", "No – copper is the secondary reflect, so the result is a warm golden-copper brown rather than a red."),
      ("Can I use it if I have a lot of grey?", "Color Excel blends rather than fully covers grey – up to 70% – so on higher percentages expect a softer, more translucent result.")],
     "done",
     "Shade 5.34 Light Golden Copper Brown + EAN 8007376007932 = aio.lv ('Color Excel #5.34', EAN match; its 'permanent/100% grey' claim not used) + Red Label Outlet UK ('Color Excel 5.34 Light Golden Copper Brown 70ml') + Galaxus CH ('Colour Excel GLOWin 534 Light Brown Gold Copper'). "
     + CE_SRC + "Supplier stock 38, qty 3. Supplier gender Women kept.")

# ======================================================= 10 Color Excel 55.60
item("8007376008106", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 55.60 Intense Dark Red", "Women", 5, "70",
     CE_TAGS + ["Red Hair Colour", "Intense Red"],
     ("Revlon Color Excel 70ml 55.60 Intense Dark Red – Ammonia-Free Colour",
      "Shop Revlon Color Excel 70ml in 55.60 Intense Dark Red, an ammonia-free tone-on-tone colour for deep, vivid red on brunettes. Free UK delivery over £40."),
     "A deep, saturated red on a light brown base, delivering bold colour from a gentle ammonia-free creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 55.60 Intense Dark Red is a professional ammonia-free creme gel colour for women who want a dramatic, rich red. "
     "The doubled 55 shows an intensified level 5 base, and the .60 reflect is a pure red, so the shade delivers deep, vivid colour that still reads dark and sophisticated. "
     "It is one of the range's intense reds, which Revlon formulates with C5 technology for stronger, more vibrant red tones. "
     "As tone on tone it deposits colour without lightening and fades gently over up to 20 washes.",
     [keys(("C5 technology", "used in Color Excel's intense reds and coppers for vivid tone."),
           ("Ammonia-free creme gel", "deposits colour with minimal lift."),
           ("Care complex with cotton extract", "helps leave hair soft and manageable.")),
      ce_how("Leave to develop for the time given in the Revlon Professional instructions; intense reds benefit from full development time.")],
     CE_SPECS("55.60 Intense Dark Red (intense level 5, red)") + [("Best For", "Bold, deep red on brown hair")],
     [("Vivid, deep red", "an intensified base and pure red reflect for real impact."),
      ("No harsh regrowth", "tone-on-tone colour fades softly over up to 20 washes."),
      ("Gentle formula", "ammonia-free, with a conditioning care complex."),
      ("Statement shade", "a striking red that still looks rich and grown-up.")],
     [("What does the double 55 mean?", "Repeating the level number indicates an intensified shade – more saturated colour on a level 5 light brown base."),
      ("Will 55.60 show on dark brown hair?", "On hair around level 5 it gives a vivid red; on darker hair it shows as a deep red glow, because Color Excel does not lighten."),
      ("How do I keep the red vibrant?", "Reds naturally fade faster, so use colour-care shampoo and conditioner and refresh with Color Excel as the tone softens.")],
     "done",
     "Shade 55.60 Intense Dark Red + EAN 8007376008106 = aio.lv ('Revlon N 55.60 70ml', EAN match; 'permanent' claim not used) + Welzo ('Colour Excel Tone on Tone 70ml 55.60 Intense Dark Red') + Galaxus DE ('Color Excel 5560 Dark Red Intensive'). "
     "Double-digit = intensified shade: Revlon numbering (77.60 C5 Intense Light Red = Superdrug/Red Label) – C5 applies to range intense reds per Solo + Caretobeauty; 55.60 itself not explicitly labelled C5 by sources – flag if pack differs. "
     + CE_SRC + "Supplier gender Women kept.")

write_outputs(OUT)
