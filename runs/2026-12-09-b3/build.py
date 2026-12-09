import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks, specs,
         love, faqs, status, note):
    add(cat_name="Bath & Body", bc=bc, title=title, vendor=vendor, type="Bath & Body", gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def notes(*tiers): return ("Fragrance Notes", kd(list(tiers)))
def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
MB = "Molton Brown"
V300 = "300ml / 10.1 fl oz"
LOTION = ("body-lotion", GPC["skin-care"], {"age-group": ["Adults"]})
MB_NOTE = " Molton Brown site pages could not be read this run; facts from retailers."

# 1 Medicube Red Acne Body Wash 2.0
item("8800289469077", "Medicube Red Acne Body Wash 2.0 400ml", "Medicube", "Unisex", "26.99", 5,
     "Shower Gel", "400", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     ["Medicube", "Unisex", "Bath & Body", "Body Wash", "Shower Gel", "Salicylic Acid", "Acne-Prone Skin", "Korean Skincare"],
     ("Medicube Red Acne Body Wash 2.0 400ml – Salicylic Acid Shower Gel",
      "Shop Medicube Red Acne Body Wash 2.0 400ml. A foaming body cleanser with salicylic acid and niacinamide for breakout-prone backs and chests."),
     "A clarifying daily body wash for breakout-prone skin, with salicylic acid, niacinamide and hyaluronic acid.",
     "Medicube Red Acne Body Wash 2.0 400ml is a unisex foaming body cleanser from the Korean skincare brand Medicube, made for acne-prone skin on the back, chest, shoulders and buttocks. "
     "Salicylic acid (BHA) works with an exfoliating acid to clear away dead skin and excess oil that can block pores, while niacinamide helps calm the look of redness. "
     "Hyaluronic acid, glycerin and panthenol keep the skin feeling comfortable rather than stripped, so it is gentle enough to become part of your everyday shower.",
     [keys(("Salicylic acid (BHA)", "exfoliates inside the pore to help clear dead skin and excess sebum"),
           ("Niacinamide", "helps soothe the look of redness and refine uneven-looking skin"),
           ("Hyaluronic acid, glycerin and panthenol", "help skin hold on to moisture after cleansing")),
      how("Squeeze a small amount onto wet hands or a shower puff and work into a lather.",
          "Massage over the body, focusing on breakout-prone areas such as the back and chest, then rinse well.",
          "Use daily. Body only – not for the face. Avoid the eyes, do not use on broken or irritated skin, and stop if irritation occurs.")],
     [("Brand", "Medicube"), ("Product Name", "Red Acne Body Wash 2.0"), ("Product Type", "Foaming body wash for acne-prone skin"),
      ("Volume", "400ml / 13.5 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Oily, congested and acne-prone body skin"),
      ("Best For", "Daily showers; back, chest and shoulders")],
     [("Targets body breakouts", "a body wash made for the spots you get on your back and chest, not just a regular shower gel."),
      ("Exfoliates as you wash", "salicylic acid gets to work while you shower, so clearer-feeling skin fits into your routine."),
      ("Doesn't leave skin tight", "hydrating hyaluronic acid and panthenol balance the cleansing."),
      ("Big 400ml bottle", "plenty for daily use by the whole household.")],
     [("Can I use it on my face?", "No. It is designed for the body – back, chest, shoulders and buttocks. Use a facial cleanser such as Medicube's Red range for your face."),
      ("Is it suitable for sensitive skin?", "Several retailers describe it as suitable for sensitive skin, but it contains exfoliating acids and fragrance, so start slowly, avoid broken skin and stop if irritation occurs."),
      ("Does it have a scent?", "Yes, it has a soft, clean, soap-like scent, so it isn't fragrance-free.")],
     "needs-review",
     "needs-review: check box version – EAN 8800289469077 = 'Red Acne Body Wash 2.0 400g' at seoul4pm + HKTVmall, but peacockwholesale lists the same EAN as '3.0'; two different 2.0 ingredient lists exist, so copy uses only common actives (salicylic acid, niacinamide, hyaluronic acid, glycerin, panthenol). Most retailers say 400g, supplier + Empress/Cosmetify 400ml. Directions/body-only/cautions: Dodoskin, wcosmetics, Gold Apple, Empress. Contains fragrance. Unisex.")

# 2 Medicube Red Clear Cica Body Mist
item("8809517413936", "Medicube Red Clear Cica Body Mist 200ml", "Medicube", "Unisex", "24.99", 5,
     "Body Mist", "200", "ml", "acne-treatment", GPC["skin-care"], {},
     ["Medicube", "Unisex", "Bath & Body", "Body Mist", "Body Acne Spray", "Cica", "Acne-Prone Skin", "Korean Skincare"],
     ("Medicube Red Clear Cica Body Mist 200ml – Body Acne Spray",
      "Shop Medicube Red Clear Cica Body Mist 200ml, a leave-on spray for back and chest breakouts with 1% cica, AHA, BHA and niacinamide. Free UK delivery."),
     "A leave-on body spray for back and chest breakouts, with 1% cica, salicylic acid and niacinamide.",
     "Medicube Red Clear Cica Body Mist 200ml is a unisex leave-on treatment spray for acne-prone body skin – not a fragrance mist, but a quick way to care for the places that are hard to reach with a cream. "
     "A blend of AHA, BHA and PHA helps unclog pores and smooth rough texture, while 1% Super Cica (centella asiatica), tea tree, allantoin and panthenol help soothe skin that looks red and irritated. "
     "One spray after your shower covers the back, chest and shoulders evenly, and Medicube says it also helps prevent razor bumps.",
     [keys(("1% Super Cica (centella asiatica)", "helps calm the look of redness and irritation"),
           ("Salicylic acid, glycolic acid and gluconolactone", "gently exfoliate to help keep pores clear and skin smooth"),
           ("Niacinamide, tea tree and urea", "help refine uneven-looking skin and keep it comfortable"),
           ("Allantoin, panthenol and glycerin", "soothe and hydrate")),
      how("After showering, pat skin dry and shake the bottle.",
          "Hold 15–20cm away and spray evenly over the back, chest or shoulders; let it absorb.",
          "Use daily. Avoid the eyes and broken skin; patch test first and stop if irritation occurs.")],
     [("Brand", "Medicube"), ("Product Name", "Red Clear Cica Body Mist"), ("Product Type", "Leave-on body treatment spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Skin Type", "Acne-prone and sensitive body skin"),
      ("Best For", "Back and chest breakouts; after showering or shaving")],
     [("Reaches your back", "a fine spray gets to the spots you can't easily reach with a cream."),
      ("Treat and soothe in one step", "exfoliating acids and calming cica work together."),
      ("Quick to dry", "spray, let it absorb and get dressed – no rubbing in."),
      ("Pairs with the body wash", "works neatly after Medicube's Red Acne Body Wash.")],
     [("Is this a perfume body mist?", "No. It is a skincare treatment spray for breakout-prone body skin. It does contain a light fragrance, but it is not designed to scent the skin."),
      ("Can I use it after shaving?", "Medicube says it helps prevent razor bumps. Wait until the skin has settled and avoid any cuts or broken skin, as it contains exfoliating acids."),
      ("How often should I use it?", "Once a day after your shower is the usual routine. If your skin feels sensitive, use it less often to start with.")],
     "needs-review",
     "needs-review: EAN 8809517413936 matched on one source only (eBay UPC listing, 6.76 fl oz) – Sukoshi/Notino pages timed out. Product facts from 2+ sources: Lyko, Feel22, Aster pharmacy, ShopStarBeauty (200ml, 1% Super Cica, AHA/BHA/PHA, niacinamide, tea tree, urea, allantoin, panthenol; after shower, shake, 15–20cm; razor bumps). Not a fragrance mist – category Acne Treatments & Kits. Contains alcohol + fragrance (Feel22 INCI). Unisex.")

# 3 Missoni Parfum Pour Homme Deodorant Stick
item("8011003838523", "Missoni Parfum Pour Homme Deodorant Stick 75ml", "Missoni", "Men", "28.49", 5,
     "Deodorant Stick", "75", "ml", "deodorant", GPC["personal-care"], {},
     ["Missoni", "Men", "Bath & Body", "Deodorant", "Deodorant Stick", "Parfum Pour Homme", "Aromatic Fougere"],
     ("Missoni Parfum Pour Homme Deodorant Stick 75ml – Men's Aromatic",
      "Shop Missoni Parfum Pour Homme Deodorant Stick 75ml for men. Fresh citrus and lavender over ginger and warm woods, in a smooth twist-up stick."),
     "Sunny Mediterranean freshness in a stick – zesty grapefruit and lemon, warm ginger and a smooth sandalwood finish.",
     "Missoni Parfum Pour Homme Deodorant Stick 75ml is a men's deodorant stick scented with Missoni Parfum Pour Homme, the Italian fashion house's aromatic woody fougère. "
     "It opens bright and breezy with lemon, grapefruit and lavender, then warms up through a heart of ginger and jasmine. "
     "Patchouli, sandalwood, birch and musk give the dry-down a relaxed, polished depth, so the stick keeps you fresh while leaving a gentle trace of the fragrance.",
     [notes(("Top", "Lemon, Grapefruit, Lavender"), ("Heart", "Ginger, Jasmine"), ("Base", "Patchouli, Sandalwood, Birch, Musk")),
      how("Twist up a small amount and sweep evenly over clean, dry underarms.",
          "Let it set for a few seconds before dressing; reapply as needed and after showering.",
          "For external use only. Keep out of reach of children.")],
     [("Brand", "Missoni"), ("Product Name", "Parfum Pour Homme Deodorant Stick"), ("Product Type", "Deodorant stick (not an antiperspirant)"),
      ("Volume", "75ml / 2.5 fl oz"), ("Gender", "Men"), ("Fragrance Family", "Aromatic · Fougère · Woody"),
      ("Best For", "Everyday wear; spring and summer")],
     [("Layer your signature scent", "wear it under Missoni Parfum Pour Homme Eau de Parfum for a scent that stays consistent all day."),
      ("Clean, easy application", "a solid twist-up stick with no spray cloud – ideal for the gym bag or travel."),
      ("Fresh without being sporty", "citrus and lavender feel smart and grown-up rather than generic."),
      ("A thoughtful add-on gift", "a natural partner for anyone who already loves the fragrance.")],
     [("What does Missoni Parfum Pour Homme smell like?", "Like a bright Mediterranean morning: zesty citrus and lavender first, a warm hint of ginger, then soft, smooth woods and musk."),
      ("Does it stop sweating?", "No – it is a deodorant, not an antiperspirant. It keeps you smelling fresh rather than blocking sweat."),
      ("Is it the same scent as the Missoni Eau de Toilette?", "No. It carries Missoni Parfum Pour Homme, the men's fragrance – not the women's Missoni Eau de Parfum or Missoni Wave.")],
     "done",
     "EAN 8011003838523 matched: Superdrug + Shop-Apotheke.at (Missoni Deo-Stick Herrenparfum 75ml). Deodorant, not antiperspirant (both); alcohol-free not claimed (not stated). Directions/cautions Superdrug. Notes agreed by Escentual + Macy's (apple, oak, Mediterranean herbs single-source, left out); top notes also Shop-Apotheke. Fougère aromatic woody (Macy's, Escentual). Men.")

# 4 Black Peppercorn Body Lotion
item("5030805003024", "Molton Brown Black Peppercorn Body Lotion 300ml", MB, "Men", "30.99", 5,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Men", "Bath & Body", "Body Lotion", "Black Peppercorn", "Spicy Woody", "Moisturising"],
     ("Molton Brown Black Peppercorn Body Lotion 300ml – Men's Spicy Woody",
      "Shop Molton Brown Black Peppercorn Body Lotion 300ml for men. A moisturising lotion with shea butter and a bold black pepper, coriander and vetiver scent."),
     "A bold, spicy-woody body lotion – crackling black pepper, fresh coriander and earthy vetiver.",
     "Molton Brown Black Peppercorn Body Lotion 300ml is a men's moisturising body lotion carrying one of the brand's most energising scents. "
     "Coriander gives it a fresh, green lift, black pepper brings the spicy kick the name promises, and vetiver settles it into a dry, earthy, woody finish that lingers softly on the skin. "
     "Shea butter, glycerin and hyaluronic acid leave skin feeling smooth and comfortable, so it is as practical after a morning shower as it is before a night out.",
     [notes(("Key notes", "Black Pepper, Coriander, Vetiver")),
      keys(("Shea butter", "softens and nourishes"), ("Glycerin and sodium hyaluronate", "help keep skin hydrated"),
           ("Black pepper fruit oil", "part of the signature spicy scent")),
      how("Massage into clean, dry skin after bathing or showering until absorbed.",
          "Pair with the matching black pepper Bath & Shower Gel to layer the scent.")],
     [("Brand", MB), ("Product Name", "Black Peppercorn Body Lotion"), ("Product Type", "Moisturising body lotion"),
      ("Volume", V300), ("Gender", "Men"), ("Fragrance Family", "Spicy · Woody"),
      ("Best For", "Daily moisturising; autumn and winter")],
     [("A wake-up call for the senses", "the peppery scent feels instantly energising when you step out of the shower."),
      ("Moisture without fuss", "a simple step that leaves skin smooth rather than greasy."),
      ("Scent that layers", "builds on the matching gel for a longer-lasting peppery trail."),
      ("A classic Molton Brown gift", "the recognisable bottle makes it an easy present for him.")],
     [("Is this the same as Molton Brown Re-charge Black Pepper?", "Molton Brown now sells this scent line as Re-charge Black Pepper. This bottle is labelled Black Peppercorn, the earlier name, with the same black pepper, coriander and vetiver character."),
      ("Is it too strongly scented for everyday use?", "The scent is noticeable when you apply it, then softens to a gentle spicy-woody trace – easy to wear daily or under an aftershave."),
      ("Can women use it?", "Yes. It sits in Molton Brown's men's range, but anyone who likes spicy, woody scents can enjoy it.")],
     "needs-review",
     "needs-review: EAN 5030805003024 not matched online (Superdrug marketplace shows 0008080043603 = likely US code); supplier stockfile ties 5030805003024 to this name. Molton Brown now sells it as 'Re-charge Black Pepper Body Lotion 300ml' (men's). Notes black pepper/coriander/vetiver: Molton Brown + John Lewis + Superdrug (oakmoss MB only; 'Madagascan' origin left out). Shea, glycerin, sodium hyaluronate: MB + LookFantastic. Spicy (John Lewis) / woody (MB). Men (MB + John Lewis men's sections)." + " Molton Brown site read for name/notes.")

# 5 Blissful Templetree Body Lotion
item("0008080149992", "Molton Brown Blissful Templetree Body Lotion 300ml", MB, "Unisex", "31.99", 5,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Unisex", "Bath & Body", "Body Lotion", "Blissful Templetree", "Floral", "Moisturising"],
     ("Molton Brown Blissful Templetree Body Lotion 300ml – Floral",
      "Shop Molton Brown Blissful Templetree Body Lotion 300ml. A softening body lotion with shea butter and a warm orange, jasmine and patchouli scent."),
     "A warm, sunny floral lotion – sweet orange and jasmine softened by earthy patchouli.",
     "Molton Brown Blissful Templetree Body Lotion 300ml is a unisex body lotion named after the templetree, a common name for the fragrant frangipani. "
     "Sweet orange gives it a bright, cheerful opening, jasmine brings a soft floral heart, and patchouli adds a warm, slightly earthy depth that keeps the sweetness grounded. "
     "Shea butter, glycerin and hyaluronic acid help lock in moisture after bathing, leaving skin feeling soft with a delicate scent.",
     [notes(("Key notes", "Orange, Jasmine, Patchouli")),
      keys(("Shea butter and carnauba wax", "soften skin and help seal in moisture"),
           ("Glycerin and sodium hyaluronate", "help keep skin hydrated")),
      how("After a bath or shower, massage into clean, dry skin until absorbed.",
          "Layer with the Blissful Templetree Bath & Shower Gel for a longer-lasting scent.")],
     [("Brand", MB), ("Product Name", "Blissful Templetree Body Lotion"), ("Product Type", "Moisturising body lotion"),
      ("Volume", V300), ("Gender", "Unisex"), ("Fragrance Family", "Floral · Amber"),
      ("Best For", "After-bath pampering; spring and summer")],
     [("Holiday mood in a bottle", "the sunny orange and jasmine scent feels like a warm evening abroad."),
      ("Soft, comfortable skin", "shea butter and hyaluronic acid keep dry-feeling skin smooth."),
      ("Gentle scent", "a light veil of fragrance that won't compete with your perfume."),
      ("Gift-ready", "a beautiful choice for anyone who loves floral bodycare.")],
     [("What does Blissful Templetree smell like?", "Sweet and sunny: juicy orange first, then a soft jasmine bloom, warmed with a hint of earthy patchouli."),
      ("Is it suitable for dry skin?", "Yes – shea butter, glycerin and hyaluronic acid help moisturise and lock in hydration after bathing; retailers list it for all skin types."),
      ("Is it still available?", "Molton Brown currently lists this lotion in its outlet, so stock may be limited – a good one to buy while you can.")],
     "needs-review",
     "needs-review: EAN 0008080149992 not matched online; Molton Brown lists it as 'OUTLET' (likely being phased out); LookFantastic sold out. Only orange/jasmine/patchouli agreed (MB cached page + LookFantastic; full pyramid single-source). Family conflict: floral (MB) vs ambery (LookFantastic). INCI shea, carnauba, glycerin, sodium hyaluronate (LookFantastic). Gender not stated by sources – supplier Unisex kept. Templetree = frangipani-like temple tree (general).")

# 6 Blue Maquis Hand Lotion
item("5030805003840", "Molton Brown Blue Maquis Hand Lotion 300ml", MB, "Unisex", "26.49", 5,
     "Hand Cream", "300", "ml", "hand-cream", GPC["skin-care"], {},  # hand cream: no age-group attribute
     [MB, "Unisex", "Bath & Body", "Hand Lotion", "Hand Care", "Blue Maquis", "Aromatic"],
     ("Molton Brown Blue Maquis Hand Lotion 300ml – Aromatic Hand Care",
      "Shop Molton Brown Blue Maquis Hand Lotion 300ml. A nourishing hand lotion with shea butter and an aromatic, herbal Mediterranean scent. Free UK delivery."),
     "A herbal, Mediterranean-inspired hand lotion that softens dry-feeling hands with shea butter.",
     "Molton Brown Blue Maquis Hand Lotion 300ml is a unisex hand lotion named after the maquis – the wild, herb-covered scrubland of the Mediterranean coast. "
     "Its scent is aromatic and herbaceous rather than sweet, giving a fresh, outdoorsy feel each time you apply it. "
     "Shea butter and glycerin nourish and soften hands that feel dry from washing, and the generous pump bottle is made to sit by the sink alongside the matching hand wash.",
     [keys(("Shea butter", "nourishes and softens dry-feeling hands"), ("Glycerin", "helps keep skin hydrated")),
      how("Pump a small amount into your palms and massage into clean, dry hands as often as you like.",
          "Use after the Blue Maquis Hand Wash for a matching scent.")],
     [("Brand", MB), ("Product Name", "Blue Maquis Hand Lotion"), ("Product Type", "Nourishing hand lotion (pump)"),
      ("Volume", V300), ("Gender", "Unisex"), ("Fragrance Family", "Aromatic · Herbal"),
      ("Best For", "Kitchen and bathroom sinks; all year round")],
     [("A touch of the Mediterranean", "a herbal, outdoorsy scent that feels fresh rather than flowery."),
      ("Soft hands after washing", "shea butter replenishes hands that dry out with frequent washing."),
      ("Big pump bottle", "300ml lasts and looks smart by any sink."),
      ("Perfect duo", "pair it with the Blue Maquis Hand Wash as a stylish housewarming gift.")],
     [("What does Blue Maquis smell like?", "Fresh, green and herbal – inspired by wild Mediterranean hillsides rather than sweet florals."),
      ("Is it greasy?", "It is a lotion rather than a thick cream, so it softens hands without leaving them heavy – handy when you need to get straight back to things."),
      ("Is it suitable for men and women?", "Yes – the aromatic scent is unisex, which makes it a good choice for a shared bathroom.")],
     "needs-review",
     "needs-review: EAN 5030805003840 not matched online; no standalone listing on moltonbrown.co.uk (sold in the Blue Maquis Hand Care Collection duo – LookFantastic, Sephora UK/Feelunique; single at Cosmetify). Notes conflict (duo copy: herbs, lavender, labdanum vs MB hand wash: pine, ginger, oakmoss) – no notes list, scent kept general. Shea + glycerin: LookFantastic + Sephora INCI. Unisex.")

# 7 Blue Maquis Hand Wash
item("5030805003826", "Molton Brown Blue Maquis Hand Wash 300ml", MB, "Unisex", "28.99", 5,
     "Hand Wash", "300", "ml", "hand-soap", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Liquid"]},
     [MB, "Unisex", "Bath & Body", "Hand Wash", "Liquid Soap", "Blue Maquis", "Aromatic"],
     ("Molton Brown Blue Maquis Hand Wash 300ml – Aromatic Liquid Hand Wash",
      "Shop Molton Brown Blue Maquis Fine Liquid Hand Wash 300ml. A rich-lathering hand wash with an aromatic pine, ginger and oakmoss scent. Free UK delivery."),
     "An aromatic hand wash with a woody, wild-herb character – pine, warm ginger and mossy depth.",
     "Molton Brown Blue Maquis Hand Wash 300ml is a unisex fine liquid hand wash inspired by the wild maquis scrubland of the Mediterranean. "
     "Its scent starts fresh and resinous with pine, picks up warmth from a spicy touch of ginger, and settles into the earthy, mossy depth of oakmoss – more forest walk than flower garden. "
     "The gentle formula works into a rich lather that rinses away everyday dirt and leaves hands feeling fresh.",
     [notes(("Key notes", "Pine, Ginger, Oakmoss")),
      how("Apply a pump to wet hands and work into a lather.", "Rinse thoroughly and dry. Follow with the Blue Maquis Hand Lotion.")],
     [("Brand", MB), ("Product Name", "Blue Maquis Fine Liquid Hand Wash"), ("Product Type", "Liquid hand wash (pump)"),
      ("Volume", V300), ("Gender", "Unisex"), ("Fragrance Family", "Aromatic · Woody"),
      ("Best For", "Guest bathrooms and kitchens; autumn and winter")],
     [("Turns hand washing into a moment", "the woody, herbal scent fills the room with every pump."),
      ("Rich, gentle lather", "cleanses well without feeling harsh on everyday hands."),
      ("Looks the part", "the classic Molton Brown bottle lifts any basin."),
      ("Easy host gift", "pair it with the matching hand lotion for a ready-made present.")],
     [("What does Blue Maquis Hand Wash smell like?", "Like a walk through wild coastal hills – fresh pine, a warm spark of ginger and a deep, mossy finish."),
      ("Is it suitable for everyday use?", "Yes, it is a gentle hand wash designed for frequent use; follow with a hand lotion if your hands tend to feel dry."),
      ("Is it unisex?", "Yes – the aromatic, woody scent suits any bathroom and anyone in the household.")],
     "needs-review",
     "needs-review: EAN 5030805003826 not matched online (Luxuriouslook SKU 008080151803 = likely US code); sold on moltonbrown.co.uk as 'Blue Maquis Fine Liquid Hand Wash 300ml' (£25). Notes pine/ginger/oakmoss: Molton Brown hand-wash category listing + Luxuriouslook ('Corsican' origin left out; rosemary single source). Duo-set retailers describe herbs/lavender/labdanum instead – conflict noted. Lather/cleansing: Cosmetify + Luxuriouslook; directions LookFantastic + Luxuriouslook. Unisex.")

# 8 Bluebell & Wild Strawberry
item("5030805018486", "Molton Brown Bluebell & Wild Strawberry Bath & Shower Gel 300ml", MB, "Unisex", "28.99", 2,
     "Bath & Shower Gel", "300", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [MB, "Unisex", "Bath & Body", "Shower Gel", "Bath & Shower Gel", "Bluebell & Wild Strawberry", "Floral Fruity", "Vegan"],
     ("Molton Brown Bluebell & Wild Strawberry Bath & Shower Gel 300ml",
      "Shop Molton Brown Bluebell & Wild Strawberry Bath & Shower Gel 300ml. A vegan floral-fruity gel with wild strawberry, bluebell and soft driftwood notes."),
     "Spring woodland in a bottle – juicy wild strawberry, dewy bluebell and soft driftwood.",
     "Molton Brown Bluebell & Wild Strawberry Bath & Shower Gel 300ml is a unisex bath and shower gel from Molton Brown's 2025 fragrance, created by perfumer Véronique Nyberg to capture fresh spring woodland air. "
     "It opens with zingy wild strawberry and bergamot sharpened by green galbanum, then blooms into a dewy bluebell accord with violet leaf and tuberose. "
     "Driftwood, ambergris and sandalwood give the finish a soft, airy warmth, and the gel lathers into a velvety foam in the bath or shower.",
     [notes(("Top", "Wild Strawberry, Bergamot, Galbanum"), ("Heart", "Bluebell Accord, Violet Leaf, Tuberose"),
            ("Base", "Driftwood, Ambergris, Sandalwood")),
      how("Add a generous squeeze under running bath water, or massage onto damp skin in the shower.",
          "Rinse well. Follow with the matching Bluebell & Wild Strawberry Body Lotion.")],
     [("Brand", MB), ("Product Name", "Bluebell & Wild Strawberry Bath & Shower Gel"), ("Product Type", "Bath & shower gel"),
      ("Volume", V300), ("Gender", "Unisex"), ("Fragrance Family", "Floral · Fruity"),
      ("Best For", "Uplifting morning showers; spring and summer")],
     [("A breath of spring", "the fresh, fruity woodland scent brightens even a grey morning."),
      ("Bath or shower", "use it under running water for bubbles or as a lathering shower gel."),
      ("Thoughtfully made", "vegan, paraben-free and made in England."),
      ("A gift that feels new", "one of Molton Brown's newer scents – a lovely surprise for a fan of the brand.")],
     [("What does Bluebell & Wild Strawberry smell like?", "Like a spring walk through a bluebell wood: sweet, sun-ripened strawberries, a cool, dewy floral heart and a soft, sandy driftwood finish."),
      ("Is it very sweet?", "Not overly – the strawberry is juicy rather than sugary, balanced by green galbanum and airy woods."),
      ("Is it vegan?", "Yes, retailers including John Lewis list it as suitable for vegans, and it is paraben-free.")],
     "done",
     "EAN 5030805018486 matched: Bluemercury (UPC) + Parfuma (EAN, 300ml). Notes agreed by Bluemercury + LookFantastic (Niche Beauty mostly; single-source extras left out). Floral fruity (LookFantastic, Niche Beauty). 2025 launch, Véronique Nyberg (NST Perfume). Vegan (Niche Beauty, John Lewis); paraben-free (John Lewis, Parfuma). Directions Niche Beauty + LookFantastic + John Lewis. Gender not stated by sources – supplier Unisex kept (Bluemercury files it under both her and men's)." + MB_NOTE)

# 9 Coastal Cypress & Sea Fennel Bath & Shower Gel
item("5030805003062", "Molton Brown Coastal Cypress & Sea Fennel Bath & Shower Gel 300ml", MB, "Women", "26.99", 5,
     "Bath & Shower Gel", "300", "ml", "body-wash", GPC["body-wash"], {"age-group": ["Adults"], "product-form": ["Gel"]},
     [MB, "Women", "Bath & Body", "Shower Gel", "Bath & Shower Gel", "Coastal Cypress & Sea Fennel", "Aromatic Aquatic", "Vegan"],
     ("Molton Brown Coastal Cypress & Sea Fennel Bath & Shower Gel 300ml",
      "Shop Molton Brown Coastal Cypress & Sea Fennel Bath & Shower Gel 300ml. An award-winning aromatic gel with sea fennel, salted cypress and cardamom."),
     "A bracing sea-breeze shower gel – sea fennel, salted cypress and a warm spark of cardamom.",
     "Molton Brown Coastal Cypress & Sea Fennel Bath & Shower Gel 300ml is a bath and shower gel inspired by the place where the sea meets the land. "
     "Fig leaves, cardamom and bergamot give it a crisp, lightly spicy opening, before marine notes, jasmine and violet leaf bring in the feeling of a fresh coastal breeze, with sea fennel as its signature. "
     "Salted cypress, cedarwood and musk finish it with clean, woody depth, and the gel lathers well, so a little goes a long way.",
     [notes(("Top", "Fig Leaves, Cardamom, Bergamot"), ("Heart", "Marine Notes, Jasmine, Violet Leaf"),
            ("Base", "Salted Cypress, Cedarwood, Musk")),
      how("Use in the bath under running water, or massage onto wet skin in the shower.",
          "Rinse well. Follow with the Coastal Cypress & Sea Fennel Body Lotion.")],
     [("Brand", MB), ("Product Name", "Coastal Cypress & Sea Fennel Bath & Shower Gel"), ("Product Type", "Bath & shower gel"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Aquatic · Woody"),
      ("Best For", "Invigorating morning showers; spring and summer")],
     [("Instantly invigorating", "the salty, aromatic scent wakes you up like a walk along the coast."),
      ("Award-winning", "named Best Bodycare Shower at the 2018 Image Beauty Awards."),
      ("Gentle everyday cleanse", "suits all skin types, and is vegan and paraben-free."),
      ("Goes a long way", "a rich lather from a small amount.")],
     [("What does Coastal Cypress & Sea Fennel smell like?", "Like a fresh sea breeze over a clifftop: crisp fig leaf and cardamom, a salty marine heart and a clean, woody cypress finish."),
      ("Is it a unisex scent?", "Molton Brown's fresh, aromatic style means it is often chosen by men, but anyone who loves clean, coastal scents can wear it."),
      ("Is it suitable for all skin types?", "Retailers list it as suitable for all skin types. It is vegan and paraben-free.")],
     "needs-review",
     "needs-review: GENDER – supplier says Women (kept per runbook) but Selfridges + Salvadori call it a men's shower gel and John Lewis files it under Men's Grooming; consider changing to Men. EAN 5030805003062 matched: Salvadori + Illums Bolighus. Notes agreed: John Lewis pyramid + LookFantastic/Next/Bluemercury; sea fennel signature (Selfridges, Salvadori, John Lewis; 'Australian' origin left out). Aromatic (LookFantastic) / fougère (John Lewis). 2018 Image Beauty Award (Salvadori; Next 'award-winning'). All skin types (LookFantastic); vegan (LookFantastic, Salvadori); paraben-free (John Lewis, Salvadori)." + MB_NOTE)

# 10 Coastal Cypress & Sea Fennel Body Lotion
item("5030805003086", "Molton Brown Coastal Cypress & Sea Fennel Body Lotion 300ml", MB, "Women", "30.49", 2,
     "Body Lotion", "300", "ml", *LOTION,
     [MB, "Women", "Bath & Body", "Body Lotion", "Coastal Cypress & Sea Fennel", "Aromatic", "Lightweight", "Vegan"],
     ("Molton Brown Coastal Cypress & Sea Fennel Body Lotion 300ml",
      "Shop Molton Brown Coastal Cypress & Sea Fennel Body Lotion 300ml. A light, fast-absorbing lotion with shea butter, hyaluronic acid and a sea-air scent."),
     "Lightweight hydration with a fresh coastal scent – salted cypress, marine notes and cardamom.",
     "Molton Brown Coastal Cypress & Sea Fennel Body Lotion 300ml is a lightweight body lotion that wraps skin in the brand's crisp, sea-air fragrance. "
     "The scent opens with fig leaves, cardamom and bergamot, moves into a breezy heart of marine notes, jasmine and violet leaf, and dries down to salted cypress, cedarwood and musk. "
     "Shea butter, glycerin and hyaluronic acid give light, quick-absorbing hydration, so skin feels smooth and comfortable without any stickiness.",
     [notes(("Top", "Fig Leaves, Cardamom, Bergamot"), ("Heart", "Marine Notes, Jasmine, Violet Leaf"),
            ("Base", "Salted Cypress, Cedarwood, Musk")),
      keys(("Shea butter and castor seed oil", "soften and condition"),
           ("Glycerin and sodium hyaluronate (hyaluronic acid)", "help keep skin hydrated")),
      how("Massage into clean, dry skin after a bath or shower.",
          "Layer over the Coastal Cypress & Sea Fennel Bath & Shower Gel for a longer-lasting scent.")],
     [("Brand", MB), ("Product Name", "Coastal Cypress & Sea Fennel Body Lotion"), ("Product Type", "Lightweight body lotion"),
      ("Volume", V300), ("Gender", "Women"), ("Fragrance Family", "Aromatic · Aquatic · Woody"),
      ("Best For", "Daily moisturising; warmer months")],
     [("Light as a sea breeze", "a fast-absorbing texture you can dress straight after."),
      ("Fresh, clean finish", "the aromatic coastal scent stays crisp rather than heavy."),
      ("Complete the ritual", "pairs with the award-winning Coastal Cypress shower gel."),
      ("Kind credentials", "vegan and cruelty free.")],
     [("Will it leave my skin sticky?", "No – retailers and reviewers describe it as lightweight and quick to absorb, so it suits people who dislike heavy creams."),
      ("Is the scent strong?", "It is noticeable as you apply it, then settles to a soft, clean trace of cypress and musk that won't clash with your fragrance."),
      ("Is it a men's or women's lotion?", "The fresh, woody scent is popular with men and is often found in men's grooming ranges, but it suits anyone who prefers clean, coastal scents.")],
     "needs-review",
     "needs-review: GENDER – supplier says Women (kept per runbook); lotion pages state none, but it sits in men's ranges (dergepflegtemann.de, Bluemercury 'for men') and the matching gel is sold as men's – consider Men. EAN 5030805003086 matched: Bluemercury + dergepflegtemann.de. Notes agreed: dergepflegtemann + LookFantastic + Sephora UK (Bluemercury older pyramid, single source, not used). Lightweight (LookFantastic, Sephora); shea, glycerin, castor oil, sodium hyaluronate (Sephora + LookFantastic INCI); vegan/cruelty free (LookFantastic, Bluemercury). Directions LookFantastic + Bluemercury." + MB_NOTE)

write_outputs("/home/claude/ambient-beauty-images/runs/2026-12-09-b3")
