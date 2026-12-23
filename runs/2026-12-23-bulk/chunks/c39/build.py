import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."
OUT = "/home/claude/ambient-beauty-images/runs/2026-12-23-bulk/chunks/c39"

# runtime additions (looked up in Shopify 23/12/2026)
MO["product-form"]["Lotion"] = "652383027540"
TAXON["hair-treatment"] = "hb-3-10-14"
TAXON["hair-spray"] = "hb-3-10-10-6"
TAXON["hair-wax"] = "hb-3-10-10-4"
TAXON["hair-perfume"] = "hb-3-2-8-6"

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
AV, CK, CH, CW = "Aveda", "Calvin Klein", "Carolina Herrera", "Color Wow"

# ---------------------------------------------------------------- 1 Aveda Sun Care Protective Hair Veil 100ml
item("Haircare", "0018084862520", "Aveda Sun Care Protective Hair Veil 100ml", AV, "Women", "31.99", 5,
     "Hair Treatment", "100", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Spray"]},
     [AV, "Women", "Haircare", "Hair Treatment", "Sun Care", "UV Protection", "Leave-In", "Water-Resistant"],
     ("Aveda Sun Care Protective Hair Veil 100ml – UV Hair Mist",
      "Shop Aveda Sun Care Protective Hair Veil 100ml, a light water-resistant UV mist that helps shield hair from sun-related dryness. Free UK delivery over £40."),
     "A light, water-resistant mist that veils hair in an invisible screen against sun-related dryness, with UV filters derived from wintergreen and cinnamon bark.",
     "Aveda Sun Care Protective Hair Veil 100ml is a leave-in sun care mist for women's hair, designed to help protect against the sun exposure that can leave lengths dry, rough and straw-like. "
     "It mists on lightly over dry or damp hair and forms an invisible, water-resistant screen, so you can wear it on the beach, by the pool or on any bright summer day. "
     "Its UVA/UVB filters are derived from wintergreen and cinnamon bark oils, and the formula also includes plant oils such as sunflower and coconut. "
     "It is part of Aveda's Sun Care defence and recovery routine and carries the brand's pure-fume aroma of neroli, ylang ylang and other flower and plant essences.",
     [keys(("UV filters from wintergreen and cinnamon bark oils", "help screen hair from UVA and UVB exposure."),
           ("Sunflower seed and coconut oils", "plant oils that help keep lengths soft."),
           ("Glycerin and vitamin E (tocopherol)", "help hair hold on to moisture.")),
      how("Spray evenly over dry or damp hair before and during sun exposure.",
          "Start with a small amount and build up as needed – do not saturate the hair.",
          "Reapply after swimming.")],
     [("Brand", AV), ("Product Name", "Sun Care Protective Hair Veil"), ("Product Type", "Leave-in UV protective hair mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Women"), ("Hair Type", "All hair types"),
      ("Aroma", "Pure-fume aroma with neroli and ylang ylang"), ("Best For", "Holidays, beach and pool days – spring and summer")],
     [("Sun-day ready", "a fine mist that helps guard lengths against sun-related dryness while you are outdoors."),
      ("Water-resistant", "keeps working through a dip, and is easy to top up after swimming."),
      ("Weightless feel", "a light veil rather than a heavy cream, so hair still moves naturally."),
      ("Travel-friendly size", "the 100ml bottle slips easily into a beach bag or holiday wash bag.")],
     [("Can I use it on wet hair?", "Yes. It can be sprayed on dry or damp hair, and it is designed to be reapplied after swimming."),
      ("Does it make hair greasy?", "It is a lightweight mist – start with a little and build up, rather than saturating the hair, for a light finish."),
      ("Is it only for holidays?", "It is made for times of sun exposure, so it is ideal for holidays, but it is just as useful on sunny days at home, gardening or at outdoor events.")],
     "done",
     "No exact EAN page found for 0018084862520 (Aveda 018084 prefix; US retailers Walmart/Target list the 3.4oz hair veil). Product, 100ml, water-resistant UV mist, invisible screen, sun-related dryness = Sephora UK + Cult Beauty + M&S (meta). "
     "UVA/UVB filters from wintergreen + cinnamon bark oils = Sephora UK + Cult Beauty; sunflower, coconut, glycerin, tocopherol = Sephora + Cult Beauty INCI. How to use (dry or damp, before/during sun, don't saturate, reapply after swimming) = Sephora + Cult Beauty. "
     "Aroma neroli + ylang ylang = Cult Beauty + M&S (third note cistus vs citrus – left out). All hair types = M&S. Supplier gender Women kept (US retailers market it as unisex).")

# ---------------------------------------------------------------- 2 Aveda Texture Tonic 125ml
item("Haircare", "0018084981047", "Aveda Texture Tonic 125ml", AV, "Unisex", "26.99", 3,
     "Hair Styling", "125", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [AV, "Unisex", "Haircare", "Hair Styling", "Texture Spray", "Salt Spray", "Beach Waves", "Vegan"],
     ("Aveda Texture Tonic 125ml – Salt & Sugar Texture Spray",
      "Shop Aveda Texture Tonic 125ml, a vegan salt and sugar spray with Epsom salt and cane sugar for beachy texture without crunch. Free UK delivery over £40."),
     "A salt-and-sugar texture spray that gives effortless, beachy tousle – Epsom salt for grip, cane sugar for softness, and no crunch.",
     "Aveda Texture Tonic 125ml is a unisex texturising spray for wet or dry hair, made to bring out natural texture and create soft, piecey, undone waves. "
     "Magnesium sulfate (Epsom salt) gives the hair raw grip and definition, while cane sugar acts as a humectant to keep it soft and shiny, so you get the lived-in look of a salt spray without the dry, crunchy feel. "
     "Babassu helps build texture, and the formula is 94% naturally derived and vegan. "
     "It has a fresh, herbal aroma with ginger, ylang ylang and sage.",
     [keys(("Magnesium sulfate (Epsom salt)", "adds grip and helps define texture."),
           ("Cane sugar", "a humectant that keeps hair soft with a touch of shine."),
           ("Babassu", "helps create texture.")),
      how("On dry hair: spray a small amount on the mid-lengths and ends, then scrunch upwards.",
          "On damp hair: spritz from roots to tips and twist sections for waves.",
          "Air-dry for a relaxed, undone look.")],
     [("Brand", AV), ("Product Name", "Texture Tonic"), ("Product Type", "Salt and sugar texturising spray"),
      ("Volume", "125ml / 4.2 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including fine hair"),
      ("Aroma", "Fresh and herbal – ginger, ylang ylang and sage"), ("Best For", "Beachy waves and lived-in texture, all year round")],
     [("Texture without crunch", "the salt adds grip while cane sugar keeps hair soft rather than stiff or straw-like."),
      ("Wet or dry", "scrunch it into dry hair for a quick refresh or twist it through damp hair before air-drying."),
      ("Plant-based formula", "94% naturally derived and vegan."),
      ("Works for him and her", "an easy, unisex styler for tousled bobs, long waves or short, piecey cuts.")],
     [("Will it dry my hair out like other salt sprays?", "It is designed not to. Alongside Epsom salt it contains cane sugar, a humectant that helps keep hair soft and shiny."),
      ("Can I use it on fine hair?", "Yes. It is suitable for all hair types and works well on finer textures to add grip and piecey definition."),
      ("How do I get beach waves with it?", "Spritz it through damp hair from roots to tips, twist sections and let your hair air-dry, then scrunch once dry.")],
     "done",
     "No exact EAN page found for 0018084981047 (Aveda 018084 prefix). 125ml = Sephora UK + Escentual + John Lewis + LF + Liberty. Magnesium sulfate (Epsom salt) + cane sugar = John Lewis + Sephora UK + Escentual INCI; babassu = Sephora + Escentual. "
     "No crunch/dryness = John Lewis + Sephora. Wet or dry hair = John Lewis + Escentual; how to use = Escentual. 94% naturally derived + vegan = Escentual (+ vegan John Lewis + Sephora). All hair types = John Lewis; fine hair = Sephora. "
     "Aroma ginger/ylang ylang/sage = Sephora UK (Escentual 'fresh herbal'). Supplier gender Unisex kept. Several UK retailers show it out of stock.")

# ---------------------------------------------------------------- 3 Aveda Witch Hazel Light Hold Hair Spray 250ml
item("Haircare", "0018084813027", "Aveda Witch Hazel Light Hold Hair Spray 250ml", AV, "Unisex", "25.49", 5,
     "Hair Spray", "250", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"], "suitable-for-hair-type": ["Fine"]},
     [AV, "Unisex", "Haircare", "Hair Spray", "Light Hold", "Non-Aerosol", "Witch Hazel", "Fine Hair"],
     ("Aveda Witch Hazel Light Hold Hair Spray 250ml – Non-Aerosol",
      "Shop Aveda Witch Hazel Light Hold Hair Spray 250ml, a non-aerosol spray with witch hazel for a light, flexible, flake-free hold. Free UK delivery over £40."),
     "A non-aerosol pump hairspray with witch hazel that gives a light, flexible, flake-free hold and tames flyaways without stiffness.",
     "Aveda Witch Hazel Light Hold Hair Spray 250ml is a unisex, non-aerosol finishing spray for fine to medium hair. "
     "It gives a light, flexible hold that keeps styles in place through the day while staying soft and brushable, without a sticky or flaky residue. "
     "Witch hazel extract sits at the heart of the formula, with panthenol, vitamin E and jojoba oil to help keep hair conditioned, and it adds a soft shine as it tames flyaways and frizz. "
     "Pump it on for a finishing touch, or use it while styling to build texture and volume.",
     [keys(("Witch hazel extract", "the namesake botanical in this light-hold formula."),
           ("Panthenol", "helps moisturise the hair."),
           ("Vitamin E and jojoba oil", "help condition and protect lengths.")),
      how("Hold the bottle 25–30cm from dry hair and pump to spray.",
          "For texture, spray into your hands and work through fine hair.",
          "For volume, spray when hair is about 80% dry, then flip your head over and dry upside down.",
          "Reapply through the day for extra control. If the nozzle clogs, run it under hot water.")],
     [("Brand", AV), ("Product Name", "Witch Hazel Light Hold Hair Spray"), ("Product Type", "Non-aerosol light hold hairspray"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine to medium hair"),
      ("Hold", "Light, flexible"), ("Best For", "Everyday finishing and taming flyaways, all year round")],
     [("Soft, brushable hold", "keeps hair in place without the helmet feel, so styles still move."),
      ("Flake-free finish", "no sticky residue or white flakes, even when you top up through the day."),
      ("Non-aerosol pump", "a simple pump spray that lets you control exactly how much you use."),
      ("Three ways to use", "finish a style, scrunch in texture or boost volume while blow-drying.")],
     [("Is it strong enough for updos?", "It is a light, flexible hold made for natural, movable styles and taming flyaways. For a firm updo you may prefer a stronger-hold spray."),
      ("Will it weigh down fine hair?", "No. It is designed for fine to medium hair and gives hold without heaviness."),
      ("Is it an aerosol?", "No. It is a non-aerosol pump spray – hold it 25–30cm from your hair and pump to mist.")],
     "done",
     "No exact EAN page found for 0018084813027 (Aveda 018084 prefix; US retailers list the 8.5oz spray). 250ml = Lookfantastic + Mecca + David Jones. Light (to medium) flexible hold, flake-free, no sticky residue = LF + Mecca. "
     "Non-aerosol, shine, flyaways/frizz, fine to medium hair = Mecca; fine hair = LF directions. Witch hazel = LF + Mecca INCI; panthenol, vitamin E, jojoba = Mecca (single source for these – kept as INCI facts). "
     "How to use (25–30cm, texture in hands, volume at 80% dry) = LF + Mecca. Mecca shows it 'no longer available' – possibly discontinued/repackaged. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 4 Calvin Klein Silky Coconut Hair & Body Perfume Mist 236ml
item("Haircare", "3616306700765", "Calvin Klein CK Silky Coconut Hair & Body Perfume Mist 236ml", CK, "Unisex", "30.49", 5,
     "Hair Mist", "236", "ml", "hair-perfume", GPC["fragrance"], {"age-group": ["Adults"], "product-form": ["Spray"], "dispenser-type": ["Spray"]},
     [CK, "Unisex", "Haircare", "Hair Mist", "Body Mist", "Silky Coconut", "Coconut", "Musk"],
     ("Calvin Klein Silky Coconut Hair & Body Perfume Mist 236ml – Unisex",
      "Shop Calvin Klein Silky Coconut Hair & Body Perfume Mist 236ml, a unisex mist with icy coconut, juicy pineapple and soft musk. Free UK delivery over £40."),
     "A crisp, refreshing hair and body mist – icy coconut and juicy pineapple melting into soft, skin-like musk.",
     "Calvin Klein CK Silky Coconut Hair & Body Perfume Mist 236ml is a genderless, unisex fragrance mist made to be sprayed generously over both hair and body. "
     "It opens with a cool, creamy burst of coconut, brightened by juicy pineapple, before settling into a soft, clean musk that sits close to the skin. "
     "The name comes through in that smooth, milky coconut: tropical but crisp rather than sugary. "
     "The formula is light, non-sticky and non-greasy, and leaves a soft, hydrated feel – easy to reapply whenever you want a refresh.",
     [("Fragrance Notes", kd([("Top", "Coconut Milk"), ("Heart", "Pineapple"), ("Base", "Musk")])),
      how("Mist generously over hair and body.",
          "Reapply through the day whenever you want a refresh.",
          "Avoid the eyes and do not apply to underarms. For external use only; keep away from naked flames and direct heat.")],
     [("Brand", CK), ("Product Name", "CK Silky Coconut Hair & Body Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "236ml / 8 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Gourmand · Fruity · Musky"),
      ("Best For", "Everyday refreshing, gym bag and holidays – spring and summer especially")],
     [("Hair and body in one", "a single, light mist that scents your hair and skin together."),
      ("Light and non-sticky", "a weightless, non-greasy feel that is easy to layer and top up."),
      ("Genderless by design", "a clean, tropical scent made to be shared."),
      ("Big 236ml bottle", "plenty to spritz freely, every day.")],
     [("Is it safe to spray on hair?", "Yes. It is made as a hair and body perfume mist – mist it generously over your hair and body, avoiding the eyes."),
      ("Is it sweet like a coconut sun cream?", "It is a creamy coconut, but the pineapple and clean musk keep it crisp and refreshing rather than heavy or sugary."),
      ("How long does a body mist last?", "Mists are lighter than an eau de toilette or eau de parfum, so they give a softer, closer scent – the large bottle makes it easy to reapply through the day.")],
     "done",
     "EAN 3616306700765 = Superdrug (Silky Coconut Hair & Body Perfume Mist 236ml, code 866469); stockfile also lists 3616307204040. 236ml = Superdrug + Lookfantastic + McGrocer + Argos. "
     "Notes: LF gives Top coconut milk / Heart pineapple / Base musk; Superdrug 'icy coconut and juicy pineapple over soft musk' (agree); Superdrug's extra 'second-skin accord' (cashmeran, ambergris) left out (one source). "
     "Family: LF 'amber gourmand' – shown as gourmand/fruity/musky. Unisex/genderless = Superdrug + Myer slug; non-sticky/non-greasy/hydrating = Superdrug (+ LF hydrating). How to use = Superdrug + LF. "
     "Listed under Haircare per supplier category, taxonomy Hair Perfumes. Superdrug shows it unavailable online. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 5 Carolina Herrera Bad Boy Hair Clay 50ml
item("Haircare", "8411061980538", "Carolina Herrera Bad Boy Hair Clay 50ml", CH, "Men", "20.99", 5,
     "Hair Styling", "50", "ml", "hair-wax", GPC["hair-care"], {},
     [CH, "Men", "Haircare", "Hair Styling", "Hair Clay", "Matte", "Bad Boy", "Men's Grooming"],
     ("Carolina Herrera Bad Boy Hair Clay 50ml – Men's Matte Styling Clay",
      "Shop Carolina Herrera Bad Boy Hair Clay 50ml, a men's styling clay with a strong, flexible hold and a natural matte finish. Free UK delivery over £40."),
     "A men's styling clay from the Bad Boy line – strong, flexible hold with a natural matte finish for structured or tousled looks.",
     "Carolina Herrera Bad Boy Hair Clay 50ml is a men's hair styling clay bearing the name of the house's Bad Boy line. "
     "It gives a strong yet flexible hold that stays workable, so you can shape a sharp, structured style or rough it up into a messier, textured look and restyle through the day. "
     "The finish is natural and matte rather than shiny, and the lightweight feel keeps hair movable instead of stiff. "
     "It can be worked into damp or dry hair.",
     [how("Take a small amount and warm it between your fingertips.",
          "Work it through damp or dry hair, from roots to ends.",
          "Shape into a structured or tousled style; add a little more for extra hold.")],
     [("Brand", CH), ("Product Name", "Bad Boy Hair Clay"), ("Product Type", "Men's hair styling clay"),
      ("Volume", "50ml"), ("Gender", "Men"), ("Hold", "Strong, flexible and restylable"),
      ("Finish", "Natural matte"), ("Best For", "Everyday styling – textured, structured or messy looks")],
     [("Matte, not shiny", "a natural finish that looks like great hair rather than product."),
      ("Hold that stays flexible", "strong control that you can rework through the day."),
      ("From sharp to messy", "suits both structured styles and relaxed, tousled texture."),
      ("A gift for Bad Boy fans", "a stylish grooming extra for anyone who wears the Bad Boy fragrance.")],
     [("Does it leave hair shiny?", "No. It gives a natural, matte finish."),
      ("Can I restyle my hair after applying it?", "Yes. The hold is strong but flexible, so you can rework your style during the day."),
      ("Should I use it on wet or dry hair?", "It can be used on damp or dry hair, so you can apply it straight after towel-drying or to refresh a dry style.")],
     "needs-review",
     "NEEDS REVIEW: only one source found with product details – Cosmetify UK (Bad Boy Hair Clay 50ml, listed by 3 UK retailers incl. Perfume Click: strong flexible restylable hold, natural matte finish, lightweight, damp or dry hair, clay). "
     "No brand page, ingredient list or scent description found; EAN 8411061980538 not found online (8411061 = Puig/Carolina Herrera prefix, consistent). Description kept general; how-to steps are generic clay use. "
     "No product-form metafield set (no 'Clay' label). Please check pack for hold/ingredients/scent. Supplier gender Men kept.")

# ---------------------------------------------------------------- 6 Color Wow Dream Cocktail Carb-Infused 200ml
item("Haircare", "5060150185151", "Color Wow Dream Cocktail Carb-Infused Leave-In Treatment 200ml", CW, "Unisex", "27.49", 4,
     "Hair Treatment", "200", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Fine"]},
     [CW, "Unisex", "Haircare", "Hair Treatment", "Leave-In", "Dream Cocktail", "Thickening", "Volume", "Heat Protection"],
     ("Color Wow Dream Cocktail Carb-Infused Leave-In Treatment 200ml",
      "Shop Color Wow Dream Cocktail Carb-Infused Leave-In Treatment 200ml, a heat-activated thickener for fine, limp hair. Free UK delivery over £40."),
     "A heat-activated leave-in that thickens fine, limp strands – a carb cocktail of corn starch, quinoa protein and oat for weightless body.",
     "Color Wow Dream Cocktail Carb-Infused Leave-In Treatment 200ml is a unisex thickening and volumising treatment for fine, thin or limp hair, including hair weakened by colouring. "
     "Its 'carb cocktail' of modified corn starch, hydrolysed quinoa protein and oat beta glucan adds weightless mass to each strand, while keratin protein helps fortify it. "
     "Blow-drying activates the formula, giving fuller hair with a smooth, glossy finish and a soft hold that helps styles last – without stiffness or stickiness – and it includes built-in heat protection. "
     "It is vegan and cruelty-free.",
     [keys(("Modified corn starch", "helps thicken each strand."),
           ("Hydrolysed quinoa protein", "adds mass and fullness."),
           ("Oat beta glucan", "supports strength, combability and gloss."),
           ("Keratin protein", "helps fortify fine, fragile hair.")),
      how("After shampooing and conditioning, towel-dry hair lightly.",
          "Shake well, then work 2–3 pumps through damp hair from about an inch below the parting to the ends.",
          "Comb through and do not rinse.",
          "Blow-dry or heat-style to activate.")],
     [("Brand", CW), ("Product Name", "Dream Cocktail Carb-Infused"), ("Product Type", "Leave-in thickening treatment"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Fine, thin, limp or colour-treated hair"),
      ("Key Ingredients", "Corn starch, quinoa protein, oat beta glucan, keratin"), ("Best For", "Everyday volume and longer-lasting blow-dries")],
     [("Thicker-feeling strands", "adds weightless body so fine hair looks fuller."),
      ("Heat does the work", "activated by your blow-dryer, with heat protection built in."),
      ("Hold without stiffness", "helps your style last without a sticky or crunchy feel."),
      ("Vegan and cruelty-free", "made without animal ingredients and not tested on animals.")],
     [("Is it a rinse-out treatment?", "No. It is a leave-in: apply to towel-dried hair, comb through and style as usual."),
      ("Do I need to use heat?", "Yes. The formula is heat-activated, so blow-drying or heat-styling gives the best results – and it includes heat protection."),
      ("How is it different from the Coconut-Infused version?", "Carb-Infused is for fine, limp hair that needs body and thickness. The Coconut-Infused version is aimed at dry, colour-treated hair that needs moisture and silkiness.")],
     "done",
     "No exact EAN page found for 5060150185151 (Color Wow 5060150185 prefix). Supplier name 'Cocktail Carb-Infused Treatment' = Dream Cocktail Carb-Infused (LF, Cult Beauty, Harvey Nichols, Sephora; formerly Carb Cocktail Bionic Tonic). 200ml = LF + Cult Beauty + M&S + Sephora. "
     "Leave-in, fine/limp hair, heat-activated = M&S + Sephora US. Corn starch + quinoa = M&S + Sephora; oat = M&S (oat bran) + Sephora (oat beta glucan); keratin = M&S. Heat protection = Sephora. Hold without stiffness = M&S. Vegan + cruelty-free = M&S + Sephora. "
     "How to use = M&S + Sephora. Title uses full retail name. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Color Wow Dream Cocktail Coconut-Infused 200ml
item("Haircare", "5060150185144", "Color Wow Dream Cocktail Coconut-Infused Leave-In Treatment 200ml", CW, "Unisex", "27.49", 3,
     "Hair Treatment", "200", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Lotion"], "suitable-for-hair-type": ["Colored", "Damaged"]},
     [CW, "Unisex", "Haircare", "Hair Treatment", "Leave-In", "Dream Cocktail", "Coconut", "Coloured Hair", "Hydrating"],
     ("Color Wow Dream Cocktail Coconut-Infused Leave-In Treatment 200ml",
      "Shop Color Wow Dream Cocktail Coconut-Infused Leave-In Treatment 200ml, a coconut oil leave-in for dry, colour-treated hair. Free UK delivery over £40."),
     "A silkening leave-in for dry, colour-treated hair – coconut oil and keratin that help restore softness in a single blow-dry.",
     "Color Wow Dream Cocktail Coconut-Infused Leave-In Treatment 200ml is a unisex leave-in for dry, damaged and colour-treated hair. "
     "Colouring can strip away the hair's natural protective outer layer; this treatment bonds a lubricating film to the surface to help replace it, keeping hair moisturised, supple and easier to manage. "
     "Coconut oil penetrates to hydrate within the hair, while keratin helps strengthen, so dry, unresponsive lengths feel silky and soft. "
     "Heat from a blow-dryer or styling tools gives faster, better results.",
     [keys(("Coconut oil", "hydrates deep within the hair."),
           ("Hydrolysed keratin", "helps strengthen and improve flexibility."),
           ("Conditioning emollients", "form a lubricating film for silkiness and manageability.")),
      how("Shake well before opening.",
          "Rub a coin-sized amount between your palms and smooth through lightly towel-dried, damp hair, focusing on the lengths and ends.",
          "Comb through. Do not rinse.",
          "Style as usual – heat styling gives the best results. Use daily or as needed.")],
     [("Brand", CW), ("Product Name", "Dream Cocktail Coconut-Infused"), ("Product Type", "Leave-in hydrating treatment"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Dry, damaged, colour-treated hair"),
      ("Key Ingredients", "Coconut oil, hydrolysed keratin"), ("Best For", "Softening dry lengths and smoother blow-dries")],
     [("Silky in one blow-dry", "helps turn dry, rough hair soft and supple."),
      ("Made for coloured hair", "helps replace the protective layer that colouring strips away."),
      ("Leave-in convenience", "no rinsing – apply, comb through and style."),
      ("Easier to manage", "smoother, more flexible lengths that are easier to style.")],
     [("Can I use it every day?", "Yes. It can be used daily or as needed on damp hair."),
      ("Is it only for coloured hair?", "It is designed for colour-treated hair, but it also suits any dry, damaged hair that needs moisture and silkiness."),
      ("Do I need heat to make it work?", "It works as a leave-in on its own, but heat from a blow-dryer or styling tools gives faster, better results.")],
     "done",
     "EAN 5060150185144 = Very.co.uk (Dream Cocktail Coconut Infused Leave in Treatment 200ml). 200ml = Very + Lookfantastic + Sephora UK. Leave-in for dry, colour-treated hair = LF + Very. "
     "Coconut oil hydrates within cortex = LF + Very; keratin = LF INCI (+ Very 'strengthen'). Lubricating film/protective layer = LF + Very. How to use = LF + Very; heat for faster results = LF. "
     "Product form set to Lotion (milky leave-in). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Color Wow Color Security Shampoo 250ml
item("Haircare", "5060150185106", "Color Wow Color Security Shampoo 250ml", CW, "Unisex", "25.99", 2,
     "Shampoo", "250", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"], "suitable-for-hair-type": ["Colored"]},
     [CW, "Unisex", "Haircare", "Shampoo", "Sulphate-Free", "Colour Protection", "Silicone-Free", "Coloured Hair"],
     ("Color Wow Color Security Shampoo 250ml – Sulphate-Free Colour Care",
      "Shop Color Wow Color Security Shampoo 250ml, a sulphate-free, residue-free shampoo that helps keep hair colour from fading. Free UK delivery over £40."),
     "A sulphate-free, residue-free shampoo that leaves nothing behind – gentle cleansers, wheat protein and keratin to help keep colour vibrant.",
     "Color Wow Color Security Shampoo 250ml is a unisex, sulphate-free shampoo for all hair types, especially colour-treated hair, and is suitable for extensions. "
     "It is designed to be completely residue-free: there are no silicones, conditioners, thickeners or anti-frizz agents to cling to the hair, so it rinses clean and leaves hair feeling light. "
     "Gentle sulphate-free cleansers such as sodium cocoyl isethionate lift away dirt and oil, while hydrolysed wheat protein, hydrolysed keratin and vitamin E care for the hair. "
     "Color Wow says it helps prevent colour fade even after 20 washes.",
     [keys(("Sulphate-free cleansers", "including sodium cocoyl isethionate, for a gentle, clean lather."),
           ("Hydrolysed wheat protein and keratin", "help care for and strengthen the hair."),
           ("Vitamin E (tocopheryl acetate)", "an antioxidant conditioning ingredient.")),
      how("Massage a coin-sized amount into wet hair to form a lather.",
          "Rinse thoroughly, and repeat for best results.",
          "Follow with Color Security Conditioner. Avoid contact with eyes; if contact occurs, rinse well with water.")],
     [("Brand", CW), ("Product Name", "Color Security Shampoo"), ("Product Type", "Sulphate-free colour-protecting shampoo"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, including coloured hair and extensions"),
      ("Free From", "Sulphates and silicones"), ("Best For", "Regular washing of colour-treated hair")],
     [("Truly residue-free", "no silicones or conditioning agents left behind to weigh hair down or dull colour."),
      ("Kind to colour", "sulphate-free cleansing that helps your shade stay vibrant for longer."),
      ("Light, clean feel", "hair feels fresh and bouncy rather than coated."),
      ("Extension-friendly", "suitable for hair extensions as well as natural hair.")],
     [("Why does a residue-free shampoo matter for coloured hair?", "Silicones and conditioning agents in many shampoos can build up and dull hair. This formula rinses away completely, leaving colour looking clear and hair feeling light."),
      ("Is it sulphate-free?", "Yes. It uses gentle sulphate-free cleansers and is also silicone-free."),
      ("Can I use it on extensions?", "Yes. It is suitable for all hair types, including extensions.")],
     "done",
     "No exact EAN page found for 5060150185106 (Color Wow 5060150185 prefix). Supplier name 'Colour Security' – brand spelling 'Color Security' used in title. 250ml = Sally Beauty UK + Beauty Bay + Harrods + LF. "
     "Sulphate-free, residue-free, silicone-free, colour fade even after 20 washes = Sally + Beauty Bay. Sodium cocoyl isethionate, hydrolysed wheat protein, keratin, tocopheryl acetate = Sally + Beauty Bay INCI. "
     "No conditioners/thickeners/anti-frizz agents, extensions = Sally. All hair types = Sally + Beauty Bay. How to use = Sally + Beauty Bay. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Color Wow Dream Coat for Curly Hair 200ml
item("Haircare", "5060150185304", "Color Wow Dream Coat for Curly Hair 200ml", CW, "Unisex", "25.99", 3,
     "Hair Styling", "200", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, "Unisex", "Haircare", "Hair Styling", "Dream Coat", "Curly Hair", "Anti-Frizz", "Anti-Humidity"],
     ("Color Wow Dream Coat for Curly Hair 200ml – Anti-Frizz Curl Spray",
      "Shop Color Wow Dream Coat for Curly Hair 200ml, a light humidity-repelling spray that defrizzes and moisturises waves and curls. Free UK delivery over £40."),
     "A lightweight, humidity-repelling spray for waves and curls – defrizzes and moisturises in one step, with the feel of a cream but none of the weight.",
     "Color Wow Dream Coat for Curly Hair 200ml is a unisex styling spray for wavy and curly hair, from loose 2a waves to 3b curls, and is especially good for fine curls. "
     "It coats each strand with a barely-there barrier that repels moisture and humidity, so curls stay defined and frizz-free, while glycerin and hydrolysed keratin help replenish moisture, bounce and elasticity. "
     "One spray is designed to replace the two or three creams, gels and frizz sprays many curly routines rely on, combining their benefits in a light formula. "
     "It works with air-drying or a diffuser, includes heat protection and is sulphate-free.",
     [keys(("Humidity-repelling polymer", "forms a light barrier against moisture and frizz."),
           ("Glycerin", "helps replenish moisture."),
           ("Hydrolysed keratin", "helps support elasticity and strength.")),
      how("After shampooing and conditioning, squeeze out excess water.",
          "Spray liberally section by section, including the under layers.",
          "Air-dry or blow-dry with a diffuser.")],
     [("Brand", CW), ("Product Name", "Dream Coat for Curly Hair"), ("Product Type", "Anti-frizz, humidity-repelling curl spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Wavy and curly hair (2a–3b), including fine curls"),
      ("Free From", "Sulphates"), ("Best For", "Defined, frizz-free curls in humid or rainy weather")],
     [("Frizz-free in humidity", "a light barrier helps curls stay defined when the weather turns damp."),
      ("One step instead of three", "replaces a cream, gel and frizz spray in your routine."),
      ("Light on fine curls", "moisture and definition without weighing curls down."),
      ("Diffuse or air-dry", "works however you like to dry your curls.")],
     [("Which curl types does it suit?", "It is made for wavy and curly hair from 2a to 3b, and is especially suited to fine curls."),
      ("Do I need to use heat?", "You can air-dry or diffuse. The barrier is heat-activated, so diffusing with a blow-dryer helps it work at its best, and it includes heat protection."),
      ("How is it different from the original Dream Coat Supernatural Spray?", "The original is for sleek, straight blow-dries and is activated by blow-drying with tension. This version is designed to define and moisturise curls without straightening them.")],
     "done",
     "No exact EAN page found for 5060150185304 (Color Wow prefix). 200ml = Beauty Bay + M&S + Harrods + LF + Sephora UK. Humidity-repelling barrier, defrizz, moisture/elasticity, heat protection, 2a–3b, fine curls, air-dry or diffuse = Beauty Bay; "
     "replaces 2–3 products (creams, gels, frizz sprays), light = M&S. Frizz-free, moisturising, sulphate-free, curly hair = Harrods + Beauty Bay. Glycerin + hydrolysed keratin = Beauty Bay + Harrods INCI. How to use = Beauty Bay only. "
     "Comparison with Supernatural = Beauty Bay pages for both. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Color Wow Dream Coat Supernatural Spray 200ml
item("Haircare", "5060150185274", "Color Wow Dream Coat Supernatural Spray 200ml", CW, "Unisex", "28.49", 2,
     "Hair Styling", "200", "ml", "hair-treatment", GPC["hair-care"], {"product-form": ["Spray"]},
     [CW, "Unisex", "Haircare", "Hair Styling", "Dream Coat", "Anti-Frizz", "Anti-Humidity", "Heat Protection", "Sleek Hair"],
     ("Color Wow Dream Coat Supernatural Spray 200ml – Anti-Frizz",
      "Shop Color Wow Dream Coat Supernatural Spray 200ml, a heat-activated anti-humidity spray for sleek, glossy, frizz-free hair. Free UK delivery over £40."),
     "A heat-activated, anti-humidity spray that gives raincoat-like protection against frizz – for sleek, glossy hair that holds up in the dampest weather.",
     "Color Wow Dream Coat Supernatural Spray 200ml is a unisex anti-frizz treatment spray for all hair types, especially dry, frizz-prone or colour-treated hair, and it is suitable for extensions and keratin-treated hair. "
     "Its polymer technology is activated by the heat of a blow-dry, wrapping each strand in a moisture-wicking barrier that keeps humidity out, so hair stays smooth and sleek even in very humid conditions. "
     "The finish is glossy without weight or greasiness, it includes built-in heat protection, and the effect lasts through several washes – Color Wow suggests reapplying every three to four shampoos. "
     "The formula also includes chamomile and calendula flower extracts, and it is vegan and sulphate-free.",
     [keys(("Heat-activated polymers (polysilicone-29)", "form a humidity-repelling barrier on each strand."),
           ("Glycerin", "a moisturising humectant."),
           ("Chamomile and calendula flower extracts", "botanical extracts in the formula.")),
      how("Shampoo, condition and towel-dry.",
          "Section hair and spray liberally on damp – not wet – hair.",
          "Blow-dry with tension to activate the formula.",
          "Apply other styling products after blow-drying if you like. For best results, reapply every three to four shampoos.")],
     [("Brand", CW), ("Product Name", "Dream Coat Supernatural Spray"), ("Product Type", "Heat-activated anti-humidity spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially dry, frizzy or colour-treated; extension and keratin-safe"),
      ("Free From", "Sulphates"), ("Best For", "Sleek blow-dries that last – rainy days, holidays and humid summers")],
     [("Raincoat for your hair", "a barrier that keeps humidity out so a smooth blow-dry stays smooth."),
      ("Lasts beyond one wash", "the effect carries through several shampoos."),
      ("Glossy, never greasy", "sleek shine without weighing hair down."),
      ("Protects as you style", "built-in heat protection for your blow-dry.")],
     [("Why do I need to blow-dry after spraying?", "The formula is heat-activated: blow-drying with tension seals the humidity-repelling barrier onto each strand."),
      ("Can I use it on extensions or keratin-treated hair?", "Yes. It is suitable for extensions and keratin-treated hair, as well as colour-treated hair."),
      ("Why are my roots greasy?", "Spray it on damp rather than wet or dry hair, and don't overload the roots – using it correctly gives a sleek finish without greasiness.")],
     "done",
     "No exact EAN page found for 5060150185274 (Color Wow prefix; LF also lists a limited-edition bottle). 200ml = Beauty Bay + Harrods + LF + Sephora UK. Heat-activated, humidity-repelling, raincoat-like, anti-frizz, glossy without weight = Beauty Bay; "
     "effective in most humid conditions, moisture-wicking, lasts through washes, sulphate-free, all hair types = Harrods (+ Beauty Bay all hair types, sulphate-free). Extensions/keratin-treated, colour-treated, heat protection, vegan, every 3–4 shampoos = Beauty Bay. "
     "INCI polysilicone-29, glycerin, chamomile, calendula = Beauty Bay + Harrods. How to use = Beauty Bay + Harrods. Greasy-roots FAQ based on Beauty Bay reviews/directions. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"])
write_outputs(OUT)
