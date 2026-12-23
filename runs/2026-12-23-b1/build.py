import sys; sys.path.insert(0, "/home/claude/ambient-beauty-images/workflow")
from lib import *
AW = " Awaiting photos."

def item(cat_name, bc, title, vendor, gender, price, qty, form, size, unit, cat, gpc, mf, tags, seo, hook, opening, blocks,
         specs, love, faqs, status, note, ptype=None):
    add(cat_name=cat_name, bc=bc, title=title, vendor=vendor, type=ptype or cat_name, gender=gender, cat=TAXON[cat],
        price=price, cmp=None, qty=qty, form=form, size=size, unit=unit, gpc=gpc, tags=tags, seo=seo, mf=mf,
        desc=std_body(hook, opening, blocks, specs, love, faqs), status=status, note=note + AW)

def frag(**k):
    k["note"] = k["note"] + AW
    FS(**k)

def keys(*pairs): return ("Key Ingredients", kd(list(pairs)))
def how(*steps): return ("How to Use", ul(list(steps)))
def inside(*items): return ("What's Inside", ul(list(items)))
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
DA, DI, DK, DG, EL, AV = "Davidoff", "Diesel", "DKNY", "Dolce & Gabbana", "Elemis", "Aveda"

# ---------------------------------------------------------------- 1 Davidoff Cool Water Gift Set
frag(bc="3616304197437", vendor=DA, title="Davidoff Cool Water Eau de Toilette 125ml Gift Set with Aftershave Balm and Shower Gel", gender="Men", size="125", price="35.49", qty=5,
     pyr=[("Top", "Coriander, Mint"), ("Heart", "Lavender"), ("Base", "Amber")],
     family="Aromatic · Fougère", best_for="Daytime, work and warm weather – spring and summer especially – and Christmas or birthday gifting",
     hook="The classic cool, aromatic fougère – fresh mint and coriander over lavender and warm amber – boxed with its matching balm and shower gel.",
     opening="The Davidoff Cool Water Gift Set brings together the 125ml Eau de Toilette for men with a 75ml aftershave balm and a 75ml shower gel from the same line. "
             "First launched in 1988 and created by perfumer Pierre Bourdon, Cool Water opens with a brisk, invigorating rush of mint and coriander that gives the scent its famous chilled, sea-air freshness. "
             "Aromatic lavender then comes through at the heart, keeping it clean and crisp. "
             "As it settles, warm amber rounds off the freshness so the fragrance stays smooth on the skin rather than sharp. "
             "With the shower gel and balm in the same scent, it is easy to build a complete grooming routine around it.",
     love=[("A complete routine", "fragrance, aftershave balm and shower gel in one ready-to-give box."),
           ("A true modern classic", "the cool aromatic signature that has defined fresh men's fragrance since 1988."),
           ("Easy everyday wear", "clean and refreshing enough for the office, the gym or a summer's day."),
           ("The full-size bottle", "a generous 125ml of the Eau de Toilette in the iconic blue bottle.")],
     faqs=[("What is in the Cool Water Gift Set?", "A 125ml Cool Water Eau de Toilette spray, a 75ml Cool Water aftershave balm and a 75ml Cool Water shower gel."),
           ("What does Cool Water smell like?", "Like a cool breeze off the sea: bright, minty and herbal at first, then clean lavender, finishing on a soft, warm amber."),
           ("When is the best time to wear it?", "It is at its best in the daytime and in warmer months, when its fresh, aromatic character feels most refreshing – but it is easy enough to wear all year.")],
     note="EAN 3616304197437 = eBay + Perfume Paradise + Fragmantic (125ml EDT + 75ml aftershave balm + 75ml shower gel); contents also = Notino UK. Balm (not lotion) = eBay + Perfume Paradise + Notino. "
          "Notes = The Perfume Shop + Boots core pyramid (coriander, mint / lavender / amber); Notino/Fragmantic put lavender in top and add rosemary, jasmine, geranium, sandalwood, musk, cedar – left out. "
          "Aromatic fougère = TPS + Boots. 1988 + Pierre Bourdon = TPS/Cosmetics Business/Premium Beauty News. Men = supplier + sources.",
     seo_t="Davidoff Cool Water Eau de Toilette 125ml Gift Set – Men's Aromatic",
     seo_d="Shop the Davidoff Cool Water Gift Set for men: 125ml EDT, 75ml aftershave balm and 75ml shower gel. A fresh aromatic fougère. Free UK delivery over £40.",
     of=["Aromatic", "Fougere", "Fresh"], fr=["Lavender", "Fresh"], pname="Cool Water Gift Set",
     volume="125ml Eau de Toilette + 75ml Aftershave Balm + 75ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 2 Diesel D Red EDP 100ml
frag(bc="3614273924450", vendor=DI, title="Diesel D Red Eau de Parfum 100ml", gender="Unisex", size="100", price="39.99", qty=5,
     pyr=[("Top", "Red Grapefruit"), ("Heart", "Lavender"), ("Base", "Sandalwood")],
     family="Fougère · Aromatic · Woody", best_for="Everyday wear, days out and evenings, all year round",
     hook="An energising modern fougère – zesty red grapefruit and lavender settling onto smooth, creamy sandalwood.",
     opening="Diesel D Red Eau de Parfum 100ml is a modern fougère fragrance from Diesel, launched in 2024, and listed here as unisex. "
             "It opens with juicy red grapefruit, bright and slightly bitter, for an instantly energising lift. "
             "Lavender from Provence takes over at the heart, giving the scent its clean, aromatic fougère backbone. "
             "It dries down on warm sandalwood, which softens the freshness and leaves a smooth, sensual trail – the balance of clean freshness and warmth that defines D Red. "
             "As an eau de parfum, it is made to last well through the day.",
     love=[("Fresh meets warm", "a bright grapefruit opening that settles into soft, creamy woods."),
           ("Simple, confident pyramid", "three clear notes that are easy to wear and easy to love."),
           ("Rebellious bottle", "a bold red bottle with a twisted Diesel logo and a cap embossed with a 'D', inspired by the rivets on Diesel jeans."),
           ("Day-to-night", "fresh enough for daytime, warm enough for an evening out.")],
     faqs=[("What does Diesel D Red smell like?", "Juicy and zesty at first, with red grapefruit, then clean and aromatic as lavender comes in, finishing warm and smooth on sandalwood."),
           ("Is D Red for men or women?", "Diesel markets D Red mainly to men, but its fresh-and-woody balance is easy for anyone to wear; we list it as unisex."),
           ("Is it the same as D Red Le Parfum?", "No. This is the original D Red Eau de Parfum. D Red Le Parfum is a separate, more intense version with a different scent.")],
     note="EAN 3614273924450 = Superdrug (D Red EDP 100ml); Notino UK + Escentual image filenames use the same number. Notes unanimous = Notino + Escentual + John Lewis + NST (red grapefruit / lavender (Provence = Escentual + JL) / sandalwood). "
          "Fougère = Escentual + Notino + NST (aromatic Notino). 2024 = Notino + NST launch post. Bottle (twisted logo, rivet 'D' cap) = Escentual + Notino + JL. Perfumer not found. "
          "GENDER: supplier says Unisex (kept); Superdrug/Notino/Escentual/John Lewis sell it as men's, only NST unisex – owner may want Men. D Red Le Parfum (2025) is a different product.",
     seo_t="Diesel D Red Eau de Parfum 100ml – Unisex Aromatic Fougère Fragrance",
     seo_d="Shop Diesel D Red Eau de Parfum 100ml. A fresh, energising fougère of red grapefruit, Provence lavender and sandalwood. Free UK delivery over £40.",
     of=["Fougere", "Aromatic", "Woody"], fr=["Citrus", "Lavender", "Sandalwood"], pname="D Red")

# ---------------------------------------------------------------- 3 Diesel Only The Brave Gift Set
frag(bc="3614273955485", vendor=DI, title="Diesel Only The Brave Eau de Toilette 125ml Gift Set with 2 x 75ml Shower Gel", gender="Men", size="125", price="53.99", qty=5,
     pyr=[("Top", "Mandarin, Lemon"), ("Heart", "Coriander, Violet, Rosemary"), ("Base", "Amber, Leather")],
     family="Woody · Oriental · Leather", best_for="Evenings, nights out and cooler months – and gifting at Christmas or birthdays",
     hook="A bold woody leather scent – bright mandarin and lemon, aromatic violet and rosemary, then warm amber and leather – with two matching shower gels.",
     opening="The Diesel Only The Brave Gift Set pairs the 125ml Eau de Toilette for men, first launched in 2009, with two 75ml shower gels in the same scent. "
             "It opens with a fresh citrus burst of mandarin and lemon that feels clean and energetic. "
             "The heart turns more aromatic and distinctive, as coriander and violet meet herbal rosemary. "
             "It dries down on warm amber and leather, giving the fragrance its strong, masculine, woody-oriental character. "
             "Using the shower gel first and then the fragrance is an easy way to build the scent for longer wear.",
     love=[("Two shower gels", "double the matching shower gel, so the scent lasts through more of the routine."),
           ("Fresh start, bold finish", "a citrus opening that turns into rich leather and amber."),
           ("The fist bottle", "the emblematic fist-shaped bottle, a symbol of strength and courage."),
           ("Generous size", "the large 125ml Eau de Toilette for plenty of wear.")],
     faqs=[("What is in the Only The Brave Gift Set?", "A 125ml Only The Brave Eau de Toilette spray and two 75ml Only The Brave shower gels."),
           ("What does Only The Brave smell like?", "Citrusy and bright to begin, then aromatic and slightly floral with coriander, violet and rosemary, finishing on warm, sensual amber and leather."),
           ("Is this the Eau de Toilette or the Eau de Parfum version?", "This set contains the original Only The Brave Eau de Toilette. A separate set with the Eau de Parfum also exists.")],
     note="EAN 3614273955485 = Perfumeria La Quinta (MX) + Achatmoinscher (125ml EDT + 2 x 75ml shower gel; Achatmoinscher retailer copy wrongly mentions 'Tattoo'); contents also = Notino UK DSL05728. No UK major barcode match. "
          "Notes = TPS + Notino + Osmoz + Boots, agreed only (mandarin, lemon / coriander, violet, rosemary / amber, leather); cedar (tier differs), labdanum, styrax, lavender, rose, benzoin left out. "
          "Woody oriental = Osmoz + Notino. 2009 = Osmoz + Tendance Parfums. Fist bottle = Osmoz + Tendance + Boots. Perfumers Osmoz only – left out. Men = supplier + sources.",
     seo_t="Diesel Only The Brave Eau de Toilette 125ml Gift Set – Men's Woody",
     seo_d="Shop the Diesel Only The Brave Gift Set for men: 125ml Eau de Toilette and 2 x 75ml shower gel. A woody leather scent with mandarin, violet and amber.",
     of=["Woody", "Oriental", "Leather"], fr=["Citrus", "Woody", "Oriental"], pname="Only The Brave Gift Set",
     volume="125ml Eau de Toilette + 2 x 75ml Shower Gel", **EDT)

# ---------------------------------------------------------------- 4 DKNY Be Delicious Gift Set 30ml + Pouch
frag(bc="0022548427026", vendor=DK, title="DKNY Be Delicious Eau de Parfum 30ml Gift Set with Pouch", gender="Women", size="30", price="30.99", qty=5,
     pyr=[("Top", "Apple, Cucumber, Grapefruit"), ("Heart", "Magnolia, Rose, Violet"), ("Base", "Sandalwood, White Amber, Woody Notes")],
     family="Fruity · Floral", best_for="Daytime, work and weekends, spring and summer – and an easy gift",
     hook="A crisp, juicy fruity floral – green apple and cucumber over magnolia and rose, with a soft sandalwood finish – paired with a handy pouch.",
     opening="The DKNY Be Delicious Gift Set pairs a 30ml Eau de Parfum for women with a pouch. "
             "Be Delicious opens with a fresh, mouth-watering bite of apple, cool cucumber and grapefruit, giving it its famously crisp, energetic start. "
             "The heart blossoms into soft florals – magnolia, rose and violet – keeping the scent bright and feminine. "
             "It settles onto sandalwood, white amber and gentle woods, so the juicy freshness is grounded in a smooth, creamy finish.",
     love=[("Bag-friendly size", "the 30ml bottle and pouch are easy to keep with you on the go."),
           ("Instantly uplifting", "a crisp apple-and-cucumber freshness that feels clean and modern."),
           ("The apple bottle", "Be Delicious's playful apple-shaped bottle makes it fun to give and to own."),
           ("Everyday easy", "light, fresh and wearable for work, weekends and warm days.")],
     faqs=[("What is in the Be Delicious Gift Set?", "A 30ml DKNY Be Delicious Eau de Parfum spray and a pouch."),
           ("What does Be Delicious smell like?", "Like biting into a crisp green apple: fresh and juicy with cool cucumber and grapefruit, then soft florals, drying down to creamy sandalwood."),
           ("Is it a good first gift for someone new to fragrance?", "Yes. Its fresh, fruity character is easy to like, and the 30ml size and pouch make it a nice, approachable present.")],
     note="EAN 0022548427026 NOT found online (unverified) – please check the box. Set contents (30ml EDP + pouch) = Cosmetify + PriceRunner; pouch not described in any source (material/size unknown). "
          "Notes = Next UK/IE + Tesco + Notino + Lookfantastic, agreed only (apple, cucumber, grapefruit / magnolia, rose, violet / sandalwood, white amber, woody notes); tuberose + lily of the valley (2 retailers only) left out; Notino puts magnolia in top. "
          "Fruity floral = Notino + Lookfantastic. Apple bottle = Notino. Perfumer/year not confirmed (Parfumo data unreliable – discarded). Women = supplier + sources.",
     seo_t="DKNY Be Delicious Eau de Parfum 30ml Gift Set – Women's Fruity Floral",
     seo_d="Shop the DKNY Be Delicious Gift Set for women: 30ml Eau de Parfum with pouch. A fruity floral of apple, cucumber and magnolia. Free UK delivery over £40.",
     of=["Fruity", "Floral", "Fresh"], fr=["Fruity", "Floral", "Fresh"], pname="Be Delicious Gift Set",
     volume="30ml / 1 fl oz Eau de Parfum + Pouch")

# ---------------------------------------------------------------- 5 D&G Devotion Pour Homme EDP 50ml
frag(bc="8054754404739", vendor=DG, title="Dolce & Gabbana Devotion Pour Homme Eau de Parfum 50ml", gender="Men", size="50", price="44.99", qty=1,
     pyr=[("Top", "Lemon"), ("Heart", "Coffee"), ("Base", "Patchouli")],
     family="Woody · Spicy", best_for="Evenings, dinners and cooler months – autumn and winter especially",
     hook="A warm, Italian-inspired woody spicy scent – sparkling lemon meeting rich coffee over deep patchouli.",
     opening="Dolce & Gabbana Devotion Pour Homme Eau de Parfum 50ml is a woody spicy fragrance for men, created by perfumer Olivier Cresp. "
             "It opens on bright Italian lemon, zesty and sunny, for a fresh and uplifting first impression. "
             "At the heart, roasted coffee brings depth and a smooth, slightly bitter warmth that makes the scent feel rich and intimate. "
             "It dries down on earthy patchouli, which gives it a sensual, lasting woody base. "
             "The contrast between the lemon's brightness and the coffee's warmth is what makes Devotion feel both elegant and comforting.",
     love=[("Bright meets rich", "Italian lemon and dark coffee create a striking, memorable contrast."),
           ("Evening elegance", "warm and refined for dinners, dates and special occasions."),
           ("Sacred Heart bottle", "the signature Devotion bottle with a silver Sacred Heart emblem that matches its silver cap."),
           ("A considered gift", "a stylish designer fragrance that looks as good as it smells.")],
     faqs=[("What does Devotion Pour Homme smell like?", "Like an Italian espresso with a twist of lemon: fresh and zesty at first, then warm, smooth coffee, settling into deep, earthy patchouli."),
           ("When should I wear it?", "Its warm coffee and patchouli make it ideal for evenings and cooler months, though the lemon keeps it fresh enough for daytime too."),
           ("Is this the Eau de Parfum or the Parfum?", "This is Devotion Pour Homme Eau de Parfum. Dolce & Gabbana also makes a separate, more intense Devotion Parfum for men with a different composition.")],
     note="EAN 8054754404739 = Superdrug + Glam4u (Devotion for Men EDP 50ml). Notes unanimous = Escentual + Harrods + Sephora UK + Glam4u + NST (lemon / coffee / patchouli; 'Italian' lemon = Glass Magazine + NSSG). "
          "Woody spicy = D&G UK + Escentual + Sephora UK. Perfumer Olivier Cresp = Escentual + LF + NST. Bottle = D&G + Harrods + Glass Mag. Launch year left out (early 2025). D&G news page notes are for the Parfum – not used. Men = supplier + sources.",
     seo_t="Dolce & Gabbana Devotion Pour Homme Eau de Parfum 50ml – Men's",
     seo_d="Shop Dolce & Gabbana Devotion Pour Homme 50ml Eau de Parfum for men. A woody spicy scent of Italian lemon, coffee and patchouli. Free UK delivery over £40.",
     of=["Woody", "Spicy"], fr=["Woody", "Spicy", "Citrus"], pname="Devotion Pour Homme")

# ---------------------------------------------------------------- 6 D&G Dolce Garden EDP 75ml
frag(bc="8057971184590", vendor=DG, title="Dolce & Gabbana Dolce Garden Eau de Parfum 75ml", gender="Women", size="75", price="48.49", qty=5,
     pyr=[("Top", "Magnolia, Neroli, Mandarin"), ("Heart", "Coconut, Frangipani, Ylang-Ylang"), ("Base", "Vanilla, Almond Milk, Sandalwood")],
     family="Floral · Gourmand", best_for="Summer days, holidays and relaxed evenings – spring and summer especially",
     hook="A sunny floral gourmand – frangipani and creamy coconut over soft vanilla and almond milk.",
     opening="Dolce & Gabbana Dolce Garden Eau de Parfum 75ml is a floral gourmand fragrance for women, created by perfumer Violaine Collas and launched in 2018. "
             "It opens with magnolia, neroli and Italian mandarin, a fresh and luminous start that feels like a Mediterranean garden in the sun. "
             "The heart becomes softly tropical, with creamy coconut, frangipani and ylang-ylang. "
             "It dries down on vanilla, almond milk and sandalwood, a warm, milky-sweet base that gives the scent its gourmand comfort. "
             "As an eau de parfum, it is made to last well on the skin.",
     love=[("Holiday in a bottle", "coconut and frangipani bring a sunny, tropical feel to every day."),
           ("Sweet but soft", "vanilla and almond milk give gentle, creamy warmth rather than heavy sweetness."),
           ("A pretty pink flacon", "a pastel-pink bottle topped with a sculpted flower cap."),
           ("Lovely to give", "a cheerful, feminine fragrance for birthdays and celebrations.")],
     faqs=[("What does Dolce Garden smell like?", "Like a sunlit garden by the sea: fresh citrus and blossom first, then creamy coconut and frangipani, melting into a warm vanilla and almond-milk finish."),
           ("Is it very sweet?", "It is sweet in a soft, creamy way. The fresh mandarin and neroli opening and sandalwood base keep it balanced rather than sugary."),
           ("When is the best time to wear it?", "It shines in spring and summer and on holiday, but its creamy warmth also makes it a comforting choice on cooler days.")],
     note="EAN 8057971184590 = Superdrug (Dolce Garden EDP 75ml); D&G brand page URL contains the same digits. Notes = Superdrug + Lookfantastic (identical tiers), Scentadvice same groups (magnolia, neroli, mandarin / coconut, frangipani, ylang-ylang / vanilla, almond milk, sandalwood); NST/AE World omit ylang-ylang. "
          "Floral gourmand = D&G + Superdrug + Scentadvice. Violaine Collas = NST + AE World + Scentadvice; 2018 = Scentadvice + NST. Pink bottle + flower cap = D&G + Superdrug + Sephora ES. Women = supplier + sources.",
     seo_t="Dolce & Gabbana Dolce Garden Eau de Parfum 75ml – Women's Floral",
     seo_d="Shop Dolce & Gabbana Dolce Garden 75ml Eau de Parfum for women. A floral gourmand of frangipani, coconut and vanilla. Free UK delivery over £40.",
     of=["Floral", "Gourmand"], fr=["Floral", "Vanilla"], pname="Dolce Garden")

# ---------------------------------------------------------------- 7 Elemis Sensitive Cleansing Wash 200ml
item("Skincare", "0641628003020", "Elemis Sensitive Cleansing Wash 200ml", EL, "Women", "31.49", 5,
     "Cleansing Gel", "200", "ml", "face-cleanser", GPC["skin-care"], {"product-form": ["Gel"]},
     [EL, "Women", "Skincare", "Face Wash", "Cleanser", "Sensitive Skin", "Dry Skin", "Soothing"],
     ("Elemis Sensitive Cleansing Wash 200ml – Gentle Face Wash",
      "Shop Elemis Sensitive Cleansing Wash 200ml, a gentle gel face wash with thyme, German chamomile and lady's mantle for sensitive and dry skin."),
     "A gentle gel face wash that cleanses and calms sensitive, dry skin without feeling harsh.",
     "Elemis Sensitive Cleansing Wash 200ml is a daily gel cleanser for women with sensitive, dry or delicate skin. "
     "It lathers gently with water to purify the skin, while helping it keep its moisture so it never feels stripped or tight. "
     "Thyme, German chamomile and lady's mantle in a milk protein base help comfort and balance the skin as it cleanses. "
     "Skin is left feeling clean, calm and soft, with a healthy-looking radiance.",
     [keys(("Thyme", "a herbal extract that helps purify the skin."),
           ("German chamomile", "known for its soothing, comforting properties."),
           ("Lady's mantle", "a botanical extract included to help calm and balance."),
           ("Milk protein base", "helps the formula cleanse gently while caring for moisture.")),
      how("Use morning and evening.",
          "Massage a pea-sized amount into damp face and neck, adding water to build a light lather.",
          "Rinse thoroughly with warm water and pat dry.",
          "Avoid contact with the eyes.")],
     [("Brand", EL), ("Product Name", "Sensitive Cleansing Wash"), ("Product Type", "Gel face wash"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Sensitive, dry and delicate skin"),
      ("Key Ingredients", "Thyme, German chamomile, lady's mantle, milk protein"), ("Best For", "Daily morning and evening cleansing")],
     [("Gentle on sensitive skin", "cleanses thoroughly without a harsh, stripped feeling."),
      ("Calming botanicals", "chamomile, thyme and lady's mantle help soothe and comfort."),
      ("Keeps moisture in", "a good match for dry skin that dislikes foaming cleansers."),
      ("A little goes a long way", "a pea-sized amount is enough for the face and neck.")],
     [("Is it suitable for sensitive skin?", "Yes, it is made specifically for sensitive and dry skin. It does contain fragrance, so if your skin is very reactive, patch test first."),
      ("Will it leave my skin feeling tight?", "It is designed to cleanse while helping skin keep its moisture, so it should leave your face feeling soft and comfortable rather than tight."),
      ("Can I use it twice a day?", "Yes. It is gentle enough for morning and evening use as part of your daily routine.")],
     "done",
     "EAN 0641628003020 = Superdrug (200ml). Name/200ml = Superdrug + John Lewis + Lookfantastic. Gel lathering = JL + Escentual ('low-foaming gel'). Sensitive/dry/delicate skin = Superdrug + JL. "
     "Thyme, German chamomile, lady's mantle in milk protein base = JL + LF + Superdrug. How to use (pea-sized, lather, rinse warm water) = JL + Superdrug; avoid eyes = Superdrug. Contains fragrance (Superdrug INCI). "
     "Escentual data contradictory (fragrance-free/collagen/oil) – not used. Supplier gender Women kept.")

# ---------------------------------------------------------------- 8 Elemis Soothing Apricot Toner 200ml
item("Skincare", "0641628401888", "Elemis Soothing Apricot Toner 200ml", EL, "Women", "27.99", 5,
     "Toning Lotion", "200", "ml", "face-toner", GPC["skin-care"], {"product-form": ["Liquid"]},
     [EL, "Women", "Skincare", "Face Toner", "Toner", "Sensitive Skin", "Hydrating", "Soothing"],
     ("Elemis Soothing Apricot Toner 200ml – Toner for Sensitive Skin",
      "Shop Elemis Soothing Apricot Toner 200ml, a refreshing spray toner with apricot, Sweet Betty and vitamins A, B and C that soothes sensitive skin."),
     "A refreshing spray toner that soothes, hydrates and leaves sensitive skin feeling cool and comforted.",
     "Elemis Soothing Apricot Toner 200ml is a vitamin-rich face toner for women with sensitive skin. "
     "Used after cleansing, it gently purifies and calms, helping to remove any last traces while leaving the skin feeling cooled and refreshed. "
     "Apricot extract helps moisturise, Sweet Betty brings natural saponins for gentle cleansing and soothing, and vitamins A, B and C support a hydrated, radiant look. "
     "The pump spray can be used with a cotton pad or as a quick facial spritz.",
     [keys(("Apricot fruit extract", "helps moisturise and soften the skin."),
           ("Sweet Betty (soapwort) extract", "natural saponins with gentle cleansing and soothing properties."),
           ("Vitamins A, B and C", "vitamin C for a brighter look, vitamin B to help boost hydration.")),
      how("Use morning and evening after cleansing.",
          "Spray 2–3 pumps onto a cotton pad and sweep gently over the face and neck.",
          "Or mist directly onto the face as a refreshing spritz.",
          "If it gets into the eyes, rinse thoroughly with water.")],
     [("Brand", EL), ("Product Name", "Soothing Apricot Toner"), ("Product Type", "Hydrating pump-spray toner"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Women"), ("Skin Type", "Sensitive skin"),
      ("Key Ingredients", "Apricot extract, Sweet Betty extract, vitamins A, B and C"), ("Best For", "Daily toning after cleansing")],
     [("Instantly refreshing", "leaves skin feeling cool and revived after cleansing."),
      ("Kind to sensitive skin", "a soothing formula designed for delicate complexions."),
      ("Two ways to use", "sweep on with a cotton pad or spritz as a quick refresh."),
      ("Vitamin boost", "vitamins A, B and C help skin look hydrated and radiant.")],
     [("What does a toner do in my routine?", "It finishes off cleansing by removing any last traces and refreshes the skin, leaving it ready for your serum or moisturiser."),
      ("Can I spray it straight onto my face?", "Yes. You can mist it directly onto the face as a refreshing spritz, or spray it onto a cotton pad and sweep over the face and neck."),
      ("Is it suitable for sensitive skin?", "It is designed for sensitive skin. It contains fragrance, so patch test first if your skin is very reactive.")],
     "done",
     "EAN 0641628401888 = Superdrug (200ml). Name/200ml = Superdrug + Lookfantastic + Cult Beauty + Escentual. Spray toner, sensitive skin = LF + Superdrug. "
     "Apricot, Sweet Betty saponins, vitamins A/B/C = LF (+ saponins Superdrug); glycerin INCI. How to use (2–3 pumps on pad or spritz, AM/PM) = LF only (Superdrug gives none). Contains fragrance (LF + Superdrug + Escentual INCI). "
     "Alcohol-/paraben-free (Escentual only) and eye-area claim left out. Supplier gender Women kept.")

# ---------------------------------------------------------------- 9 Aveda Nutriplenish Curl Gelée 200ml
item("Haircare", "0018084031070", "Aveda Nutriplenish Curl Gelée 200ml", AV, "Unisex", "33.49", 5,
     "Hair Gel", "200", "ml", "hair-gel", GPC["hair-care"], {"product-form": ["Gel"]},
     [AV, "Unisex", "Haircare", "Hair Gel", "Curl Gel", "Nutriplenish", "Curly Hair", "Frizz Control", "Vegan"],
     ("Aveda Nutriplenish Curl Gelée 200ml – Hydrating Curl Defining Gel",
      "Shop Aveda Nutriplenish Curl Gelée 200ml, a vegan hydrating curl gel with pomegranate, coconut and mango that defines curls and fights frizz."),
     "A hydrating curl gel that defines waves, curls and coils with a light, frizz-free hold.",
     "Aveda Nutriplenish Curl Gelée 200ml is a unisex hydrating styling gel for wavy, curly and coily hair. "
     "It blends the definition of a gel with the softness of a leave-in conditioner, so curls form consistently with shine and a light hold rather than crunch. "
     "A superfood complex of pomegranate seed oil, certified organic coconut oil and mango butter helps hydrate as it styles, and it offers up to 24 hours of humidity defence and frizz reduction (lab tested on tresses). "
     "Ideal for wash-and-go styles and twist-outs, it helps curls look defined, elongated and full of life.",
     [keys(("Pomegranate seed oil", "part of the superfood complex that helps nourish curls."),
           ("Certified organic coconut oil", "helps hydrate and soften."),
           ("Mango butter", "adds moisture for smooth, touchable definition.")),
      how("Apply evenly to wet hair from roots to ends.",
          "Glide down the lengths to elongate curls, or scrunch to define.",
          "Air-dry or diffuse.",
          "Once completely dry, shake at the roots and scrunch to soften any hold.")],
     [("Brand", AV), ("Product Name", "Nutriplenish Curl Gelée"), ("Product Type", "Hydrating curl-defining gel"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "Wavy, curly and coily hair; safe for colour-treated hair"),
      ("Key Ingredients", "Pomegranate seed oil, organic coconut oil, mango butter"), ("Hold", "Light"), ("Best For", "Wash-and-go styles and twist-outs")],
     [("Definition without crunch", "light hold with the softness of a leave-in conditioner."),
      ("Frizz defence", "up to 24 hours of humidity resistance (lab tested on tresses)."),
      ("Hydration as you style", "pomegranate, coconut and mango help keep curls moisturised."),
      ("Vegan formula", "a vegan, Leaping Bunny approved curl gel.")],
     [("Will it make my curls crunchy?", "No. It gives a light hold, and once your hair is fully dry you can scrunch out any remaining hold for soft, defined curls."),
      ("Which hair types is it for?", "It is designed for waves, curls and coils, and it is safe for colour-treated and chemically processed hair."),
      ("Does it help with frizz in humid weather?", "Yes. Aveda reports up to 24 hours of humidity defence and frizz reduction in laboratory testing on hair tresses.")],
     "done",
     "EAN 0018084031070 = eBay UPC + Next ingredient PDF (18084031070). Brand name 'Nutriplenish Curl Gelée' (supplier 'Hair Curl Gelée') 200ml = aveda.com + Lookfantastic. Pomegranate seed oil, organic coconut oil, mango butter = aveda.com + LF. "
     "24h humidity/frizz (lab tested) + how to use = aveda.com + LF. Vegan = aveda.com + LF; Leaping Bunny = aveda.com (LF shows Cruelty Free Intl). Hair type wavy/curly/coily = LF (aveda.com 'all'); colour-safe = aveda.com. "
     "96% naturally derived + PCR tube = aveda.com only – left out. aveda.co.uk page not reachable (US site used). Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 10 Aveda Nutriplenish Leave-In Conditioner 200ml
item("Haircare", "0018084014516", "Aveda Nutriplenish Leave-In Conditioner 200ml", AV, "Unisex", "33.49", 5,
     "Conditioner", "200", "ml", "conditioner", GPC["conditioner"],
     {"conditioner-effect": ["Detangling", "Shine"]},
     [AV, "Unisex", "Haircare", "Conditioner", "Leave-In Conditioner", "Nutriplenish", "Hydrating", "Heat Protection", "Vegan"],
     ("Aveda Nutriplenish Leave-In Conditioner 200ml – Hydrating Spray",
      "Shop Aveda Nutriplenish Leave-In Conditioner 200ml, a vegan leave-in spray with pomegranate oil that hydrates, detangles and protects from heat."),
     "A lightweight leave-in conditioning mist that hydrates, detangles and protects hair from heat.",
     "Aveda Nutriplenish Leave-In Conditioner 200ml is a unisex, no-rinse conditioning spray for all hair types and textures. "
     "A light mist leaves hair soft, smooth, tangle-free and easier to manage, helping to tame frizz and knots. "
     "Its superfood complex of omega-rich pomegranate seed oil and sand ginger hydrates, while a naturally derived UV filter from sand ginger and thermal protection up to 232°C (450°F) help defend hair while you style. "
     "Use it on damp hair after washing, or on dry hair whenever it needs extra nourishment.",
     [keys(("Pomegranate seed oil", "rich in omega-5, part of the superfood complex that hydrates hair."),
           ("Sand ginger", "provides a naturally derived UV filter."),
           ("Sunflower seed oil and jojoba esters", "help condition and soften.")),
      how("Shake well.",
          "Lightly mist onto clean, damp hair – or dry hair for added nourishment. Do not rinse.",
          "Fine to medium hair: apply from mid-lengths to ends. Thick or highly textured hair: apply from roots to ends.",
          "Detangle and style as usual.")],
     [("Brand", AV), ("Product Name", "Nutriplenish Leave-In Conditioner"), ("Product Type", "Leave-in conditioning spray"),
      ("Volume", "200ml / 6.8 fl oz"), ("Gender", "Unisex"), ("Hair Type", "All hair types and textures; safe for colour-treated hair"),
      ("Key Ingredients", "Pomegranate seed oil, sand ginger, sunflower seed oil"), ("Heat Protection", "Up to 232°C / 450°F"), ("Best For", "Daily hydration and detangling before styling")],
     [("Effortless detangling", "a quick mist leaves hair smooth and easier to comb through."),
      ("Heat and UV defence", "thermal protection up to 232°C plus a naturally derived UV filter."),
      ("Deep, lasting hydration", "Aveda reports up to 72 hours of hydration."),
      ("Vegan and Leaping Bunny approved", "a vegan formula from a cruelty-free brand.")],
     [("Do I rinse it out?", "No. It is a leave-in conditioner: mist it onto damp or dry hair and style as usual."),
      ("Can I use it before heat styling?", "Yes. It provides thermal protection up to 232°C (450°F), so it is a good first step before blow-drying or using hot tools."),
      ("Will it weigh down fine hair?", "It is a lightweight mist. For fine to medium hair, Aveda recommends applying it from the mid-lengths to the ends only.")],
     "done",
     "GTIN 0018084014516 = Qogita (6.7 oz / 200ml); Next PDF AF1724 shows same EAN labelled 30ml (other Next 30ml PDF has a different EAN – likely Next error); please check the pack is 200ml. "
     "Name/200ml = aveda.com + Lookfantastic + Selfridges. Pomegranate seed oil + sand ginger (aveda.com), UV filter + heat protection (aveda.com + LF), 450°F / 72h hydration = aveda.com. "
     "Leave-in mist, detangling, frizz = aveda.com + LF; how to use = aveda.com + LF + Selfridges; all hair types + colour-safe = aveda.com + LF + Selfridges. Vegan + Leaping Bunny = aveda.com + LF. "
     "98% naturally derived + PCR bottle (aveda.com only) and silicone/sulphate-free (Selfridges only) left out. Supplier gender Unisex kept.")

for p in P: print(len(p["seo"][0]), len(p["seo"][1]), p["title"])
write_outputs()
