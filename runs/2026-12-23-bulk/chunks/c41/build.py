import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
GW = "Goldwell"
L1 = "1000ml / 33.8 fl oz"
GW_NOTE = " 1000ml = supplier + sources. Supplier gender kept."

# ---------------------------------------------------------------- 1 DCM Perfect No Yellow Mousse 250ml
item("Haircare", "8053830982000", "DCM Perfect No Yellow Mousse 250ml", "DCM", "Unisex", "23.49", 3,
     "Conditioner", "250", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Foam"], "suitable-for-hair-type": ["Colored"], "conditioner-effect": ["Shine"]},
     ["DCM", "Unisex", "Haircare", "Conditioning Mousse", "Anti-Yellow", "Purple Toning", "Blonde Hair", "Grey Hair"],
     ("DCM Perfect No Yellow Mousse 250ml – Anti-Yellow Conditioning Foam",
      "Shop DCM Perfect No Yellow Mousse 250ml, a violet-pigmented conditioning foam that tones brassy blonde and grey hair. Free UK delivery over £40."),
     "A light, violet-tinted conditioning mousse that cancels out yellow and brassy tones while leaving blonde and grey hair soft and glossy.",
     "DCM Perfect No Yellow Mousse 250ml from Diapason Cosmetics Milano is a unisex toning conditioner in foam form, made for bleached, highlighted, blonde and grey hair. "
     "Its violet pigment counteracts the warm, yellow cast that lightened and grey hair can pick up over time, helping colour look cooler and brighter. "
     "As a conditioning mousse, it also softens the lengths and adds shine and a silky feel without weighing hair down. "
     "It is applied after shampooing and rinsed out after a few minutes, so it slots easily into a normal wash routine.",
     [keys(("Violet pigment (Acid Violet 43)", "neutralises unwanted yellow and brassy tones."),
           ("Bilberry extract", "a fruit extract included for its nourishing properties."),
           ("Conditioning agents (amodimethicone, guar)", "help soften, detangle and add shine.")),
      how("Shampoo hair, ideally with DCM Perfect No Yellow Shampoo, and towel-dry.",
          "Shake the can well.",
          "Apply the mousse evenly to the lengths and ends.",
          "Leave on for 3–5 minutes, then rinse thoroughly.")],
     [("Brand", "DCM (Diapason Cosmetics Milano)"), ("Product Name", "Perfect No Yellow Mousse"), ("Product Type", "Anti-yellow conditioning mousse (rinse-out)"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Bleached, highlighted, blonde and grey hair"),
      ("Key Ingredients", "Violet pigment, bilberry extract, conditioning agents"), ("Best For", "Keeping lightened and grey hair cool-toned between salon visits")],
     [("Brass control in minutes", "a short 3–5 minute leave-on time is enough to tone down yellow warmth."),
      ("Light as air", "the foam texture spreads easily and conditions without heaviness."),
      ("Soft, shiny finish", "leaves lengths silky and glossy as well as cooler in tone."),
      ("Works with the range", "pairs with DCM Perfect No Yellow Shampoo and Mask for a complete toning routine.")],
     [("Will it turn my hair purple?", "It is designed to neutralise yellow tones, not to dye hair. Stick to the 3–5 minute leave-on time and rinse thoroughly, especially on very light or porous hair."),
      ("Can I use it on grey or white hair?", "Yes. It is made for grey hair as well as bleached and highlighted blonde hair, where it helps counter a yellowish cast."),
      ("Is it a leave-in mousse?", "No. It is a rinse-out conditioning foam: apply to towel-dried hair after shampooing, leave for a few minutes and rinse.")],
     "done",
     "EAN 8053830982000 = Cosmetica Click (DCM Perfect No Yellow Conditioning Mousse 250ml). 250ml + violet pigment for blonde/bleached/highlighted/grey hair + soft/silky/shine without weighing down + how to use (shake, towel-dried/damp lengths & ends, 3–5 min, rinse) = AMR Hair & Beauty AU + Cosmetica Click. "
     "Acid Violet 43, bilberry extract, amodimethicone/guar = AMR INCI only. Vegan/paraben-free claims (AMR only, and INCI shows parabens) left out. Supplier form 'Conditioner' kept; listed under conditioner category with Foam form. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 Givenchy L'Interdit Hair Mist 35ml
item("Haircare", "3274872452336", "Givenchy L'Interdit Hair Mist 35ml", "Givenchy", "Women", "35.99", 5,
     "Hair Mist", "35", "ml", "hair-perfume", GPC["hair-care"],
     {"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"],
      "olfactory-family": ["Floral", "Woody"], "fragrance": ["Floral", "Jasmine", "Woody"]},
     ["Givenchy", "Women", "Haircare", "Hair Mist", "Hair Perfume", "L'Interdit", "White Floral"],
     ("Givenchy L'Interdit Hair Mist 35ml – Women's Floral Woody Hair Perfume",
      "Shop Givenchy L'Interdit Hair Mist 35ml for women. A white floral hair perfume with orange blossom, jasmine and patchouli. Free UK delivery over £40."),
     "L'Interdit's daring white floral in a light hair mist – luminous orange blossom, jasmine and tuberose over a dark patchouli and vetiver accord.",
     "Givenchy L'Interdit Hair Mist 35ml is a women's hair fragrance that carries the signature of L'Interdit – a white floral crossed by a dark, woody accord – into a light mist made for the hair. "
     "It opens bright with bergamot, then blooms into a heart of orange blossom, jasmine and tuberose, the white flowers at the centre of the scent. "
     "Patchouli and vetiver give it its shadowy, slightly forbidden edge in the dry down. "
     "The lightweight, non-greasy texture leaves hair shiny and silky-soft, and every movement releases a soft trail of the fragrance.",
     [("Fragrance Notes", kd([("Top", "Bergamot"), ("Heart", "Orange Blossom, Jasmine, Tuberose"), ("Base", "Patchouli, Vetiver")])),
      how("Spray lightly onto dry hair from 20–30cm, keeping the bottle moving for an even veil.",
          "Focus on the mid-lengths and ends.",
          "Reapply during the day as needed, and layer with L'Interdit perfume for a longer-lasting trail.",
          "Avoid spraying towards the eyes and face.")],
     [("Brand", "Givenchy"), ("Product Name", "L'Interdit Hair Mist"), ("Product Type", "Perfumed hair mist"),
      ("Volume", "35ml / 1.2 fl oz"), ("Gender", "Women"), ("Fragrance Family", "Floral · Woody"),
      ("Best For", "Adding a soft L'Interdit trail to hair – day or evening, all year round")],
     [("Scent that moves with you", "hair holds fragrance beautifully, so the scent is released each time you move."),
      ("Light, glossy finish", "a non-greasy mist that leaves hair silky-soft and shiny."),
      ("Perfect for layering", "pairs with L'Interdit perfume to build a fuller, longer-lasting trail."),
      ("Handbag-friendly", "the 35ml bottle is easy to carry for a refresh on the go.")],
     [("Is this the same scent as L'Interdit perfume?", "It carries the L'Interdit signature – white flowers over a dark patchouli-vetiver accord – in a lighter format made for hair."),
      ("Will it dry out my hair?", "It is designed to be lightweight and non-greasy and to leave hair shiny and soft. Spray from a distance onto dry hair rather than saturating it."),
      ("Can I spray it on my skin?", "It is formulated as a hair mist. For skin, use the L'Interdit eau de parfum, which layers well with it.")],
     "done",
     "EAN 3274872452336 = Superdrug (L'Interdit Hair Mist 35ml, mp-00477012). 35ml = Givenchy UK + Superdrug + Harrods + Lookfantastic. 'White flower crossed by a dark woody accord', floral/woody family, shine + silky-soft = Givenchy UK; lightweight non-greasy, silky radiant, layer with perfume, how to use = Superdrug. "
     "Notes: Givenchy UK = bergamot, ginger / orange blossom, jasmine sambac, tuberose / patchouli, vetiver; Superdrug = orange blossom, bergamot, pear / jasmine, tuberose / patchouli, musk, vetiver. Agreed notes only; orange blossom placed in heart per brand (Superdrug puts it top). "
     "Origin words (Calabria, Madagascar, India) left out. Givenchy UK images show 3274872407480 (possibly older/other code). Filed as Haircare per supplier category with hair-perfume taxonomy. Women = supplier + sources.")

# ---------------------------------------------------------------- 3 Blondes & Highlights Shampoo 1000ml
item("Haircare", "4021609028574", "Goldwell Dualsenses Blondes & Highlights Anti-Yellow Shampoo 1000ml", GW, "Women", "32.99", 1,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [GW, "Women", "Haircare", "Shampoo", "Dualsenses", "Anti-Yellow", "Purple Shampoo", "Blonde Hair", "Salon Size"],
     ("Goldwell Dualsenses Blondes & Highlights Anti-Yellow Shampoo 1000ml",
      "Shop Goldwell Dualsenses Blondes & Highlights Anti-Yellow Shampoo 1000ml. A pigmented shampoo that tones brassy blonde hair. Free UK delivery over £40."),
     "A salon-size pigmented shampoo that neutralises yellow tones and brings a bright, luminous shine back to blonde and highlighted hair.",
     "Goldwell Dualsenses Blondes & Highlights Anti-Yellow Shampoo 1000ml is a women's toning shampoo for blonde, highlighted, grey and white hair. "
     "Its pigmented formula counteracts brassy, yellow warmth as it cleanses, so lightened hair looks cooler and fresher wash after wash. "
     "Goldwell's FadeStop Formula helps reduce colour fading, while Luminescine technology converts invisible UV light into visible light to boost the hair's natural luminosity. "
     "The 1 litre bottle is a professional size that lasts, ideal if you wash often or share it at home.",
     [keys(("Violet and blue pigments", "help neutralise unwanted yellow and brassy tones."),
           ("Luminescine technology", "turns invisible UV light into visible light for extra brilliance."),
           ("FadeStop Formula", "a gentle formula that helps minimise colour fading."),
           ("Panthenol", "a conditioning ingredient that helps keep hair soft.")),
      how("Massage into wet hair and work into a lather.",
          "Rinse thoroughly.",
          "Follow with a Dualsenses Blondes & Highlights conditioner for best results.")],
     [("Brand", GW), ("Product Name", "Dualsenses Blondes & Highlights Anti-Yellow Shampoo"), ("Product Type", "Anti-yellow toning shampoo"),
      ("Volume", L1), ("Gender", "Women"), ("Hair Type", "Blonde, highlighted, grey and white hair"),
      ("Key Technology", "Luminescine, FadeStop Formula, toning pigments"), ("Best For", "Keeping lightened hair bright and brass-free")],
     [("Cool, clean blonde", "pigments tone down yellowness as part of your normal wash."),
      ("Brighter shine", "Luminescine technology helps lightened hair look more radiant."),
      ("Gentle on colour", "the FadeStop Formula helps protect salon colour from fading."),
      ("Salon-size value", "a 1 litre bottle that lasts far longer than a standard size.")],
     [("Is it a purple shampoo?", "Yes, it is a pigmented anti-yellow shampoo that counteracts brassy warmth in blonde, highlighted, grey and white hair."),
      ("Can I use it every wash?", "It is designed for regular use on lightened hair. If very light or porous hair starts to look too cool, alternate it with a non-pigmented shampoo."),
      ("Does it suit grey hair?", "Yes. It is suitable for grey and white hair as well as natural and coloured blondes, helping reduce a yellow cast.")],
     "done",
     "EAN 4021609028574 = Superdrug (Dualsenses Blonde & Highlights Anti-Yellow Shampoo 1000ml). Neutralises yellow/brassy tones, FadeStop Formula, Luminescine (UV to visible light/shine), how to use = Superdrug + Lyko. Blonde/highlighted = both; grey/white hair = Lyko. "
     "Violet/blue pigments (Ext. Violet 2, HC Blue 12) + panthenol = Superdrug INCI. Vegan/PETA claim (Lyko only) left out. Title uses current LF/Lyko name 'Blondes & Highlights'." + GW_NOTE)

# ---------------------------------------------------------------- 4 Bond Pro Fortifying Conditioner 1000ml
item("Haircare", "4021609062288", "Goldwell Dualsenses Bond Pro Fortifying Conditioner 1000ml", GW, "Unisex", "32.99", 4,
     "Conditioner", "1000", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged"], "conditioner-effect": ["Strengthening", "Detangling"]},
     [GW, "Unisex", "Haircare", "Conditioner", "Dualsenses", "Bond Pro", "Strengthening", "Anti-Breakage", "Salon Size"],
     ("Goldwell Dualsenses Bond Pro Fortifying Conditioner 1000ml – Weak Hair",
      "Shop Goldwell Dualsenses Bond Pro Fortifying Conditioner 1000ml, a bond-building conditioner that strengthens weak hair and reduces breakage."),
     "A bond-building salon conditioner that instantly strengthens weak, fragile hair and helps protect it from breakage when you comb and brush.",
     "Goldwell Dualsenses Bond Pro Fortifying Conditioner 1000ml is a unisex strengthening conditioner for weak, fragile hair that is prone to breakage. "
     "At its core is Goldwell's Inter-Amino-Bond-Builder, which forms new ionic and hydrogen bonds within the hair to fortify it from inside. "
     "Strengthening soy protein and the microPROtec complex support the hair while it detangles and smooths, making combing easier and helping guard against mechanical damage. "
     "It is colour-safe, so it suits coloured and lightened hair that needs extra strength.",
     [keys(("Inter-Amino-Bond-Builder", "creates new ionic and hydrogen bonds to strengthen the hair."),
           ("Soy protein", "a reinforcing protein that helps fortify weak hair."),
           ("microPROtec complex", "helps distribute care quickly and evenly.")),
      how("After shampooing, ideally with Dualsenses Bond Pro Fortifying Shampoo, work through wet hair.",
          "Comb through to distribute evenly.",
          "Rinse thoroughly.")],
     [("Brand", GW), ("Product Name", "Dualsenses Bond Pro Fortifying Conditioner"), ("Product Type", "Strengthening conditioner"),
      ("Volume", L1), ("Gender", "Unisex"), ("Hair Type", "Weak, fragile and breakage-prone hair, including coloured hair"),
      ("Key Technology", "Inter-Amino-Bond-Builder, soy protein, microPROtec complex"), ("Best For", "Reducing breakage and making hair easier to comb")],
     [("Strength from within", "the bond builder helps reinforce the hair's inner structure."),
      ("Less breakage", "makes hair easier to detangle and protects it while combing and brushing."),
      ("Colour-safe", "suitable for coloured and lightened hair that needs extra care."),
      ("Big, lasting bottle", "the 1 litre professional size is ideal for regular use.")],
     [("Is it suitable for bleached hair?", "Yes. It is designed for weak, fragile hair prone to breakage and is colour-safe, which makes it a good fit for bleached or highlighted hair."),
      ("How does Bond Pro work?", "Its Inter-Amino-Bond-Builder forms new ionic and hydrogen bonds in the hair, while soy protein adds reinforcement, so hair feels stronger and breaks less."),
      ("What should I use it with?", "It pairs with Dualsenses Bond Pro Fortifying Shampoo; Goldwell also offers a Bond Pro Day & Night Bond Booster for extra strengthening.")],
     "done",
     "Supplier EAN 4021609062288 not shown on any page read (Goldwell 4021609 prefix; Galaxus lists mfr no. 206228). Name + 1000ml = Lookfantastic + Lyko + Oz Hair & Beauty + Galaxus. "
     "Weak/fragile/breakage-prone hair, reduces breakage, protects during combing = Lyko + Oz + Galaxus. Inter-Amino-Bond-Builder ionic/hydrogen bonds = Lyko + Oz + Galaxus; soy protein = Lyko + Galaxus; microPROtec = Oz + Galaxus. "
     "Colour-safe = Lyko (+ Oz 'protects against colour fade-out'). How to use = Lyko. Booster pairing = Oz. '20x stronger' claim left out." + GW_NOTE)

# ---------------------------------------------------------------- 5 Color Brilliance Conditioner 1000ml
item("Haircare", "4021609061045", "Goldwell Dualsenses Color Brilliance Conditioner 1000ml", GW, "Unisex", "31.99", 5,
     "Conditioner", "1000", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Colored", "Fine"], "conditioner-effect": ["Color protection", "Shine", "Detangling"]},
     [GW, "Unisex", "Haircare", "Conditioner", "Dualsenses", "Color Brilliance", "Colour Protection", "Fine Hair", "Salon Size"],
     ("Goldwell Dualsenses Color Brilliance Conditioner 1000ml – Fine Hair",
      "Shop Goldwell Dualsenses Color Brilliance Conditioner 1000ml for fine to normal hair. Detangles, adds shine and helps keep colour vibrant for longer."),
     "A lightweight colour-care conditioner that detangles fine to normal hair and keeps salon colour looking glossy and vibrant.",
     "Goldwell Dualsenses Color Brilliance Conditioner 1000ml is a unisex conditioner for fine to normal hair, made for both coloured and natural hair. "
     "It detangles and smooths while its built-in colour protection helps prevent fading between salon visits. "
     "Luminescine technology converts invisible UV light into visible light, boosting vibrancy so colour looks brighter and hair shines. "
     "The result is smooth, glossy, radiant hair that still feels light – important for finer textures.",
     [keys(("Luminescine technology", "converts invisible UV light into visible light to boost colour brilliance."),
           ("Built-in colour protection", "helps reduce fading so colour stays vibrant for longer.")),
      how("After shampooing with Dualsenses Color Brilliance Shampoo, apply to wet hair.",
          "Work from the roots through to the ends.",
          "Rinse thoroughly.")],
     [("Brand", GW), ("Product Name", "Dualsenses Color Brilliance Conditioner"), ("Product Type", "Colour-care conditioner"),
      ("Volume", L1), ("Gender", "Unisex"), ("Hair Type", "Fine to normal hair, coloured or natural"),
      ("Key Technology", "Luminescine, built-in colour protection"), ("Best For", "Keeping colour bright and fine hair easy to comb")],
     [("Colour that stays brighter", "built-in protection helps slow down fading after every wash."),
      ("Light on fine hair", "conditions and detangles without heaviness."),
      ("Glossy finish", "Luminescine technology helps hair look more radiant."),
      ("Salon-size bottle", "1 litre for long-lasting everyday use.")],
     [("Is it only for coloured hair?", "No. It is designed for coloured and non-coloured hair, adding shine and softness to both."),
      ("My hair is thick – is this the right one?", "This version is for fine to normal hair. Goldwell makes a Color Extra Rich Brilliance Conditioner for thick, coarse hair."),
      ("Which shampoo should I pair it with?", "Use it after Goldwell Dualsenses Color Brilliance Shampoo for a complete colour-care routine.")],
     "done",
     "EAN 4021609061045 = Galaxus CH (Goldwell Dualsenses Color conditioner 1000ml). 1000ml = Galaxus + Lyko + Lookfantastic. Fine to normal hair = Lyko + LF title ('Anti-Colour Fading For Fine To Medium Hair'). "
     "Coloured and non-coloured hair = Galaxus + Lyko. Luminescine, colour protection, detangling, shine, how to use = Lyko; colour vibrant = Galaxus." + GW_NOTE)

# ---------------------------------------------------------------- 6 Color Brilliance Shampoo 1000ml
item("Haircare", "4021609028635", "Goldwell Dualsenses Color Brilliance Shampoo 1000ml", GW, "Unisex", "30.99", 5,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [GW, "Unisex", "Haircare", "Shampoo", "Dualsenses", "Color Brilliance", "Colour Protection", "Fine Hair", "Salon Size"],
     ("Goldwell Dualsenses Color Brilliance Shampoo 1000ml – Fine Hair",
      "Shop Goldwell Dualsenses Color Brilliance Shampoo 1000ml. A gentle colour-care shampoo for fine hair that helps reduce fading. Free UK delivery over £40."),
     "A gentle salon shampoo that cleanses fine to normal hair while helping colour stay bright and shiny wash after wash.",
     "Goldwell Dualsenses Color Brilliance Shampoo 1000ml is a unisex colour-care shampoo for fine to normal hair, suitable for coloured and natural hair. "
     "It cleanses gently, and Goldwell's FadeStop Formula helps minimise colour loss with every wash so salon colour looks fresher for longer. "
     "The microPROtec complex supports shine, and Luminescine technology helps boost colour brilliance. "
     "The 1 litre size is a professional format that makes it easy to stick with a consistent colour-care routine.",
     [keys(("FadeStop Formula", "helps reduce colour fading each time you wash."),
           ("microPROtec complex", "supports shine and even care."),
           ("Luminescine technology", "helps boost colour brilliance.")),
      how("Apply to wet hair and lather into the roots and through the ends.",
          "Rinse thoroughly.",
          "Follow with Dualsenses Color Brilliance Conditioner.")],
     [("Brand", GW), ("Product Name", "Dualsenses Color Brilliance Shampoo"), ("Product Type", "Colour-care shampoo"),
      ("Volume", L1), ("Gender", "Unisex"), ("Hair Type", "Fine to normal hair, coloured or natural"),
      ("Key Technology", "FadeStop Formula, microPROtec complex, Luminescine"), ("Best For", "Everyday cleansing that protects salon colour")],
     [("Protects your colour", "the FadeStop Formula helps keep colour from washing out."),
      ("Gentle cleanse", "cleans fine to normal hair without stripping it."),
      ("Extra shine", "helps coloured and natural hair look brighter."),
      ("Salon-size value", "1 litre lasts for months of regular washes.")],
     [("Can I use it on hair that isn't coloured?", "Yes. It is suitable for coloured and natural hair and adds shine to both."),
      ("Is it right for thick hair?", "It is formulated for fine to normal hair. For thick or coarse hair, the Color Extra Rich Brilliance Shampoo is the richer option."),
      ("How soon after colouring can I use it?", "It is a gentle colour-care shampoo designed to protect colour, so it can be part of your routine from your first wash after colouring; follow your colourist's advice.")],
     "done",
     "EAN 4021609028635 = Superdrug (Dualsenses Color Brilliance Shampoo 1000ml, mp-00519139). Fine to normal hair + FadeStop = Superdrug + Galaxus AT + Apotea. microPROtec = Galaxus + Apotea; Luminescine = Galaxus. "
     "Coloured + natural hair = Galaxus + Apotea. How to use = general Goldwell instructions (Lyko, other Dualsenses shampoos). Galaxus/Apotea list EAN 4021609029038 for this 1000ml (likely previous packaging)." + GW_NOTE)

# ---------------------------------------------------------------- 7 Color Extra Rich Shampoo 1000ml
item("Haircare", "4021609028437", "Goldwell Dualsenses Color Extra Rich Brilliance Shampoo 1000ml", GW, "Women", "28.49", 5,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [GW, "Women", "Haircare", "Shampoo", "Dualsenses", "Color Extra Rich", "Colour Protection", "Thick Hair", "Salon Size"],
     ("Goldwell Dualsenses Color Extra Rich Brilliance Shampoo 1000ml",
      "Shop Goldwell Dualsenses Color Extra Rich Brilliance Shampoo 1000ml, a colour-care shampoo for thick, coarse hair that helps reduce fading and adds shine."),
     "A richer colour-care shampoo for thick, coarse hair that cleanses, protects colour and revives brilliance and shine.",
     "Goldwell Dualsenses Color Extra Rich Brilliance Shampoo 1000ml is a women's colour-care shampoo designed for thick to coarse hair, suitable for both coloured and natural hair. "
     "It gently removes impurities while the FadeStop Formula helps reduce colour fading with every wash. "
     "Luminescine technology converts invisible UV light into visible light, reviving colour vibrancy and adding shine. "
     "Compared with the standard Color Brilliance Shampoo, the Extra Rich version is made for stronger, more unruly hair that needs more care.",
     [keys(("FadeStop Formula", "helps minimise colour loss each time you wash."),
           ("Luminescine technology", "turns invisible UV light into visible light to boost vibrancy."),
           ("microPROtec complex", "helps deliver care evenly through thick hair.")),
      how("Apply to wet hair and lather into the roots and through the ends.",
          "Rinse thoroughly.",
          "Follow with Dualsenses Color Extra Rich Brilliance Conditioner.")],
     [("Brand", GW), ("Product Name", "Dualsenses Color Extra Rich Brilliance Shampoo"), ("Product Type", "Colour-care shampoo for thick hair"),
      ("Volume", L1), ("Gender", "Women"), ("Hair Type", "Thick to coarse hair, coloured or natural"),
      ("Key Technology", "FadeStop Formula, Luminescine, microPROtec complex"), ("Best For", "Keeping colour vibrant on thick, coarse hair")],
     [("Made for thick hair", "a richer formula for coarse, strong or unruly hair."),
      ("Colour stays vivid", "helps slow fading so colour looks salon-fresh for longer."),
      ("Revived shine", "brings back brilliance to dull-looking coloured hair."),
      ("Long-lasting litre", "the professional 1000ml bottle is ideal for long, thick hair.")],
     [("What is the difference between Color and Color Extra Rich?", "Color Brilliance is for fine to normal hair, while Color Extra Rich Brilliance is a richer version for thick, coarse hair."),
      ("Is it sulphate-free?", "No. It contains sodium laureth sulfate as its cleanser, combined with Goldwell's gentle, colour-protecting FadeStop Formula."),
      ("Can I use it on natural, uncoloured hair?", "Yes. It is suitable for coloured and natural hair, adding shine and care to thick textures.")],
     "done",
     "Supplier EAN 4021609028437 not matched on a page read (Superdrug listing mp-00519135 'Color Extra Rich Shampoo 1000ml' could not be fetched – rate limit; Galaxus lists 4021609029083, likely previous packaging). Name + 1000ml = Lookfantastic + Lyko + Galaxus + Oz Hair & Beauty. "
     "Thick to coarse hair = Lyko + LF title + Oz; coloured + natural = Lyko + Galaxus + Oz. FadeStop + Luminescine = Lyko + Galaxus; microPROtec = Galaxus. How to use = Lyko + Galaxus. SLES in INCI = Oz (Oz FAQ wrongly says sulfate-free)." + GW_NOTE)

# ---------------------------------------------------------------- 8 Curls & Waves Conditioner 1000ml
item("Haircare", "4021609062226", "Goldwell Dualsenses Curls & Waves Hydrating Conditioner 1000ml", GW, "Unisex", "32.49", 1,
     "Conditioner", "1000", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "conditioner-effect": ["Detangling"]},
     [GW, "Unisex", "Haircare", "Conditioner", "Dualsenses", "Curls & Waves", "Hydrating", "Curly Hair", "Salon Size"],
     ("Goldwell Dualsenses Curls & Waves Hydrating Conditioner 1000ml – Curls",
      "Shop Goldwell Dualsenses Curls & Waves Hydrating Conditioner 1000ml. Hydrates, detangles and defines curly and wavy hair without weighing it down."),
     "A hydrating curl conditioner that detangles and defines waves and curls, keeping them bouncy rather than weighed down.",
     "Goldwell Dualsenses Curls & Waves Hydrating Conditioner 1000ml is a unisex conditioner for naturally curly, wavy and permed hair. "
     "It adds moisture and definition straight away, detangles and helps improve the hair's natural elasticity, so curls spring back with weightless bounce. "
     "The formula pairs hydrolysed milk protein with Goldwell's microPROtec complex, alongside panthenol and glycerin for softness and hydration. "
     "Its light texture is designed to hydrate deeply without flattening curl pattern.",
     [keys(("Hydrolysed milk protein", "helps hydrate and support curl elasticity."),
           ("microPROtec complex", "helps deliver care evenly along each strand."),
           ("Panthenol and glycerin", "humectant and conditioning ingredients for soft, moisturised curls.")),
      how("After shampooing, smooth evenly through the mid-lengths and ends.",
          "Leave on for a moment.",
          "Rinse thoroughly.")],
     [("Brand", GW), ("Product Name", "Dualsenses Curls & Waves Hydrating Conditioner"), ("Product Type", "Hydrating curl conditioner"),
      ("Volume", L1), ("Gender", "Unisex"), ("Hair Type", "Naturally curly, wavy and permed hair"),
      ("Key Ingredients", "Milk protein, microPROtec complex, panthenol, glycerin"), ("Best For", "Defined, bouncy curls and easy detangling")],
     [("Definition without weight", "hydrates curls deeply while keeping their natural bounce."),
      ("Easier detangling", "helps fingers and wide-tooth combs glide through."),
      ("Better elasticity", "supports springy curls that hold their shape."),
      ("Big salon bottle", "curly hair loves conditioner – 1 litre keeps you stocked.")],
     [("Does it work on permed hair?", "Yes. It is designed for permed hair as well as naturally curly and wavy hair."),
      ("Will it weigh my waves down?", "It is made to hydrate without weighing hair down, so loose waves keep their movement."),
      ("Is the 1 litre version different from the smaller size?", "It is the same Curls & Waves conditioner in a salon size; some users find the litre bottle feels a little more fluid, so dispense carefully.")],
     "done",
     "EAN 4021609062226 = Superdrug (Dualsenses Curls and Waves Conditioner 1000ml, mp-00022457) + eBay DE catalogue (Curls & Waves Hydrating Conditioner 1L). Curly/wavy/permed hair, moisture + definition + detangling + elasticity, milk protein + microPROtec = Superdrug + Lyko (+ eBay). "
     "Panthenol, glycerin = Superdrug INCI. How to use = Superdrug. Litre feels thinner = Lyko reviews." + GW_NOTE)

# ---------------------------------------------------------------- 9 Just Smooth Taming Shampoo 1000ml
item("Haircare", "4021609028901", "Goldwell Dualsenses Just Smooth Taming Shampoo 1000ml", GW, "Women", "28.49", 5,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [GW, "Women", "Haircare", "Shampoo", "Dualsenses", "Just Smooth", "Anti-Frizz", "Smoothing", "Salon Size"],
     ("Goldwell Dualsenses Just Smooth Taming Shampoo 1000ml – Frizzy Hair",
      "Shop Goldwell Dualsenses Just Smooth Taming Shampoo 1000ml with kukui nut oil. Gently cleanses and tames unruly, frizzy hair. Free UK delivery over £40."),
     "A taming salon shampoo with kukui nut oil that gently cleanses unruly, frizz-prone hair and leaves it smooth, soft and controlled.",
     "Goldwell Dualsenses Just Smooth Taming Shampoo 1000ml is a women's smoothing shampoo for unruly, frizzy hair. "
     "It gently removes dirt and build-up while helping to control frizz, so hair feels softer, more manageable and looks healthy and shiny. "
     "Kukui nut oil moisturises and smooths the hair surface, and the FadeStop Formula helps minimise colour fading for those with coloured hair. "
     "Used with the matching Just Smooth Conditioner, it is the first step towards sleek, controlled hair.",
     [keys(("Kukui nut oil", "a moisturising oil that smooths the hair surface and structure."),
           ("FadeStop Formula", "helps reduce colour fading with each wash."),
           ("microPROtec complex", "helps distribute care evenly.")),
      how("Apply to wet hair and lather into the roots and through the ends.",
          "Rinse thoroughly.",
          "Follow with Dualsenses Just Smooth Taming Conditioner.")],
     [("Brand", GW), ("Product Name", "Dualsenses Just Smooth Taming Shampoo"), ("Product Type", "Smoothing anti-frizz shampoo"),
      ("Volume", L1), ("Gender", "Women"), ("Hair Type", "Unruly, frizzy hair"),
      ("Key Ingredients", "Kukui nut oil, FadeStop Formula, microPROtec complex"), ("Best For", "Taming frizz and making hair easier to style")],
     [("Frizz under control", "helps unruly hair feel calmer and more manageable from the first wash."),
      ("Soft, shiny finish", "kukui nut oil helps smooth the surface for a healthy-looking gloss."),
      ("Colour-friendly", "the FadeStop Formula helps protect coloured hair."),
      ("Professional litre", "a 1000ml bottle that goes the distance.")],
     [("Will it make my hair flat?", "It is designed to tame and smooth unruly hair rather than weigh it down; pair it with the Just Smooth Conditioner for best results."),
      ("Is it good for humid weather frizz?", "It is made for frizzy, unruly hair, helping improve manageability and control so styles hold up better."),
      ("Can I use it on coloured hair?", "Yes. Its FadeStop Formula is designed to minimise colour fading.")],
     "done",
     "EAN 4021609028901 = Superdrug (Dualsenses Just Smooth Taming Shampoo 1000ml, mp-00519123). Unruly/frizzy hair, kukui nut oil, minimises colour fade = Superdrug + Lyko + Galaxus. FadeStop = Lyko + Galaxus; microPROtec = Galaxus. "
     "How to use = Lyko + Galaxus. Other EANs seen for same name: 4021609042945 (Superdrug mp-00558253), 4021609029182 (Galaxus, likely older)." + GW_NOTE)

# ---------------------------------------------------------------- 10 Rich Repair Restoring Conditioner 1000ml
item("Haircare", "4021609061434", "Goldwell Dualsenses Rich Repair Restoring Conditioner 1000ml", GW, "Women", "33.49", 5,
     "Conditioner", "1000", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged"], "conditioner-effect": ["Strengthening", "Detangling"]},
     [GW, "Women", "Haircare", "Conditioner", "Dualsenses", "Rich Repair", "Damaged Hair", "Restoring", "Salon Size"],
     ("Goldwell Dualsenses Rich Repair Restoring Conditioner 1000ml – Damaged",
      "Shop Goldwell Dualsenses Rich Repair Restoring Conditioner 1000ml for dry to severely damaged hair. Restores, softens and helps reduce breakage."),
     "A restoring salon conditioner that replenishes dry, damaged hair from within, restoring softness, elasticity and shine.",
     "Goldwell Dualsenses Rich Repair Restoring Conditioner 1000ml is a women's conditioner for dry to severely damaged hair. "
     "It restores, replenishes and softens, helping strengthen damaged hair from the inside out and restoring elasticity to reduce breakage. "
     "Goldwell's IntraLipid Complex works inside the hair for a smoother-looking surface and natural shine, while built-in colour protection helps prevent fading. "
     "It also detangles, making damaged lengths easier to comb.",
     [keys(("IntraLipid Complex", "helps repair the hair internally for a smoother, shinier surface."),
           ("Built-in colour protection", "helps prevent colour from fading.")),
      how("After Dualsenses Rich Repair Restoring Shampoo, work into the roots and through the ends.",
          "Rinse thoroughly.")],
     [("Brand", GW), ("Product Name", "Dualsenses Rich Repair Restoring Conditioner"), ("Product Type", "Restoring conditioner"),
      ("Volume", L1), ("Gender", "Women"), ("Hair Type", "Dry to severely damaged hair"),
      ("Key Technology", "IntraLipid Complex, built-in colour protection"), ("Best For", "Repairing and softening dry, damaged hair")],
     [("Repair from within", "the IntraLipid Complex helps restore damaged hair's inner structure."),
      ("Less breakage", "restored elasticity helps hair resist snapping."),
      ("Soft and manageable", "detangles and leaves hair smooth with natural shine."),
      ("Salon-size care", "1 litre of intensive care for regular use.")],
     [("Is it suitable for bleached hair?", "Yes. It is designed for dry to severely damaged hair, which includes hair damaged by bleaching and colouring."),
      ("Will it protect my colour?", "Yes. It has built-in colour protection to help prevent fading."),
      ("Can I use it every wash?", "Yes. Use it after the Rich Repair Restoring Shampoo each time you wash, working it from roots to ends before rinsing.")],
     "done",
     "EAN 4021609061434 = Galaxus DE (Goldwell Rich Repair conditioner 1000ml). 1000ml = Galaxus + Lyko + Lookfantastic. Dry to severely damaged hair = Lyko + LF title; IntraLipid Complex = Lyko + Galaxus. "
     "Restores/softens, elasticity, breakage, detangling, colour protection, how to use = Lyko; shine/smoothness = Galaxus + Lyko. Galaxus says 'normal and strained hair' – brand/LF wording used." + GW_NOTE)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c41")
