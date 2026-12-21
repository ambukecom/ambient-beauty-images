import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
EXT = dict(conc="Extrait De Parfum", concl="Extrait de Parfum", abbr="Extrait")
AD, BAL, BOJ, AV, SDJ = "Auraa Desire", "Baldessarini", "Beauty of Joseon", "Aveda", "Sol de Janeiro"
CONC = "Supplier form column says Eau de Parfum, but the supplier name and all sources say Extrait de Parfum – Extrait used. "
DUPE = "'Inspired by' claims not used. "

# ---------------------------------------------------------------- 1 Auraa Desire Foresight Extrait 100ml
frag(bc="6290360832159", vendor=AD, title="Auraa Desire Foresight Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Mango, Lemon Oil, Ginger, Red Berries"), ("Heart", "Jasmine, Bourbon Geranium, Guatemalan Cardamom"),
          ("Base", "Musk, Amber, Oud, Virginia Cedarwood, Bourbon Vanilla, Indonesian Patchouli")],
     family="Woody · Spicy · Fruity", best_for="Evenings and occasions, autumn and winter",
     hook="A vivid woody spicy scent where juicy mango and ginger glow over cardamom, oud and vanilla.",
     opening="Auraa Desire Foresight Extrait de Parfum 100ml is a unisex woody spicy fragrance from the UAE house Auraa Desire. "
             "It opens bright and tropical, with ripe mango and red berries sharpened by lemon and a warm kick of ginger. "
             "The heart brings a floral-spice contrast as jasmine and geranium meet aromatic cardamom. "
             "Over time it settles into a deep, resinous base where oud and cedarwood are softened by amber, vanilla, patchouli and musk. "
             "As an extrait de parfum, it is a concentrated formula with a rich, lasting presence on the skin.",
     love=[("Fruit with a spark", "a sunny mango opening that turns spicy and warm rather than sweet."),
           ("Depth in the drydown", "oud, amber and vanilla give it a smooth, grown-up finish."),
           ("For anyone", "a unisex scent for lovers of bold, warm fragrances."),
           ("Generous and gift-ready", "a full 100ml bottle of concentrated extrait.")],
     faqs=[("What does Foresight smell like?", "Juicy and fiery at first – mango, berries and ginger – then floral and spicy with jasmine and cardamom, before drying down to warm woods, oud and vanilla."),
           ("Is Foresight too sweet for men?", "No. The fruit is balanced by ginger, cardamom, cedarwood and oud, so it reads warm and spicy rather than sugary, and it suits men and women alike."),
           ("When should I wear it?", "Its warmth and spice suit evenings and cooler months best, while the bright fruity opening makes it feel lively at special occasions.")],
     note=CONC + "Pyramid identical on 5 sources: Oasis (SKU M6290360832159 = EAN match) + ArabicParfums + Orioudh + DubaiPerfumeShop.ie + FilledWithBarakah. "
          "Woody spicy = ArabicParfums only (fruity from opening notes). Unisex = Oasis + ArabicParfums + Orioudh. 'Inspired by SHL God of Fire' on 2 sources – not used in copy.",
     seo_t="Auraa Desire Foresight Extrait de Parfum 100ml – Unisex Woody Spicy",
     seo_d="Shop Auraa Desire Foresight Extrait de Parfum 100ml, a unisex woody spicy scent with mango, ginger, cardamom, oud and vanilla. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Fruity"], fr=["Woody", "Spicy", "Fruity"], pname="Foresight", **EXT)

# ---------------------------------------------------------------- 2 Auraa Desire Molten Oud Extrait 100ml
frag(bc="6290360832128", vendor=AD, title="Auraa Desire Molten Oud Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Pepper, Cardamom, Rosewood"), ("Heart", "Oud, Sandalwood, Vetiver"), ("Base", "Tonka Bean, Vanilla, Amber")],
     family="Oriental · Woody · Spicy", best_for="Evenings and cold-weather wear, autumn and winter",
     hook="A smooth oriental woody scent where peppery spice melts into oud, sandalwood and warm vanilla tonka.",
     opening="Auraa Desire Molten Oud Extrait de Parfum 100ml is a unisex oriental woody fragrance from the UAE house Auraa Desire. "
             "It opens with a dry, warming spark of pepper and cardamom, lifted by soft rosewood. "
             "Oud sits right at the heart, where sandalwood and vetiver keep it smooth and earthy rather than smoky. "
             "That is the 'molten' character of the name: the woods are slowly melted into a sweet, golden base of tonka bean, vanilla and amber, giving a rounded, comforting finish. "
             "As an extrait de parfum, it is a concentrated formula with a rich, long-lasting presence.",
     love=[("Oud made easy", "creamy sandalwood and vanilla soften the oud into something warm and wearable."),
           ("Spice to sweetness", "a peppery start that slowly turns golden and smooth."),
           ("Shared by everyone", "a unisex oud for anyone who loves warm woods."),
           ("Cold-weather comfort", "a cosy, enveloping scent for winter evenings.")],
     faqs=[("Is Molten Oud a strong, smoky oud?", "No. The oud is wrapped in sandalwood, vetiver, tonka and vanilla, so it feels smooth and warm rather than smoky or medicinal."),
           ("What does it smell like once it settles?", "After the peppery, cardamom opening, it dries down to a soft blend of woods, sweet tonka, vanilla and amber."),
           ("Is it a good gift for someone new to oud?", "Yes. Its gentle, sweet-woody style makes it an approachable introduction to oud for men or women.")],
     note=CONC + "Pyramid identical on ArabicParfums + Orioudh (SKU 308360) + FilledWithBarakah. Oriental-woody = ArabicParfums; spicy woody sweet = Orioudh. "
          "EAN 6290360832128 not shown on any web page – identity from name + brand SKU series; please check the box. Unisex = ArabicParfums + Centrepoint (Orioudh text says men) – supplier Unisex kept. " + DUPE,
     seo_t="Auraa Desire Molten Oud Extrait de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Auraa Desire Molten Oud Extrait de Parfum 100ml, a unisex oriental woody scent of pepper, oud, sandalwood and vanilla. Free UK delivery over £40.",
     of=["Oriental", "Woody", "Spicy"], fr=["Oriental", "Woody", "Vanilla"], pname="Molten Oud", **EXT)

# ---------------------------------------------------------------- 3 Auraa Desire Rusty Island Extrait 100ml
frag(bc="6290360832111", vendor=AD, title="Auraa Desire Rusty Island Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Geranium, Saffron, Rose"), ("Heart", "Patchouli, Sandalwood, Cypriol"), ("Base", "Amber, Leather, Oud")],
     family="Woody · Spicy · Leather", best_for="Evenings and special occasions, autumn and winter",
     hook="A dark woody spicy scent where saffron and rose lead into patchouli, leather and oud.",
     opening="Auraa Desire Rusty Island Extrait de Parfum 100ml is a unisex woody spicy fragrance from the UAE house Auraa Desire. "
             "Saffron sets the tone from the first spray, its warm, slightly metallic glow – the 'rusty' of the name – framed by rose and green geranium. "
             "The heart turns earthy and woody, with patchouli, creamy sandalwood and smoky cypriol. "
             "In the drydown, amber, leather and oud give a rich, shadowy finish that feels both exotic and refined. "
             "As an extrait de parfum, it is a concentrated formula with a deep, lasting presence.",
     love=[("Saffron and rose", "a classic Middle Eastern pairing with a warm, spicy edge."),
           ("Leather and oud finish", "a smouldering base for those who like their scents dark."),
           ("Made for evenings", "a statement scent for dinners, events and colder nights."),
           ("For him or her", "unisex, with woods and florals in balance.")],
     faqs=[("What does Rusty Island smell like?", "Spicy saffron and rose at first, then earthy patchouli and woods, finishing with warm amber, leather and oud."),
           ("Is it more of a men's or women's fragrance?", "It is sold as unisex. Its leather and oud base leans warm and dark, while the rose opening gives it a softness many women enjoy too."),
           ("When is the best time to wear it?", "Its depth suits evenings and cooler seasons; on warm days a single spray is plenty.")],
     note="Supplier form 'Parfum'; name + all sources say Extrait de Parfum. Pyramid identical on ArabicParfums + DubaiPerfumeShop.ie (only 2 sources found; agarwood = oud). EAN 6290360832111 confirmed on aio.lv (no notes). "
          "Woody spicy = ArabicParfums; floral woody leathery = DubaiPerfumeShop. Unisex = aio.lv + Centrepoint (ArabicParfums meta says men) – supplier Unisex kept. " + DUPE,
     seo_t="Auraa Desire Rusty Island Extrait de Parfum 100ml – Unisex Woody",
     seo_d="Shop Auraa Desire Rusty Island Extrait de Parfum 100ml, a unisex woody spicy scent of saffron, rose, leather and oud. Free UK delivery over £40.",
     of=["Woody", "Spicy", "Leather"], fr=["Woody", "Spicy", "Rose"], pname="Rusty Island", **EXT)

# ---------------------------------------------------------------- 4 Auraa Desire Smoked Oud Extrait 100ml
frag(bc="6290360832135", vendor=AD, title="Auraa Desire Smoked Oud Extrait de Parfum 100ml", gender="Unisex",
     size="100", price="26.99", qty=5,
     pyr=[("Top", "Bergamot, Oregano, Pepper"), ("Heart", "Amber, Frankincense, Opoponax, Myrrh"),
          ("Base", "Leather, Oud, Patchouli, Sandalwood")],
     family="Oriental · Spicy · Woody", best_for="Evenings and winter occasions",
     hook="A smoky, resinous oriental where frankincense and myrrh curl around leather, oud and sandalwood.",
     opening="Auraa Desire Smoked Oud Extrait de Parfum 100ml is a unisex spicy oriental fragrance from the UAE house Auraa Desire. "
             "It opens with bright bergamot cut by an unusual herbal twist of oregano and a dry crack of pepper. "
             "The heart is where the smoke comes in: frankincense, myrrh and opoponax create an incense-like haze, warmed by amber. "
             "It dries down to a dark, polished base of leather, oud, patchouli and sandalwood, true to the smoked-wood promise of its name. "
             "As an extrait de parfum, it is a concentrated formula with a rich, long-lasting presence.",
     love=[("Incense and smoke", "frankincense and myrrh give a hazy, almost ceremonial warmth."),
           ("A dark, refined finish", "leather and oud for a scent with real character."),
           ("Unexpected opening", "a herbal, peppery start that sets it apart from sweeter ouds."),
           ("A bold gift", "a striking 100ml extrait for anyone who loves resinous, smoky scents.")],
     faqs=[("How smoky is Smoked Oud?", "It has a noticeable incense-like smokiness from frankincense, myrrh and opoponax, balanced by amber and sandalwood so it stays smooth."),
           ("Who will enjoy this fragrance?", "Anyone who likes deep oriental, oud and incense scents. It is unisex, though its leather and smoke will appeal especially to fans of darker fragrances."),
           ("Is it suitable for daytime?", "It is rich and best for evenings and cold weather; for daytime, one light spray is enough.")],
     note=CONC + "Pyramid identical on 4 sources: Superdrug (EAN 6290360832135 match) + Oasis (SKU M6290360832135) + Orioudh + FilledWithBarakah. Oriental = Oasis; spicy oriental = FilledWithBarakah. "
          "Unisex = Superdrug + Oasis (Orioudh says men) – supplier Unisex kept. " + DUPE,
     seo_t="Auraa Desire Smoked Oud Extrait de Parfum 100ml – Unisex Oriental",
     seo_d="Shop Auraa Desire Smoked Oud Extrait de Parfum 100ml, a unisex spicy oriental of frankincense, myrrh, leather and oud. Free UK delivery over £40.",
     of=["Oriental", "Spicy", "Woody"], fr=["Oriental", "Spicy", "Woody"], pname="Smoked Oud", **EXT)

# ---------------------------------------------------------------- 5 Baldessarini Ambré Eau Fraîche EDT 50ml
frag(bc="4011700907007", vendor=BAL, title="Baldessarini Ambré Eau Fraîche Eau de Toilette 50ml", gender="Men",
     size="50", price="24.49", qty=2,
     pyr=[("Top", "Bergamot, Watermelon"), ("Heart", "Apple, Nutmeg, Sage, Violet, Cypress"), ("Base", "Sandalwood, Amber, Oak, Leather")],
     family="Fresh · Woody · Aromatic", best_for="Daytime and the office, spring and summer",
     hook="A fresh woody take on Baldessarini Ambré, with cool watermelon and bergamot over sage, sandalwood and amber.",
     opening="Baldessarini Ambré Eau Fraîche Eau de Toilette 50ml is a men's fresh woody fragrance and the lighter companion to the original woody oriental Baldessarini Ambré. "
             "Inspired by the blue of the sea and a light breeze, it opens with crisp bergamot and juicy watermelon. "
             "The heart is aromatic and green, mixing apple, nutmeg, sage, violet and cypress. "
             "As it dries down, the Ambré signature comes through in sandalwood, amber, oak and a touch of leather, so it stays masculine and polished while feeling airy. "
             "As an eau de toilette, it is a lighter concentration that is easy to wear every day.",
     love=[("Ambré, made fresh", "the warmth of the original, lifted with a breezy, aquatic freshness."),
           ("Everyday easy", "light enough for the office, smart enough for the evening."),
           ("Warm-weather favourite", "cool watermelon and citrus feel right on sunny days."),
           ("A smart gift", "a classic German designer scent in a handy 50ml size.")],
     faqs=[("How is Ambré Eau Fraîche different from the original Ambré?", "The original is a woody oriental; Eau Fraîche is a fresher, lighter woody version with watermelon, bergamot and aromatic sage, keeping the amber and woods in the base."),
           ("Is it a good summer fragrance?", "Yes. Its fresh, slightly aquatic opening makes it well suited to spring and summer days and to the office."),
           ("When was it launched?", "Baldessarini Ambré Eau Fraîche was launched in 2020.")],
     note="EAN 4011700907007 = Galaxus (50ml EDT men). Notes/launch Mar 2020/fresh woody flanker of Ambré = Mäurer & Wirtz (licensee) + makeup.uk (2020). Agreed notes only: M&W 'aromatic accord' (top) + patchouli (base) single-source – left out; "
          "leather = M&W + Galaxus (makeup.uk 'skin'). Family: fresh woody (M&W), aromatic fresh woody (Galaxus), amber fougère (makeup.uk). Men = all sources.",
     seo_t="Baldessarini Ambré Eau Fraîche Eau de Toilette 50ml – Men's Fresh",
     seo_d="Shop Baldessarini Ambré Eau Fraîche 50ml Eau de Toilette for men, a fresh woody scent with bergamot, watermelon, sage and amber. Free UK delivery over £40.",
     of=["Fresh", "Woody", "Aromatic"], fr=["Fresh", "Woody"], pname="Ambré Eau Fraîche",
     conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 6 Beauty of Joseon Glow Deep Serum 30ml
item("Skincare", "8809738312728", "Beauty of Joseon Glow Deep Serum Rice + Arbutin 30ml", BOJ, "Unisex", "21.49", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Face Serum", "Alpha-Arbutin", "Rice", "Brightening", "Korean Skincare"],
     ("Beauty of Joseon Glow Deep Serum Rice + Arbutin 30ml – Brightening",
      "Shop Beauty of Joseon Glow Deep Serum Rice + Arbutin 30ml, a hydrating brightening serum with 2% alpha-arbutin to fade dark spots and even tone."),
     "A lightweight brightening serum with rice bran water and 2% alpha-arbutin for a more even, glowing complexion.",
     "Beauty of Joseon Glow Deep Serum Rice + Arbutin 30ml is a unisex Korean brightening serum made to help fade dark spots and even out skin tone. "
     "Rice bran water – 68% of the formula – hydrates and nourishes with naturally occurring amino acids and minerals, while 2% alpha-arbutin works on the look of pigmentation. "
     "Niacinamide and glycerin complete the formula, leaving skin dewy, hydrated and visibly brighter. "
     "It suits a wide range of skin types and is especially good for dull skin and uneven tone.",
     [keys(("Rice bran water (68%)", "hydrates and nourishes, rich in amino acids and minerals."),
           ("Alpha-arbutin (2%)", "helps visibly fade dark spots and even out skin tone."),
           ("Niacinamide", "a well-loved skincare ingredient included in the formula."),
           ("Glycerin", "a humectant that helps keep skin hydrated.")),
      how("After cleansing and toning, apply a few drops to the face.",
          "Gently pat in until absorbed, then follow with moisturiser.",
          "Use morning and evening, and always finish with sunscreen in the daytime.")],
     [("Brand", BOJ), ("Product Name", "Glow Deep Serum: Rice + Alpha-Arbutin"), ("Product Type", "Brightening face serum"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Most skin types; ideal for dull skin, dark spots and uneven tone"),
      ("Formula", "Cruelty-free"), ("Best For", "Daily morning and evening routines, all year round")],
     [("Targets dark spots", "2% alpha-arbutin helps fade the look of pigmentation over time."),
      ("Glow with hydration", "68% rice bran water leaves skin dewy and comfortable."),
      ("Easy to layer", "a lightweight serum that sits well under moisturiser and sunscreen."),
      ("K-beauty favourite", "a modern Korean skincare serum from Beauty of Joseon.")],
     [("Can I use it morning and night?", "Yes. The brand recommends it morning and evening – just finish with sunscreen during the day, as with any brightening treatment."),
      ("Is it suitable for sensitive skin?", "It suits a wide range of skin types, but if your skin is sensitive, patch test on a small area first."),
      ("Where does it go in my routine?", "Use it after cleansing and toner and before your moisturiser.")],
     "done",
     "EAN 8809738312728 = Space NK (beside SKU). Brightening/dark spots/even tone = brand + LF + Cult + Space NK. 68% rice bran water + 2% alpha-arbutin = LF + Cult + Sephora UK. Niacinamide = Space NK + Cult; glycerin = LF + Space NK. "
     "Wide range of skin types = brand + Space NK. How-to AM+PM with SPF = brand + Sephora UK + LF (Space NK says evening only – brand followed). Cruelty-free = brand + LF. Patch test = brand only (FAQ worded as general advice). "
     "Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Beauty of Joseon Red Bean Pore Mask 140ml
item("Skincare", "8809738316986", "Beauty of Joseon Red Bean Refreshing Pore Mask 140ml", BOJ, "Unisex", "23.49", 5,
     "Face Mask", "140", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     [BOJ, "Unisex", "Skincare", "Face Mask", "Clay Mask", "Wash-Off Mask", "Red Bean", "Pore Care", "Korean Skincare"],
     ("Beauty of Joseon Red Bean Refreshing Pore Mask 140ml – Clay Mask",
      "Shop Beauty of Joseon Red Bean Refreshing Pore Mask 140ml, a creamy wash-off clay mask with red bean and kaolin to refine pores and absorb excess oil."),
     "A cooling, creamy red bean and kaolin clay mask that gently exfoliates and absorbs excess oil for smoother, refreshed-looking pores.",
     "Beauty of Joseon Red Bean Refreshing Pore Mask 140ml is a unisex Korean wash-off clay mask that clarifies without leaving skin tight or dry. "
     "Red bean extract gently exfoliates, while kaolin clay soaks up excess sebum and helps purify pores. "
     "After rinsing, skin feels smoother, brighter and refreshed. "
     "Fragrance-free and designed for oily and combination skin, it is an easy weekly reset for congested areas.",
     [keys(("Red bean extract", "gently exfoliates for smoother-looking skin."),
           ("Kaolin clay", "absorbs excess oil and sebum and helps purify pores.")),
      how("After cleansing, spread an even layer over the face, avoiding the eyes and lips.",
          "Leave for 5–10 minutes.",
          "Gently massage with lukewarm water and rinse off. Use once a week or as needed.")],
     [("Brand", BOJ), ("Product Name", "Red Bean Refreshing Pore Mask"), ("Product Type", "Wash-off clay face mask"),
      ("Size", "140ml"), ("Gender", "Unisex"), ("Skin Type", "Oily and combination skin"), ("Scent", "Fragrance-free"),
      ("Best For", "A weekly pore-care treatment, all year round")],
     [("Clean without dryness", "a non-drying clay formula that leaves skin comfortable."),
      ("Two-in-one care", "absorbs oil and gently exfoliates at the same time."),
      ("Quick routine", "just 5–10 minutes, once a week or when skin needs it."),
      ("Fragrance-free", "no added scent, just a cool, creamy texture.")],
     [("Is it suitable for oily skin?", "Yes. It is designed for oily and combination skin, with kaolin clay to absorb excess sebum."),
      ("How often should I use it?", "Once a week, or whenever your skin feels congested."),
      ("Will it dry out my skin?", "It is formulated as a non-drying clay mask, so skin is left feeling refreshed rather than tight.")],
     "done",
     "SIZE: supplier says 140g, but brand + Lookfantastic + Cult Beauty all sell it as 140ml – title/size use 140ml. EAN 8809738316986 = Space NK (beside SKU). Non-drying wash-off clay mask = brand + Space NK. Exfoliates/absorbs sebum/pores = brand + Space NK + Sephora UK + LF + Cult. "
     "Red bean + kaolin = 2+; 30% red bean (LF only) left out. Oily/combination = brand + Sephora UK. How-to 5–10 min, lukewarm rinse = 2+; weekly = brand + Space NK; damp vs dry skin conflicting – not specified. Fragrance-free = brand + Space NK. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Aveda Botanical Repair Leave-In 100ml
item("Haircare", "0018084019580", "Aveda Botanical Repair Strengthening Leave-In Treatment 100ml", AV, "Unisex", "31.99", 5,
     "Hair Treatment", "100", "ml", "hair-treatment", GPC["hair-care"], {"suitable-for-hair-type": ["Damaged", "Colored"]},
     [AV, "Unisex", "Haircare", "Leave-In Treatment", "Botanical Repair", "Strengthening", "Heat Protection", "Vegan"],
     ("Aveda Botanical Repair Strengthening Leave-In Treatment 100ml",
      "Shop Aveda Botanical Repair Strengthening Leave-In Treatment 100ml. A vegan no-rinse treatment that strengthens hair, with heat protection up to 230°C."),
     "A vegan no-rinse treatment that strengthens damaged hair from the inside out and protects it from heat up to 230°C.",
     "Aveda Botanical Repair Strengthening Leave-In Treatment 100ml is a unisex no-rinse hair treatment that instantly strengthens and repairs hair from the inside out using plant-derived technologies. "
     "It protects against heat styling up to 230°C and against UV, helping prevent further damage, and leaves hair soft, smooth and shiny. "
     "The silicone-free formula suits all hair types and textures, and is especially helpful for damaged, colour-treated or chemically processed hair. "
     "A light floral, herbal Pure-Fume aroma with ylang-ylang, rose and marjoram makes it a pleasure to use.",
     [keys(("Plant oils", "avocado, camellia, sunflower and sacha inchi oils in the formula."),
           ("Kaempferia galanga root extract", "a botanical extract included in the Botanical Repair formula."),
           ("Pure-Fume aroma", "certified organic ylang-ylang, rose and marjoram for a light floral, herbal scent.")),
      how("Apply to damp, towel-dried hair.",
          "Work through the mid-lengths to ends, concentrating on the most damaged areas.",
          "Do not rinse; style as usual. Avoid contact with the eyes.")],
     [("Brand", AV), ("Product Name", "Botanical Repair Strengthening Leave-In Treatment"), ("Product Type", "No-rinse strengthening hair treatment"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures; ideal for damaged, colour-treated or chemically treated hair"),
      ("Formula", "Vegan, cruelty-free, silicone-free"), ("Best For", "Daily use before heat styling, all year round")],
     [("Strength without rinsing", "a simple leave-in step that strengthens hair from within."),
      ("Heat and UV protection", "shields hair from styling heat up to 230°C and from UV."),
      ("Soft, shiny results", "leaves hair smoother, softer and glossier."),
      ("Vegan and silicone-free", "Aveda's plant-powered approach in a 100ml bottle.")],
     [("Is it safe for colour-treated hair?", "Yes. It is suitable for colour-treated and chemically processed hair, and is designed especially for damaged hair."),
      ("Does it protect from heat styling?", "Yes. It offers heat protection up to 230°C, so apply it before blow-drying or using hot tools."),
      ("Do I rinse it out?", "No. It is a leave-in treatment – apply to damp, towel-dried hair and style as usual.")],
     "done",
     "EAN 0018084019580 = Next ingredients PDF (AG6138, 100ml). Strengthens/repairs inside out, plant-derived = Aveda UK + Aveda US + JL. Heat protection 230°C = Aveda UK + US + JL + LF; UV = Aveda US + LF. Soft/smooth/shiny = 2+. "
     "Plant oils + Kaempferia in ingredient lists (roles not stated – none claimed). Silicone-free = JL + Aveda UK. All hair types; damaged/colour/chemically treated = 2+. How-to + avoid eyes = 2+. Aroma = 2+. Vegan + cruelty-free = 2+. "
     "Naturally derived % differs (98% UK vs 99% US/JL) – not used. Consumer-study claims brand-only – not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Aveda Brilliant Medium Hold Hair Spray 250ml
item("Haircare", "0018084811146", "Aveda Brilliant Medium Hold Hair Spray 250ml", AV, "Unisex", "28.49", 5,
     "Hair Spray", "250", "ml", "hair-spray", GPC["hair-care"], {"product-form": ["Spray"]},
     [AV, "Unisex", "Haircare", "Hair Spray", "Brilliant", "Medium Hold", "Humidity Resistant", "Vegan"],
     ("Aveda Brilliant Medium Hold Hair Spray 250ml – Humidity Resistant",
      "Shop Aveda Brilliant Medium Hold Hair Spray 250ml, a vegan non-aerosol hair spray that defies humidity and adds shine with a long-lasting medium hold."),
     "A non-aerosol medium hold hair spray that fights humidity and leaves styles shiny and defined.",
     "Aveda Brilliant Medium Hold Hair Spray 250ml is a unisex non-aerosol pump hair spray that gives a flexible, long-lasting medium hold. "
     "It helps styles stand up to humidity while adding brilliant shine and definition, so hair looks finished without feeling stiff. "
     "Black tea, certified organic camomile, calendula and aloe are part of the formula, and it suits all hair types, especially textured or treated hair. "
     "The bottle is made with a minimum of 80% post-consumer recycled plastic.",
     [keys(("Black tea", "part of the Brilliant formula."),
           ("Certified organic camomile and calendula", "botanical extracts in the formula."),
           ("Aloe", "a plant ingredient included in the formula.")),
      how("Pump to dispense.",
          "Hold 25–30cm from dry hair and spray to shape, finish or maintain your style.",
          "If the nozzle clogs, run it under hot water.")],
     [("Brand", AV), ("Product Name", "Brilliant Medium Hold Hair Spray"), ("Product Type", "Non-aerosol medium hold hair spray"),
      ("Volume", "250ml / 8.5 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types, especially textured or treated hair"),
      ("Formula", "Vegan, cruelty-free"), ("Best For", "Finishing everyday styles, especially in humid weather")],
     [("Humidity-proof styles", "helps your look hold up on damp, drizzly days."),
      ("Shine and definition", "a glossy finish that brings out texture."),
      ("Non-aerosol pump", "a fine, controlled spray without the aerosol."),
      ("Thoughtful packaging", "a bottle made with at least 80% post-consumer recycled plastic.")],
     [("Is it a strong hold hair spray?", "It gives a medium, long-lasting hold – firm enough to keep a style in place while letting hair move."),
      ("Is it an aerosol?", "No. It is a non-aerosol pump spray: pump to dispense and spray from 25–30cm away."),
      ("Will it work on curly or coloured hair?", "Yes. It suits all hair types and is especially recommended for textured or treated hair.")],
     "done",
     "Medium hold non-aerosol pump = Aveda US + Aveda UK + LF. Humidity/shine/definition/long-lasting = Aveda UK + US + Sephora UK + JL. Black tea, organic camomile, calendula, aloe = 2+ (roles not stated – none claimed). "
     "All hair types + textured/treated = 2+. How-to 25–30cm on dry hair, hot water for nozzle = 2+. Vegan + cruelty-free = 2+. 80% PCR bottle = Aveda UK + US. "
     "EAN 0018084811146 not found on any web page (name/size match only) – please check the box. JL how-to copy looks wrong – ignored. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Sol de Janeiro Cheirosa '39 Mist 240ml
item("Bath & Body", "0810196842274", "Sol de Janeiro Cheirosa '39 Hair & Body Perfume Mist 240ml", SDJ, "Unisex", "38.49", 5,
     "Body Mist", "240", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Gourmand"], "fragrance": ["Vanilla", "Sandalwood"]},
     [SDJ, "Unisex", "Bath & Body", "Body Mist", "Hair Mist", "Cheirosa 39", "Gourmand", "Coconut", "Vegan"],
     ("Sol de Janeiro Cheirosa '39 Hair & Body Perfume Mist 240ml – Gourmand",
      "Shop Sol de Janeiro Cheirosa '39 Hair & Body Perfume Mist 240ml, a beachy gourmand of coconut cream, toasted vanilla, orchid and warm praline."),
     "A beachy gourmand mist where coconut cream and tropical orchid melt into toasted vanilla and warm praline.",
     "Sol de Janeiro Cheirosa '39 Hair & Body Perfume Mist 240ml is a unisex all-over perfume mist in Cheirosa '39, the brand's beachy gourmand scent. "
     "Named after 1939 and Carmen Miranda's famous fruit headpiece, it opens with creamy coconut, then softens into toasted vanilla and tropical orchid. "
     "The drydown is warm and indulgent, with creamy sandalwood and praline lingering like a sun-warmed treat. "
     "Light enough to spritz from head to toe, it is vegan and cruelty-free, and the 240ml bottle is made for generous everyday use.",
     [("Fragrance Notes", kd([("Top", "Coconut Cream"), ("Heart", "Toasted Vanilla, Tropical Orchid"), ("Base", "Creamy Sandalwood, Warm Praline")])),
      how("Spritz from head to toe – wrists, neck and chest – whenever you like.",
          "Reapply through the day for a refresh.")],
     [("Brand", SDJ), ("Product Name", "Cheirosa '39 Hair & Body Perfume Mist"), ("Product Type", "Hair and body perfume mist"),
      ("Volume", "240ml / 8.1 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Warm gourmand"),
      ("Formula", "Vegan, cruelty-free"), ("Best For", "Everyday wear and holidays, all year round")],
     [("Holiday in a bottle", "creamy coconut and vanilla for a beachy, sun-kissed mood."),
      ("Sweet but not sugary", "sandalwood keeps the praline warm and smooth."),
      ("Big-bottle value", "240ml for spritzing freely, day after day."),
      ("Vegan and cruelty-free", "a feel-good formula from Sol de Janeiro.")],
     [("What does Cheirosa '39 smell like?", "Like a beach day dessert: creamy coconut first, then toasted vanilla and orchid, finishing on warm praline and sandalwood."),
      ("Where does the name come from?", "Cheirosa '39 nods to 1939 and Carmen Miranda's iconic fruit headpiece."),
      ("How is a perfume mist different from a perfume?", "A mist is lighter than an eau de parfum, so you can spray it more generously and top it up during the day.")],
     "done",
     "Scent = 'The Beachy Gourmand'; notes identical on brand + Sephora UK + Harrods + Ulta. Gourmand = brand (warm) + Ulta (tropical) + Sephora US. 240ml = brand + Sephora UK + Harrods. Vegan + cruelty-free = brand + Sephora + Ulta. "
     "1939/Carmen Miranda = Sephora + Harrods. How-to (head to toe / wrists, neck, chest) = Sephora US/UK + Ulta. 'Hair & Body' name = Sephora UK/US + Ulta; no hair-safe claim made. "
     "EAN 0810196842274 not found on any web page – please check the box. 'Limited edition' conflicting – not used. Gender Unisex = supplier (sources give none).")

write_outputs()
