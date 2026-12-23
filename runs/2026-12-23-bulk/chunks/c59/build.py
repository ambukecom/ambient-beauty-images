import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c59"

# runtime additions (looked up 23/12/2026)
TAXON["hair-oil"] = "hb-3-10-14-2"      # Hair Care > Hair Treatments > Hair Oils
TAXON["hair-serum"] = "hb-3-10-14-3"    # Hair Care > Hair Treatments > Hair Serums
MO["product-form"]["Lotion"] = "652383027540"
MO["product-form"]["Foam"] = "186960413012"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
W, WP = "Wella", "Wella Professionals"
HC = "Haircare"

# ---------------------------------------------------------------- 1 Performance Hair Spray 500ml
item(HC, "4064666211879", "Wella Performance Hair Spray 500ml", W, "Unisex", "18.49", 5,
     "Hair Spray", "500", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [W, "Unisex", HC, "Hair Spray", "Performance", "Strong Hold", "Long-Lasting", "Salon Size"],
     ("Wella Performance Hair Spray 500ml – Strong, Long-Lasting Hold",
      "Shop Wella Performance Hair Spray 500ml, a fine-mist, strong hold hairspray that keeps styles in place all day, adds shine and brushes out cleanly."),
     "A dependable, fine-mist hairspray that locks styles in place with strong, long-lasting hold yet brushes out without a trace.",
     "Wella Performance Hair Spray 500ml is a unisex finishing spray made for people who want their style to stay put from morning to evening. "
     "Its micro-fine mist settles evenly over the hair to set curls, sleek looks and more intricate styles, keeping flyaways under control without a sticky or stiff feel. "
     "Hair keeps a natural-looking shine, and when you are ready to restyle it brushes out easily, leaving no residue behind. "
     "The large 500ml can makes it a practical everyday staple for home styling.",
     [keys(("VP/VA copolymer", "a film-forming styling polymer that sets the hair and holds the style."),
           ("Fine aerosol mist", "spreads evenly so hold builds without clumping.")),
      how("Finish your style first.",
          "Hold the can about 25cm from the hair and mist evenly over the style.",
          "Add an extra layer where you want firmer control.")],
     [("Brand", W), ("Product Name", "Performance Hair Spray"), ("Product Type", "Finishing hairspray (aerosol)"),
      ("Hold", "Strong, long-lasting"), ("Volume", "500ml / 16.9 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "All hair types"), ("Best For", "Setting everyday styles and up-dos that need to last")],
     [("All-day staying power", "a strong hold that keeps the finished look in place for hours."),
      ("No crunch, no flakes", "a non-sticky finish that leaves no residue and brushes out cleanly."),
      ("Shine stays", "hair looks natural and glossy rather than dull or coated."),
      ("Great value can", "500ml lasts a long time for daily styling.")],
     [("Can I use it on intricate styles like up-dos?", "Yes. The strong hold is made to keep detailed styles and up-dos in shape while controlling flyaways."),
      ("Will it leave my hair sticky?", "It is designed as a non-sticky spray: it sets the hair without residue and brushes out easily when you want to change the style."),
      ("How far away should I spray it?", "Hold the can roughly 25cm from your hair so the mist spreads evenly instead of concentrating in one spot.")],
     "done",
     "Supplier EAN 4064666211879 not found online; second stockfile EAN 4064666211886 = Superdrug marketplace listing 'Wella Performance Hair Spray 500ml' (identity confirmed). "
     "Strong long-lasting hold, no residue, brushes out cleanly = Superdrug + Notino UK + Sally Beauty UK (Sally/Notino call it extra/extra strong hold, kept as 'strong'). "
     "Non-sticky, controls flyaways, intricate styles, spray ~25cm, VP/VA copolymer INCI = Notino UK. Natural shine = Notino + Sally. Micro-fine mist = Sally. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 2 EIMI Mistify Me Light 75ml
item(HC, "4064666042541", "Wella Professionals EIMI Mistify Me Light Hairspray 75ml", W, "Unisex", "14.99", 5,
     "Hair Spray", "75", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [W, "Unisex", HC, "Hair Spray", "EIMI", "Light Hold", "Fast Drying", "Travel Size"],
     ("Wella Professionals EIMI Mistify Me Light Hairspray 75ml – Light Hold",
      "Shop Wella Professionals EIMI Mistify Me Light Hairspray 75ml, a fast-drying light hold spray with Micromist for touchable, natural movement on the go."),
     "A featherweight, fast-drying hairspray whose Micromist veil sets soft styles with touchable hold and a healthy shine.",
     "Wella Professionals EIMI Mistify Me Light Hairspray 75ml is a unisex light-hold finishing spray (EIMI hold level 2) and the lightest formula in the Mistify Me family. "
     "Micromist technology breaks the spray into ultra-fine particles that spread evenly and dry almost instantly, so hair is set without being weighed down. "
     "Styles keep natural movement and stay touchable for up to 24 hours, with protection against heat, humidity and UV, and the hold brushes out easily. "
     "The 75ml can is a handy travel and handbag size.",
     [keys(("Micromist technology", "ultra-fine particles for an even, weightless veil of hold."),
           ("Panthenol", "a conditioning ingredient that helps hair feel soft."),
           ("UV filter (ethylhexyl methoxycinnamate)", "helps protect styled hair from UV rays.")),
      how("Style hair as usual.",
          "Hold the can at arm's length and spray evenly over the hair to set.",
          "Layer lightly for a little more control.")],
     [("Brand", WP), ("Product Name", "EIMI Mistify Me Light"), ("Product Type", "Fast-drying finishing hairspray (aerosol)"),
      ("Hold", "Light (EIMI level 2)"), ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "All hair types; ideal for natural, soft styles"), ("Best For", "Everyday soft hold and touch-ups on the go")],
     [("Dries in a flash", "fast-drying mist so you can move straight on without waiting."),
      ("Hold you can run your fingers through", "light and touchable, never helmet-like."),
      ("Weather protection", "helps shield styles from humidity, heat and UV."),
      ("Pocket-sized", "the 75ml can fits a handbag, gym kit or cabin bag.")],
     [("Is Mistify Me Light strong enough for curls?", "It gives a light, touchable hold that suits soft waves and natural curls; for firmer definition, the Mistify Me Strong version has more hold."),
      ("Can I take the 75ml can on a plane?", "The 75ml size is below the usual 100ml limit for liquids in hand luggage, so it is a convenient travel size; always check your airline's current rules for aerosols."),
      ("Will it make fine hair flat?", "No. It is the most lightweight spray in the range and its Micromist dries quickly, so it sets fine hair without weighing it down.")],
     "needs-review",
     "NEEDS REVIEW (barcode): supplier EAN 4064666042541 not found online; Wella IE professional store lists EIMI Mistify Me Light 75ml as 3614226769268 – please check the pack. "
     "Product identity clear: Mistify Me Light 75ml = Wella IE professional store + Lookfantastic UK + Cosmeterie. Light hold = Wella IE + LF + Wella AU; level 2 = Cosmetify + Shop-Apotheke AT titles (+ supplier name). "
     "Fast drying, up to 24h hold = Wella IE + LF + Wella AU. Micromist ultra-fine particles = LF + Wella AU. Most lightweight in range, heat/humidity/UV protection, brushes out easily = Wella IE (UV filter in INCI = LF + Wella IE). "
     "Panthenol INCI = LF + Wella IE. Arm's length, spray evenly = LF + Wella IE. Supplier gender Unisex kept. Title drops 'Fast Drying'/'Level 2' from the supplier name for length; both are in the description.")

# ---------------------------------------------------------------- 3 Color Recharge Cool Blonde Shampoo 300ml
item(HC, "4064666339047", "Wella Professionals Color Recharge Cool Blonde Shampoo 300ml", W, "Unisex", "21.99", 3,
     "Shampoo", "300", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [W, "Unisex", HC, "Shampoo", "Purple Shampoo", "Color Recharge", "Blonde Hair", "Anti-Brass"],
     ("Wella Professionals Color Recharge Cool Blonde Shampoo 300ml – Purple",
      "Shop Wella Professionals Color Recharge Cool Blonde Shampoo 300ml, a violet-pigmented wash that neutralises yellow and brassy tones in blonde hair."),
     "A violet-pigmented shampoo that knocks back yellow and brassy tones, keeping blonde hair cool, bright and soft.",
     "Wella Professionals Color Recharge Cool Blonde Shampoo 300ml is a unisex colour-refreshing shampoo for natural, coloured, highlighted or lightened blonde hair, and it also suits grey and white hair. "
     "As it cleanses, its violet pigments counteract unwanted yellow and copper-brass tones that build up between salon visits, so cool blondes look fresher and more luminous. "
     "Panthenol helps leave hair soft and smooth without weighing it down. "
     "Use it once or twice a week in place of your usual shampoo to keep your shade on track.",
     [keys(("Violet pigment (Acid Violet 43)", "deposits a soft violet tint that neutralises yellow and brassy tones."),
           ("Panthenol (pro-vitamin B5)", "helps keep hair soft and smooth."),
           ("Polyquaternium-10", "a conditioning agent that helps reduce tangles after washing.")),
      how("Apply to wet hair and massage gently from roots to ends.",
          "Leave on for 2–3 minutes, then rinse thoroughly.",
          "Use 1–2 times a week and follow with a conditioner or mask.")],
     [("Brand", WP), ("Product Name", "Color Recharge Cool Blonde Shampoo"), ("Product Type", "Purple colour-refreshing shampoo"),
      ("Volume", "300ml / 10.1 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "Natural, coloured, highlighted or lightened blonde; grey and white hair"),
      ("Best For", "Neutralising yellow and brassy tones between salon visits")],
     [("Cooler, brighter blonde", "violet pigments cancel out yellow and brass to refresh your tone."),
      ("Salon colour, kept longer", "helps stretch the time between toning appointments."),
      ("Soft finish", "panthenol keeps hair smooth rather than squeaky and dry."),
      ("Silver-friendly", "also suits grey and white hair that has turned yellowish.")],
     [("How often should I use it?", "Once or twice a week is enough for most blondes; alternate with a gentle everyday shampoo on other wash days."),
      ("Can it stain very light or porous blonde hair?", "Purple shampoos can leave a faint lilac tint on very pale or porous hair if left on too long, so start with a shorter contact time and rinse thoroughly."),
      ("Does it work on grey hair?", "Yes. It is suitable for grey and white hair as well as blonde, helping to remove a yellow cast.")],
     "done",
     "Supplier EAN 4064666339047 not found online; Shop-Apotheke AT lists Wella Color Recharge Cool Blond Shampoo 300ml as 4064666339030 (consecutive Wella code, likely another market pack) – identity clear. "
     "300ml size = Shop-Apotheke AT + Parfumdreams IE (300/500/1000ml). Violet pigments neutralise yellow/brassy tones = Shop-Apotheke + Parfumdreams. Natural/coloured/lightened blonde = Parfumdreams + Shop-Apotheke; grey/white = Shop-Apotheke. "
     "Panthenol smooths, Acid Violet 43, Polyquaternium-10 INCI = Parfumdreams. Leave 2–3 min, 1–2x a week = Shop-Apotheke only (Parfumdreams: 'as manufacturer recommends'). "
     "Note: Wella now also sells INVIGO Blonde Recharge Cool Blonde Shampoo 300ml (similar purple shampoo); listing kept to the supplier's Color Recharge name. Lilac-tint FAQ is general purple-shampoo advice. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Oil Reflections Light 30ml
item(HC, "8005610577173", "Wella Professionals Oil Reflections Light Luminous Reflective Oil 30ml", W, "Women", "19.99", 3,
     "Hair Oil", "30", "ml", "hair-oil", GPC["hair-care"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Fine"]},
     [W, "Women", HC, "Hair Oil", "Oil Reflections", "Fine Hair", "Shine", "Travel Size", "Camellia Oil"],
     ("Wella Oil Reflections Light Luminous Reflective Oil 30ml – Fine Hair",
      "Shop Wella Professionals Oil Reflections Light Reflective Oil 30ml, a weightless camellia oil for fine to normal hair that adds luminous shine, not grease."),
     "A barely-there finishing oil with camellia oil that gives fine hair a mirror-like glow without any heaviness.",
     "Wella Professionals Oil Reflections Light Luminous Reflective Oil 30ml is a women's lightweight hair oil designed for fine to normal hair that loses its bounce under richer oils. "
     "A few drops add instant luminosity and soft light reflections, while camellia oil helps smooth the surface and vitamin E supports nourished-feeling hair. "
     "It works three ways – as a conditioning treatment on damp hair, as a styling aid before drying, or as a final gloss on dry hair – and leaves no greasy residue. "
     "The 30ml bottle is ideal for trying the oil or carrying it with you.",
     [keys(("Camellia seed oil", "a light oil that smooths hair and boosts luminosity."),
           ("Lightweight silicones (cyclopentasiloxane, dimethicone)", "give slip and a smooth, glossy finish without heaviness."),
           ("Vitamin E (tocopheryl acetate)", "helps keep hair feeling nourished.")),
      how("Pump 1–3 drops into your palms.",
          "Smooth through towel-dried lengths and ends, then style as usual.",
          "For extra shine, touch a tiny amount over dry, finished hair.")],
     [("Brand", WP), ("Product Name", "Oil Reflections Light Luminous Reflective Oil"), ("Product Type", "Lightweight finishing hair oil"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Women"), ("Hair Type", "Fine to normal hair, including coloured hair"),
      ("Finish", "Luminous, reflective shine"), ("Best For", "Adding gloss to fine hair without weight")],
     [("Shine for fine hair", "a lighter formula than the original Oil Reflections, so lengths stay airy."),
      ("Three uses in one", "treat damp hair, prep before blow-drying or finish dry styles."),
      ("No greasy feel", "absorbs quickly and leaves a soft, glossy finish."),
      ("Perfect trial size", "the 30ml bottle fits a wash bag and lasts longer than you think.")],
     [("How is the Light version different from the original Oil Reflections oil?", "The Light oil is made for fine to normal hair, giving shine without weighing it down; the original Luminous Smoothening Oil is richer and focuses on smoothing frizz."),
      ("How much should I use on fine hair?", "Start with one pump through the ends; add a second only if your hair still looks dull. Less is more with fine hair."),
      ("Can I use it on coloured hair?", "Yes. Wella positions the Oil Reflections range as suitable for coloured hair, adding reflective shine that makes colour look more vibrant.")],
     "done",
     "EAN 8005610577173 not found online (Wella 800561 prefix; supplier code kept). 30ml = Justmylook + Lookfantastic + Toni&Guy shop + Sally UK. Fine to normal hair, no weigh-down, instant luminosity/light reflections = Wella US + Justmylook. "
     "Camellia oil = Wella US INCI + Justmylook. Light silicones (cyclopentasiloxane, dimethicone) = Wella US INCI. White tea extract (Justmylook only, not in Wella US INCI) left out. Vitamin E INCI = Wella US. "
     "How to use (towel-dried lengths, style, dry hair for shine) = Wella US; damp/wet/finishing uses = Justmylook. Coloured hair = Wella US. Supplier gender Women kept (brand does not gender it).")

# ---------------------------------------------------------------- 5 Oil Reflections Smoothening 30ml
item(HC, "4064666219578", "Wella Professionals Oil Reflections Luminous Smoothening Oil 30ml", W, "Unisex", "20.99", 4,
     "Hair Oil", "30", "ml", "hair-oil", GPC["hair-care"], {"product-form": ["Liquid"]},
     [W, "Unisex", HC, "Hair Oil", "Oil Reflections", "Anti-Frizz", "Smoothing", "Travel Size", "Macadamia Oil"],
     ("Wella Oil Reflections Luminous Smoothening Oil 30ml – Anti-Frizz Shine",
      "Shop Wella Professionals Oil Reflections Luminous Smoothening Oil 30ml with macadamia and avocado oils for smoother, glossy, frizz-free hair."),
     "A silky, multi-use oil with macadamia and avocado oils that smooths frizz and floods hair with glossy light.",
     "Wella Professionals Oil Reflections Luminous Smoothening Oil 30ml is a unisex perfecting oil for anyone who wants softer, sleeker, shinier hair. "
     "Enriched with macadamia oil, avocado oil and vitamin E, it glides through the lengths to tame frizz and leave a reflective, luminous finish, and with the Oil Reflections routine it can make hair up to three times smoother. "
     "It is a versatile all-rounder: use it before blow-drying, as a finishing shine booster, as a leave-in treatment, or as a pre-shampoo treatment for coarse or damaged hair. "
     "Suitable for coloured hair, it comes in a compact 30ml bottle.",
     [keys(("Macadamia seed oil", "helps soften and smooth the hair."),
           ("Avocado oil", "a rich oil that adds nourishment and gloss."),
           ("Vitamin E (tocopheryl acetate)", "supports soft, healthy-looking hair.")),
      how("Work 1–2 pumps through the mid-lengths and ends.",
          "Use on damp hair before blow-drying, or on dry hair to finish.",
          "For coarse or damaged hair, apply generously before shampooing as a pre-wash treatment.")],
     [("Brand", WP), ("Product Name", "Oil Reflections Luminous Smoothening Oil"), ("Product Type", "Smoothing and shine hair oil"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including coloured, coarse and damaged hair"),
      ("Finish", "Smooth, glossy and frizz-free"), ("Best For", "Taming frizz and boosting shine")],
     [("Frizz under control", "smooths the surface of the hair for a sleeker, softer look."),
      ("Instant gloss", "leaves a luminous, light-reflecting finish."),
      ("Four ways to use it", "styling aid, shine booster, leave-in treatment or pre-shampoo mask."),
      ("Take it anywhere", "the 30ml bottle is ideal for travel or as an introduction to the oil.")],
     [("Will it make my hair greasy?", "Used in small amounts on mid-lengths and ends, it leaves a smooth, glossy finish; start with one pump and build up only if needed."),
      ("Is it suitable for thick or curly hair?", "Yes. It suits all hair types, and coarser or drier hair can use a little more, or apply it as a pre-shampoo treatment."),
      ("Can I use it before heat styling?", "Yes. Wella suggests working it through before blow-drying as a styling product as well as using it to finish.")],
     "done",
     "EAN 4064666219578 not found online (Wella 4064666 prefix; supplier code kept). Product = Oil Reflections Luminous Smoothening (Smoothing) Oil 30ml: Sephora UK + Toni&Guy + Lookfantastic + Boots IE. "
     "Macadamia, avocado oil, vitamin E = Toni&Guy description + INCI + Sephora UK INCI. Smoothing, shine/luminosity, anti-frizz = Sephora UK + Toni&Guy. Up to 3x smoother (with routine) = Toni&Guy (Wella claim). "
     "Pre-shampoo for coarse/damaged, coloured hair, multi uses = Toni&Guy. 1–2 pumps mid-lengths/ends, dry or before blow-drying = Sephora UK. All hair types = Sephora UK. "
     "Camellia oil/white tea named in both retailer descriptions but absent from their INCI lists – left out. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 6 Ultimate Repair Conditioner 200ml
item(HC, "4064666336152", "Wella Professionals Ultimate Repair Conditioner 200ml", W, "Unisex", "27.99", 4,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "conditioner-effect": ["Strengthening", "Detangling"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Unisex", HC, "Conditioner", "Ultimate Repair", "Damaged Hair", "Vegan", "Colour Safe", "Paraben-Free"],
     ("Wella Professionals Ultimate Repair Conditioner 200ml – Damaged Hair",
      "Shop Wella Professionals Ultimate Repair Conditioner 200ml, a creamy AHA and omega-9 formula that detangles, smooths and strengthens damaged hair."),
     "A rich, creamy rinse-out conditioner whose AHA and omega-9 technology repairs damage while detangling in just 30 seconds.",
     "Wella Professionals Ultimate Repair Conditioner 200ml is a unisex, deep-nourishing conditioner for hair damaged by colouring, heat or everyday wear. "
     "Wella's patented AHA and omega-9 technology works to strengthen and rebuild the hair from within while replenishing its outer barrier, so hair feels stronger, smoother and easier to comb. "
     "As part of the Ultimate Repair system it helps hair become up to 12 times smoother in 90 seconds, and used with the shampoo and Miracle Hair Rescue its moisture lasts up to four washes. "
     "The rich cream rinses clean without weighing hair down, is vegan, paraben-free and colour safe, and suits every hair type and texture.",
     [keys(("AHA (malic acid)", "part of Wella's patented repair technology that helps rebuild the hair's strength."),
           ("Omega-9 (oleic acid)", "nourishes and helps replenish the outer barrier of the hair."),
           ("Squalane and amodimethicone", "smooth the hair surface and help with detangling.")),
      how("After shampooing, apply to clean, damp hair, focusing on lengths and ends.",
          "Leave on for 30 seconds (up to 3 minutes for extra care).",
          "Rinse thoroughly.")],
     [("Brand", WP), ("Product Name", "Ultimate Repair Conditioner"), ("Product Type", "Deep-nourishing rinse-out conditioner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"),
      ("Hair Type", "All hair types and textures – fine to thick, straight to coily – especially damaged hair"),
      ("Free From", "Parabens and animal-derived ingredients (vegan)"), ("Best For", "Daily repair, detangling and smoothness")],
     [("Repair that works fast", "30 seconds is all it needs to start detangling and smoothing."),
      ("Strength from within", "patented AHA and omega-9 technology targets damage inside and out."),
      ("Light, not limp", "deep nourishment without weighing fine hair down."),
      ("Gentle choice", "vegan, paraben-free and safe for coloured hair.")],
     [("Is it suitable for fine hair?", "Yes. Wella states it suits all hair types and textures, including fine and oily hair, and it is designed to repair without weighing hair down."),
      ("How long should I leave it on?", "30 seconds is enough for everyday use; leave it for up to 3 minutes when your hair needs extra care, then rinse thoroughly."),
      ("What should I use it with?", "It is part of the Ultimate Repair system: wash with Ultimate Repair Shampoo first and follow with Miracle Hair Rescue for the longest-lasting moisture.")],
     "done",
     "EAN 4064666336152 not found online (Wella 4064666 prefix; supplier code kept). 200ml = Wella UK + Sally Beauty IE + Lookfantastic + Wella UK professional store. "
     "AHA + omega-9 patented technology, repairs/strengthens, detangles, smooth, doesn't weigh down = Wella UK + Sally IE. Up to 12x smoother in 90s (system) = Wella UK; moisture up to 4 washes with shampoo + Miracle Hair Rescue = Wella UK + Sally IE. "
     "Vegan, paraben-free, colour safe = Wella UK + Sally IE. All hair types/textures incl. fine/oily = Wella UK + Sally IE. Leave 30s = Wella UK; up to 3 min = Sally IE. "
     "Squalane, amodimethicone, malic acid, oleic acid in INCI = Wella UK + Sally IE. Supplier form 'Hair Mask' corrected to 'Conditioner' (product is the rinse-out conditioner). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Ultimate Repair Leave-In 95ml
item(HC, "4068359081183", "Wella Professionals Ultimate Repair Protective Leave-In Treatment 95ml", W, "Unisex", "26.49", 1,
     "Conditioner", "95", "ml", "conditioner", GPC["conditioner"],
     {"product-form": ["Cream"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Unisex", HC, "Leave-in Conditioner", "Ultimate Repair", "Heat Protection", "Damaged Hair", "Anti-Frizz", "Vegan"],
     ("Wella Professionals Ultimate Repair Protective Leave-In 95ml",
      "Shop Wella Professionals Ultimate Repair Protective Leave-In 95ml, a cream-serum with AHA and omega-9 that guards damaged hair from heat and breakage."),
     "A silky cream-serum leave-in that shields damaged hair from heat, breakage and frizz while making styling easier.",
     "Wella Professionals Ultimate Repair Protective Leave-In Treatment 95ml is a unisex, 5-in-1 leave-in cream for damaged hair. "
     "Worked through towel-dried lengths, its delicate cream-serum texture helps protect against heat styling up to 230°C, UV, breakage from brushing and frizz, leaving hair smoother and easier to style. "
     "It contains the same patented AHA and omega-9 technology as the rest of the Ultimate Repair range, plus panthenol, to help rebuild and strengthen weakened strands. "
     "Vegan, paraben-free and colour safe, it suits all hair types and textures, including curls, and can be used every day.",
     [keys(("AHA and omega-9 technology", "Wella's patented repair complex that helps strengthen damaged hair."),
           ("Panthenol (pro-vitamin B5)", "helps hair feel soft and conditioned."),
           ("UV filter", "helps protect hair from UV exposure.")),
      how("After washing, towel-dry the hair.",
          "Apply 1 pump for fine hair, 2 for medium or 3–4 for thick or coarse hair to the lengths and ends.",
          "Do not rinse. Blow-dry or heat-style as usual; smooth a little over dry hair to tame flyaways.")],
     [("Brand", WP), ("Product Name", "Ultimate Repair Protective Leave-In"), ("Product Type", "5-in-1 protective leave-in cream"),
      ("Volume", "95ml / 3.2 fl oz"), ("Gender", "Unisex"), ("Heat Protection", "Up to 230°C"),
      ("Hair Type", "All hair types and textures, including curly and coily; damaged hair"),
      ("Best For", "Daily protection before blow-drying and heat styling")],
     [("Heat styling with confidence", "helps protect hair from tools up to 230°C."),
      ("Five jobs in one step", "guards against heat, UV, breakage and frizz while making hair easier to style."),
      ("Weightless cream-serum", "a delicate texture that softens without leaving hair heavy."),
      ("Kind formula", "vegan, paraben-free, colour safe and dermatologically tested.")],
     [("Do I rinse it out?", "No. Apply it to towel-dried hair after washing and style straight away – it is designed to stay in."),
      ("Can I use it on curly hair?", "Yes. Wella says it suits all textures and works well on curls, helping to reduce frizz and make them easier to define."),
      ("Is it enough heat protection for straighteners?", "It helps protect hair up to 230°C, so apply it to the lengths before using a blow-dryer, straightener or curling tongs.")],
     "done",
     "EAN 4068359081183 = Superdrug marketplace listing 'Wella Professionals Ultimate Repair Leave-In Treatment 95ml', described there as a protective leave-in cream with AHA, omega-9, panthenol, heat protection (identity confirmed). "
     "Same product = Wella US 'Ultimate Repair 5-in-1 Protective Leave-In' 95ml + Sally Beauty UK '5-in-1 Protective Leave-In 95ml' + Lookfantastic 'Protective Leave-in Cream 95ml'. "
     "Heat protection up to 230°C, UV, breakage, frizz, easier styling, pump guide, towel-dried hair, no rinse, all textures incl. curls, vegan/paraben-free/colour-safe/dermatologically tested = Wella US. "
     "Rebuild/strengthen, heat protection, smoothness = Superdrug. Panthenol + UV filter INCI = Wella US. Title adds 'Protective' (brand name of product). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Ultimate Repair Night Serum 30ml
item(HC, "4064666939780", "Wella Professionals Ultimate Repair Night Serum 30ml", W, "Unisex", "24.99", 1,
     "Hair Treatment", "30", "ml", "hair-serum", GPC["hair-care"], {"product-form": ["Gel"], "suitable-for-hair-type": ["Damaged"]},
     [W, "Unisex", HC, "Hair Serum", "Ultimate Repair", "Overnight Treatment", "Damaged Hair", "Anti-Frizz", "Travel Size"],
     ("Wella Professionals Ultimate Repair Night Serum 30ml – Overnight Care",
      "Shop Wella Professionals Ultimate Repair Night Serum 30ml, an overnight gel serum with AHA and omega-9 that nourishes damaged hair while you sleep."),
     "An overnight gel-serum that works while you sleep, defending damaged hair from pillow friction so you wake to smoother, softer lengths.",
     "Wella Professionals Ultimate Repair Night Serum 30ml is a unisex leave-in treatment designed for the hours when hair is most exposed to rubbing against the pillow. "
     "Its lightweight yet rich gel texture combines Wella's patented AHA and omega-9 technology with defence polymers that form a protective shield, nourishing hair for around eight hours overnight. "
     "By morning, hair is easier to detangle, frizz is calmer and lengths look smoother – up to six times smoother after one night, according to Wella. "
     "There is nothing to rinse out, it is colour safe and free from animal-derived ingredients, and it suits all hair types, including curls.",
     [keys(("AHA (malic acid)", "part of the patented repair technology that helps strengthen damaged hair."),
           ("Omega-9 (oleic acid)", "moisturises and nourishes dry lengths overnight."),
           ("Defence polymers", "create a protective shield against pillow friction.")),
      how("At bedtime, warm 1–3 pumps between your palms (fewer for short or fine hair).",
          "Work through dry or damp hair from the lengths to the ends.",
          "Sleep as usual – no need to rinse in the morning.")],
     [("Brand", WP), ("Product Name", "Ultimate Repair Night Serum"), ("Product Type", "Overnight leave-in hair serum (gel texture)"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including curly; dry and damaged hair"),
      ("Free From", "Animal-derived ingredients"), ("Best For", "Overnight repair and easier mornings")],
     [("Repair on autopilot", "nourishes hair for up to eight hours while you sleep."),
      ("Goodbye bedhead tangles", "defence polymers help protect against pillow friction for easier morning detangling."),
      ("Smoother from night one", "frizz control and visibly smoother lengths after a single night."),
      ("No-rinse routine", "apply, sleep, style – nothing to wash out.")],
     [("Can I use it every night?", "Yes. Wella says it can be used as often as you like as part of your evening routine."),
      ("Will it leave marks on my pillowcase or make hair greasy?", "It is a lightweight gel-serum applied to the lengths and ends, so use 1–3 pumps depending on hair length and keep it away from the roots for a clean feel in the morning."),
      ("Should I apply it to wet or dry hair?", "Either. Smooth it through dry or damp hair before bed – there is no need to rinse it out in the morning.")],
     "done",
     "EAN 4064666939780 not found online (Wella 4064666 prefix; supplier code kept). 30ml = Wella GB product page title + Sally Beauty UK + Lookfantastic + John Lewis. "
     "Overnight leave-in, pillow friction, lightweight rich gel texture, AHA + omega-9, ~8 hours nourishment, frizz control, easier detangling = Wella GB + Sally UK. Defence polymers = Wella GB + Sally UK. "
     "Up to 6x smoother after one night = Wella GB only (Wella claim, stated as such). 1–3 pumps, dry or damp, lengths to ends, no rinse = Wella GB + Sally UK. All hair types incl. curls, colour-safe, no animal-derived ingredients, use as often as desired = Wella GB. "
     "Malic acid + oleic acid INCI = Wella GB. Sally's 78%/86% breakage/split-end figures left out. Supplier gender Unisex kept.")

write_outputs(OUT)
