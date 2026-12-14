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
AT, BOJ, AC, BB, ATC = "Atralia", "Beauty of Joseon", "American Crew", "Bobbi Brown", "Atelier Cologne"

# ---------------------------------------------------------------- 1 Atralia Equest Trot EDP 100ml
FS("0850051296125", AT, "Atralia Equest Trot Eau de Parfum 100ml", "Unisex", "100", "29.49", 5,
   [("Top", "Saffron, lavender"), ("Heart", "Oud, nutmeg"), ("Base", "Musk, patchouli")],
   "Woody · Spicy · Amber", "Evenings and cooler days; autumn and winter",
   "A warm, spiced woody scent – golden saffron and lavender leading into smoky oud and a soft musk trail.",
   "Atralia Equest Trot Eau de Parfum 100ml is a unisex fragrance from Atralia's equestrian-inspired Equest collection. "
   "It opens with the honeyed warmth of saffron, freshened by a clean, aromatic touch of lavender. "
   "As it settles, the heart turns deeper and more resinous: dark, woody oud is warmed by a pinch of nutmeg, giving the scent its rich, spiced core. "
   "The dry-down is smooth and enveloping, with soft musk and earthy patchouli leaving a cosy, amber-woody trail on skin and clothes.",
   [("Warmth you can share", "a balanced unisex scent – the oud and spice give depth, the lavender and musk keep it smooth enough for anyone."),
    ("Made for cooler months", "its spiced, woody character comes into its own on crisp autumn evenings and winter nights."),
    ("Oud made approachable", "saffron and lavender soften the oud, so it feels rich rather than heavy."),
    ("A collector's set", "part of the Equest trio alongside Canter and Gallop – a thoughtful gift for anyone who loves the series.")],
   [("What does Equest Trot smell like?", "Like a warm, spiced wood: bright saffron and herbal lavender first, then a smoky oud heart sweetened with nutmeg, drying down to soft musk and earthy patchouli."),
    ("Is Equest Trot an oud fragrance?", "Oud sits at the heart of the scent, but it is wrapped in saffron, lavender and nutmeg, so it reads as a warm, spicy woody fragrance rather than a raw, smoky oud."),
    ("How is it different from Equest Gallop and Canter?", "Each scent in the Equest collection has its own character. Trot is the warm, oud-and-spice member of the trio, built on saffron, lavender, oud and nutmeg over musk and patchouli.")],
   "UPC 850051296125 matched Walmart (barcode in title) + EK Perfumes (Equest Trot EDP 3.4oz). EDP 100ml unisex: Walmart, EK Perfumes, FragranceNet. Notes: Walmart, EK Perfumes, Arabic Parfums all give top saffron, lavender / heart oud, nutmeg / base musk, patchouli; FragranceNet same notes in story order – all tiers agree. Family: Walmart 'Amber Woody', EK 'Oriental Woody, spicy & resinous' → Woody · Spicy · Amber. Launch year, perfumer, bottle: not found – left out. 'Inspired by' claims conflict (Oud for Greatness on Walmart vs Glistening Boadicea on Arabic Parfums) – not used. Unisex = supplier + retailers.",
   "Atralia Equest Trot Eau de Parfum 100ml – Unisex Woody Spicy Fragrance",
   "Shop Atralia Equest Trot 100ml Eau de Parfum, a warm, long-lasting unisex woody spicy fragrance with saffron, lavender, oud, nutmeg, musk and patchouli.",
   ["Woody", "Spicy", "Oriental"], ["Spicy", "Woody", "Lavender"], "Equest Trot")

# ---------------------------------------------------------------- 2 BoJ Ground Rice and Honey Glow Mask 150ml
item("Skincare", "8809968130246", "Beauty of Joseon Ground Rice and Honey Glow Mask 150ml", BOJ, "Unisex", "20.99", 3,
     "Wash-Off Face Mask", "150", "ml", "face-mask", GPC["skin-care"], {"product-form": ["Cream"]},
     [BOJ, "Unisex", "Skincare", "Face Mask", "Wash-Off Mask", "Rice", "Honey", "Exfoliating", "Korean Skincare"],
     ("Beauty of Joseon Ground Rice and Honey Glow Mask 150ml – Wash-Off Mask",
      "Shop Beauty of Joseon Ground Rice and Honey Glow Mask 150ml. A wash-off mask with 5% honey, rice and kaolin for smoother, brighter-looking skin."),
     "A gently exfoliating wash-off mask – ground rice husk, 5% honey and kaolin clay for soft, glowing skin.",
     "Beauty of Joseon Ground Rice and Honey Glow Mask 150ml is a Korean wash-off face mask for everyone, suitable for all skin types. "
     "Inspired by traditional rice-based beauty rituals, it combines finely ground rice hull with upcycled makgeolli (rice wine) lees and 5% honey. "
     "Applied to clean, dry skin and left to set, kaolin clay absorbs excess oil and helps purify pores while honey keeps skin hydrated. "
     "When you roll it away with lukewarm water, the ground rice gently buffs the surface, revealing skin that looks smoother, more even and naturally radiant.",
     [keys(("Honey, 5%", "helps hydrate and soothe, so skin feels soft rather than tight after masking"),
           ("Makgeolli (rice wine) lees", "upcycled rice lees that help brighten and even the look of skin"),
           ("Ground rice hull powder", "a gentle physical exfoliant that smooths rough texture as the mask is rinsed away"),
           ("Kaolin clay", "absorbs excess sebum and helps purify pores")),
      how("After cleansing, apply an even layer to dry skin, avoiding the eye and lip areas.",
          "Leave on for 15–20 minutes.",
          "Wet your fingertips and gently roll the mask in small circles with lukewarm water, then rinse off.",
          "Follow with toner, serum and moisturiser. It can be used morning or evening.")],
     [("Brand", BOJ), ("Product Name", "Ground Rice and Honey Glow Mask"), ("Product Type", "Exfoliating wash-off face mask"),
      ("Volume", "150ml / 5.07 fl oz"), ("Gender", "Unisex"), ("Skin Type", "All skin types"),
      ("Best For", "A weekly glow boost; dull, rough or congested-looking skin")],
     [("Two steps in one", "a purifying clay mask and a gentle exfoliating scrub in a single product."),
      ("Glow you can see", "skin looks brighter and feels noticeably smoother straight after rinsing."),
      ("Gentle on the skin barrier", "honey keeps the clay from feeling drying, so skin stays soft and comfortable."),
      ("Generous 150ml size", "plenty of product for regular pamper sessions – a great self-care gift.")],
     [("Is it a scrub or a mask?", "Both. You leave it on like a clay mask for 15–20 minutes, then the fine rice hull powder gently exfoliates as you massage it off with lukewarm water."),
      ("Is it suitable for oily or combination skin?", "Yes. It is made for all skin types, and the kaolin clay absorbs excess oil and helps purify pores, which makes it a good fit for oily and combination skin, while honey keeps drier areas comfortable."),
      ("Should I apply it to wet or dry skin?", "Apply it to clean, dry skin so the clay can work, then wet your fingers when it is time to roll it off.")],
     "done",
     "EAN 8809968130246 matched Yami (UPC shown, 150ml). 150ml: Sephora UK, Lookfantastic, Beauty Bay. Wash-off mask, 15–20 min, roll off with lukewarm water: Sephora UK, LF, Beauty Bay, Yami. Honey 5% (only % stated), makgeolli/rice lees, rice hull powder exfoliant, kaolin: all four. All skin types: Sephora UK + Yami. 'AM or PM' LF only (used softly). Usage frequency not stated by any source – 'weekly' only used as a suggestion in Best For. No free-from claims made. Title uses the official name 'Ground Rice and Honey'.")

# ---------------------------------------------------------------- 3 BoJ Glow Serum Propolis + Niacinamide 30ml
item("Skincare", "8809657114960", "Beauty of Joseon Glow Serum Propolis + Niacinamide 30ml", BOJ, "Unisex", "20.99", 5,
     "Face Serum", "30", "ml", "face-serum", GPC["skin-care"], {"product-form": ["Liquid"]},
     [BOJ, "Unisex", "Skincare", "Face Serum", "Propolis", "Niacinamide", "Pore Care", "Korean Skincare"],
     ("Beauty of Joseon Glow Serum Propolis + Niacinamide 30ml – Face Serum",
      "Shop Beauty of Joseon Glow Serum Propolis + Niacinamide 30ml. A honey-textured serum with 60% propolis to calm skin, refine pores and boost glow."),
     "A honey-like glow serum – 60% propolis and 2% niacinamide to soothe, balance and brighten.",
     "Beauty of Joseon Glow Serum Propolis + Niacinamide 30ml is a Korean face serum for everyone, made for all skin types and especially for enlarged pores and reactive skin. "
     "Its golden, honey-like texture is built around 60% propolis extract, which helps soothe and hydrate, paired with 2% niacinamide to help balance oil and even out the look of the skin. "
     "A touch of BHA works on the pores, helping to refine their appearance and smooth uneven texture. "
     "Patted in after toning, it sinks in to leave skin calmer, more balanced and with a healthy, dewy glow.",
     [keys(("Propolis extract, 60%", "helps soothe, hydrate and give skin a healthy glow"),
           ("Niacinamide, 2%", "helps balance oil and even out the look of skin tone"),
           ("BHA", "helps keep pores clear and refines the look of uneven texture")),
      how("After cleansing and toning, dispense 2–3 drops.",
          "Pat gently into the face until absorbed, then follow with moisturiser.",
          "Use morning and/or evening. As it contains BHA, always finish with sunscreen during the day.")],
     [("Brand", BOJ), ("Product Name", "Glow Serum: Propolis + Niacinamide"), ("Product Type", "Soothing, pore-refining face serum"),
      ("Volume", "30ml / 1.01 fl oz"), ("Gender", "Unisex"),
      ("Skin Type", "All skin types, especially enlarged pores and reactive skin; patch test if sensitive"),
      ("Best For", "Calming, oil-balancing daily care and a natural glow")],
     [("Calm and glow together", "propolis soothes stressed-looking skin while leaving a natural, healthy radiance."),
      ("Pores in focus", "niacinamide and BHA help balance oil and refine the look of pores and texture."),
      ("Honey-smooth texture", "a rich-looking golden serum that pats in easily and layers well under moisturiser."),
      ("A cult K-beauty favourite", "an easy first serum for anyone building a Korean skincare routine.")],
     [("Is it suitable for oily or acne-prone skin?", "It is made for all skin types, with a focus on enlarged pores and reactive skin. Niacinamide helps balance oil and BHA helps keep pores clear, so it suits oily and combination skin well. Patch test first if your skin is sensitive."),
      ("Can I use it in the morning?", "Yes, morning and/or evening. Because it contains BHA, always follow with sunscreen during the day."),
      ("Does it feel sticky?", "It has a honey-like texture, but it is meant to be patted in until absorbed. A few drops are enough for the whole face.")],
     "done",
     "Supplier name 'Proplis + Niacinamide serum 30ml' = Glow Serum: Propolis + Niacinamide (official name used). EAN 8809657114960 not found on any page – identity from supplier name + size. 30ml: brand site, Cult Beauty, LF. Propolis 60% + niacinamide 2%: LF + Chemist Warehouse. BHA listed by brand + LF (LF 0.5% – % not used). Benefits, honey texture, how to use, AM/PM + sunscreen: brand, LF, Chemist Warehouse. Skin types (all, esp. enlarged pores/reactive, patch test) brand only. Brand-only cruelty-free/alcohol-free claims not used.")

# ---------------------------------------------------------------- 4 American Crew Whip Styling Cream 85g
item("Haircare", "0738678003190", "American Crew Whip Styling Cream 85g", AC, "Men", "20.49", 5,
     "Hair Cream", "85", "g", "hair-cream", GPC["hair-care"], {"product-form": ["Cream"]},
     [AC, "Men", "Haircare", "Styling Cream", "Light Hold", "Natural Finish", "Texture", "Men's Grooming"],
     ("American Crew Whip Styling Cream 85g – Men's Light Hold Hair Cream",
      "Shop American Crew Whip Styling Cream 85g for men. A light, airy whipped cream with pliable hold and natural shine for soft texture and separation."),
     "A light, airy styling cream – soft hold, natural shine and easy texture with a fresh minty scent.",
     "American Crew Whip Styling Cream 85g is a men's hair styler with a whipped, airy texture that gives light, pliable hold and a natural, low-shine finish. "
     "It adds subtle texture and separation without weighing hair down or leaving it sticky, so styles look effortless rather than \"done\". "
     "Glycerin, caprylic/capric triglyceride and castor seed oil help keep hair soft and manageable, while a fresh minty scent makes it a pleasant part of the morning routine. "
     "Work it through damp or dry hair for a relaxed, natural look that you can restyle with your fingers.",
     [keys(("Glycerin", "helps keep hair soft and moisturised"),
           ("Caprylic/capric triglyceride", "a lightweight emollient that adds smoothness without greasiness"),
           ("Castor seed oil", "helps condition and add a natural sheen")),
      how("Take a small amount and emulsify it between your palms.",
          "Work it evenly through damp or dry hair.",
          "Style with your fingers for a relaxed, textured finish; add a little more for extra control.")],
     [("Brand", AC), ("Product Name", "Whip Styling Cream"), ("Product Type", "Light-hold styling cream"),
      ("Size", "85g / 3 oz"), ("Gender", "Men"), ("Hold / Shine", "Light, pliable hold; natural (low) shine"),
      ("Scent", "Fresh, minty"), ("Best For", "Relaxed, natural everyday styles with soft texture")],
     [("Feather-light feel", "the whipped texture spreads easily and never feels heavy, greasy or sticky."),
      ("Natural-looking finish", "low shine and soft separation for hair that looks styled but not stiff."),
      ("Restyle on the go", "pliable hold that you can rework with your fingers through the day."),
      ("Fresh start", "a clean, minty scent that makes styling feel refreshing.")],
     [("How strong is the hold?", "Light and pliable. Whip is designed for soft texture and separation rather than firm control, so it suits relaxed, natural styles. For more hold, try a pomade or clay."),
      ("Will it make my hair shiny?", "No. It gives a natural, low-shine finish, so hair looks healthy and groomed rather than glossy."),
      ("Can I use it on wet hair?", "Yes. Work it through damp hair and let it dry for a soft, natural shape, or apply to dry hair for a little more texture.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 0738678003190 not found online; Superdrug UK (marketplace, unavailable) lists 'American Crew Men's Whip Styling Cream 85g' with EAN 0738678001547 – check the box barcode. Light/pliable hold, natural low shine, light airy whipped texture, emulsify + damp or dry hair, minty scent: brand site, Ulta, Superdrug. Ingredients glycerin, caprylic/capric triglyceride, castor seed oil: brand + Ulta INCI. Hair types (straight–wavy, fine–medium) brand only – not used. 85g: Superdrug, John Lewis (US site 3 oz). Gender Men = supplier. Not discontinued per brand/Ulta.")

# ---------------------------------------------------------------- 5 American Crew Precision Shave Gel 150ml
item("Haircare", "0669316406168", "American Crew Precision Shave Gel 150ml", AC, "Men", "19.49", 3,
     "Shaving Gel", "150", "ml", "shaving-cream", GPC["personal-care"], {"product-form": ["Gel"]},
     [AC, "Men", "Haircare", "Shave Gel", "Shaving", "Clear Gel", "Beard Shaping", "Men's Grooming"],
     ("American Crew Precision Shave Gel 150ml – Men's Clear Shave Gel",
      "Shop American Crew Precision Shave Gel 150ml for men. A clear, non-foaming shave gel with tea tree for a close, smooth shave and precise beard lines."),
     "A clear, non-foaming shave gel – see exactly where you shave for crisp lines and a smooth glide.",
     "American Crew Precision Shave Gel 150ml is a men's shave gel from the brand's Shave range, made for normal to fine beards. "
     "Its transparent, non-foaming formula lets you see the skin and hair as you shave, so you can follow edges, sculpt beard lines and tidy necklines with real accuracy. "
     "It helps the razor glide smoothly for a close shave with less irritation, and tea tree adds a fresh, clean feel. "
     "A thin layer is all you need, making it ideal both for a full clean shave and for detailed beard shaping.",
     [keys(("Tea tree", "gives a fresh, clean feel to the skin"),
           ("Clear gel base", "lets you see exactly where the blade is going"),
           ("Glide-enhancing formula", "helps the razor move smoothly for a close shave with less irritation")),
      how("Wet your face with warm water.",
          "Apply a thin layer of gel to the area you want to shave.",
          "Shave as usual, following your beard lines, then rinse with water.")],
     [("Brand", AC), ("Product Name", "Precision Shave Gel"), ("Product Type", "Clear, non-foaming shave gel"),
      ("Volume", "150ml / 5.1 fl oz"), ("Gender", "Men"), ("Beard Type", "Normal to fine beards"),
      ("Best For", "Clean shaves, sharp edges and detailed beard shaping")],
     [("See what you're doing", "the transparent gel shows every edge, so lines come out clean and even."),
      ("Smooth, close shave", "helps the razor glide easily, for comfort and less irritation."),
      ("Ideal for beard shaping", "perfect for sculpting cheek lines, necklines and goatees with confidence."),
      ("A little goes a long way", "only a thin layer is needed, so 150ml goes a long way.")],
     [("Why use a clear shave gel instead of foam?", "Because you can see through it. A clear, non-foaming gel shows exactly where the razor is going, which makes it much easier to keep beard edges, necklines and sideburns sharp and symmetrical."),
      ("Is it suitable for thick beards?", "It is made for normal to fine beards. For very coarse, dense hair, a richer shave cream or shave oil may give more cushion."),
      ("Do I need to use a lot?", "No. Apply a thin layer to wet skin – the gel does not need to lather, and too much would hide the clear view of your lines.")],
     "needs-review",
     "NEEDS REVIEW: supplier EAN 0669316406168 not found online; Superdrug's 'American Crew Shave Precision Shave Gel 150ml' shows EAN 0669316406090 – check the box barcode. 150ml: brand (5.1 oz/150ml), Superdrug, LF, Adore Beauty. Clear/transparent non-foaming, precise beard lines, close shave, smooth glide, less irritation: brand, Superdrug, Adore Beauty. Normal to fine beards: brand + Adore Beauty. Tea tree: brand + Adore Beauty (other ingredients single-source, not used). Skin types not stated by any source. Kept in Haircare as per supplier tab; taxonomy Shaving Creams. Gender Men = supplier.")

# ---------------------------------------------------------------- 6 Bobbi Brown Bronzing Powder 8g – 14 Elvis Duran
item("Makeup", "0716170134963", "Bobbi Brown Bronzing Powder 8g – 14 Elvis Duran", BB, "Unisex", "23.49", 2,
     "Bronzer", "8", "g", "bronzer", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Bronzer", "Bronzing Powder", "Elvis Duran", "Matte Bronzer", "Limited Edition"],
     ("Bobbi Brown Bronzing Powder 8g – 14 Elvis Duran Matte Bronzer",
      "Shop Bobbi Brown Bronzing Powder 8g in limited-edition 14 Elvis Duran. A shimmer-free, matte bronzer of red and brown tones for a natural-looking tan."),
     "A soft matte bronzer – red and brown tones blended for a natural, sun-kissed warmth without shimmer.",
     "Bobbi Brown Bronzing Powder 8g in shade 14 Elvis Duran is a limited-edition pressed bronzer, suitable for anyone who wants a natural-looking glow. "
     "The shade blends red and brown tones to mimic the warmth of a real tan, rather than an orange or muddy cast. "
     "Its soft matte, shimmer-free and mica-free finish gives warmth without sparkle, so it works for contouring as well as all-over bronzing. "
     "Sweep it where the sun naturally hits for a healthy, just-back-from-holiday look.",
     [how("Using a bronzer brush, sweep the powder over the apples of the cheeks, forehead, nose and chin – where the sun naturally hits.",
          "Blend well for a seamless finish.",
          "Finish with a light layer on the neck so the colour looks even.")],
     [("Brand", BB), ("Product Name", "Bronzing Powder"), ("Shade", "14 Elvis Duran (limited edition)"),
      ("Size", "8g"), ("Gender", "Unisex"), ("Finish", "Soft matte, shimmer-free and mica-free"),
      ("Shade Tones", "A blend of red and brown tones"), ("Best For", "Natural-looking bronzing and soft contouring all year round")],
     [("A tan that looks real", "red and brown tones combine to mimic a natural glow rather than an obvious bronzer stripe."),
      ("Shimmer-free by design", "a soft matte finish that warms the face without glitter – ideal for contouring too."),
      ("Collector's shade", "a limited-edition compact that is no longer widely available."),
      ("Fits every make-up bag", "a slim 8g compact that is easy to carry for touch-ups.")],
     [("Is this bronzer matte or shimmery?", "It is matte. The Elvis Duran shade is shimmer-free and mica-free, giving a soft, natural warmth with no sparkle."),
      ("Can I use it to contour?", "Yes. Because it has no shimmer, it can be used to softly sculpt under the cheekbones and along the jaw as well as for all-over bronzing."),
      ("Is it a limited edition?", "Yes. Elvis Duran is a limited-edition shade of Bobbi Brown's Bronzing Powder, so stock is limited.")],
     "done",
     "EAN 716170134963 matched Amazon.de 'Bronzing Powder by Bobbi Brown 14 Elvis Duran 8g' (search title; page blocks bots). Limited edition, 8g, soft matte/shimmer-free, mica-free, red + brown tones mimic natural tan, how to use: John Lewis (limited edition, no longer available) + Sephora India. JL spec table says 'Radiance' finish – contradicts its own matte text; matte used. Buildable/all skin tones Sephora India only – not used. Colour depth (light/medium/deep) not confirmed – not stated. Elvis Duran tie-in not explained by any source – not stated. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 7 Bobbi Brown Cheek Glow Palette 8.8g – Bronze Sun + Milk Chocolate
item("Makeup", "0716170176215", "Bobbi Brown Cheek Glow Palette 8.8g – Bronze Sun + Milk Chocolate", BB, "Unisex", "23.49", 2,
     "Cream Blush Palette", "8.8", "g", "blush", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Blush", "Cream Blush", "Highlighter", "Cheek Palette", "Limited Edition"],
     ("Bobbi Brown Cheek Glow Palette 8.8g – Bronze Sun + Milk Chocolate",
      "Shop Bobbi Brown Cheek Glow Palette in Bronze Sun + Milk Chocolate. A limited-edition duo of creamy Pot Rouge blush and cream illuminator for a dewy glow."),
     "A creamy cheek duo – Pot Rouge blush and a glowing cream illuminator in warm Bronze Sun and Milk Chocolate.",
     "Bobbi Brown Cheek Glow Palette 8.8g in Bronze Sun + Milk Chocolate is a limited-edition cheek palette, suitable for anyone who loves a fresh, dewy finish. "
     "It pairs two cream pans: the brand's Pot Rouge cream blush for soft, natural-looking colour, and a cream illuminator that catches the light on the high points of the face. "
     "Both melt in with your fingertips, so colour and glow blend seamlessly into the skin rather than sitting on top. "
     "Released as part of Bobbi Brown's spring 2017 collection, it is an easy way to build a healthy, lit-from-within look in one compact.",
     [("What's Inside", kd([("Pot Rouge cream blush", "creamy, blendable colour for the cheeks"),
                            ("Cream illuminator", "a luminous highlight for the cheekbones")])),
      how("Press a little blush onto your fingertips and blend it onto the apples of the cheeks.",
          "Tap the illuminator onto the tops of the cheekbones and blend the edges.",
          "Build up in thin layers for more colour or glow.")],
     [("Brand", BB), ("Product Name", "Cheek Glow Palette"), ("Shade", "Bronze Sun + Milk Chocolate (limited edition)"),
      ("Size", "8.8g (2 pans)"), ("Gender", "Unisex"), ("Formula", "Cream blush + cream illuminator"),
      ("Best For", "A fresh, dewy cheek look; spring and summer, or a warm glow all year")],
     [("Two-step glow", "blush and highlight in one compact, made to be worn together."),
      ("Melts into skin", "cream textures blend with your fingers for a natural, skin-like finish."),
      ("Warm, sun-kissed shades", "Bronze Sun and Milk Chocolate bring warmth to the face."),
      ("Collector's palette", "a limited-edition release that is no longer widely available.")],
     [("What's in the Cheek Glow Palette?", "Two cream pans: a Pot Rouge cream blush and a cream illuminator. There is no powder in the palette – both are cream formulas made to be blended with your fingertips."),
      ("How do I apply cream blush?", "Warm a little on your fingertip and press it onto the apples of your cheeks, then blend outwards. Add the illuminator on top of the cheekbones for glow."),
      ("Does it suit dry skin?", "Cream formulas tend to sit comfortably on drier skin, as they blend into the skin rather than sitting on top like powder.")],
     "needs-review",
     "NEEDS REVIEW: EAN 716170176215 not found on any page. Bronze Sun / Milk Chocolate = one of four spring 2017 limited-edition Cheek Glow Palette duos: Musings of a Muse + Chicprofile (No.03). Contents 2 cream pans – Pot Rouge cream blush + cream illuminator: Musings of a Muse, QVC, Cosmetify (TSUM: shimmer highlighter + cream blush). Which pan is the blush and which the illuminator NOT confirmed – not stated. 8.8g not stated directly (QVC 0.15 oz per pan ≈ 2 x 4.4g). How to use: Musings + Cosmetify. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Atelier Cologne Rose London Candle 180g
item("Bath & Body", "3614273475723", "Atelier Cologne Rose London Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Rose", "Floral"],
     ("Atelier Cologne Rose London Candle 180g – Rose Scented Candle",
      "Shop Atelier Cologne Rose London Candle 180g. An earthy rose scented candle of rose absolute, bergamot, ginger and guaiac wood, made in France."),
     "An earthy, modern rose candle – rose absolute brightened by bergamot and ginger over smooth guaiac wood.",
     "Atelier Cologne Rose London Candle 180g is a unisex scented candle that brings the house's modern take on rose into the home. "
     "Lit, it opens with a bright, zesty lift of bergamot and a spark of ginger that keeps the rose feeling fresh rather than sweet. "
     "At its centre, rich rose absolute gives the scent its velvety, natural-petal character. "
     "Guaiac wood grounds it with a smooth, slightly smoky warmth, creating the earthy, urban rose of the name. Made in France.",
     [("Scent", kd([("Character", "Floral · Earthy · Woody"), ("Signature notes", "Rose absolute, bergamot, ginger and guaiac wood")]))],
     [("Brand", ATC), ("Product Name", "Rose London Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.3 oz"), ("Gender", "Unisex"), ("Scent Family", "Floral · Earthy · Woody"),
      ("Made In", "France"), ("Best For", "Living rooms and bedrooms; cosy evenings all year round")],
     [("A rose with an edge", "ginger and guaiac wood give the rose an earthy, modern character – never powdery."),
      ("Instantly elegant", "fills the room with a refined floral scent that suits any style of home."),
      ("Made in France", "crafted in France by Atelier Cologne, the French fragrance house known for its colognes."),
      ("Ready-made gift", "a beautiful choice for rose lovers, housewarmings or a thoughtful thank-you.")],
     [("What does the Rose London candle smell like?", "Like a fresh, earthy rose: zesty bergamot and ginger first, then a velvety heart of rose absolute, settling on smooth, warm guaiac wood."),
      ("Is it a sweet rose scent?", "No. Bergamot, ginger and guaiac wood keep it crisp and earthy, so the rose feels natural and modern rather than sugary or powdery."),
      ("Which room is it best for?", "Its fresh yet earthy rose suits living rooms and bedrooms alike – elegant enough for entertaining, soft enough for a calm evening in.")],
     "done",
     "EAN 3614273475723 matched Jomashop + Walmart Business. 180g: Selfridges, Space NK, Beautylish. Notes: rose absolute (all sources); bergamot (Selfridges + Space NK); ginger + guaiac wood (Space NK + Beautylish). Patchouli (Selfridges only) and vanilla (Space NK only) left out. Origin words (Turkish rose, Calabrian bergamot) not used. 'Earthy rose': Space NK + Beautylish. Made in France: Selfridges + Beautylish. Burn time, wax and wick only on one weak source – not stated.")

# ---------------------------------------------------------------- 9 Atelier Cologne Vanille Tribeca Candle 180g
item("Bath & Body", "3614273475761", "Atelier Cologne Vanille Tribeca Candle 180g", ATC, "Unisex", "37.49", 5,
     "Candle", "180", "g", "candle", GPC["candle"], {},
     [ATC, "Unisex", "Bath & Body", "Candle", "Scented Candle", "Home Fragrance", "Vanilla", "Spicy"],
     ("Atelier Cologne Vanille Tribeca Candle 180g – Vanilla Scented Candle",
      "Shop Atelier Cologne Vanille Tribeca Candle 180g. A warm, cosy vanilla scented candle with a sweet, softly spiced character, made in France."),
     "A warm, comforting vanilla candle – rich and sweet, with a soft hint of spice.",
     "Atelier Cologne Vanille Tribeca Candle 180g is a unisex scented candle that brings the house's warm vanilla into the home. "
     "Lit, it fills the room with a rich, creamy vanilla that feels cosy and inviting. "
     "A subtle touch of spice keeps the sweetness rounded and grown-up rather than sugary, giving the scent a gentle warmth that lingers. "
     "Made in France, it is a calming choice for winding down at the end of the day.",
     [("Scent", kd([("Character", "Sweet · Warm · Spicy"), ("Signature note", "Rich vanilla with hints of spice")]))],
     [("Brand", ATC), ("Product Name", "Vanille Tribeca Candle"), ("Product Type", "Scented candle"),
      ("Weight", "180g / 6.3 oz"), ("Gender", "Unisex"), ("Scent Family", "Gourmand · Spicy"),
      ("Made In", "France"), ("Best For", "Cosy evenings; autumn and winter")],
     [("Comfort in a candle", "rich vanilla creates an instantly warm, welcoming mood."),
      ("Sweet, not sugary", "a hint of spice keeps the vanilla smooth and sophisticated."),
      ("Made in France", "crafted in France by Atelier Cologne, the French fragrance house known for its colognes."),
      ("Easy to gift", "a crowd-pleasing vanilla scent that suits almost any home.")],
     [("What does the Vanille Tribeca candle smell like?", "Like a rich, creamy vanilla warmed with a gentle hint of spice – cosy and sweet without being sugary."),
      ("Is it good for winter?", "Yes. Its warm vanilla and soft spice make it especially comforting on dark autumn and winter evenings, though it is gentle enough to enjoy all year."),
      ("Is it a good gift for someone who loves vanilla?", "Definitely. Vanilla is one of the most widely loved scents, and the elegant Atelier Cologne candle makes it a polished present for a housewarming or birthday.")],
     "needs-review",
     "NEEDS REVIEW: no brand or major-retailer note list found. EAN 3614273475761 matched Jomashop + Symphonya. 180g + made in France: Symphonya + Cosmetify. Vanilla: all sources; 'spicy' character: Cosmetify ('spicy and sweet') + The Beauty Store ('hints of spices'). Jasmine only on two weak sources (Notino auto-generated, Glow Empire) – not used; description kept general (vanilla + hint of spice). Burn time, wax, wick not confirmed – not stated.")

write_outputs(".")
