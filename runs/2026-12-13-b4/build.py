import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
AH, BOJ, AC, BM, ATC = "Andrew Hilfiger", "Beauty of Joseon", "American Crew", "bareMinerals", "Atelier Cologne"

# ---------------------------------------------------------------- 1 Andrew Hilfiger American Tobacco EDT 100ml
FS("0840881132014", AH, "Andrew Hilfiger American Tobacco Eau de Toilette 100ml", "Men", "100", "17.99", 4,
   [("Top", "Black pepper"), ("Heart", "Tobacco"), ("Base", "Woody notes")],
   "Woody · Spicy · Aromatic", "Evenings and casual wear; autumn and winter",
   "A warm, spicy tobacco scent – a crack of black pepper over smooth tobacco leaf, settling into dry woods.",
   "Andrew Hilfiger American Tobacco Eau de Toilette 100ml is a men's fragrance built around the warm, slightly smoky character of tobacco. "
   "It opens with a lively, peppery spice that gives the first spray some bite. "
   "The heart is where the name comes through: smooth tobacco leaf, warm and rounded rather than ashy, gives the scent its rich, relaxed feel. "
   "As it dries down, a base of woods takes over, leaving a dry, masculine finish with a hint of sweetness on the skin.",
   [("Tobacco done smoothly", "a warm, rich tobacco heart that feels inviting rather than heavy."),
    ("A bit of bite", "black pepper adds energy to the opening so the scent never feels flat."),
    ("Made for cooler days", "a cosy, woody fragrance that suits autumn evenings and winter nights out."),
    ("Easy to gift", "an affordable 100ml bottle for anyone who likes warm, spicy scents.")],
   [("What does American Tobacco smell like?", "Like a cosy evening by the fire: a peppery spark at first, then smooth, warm tobacco leaf that softens into dry woods."),
    ("When is the best time to wear it?", "Its warm, woody-spicy character is at its best on cooler days and evenings – autumn and winter – but it is relaxed enough for casual daytime wear too."),
    ("How long does it last?", "As an eau de toilette it is lighter than an eau de parfum; expect a moderate wear time, and reapply during the day if you want the scent to stay strong.")],
   "EAN 0840881132014 matched theperfumespot (UPC, 'Andrew Charles American Tobacco by Andy Hilfiger' 3.3oz EDT men) + eBay catalogue (GTIN, EDT, men). UK name 'Andrew Hilfiger American Tobacco EDT 100ml': TJ Hughes + Cosmetify (US retailers sell it as 'Andrew Charles … by Andy Hilfiger'). Pyramids disagree widely (perfume.com, fragrancex, fragrancenet, scentinthecity, TJ Hughes) – only the tiers 2+ agree on used: top black pepper (fragrancenet + scentinthecity; 'spicy' perfume.com + TJH), heart tobacco (4 sources), base woods (perfume.com + scentinthecity + TJH). Citrus/bergamot, lavender, patchouli, cedar, musk single-source – not used. Family woody spicy aromatic: perfume.com + fragrancex. Cool-season/evening: TJH + fragrancex. Men = supplier + all retailers." + AW,
   "Andrew Hilfiger American Tobacco Eau de Toilette 100ml – Men's Woody",
   "Shop Andrew Hilfiger American Tobacco 100ml Eau de Toilette for men. A warm woody-spicy scent with black pepper, smooth tobacco and dry woods.",
   ["Woody", "Spicy", "Aromatic"], ["Woody", "Spicy"], "American Tobacco",
   conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 2 Andrew Hilfiger Irish Chestnut EDT 100ml
FS("0840881132021", AH, "Andrew Hilfiger Irish Chestnut Eau de Toilette 100ml", "Men", "100", "17.99", 5,
   [("Top", "Bergamot, citrus"), ("Heart", "Chestnut, spices, herbs"), ("Base", "Cedar, musk, vanilla")],
   "Woody · Spicy · Aromatic", "Everyday wear, from the office to evenings out; autumn and all year round",
   "A warm, nutty woody scent – bright bergamot opening onto roasted chestnut and spice, resting on cedar and soft vanilla.",
   "Andrew Hilfiger Irish Chestnut Eau de Toilette 100ml is a men's fragrance that captures the cosy feel of an autumn harvest. "
   "It opens fresh and bright with bergamot and citrus, which keep the first spray clean and lively. "
   "The chestnut comes through in the heart: a warm, nutty note with aromatic herbs and a gentle sprinkle of spice that makes the scent feel comforting rather than sweet. "
   "It then dries down to cedar, soft musk and a touch of vanilla for a smooth, woody finish that stays close and easy to wear.",
   [("Something different", "a warm chestnut heart that stands out from the usual fresh or sporty men's scents."),
    ("Fresh and cosy at once", "citrus brightness up top, nutty warmth and woods underneath."),
    ("Wear it anywhere", "a clean, not overpowering scent that moves from morning meetings to evenings out."),
    ("A great-value gift", "a generous 100ml bottle for anyone who loves warm, woody fragrances.")],
   [("What does Irish Chestnut smell like?", "Like a walk through the countryside in autumn: bright citrus first, then warm roasted chestnut with herbs and spice, finishing with soft cedar, musk and vanilla."),
    ("Is it suitable for everyday wear?", "Yes. Its fresh opening and smooth woody base make it easy to wear every day, at work or at the weekend, without being overpowering."),
    ("Is Irish Chestnut a sweet fragrance?", "Only lightly. The vanilla in the base adds softness, but the chestnut, herbs and cedar keep it warm and woody rather than sugary.")],
   "EAN 0840881132021 matched eBay catalogue (GTIN, 'Andrew Charles by Andy Hilfiger Iris[h] Chestnut EDT 100ml', men) – only one EAN match; UK name/size confirmed by TJ Hughes, Superdrug marketplace and Cosmetify (US: 'Andrew Charles Irish Chestnut' at perfume.com, fragrancex, fragrancenet). Notes – only those 2+ sources agree on: top bergamot (perfume.com + fragrancenet), citrus (perfume.com + TJH + scentinthecity); heart chestnut (4 sources), spices (fragrancenet + TJH + scentinthecity), herbs (TJH + scentinthecity; sage perfume.com); base cedar (perfume.com + fragrancex + TJH), musk (TJH + scentinthecity + fragrancex FAQ), vanilla (perfume.com + TJH). Vetiver/sandalwood/amber also 2-source but left out to keep the base simple. Family woody spicy/aromatic: fragrancex + TJH ('woody'). Everyday/office-to-evening: Superdrug + TJH + Cosmetify. Men = supplier + all retailers." + AW,
   "Andrew Hilfiger Irish Chestnut Eau de Toilette 100ml – Men's Woody",
   "Shop Andrew Hilfiger Irish Chestnut 100ml Eau de Toilette for men. A warm woody scent with bergamot, chestnut, spice, cedar, musk and vanilla.",
   ["Woody", "Spicy", "Aromatic"], ["Woody", "Spicy", "Citrus"], "Irish Chestnut",
   conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")

# ---------------------------------------------------------------- 3 Beauty of Joseon Dynasty Cream 100ml
DYN_HOW = how("Use as the last step of your skincare routine, after cleanser, toner and serum.",
              "Take a coin-sized amount for normal to dry skin, or about half a pea for oily skin.",
              "Spread over the face and neck and pat in gently with your fingertips, morning and night.")
item("Skincare", "8809954941498", "Beauty of Joseon Dynasty Cream 100ml", BOJ, "Unisex", "30.49", 3,
     "Face Cream", "100", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [BOJ, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Rice", "Ginseng", "Niacinamide", "Korean Skincare"],
     ("Beauty of Joseon Dynasty Cream 100ml – Rice & Ginseng Moisturiser",
      "Shop Beauty of Joseon Dynasty Cream 100ml. A rich yet light moisturiser with rice bran water, ginseng, niacinamide and squalane for a dewy glow."),
     "A rich, dewy moisturiser rooted in Korean beauty tradition – rice bran water, ginseng and niacinamide for soft, glowing skin.",
     "Beauty of Joseon Dynasty Cream 100ml is the brand's signature Korean face moisturiser in its larger size, for everyone and suitable for all skin types, especially normal to dry skin. "
     "Its firm, creamy texture melts into the skin and feels rich without being heavy, giving long-lasting moisture and a healthy, dewy glow that sits well under make-up. "
     "The formula is built on traditional Korean ingredients: 29% rice bran water to soften and brighten, 5% ginseng root water to revitalise, plus 2% niacinamide and 2% squalane to help even tone and strengthen the moisture barrier. "
     "It is free from silicones and added fragrance.",
     [keys(("Rice bran water, 29%", "softens, nourishes and helps brighten the complexion"),
           ("Ginseng root water, 5%", "revitalises tired-looking skin"),
           ("Niacinamide, 2%", "helps even skin tone and refine texture"),
           ("Squalane, 2%", "locks in moisture and supports the skin barrier"),
           ("Hyaluronic acid, ceramide NP and honey extract", "add hydration and comfort")),
      DYN_HOW],
     [("Brand", BOJ), ("Product Name", "Dynasty Cream"), ("Product Type", "Nourishing face moisturiser"),
      ("Volume", "100ml / 3.38 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types, especially normal to dry"),
      ("Free From", "Silicones and added fragrance"), ("Best For", "Daily moisture and a dewy glow; morning and night, all year round")],
     [("Glass-skin glow", "a dewy, healthy-looking finish that also makes a smooth base for foundation."),
      ("Rich but never greasy", "a creamy texture that melts in and keeps skin comfortable for hours."),
      ("Heritage ingredients", "rice and ginseng, used in Korean beauty for centuries, paired with modern niacinamide and squalane."),
      ("The bigger jar", "100ml of a cult favourite – great value if you use it morning and night.")],
     [("Is Dynasty Cream suitable for oily skin?", "Yes, it suits all skin types. If your skin is oily or acne-prone, use a smaller amount – about half a pea – and pat it in lightly."),
      ("Can I wear it under make-up?", "Yes. It absorbs well and leaves a smooth, dewy finish that works nicely as a base for foundation."),
      ("Is the 100ml the same cream as the smaller size?", "Yes. It is the same signature Dynasty Cream in a larger 100ml jar, for longer-lasting daily use.")],
     "done",
     "Supplier lists 100g; brand + retailers sell it as 100ml (3.38 fl oz) – titled 100ml, check the jar. EAN 8809954941498 matched Superdrug ('Dynasty Cream 100ml') + Space NK (100ML variant). Facts: brand 100ml page + Superdrug – rice bran water 29%, ginseng root water 5%, niacinamide 2%, squalane 2%; INCI (brand, Space NK, Superdrug, Ocado, Beauty Bay) incl. hyaluronic acid, ceramide NP, honey extract. All skin types / especially normal to dry: brand + Space NK. Creamy, dewy glow, under make-up: brand + Space NK + Ocado. How to use (last step, half-pea for oily): brand + Space NK + Ocado. Silicone-free: brand + Superdrug + Planet Beauty; fragrance-free: brand best-sellers page + Space NK (brand 100ml page silent). Brand clinical claims (24h hydration, non-comedogenic) single-source, not used. Same formula as 50ml per matching current INCI; '100ml edition' wording brand + Superdrug. Unisex = supplier.")

# ---------------------------------------------------------------- 4 Beauty of Joseon Dynasty Cream 50ml
item("Skincare", "8809525249565", "Beauty of Joseon Dynasty Cream 50ml", BOJ, "Unisex", "24.49", 5,
     "Face Cream", "50", "ml", "face-moisturizer", GPC["skin-care"], {"product-form": ["Cream"]},
     [BOJ, "Unisex", "Skincare", "Moisturiser", "Face Cream", "Rice", "Ginseng", "Korean Skincare"],
     ("Beauty of Joseon Dynasty Cream 50ml – Korean Face Moisturiser",
      "Shop Beauty of Joseon Dynasty Cream 50ml, the brand's signature moisturiser with rice bran water, ginseng and squalane. Free UK delivery over £40."),
     "The cream that started it all – a dense, nourishing moisturiser with rice and ginseng for soft, comfortable, glowing skin.",
     "Beauty of Joseon Dynasty Cream 50ml is the brand's very first product and a Korean face moisturiser for everyone, suitable for all skin types and especially welcome on dry or sensitive skin in colder months. "
     "It has a firm, dense cream texture that softens as you pat it in, wrapping the skin in moisture and leaving it smooth, supple and naturally radiant. "
     "Rice bran water and ginseng root water, two hallmarks of traditional Korean beauty, nourish and revitalise, while squalane and niacinamide help keep the skin barrier comfortable and the complexion even. "
     "The 50ml jar is the ideal size to try it or to keep on your bedside table.",
     [keys(("Rice bran water", "nourishes and softens, a traditional Korean brightening ingredient"),
           ("Ginseng root water", "revitalises dull, tired-looking skin"),
           ("Squalane", "helps lock in moisture"),
           ("Niacinamide", "helps even tone and refine texture")),
      DYN_HOW],
     [("Brand", BOJ), ("Product Name", "Dynasty Cream"), ("Product Type", "Nourishing face moisturiser"),
      ("Volume", "50ml / 1.69 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types; especially dry and sensitive"),
      ("Best For", "Daily moisture; morning and night, especially in winter")],
     [("Where Beauty of Joseon began", "the brand's original cream and still one of its best-loved products."),
      ("Deep comfort", "a dense, creamy texture that keeps dry skin soft and supple."),
      ("A natural glow", "skin looks healthy and radiant rather than shiny."),
      ("Easy to start with", "a 50ml jar to try the cream or take on your travels.")],
     [("Is it good for dry skin in winter?", "Yes. Its dense, nourishing texture is well suited to dry and sensitive skin and colder weather, when skin needs extra comfort."),
      ("How much should I use?", "A coin-sized amount for normal to dry skin, or about half a pea if your skin is oily, patted in as the last step of your routine."),
      ("What is the texture like?", "It is a firm, dense cream that softens as you pat it in, leaving skin moisturised with a natural glow rather than a greasy feel.")],
     "done",
     "Supplier lists 50g; sources sell it as 50ml (1.69 fl oz) – titled 50ml. EAN 8809525249565 matched Vitacost (50ml, UPC) + Rossmann (URL/EAN) + Fred Meyer. Brand's first product: Rossmann + Vitacost. Key ingredients rice bran water, ginseng root water, squalane, niacinamide: Rossmann, Vitacost, Ocado, brand. Vitacost INCI for this EAN has an older ingredient order than the current brand/Ocado/Beauty Bay list – possible reformulation, so NO percentages quoted and fragrance-free not claimed (no source for this EAN states it). All skin types: Ocado + brand; dry/sensitive/winter: Beauty Bay + brand (normal to dry). Firm/dense creamy texture: Rossmann, Vitacost, Beauty Bay. How to use: brand + Ocado. Unisex = supplier.")

# ---------------------------------------------------------------- 5 American Crew Daily Cleansing Shampoo 1000ml
item("Haircare", "0738678001004", "American Crew Daily Cleansing Shampoo 1000ml", AC, "Men", "26.99", 3,
     "Shampoo", "1000", "ml", "shampoo", GPC["shampoo"], {"product-form": ["Liquid"]},
     [AC, "Men", "Haircare", "Shampoo", "Daily Shampoo", "Oily Hair", "Silicone-Free", "Salon Size"],
     ("American Crew Daily Cleansing Shampoo 1000ml – Men's Daily Shampoo",
      "Shop American Crew Daily Cleansing Shampoo 1000ml for men. A non-drying everyday shampoo for normal to oily hair with a fresh citrus-mint scent."),
     "A fresh, everyday clean for men – lifts oil, dirt and buildup without drying, with a cool citrus-mint scent.",
     "American Crew Daily Cleansing Shampoo 1000ml is a men's everyday shampoo for normal to oily hair and scalp, in a 1-litre salon size. "
     "It gently removes excess oil, dirt and product buildup while staying non-drying, so hair is left clean, soft and easy to manage day after day. "
     "Panthenol (vitamin B5) helps condition as you wash, a touch of menthol gives a refreshing feel on the scalp, and the naturally derived citrus fragrance has a clean, minty edge. "
     "The formula is silicone-free and vegan.",
     [keys(("Panthenol (vitamin B5)", "helps leave hair soft and manageable"),
           ("Menthol", "a cool, refreshing feel on the scalp"),
           ("Naturally derived citrus fragrance", "a fresh citrus-mint scent")),
      how("Wet hair thoroughly.", "Massage a small amount into the hair and scalp to a lather.",
          "Rinse well; repeat if needed. Follow with an American Crew conditioner if you like.")],
     [("Brand", AC), ("Product Name", "Daily Cleansing Shampoo"), ("Product Type", "Everyday shampoo"),
      ("Volume", "1000ml / 33.8 fl oz"), ("Gender", "Men"), ("Hair Type", "Normal to oily hair and scalp"),
      ("Free From", "Silicones; vegan"), ("Best For", "Daily washing, the gym and barbershop use; all year round")],
     [("Clean without the tight feeling", "it removes oil and buildup but is non-drying, even with daily use."),
      ("Fresh start to the day", "a cool citrus-mint scent and a gentle tingle from menthol."),
      ("Soft, manageable hair", "panthenol helps keep hair easy to style after washing."),
      ("Salon-size value", "a 1-litre bottle that lasts for months at home or in the barbershop.")],
     [("Can I use it every day?", "Yes. It is designed as an everyday shampoo: it cleans away oil and buildup without drying the hair or scalp."),
      ("Is it good for oily hair?", "Yes. It is made for normal to oily hair and scalp, removing excess oil while leaving hair soft and manageable."),
      ("Is it sulfate-free?", "No. It uses a sulfate cleanser (ammonium lauryl sulfate) for a thorough clean, but it is silicone-free and vegan.")],
     "done",
     "EAN 0738678001004 matched Superdrug marketplace ('Daily Cleansing Shampoo 1 L') only; name/size confirmed by brand (33.8oz/1L), Ulta (33.8oz), Alan Howard + Planet Beauty (1000ml). Facts: brand, Ulta, Superdrug, Planet Beauty – normal to oily hair/scalp, removes oil/dirt/buildup, non-drying, soft & manageable, panthenol; current INCI (Ulta + Alan Howard) incl. ammonium lauryl sulfate, menthol, panthenol, parfum – NOT sulfate-free; rosemary/thyme belong to the old 'Daily Shampoo' formula, not used. Citrus mint scent: Superdrug, Ulta, Planet Beauty (brand: citrus fragrance). Silicone-free + vegan: Ulta, Superdrug, Planet Beauty (Alan Howard spec says not vegan – minor conflict). How to use: brand, Ulta, Planet Beauty. Men = supplier + brand.")

# ---------------------------------------------------------------- 6 American Crew Fiber 85g
item("Haircare", "0738678002698", "American Crew Fiber Styling Paste 85g", AC, "Men", "20.49", 5,
     "Styling Paste", "85", "g", "hair-wax", GPC["hair-care"], {},
     [AC, "Men", "Haircare", "Styling Paste", "Fiber", "High Hold", "Matte", "Texture"],
     ("American Crew Fiber Styling Paste 85g – Men's High Hold Matte Paste",
      "Shop American Crew Fiber 85g for men. The original matte styling paste with high, pliable hold and low shine for thick, textured short hair."),
     "The original matte – a fibrous styling paste with high, pliable hold and low shine for thicker-looking, textured hair.",
     "American Crew Fiber Styling Paste 85g is a men's styling paste with high, pliable hold and a low-shine, matte finish, made for short hair up to about 3 inches. "
     "Its fibrous, stretchy texture works easily through the hair, building thickness, fullness and texture so styles look natural and touchable rather than stiff. "
     "Lanolin wax and beeswax give the hold, which stays workable so you can reshape your hair through the day, and it washes out easily.",
     [keys(("Lanolin wax", "gives pliable, long-lasting hold"),
           ("Beeswax", "adds texture and workable control")),
      how("Rub a small, fingertip-sized amount between your palms.",
          "Work it evenly through damp or dry hair.",
          "Style with your fingers for texture; add a little more for extra hold.")],
     [("Brand", AC), ("Product Name", "Fiber"), ("Product Type", "Hair styling paste"),
      ("Weight", "85g / 3 oz"), ("Gender", "Men"), ("Hold / Shine", "High, pliable hold / low shine (matte)"),
      ("Hair Type", "Short hair, up to about 3 inches"), ("Best For", "Textured, messy and natural-looking styles; every day")],
     [("Matte, natural finish", "low shine that looks like great hair, not product."),
      ("Thicker-looking hair", "the fibrous texture adds body and fullness to short styles."),
      ("Hold that moves with you", "high hold that stays pliable, so you can restyle through the day."),
      ("A barbershop classic", "American Crew's original matte paste, easy to wash out at night.")],
     [("Is Fiber a gel or a wax?", "Neither exactly: it is a fibrous styling paste with a wax base (lanolin and beeswax). It gives high hold with a matte, low-shine finish, unlike a shiny gel."),
      ("What hair length is it best for?", "It works best on short hair up to about 3 inches, where it adds texture and thickness."),
      ("Does it wash out easily?", "Yes. Despite the high hold, it rinses out easily with your usual shampoo.")],
     "done",
     "Supplier calls it 'Fiber Hair Gel'; it is the Fiber styling paste (brand 'styling paste – The Original Matte', Target 'cream', Ulta wax-based, Superdrug texturising cream) – titled 'Fiber Styling Paste 85g'. EAN 0738678002698 matched Superdrug marketplace ('American Crew Fiber 85g') + Target (UPC, 3oz/85g). High pliable hold + low shine/matte: brand, Ulta, Target, H-E-B, Lookfantastic (Superdrug 'medium hold' ignored). Thickness/texture: brand, H-E-B, Lookfantastic. Washes out easily: Ulta + Superdrug. Lanolin wax + beeswax: brand + Ulta. Short hair <3in: brand, Ulta, H-E-B. How to use: brand, Ulta, Superdrug. Contains fragrance and parabens (INCI Ulta/Lookfantastic) – no free-from claims. Men = supplier + brand + Target.")

# ---------------------------------------------------------------- 7 bareMinerals Mineralist Lipstick – Integrity
item("Makeup", "0098132573431", "bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g – Integrity", BM, "Unisex", "15.99", 5,
     "Lipstick", "3.6", "g", "lipstick", GPC["lipstick"], {},
     [BM, "Unisex", "Makeup", "Lipstick", "Mineralist", "Integrity", "Satin Finish", "Vegan"],
     ("bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g – Integrity",
      "Shop bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g in Integrity, a rich red-brown. A creamy satin, vegan lipstick that hydrates and smooths lips."),
     "A rich red-brown in a creamy satin finish – deep, grown-up colour that hydrates lips while you wear it.",
     "bareMinerals Mineralist Hydra-Smoothing Lipstick 3.6g in Integrity is a creamy satin lipstick for everyone in a rich red-brown shade. "
     "It glides on smoothly and gives full colour in one stroke, with a moisturising feel that helps reduce the look of lip lines and dryness. "
     "Sea buckthorn fruit oil and olive oil nourish, pomegranate and jojoba help keep lips soft, and the formula resists smudging. "
     "It is made with only 19 ingredients, up to 76% of them naturally derived, and is vegan and dermatologist-tested.",
     [keys(("Sea buckthorn fruit oil", "nourishes and moisturises the lips"),
           ("Olive oil", "helps keep the formula smooth and comfortable"),
           ("Pomegranate and jojoba", "help lips feel soft and hydrated")),
      how("Twist up the bullet and glide it over the lips – one stroke gives rich colour.",
          "Line the lips first for extra definition, if you like.",
          "Add a second layer for deeper colour.")],
     [("Brand", BM), ("Product Name", "Mineralist Hydra-Smoothing Lipstick"), ("Shade", "Integrity (rich red-brown)"),
      ("Finish", "Creamy satin"), ("Weight", "3.6g / 0.12 oz"), ("Gender", "Unisex"),
      ("Free From", "Parabens, synthetic fragrance, PEGs, talc and mineral oil; vegan and cruelty-free"),
      ("Best For", "Autumn and winter looks, everyday and evening wear")],
     [("Deep, versatile colour", "a rich red-brown that suits a polished office look and a dressed-up evening alike."),
      ("Colour that cares", "a hydrating formula that helps lips look smoother and less dry."),
      ("Fewer, better ingredients", "just 19 ingredients, up to 76% naturally derived."),
      ("Wear it with confidence", "a smudge-resistant satin finish that stays comfortable.")],
     [("What colour is Integrity?", "Integrity is a rich red-brown with a creamy satin finish – a deep, warm-looking shade that is ideal for autumn and winter."),
      ("Is it drying on the lips?", "No. It is a hydrating, creamy formula with sea buckthorn oil, olive oil, pomegranate and jojoba that helps reduce the look of dryness and lip lines."),
      ("Is it vegan and cruelty-free?", "Yes. It is vegan, cruelty-free and dermatologist-tested, and free from parabens, synthetic fragrance, PEGs and talc.")],
     "needs-review",
     "NEEDS REVIEW: shade description – no brand or retailer colour wording found for Integrity; 'rich red-brown' comes from two blog shade lists (fromsandyxo, makeup-sessions) + Shop-Apotheke photo (dark brown bullet). Please check the bullet colour. EAN 0098132573431 matched Superdrug marketplace + Shop-Apotheke AT + Yorkshire.com (GTIN). 3.6g: Superdrug, Shop-Apotheke, Lookfantastic, Escentual, Cult Beauty. Creamy satin: brand, Escentual, idivia, John Lewis (JL spec table says Matte – ignored). Sea buckthorn + olive: JL, Lookfantastic, Escentual; pomegranate + jojoba: Lookfantastic + Escentual; 19 ingredients, 76% natural, vegan, derm-tested, smudge-resistant, free-from list: brand + JL + Escentual/idivia. How to apply: Escentual + Perfumes Club. Seasonal 'Best for' is our styling. Unisex = supplier.")

# ---------------------------------------------------------------- 8 bareMinerals Original Liquid Mineral Foundation SPF20 – 24 Neutral Dark
item("Makeup", "0098132585212", "bareMinerals Original Liquid Mineral Foundation SPF20 30ml – 24 Neutral Dark", BM, "Unisex", "15.99", 3,
     "Foundation", "30", "ml", "foundation", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BM, "Unisex", "Makeup", "Foundation", "Liquid Foundation", "SPF20", "24 Neutral Dark", "Vegan"],
     ("bareMinerals Original Liquid Foundation SPF20 30ml – 24 Neutral Dark",
      "Shop bareMinerals Original Liquid Mineral Foundation SPF20 30ml in 24 Neutral Dark: medium, buildable coverage with a natural, luminous finish."),
     "Medium, buildable coverage with a natural, luminous finish – the iconic mineral foundation in liquid form, with mineral SPF 20.",
     "bareMinerals Original Liquid Mineral Foundation SPF20 30ml in 24 Neutral Dark is a liquid foundation for everyone, in a deep shade with a neutral undertone. "
     "It gives medium, buildable coverage and a natural, luminous finish that lets skin look like skin, and over time it helps improve the look of skin texture and pores. "
     "Made with 88% naturally derived ingredients and half the ingredients of top-selling foundations, it contains a mineral sunscreen (titanium dioxide) for SPF 20. "
     "It suits most skin types, including sensitive and combination skin.",
     [keys(("Mineral SPF 20 (titanium dioxide)", "everyday sun protection in a foundation"),
           ("Squalane", "helps keep skin comfortable and supple")),
      how("Shake the bottle well.", "Dispense two pumps onto the back of your hand.",
          "Dot, sweep and press onto the face with fingertips, a brush or a sponge; build in thin layers for more coverage.")],
     [("Brand", BM), ("Product Name", "Original Liquid Mineral Foundation SPF20"), ("Shade", "24 Neutral Dark (deep, neutral undertone)"),
      ("Coverage / Finish", "Medium, buildable / natural, luminous"), ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"),
      ("Skin Type", "Most skin types, including sensitive and combination"),
      ("Free From", "Parabens, talc, gluten and synthetic fragrance; vegan and cruelty-free"),
      ("Best For", "Everyday wear; all year round")],
     [("Skin, only better", "medium coverage with a luminous, natural finish that never looks heavy."),
      ("Improves over time", "helps refine the look of pores and skin texture with regular wear."),
      ("SPF in your base", "mineral SPF 20 for everyday protection – use with sunscreen when you are out in strong sun."),
      ("Cleaner formula", "88% naturally derived ingredients, vegan and cruelty-free.")],
     [("Who is shade 24 Neutral Dark for?", "It is a deep shade with a neutral undertone – neither noticeably warm nor cool – for deeper skin tones."),
      ("Is the SPF enough on its own?", "The mineral SPF 20 adds everyday protection, but for long days outdoors or strong sun, wear a dedicated sunscreen underneath."),
      ("Is it suitable for sensitive skin?", "Yes. It is formulated without parabens, talc and synthetic fragrance and is suitable for most skin types, including sensitive and combination skin.")],
     "done",
     "EAN 0098132585212 matched Superdrug marketplace ('Original Foundation 30ml – 24 Neutral Dark') + Galaxus CH (GTIN, SPF20, 30ml). Shade: name + Superdrug ('deep/dark skin tones with neutral undertones') + Galaxus colour code 'neutral dark' – no brand wording found. Medium buildable coverage: brand, JL, Galaxus, Superdrug, Lookfantastic. Luminous finish: brand + JL + Lookfantastic (Superdrug 'dewy' not used). Mineral SPF 20 / titanium dioxide: JL + Lookfantastic + eBay ('broad spectrum' US wording not used in copy). Texture & pores claim: brand UK + Rackhams + eBay. 88% natural: brand + JL; half the ingredients: JL + eBay. Vegan/cruelty-free + free-from: brand, JL, Superdrug, Galaxus. Sensitive + combination: JL + Superdrug. How to apply: Lookfantastic + Superdrug. Squalane: Galaxus + BigBuy + Lookfantastic INCI. Unisex = supplier.")

# ---------------------------------------------------------------- 9/10 Atelier Cologne candles 180g
CANDLE_HOW = how("On first use, let the candle burn until the whole surface has melted, so the wax burns evenly without tunnelling.",
                 "Never leave a burning candle unattended; keep it away from draughts, children and pets.",
                 "Once finished, the glass vessel can be cleaned and reused around the home.")
BM_HOW = how("On first use, let the candle burn until the whole surface has melted, so the wax burns evenly without tunnelling.",
              "Never leave a burning candle unattended; keep it away from draughts, children and pets.")
item("Bath & Body", "3614273475600", "Atelier Cologne Bois Montmartre Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Woody", "Limited Edition"],
     ("Atelier Cologne Bois Montmartre Candle 180g – Woody Scented Candle",
      "Shop Atelier Cologne Bois Montmartre Candle 180g, a limited-edition woody candle with petitgrain and pink pepper, handmade in France. Free UK delivery."),
     "A woody, softly spiced candle – green petitgrain and pink pepper over a warm wood base, handmade in France.",
     "Atelier Cologne Bois Montmartre Candle 180g is a limited-edition scented candle for the home, handmade in France. "
     "Lit, it fills the room with a woody fragrance: the fresh, slightly green note of petitgrain and the bright, gently spicy sparkle of pink pepper rest on a warm, dry wood base. "
     "The result feels calm and elegant – a scent for slow evenings, reading or setting a relaxed mood when friends come over. "
     "It burns for approximately 40 hours.",
     [("Scent Notes", kd([("Fresh", "Petitgrain"), ("Spicy", "Pink pepper"), ("Base", "Woody notes")])), BM_HOW],
     [("Brand", ATC), ("Product Name", "Bois Montmartre Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.3 oz"), ("Gender", "Unisex"), ("Scent Family", "Woody · Spicy"),
      ("Burn Time", "Approx. 40 hours"), ("Best For", "Living rooms and relaxed evenings; autumn and winter")],
     [("A Parisian mood at home", "a woody, refined scent that makes any room feel calm and considered."),
      ("Fresh meets warm", "green petitgrain and pink pepper keep the woods bright rather than heavy."),
      ("Handmade in France", "crafted by the Parisian house known for its Cologne Absolue fragrances."),
      ("A collector's gift", "a limited edition that makes a thoughtful present for a fragrance lover.")],
     [("What does Bois Montmartre smell like?", "Like a walk through Montmartre on a crisp evening: fresh, slightly green petitgrain and a sparkle of pink pepper over warm, dry woods."),
      ("How long does it burn?", "Approximately 40 hours. Letting the wax melt across the whole surface each time helps it burn evenly for longer."),
      ("Is it a good gift?", "Yes. It is a limited-edition candle from a French fragrance house, handmade in France – an elegant present for anyone who loves woody scents.")],
     "done",
     "EAN 3614273475600 matched Perfumeshops.co.uk, eBay UK (180g candle), eBay US + Walmart Business (6.3oz). 180g + handmade in France: Selfridges; Limited Edition: Nordstrom + ModeSens. Notes: petitgrain + pink pepper agreed by Selfridges + Nordstrom; vetiver (Nordstrom + Jomashop feed) and Virginia cedar (Selfridges) disagree → written as 'woody notes'; woody family: Jomashop/ModeSens + Selfridges cedar. Burn time ~40h: Nordstrom + ModeSens (partly a mirror). Single wick: ModeSens title. Care advice is generic candle safety (no reliable source gave care text). 'Inspired by Montmartre' = the name. Probably discontinued at Selfridges/Nordstrom (limited edition). Not the older 210g Bois Montmartre candle (different notes). Unisex = supplier.")

item("Bath & Body", "3614273475808", "Atelier Cologne Figuier Andalou Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Fig", "Fruity"],
     ("Atelier Cologne Figuier Andalou Candle 180g – Fig Scented Candle",
      "Shop Atelier Cologne Figuier Andalou Candle 180g, a fig scented candle with green fig leaves, juicy blackcurrant and soft musk. Free UK delivery over £40."),
     "A sun-warmed fig candle – green fig leaves and juicy blackcurrant softened by clean musk.",
     "Atelier Cologne Figuier Andalou Candle 180g is a scented candle for the home inspired by the fig trees of southern Spain. "
     "As it burns, it releases the green, milky-sweet scent of fig leaves, lifted by the dark, juicy fruitiness of blackcurrant. "
     "A soft musk base rounds everything off, so the fragrance feels fresh and fruity yet calm and comforting – like a summer garden carried indoors. "
     "It comes in a single-wick glass vessel that can be reused once the candle is finished.",
     [("Scent Notes", kd([("Green", "Fig leaves"), ("Fruity", "Blackcurrant"), ("Base", "Musk")])), CANDLE_HOW],
     [("Brand", ATC), ("Product Name", "Figuier Andalou Candle"), ("Product Type", "Scented candle, single wick, glass vessel"),
      ("Weight", "180g / 6.4 oz"), ("Gender", "Unisex"), ("Scent Family", "Fruity · Green · Woody"),
      ("Best For", "Kitchens, living rooms and summer evenings; spring and summer, or all year to bring back sunshine")],
     [("Summer in a glass", "the green, sweet scent of a fig tree in the sun, wherever you light it."),
      ("Fresh, never cloying", "blackcurrant adds juiciness while musk keeps it soft and clean."),
      ("Reusable vessel", "the glass makes a stylish pot for brushes, pens or a small plant afterwards."),
      ("Easy to give", "a refined French home fragrance for anyone who loves fig scents.")],
     [("What does Figuier Andalou smell like?", "Like resting under a fig tree in southern Spain: green, slightly milky fig leaves, ripe blackcurrant and a soft, clean musk."),
      ("Which room is it best for?", "Its fresh, fruity scent works beautifully in a kitchen, living room or conservatory, and is lovely for summer evenings with the windows open."),
      ("How do I get the best burn?", "Let the wax melt across the whole surface each time you light it, so it burns evenly without tunnelling, and never leave it unattended.")],
     "done",
     "EAN 3614273475808 matched Perfumeshops.co.uk + Jomashop (6.4oz, EAN in title) + eBay US. 180g candle: Notino UK + ModeSens/Nordstrom (6.4oz). Notes fig leaves, blackcurrant, musk: Notino + Nordstrom (via ModeSens). Inspired by southern Spain + 'woody and aromatic': Nordstrom only; 'fruity': Notino. Glass vessel, single cotton wick, full-melt care advice: Notino only. Burn time 40h single-source (Nordstrom) – NOT stated. Not the same as Figuier Ardent cologne. Likely discontinued (Notino/Nordstrom out of stock). Unisex = supplier.")

import lib
if "--check" in sys.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["title"]) for p in P]; sys.exit()
write_outputs()
