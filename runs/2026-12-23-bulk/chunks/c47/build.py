import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
RV = "Revlon"

def item(bc, title, price, qty, tags, seo, hook, opening, blocks, specs, love, faqs, status, note):
    add(cat_name="Haircare", bc=bc, title=title, vendor=RV, type="Haircare", gender="Unisex", cat=TAXON["hair-color"],
        price=price, cmp=None, qty=qty, form="Hair Colourant", size="70", unit="ml", gpc=GPC["hair-care"], tags=tags,
        seo=seo, mf={"product-form": ["Cream"]}, desc=std_body(hook, opening, blocks, specs, love, faqs), status=status,
        note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SAFE = "Read and follow the safety instructions and warnings supplied with the product before every use."

CE_SRC = ("Color Excel facts: ammonia-free (formulated without adding ammonia), 70ml, up to 20 washes, up to 70% grey blending = revlonprofessional.com Color Excel page + eCosmetics + Caretobeauty (per c45 research); "
          "1:2 with Color Excel Energizer (6/10/15 vol), dry unwashed hair = Solo Salon Supplies IE + Caretobeauty + brand Energizer page; Care Complex + cotton extract = Welzo + Caretobeauty "
          "(current brand page describes newer GLOWin formula – formula claims kept general, check pack); C5 for intense reds/coppers = Solo + Caretobeauty. "
          "Processing time left to pack instructions. Brand allergy-test wording not found online – generic 'follow pack safety instructions' used. ")
GL_SRC = ("Color Excel Gloss facts: ammonia-free acid-technology tone-on-tone toner, zero lift, deposit only, restores hair pH after lightening = revlonprofessional.com (Color Excel Gloss by Revlonissimo page) + Colour World UK; "
          "1:2 with Color Excel Gloss Energizer 4 vol (1.2%), damp hair before shampoo, bottle or brush, emulsify/rinse/shampoo = brand page + Solo Salon Supplies IE (Gloss Energizer page); "
          "processing times (neutralising 5–10 min, ultra-neutralising/trendy 5–20 min, check visually) = brand + Solo; Clear for softer/pastel results = brand + Colour World. "
          "Not the newer 'Color Excel Gloss Acidic Gloss Treatment' (different shade codes). Brand allergy-test wording not found online – generic pack-safety line used. ")
CE_HOW = lambda extra: how("Mix 1 part colour with 2 parts Color Excel Energizer, choosing the 6, 10 or 15 volume strength for the result you want.",
                           "Apply evenly to dry, unwashed hair with a tint brush.",
                           extra,
                           "Emulsify with a little warm water, rinse thoroughly, then shampoo and condition.",
                           SAFE)
GL_HOW = lambda t: how("Mix 1 part Color Excel Gloss with 2 parts Color Excel Gloss Energizer 4 vol (1.2%).",
                       "Apply to damp hair before shampooing, using an applicator bottle or tint brush.",
                       t,
                       "Gently emulsify, rinse, shampoo and follow with a caring treatment.",
                       SAFE)
CE_SPECS = lambda shade: [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Tone on Tone"), ("Shade", shade),
                          ("Product Type", "Ammonia-free tone-on-tone creme gel hair colour"), ("Size", "70ml"), ("Gender", "Unisex"),
                          ("Mixing Ratio", "1:2 with Color Excel Energizer")]
GL_SPECS = lambda shade, grp: [("Brand", RV), ("Product Name", "Revlonissimo Color Excel Gloss"), ("Shade", shade), ("Shade Group", grp),
                               ("Product Type", "Ammonia-free acid-technology toning gloss"), ("Size", "70ml"), ("Gender", "Unisex"),
                               ("Mixing Ratio", "1:2 with Color Excel Gloss Energizer 4 vol")]
CE_TAGS = [RV, "Unisex", "Haircare", "Hair Colour", "Color Excel", "Revlonissimo", "Ammonia-Free", "Tone on Tone"]
GL_TAGS = [RV, "Unisex", "Haircare", "Hair Toner", "Color Excel Gloss", "Revlonissimo", "Ammonia-Free", "Toner"]

# ---------------------------------------------------------------- 1 Color Excel 4.65 Medium Red Mahogany Brown
item("8007376007833", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 4.65 Medium Red Mahogany Brown", "13.49", 5,
     CE_TAGS + ["Red Mahogany", "Brown"],
     ("Revlon Color Excel 70ml 4.65 Medium Red Mahogany Brown – Hair Colour",
      "Shop Revlon Color Excel 70ml in 4.65 Medium Red Mahogany Brown, an ammonia-free tone-on-tone creme gel for deep red-mahogany. Free UK delivery over £40."),
     "A deep, wine-tinged brunette that marries red warmth with mahogany richness, in a gentle ammonia-free creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 4.65 Medium Red Mahogany Brown is a unisex professional creme gel colour, formulated without adding ammonia, for rich colour without a permanent commitment. "
     "The shade sits at level 4, a medium brown, with a red primary reflect and a mahogany secondary reflect, giving dark hair a glowing cherry-wood depth that catches the light. "
     "As a tone-on-tone colour it enriches and refreshes the natural base rather than lightening it, and it softly blends up to 70% grey. "
     "The result fades gradually over up to 20 washes, so it is an easy way to try a redder brunette.",
     [keys(("Ammonia-free creme gel", "deposits rich tone with minimal lift."),
           ("Care Complex with cotton extract", "helps leave hair softer and easier to manage after colouring."),
           ("Reflective pigments", "for a glossy, multi-tonal brunette finish.")),
      CE_HOW("Leave to develop for the time given in the Revlon Professional instructions, depending on hair type and the intensity wanted.")],
     CE_SPECS("4.65 Medium Red Mahogany Brown (level 4, red-mahogany)") + [("Best For", "Adding red-mahogany warmth to dark brown hair")],
     [("Cherry-wood depth", "red and mahogany reflects give medium brown hair real richness."),
      ("No permanent commitment", "fades softly over up to 20 washes."),
      ("Kind to the hair", "an ammonia-free, low-lift formula with a conditioning care complex."),
      ("Blends early grey", "softens up to 70% grey for a natural, dimensional finish.")],
     [("Is 4.65 more red or more brown?", "It is a medium brown base (level 4) with red as the main reflect and mahogany as the secondary one, so it reads as a rich brown with a clear red-violet warmth rather than a bright red."),
      ("Will it show on very dark or black hair?", "Because it does not lift, the effect on hair darker than level 4 will be a subtle warm sheen rather than a visible change of colour."),
      ("Can it be used to refresh faded red-brown lengths?", "Yes. Tone-on-tone colours like Color Excel are well suited to reviving faded tones on the mid-lengths and ends between permanent colour services.")],
     "needs-review",
     "NEEDS REVIEW: shade 4.65 Medium Red Mahogany Brown not found on any brand/retailer shade list online (name from supplier only; level/reflect wording follows standard Revlon numbering – check pack). EAN 8007376007833 not found online (Revlon 8007376 run). "
     + CE_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Color Excel 5.41 Light Chestnut Ash Brown
item("8007376008090", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 5.41 Light Chestnut Ash Brown", "13.49", 5,
     CE_TAGS + ["Chestnut", "Ash Brown"],
     ("Revlon Color Excel 70ml 5.41 Light Chestnut Ash Brown – Hair Colour",
      "Shop Revlon Color Excel 70ml in 5.41 Light Chestnut Ash Brown, an ammonia-free tone-on-tone colour for soft, balanced brown. Free UK delivery over £40."),
     "A softly balanced light brown where chestnut warmth meets a cool ash veil – easy, natural-looking colour without ammonia.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 5.41 Light Chestnut Ash Brown is a unisex professional creme colour, formulated without adding ammonia, for gentle tone-on-tone results. "
     "At level 5 it is a light brown, and its chestnut reflect is tempered by an ash secondary tone, so the finish is warm enough to look healthy but cool enough to keep brassiness in check. "
     "It refreshes and evens out brown hair at a similar depth instead of lifting it, and blends up to 70% grey. "
     "Colour lasts for up to 20 washes, making it a forgiving choice for anyone who wants a polished, natural brunette.",
     [keys(("Ammonia-free formula", "for low-lift colour that works with the natural base."),
           ("Care Complex with cotton extract", "helps soften the hair as it colours."),
           ("Fine reflective pigments", "for an even, shiny finish from roots to ends.")),
      CE_HOW("Develop according to the Revlon Professional instructions on the pack, adjusting for hair type and the depth of tone required.")],
     CE_SPECS("5.41 Light Chestnut Ash Brown (level 5, chestnut-ash)") + [("Best For", "Natural, balanced light brown and toning down warmth")],
     [("Warm meets cool", "chestnut richness softened by ash for a balanced, wearable brown."),
      ("Tames unwanted warmth", "the ash element helps keep brown hair from looking brassy."),
      ("Gentle formula", "no added ammonia and a conditioning care complex."),
      ("Fuss-free upkeep", "fades gradually over up to 20 washes with no harsh regrowth line.")],
     [("Will 5.41 look warm or ashy?", "Both, in balance: the chestnut reflect gives warmth while the ash secondary tone cools it slightly, so the overall result is a natural, neither-too-warm-nor-too-cool light brown."),
      ("Can I use it on hair lighter than level 5?", "It will deposit colour and take lighter hair towards a light brown, so check the result with a strand test first – it does not lighten darker hair."),
      ("How much grey will it cover?", "It is designed to blend rather than fully cover grey, softening up to 70% for a natural look.")],
     "done",
     "Shade + EAN 8007376008090 = Superdrug UK (Revlon Color Excel Hair Colour 70ml 5.41 Light Chestnut Ash Brown, ammonia-free cream, dry unwashed hair, 48-h patch test advised – Superdrug's hyaluronic acid/soy protein claim not used, unconfirmed). Supplier spelling 'Chesnut' corrected to Chestnut. "
     + CE_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 3 Color Excel 66.40 C5 Intense Copper
item("8007376008205", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 66.40 C5 Intense Copper", "13.49", 5,
     CE_TAGS + ["Copper", "C5", "Red Hair"],
     ("Revlon Color Excel 70ml 66.40 C5 Intense Copper – Hair Colour",
      "Shop Revlon Color Excel 70ml in 66.40 C5 Intense Copper, an ammonia-free tone-on-tone creme gel for blazing dark blonde copper. Free UK delivery over £40."),
     "A blazing, autumn-leaf copper with C5 vibrancy, in a low-commitment ammonia-free creme gel.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 66.40 C5 Intense Copper is a unisex professional creme gel colour, formulated without adding ammonia, for bold copper results. "
     "The doubled 66 marks an intensified dark blonde depth, and the 40 a pure, strong copper reflect, so the shade gives a fiery, saturated copper on hair around level 6. "
     "It belongs to the C5 shades, Revlon's technology for intense reds and coppers that is designed to keep vivid tones rich for longer. "
     "Being tone on tone, it adds colour and shine without lifting, and it lasts up to 20 washes.",
     [keys(("C5 technology", "a colourant system for intense red, copper and orange tones that helps them stay vibrant."),
           ("Care Complex with cotton extract", "helps keep hair soft and manageable."),
           ("Ammonia-free creme gel", "for gentle, low-lift colour.")),
      CE_HOW("Process as directed in the Revlon Professional instructions, checking the copper intensity as it develops.")],
     CE_SPECS("66.40 C5 Intense Copper (intense dark blonde depth, pure copper)") + [("Best For", "Statement copper and reviving faded red-heads")],
     [("Head-turning copper", "a saturated, fiery tone that makes a statement."),
      ("Built for vibrancy", "C5 technology is designed to keep intense coppers looking fresh."),
      ("Refresh redheads", "ideal for topping up copper that has washed out."),
      ("Gentle on the hair", "no added ammonia and no lift.")],
     [("What base does 66.40 work best on?", "It is an intense copper at a dark blonde depth, so it shows most strongly on hair around level 6 or slightly lighter. On darker hair the copper appears as a warm glow."),
      ("What does C5 mean?", "C5 is Revlon's technology for its most intense red and copper shades, designed to help these vivid tones last."),
      ("How long will the copper last?", "Color Excel lasts up to 20 washes; using colour-care products and cooler water helps vivid coppers stay brighter for longer.")],
     "needs-review",
     "NEEDS REVIEW: shade 66.40 C5 Intense Copper not found on any brand/retailer shade list online (name from supplier only; depth/reflect wording follows standard Revlon numbering – check pack). EAN 8007376008205 not found online. "
     + CE_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Color Excel 66.66 C5 Intense Purple Red
item("8007376008243", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 66.66 C5 Intense Purple Red", "13.99", 4,
     CE_TAGS + ["Purple Red", "C5", "Red Hair"],
     ("Revlon Color Excel 70ml 66.66 C5 Intense Purple Red – Hair Colour",
      "Shop Revlon Color Excel 70ml in 66.66 C5 Intense Purple Red, an ammonia-free tone-on-tone colour for a bold berry-crimson red. Free UK delivery over £40."),
     "A deep, berry-crimson red with a violet edge – vivid C5 colour without ammonia.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 66.66 C5 Intense Purple Red is a unisex, ammonia-free professional creme gel for dramatic red results. "
     "Its doubled numbers signal intensity on both counts: an intense dark blonde depth and a doubled red reflect, which on the hair reads as a rich crimson with a purple, berry-like cast. "
     "As a C5 shade it uses Revlon's technology for intense reds, designed to keep the colour saturated, while the tone-on-tone action deposits without lifting. "
     "Colour lasts up to 20 washes and blends up to 70% grey.",
     [keys(("C5 technology", "designed for Revlon's most intense red and burgundy shades to help them last."),
           ("Care Complex with cotton extract", "for softer, more manageable hair after colouring."),
           ("Ammonia-free formula", "low-lift colour that works with the existing base.")),
      CE_HOW("Leave to develop as stated in the Revlon Professional instructions, watching the intensity on lighter or porous lengths.")],
     CE_SPECS("66.66 C5 Intense Purple Red (intense dark blonde depth, intense red-violet)") + [("Best For", "Bold crimson and berry-red looks")],
     [("Unapologetically red", "a saturated crimson with a purple edge for maximum impact."),
      ("Lasting vibrancy", "C5 technology is made for intense reds."),
      ("Low commitment", "fades softly over up to 20 washes."),
      ("Care while colouring", "the care complex helps leave hair soft.")],
     [("Is 66.66 more purple or more red?", "It is a red first, with a purple-violet cast – think deep crimson or berry rather than a true purple."),
      ("Will it look the same on brown hair?", "On hair darker than dark blonde it will give a red-violet sheen rather than the full bright crimson, because the colour does not lift."),
      ("How do I stop the red fading quickly?", "Reds naturally fade faster than other tones; colour-safe shampoo, cool rinses and less heat styling help it stay vivid through its up-to-20-wash life.")],
     "done",
     "Shade + EAN 8007376008243 = Superdrug UK (Revlonissimo Color Excel Creme Gel 70ml 66.66 Intense Purple Red, ammonia-free demi-permanent tone on tone) + Welzo UK (GTIN match; ammonia-free, vegan, Care Complex with cotton extract, up to 70% grey) + eCosmetics (66.66 Intense Purple Red in shade list). "
     + CE_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Color Excel 9 Very Light Blonde
item("8007376007482", "Revlon Revlonissimo Color Excel Tone on Tone 70ml – 9 Very Light Blonde", "13.49", 5,
     CE_TAGS + ["Very Light Blonde", "Natural Blonde"],
     ("Revlon Color Excel 70ml 9 Very Light Blonde – Ammonia-Free Colour",
      "Shop Revlon Color Excel 70ml in 9 Very Light Blonde, an ammonia-free tone-on-tone creme gel for clean, luminous natural blonde. Free UK delivery over £40."),
     "A clean, luminous very light blonde with a pure natural tone – ammonia-free colour that refreshes without fuss.",
     "Revlon Revlonissimo Color Excel Tone on Tone 70ml in 9 Very Light Blonde is a unisex professional creme gel colour, formulated without adding ammonia, for soft, natural blonde results. "
     "Shade 9 is a level 9 natural, with no added reflect, so it gives a neutral, sunlit very light blonde and is useful for evening out tone or refreshing blonde lengths. "
     "Because it is tone on tone it does not lighten darker hair; instead it deposits a balanced blonde on hair that is already light and blends up to 70% grey. "
     "The colour lasts up to 20 washes for an easy, low-maintenance finish.",
     [keys(("Ammonia-free creme gel", "deposits neutral blonde tone with minimal lift."),
           ("Care Complex with cotton extract", "helps leave blonde hair soft."),
           ("Neutral pigments", "for a clean blonde without strong warm or cool reflects.")),
      CE_HOW("Develop according to the Revlon Professional pack instructions for your hair and the depth of tone wanted.")],
     CE_SPECS("9 Very Light Blonde (level 9, natural)") + [("Best For", "Evening out and refreshing very light blonde hair")],
     [("Pure, natural blonde", "a neutral level 9 that flatters without obvious warmth or ash."),
      ("Evens out blondes", "helps unify patchy or faded light blonde lengths."),
      ("Soft on grey", "blends up to 70% grey into a light, natural result."),
      ("Gentle formula", "no added ammonia and a conditioning care complex.")],
     [("Will 9 Very Light Blonde lighten my brown hair?", "No. It is a tone-on-tone colour without meaningful lift, so it is for hair that is already around level 9 or lighter, or for blending grey."),
      ("Is it warm or ashy?", "Shade 9 is a natural blonde with no added reflect, so the result is neutral rather than golden or ash."),
      ("Can it soften the contrast of grey regrowth on light hair?", "Yes – on light hair it blends up to 70% grey, which helps grey regrowth look softer and more natural.")],
     "done",
     "Shade + EAN 8007376007482 = Superdrug UK (Revlon Color Excel Hair Colour 70ml 9 Very Light Blonde, ammonia-free cream, dry unwashed hair, 48-h patch test advised; its 'lightens' claim not used – tone-on-tone per brand) + eCosmetics (9 Very Light Blonde in Color Excel shade list) + revlonprofessional.com (very-light-blonde-9 shade). "
     + CE_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Gloss .01 Anti-Orange
item("8007376050525", "Revlon Revlonissimo Color Excel Gloss 70ml – .01 Anti-Orange", "13.49", 5,
     GL_TAGS + ["Anti-Orange", "Neutralising", "Silver"],
     ("Revlon Color Excel Gloss 70ml .01 Anti-Orange – Ammonia-Free Toner",
      "Shop Revlon Color Excel Gloss 70ml in .01 Anti-Orange, an ammonia-free acid toner that cancels orange for a cool silver finish. Free UK delivery over £40."),
     "A cool, silvery neutraliser that knocks back orange brassiness on lightened hair, with a glossy acid-technology finish.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .01 Anti-Orange is a unisex, ammonia-free toning gloss for neutralising unwanted orange after lightening. "
     "It belongs to the range's neutralising shades and leaves a silver finish, adding a cool silvery reflect on lighter levels; it is recommended for bases from level 9. "
     "Its acid technology deposits colour with zero lift, respects the hair's natural pH and helps seal the cuticle after pre-lightening, so the result is smooth and shiny as well as cooler. "
     "Mixed with Clear, it can also be used for a softer gloss service.",
     [keys(("Acid technology", "helps bring hair back to its natural pH after lightening and improves cuticle sealing."),
           ("Conditioning polymers", "with a high affinity for the hair fibre, for a silkier feel."),
           ("Deposit-only pigments", "neutralise orange without changing the natural base.")),
      GL_HOW("Leave for 5–10 minutes, checking visually until the orange is neutralised; for a gloss service mix 1 part .01 with 1 part Clear and 2 parts Energizer and leave for 10 minutes.")]
     ,
     GL_SPECS(".01 Anti-Orange (silver finish)", "Neutralising") + [("Best For", "Cancelling orange on lightened hair from level 9")],
     [("Brass-busting", "targets orange tones that appear after lightening."),
      ("Cool silver finish", "leaves a fresh, silvery reflect on lighter bases."),
      ("Fast service", "neutralises in as little as 5–10 minutes."),
      ("Shine and condition", "acid technology helps seal the cuticle for a glossy, silky finish.")],
     [("What level should my hair be for .01 Anti-Orange?", "It is designed for bases from level 9. On darker hair with stronger orange, the ultra-neutralising Silver Ash .11 is the more intense option."),
      ("Does it lighten the hair?", "No. Color Excel Gloss is deposit-only with zero lift; it only neutralises and adds tone and shine."),
      ("Can I use it as a clear gloss?", "Yes – mixing 1 part .01 with 1 part Clear and 2 parts Gloss Energizer gives a softer gloss service of around 10 minutes.")],
     "done",
     "EAN 8007376050525 = Superdrug UK (Revlonissimo Color Excel Gloss 70ml 01: ammonia-free tone-on-tone gloss, neutralises orange, cool silver reflect on lighter levels). Silver finish, level 9+ base = Colour World UK (Anti-Orange .01); shade code .01 = brand page image (anti-orange-01). "
     + GL_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Gloss .02 Anti-Yellow
item("8007376050532", "Revlon Revlonissimo Color Excel Gloss 70ml – .02 Anti-Yellow", "13.49", 5,
     GL_TAGS + ["Anti-Yellow", "Neutralising", "Pearl"],
     ("Revlon Color Excel Gloss 70ml .02 Anti-Yellow – Ammonia-Free Toner",
      "Shop Revlon Color Excel Gloss 70ml in .02 Anti-Yellow, an ammonia-free acid toner that cancels yellow for a pale pearl blonde. Free UK delivery over £40."),
     "A delicate pearl neutraliser that lifts away yellow from very light blondes, leaving a clean, luminous finish.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .02 Anti-Yellow is a unisex, ammonia-free acid toner for taking the yellow out of very light and pre-lightened blonde hair. "
     "One of the range's neutralising shades, it gives a pale pearl finish and is recommended for bases from level 10, making it a go-to for platinum and pale blonde clients. "
     "It deposits colour only, with no lift and no root effect, while the acid technology rebalances the hair's pH after lightening for a smooth, shiny result. "
     "Combined with Clear, it doubles as a softly tinted gloss.",
     [keys(("Acid technology", "respects the natural pH of the hair and helps close the cuticle after pre-lightening."),
           ("Conditioning polymers", "help leave hair silkier and easier to manage."),
           ("Pearl-toned pigments", "neutralise yellow without altering the base.")),
      GL_HOW("Process for 5–10 minutes, watching closely until the yellow tone has been neutralised; for a gloss service mix with equal parts Clear (plus 2 parts Energizer) and leave for 10 minutes.")],
     GL_SPECS(".02 Anti-Yellow (pale pearl finish)", "Neutralising") + [("Best For", "Toning yellow out of level 10 and platinum blondes")],
     [("Clean, bright blonde", "cancels yellow for a fresh pale pearl finish."),
      ("Made for the lightest bases", "recommended from level 10, ideal for platinum."),
      ("No lift, no damage from lifting", "deposit-only toning that keeps the base intact."),
      ("Silky shine", "acid technology seals the cuticle for a glossy finish.")],
     [("What is the difference between .02 Anti-Yellow and .01 Anti-Orange?", ".02 targets yellow on the palest blondes (from level 10) with a pearl finish, while .01 targets orange from level 9 with a silver finish."),
      ("How long should I leave it on?", "Neutralising shades need about 5–10 minutes; check visually and rinse as soon as the yellow has gone."),
      ("Is it suitable for natural blondes as well as bleached hair?", "Yes. Color Excel Gloss is designed to refresh both pre-lightened and natural blondes, and to gloss natural or treated hair.")],
     "done",
     "Anti-Yellow .02 pale pearl finish, level 10+ base = Colour World UK; Anti-Yellow in neutralising group + code from brand image (anti-yellow-02) = revlonprofessional.com; .02 named in gloss-service recipe = brand + Solo. Natural/pre-lightened blondes = Colour World. "
     "EAN 8007376050532 not found online (sits between .01 050525 and .1 050556 in the Gloss run). " + GL_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Gloss .052 Raspberry Pink
item("8007376050600", "Revlon Revlonissimo Color Excel Gloss 70ml – .052 Raspberry Pink", "13.49", 5,
     GL_TAGS + ["Raspberry Pink", "Pink", "Fashion Colour"],
     ("Revlon Color Excel Gloss 70ml .052 Raspberry Pink – Toning Gloss",
      "Shop Revlon Color Excel Gloss 70ml in .052 Raspberry Pink, an ammonia-free acid toning gloss for fruity, beyond-rose pink tones. Free UK delivery over £40."),
     "A juicy raspberry pink that goes beyond a classic rose – fashion tone with a high-shine acid gloss finish.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .052 Raspberry Pink is a unisex, ammonia-free toning gloss from the range's trendy shades, created for fruity pink tones on light hair. "
     "Rather than a soft rose, it delivers a bolder raspberry pink, and it can be mixed with Clear to dial it down to a pastel. "
     "The acid technology deposits colour with zero lift and rebalances the hair's pH after lightening, so blondes get colour, smoothness and a multi-reflective shine in one service. "
     "Results are most vivid on pre-lightened or very light bases.",
     [keys(("Acid technology", "deposits colour without shifting the natural base and helps seal the cuticle."),
           ("Conditioning polymers", "for silkier, more manageable hair."),
           ("Clear-compatible formula", "mix with Color Excel Gloss Clear for pastel pink results.")),
      GL_HOW("Leave for 5–20 minutes, checking visually until you reach the intensity of pink you want.")],
     GL_SPECS(".052 Raspberry Pink", "Trendy") + [("Best For", "Raspberry and pastel pink looks on light or pre-lightened hair")],
     [("Fruity fashion pink", "a raspberry shade that is bolder than a classic rose."),
      ("Pastel on demand", "mix with Clear for a softer, candy-pink finish."),
      ("Quick to apply", "a deposit-only toner with visual control from 5 minutes."),
      ("Glossy, healthy look", "acid technology leaves hair smooth with multi-reflective shine.")],
     [("How do I get a pastel pink with .052?", "Mix it with Color Excel Gloss Clear to soften the intensity; the more Clear you add, the lighter and more pastel the pink."),
      ("Will Raspberry Pink show on dark hair?", "It is a deposit-only toner with no lift, so it shows best on light or pre-lightened hair. On darker hair the effect will be a faint pink sheen."),
      ("How long does the pink last?", "Fashion tones are semi-lasting and fade gradually with washing; reapplying Color Excel Gloss refreshes the colour.")],
     "done",
     "EAN 8007376050600 = Welzo UK (Revlonissimo Color Excel Gloss 70ml 052: bold raspberry pink, ammonia-free). Raspberry Pink .052 'fruity shade beyond a classic rose', trendy group, mix with Clear = Colour World UK + revlonprofessional.com (Raspberry Pink .052 and Raspberry Pink + Clear). "
     "Trendy processing 5–20 min = brand + Solo. Fade claim kept general. " + GL_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Gloss .1 Anti-Red
item("8007376050556", "Revlon Revlonissimo Color Excel Gloss 70ml – .1 Anti-Red", "13.49", 5,
     GL_TAGS + ["Anti-Red", "Neutralising", "Beige"],
     ("Revlon Color Excel Gloss 70ml .1 Anti-Red – Ammonia-Free Toner",
      "Shop Revlon Color Excel Gloss 70ml in .1 Anti-Red, an ammonia-free acid toner that softens red warmth into a neutral beige. Free UK delivery over £40."),
     "A neutralising toner that softens unwanted red warmth into a calm, natural beige.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .1 Anti-Red is a unisex, ammonia-free acid-technology toner for counteracting red tones in lightened or light hair. "
     "It is part of the neutralising group and gives a neutral beige finish, recommended for bases from level 9 – a sensible pick when lifted hair looks too warm or reddish. "
     "Being deposit-only, it neutralises without lift and without altering the natural base, and the acid technology helps restore the hair's pH and seal the cuticle for even, glossy colour from root to tip. "
     "It can be applied from a bowl or bottle.",
     [keys(("Acid technology", "brings hair back towards its natural pH after lightening and helps seal the cuticle."),
           ("Conditioning polymers", "help leave hair soft and silky."),
           ("Neutralising pigments", "counter red warmth without changing the base.")),
      GL_HOW("Leave for 5–10 minutes, checking visually until the red warmth is neutralised to your liking.")],
     GL_SPECS(".1 Anti-Red (neutral beige finish)", "Neutralising") + [("Best For", "Softening red warmth on light hair from level 9")],
     [("Calms warmth", "softens red tones for a more natural result."),
      ("Neutral beige finish", "a soft, wearable tone rather than a stark ash."),
      ("Even from root to tip", "deposit-only colour with no root effect."),
      ("Gloss as it tones", "acid technology for smoothness and multi-reflective shine.")],
     [("When would I choose .1 Anti-Red instead of .01 Anti-Orange?", "Choose .1 when the unwanted warmth looks red rather than orange; it neutralises towards a beige finish, while .01 targets orange and leaves a silver finish."),
      ("What base level does it suit?", "It is recommended for bases from level 9."),
      ("Will it damage my hair?", "It is formulated without adding ammonia, has zero lift and uses a low-strength 4 volume Gloss Energizer, so it is a gentle toning service – still follow the pack safety instructions.")],
     "done",
     "Anti-Red .1 neutral beige finish, level 9+ base, bowl/bottle = Colour World UK; Anti-Red in neutralising group + code from brand image (anti-red-1) = revlonprofessional.com. Neutralising processing 5–10 min = brand + Solo. "
     "EAN 8007376050556 not found online (Gloss 80073760505xx run). " + GL_SRC + "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Gloss .11 Silver Ash
item("8007376050563", "Revlon Revlonissimo Color Excel Gloss 70ml – .11 Silver Ash", "13.49", 5,
     GL_TAGS + ["Silver Ash", "Ultra Neutralising", "Ash"],
     ("Revlon Color Excel Gloss 70ml .11 Silver Ash – Ash Toner",
      "Shop Revlon Color Excel Gloss 70ml in .11 Silver Ash, an ammonia-free ultra-neutralising toner for cool ash on level 8 bases. Free UK delivery over £40."),
     "An ultra-neutralising silver ash that actively cancels orange for a cool, luminous finish.",
     "Revlon Revlonissimo Color Excel Gloss 70ml in .11 Silver Ash is a unisex, ammonia-free acid toner from the range's ultra-neutralising shades, built for stronger correction. "
     "Its doubled ash reflect actively neutralises orange and leaves a cool finish, making it suited to level 8 bases where brassiness is more pronounced, or to a gentle cool touch on lighter blondes. "
     "It deposits only, with zero lift, while the acid technology helps restore the hair's natural pH and seal the cuticle for a smooth, shiny result. "
     "Mix with Clear to soften its intensity.",
     [keys(("Acid technology", "helps seal the cuticle and rebalance pH after lightening."),
           ("Conditioning polymers", "for a softer, silkier feel."),
           ("Intense ash pigments", "actively neutralise orange tones.")),
      GL_HOW("Leave for 5–20 minutes depending on the strength of correction needed, checking visually throughout.")],
     GL_SPECS(".11 Silver Ash (cool finish)", "Ultra neutralising") + [("Best For", "Cancelling strong orange on level 8 bases")],
     [("Serious brass control", "ultra-neutralising power for stubborn orange tones."),
      ("Cool, luminous finish", "a silvery ash that keeps blondes fresh."),
      ("Adjustable", "mix with Clear for a softer, pastel-cool result."),
      ("Deposit-only gloss", "no lift, plus a smoother, shinier finish.")],
     [("How is .11 Silver Ash different from .01 Anti-Orange?", "Both target orange, but .11 is ultra-neutralising – stronger and suited to level 8 bases – whereas .01 is a gentler neutraliser for level 9 and lighter."),
      ("Can I use it on very light blonde hair?", "Yes, for a gentle touch of cool colour, but keep a close eye on timing or add Clear, as its intensity can show strongly on very light bases."),
      ("How long does it take?", "Ultra-neutralising shades are processed for 5–20 minutes, checked visually until the desired coolness is reached.")],
     "done",
     "EAN 8007376050563 = Welzo UK (Revlonissimo Color Excel Gloss 11 Ash 70ml: cool natural ash tone, luminous finish, vegan, ammonia-free). Silver Ash .11 ultra-neutralising, actively neutralises orange, cool finish, level 8 bases / gentle touch on lighter = Colour World UK + revlonprofessional.com (Ultra Neutralizing: Silver Ash .11); "
     "ultra-neutralising 5–20 min = brand + Solo. " + GL_SRC + "Supplier gender Unisex kept.")

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c47")
