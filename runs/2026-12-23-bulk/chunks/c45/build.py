import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(t): return ("What's Inside", f"<p>{t}</p>")
CREAM = {"product-form": ["Cream"]}
NC_MF = {"product-form": ["Cream"], "suitable-for-hair-type": ["Colored"]}
SAFE = "Read and follow the safety instructions and warnings supplied with the product before every use."

CE_SRC = ("Color Excel facts: ammonia-free = revlonprofessional.com + Solo Salon Supplies IE + Caretobeauty UK + eCosmetics; 1:2 mix with one of three Color Excel Energizers, "
          "apply to dry unwashed hair = Solo + Caretobeauty (three Energizers 6/10/15 vol = revlonprofessional.com Energizer page); up to 20 washes + up to 70% grey blending = brand + Caretobeauty + eCosmetics; "
          "Care Complex + cotton extract = Solo + Caretobeauty (current brand page describes newer GLOWin formula – formula-specific claims kept to the two older-formula sources; check pack). "
          "Professional use only = Caretobeauty. Processing times only on Solo (20 min natural / 30 min grey) – left out, pack instructions referenced. Brand allergy-test wording not found online – generic 'follow pack safety instructions' used. ")
NC_SRC = ("Nutri Color Filters facts: semi-permanent 3-in-1 colour, care and shine cream = revlonprofessional.com + Zalando DE + Caretobeauty; vegan = brand + Caretobeauty; "
          "provitamin B5/panthenol + ionic pigments = Zalando + Caretobeauty + Cocoon Center UK + Sally UK; towel-dried hair, 3–15 min then rinse = Zalando + Oz Hair & Beauty + Lyko + Sally (Cocoon says 15 min); "
          "no ammonia or peroxide = Oz Hair & Beauty (2 pages); strongest on light/pre-lightened hair = Zalando + Sally + Caretobeauty + Oz; intermixable = brand + Sally. "
          "Brand allergy-test wording not found online – generic 'follow pack safety instructions' used. ")

# ---------------------------------------------------------------- 1 Color Excel 6.3 Dark Golden Blonde
item("Haircare", "8007376007574", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 6.3 Dark Golden Blonde", RV, "Unisex", "13.49", 5,
     "Hair Colourant", "70", "ml", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone", "Golden Blonde"],
     ("Revlon Color Excel 70ml 6.3 Dark Golden Blonde – Ammonia-Free Colour",
      "Shop Revlon Revlonissimo Color Excel 70ml in 6.3 Dark Golden Blonde, an ammonia-free tone-on-tone colour for warm golden blonde. Free UK delivery over £40."),
     "A warm, glossy dark golden blonde from Revlon's ammonia-free Color Excel tone-on-tone range.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 6.3 Dark Golden Blonde is a unisex, ammonia-free professional cream colour for gentle, low-commitment colour changes. "
     "Shade 6.3 sits at level 6 (dark blonde) with a golden reflect, so it is a natural choice for warming up and enriching blonde hair or refreshing faded golden tones. "
     "Being tone on tone, it works with the hair's existing depth rather than lightening it, and it blends up to 70% grey for a softer, natural-looking result. "
     "The colour is built to last for up to 20 washes.",
     [keys(("Care Complex", "a cationic polymer that helps smooth the hair fibre."),
           ("Cotton extract", "helps leave hair feeling softer."),
           ("Ammonia-free formula", "for gentle, low-lift tone-on-tone colour.")),
      how("Mix 1 part Color Excel colour with 2 parts Color Excel Energizer (available in 6, 10 and 15 volume).",
          "Apply to dry, unwashed hair.",
          "Process according to the Revlon Professional instructions for your hair type and desired result.",
          "Emulsify, rinse thoroughly, then shampoo and condition.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", "6.3 Dark Golden Blonde (level 6, golden)"),
      ("Product Type", "Ammonia-free tone-on-tone cream hair colour"), ("Size", "70ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:2 with Color Excel Energizer"), ("Best For", "Adding warm golden tones and blending early grey")],
     [("Gentle on the hair", "an ammonia-free formula designed for low-lift, low-commitment colour."),
      ("Warm golden glow", "a level 6 golden reflect that brings richness and shine to dark blonde hair."),
      ("Soft grey blending", "blends up to 70% grey for a natural, multi-tonal finish."),
      ("Low commitment", "lasts up to 20 washes, ideal for trying a warmer tone.")],
     [("Will 6.3 Dark Golden Blonde lighten my hair?", "No. Color Excel is a tone-on-tone colour, so it deposits a golden dark blonde tone rather than lifting the hair. It suits hair that is already around level 6 or slightly lighter."),
      ("Does it cover grey completely?", "It is designed to blend rather than fully cover grey – up to 70% – which gives a softer, more natural result than a permanent colour."),
      ("Which developer should I use with it?", "Use one of the Color Excel Energizers at a 1:2 ratio; the 6, 10 or 15 volume options give different levels of intensity and lift, so choose according to the result you want.")],
     "done",
     CE_SRC + "Shade 6.3 Dark Golden Blonde = Solo Salon Supplies (shade carousel) + supplier name; EAN 8007376007574 not found online (Revlon 8007376 prefix). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Color Excel Playful Tones 500 Pink
item("Haircare", "8007376006270", "Revlon Revlonissimo Color Excel Playful Tones Creme Gel Color 70ml – 500 Pink", RV, "Unisex", "13.49", 1,
     "Hair Colourant", "70", "ml", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel", "Playful Tones", "Ammonia-Free", "Fashion Colour", "Pink"],
     ("Revlon Color Excel Playful Tones 70ml 500 Pink – Fashion Hair Colour",
      "Shop Revlon Color Excel Playful Tones Creme Gel Color 70ml in 500 Pink, an ammonia-free fashion shade for playful pink tones. Free UK delivery over £40."),
     "A bold, playful pink from Revlon's ammonia-free Color Excel Playful Tones fashion range.",
     "Revlon Revlonissimo Color Excel Playful Tones Creme Gel Color 70ml in 500 Pink is a unisex professional fashion shade for creative pink results. "
     "Playful Tones are part of the ammonia-free Color Excel family, designed for low-commitment colour with a high-shine, glossy finish. "
     "Shade 500 Pink can be used on its own for a statement pink or mixed with other shades in the range to adjust the intensity. "
     "Like all fashion shades, the final result depends on the starting colour of the hair, so lighter bases show the pink most vividly.",
     [inside("One 70ml tube of Revlonissimo Color Excel Playful Tones Creme Gel Color in 500 Pink."),
      how("Use as directed in the Revlon Professional Color Excel instructions supplied with the product, with the recommended Color Excel Energizer.",
          "Use pure for maximum intensity or mix with other shades to soften the tone.",
          "Carry out a strand test before full application to check the result on your hair.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Playful Tones Creme Gel Color"), ("Shade", "500 Pink"),
      ("Product Type", "Ammonia-free fashion creme gel colour"), ("Size", "70ml"), ("Gender", "Unisex"),
      ("Finish", "High-shine, glossy"), ("Best For", "Creative pink looks and colour refreshes")],
     [("Make a statement", "a fun, fashion-forward pink for bold, creative colour."),
      ("Ammonia-free", "part of the gentle, low-commitment Color Excel range."),
      ("Customisable", "use it pure or mix to fine-tune the depth of pink."),
      ("Salon-quality shine", "a glossy finish that keeps fashion colour looking fresh.")],
     [("Will 500 Pink show up on dark hair?", "Fashion shades show most clearly on light or pre-lightened hair. On darker hair the pink will be much more subtle, so a strand test is the best way to see the result first."),
      ("Can I mix 500 Pink with other shades?", "Yes. Playful Tones can be used pure or mixed to adjust the intensity of the colour."),
      ("Is it permanent?", "No. It belongs to the ammonia-free Color Excel family, which is designed for low-commitment colour rather than permanent change.")],
     "needs-review",
     "NEEDS REVIEW: Playful Tones-specific mixing ratio, developer and processing time not confirmed online – How to Use refers to pack instructions; 500 Pink shade description general only. "
     "EAN 8007376006270 = Galaxus AT (Revlon Color Excel Playful Tones Creme Gel Color 70ml 500 Pink, ammonia-free, strand test advice). Range = eCosmetics (Playful Tones: ammonia-free, demi-permanent, glossy, use pure or mixed) + revlonprofessional.com (Color Excel ammonia-free). "
     "Supplier stock 2, qty 1. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Color Excel 5.40 Intense Light Copper Brown
item("Haircare", "8007376008007", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 5.40 Intense Light Copper Brown", RV, "Unisex", "13.49", 1,
     "Hair Colourant", "70", "ml", "hair-color", GPC["hair-care"], CREAM,
     [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone", "Copper Brown"],
     ("Revlon Color Excel 70ml 5.40 Intense Light Copper Brown – Hair Colour",
      "Shop Revlon Color Excel 70ml in 5.40 Intense Light Copper Brown, an ammonia-free tone-on-tone colour for rich copper brown. Free UK delivery over £40."),
     "A rich, intense copper on a light brown base – ammonia-free Color Excel colour with a glossy finish.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 5.40 Intense Light Copper Brown is a unisex, ammonia-free professional cream colour for vibrant, low-commitment copper tones. "
     "Shade 5.40 combines a level 5 light brown depth with an intense copper reflect, giving brunettes a warm, fiery richness. "
     "For vivid shades like coppers and reds, the formula uses C5 technology to help keep the colour long-lasting, while the tone-on-tone action enhances rather than lifts the natural base. "
     "The result lasts up to 20 washes and blends up to 70% grey.",
     [keys(("C5 technology", "a colourant system for intense red, orange and burgundy shades, helping the result last."),
           ("Care Complex", "a cationic polymer that helps smooth the hair."),
           ("Cotton extract", "helps improve softness.")),
      how("Combine the colour with Color Excel Energizer at a ratio of 1:2.",
          "Apply evenly to dry, unwashed hair.",
          "Leave to develop as described in the Revlon Professional instructions, adjusting for hair type and desired intensity.",
          "Emulsify with a little water, rinse well, then shampoo and condition.",
          SAFE)],
     [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", "5.40 Intense Light Copper Brown (level 5, intense copper)"),
      ("Product Type", "Ammonia-free tone-on-tone cream hair colour"), ("Size", "70ml"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:2 with Color Excel Energizer"), ("Best For", "Warm, vibrant copper tones on brown hair")],
     [("Fiery yet wearable", "an intense copper reflect on a light brown base for warmth with depth."),
      ("Made for vivid shades", "C5 technology is designed to keep coppers and reds rich for longer."),
      ("No ammonia", "a gentle, low-commitment way to add colour and shine."),
      ("Natural grey blending", "softens up to 70% grey rather than covering it flatly.")],
     [("What does 5.40 Intense Light Copper Brown look like?", "It is a light brown (level 5) with a strong copper reflect, giving a warm, rich auburn-brown finish on hair at a similar depth."),
      ("Will the copper fade quickly?", "Color Excel is designed to last up to 20 washes, and its C5 technology is specifically for intense red, orange and copper shades to help them stay vibrant."),
      ("Can I use it to go lighter?", "No. As a tone-on-tone colour it adds tone and shine without meaningful lift, so it is best on hair that is already around level 5.")],
     "done",
     CE_SRC + "C5 technology for intense red/orange/burgundy shades = Solo + Caretobeauty. Shade 5.40 Intense Light Copper Brown = Solo shade list + supplier name; EAN 8007376008007 not found online. Supplier stock 2, qty 1. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Magnet Blondes Ultimate Powder 7 45g
item("Haircare", "8432225126753", "Revlon Magnet Blondes Ultimate 7 Lightening Powder 45g", RV, "Unisex", "12.49", 5,
     "Hair Colourant", "45", "g", "hair-color", GPC["hair-care"], {},
     [RV, "Unisex", "Haircare", "Hair Lightener", "Bleach", "Magnet Blondes", "Ammonia-Free", "Up to 7 Levels", "Professional"],
     ("Revlon Magnet Blondes Ultimate 7 Lightening Powder 45g – 7 Levels",
      "Shop Revlon Magnet Blondes Ultimate 7 Lightening Powder 45g, an ammonia-free bleach giving up to 7 levels of lift. Free UK delivery over £40."),
     "A professional, ammonia-free lightening powder with up to seven levels of lift, in a handy 45g sachet.",
     "Revlon Magnet Blondes Ultimate 7 Lightening Powder 45g is a unisex, medium-lift hair lightener from Revlon Professional's Magnet Blondes range, formulated without added ammonia. "
     "It delivers up to 7 levels of lift for bright, clear blonde results and is ideal for highlights, balayage or full-head lightening. "
     "It is part of the Magnet BondIN system, designed to help protect the hair's internal bonds during lightening. "
     "The single 45g sachet makes it easy to mix just what you need for one application.",
     [inside("One 45g sachet of Revlon Magnet Blondes Ultimate 7 Lightening Powder."),
      how("Mix 1 part powder with 2 parts Magnet Ultimate Oil Developer (10, 20 or 30 volume, chosen for the natural shade, desired lift and hair condition) in a non-metallic bowl.",
          "Apply immediately to dry, unwashed hair; for regrowth, apply to the roots only using no more than 20 volume and avoid overlapping previously lightened hair.",
          "Process for a maximum of 45 minutes, checking every 5 minutes; do not use heat or steam to speed it up.",
          "Rinse thoroughly, then shampoo and condition.",
          "Wear gloves, do a strand test first and " + SAFE[0].lower() + SAFE[1:])],
     [("Brand", RV), ("Product Name", "Magnet Blondes Ultimate Powder 7"), ("Product Type", "Ammonia-free hair lightening powder (bleach)"),
      ("Lift", "Up to 7 levels"), ("Size", "45g sachet"), ("Gender", "Unisex"),
      ("Mixing Ratio", "1:2 with developer (recommended)"), ("Best For", "Highlights, balayage and full-head lightening")],
     [("Serious lift", "up to 7 levels for bright, clear blonde results."),
      ("Bond-protecting system", "part of Magnet BondIN, designed to help protect the hair's internal bonds."),
      ("No added ammonia", "formulated without adding ammonia."),
      ("Single-use sachet", "a 45g portion that keeps mixing simple and waste low.")],
     [("How much lift does Ultimate 7 give?", "Up to 7 levels, depending on the starting colour, the developer strength and how long it is processed."),
      ("Which developer should I mix it with?", "Revlon recommends Magnet Ultimate Oil Developer at 10, 20 or 30 volume, mixed 1:2. For root regrowth, use no more than 20 volume."),
      ("Can I use heat to speed it up?", "No. Revlon advises against steam or artificial heat; process for up to 45 minutes, checking every 5 minutes.")],
     "done",
     "EAN 8432225126753 = Superdrug (Revlon Professional Magnet Blondes 7 x 45g Lightening Powder, mp-00550540 – '7' read as Ultimate 7, 45g sachet) + Glow Empire UK (Magnet Blondes Lightening Powder 45g). "
     "Up to 7 levels = revlonprofessional.com + Glow Empire + Galaxus CH; ammonia-free (formulated without added ammonia) = brand + Galaxus; 1:2 = brand (recommended, range 1:1.5–1:2.5) + Superdrug; developer 10/20/30 vol Magnet Ultimate Oil = brand (Superdrug 20/30 vol); "
     "max 45 min, check every 5 min, no heat, roots ≤20 vol = brand (Superdrug 20–50 min); highlights/balayage/full head + gloves + strand test = Superdrug; BondIN system = brand. "
     "No 'Powder' product-form metaobject exists – product-form metafield left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- Nutri Color helper
def nc(bc, shade, size, price, qty, gender, tags_extra, seo, hook, opening, shade_line, love, faqs, status, note, specs_extra=(), fl=None):
    title = f"Revlon Nutri Color Filters 3 in 1 Cream {size}ml – {shade}"
    blocks = [keys(("Provitamin B5 (panthenol)", "helps nourish and protect the hair for a softer, shinier feel."),
                   ("Ionic pigments", "deposit colour directly for an instant, vibrant tone."),
                   ("Conditioning cream base", "colour, care and shine in one step.")),
              how("Shampoo hair and towel-dry so it is damp but not dripping.",
                  "Wearing gloves, apply evenly from roots to ends.",
                  "Leave on for around 3 minutes to refresh colour, or up to 15 minutes for a more intense result on pre-lightened or bleached hair.",
                  "Rinse thoroughly until the water runs clear, then style as usual.",
                  SAFE)]
    specs = [("Brand", RV), ("Product Name", "Nutri Color Filters 3 in 1 Cream"), ("Shade", shade),
             ("Product Type", "Semi-permanent direct colour conditioning cream"), ("Size", fl or f"{size}ml"), ("Gender", gender)] + list(specs_extra)
    item("Haircare", bc, title, RV, gender, price, qty, "Hair Colourant" if gender != "Women" else "Hair Cream", str(size), "ml", "hair-color",
         GPC["hair-care"], NC_MF, [RV, gender, "Haircare", "Hair Colour", "Nutri Color Filters", "Semi-Permanent", "Vegan"] + tags_extra,
         seo, hook, opening, blocks, specs, love, faqs, status, NC_SRC + note)

# ---------------------------------------------------------------- 5 Nutri Color 300 Yellow 100ml (supplier gender Women)
nc("8007376047075", "300 Yellow", 100, "12.99", 5, "Women", ["Golden", "Toning"],
   ("Revlon Nutri Color Filters 100ml 300 Yellow – Semi-Permanent Colour",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 100ml in 300 Yellow, a semi-permanent mask that boosts golden tones. Free UK delivery over £40."),
   "A golden-yellow colour mask that intensifies warm blonde tones while conditioning and adding shine.",
   "Revlon Nutri Color Filters 3 in 1 Cream 100ml in 300 Yellow is a semi-permanent colour, care and shine treatment for women, from Revlon Professional's vegan Nutri Color range. "
   "Shade 300 Yellow is a fashion filter that strengthens golden tones on medium blonde bases and adds a golden sheen to darker hair. "
   "Like the rest of the range, it deposits colour directly with ionic pigments while provitamin B5 nourishes, so hair looks brighter and feels softer in a single step. "
   "The effect is most intense on very light hair, whether natural or coloured.",
   None,
   [("Boosts golden blonde", "intensifies warm, sunny tones on blonde hair."),
    ("Colour plus care", "conditions with provitamin B5 while it colours."),
    ("Quick refresh", "a few minutes is enough to revive faded golden tones."),
    ("Mix and match", "intermixable with other Nutri Color Filters shades.")],
   [("What does 300 Yellow do?", "It intensifies golden tones on medium blonde hair and gives darker hair a golden shine. On very light hair the yellow-gold effect is strongest."),
    ("Will it neutralise brassiness?", "No – it adds warmth rather than cancelling it. For cooler results you would choose a cool or silver shade from the range instead."),
    ("How long should I leave it on?", "Around 3 minutes for a light refresh, or up to 15 minutes for a stronger golden result.")],
   "done",
   "300 Yellow shade purpose (gold on medium blonde, golden shine on darker hair, most intense on very light bases) = Zalando DE; Lyko confirms shade 300 100ml + usage. EAN 8007376047075 not found online (sits in the 0470xx/0471xx Nutri Color run). "
   "Supplier gender Women kept (rest of range is listed Unisex by supplier).",
   specs_extra=[("Best For", "Intensifying golden tones on blonde hair")])

# ---------------------------------------------------------------- 6 Nutri Color 054 Coral 100ml
nc("8007376047167", "054 Coral", 100, "12.99", 5, "Unisex", ["Coral", "Fashion Colour"],
   ("Revlon Nutri Color Filters 100ml 054 Coral – Semi-Permanent Colour",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 100ml in 054 Coral, a vegan semi-permanent mask for vibrant coral tones. Free UK delivery over £40."),
   "A vibrant coral colour mask that refreshes and intensifies warm pink-orange tones while it conditions.",
   "Revlon Nutri Color Filters 3 in 1 Cream 100ml in 054 Coral is a unisex, semi-permanent colour mask that delivers colour, care and shine in one easy step. "
   "Shade 054 Coral is a fashion tone for bold, warm coral results and for reviving coral shades that have started to fade. "
   "Ionic pigments deposit the colour directly, with no ammonia or peroxide, while provitamin B5 helps keep hair soft and glossy. "
   "It shows most vividly on pre-lightened or bleached hair.",
   None,
   [("Fashion-ready coral", "a bright, warm shade for a bold, playful look."),
    ("Keep colour fresh", "revives faded coral tones between colour services."),
    ("No ammonia or peroxide", "a direct colour that conditions as it tints."),
    ("Creative control", "can be mixed with other shades or Clear to adjust intensity.")],
   [("Will 054 Coral work on brown hair?", "The colour shows best on light, pre-lightened or bleached hair. On darker hair the effect will be a subtle warm tint at most."),
    ("How can I make the coral softer?", "Use a shorter leave-on time or mix it with Nutri Color Filters Clear to dilute the intensity."),
    ("Is it suitable for damaged hair?", "Very porous or damaged hair can take the colour unevenly, so do a strand test first.")],
   "done",
   "054 Coral = Oz Hair & Beauty (refreshes/intensifies coral tones, 3–15 min, patch/strand test on damaged or porous hair) + Lyko (coral shades, 100ml). Mix with Clear = revlonprofessional.com. EAN 8007376047167 not found online. Supplier gender Unisex kept.",
   specs_extra=[("Best For", "Bold coral looks and refreshing faded coral")])

# ---------------------------------------------------------------- 7 Nutri Color 097 Turquoise 100ml
nc("8007376047174", "097 Turquoise", 100, "12.99", 5, "Unisex", ["Turquoise", "Fashion Colour"],
   ("Revlon Nutri Color Filters 100ml 097 Turquoise – Fashion Hair Colour",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 100ml in 097 Turquoise, a semi-permanent colour mask for vivid turquoise effects. Free UK delivery over £40."),
   "A vivid turquoise colour mask for creative, head-turning colour with added care and shine.",
   "Revlon Nutri Color Filters 3 in 1 Cream 100ml in 097 Turquoise is a unisex semi-permanent colour mask for bold, fashion-forward colour. "
   "Shade 097 Turquoise is a fashion filter that gives a vibrant blue-green for creative effects, at its brightest on very light or pre-lightened hair. "
   "It is a nutritive repigmenting treatment: ionic pigments revive and deposit colour, and panthenol nourishes for a soft, shiny finish. "
   "Being semi-permanent, it lets you experiment with turquoise without a long-term commitment.",
   None,
   [("Statement colour", "a striking turquoise for those who love it bold."),
    ("Nourishing formula", "panthenol leaves hair soft and shiny."),
    ("Low commitment", "semi-permanent colour that gradually fades."),
    ("Great for refreshing", "revives faded blue-green fashion colour.")],
   [("Do I need to bleach my hair first?", "For a true turquoise, the hair needs to be very light. On darker, unlightened hair the shade will barely show."),
    ("Will it cover grey or colour my roots?", "It is a repigmenting treatment for colour-treated and lightened hair rather than a root or grey-coverage colour."),
    ("How often can I use it?", "It can be used regularly to keep turquoise topped up; a short application refreshes colour, while longer gives a deeper result.")],
   "done",
   "EAN 8007376047174 = Cocoon Center UK (NutriColor Filter Turquoise 097 100ml; repigmenting treatment for colour-treated/highlighted hair; panthenol; no root/grey effect; 15 min). "
   "Shade = Zalando DE (vibrant turquoise for creative effects, best on very light hair, 3–15 min). Grey/roots point from Cocoon only – worded generally. Supplier gender Unisex kept.",
   specs_extra=[("Best For", "Creative turquoise looks on light or pre-lightened hair")])

# ---------------------------------------------------------------- 8 Nutri Color Blush 100ml
nc("8007376047198", "Blush", 100, "12.99", 5, "Unisex", ["Blush", "Nude Tone", "Mixing Shade"],
   ("Revlon Nutri Color Filters 100ml Blush – Nude Rose Toning Colour",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 100ml in Blush, a semi-permanent toning cream for soft nude-rose tones. Free UK delivery over £40."),
   "A soft nude-rose toning cream that adds iridescent warmth or turns other shades vintage.",
   "Revlon Nutri Color Filters 3 in 1 Cream 100ml in Blush is a unisex, semi-permanent toning cream that colours, conditions and adds shine in one step. "
   "Used on its own, Blush gives a delicate nude tone balanced between iridescent and rosy reflects. "
   "It is also one of the range's key mixing shades: blended with other Nutri Color Filters colours it softens them towards muted, vintage-style tones, and the final shade is visible in the bowl. "
   "Provitamin B5 helps keep hair soft and shiny while it tones.",
   None,
   [("Soft, flattering tone", "a nude-rose finish with a gentle iridescent shimmer."),
    ("Mixing essential", "turns brighter shades into muted, vintage-inspired colours."),
    ("What you see is what you get", "the final target shade shows in the bowl after mixing."),
    ("Conditions as it tones", "provitamin B5 for a soft, glossy feel.")],
   [("What colour is Blush on its own?", "A subtle nude tone with a balance of iridescent and rose reflects – soft rather than a bright pink."),
    ("How do I use Blush as a mixer?", "Blend it with another Nutri Color Filters shade to tone it down towards a more muted, vintage look. Check the colour in the bowl before applying."),
    ("Which hair does it show best on?", "Like all the filters, it is most visible on light or pre-lightened hair.")],
   "done",
   "Blush = Zalando DE (nude tone balancing iridescent and rose shades; base for vintage colours) + revlonprofessional.com (Blush named as mixing shade with Shadow/Clear; target shade visible in the bowl). EAN 8007376047198 not found online. Supplier gender Unisex kept.",
   specs_extra=[("Best For", "Nude-rose toning and softening other shades")])

# ---------------------------------------------------------------- 9 Nutri Color Shadow 100ml
nc("8007376047181", "Shadow", 100, "13.49", 5, "Unisex", ["Shadow", "Smoky", "Mixing Shade"],
   ("Revlon Nutri Color Filters 100ml Shadow – Smoky Ash Mixing Colour",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 100ml in Shadow, a semi-permanent ash-blue mixing filter for smoky effects. Free UK delivery over £40."),
   "A deep, smoky mixing filter with an ash-blue base for moody, muted colour effects.",
   "Revlon Nutri Color Filters 3 in 1 Cream 100ml in Shadow is a unisex, semi-permanent mixing filter for smoky colour effects. "
   "Its deep shade combines a strong ashy component with blue, so on its own it gives a dark, anthracite-like smokiness and, mixed with other filters, it adds depth and mutes brightness. "
   "The resulting colour can be seen in the bowl before you apply it. "
   "As with every Nutri Color Filters shade, it colours, conditions with provitamin B5 and boosts shine in one step.",
   None,
   [("Smoky effects", "an ash-blue depth for moody, grungy colour looks."),
    ("Tones down brights", "mix with other shades to add depth and mute intensity."),
    ("Cool-toned", "a strong ashy element helps create cooler results."),
    ("Colour, care, shine", "a semi-permanent mask that conditions as it works.")],
   [("Can I use Shadow on its own?", "Yes – it gives a deep, smoky ash tone, especially visible on light hair. It is also designed as a mixing filter to deepen other shades."),
    ("How is Shadow different from Blush?", "Shadow adds smoky, ash-blue depth, while Blush adds a soft nude-rose tone; both are used to adjust other shades."),
    ("Is the result permanent?", "No. It is semi-permanent and fades gradually with washing.")],
   "done",
   "Shadow = Zalando DE (mixing filter for smoky effects, high ash component with blue, 'shadow/anthracite') + revlonprofessional.com (Shadow named as mixing shade, target shade visible in bowl). EAN 8007376047181 not found online. Price £13.49 as supplied. Supplier gender Unisex kept.",
   specs_extra=[("Best For", "Smoky effects and deepening other shades")])

# ---------------------------------------------------------------- 10 Nutri Color 1011 Intense Silver 240ml
nc("8007376058767", "1011 Intense Silver", 240, "17.99", 5, "Unisex", ["Silver", "Toning", "Metal Ice"],
   ("Revlon Nutri Color Filters 240ml 1011 Intense Silver – Toning Mask",
    "Shop Revlon Nutri Color Filters 3 in 1 Cream 240ml in 1011 Intense Silver, a semi-permanent mask for silver tones on light hair. Free UK delivery over £40."),
   "An intense silver toning mask for icy, metallic results on very light hair – in a generous 240ml size.",
   "Revlon Nutri Color Filters 3 in 1 Cream 240ml in 1011 Intense Silver is a unisex, semi-permanent colour mask from the Metal Ice family of shades. "
   "It is designed to create intense silver and titanium tones on very light hair and, on extremely light bases, to give an ashy finish. "
   "Panthenol nourishes and hydrates, ionic pigments deliver an instant vibrant tone and a conditioning system leaves hair shiny and healthy-looking. "
   "The larger 240ml size is ideal for regular top-ups or longer hair.",
   None,
   [("Icy silver results", "intense silver and titanium tones on very light hair."),
    ("Keeps silver fresh", "tops up silver between colour services."),
    ("Large 240ml tube", "plenty for longer hair or frequent use."),
    ("Vegan formula", "colour, care and shine without animal-derived ingredients.")],
   [("What base does 1011 Intense Silver need?", "It is made for very light hair. On extremely light bases it gives an ashy silver, while darker hair will show little effect."),
    ("How long should I leave it on?", "About 3 minutes to refresh colour, or up to 15 minutes for an intense silver on pre-lightened or bleached hair."),
    ("Is the 240ml the same formula as the 100ml?", "Yes – it is the same Nutri Color Filters 3 in 1 Cream in a larger size.")],
   "done",
   "EAN 8007376058767 = Caretobeauty (Nutri Color Filters 3-in-1 Cream 1011 Intense Silver 240ml; Metal-Ice family; panthenol, ionic pigments, conditioning system; vegan; 3/15 min; professional use only; marked discontinued colour). "
   "240ml + 3/15 min + provitamin B5 = Sally Beauty UK; silver/titanium on very light hair, ashy on extremely light = Zalando DE (100ml page). Supplier gender Unisex kept.",
   specs_extra=[("Shade Family", "Metal Ice"), ("Best For", "Silver and ash toning on very light hair")], fl="240ml")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c45")
