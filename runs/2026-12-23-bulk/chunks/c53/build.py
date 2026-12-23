import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c53"


def item(bc, title, gender, qty, size, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender=gender, cat=TAXON["hair-color"],
        price="13.49", cmp=None, qty=qty, form="Hair Colourant", size=size, unit="ml", gpc=GPC["hair-care"],
        tags=tags, seo=seo, mf={"product-form": ["Cream"]}, desc=std_body(hook, opening, blocks, specs, love, faqs),
        status=status, note=note + AW)


def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))


SAFE = ("Carry out the skin allergy alert test 48 hours before every colour service, as Revlon's pack instructions advise, "
        "and follow all of the warnings in the leaflet supplied with the product.")

# shared source notes
CE_SRC = ("Color Excel facts: ammonia-free tone-on-tone creme gel, 70ml, 1:2 with Color Excel Energizer (6/10/15 vol), dry unwashed hair, up to 70% grey blending, "
          "lasts up to 20 washes = revlonprofessional.com Color Excel + Coifferie + Welzo + Caretobeauty/Solo (as researched by c45–c47); processing time left to pack. ")
GL_SRC = ("Color Excel Gloss facts: ammonia-free acid toner, zero lift, 1:2 with Color Excel Gloss Energizer 4 vol (1.2%), damp hair, ultra-neutralising group 5–20 min checked visually, "
          "gloss service 1 colour + 1 Clear + 2 Energizer 10 min, natural grey 20 min = revlonprofessional.com Color Excel Gloss page + Coifferie (.22, 1:2, up to 10 min) + Colour World UK + Solo (Energizer page). ")
CS_SRC = ("Colorsmetique permanent facts: 60ml cream colour, 1 colour : 1½ Creme Peroxide, first application 20 + 30 = 50 min, retouch 20–25 + 5–10 min, up to 100% grey coverage = "
          "revlonprofessional.com digital colour charts + Glamot (1:1.5, Creme Peroxide, 30–45 min, dry unwashed hair, up to 100% grey, 48-h allergy test). "
          "48-h skin allergy test = Red Label Outlet UK + Glamot + Promofarma. KER-HA / metal-protection claims left out (EAN has 7501 Mexico prefix – pack may be a Latin-American version; check wording when photos arrive). ")

# ---------------------------------------------------------------- 1 Color Excel 7.31
item("8007376008328", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 7.31 Medium Golden Ash Blonde", "Women", 5, "70",
     [RV, "Women", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone", "Beige Blonde"],
     ("Revlon Color Excel 70ml 7.31 Medium Golden Ash Blonde – Hair Colour",
      "Shop Revlon Color Excel 70ml in 7.31 Medium Golden Ash Blonde, an ammonia-free tone-on-tone colour for a soft beige blonde. Free UK delivery over £40."),
     "A soft, sandy beige blonde where golden warmth is balanced by a cool hint of ash – in an ammonia-free creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 7.31 Medium Golden Ash Blonde is an ammonia-free professional hair colour for women who want a gentle, glossy refresh rather than a permanent change. "
     "On a level 7 medium blonde base, the golden (.3) primary reflect adds light and warmth, while the ash (.1) secondary reflect keeps it from turning brassy – the result reads as a natural beige blonde. "
     "As a tone-on-tone colour it deposits shade instead of lifting, blends early greys and fades gradually over around 20 washes, so there is no hard regrowth line.",
     [how("Combine 1 part colour with 2 parts Color Excel Energizer in a non-metallic bowl – choose 6, 10 or 15 volume depending on the intensity you are after.",
          "Brush the mixture evenly onto dry, unwashed hair.",
          "Leave to develop for the time given in the Revlon leaflet for your hair and chosen Energizer.",
          "Add a splash of warm water to emulsify, rinse until clear, then shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", "7.31 Medium Golden Ash Blonde (level 7, golden-ash / beige)"),
      ("Product Type", "Ammonia-free tone-on-tone creme gel colour"), ("Size", "70ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:2 with Color Excel Energizer"), ("Best For", "Warming up medium blondes without brassiness")],
     [("Balanced beige tone", "golden light softened by ash for a wearable, natural blonde."),
      ("Gentle by design", "an ammonia-free formula that tones rather than lightens."),
      ("Soft fade-out", "lasts up to around 20 washes with no stark root line."),
      ("Grey blending", "helps soften early greys for a more even look.")],
     [("Is 7.31 the same shade as '7.31 Beige Blonde'?", "Yes. Some retailers call 7.31 Beige Blonde – the golden-ash combination of the code is what gives the beige effect."),
      ("Will it lighten my hair to a level 7?", "No. Color Excel is tone on tone, so it adds tone to hair that is already around level 7 or a little lighter rather than lifting darker hair."),
      ("How much grey will it cover?", "Color Excel is designed to blend up to around 70% grey; for complete coverage a permanent colour is the better choice.")],
     "done",
     "Shade + EAN 8007376008328 = Welzo UK ('Colour Excel Tone on Tone 7.31 Beige Blonde 70ml', ammonia-free) + Promofarma (Color Excel 7.31 70ml, ammonia-free tone-on-tone, gently covers grey, 48-h patch test). "
     "Supplier name 'Medium Golden Ash Blonde' used in title (matches Revlon code: 7 medium blonde, .3 golden, .1 ash); Welzo's acid-technology/collagen claims not used (unconfirmed). "
     + CE_SRC + "Supplier gender Women kept.")

# ---------------------------------------------------------------- 2 Color Excel 77.60 C5
item("8007376008465", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 77.60 C5 Intense Light Red", "Women", 1, "70",
     [RV, "Women", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone", "Red Hair Colour"],
     ("Revlon Color Excel 70ml 77.60 C5 Intense Light Red – Hair Colour",
      "Shop Revlon Color Excel 70ml in 77.60 C5 Intense Light Red, an ammonia-free demi-permanent colour for a vivid, glossy red. Free UK delivery over £40."),
     "A vivid, high-energy red with doubled intensity on a medium blonde base – bold colour without ammonia.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 77.60 C5 Intense Light Red is an ammonia-free, demi-permanent professional colour for women who want a statement red with a glossy, reflective finish. "
     "The doubled 77 depth intensifies the base, and the .60 red reflect delivers a pure, saturated red rather than a copper or violet one; C5 marks it as one of Color Excel's intense red and copper shades. "
     "Because it deposits colour with low lift, it is ideal for refreshing faded reds between permanent services or for a vibrant new look that fades gradually, wash by wash.",
     [how("Mix the colour with Color Excel Energizer at 1 part colour to 2 parts Energizer, selecting 6, 10 or 15 volume for the depth and vibrancy required.",
          "Apply with a tint brush to dry, unwashed hair, saturating evenly from roots to ends.",
          "Process for the time stated in the Revlon instructions inside the pack.",
          "Emulsify, rinse thoroughly until the water runs clear, then shampoo and condition with colour-care products.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", "77.60 C5 Intense Light Red (level 7, intense red)"),
      ("Product Type", "Ammonia-free demi-permanent creme gel colour"), ("Size", "70ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:2 with Color Excel Energizer"), ("Best For", "Vivid reds and refreshing faded red lengths")],
     [("True, saturated red", "an intense .60 red reflect that looks vibrant rather than brassy."),
      ("Low commitment", "demi-permanent colour that fades softly over around 20 washes."),
      ("Glossy finish", "a creme gel that leaves rich, reflective shine."),
      ("Perfect top-up", "revives red mid-lengths and ends between permanent colours.")],
     [("What does C5 mean on 77.60?", "C5 identifies Color Excel's intense red and copper shades, made for extra-vibrant results."),
      ("Will it show on dark brown hair?", "Only as a red reflect. Color Excel deposits colour with low lift, so the brightest result comes on hair around level 7 or lighter."),
      ("How can I keep the red bright for longer?", "Use colour-care shampoo and conditioner and rinse with cooler water; Color Excel then fades gradually over roughly 20 washes.")],
     "done",
     "Shade + EAN 8007376008465 = Superdrug UK (Revlonissimo Colorsmetique Colour Excel 70ml 77.60 C5, demi-permanent, double-7 red reflects, tone-on-tone) + Welzo UK (GTIN match, ammonia-free, up to 70% grey, cotton extract) + Red Label Outlet UK (ammonia-free demi-permanent creme colour, low lift, 48-h allergy test, 'for women'). "
     + CE_SRC + "Supplier gender Women kept.")

# ---------------------------------------------------------------- 3 Color Excel Gloss .22
item("8007376050570", "Revlon Revlonissimo Color Excel Gloss 70ml – .22 Intense Iridescent", "Women", 5, "70",
     [RV, "Women", "Haircare", "Hair Toner", "Color Excel Gloss", "Revlonissimo", "Ammonia-Free", "Toner", "Anti-Yellow"],
     ("Revlon Color Excel Gloss 70ml .22 Intense Iridescent – Toner",
      "Shop Revlon Color Excel Gloss 70ml in .22 Intense Iridescent, an ultra-neutralising toner that cancels yellow with pearl shine. Free UK delivery over £40."),
     "An ultra-neutralising violet-pearl toner that knocks out yellow and leaves lightened hair glossy.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .22 Intense Iridescent is an ammonia-free acid toner for women, made to neutralise and add shine to lightened or highlighted hair without any lift. "
     "It sits in the Ultra Neutralizing group of the range: the doubled iridescent reflect actively cancels unwanted yellow and finishes with a subtle hint of pearl, giving clean, bright blondes. "
     "Revlon recommends it for intense neutralisation on level 8 bases or for just a gentle touch of tone on lighter blondes, and it can be mixed with Clear to soften the effect. "
     "The acid formula also helps rebalance the hair's pH after lightening, for a smooth, reflective finish.",
     [how("Mix 1 part Color Excel Gloss with 2 parts Color Excel Gloss Energizer 4 vol (1.2%).",
          "Apply to towel-dried, damp hair before shampooing, with an applicator bottle or tint brush.",
          "Leave for 5–20 minutes, checking the result visually; for a shine-only gloss service, Revlon mixes 1 part .22 with 1 part Clear and 2 parts Energizer for about 10 minutes.",
          "Emulsify gently, rinse, shampoo and finish with a conditioning treatment.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss"), ("Shade", ".22 Intense Iridescent"), ("Shade Group", "Ultra Neutralizing"),
      ("Product Type", "Ammonia-free acid-technology toner"), ("Size", "70ml"), ("Gender", "Women"),
      ("Mixing Ratio", "1:2 with Color Excel Gloss Energizer 4 vol"), ("Best For", "Cancelling yellow on level 8 and lighter blondes")],
     [("Serious yellow control", "an ultra-neutralising shade for brassy, yellow lightened hair."),
      ("Pearl-bright finish", "leaves blondes clean with a delicate pearly sheen."),
      ("No lift, no root line", "deposits tone only, so it is kind to lightened hair."),
      ("Quick salon service", "results checked by eye in as little as 5 minutes.")],
     [("How is .22 Intense Iridescent different from Anti-Yellow?", "Anti-Yellow is a standard neutraliser, while .22 is in the Ultra Neutralizing group – stronger, for more stubborn yellow, with a pearl finish."),
      ("Can I make the result softer on very pale blonde?", "Yes. Revlon suggests mixing it with Color Excel Gloss Clear to soften the tone on lighter bases."),
      ("Does it work on natural grey hair?", "Revlon lists .22 among the Gloss shades for enhancing natural grey hair, processed for around 20 minutes.")],
     "done",
     ".22 Intense Iridescent: Ultra Neutralizing group, gloss service with Clear, natural grey enhancement = revlonprofessional.com Color Excel Gloss page; actively neutralises yellow with a hint of pearl, level 8 bases / gentle touch on lighter, mix with Clear = Colour World UK; "
     "shade + 70ml + 1:2 with Gloss 4 vol = Coifferie. " + GL_SRC + "EAN 8007376050570 not found online. Supplier gender Women kept. Allergy-test wording = Red Label/Glamot general Revlon advice.")

# ---------------------------------------------------------------- 4 High Coverage 4.25
item("7501073186668", "Revlon Revlonissimo Colorsmetique High Coverage 60ml – 4.25 Medium Iridescent Mahogany Brown", "Unisex", 3, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "High Coverage", "Grey Coverage", "Mahogany Brown"],
     ("Revlon Colorsmetique High Coverage 60ml 4.25 Iridescent Mahogany Brown",
      "Shop Revlon Colorsmetique High Coverage 60ml in 4.25 Medium Iridescent Mahogany Brown, a permanent colour for very grey hair. Free UK delivery over £40."),
     "A rich, chocolatey medium brown with soft mahogany and iridescent reflects, built to cover high levels of grey.",
     "Revlon Revlonissimo Colorsmetique High Coverage 60ml in 4.25 Medium Iridescent Mahogany Brown is a unisex professional permanent colour from Revlon's dedicated High Coverage range, formulated for hair that is more than 70% grey. "
     "On a level 4 medium brown base, the iridescent (.2) reflect adds a cool, violet-leaning depth and the mahogany (.5) reflect a soft red-brown warmth, so the overall look is a deep, chocolate-toned brunette. "
     "The High Coverage shades are richer in pigment than the standard range to give opaque, even results on resistant white hair, with a shorter processing time.",
     [how("In a non-metallic bowl, mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide.",
          "Apply evenly to dry hair, starting where the grey is most concentrated.",
          "Process for 40 minutes on normal hair, or 30 minutes on fine or fragile hair, as set out in Revlon's High Coverage timings.",
          "Emulsify with a little water, rinse thoroughly, then shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique High Coverage"), ("Shade", "4.25 Medium Iridescent Mahogany Brown (level 4)"),
      ("Product Type", "Permanent cream hair colour for high grey coverage"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Processing", "40 min (normal hair) / 30 min (fine or fragile hair)"),
      ("Best For", "Covering more than 70% grey with a rich brunette")],
     [("Made for grey", "a High Coverage formula designed for hair over 70% grey."),
      ("Chocolate-rich tone", "mahogany warmth and iridescent depth for a dimensional brown."),
      ("Faster service", "only 30–40 minutes of processing."),
      ("Unisex shade", "a natural-looking medium brown that suits anyone.")],
     [("Is this the shade sold as '4.25 Medium Chocolate Brown'?", "Yes. 4.25 is listed by Revlon as Medium Iridescent Mahogany Brown; some suppliers describe the same shade as Medium Chocolate Brown."),
      ("When should I choose High Coverage instead of a standard Colorsmetique shade?", "Revlon formulates High Coverage for hair with more than 70% grey, where a standard shade may look translucent on the white strands."),
      ("Will 4.25 look red?", "It is a brown first: the mahogany reflect adds a gentle red-brown warmth, and the iridescent reflect keeps it deep rather than coppery.")],
     "done",
     "4.25 = 'Medium Iridescent Mahogany Brown, High Coverage' on revlonprofessional.com brunettes colour chart + Modern Beauty US ('High Coverage 4.25 Medium Iridescent Mahogany Brown', 100% white hair, slightly cool/delicately warm deep shades) + ibspot ('High Coverage 4.25 Medium Brown Irisé Mahogany 60ml', up to 100% white). "
     "Title uses Revlon name; supplier name 'Medium Chocolate Brown' in FAQ. High Coverage >70% grey, 1:1½, 30 min fine/fragile, 40 min normal = brand brunettes chart; 'richer in pigment' paraphrases Modern Beauty 'optimised coverage for 100% white hair'. "
     + CS_SRC + "EAN 7501073186668 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 10 Lightest Blonde
item("7501073184602", "Revlon Revlonissimo Colorsmetique 60ml – 10 Lightest Blonde", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Natural Blonde", "Level 10"],
     ("Revlon Colorsmetique 60ml 10 Lightest Blonde – Permanent Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 10 Lightest Blonde, a permanent natural shade for the palest, brightest blonde in the range. Free UK delivery over £40."),
     "The palest natural blonde in Revlon's core permanent range – bright, neutral and full of shine.",
     "Revlon Revlonissimo Colorsmetique 60ml in 10 Lightest Blonde is a unisex professional permanent hair colour from the Naturals family, giving a pure level 10 blonde with no added reflect. "
     "Because it is a natural shade, it gives a balanced, neutral base – useful on its own for a light, airy blonde, or as the backbone of a custom formula alongside reflect shades and mixers. "
     "The creamy formula is mixed with Revlonissimo Colorsmetique Creme Peroxide and, like the rest of the permanent range, offers up to 100% grey coverage for even, long-lasting colour.",
     [how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl, choosing the developer strength for the lift you need.",
          "On natural, uncoloured hair, apply to the mid-lengths and ends first and leave for 20 minutes, then apply to the roots and develop for another 30 minutes.",
          "For regrowth, colour the roots for 20–25 minutes and bring the colour through the lengths for the last 5–10 minutes.",
          "Rinse well after emulsifying, then shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "10 Lightest Blonde (level 10, natural)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Neutral, very light blondes and custom formulas")],
     [("Pure, neutral blonde", "no added reflect, so the result looks natural and bright."),
      ("Formula builder", "a dependable base to intermix with reflect shades and mixers."),
      ("Up to 100% grey coverage", "as Revlon states for the permanent range."),
      ("Even, glossy colour", "a creamy texture that applies smoothly from root to tip.")],
     [("Is 10 Lightest Blonde warm or cool?", "Neither – it is a natural shade with no added reflect. For a cooler or warmer result, Revlon's 10.1, 10.2 or golden blondes add tone."),
      ("Can it take dark brown hair to level 10?", "Permanent colour has limited lift, so very dark hair may need pre-lightening first. A strand test with your chosen Creme Peroxide shows what is achievable."),
      ("Is it the same as High Coverage 10?", "No. Revlon also makes a High Coverage 10 Lightest Blonde for hair over 70% grey; this listing is the standard Colorsmetique shade.")],
     "done",
     "10 Lightest Blonde = Glamot (Colorsmetique Naturals shade list: '10 Lightest Blonde', plus separate 'High Coverage 10 Lightest Blonde') + Red Label Outlet UK ('Colorsmetique 10 Lightest Blonde 60ml', permanent, 48-h allergy test, 'for women'). "
     "Stockfile lists two barcodes (7501073184602, 7501073186651); 7501073184602 used. 7501073186651 sits next to HC 4.25 (7501073186668) in numbering, so it may be the High Coverage 10 – check pack when photos arrive. "
     + CS_SRC + "EANs not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 10.23 Pale Pearly Beige Blonde
item("7501073184237", "Revlon Revlonissimo Colorsmetique 60ml – 10.23 Pale Pearly Beige Blonde", "Unisex", 1, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Pearl Blonde", "Level 10"],
     ("Revlon Colorsmetique 60ml 10.23 Pale Pearly Beige Blonde – Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 10.23 Pale Pearly Beige Blonde, a permanent colour for a luminous, pearl-gold pale blonde. Free UK delivery over £40."),
     "A luminous pale blonde where a pearly sheen meets a whisper of gold – a soft, beige-champagne finish.",
     "Revlon Revlonissimo Colorsmetique 60ml in 10.23 Pale Pearly Beige Blonde is a unisex professional permanent hair colour at level 10, the lightest depth of the core range. "
     "Its iridescent (.2) primary reflect gives a pearly, cool sheen, while the golden (.3) secondary reflect adds just enough warmth to keep it soft and flattering – the combination creates a creamy beige-champagne blonde rather than an icy or yellow one. "
     "Revlon lists the same code as Lightest Iridescent Golden Blonde. It mixes with Creme Peroxide and gives up to 100% grey coverage.",
     [how("Prepare in a non-metallic bowl: 1 part colour to 1½ parts Revlonissimo Colorsmetique Creme Peroxide, at the strength that suits the lift required.",
          "First colour: lengths and ends for 20 minutes, then roots for a further 30 minutes (50 minutes overall).",
          "Retouch: roots for 20–25 minutes, then comb through to the ends for the final 5–10 minutes.",
          "Emulsify, rinse thoroughly, shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "10.23 Pale Pearly Beige Blonde (level 10, iridescent-golden)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Soft, pearly champagne blondes")],
     [("Champagne glow", "pearl and gold together for a soft, luminous pale blonde."),
      ("Never stark", "warmer than an ash blonde, cooler than a golden one."),
      ("Grey coverage", "up to 100%, as Revlon states for permanent shades."),
      ("Reliable timings", "clear first-colour and retouch steps from Revlon.")],
     [("Is 10.23 the same as 'Lightest Iridescent Golden Blonde'?", "Yes – it is the same Revlon code. Pale Pearly Beige Blonde describes how the pearl (iridescent) and gold reflects look together."),
      ("Will it look yellow?", "The iridescent primary reflect keeps it pearly and balanced; the gold is only a secondary note, so the result is beige rather than yellow."),
      ("Can it be used on darker hair?", "Level 10 colours need light starting hair. On darker hair the lift may be limited, so a strand test or pre-lightening may be needed.")],
     "done",
     "10.23 'Pale Pearly Beige Blonde' = Red Label Outlet UK (permanent 60ml, full grey coverage, 48-h allergy test, 'for women') + supplier name; same code = 'Lightest Iridescent Golden Blonde' on Glamot Cools shade list – both names given. "
     ".2 iridescent / .3 golden = Revlon code convention (brand charts). " + CS_SRC + "EAN 7501073184237 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 10.31 Pale Beige Blonde
item("7501073184244", "Revlon Revlonissimo Colorsmetique 60ml – 10.31 Pale Beige Blonde", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Beige Blonde", "Level 10"],
     ("Revlon Colorsmetique 60ml 10.31 Pale Beige Blonde – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 10.31 Pale Beige Blonde, a permanent colour for a warm-neutral, sand-toned very light blonde. Free UK delivery over £40."),
     "A sandy, sunlit pale blonde – golden warmth softened with ash for a natural beige finish.",
     "Revlon Revlonissimo Colorsmetique 60ml in 10.31 Pale Beige Blonde is a unisex professional permanent hair colour for a very light, warm-neutral blonde. "
     "The golden (.3) primary reflect brings a gentle glow, and the ash (.1) secondary reflect tempers it so the colour settles into a soft, sandy beige rather than a strong gold. "
     "It suits anyone who finds icy blondes too harsh but wants to avoid brassiness, and it offers up to 100% grey coverage like the rest of the Colorsmetique permanent range.",
     [how("Mix the colour with Revlonissimo Colorsmetique Creme Peroxide at a ratio of 1:1½, using a non-metallic bowl and the developer strength suited to the desired lift.",
          "Virgin hair: apply through the lengths and ends for 20 minutes, then to the roots for 30 minutes.",
          "Regrowth: treat the roots for 20–25 minutes and refresh the lengths during the last 5–10 minutes.",
          "Emulsify, rinse until clear, then shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "10.31 Pale Beige Blonde (level 10, golden-ash)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Warm-neutral, sandy very light blondes")],
     [("Sand-toned softness", "a natural beige blonde that flatters warm and neutral skin tones."),
      ("Warmth without brass", "ash keeps the golden glow in check."),
      ("Long-lasting colour", "permanent cream colour with up to 100% grey coverage."),
      ("Salon-precise", "Revlon's timing guide for first colour and retouch.")],
     [("How does 10.31 differ from 10.23?", "10.31 leads with gold softened by ash for a sandy beige; 10.23 leads with a pearly iridescent reflect and only a hint of gold."),
      ("Is 10.31 suitable for covering grey?", "Yes. Revlon states up to 100% grey coverage for its permanent Colorsmetique shades."),
      ("Which developer should I use?", "Revlonissimo Colorsmetique Creme Peroxide, mixed 1 part colour to 1½ parts developer; the strength depends on how much lift the hair needs.")],
     "done",
     "10.31 Pale Beige Blonde = Red Label Outlet UK (permanent 60ml, 48-h allergy test) + Promofarma (Colorsmetique 10.31 60ml permanent, mix with oxidant, 30–45 min, 48-h test) + supplier name. "
     ".3 golden / .1 ash = Revlon code convention. " + CS_SRC + "EAN 7501073184244 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Pure Colors 022 Iridescent
item("7501015914472", "Revlon Revlonissimo Colorsmetique Pure Colors 60ml – 0.22 Iridescent", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Mixer", "Pure Colors", "Iridescent"],
     ("Revlon Colorsmetique Pure Colors 60ml 0.22 Iridescent – Colour Mixer",
      "Shop Revlon Colorsmetique Pure Colors 60ml in 0.22 Iridescent, a permanent mixer adding a cool, violet-pearl reflect. Free UK delivery over £40."),
     "A concentrated iridescent booster for adding a cool, violet-pearl reflect to any Colorsmetique formula.",
     "Revlon Revlonissimo Colorsmetique Pure Colors 60ml in 0.22 Iridescent is a unisex permanent colour mixer, made to be intermixed with Revlonissimo Colorsmetique shades rather than worn on its own. "
     "Iridescent is Revlon's violet-based reflect, so adding 0.22 strengthens the pearly, cool element of a formula and helps counteract unwanted yellow warmth in blondes and light browns. "
     "Colourists control the effect by dosage, adding just a little to pale bases and more to deeper ones, and the finished mix is developed exactly like the rest of the permanent range.",
     [how("Add the mixer to your chosen Revlonissimo Colorsmetique shade: Revlon's dosage guide starts at about 6ml of mixer with 54ml of colour on levels 9–10 and rises to equal parts (30ml + 30ml) on level 3.",
          "Combine the total colour with Revlonissimo Colorsmetique Creme Peroxide at 1 part colour to 1½ parts developer.",
          "Apply and leave to process for 30 minutes, then emulsify, rinse and shampoo.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique Pure Colors"), ("Shade", "0.22 Iridescent (mixer)"),
      ("Product Type", "Permanent colour mixer / booster"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Adding pearly, cool reflects and countering yellow")],
     [("Pearly, cool boost", "intensifies the iridescent element of a formula."),
      ("Yellow control", "a violet-based reflect that helps neutralise yellow warmth."),
      ("Fine-tuned results", "dose it lightly or strongly depending on the base depth."),
      ("Fits the range", "intermixable with all Revlonissimo Colorsmetique shades.")],
     [("Is 0.22 a colour on its own?", "No. It is a Pure Colors mixer, meant to be added to Revlonissimo Colorsmetique shades to boost their iridescent tone."),
      ("What colour is the iridescent reflect?", "In Revlon's system iridescent is a violet-based reflect, giving a pearly, cool effect that offsets yellow."),
      ("How is it different from 0.12 Iridescent Grey?", "0.12 combines grey with iridescent for a silvery finish; 0.22 is a pure, doubled iridescent reflect for a more pearl-violet result.")],
     "done",
     "Identified as Pure Colors mixer: supplier '22 Iridescent' = 'Iridescent (022)' on revlonprofessional.com Colorsmetique mixers page (intermixable with all Colorsmetique shades, 60ml) + Nutritienda ('Revlonissimo Colorsmetique Pure Colors #0,22 60ml'). "
     "Dosage table (6ml/54ml at 9–10 up to 30/30 at level 3), 1:1½, 30 min = Revlon mixers colour chart as used by c48; iridescent = violet reflect per Revlon iridescent chart naming (c48). "
     + CS_SRC + "EAN 7501015914472 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 3 Dark Brown
item("7501073184534", "Revlon Revlonissimo Colorsmetique 60ml – 3 Dark Brown", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Dark Brown", "Level 3"],
     ("Revlon Colorsmetique 60ml 3 Dark Brown – Permanent Hair Colour",
      "Shop Revlon Colorsmetique 60ml in 3 Dark Brown, a permanent natural shade for deep, glossy brunette colour and grey coverage. Free UK delivery over £40."),
     "A deep, neutral dark brown – rich, glossy and close to black without the harshness.",
     "Revlon Revlonissimo Colorsmetique 60ml in 3 Dark Brown is a unisex professional permanent hair colour from the Naturals family, delivering a level 3 brunette with no added reflect. "
     "Its neutral tone gives a dense, natural-looking depth that suits very dark hair and anyone wanting a strong, classic brown, and it works well as the base of darker custom formulas. "
     "Mixed with Creme Peroxide, it provides up to 100% grey coverage and a glossy, even finish from root to tip.",
     [how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide in a non-metallic bowl.",
          "First application: lengths and ends for 20 minutes, then the root area for a further 30 minutes.",
          "Root touch-up: 20–25 minutes on the regrowth, then the last 5–10 minutes through the lengths if they need refreshing.",
          "Emulsify, rinse well, shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "3 Dark Brown (level 3, natural)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Deep, natural brunettes and grey coverage")],
     [("Deep and natural", "a neutral dark brown that looks rich rather than flat."),
      ("Grey coverage", "up to 100%, as Revlon states for the permanent range."),
      ("Softer than black", "depth close to black without the harsh, inky finish."),
      ("Versatile base", "ideal for building darker, custom formulas.")],
     [("Is 3 Dark Brown too close to black?", "It is deep but still a brown – a natural level 3 that softens rather than the blue-black intensity of level 1 or 2 shades."),
      ("Will it cover stubborn grey?", "Revlon states up to 100% grey coverage for permanent Colorsmetique shades; for hair over 70% grey, a High Coverage shade is also available."),
      ("Can I go lighter later?", "As a permanent colour it will not wash out, and colour cannot lift colour; going lighter later needs a professional colour removal or lightening service.")],
     "done",
     "3 Dark Brown = Glamot (Colorsmetique Naturals shade list '3 Dark Brown', 1:1.5 Creme Peroxide, 30–45 min, up to 100% grey) + Galaxus DE ('Colorsmetique 3 Dark Brown' 60ml permanent, EAN 8007376058224) + Farma2go ('Colorsmetique 3-Dark Brown 60ml', EAN 8007376058248). "
     "Galaxus 'ammonia-free' claim not used (contradicts permanent range). Italian-coded EANs differ from supplier 7501 EAN – same shade, likely different market pack. " + CS_SRC + "EAN 7501073184534 not found online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 4.5 Medium Mahogany Brown
item("7501073184664", "Revlon Revlonissimo Colorsmetique 60ml – 4.5 Medium Mahogany Brown", "Unisex", 5, "60",
     [RV, "Unisex", "Haircare", "Hair Colour", "Colorsmetique", "Revlonissimo", "Permanent Colour", "Mahogany Brown", "Level 4"],
     ("Revlon Colorsmetique 60ml 4.5 Medium Mahogany Brown – Permanent Colour",
      "Shop Revlon Colorsmetique 60ml in 4.5 Medium Mahogany Brown, a permanent colour for a warm red-brown with rich, glossy depth. Free UK delivery over £40."),
     "A warm, wine-tinged brunette – medium brown lit with a mahogany glow.",
     "Revlon Revlonissimo Colorsmetique 60ml in 4.5 Medium Mahogany Brown is a unisex professional permanent hair colour from Revlon's Reds family. "
     "It pairs a level 4 medium brown base with a single mahogany (.5) reflect, a red-violet brown tone that adds warmth and richness while staying firmly brunette rather than bright red. "
     "The result is a sophisticated, glossy brown that catches the light with a reddish glow, and like the rest of the permanent range it offers up to 100% grey coverage.",
     [how("Mix 1 part colour with 1½ parts Revlonissimo Colorsmetique Creme Peroxide, choosing the strength for the result you want.",
          "On hair that has never been coloured, start with the lengths and ends for 20 minutes, then add the roots for 30 minutes more.",
          "For a retouch, process the regrowth for 20–25 minutes and pull through to the ends for the final 5–10 minutes.",
          "Emulsify, rinse thoroughly, then shampoo and condition.", SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Colorsmetique"), ("Shade", "4.5 Medium Mahogany Brown (level 4, mahogany)"),
      ("Product Type", "Permanent cream hair colour"), ("Size", "60ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:1½ with Creme Peroxide"), ("Best For", "Warm, red-brown brunettes")],
     [("Mahogany warmth", "a rich red-brown glow that stays wearable every day."),
      ("Sophisticated finish", "deeper and more refined than a copper or bright red."),
      ("Grey coverage", "up to 100%, as Revlon states for its reds."),
      ("Clear routine", "Revlon's step-by-step timings for first colour and retouch.")],
     [("Is 4.5 Medium Mahogany Brown more red or more brown?", "Brown first. The single mahogany reflect adds a red-violet warmth, but the overall look is a medium brunette."),
      ("How is 4.5 different from 4.65?", "4.65 Medium Red Mahogany Brown leads with a red reflect for a brighter result; 4.5 uses mahogany alone for a softer, deeper warmth."),
      ("Will it suit cool skin tones?", "Mahogany has a violet undertone, so it often flatters cooler complexions as well as warm ones; a strand test is the best way to preview it.")],
     "done",
     "4.5 Medium Mahogany Brown = revlonprofessional.com Colorsmetique Reds page (shade listed; up to 100% grey; 4.65 Medium Red Mahogany Brown listed too) + Red Label Outlet UK ('Colorsmetique 4.5 Medium Mahogany Brown 60ml', permanent, 48-h allergy test, 'for women'). "
     ".5 mahogany = Revlon code convention; 'red-violet' description of mahogany is general colour theory – check. " + CS_SRC + "EAN 7501073184664 not found online. Supplier gender Unisex kept.")

write_outputs(OUT)
