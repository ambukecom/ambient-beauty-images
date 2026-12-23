import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c57"

# runtime additions (looked up 23/12/2026)
TAXON["hair-care-kit"] = "hb-3-10-1"
TAXON["hair-oil"] = "hb-3-10-14-2"
MO["product-form"]["Lotion"] = "652383027540"
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
SDJ = "Sol de Janeiro"

# ---------------------------------------------------------------- 1 Rituals Hydrating Hair Care Set
item("Haircare", "8719134208641", "Rituals Hydrating Hair Care Gift Set – Shampoo 70ml, Conditioner 70ml & Dry Shampoo 50ml",
     "Rituals", "Unisex", "23.99", 5, "Shampoo", "70", "ml", "hair-care-kit", GPC["hair-care"], {},
     ["Rituals", "Unisex", "Haircare", "Gift Set", "Hydrating", "Argan Oil", "Hyaluronic Acid", "Dry Shampoo", "Travel Size"],
     ("Rituals Hydrating Hair Care Gift Set – Shampoo & Conditioner Trio",
      "Shop the Rituals Hydrating Hair Care Gift Set: 70ml shampoo, 70ml conditioner and 50ml dry shampoo with argan oil and hyaluronic acid for dry, dull hair."),
     "A travel-ready hydrating hair trio – argan oil and hyaluronic acid to wash and soften, plus a boswellia dry shampoo for days in between.",
     "The Rituals Hydrating Hair Care Gift Set is a unisex haircare set holding a 70ml Hydrating Shampoo, a 70ml Hydrating Conditioner and a 50ml Refreshing Dry Shampoo. "
     "The shampoo cleanses and hydrates hair that feels dry or dull, while the conditioner softens the lengths and ends and makes hair easier to manage. "
     "Both are made with argan oil and hyaluronic acid to help hair look shinier and feel softer. "
     "Between washes, the dry shampoo with boswellia and shikakai absorbs excess oil and adds volume at the roots, so the whole routine fits in a weekend bag.",
     [("What's Inside", ul(["Hydrating Shampoo 70ml", "Hydrating Conditioner 70ml", "Refreshing Dry Shampoo 50ml"])),
      keys(("Argan oil", "in the shampoo and conditioner, to nourish and soften hair."),
           ("Hyaluronic acid", "in the shampoo and conditioner, to help hair hold on to moisture."),
           ("Boswellia and shikakai", "in the dry shampoo, to refresh hair between washes.")),
      how("Shampoo: massage into wet hair and scalp, lather and rinse.",
          "Conditioner: apply to lengths and ends after shampooing, leave for a few minutes, then rinse.",
          "Dry shampoo: shake well, spray onto dry roots from about 15cm, let it dry, then massage into the scalp.")],
     [("Brand", "Rituals"), ("Product Name", "Hydrating Hair Care Gift Set"), ("Product Type", "Haircare gift set"),
      ("Contents", "Shampoo 70ml, Conditioner 70ml, Dry Shampoo 50ml"), ("Gender", "Unisex"),
      ("Hair Type", "Dry or dull hair"), ("Best For", "Travel, gym bags and gifting")],
     [("A full routine in miniature", "wash, condition and refresh – three steps in compact sizes."),
      ("Softer, shinier hair", "argan oil and hyaluronic acid help lengths feel smoother and more hydrated."),
      ("Fresh between washes", "the dry shampoo soaks up oil and lifts flat roots when there is no time to wash."),
      ("Ready to give", "a neat Rituals set that makes an easy present for anyone who travels.")],
     [("Are the bottles travel friendly?", "Yes. The shampoo and conditioner are 70ml and the dry shampoo is 50ml, all small enough for a weekend bag."),
      ("What hair type is this set for?", "It is designed for hair that feels dry or dull and needs extra hydration and softness."),
      ("How often should I use the dry shampoo?", "Use it between washes whenever roots look oily or flat – spray onto dry roots, let it settle and massage in.")],
     "done",
     "Contents/sizes (70ml shampoo, 70ml conditioner, 50ml dry shampoo), argan oil + hyaluronic acid, boswellia + shikakai = Rituals UK (rituals.com/en-gb, item 1120864) + Millies.ie. "
     "How to use = Millies.ie. Dry/dull hair = Rituals UK + Millies. EAN 8719134208641 not found online (no EAN shown on either page). Title uses set name from Rituals site.")

# ---------------------------------------------------------------- 2 Fino Premium Touch Shampoo 550ml
item("Haircare", "4550516475961", "Shiseido Fino Premium Touch Shampoo 550ml", "Shiseido", "Unisex", "20.49", 5,
     "Shampoo", "550", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged"]},
     ["Shiseido", "Unisex", "Haircare", "Shampoo", "Fino", "Japanese Haircare", "Damaged Hair", "Royal Jelly"],
     ("Shiseido Fino Premium Touch Shampoo 550ml – Dry, Damaged Hair",
      "Shop Shiseido Fino Premium Touch Shampoo 550ml, a Japanese moisturising shampoo with royal jelly extract, PCA and squalane for dry, damaged hair."),
     "A rich, dense-lathering Japanese shampoo that treats hair like skin, with royal jelly extract, PCA and squalane.",
     "Shiseido Fino Premium Touch Shampoo 550ml is a unisex daily shampoo from Japan for dry, damaged and frizzy hair. "
     "Its dense foam cleanses gently while beauty-serum ingredients shared with the famous Fino hair mask work on texture, so hair rinses out smoother and easier to manage. "
     "Royal jelly extract moisturises damaged areas, PCA helps restore gloss and squalane leaves strands softer and more supple. "
     "It is well suited to hair stressed by colouring, perming, straightening, heat styling or sun.",
     [keys(("Royal jelly extract", "moisturises the damaged parts of the hair."),
           ("PCA", "helps smooth hair and bring back its gloss."),
           ("Squalane", "softens strands and keeps them supple.")),
      how("Pump a suitable amount into your hand.",
          "Massage into wet hair and scalp with your fingertips to build a rich lather.",
          "Rinse thoroughly and follow with Fino Premium Touch conditioner or hair mask.")],
     [("Brand", "Shiseido"), ("Product Name", "Fino Premium Touch Shampoo"), ("Product Type", "Moisturising shampoo"),
      ("Volume", "550ml / 18.6 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, damaged and frizzy hair"),
      ("Origin", "Made in Japan"), ("Best For", "Daily washing of colour-, heat- or chemically-stressed hair")],
     [("Skincare thinking for hair", "serum-style ingredients borrowed from the Fino mask in an everyday shampoo."),
      ("Salon-soft finish", "the creamy, dense lather leaves hair feeling smoother and more manageable."),
      ("Big value bottle", "a generous 550ml pump bottle that lasts for weeks of daily use."),
      ("Cult Japanese range", "pairs with the best-selling Fino Premium Touch hair mask for a complete routine.")],
     [("Is it suitable for coloured or permed hair?", "Yes. It is made for hair damaged by colouring, perming, straightening and heat styling."),
      ("Can I use it every day?", "Yes. It is designed as a daily shampoo; the brand suggests pairing it with the conditioner and using the hair mask two to three times a week."),
      ("Does it come with a pump?", "Yes. The 550ml bottle has a pump – press a few times until the shampoo starts to dispense.")],
     "done",
     "Royal jelly extract + PCA + squalane, dry/damaged hair, how to use, made in Japan = Watsons SG (550ml, code 86260) + Asian Pantry AU (550ml) + Sukoshi UK (royal jelly, PCA, dry damaged hair). "
     "Frizzy/colour/perm/heat damage + mask pairing + pump = Watsons SG. EAN 4550516475961 not matched online. Vendor kept as supplied (Shiseido); Fino is now sold by Fine Today – check vendor if needed.")

# ---------------------------------------------------------------- 3 Sol de Janeiro Brazilian Glossy Hair Oil 58ml
item("Haircare", "0810912032057", "Sol de Janeiro Brazilian Glossy Nourishing Hair Oil 58ml", SDJ, "Unisex", "35.99", 5,
     "Hair Oil", "58", "ml", "hair-oil", GPC["hair-care"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Damaged"]},
     [SDJ, "Unisex", "Haircare", "Hair Oil", "Anti-Frizz", "Heat Protection", "Vegan", "Brazilian Glossy"],
     ("Sol de Janeiro Brazilian Glossy Nourishing Hair Oil 58ml – Anti-Frizz",
      "Shop Sol de Janeiro Brazilian Glossy Nourishing Hair Oil 58ml, a vegan anti-frizz oil with patauá and pequi oils for shine and heat protection."),
     "A glossy, frizz-fighting hair oil with Brazilian patauá and pequi oils, wrapped in the warm Cheirosa '62 scent.",
     "Sol de Janeiro Brazilian Glossy Nourishing Hair Oil 58ml is a unisex hair oil for dry, damaged and frizz-prone hair. "
     "It moisturises and boosts shine, helps hold a style and fights frizz for up to 72 hours, while also protecting against heat up to 450°F (around 230°C). "
     "Patauá oil, rich in omega fatty acids, restores hydration and pequi oil, full of antioxidants, smooths cuticles and split ends, backed up by cupuaçu seed butter. "
     "It carries Sol de Janeiro's Cheirosa '62 fragrance, so hair smells as good as it looks.",
     [keys(("Patauá oil", "rich in omega fatty acids to restore hydration."),
           ("Pequi oil", "antioxidant-rich oil that helps smooth cuticles and split ends."),
           ("Cupuaçu seed butter", "adds softness and moisture.")),
      how("On damp hair: apply a few drops before air drying or heat styling to tame frizz and protect from heat.",
          "On dry hair: rub a small amount between your palms and smooth over the ends, working up to the mid-lengths.",
          "Use a touch more between washes to calm flyaways and add shine.")],
     [("Brand", SDJ), ("Product Name", "Brazilian Glossy Nourishing Hair Oil"), ("Product Type", "Anti-frizz hair oil"),
      ("Volume", "58ml / 2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, damaged and frizz-prone hair; straight to coily"),
      ("Scent", "Cheirosa '62"), ("Best For", "Shine, frizz control and pre-styling heat protection")],
     [("Up to 72 hours of frizz control", "keeps hair sleek, smooth and polished for days at a time."),
      ("Heat protection built in", "use it before the hairdryer or straighteners for protection up to 450°F."),
      ("Signature scent", "leaves hair trailing Sol de Janeiro's much-loved Cheirosa '62 fragrance."),
      ("Clean credentials", "vegan, cruelty-free and made without parabens, phthalates, mineral oil or sulphates.")],
     [("Will it make fine hair greasy?", "A few drops is enough. On fine hair, start with a very small amount on the ends and build up only if needed."),
      ("Does it contain silicones?", "Yes. It includes dimethicone and phenyl trimethicone alongside its Brazilian oils, which help create the glossy, frizz-free finish."),
      ("Can I use it as a heat protectant?", "Yes. Apply it to damp hair before blow-drying or heat styling for protection up to 450°F.")],
     "done",
     "72h frizz, heat protection 450°F, patauá + pequi + cupuaçu, Cheirosa '62 scent, vegan/cruelty-free, free of parabens/phthalates/mineral oil/sulfates, how to use, 58ml = Sephora UK + Beauty Bay. "
     "Silicones (dimethicone, phenyl trimethicone) = Beauty Bay ingredient list. Hair textures straight-coily = Sephora UK. 230°C is a conversion of 450°F. EAN 0810912032057 not shown on retailer pages.")

# ---------------------------------------------------------------- 4 Sol de Janeiro Joia Milky Leave-In 210ml
item("Haircare", "0810912032071", "Sol de Janeiro Brazilian Joia Milky Leave-In Conditioner 210ml", SDJ, "Women", "31.99", 5,
     "Conditioner", "210", "ml", "conditioner", GPC["conditioner"], {"product-form": ["Spray"], "conditioner-effect": ["Detangling"]},
     [SDJ, "Women", "Haircare", "Leave-In Conditioner", "Brazilian Joia", "Detangling", "Anti-Frizz", "Vegan"],
     ("Sol de Janeiro Brazilian Joia Milky Leave-In Conditioner 210ml",
      "Shop Sol de Janeiro Brazilian Joia Milky Leave-In Conditioner 210ml, a light detangling mist with babaçu, Brazil nut oil and cupuaçu for dry hair."),
     "A light, milky leave-in mist that detangles and smooths dry hair with babaçu oil, Brazil nut oil and cupuaçu butter.",
     "Sol de Janeiro Brazilian Joia Milky Leave-In Conditioner 210ml is a lightweight conditioning spray for women with dry hair. "
     "Misted onto damp lengths, it hydrates, detangles and reduces frizz, helps repair the look of split ends and protects against heat damage from styling tools. "
     "Babaçu oil locks in moisture and helps block humidity, Brazil nut oil nourishes and guards against breakage, and cupuaçu butter smooths frizz. "
     "It needs no rinsing and works alone or as a primer under your other styling products.",
     [keys(("Babaçu oil", "locks in moisture and helps shield hair from humidity."),
           ("Brazil nut oil", "nourishes and helps protect against breakage."),
           ("Cupuaçu butter", "smooths frizz for a softer finish.")),
      how("Spray onto damp hair from the mid-lengths to the ends.",
          "Comb through, then air dry or heat style – apply before any other styling products.",
          "Mist lightly over dry or second-day hair to refresh it. Do not rinse.")],
     [("Brand", SDJ), ("Product Name", "Brazilian Joia Milky Leave-In Conditioner"), ("Product Type", "Leave-in conditioning spray"),
      ("Volume", "210ml / 7.1 fl oz"), ("Gender", "Women"), ("Hair Type", "Dry hair"),
      ("Format", "Fine mist spray"), ("Best For", "Detangling and prepping hair before styling")],
     [("Knots melt away", "a quick mist makes combing through damp hair far easier."),
      ("Styling primer", "lays down a smooth, protected base before heat tools or other products."),
      ("Lightweight feel", "a milky texture that softens without a heavy, coated finish."),
      ("Second-day refresh", "revives dry or flat hair between washes – no rinsing needed.")],
     [("Do I need to rinse it out?", "No. It is a leave-in – spray it on damp hair and style as usual."),
      ("Does it protect against heat?", "Yes. It is formulated to help protect hair from heat damage, so mist it on before blow-drying or using hot tools."),
      ("How much should I use on fine hair?", "Start with a light mist on the ends only. On finer hair a little goes a long way, and you can always add more.")],
     "done",
     "Babaçu + Brazil nut oil + cupuaçu, hydrate/detangle/frizz/split ends/heat protection, how to use, vegan, 210ml, leave-in = Beauty Bay UK + Sephora UK. "
     "72h frizz + 450° (Sephora only) and Cheirosa '62 scent / colour-safe (Beauty Bay only) left out. Gender kept as supplier (Women) though brand markets for all. EAN 0810912032071 not shown on retailer pages.")

# ---------------------------------------------------------------- 5 VO5 Heat Protect Styling Spray 200ml
item("Haircare", "5012254064351", "VO5 Heat Protect Styling Spray 200ml", "VO5", "Unisex", "14.99", 2,
     "Hair Spray", "200", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     ["VO5", "Unisex", "Haircare", "Heat Protection", "Styling Spray", "Heat Protect", "Anti-Breakage"],
     ("VO5 Heat Protect Styling Spray 200ml – Heat Protection to 230°C",
      "Shop VO5 Heat Protect Styling Spray 200ml, a weightless, non-greasy spray that shields hair from styling heat up to 230°C. Free UK delivery over £40."),
     "A weightless heat shield for everyday styling – protects hair up to 230°C and leaves it soft and shiny.",
     "VO5 Heat Protect Styling Spray 200ml is a unisex heat protectant that forms a barrier between your hair and the heat of dryers, straighteners and curling tongs. "
     "Its heat-activated complex protects up to 230°C and helps reduce breakage and split ends caused by hot tools. "
     "The light, non-greasy mist won't change your hair's texture, so it suits regular use before every blow-dry. "
     "Hair is left soft and shiny, ready to be dried, curled or straightened.",
     [keys(("Heat-activated complex", "helps shield hair from styling heat up to 230°C."),
           ("Amodimethicone", "a conditioning agent that helps hair feel smooth and soft."),
           ("Panthenol and glycerin", "help keep hair conditioned and shiny.")),
      how("Unlock the pump by pressing the button on the side.",
          "Spray generously from root to tip on towel-dried hair.",
          "Comb or brush through, then dry, curl or straighten as usual. Avoid contact with eyes; stop use if irritation occurs.")],
     [("Brand", "VO5"), ("Product Name", "Heat Protect Styling Spray"), ("Product Type", "Heat protection spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Heat Protection", "Up to 230°C"),
      ("Hair Type", "All heat-styled hair"), ("Best For", "Use before blow-drying, straightening or curling")],
     [("Protection where it counts", "guards against heat up to 230°C every time you style."),
      ("Fewer split ends", "helps reduce the breakage and split ends that hot tools can cause."),
      ("Barely there", "a weightless, non-greasy mist that leaves no heavy residue."),
      ("Soft, shiny results", "hair is left smooth and glossy after styling.")],
     [("Should I spray it on wet or dry hair?", "Apply it to towel-dried hair before blow-drying, then comb through for even coverage."),
      ("Can I use it before straighteners?", "Yes. It protects against heat from dryers, straighteners and curling tongs up to 230°C."),
      ("Will it make my hair greasy?", "No. It is designed to be weightless and non-greasy and won't change your hair's texture.")],
     "done",
     "EAN 5012254064351 = Superdrug (product 498327). 230°C, weightless/non-greasy, breakage + split ends, soft & shiny, INCI (amodimethicone, panthenol, glycerin), how to use, warnings = Superdrug + Boots (10081250). "
     "Unlock pump step = Boots.")

# ---------------------------------------------------------------- 6 Zerreau Towel Off Textured Hair Shampoo Foam 180ml
item("Haircare", "5060480280694", "Waterless Zerreau Towel Off Textured Hair Shampoo Foam 180ml", "Waterless", "Unisex", "13.99", 5,
     "Dry Shampoo", "180", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Foam"]},
     ["Waterless", "Zerreau", "Unisex", "Haircare", "Dry Shampoo", "Waterless Shampoo", "Textured Hair", "Travel"],
     ("Zerreau Towel Off Textured Hair Shampoo Foam 180ml – Waterless Wash",
      "Shop Zerreau Towel Off Textured Hair Shampoo Foam 180ml, a waterless foam that absorbs excess oil and refreshes textured hair between washes."),
     "A no-rinse cleansing foam that refreshes textured hair in minutes – just massage in and towel off.",
     "Waterless Zerreau Towel Off Textured Hair Shampoo Foam 180ml is a unisex waterless shampoo foam made for textured hair. "
     "Instead of a sink and shower, you massage the foam through the hair and then towel it off, lifting away excess oil and impurities as you go. "
     "Its lightweight formula spreads evenly and refreshes hair between washes while helping to keep volume and texture. "
     "It is handy for busy mornings, travel, the gym or festivals – anywhere water isn't on hand.",
     [("Key Features", kd([("Waterless cleansing", "cleans and refreshes without any rinsing."),
                          ("Absorbs excess oil", "takes away oiliness and impurities between washes."),
                          ("Made for textured hair", "lightweight so it keeps volume and texture.")])),
      how("Apply the foam to the roots and through the hair.",
          "Massage well so oil and dirt lift into the foam.",
          "Towel dry thoroughly while the foam is still wet – no rinsing needed. Avoid contact with eyes.")],
     [("Brand", "Waterless / Zerreau"), ("Product Name", "Zerreau Towel Off Textured Hair Shampoo Foam"), ("Product Type", "Waterless shampoo foam"),
      ("Volume", "180ml / 6.1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Textured hair"),
      ("Best For", "Travel, gym, festivals and busy days between washes")],
     [("No water needed", "a full refresh without the shower – foam, massage, towel off."),
      ("Keeps texture intact", "lightweight enough to cleanse without flattening curls or volume."),
      ("Grab-and-go", "a compact 180ml size that fits in a gym bag, suitcase or festival kit."),
      ("Quick results", "oily roots feel fresh again in a few minutes.")],
     [("How is this different from a spray dry shampoo?", "It is a wet foam that you massage in and then towel off, lifting oil into the foam rather than leaving a powder on the hair."),
      ("Do I have to rinse it out?", "No. Simply towel dry thoroughly while the foam is still damp."),
      ("Is it only for textured hair?", "It is formulated with textured hair in mind, helping to keep volume and definition while it cleanses.")],
     "needs-review",
     "EAN 5060480280694 = Glow Empire UK (Zerreau Towel Off Textured Hair Shampoo Foam 180ml) + Galaxus FR (GTIN 5060480280694, textured hair, 180ml). Waterless/no rinse, absorbs oil, refresh between washes, towel off = both. "
     "REVIEW: pack brand is Zerreau; vendor kept as supplied 'Waterless' (brand collection Waterless) – confirm vendor. No INCI found for this variant; 'sulphate-free' (Glow Empire only) and coconut scent (Galaxus only) left out. Supplier calls it Dry Shampoo; it is a waterless foam shampoo.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
