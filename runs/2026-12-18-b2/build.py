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
F1, GV, BB, YL = "F1 Parfums", "Givenchy", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
F1BOTTLE = "the chassis-shaped bottle designed by Ross Lovegrove, which sits on a stand inspired by an F1 tyre"

PS = "Pendora Scents"
PSN = " Pendora Scents is a house of Paris Corner, a fragrance company from the UAE."

# ---------------------------------------------------------------- 1 Givenchy Irresistible Rose Velvet EDP 80ml
frag(bc="3274872447561", vendor=GV, title="Givenchy Irresistible Rose Velvet Eau de Parfum 80ml", gender="Women",
     size="80", price="56.49", qty=5,
     pyr=[("Top", "Blackcurrant Bud, Pink Pepper, Neroli"), ("Heart", "Rose, Rose Water, Iris"), ("Base", "White Patchouli, Woody Notes")],
     family="Floral · Chypre · Musky", best_for="Evenings, special occasions and gifting, autumn and winter",
     hook="A plush, powdery rose with a chypre edge – rose water and iris softened over warm white patchouli.",
     opening="Givenchy Irresistible Rose Velvet Eau de Parfum 80ml is a floral chypre for women from the Irresistible collection, introduced in the UK in 2023. "
             "It opens with the green, slightly tart freshness of blackcurrant bud, lifted by pink pepper and neroli. "
             "The heart is all rose: rose and rose water are given a powdery texture by iris, which is where the velvet of the name comes from – a rose that feels soft and smooth rather than dewy. "
             "As it dries down, white patchouli and gentle woods wrap the rose in a warm, musky finish that stays close and elegant.",
     love=[("Rose with texture", "iris turns a fresh rose into something soft, powdery and grown-up."),
           ("A little more depth", "the patchouli base gives it a warmer, more evening-ready character than the classic Irresistible."),
           ("Dressing-table worthy", "a powder-pink lacquered bottle in a nude-pink box framed in rose metal."),
           ("An easy gift", "a refined rose that suits anyone who loves feminine florals with polish.")],
     faqs=[("What does Irresistible Rose Velvet smell like?", "Like rose petals dusted with powder – a fresh, fruity blackcurrant start, a soft rose and iris heart, then a warm, musky patchouli finish."),
           ("Is it more of a day or evening scent?", "It works for both, but its velvety rose and patchouli base feel especially at home in the evening and in the cooler months."),
           ("How does it compare to the original Irresistible?", "It keeps the collection's rose signature, but iris and white patchouli make it softer, more powdery and a little deeper than the fresh, bright original.")],
     note="EAN 3274872447561 = Superdrug UK (80ml EDP) + Givenchy US 80ml image file. Pyramid: blackcurrant bud = Givenchy + Notino + Fragrantica + Superdrug; pink pepper, neroli = Givenchy + Notino; rose, rose water = all four; iris = Fragrantica + Superdrug + Givenchy US text; white patchouli = Notino + Fragrantica + Givenchy US; woods = Givenchy US text + Fragrantica + Superdrug (Givenchy's formal pyramid omits iris and wood). "
          "Floral chypre musky = Givenchy + Notino. 2023 = Notino + Escentual (Fragrantica says 2022). Bottle = Givenchy GB/US + Fragrantica. Perfumer single-source – left out. Women = supplier.",
     seo_t="Givenchy Irresistible Rose Velvet Eau de Parfum 80ml – Women's Floral",
     seo_d="Shop Givenchy Irresistible Rose Velvet 80ml Eau de Parfum for women. A floral chypre of rose, iris and white patchouli. Free UK delivery over £40.",
     of=["Floral", "Musky", "Powdery", "Woody"], fr=["Floral", "Rose"], pname="Irresistible Rose Velvet", **EDP)

# ---------------------------------------------------------------- 2 Givenchy Very Irresistible EDP 80ml
frag(bc="3274872485006", vendor=GV, title="Givenchy Very Irresistible Eau de Parfum 80ml", gender="Women",
     size="80", price="56.99", qty=5,
     pyr=[("Top", "Star Anise, Blackcurrant Bud, Violet Leaf"), ("Heart", "Rose Bouquet, Magnolia Leaf"), ("Base", "Patchouli, Vanilla")],
     family="Floral · Aromatic", best_for="Evenings out, celebrations and gifting, all year round",
     hook="A radiant, modern rose with a twist – a bouquet of roses lit up by star anise and warmed with vanilla.",
     opening="Givenchy Very Irresistible Eau de Parfum 80ml is a floral aromatic perfume for women, the richer version of a Givenchy icon first created in 2003, now presented in a new faceted bottle. "
             "It opens with an unexpected spark of star anise, together with tangy blackcurrant bud and green violet leaf. "
             "A bouquet of roses blooms at the heart, freshened by magnolia leaf, giving the radiant, very feminine rose the line is famous for. "
             "The Eau de Parfum is deeper than the Eau de Toilette: patchouli and a sensual vanilla accord carry the rose into a warm, smooth drydown.",
     love=[("A signature rose", "the Very Irresistible rose-and-star-anise contrast, made warmer and richer."),
           ("Made for evenings", "patchouli and vanilla give it a sensual depth for nights out and celebrations."),
           ("A couture bottle", "the redesigned faceted bottle with prismatic lines and violet-coloured lacquer."),
           ("A classic to give", "a well-loved Givenchy fragrance that makes a safe, elegant present.")],
     faqs=[("What does Very Irresistible Eau de Parfum smell like?", "Like a fresh bunch of roses with a hint of aniseed sparkle, settling into a warm, slightly sweet vanilla and patchouli glow."),
           ("What is the difference between the Eau de Parfum and the Eau de Toilette?", "Both share the rose and star anise signature, but the Eau de Parfum adds patchouli and vanilla for a warmer, more intense and longer-lasting scent; the Eau de Toilette is fresher and lighter."),
           ("Is this a new fragrance?", "No. It is the same Very Irresistible Eau de Parfum, now in Givenchy's new faceted bottle in violet lacquer.")],
     note="EAN 3274872485006 = The Perfume Shop (80ml EDP) + Givenchy GB/INT 80ml image files – the new faceted-bottle edition (Givenchy GB 'a new showcase', same fragrance). Pyramid = Givenchy GB + The Perfume Shop (exact match); John Lewis consistent. "
          "Floral aromatic = Givenchy (John Lewis: floral). 2003 icon = Givenchy + Fragrantica (no EDP launch year stated – TPS says 2020). Bottle = Givenchy + TPS + John Lewis. Women = supplier.",
     seo_t="Givenchy Very Irresistible Eau de Parfum 80ml – Women's Floral",
     seo_d="Shop Givenchy Very Irresistible 80ml Eau de Parfum for women. A floral aromatic scent of roses, star anise, patchouli and vanilla. Free UK delivery.",
     of=["Floral", "Aromatic"], fr=["Floral", "Rose", "Vanilla"], pname="Very Irresistible", **EDP)

# ---------------------------------------------------------------- 3 Givenchy Very Irresistible EDT 80ml
frag(bc="3274872485037", vendor=GV, title="Givenchy Very Irresistible Eau de Toilette 80ml", gender="Women",
     size="80", price="52.99", qty=5,
     pyr=[("Top", "Blackcurrant Bud, Violet Leaf, Basil Verbena"), ("Heart", "Rose Bouquet, Star Anise"), ("Base", "Magnolia Leaf")],
     family="Floral · Aromatic", best_for="Daytime, the office and spring–summer wear",
     hook="A fresh, sparkling rose – green blackcurrant and verbena with a bright flash of star anise.",
     opening="Givenchy Very Irresistible Eau de Toilette 80ml is a floral aromatic fragrance for women, a Givenchy icon since 2003, now in a new faceted bottle. "
             "It opens green and lively with blackcurrant bud, violet leaf and a herbal touch of basil verbena. "
             "At the heart, a bouquet of roses meets star anise – the unexpected aromatic twist that made the original stand out and gives the rose its spontaneous, playful energy. "
             "Magnolia leaf keeps the finish light and fresh, so the scent stays airy and easy to wear from morning onwards.",
     love=[("Fresh and spontaneous", "a lively, green take on rose that feels bright rather than heavy."),
           ("Daytime favourite", "light enough for the office, weekends and warmer weather."),
           ("A pretty new bottle", "the redesigned faceted bottle with prismatic lines and candy-pink lacquer."),
           ("An icon to share", "a much-loved Givenchy classic that makes an easy gift.")],
     faqs=[("What does Very Irresistible Eau de Toilette smell like?", "Like freshly cut roses with green leaves and a hint of aniseed – crisp, bright and cheerful."),
           ("When is the best time to wear it?", "It is at its best during the day and in spring and summer; for evenings or colder weather, the warmer Eau de Parfum may suit you better."),
           ("How long does it last?", "As an Eau de Toilette it is lighter than the Eau de Parfum, so it gives a fresh, moderate wear – you can top up during the day if you want more.")],
     note="EAN 3274872485037 = Superdrug UK (80ml EDT) + Givenchy GB 80ml image files – new faceted-bottle edition. Pyramid = Givenchy GB + The Perfume Shop EDT page (exact match); Superdrug adds patchouli, Sephora UK puts star anise in the top – not used. "
          "Floral aromatic = Givenchy + John Lewis + Sephora UK. 2003 = Givenchy + The Perfume Shop (Superdrug says 2012). Candy-pink faceted bottle = Givenchy + John Lewis + TPS. Women = supplier.",
     seo_t="Givenchy Very Irresistible Eau de Toilette 80ml – Women's Floral",
     seo_d="Shop Givenchy Very Irresistible 80ml Eau de Toilette for women. A fresh floral aromatic of rose, star anise and blackcurrant bud. Free UK delivery.",
     of=["Floral", "Aromatic", "Fresh"], fr=["Floral", "Rose", "Fresh"], pname="Very Irresistible", **EDT)

# ---------------------------------------------------------------- 4 Pendora Scents Milano Prive EDP 100ml
frag(bc="6423080726013", vendor=PS, title="Pendora Scents Milano Prive Eau de Parfum 100ml", gender="Women",
     size="100", price="20.49", qty=5,
     pyr=[("Top", "Cinnamon, Blood Mandarin"), ("Heart", "Tobacco, Myrrh"), ("Base", "Tonka Bean, Patchouli")],
     family="Woody · Oriental · Spicy", best_for="Evenings and nights out, autumn and winter",
     hook="A warm, spicy oriental – cinnamon and juicy mandarin over smooth tobacco and tonka.",
     opening="Pendora Scents Milano Prive Eau de Parfum 100ml is a warm woody oriental fragrance for women." + PSN + " "
             "It opens with the warmth of cinnamon and the bright, slightly bitter juiciness of blood mandarin. "
             "The heart turns richer and smokier with tobacco and resinous myrrh. "
             "In the drydown, sweet tonka bean and earthy patchouli leave a cosy, ambery trail that suits cooler evenings.",
     love=[("Bold and warm", "a spicy, ambery scent with real presence."),
           ("Evening character", "tobacco and myrrh give it a rich, after-dark feel."),
           ("Great value", "an Eau de Parfum in a generous 100ml bottle at an accessible price."),
           ("Easy to share", "a warm oriental many people of any gender enjoy.")],
     faqs=[("What does Milano Prive smell like?", "Like warm spice and candied citrus melting into smoky tobacco and sweet tonka – rich, cosy and a little bit sultry."),
           ("Is it like 1 Million Privé?", "Some retailers compare it to Rabanne's 1 Million Privé for its cinnamon, tobacco and tonka style. Pendora Scents does not present it as a copy, so think of it as a similar mood at a very different price."),
           ("Can men wear it?", "Yes. Although we list it for women, several retailers market this spicy tobacco scent to men, so it is easy to share.")],
     status="needs-review",
     note="needs-review: gender – supplier says Women, but retailers market it for men (Emirates Oud, Arabic Parfums) or unisex (Fraganty); supplier gender kept, please confirm. EAN 6423080726013 not found online. "
          "Pyramid = Emirates Oud UK + Filled With Barakah + Arabic Parfums + Fraganty (all agree). EDP 100ml = Emirates Oud + Filled With Barakah. Woody oriental = Emirates Oud + Arabic Parfums. 1 Million Privé comparison = Emirates Oud + Arabic Parfums. Bottle not confirmed – not described.",
     seo_t="Pendora Scents Milano Prive Eau de Parfum 100ml – Woody Oriental",
     seo_d="Shop Pendora Scents Milano Prive 100ml Eau de Parfum. A warm woody oriental with cinnamon, mandarin, tobacco and tonka bean. Free UK delivery over £40.",
     of=["Woody", "Oriental", "Spicy"], fr=["Spicy", "Oriental", "Woody"], pname="Milano Prive", **EDP)

# ---------------------------------------------------------------- 5 Pendora Scents Nuit De Passion EDP 100ml
frag(bc="6423080726402", vendor=PS, title="Pendora Scents Nuit De Passion Eau de Parfum 100ml", gender="Women",
     size="100", price="23.99", qty=5,
     pyr=[("Top", "Bergamot, Mandarin"), ("Heart", "Rose"), ("Base", "Patchouli, Amber, Vanilla")],
     family="Oriental · Floral", best_for="Date nights and evenings out, autumn and winter",
     hook="A sensual oriental floral – sparkling citrus, a dark rose and a warm amber-vanilla finish.",
     opening="Pendora Scents Nuit De Passion Eau de Parfum 100ml is an oriental floral fragrance for women." + PSN + " "
             "It opens brightly with bergamot and mandarin before a deep, romantic rose takes centre stage. "
             "Living up to its name – 'night of passion' – the scent grows warmer and more seductive as it develops, "
             "with patchouli, amber and vanilla giving the rose a rich, sweet and enveloping drydown.",
     love=[("Made for after dark", "a warm, romantic rose that feels at home on date nights."),
           ("Sweet but grown-up", "amber and vanilla add softness, patchouli keeps it deep."),
           ("Generous size", "a 100ml Eau de Parfum at an accessible price."),
           ("A romantic gift", "an easy choice for anyone who loves warm, sensual florals.")],
     faqs=[("What does Nuit De Passion smell like?", "Like a dark red rose warmed by amber and vanilla, with a fresh splash of citrus at the start – romantic, sweet and a little mysterious."),
           ("Is it like Dior Midnight Poison?", "Some retailers describe it as being in the style of Dior's Midnight Poison, with its citrus, rose, patchouli and amber. Pendora Scents does not present it as a copy, so think of it as a similar mood at a very different price."),
           ("When should I wear it?", "Its warm, sensual character makes it ideal for evenings, dinners and special occasions, especially in autumn and winter.")],
     note="EAN 6423080726402 not found online. Pyramid = Emirates Oud UK + Fraganty (agreed notes only; Fraganty adds strawberry and passionfruit to the heart – not used). Oriental floral = Emirates Oud + Fraganty. EDP 100ml = supplier + Emirates Oud. "
          "Women = supplier + Fraganty. Midnight Poison comparison = Emirates Oud + Fraganty. Bottle single-source – not described.",
     seo_t="Pendora Scents Nuit De Passion Eau de Parfum 100ml – Women's Oriental",
     seo_d="Shop Pendora Scents Nuit De Passion 100ml Eau de Parfum for women. A sensual oriental floral with bergamot, rose, amber and vanilla. Free UK delivery.",
     of=["Oriental", "Floral"], fr=["Floral", "Rose", "Vanilla"], pname="Nuit De Passion", **EDP)

# ---------------------------------------------------------------- 6 Pendora Scents Sublime Elements Poppy Pulse EDP 100ml
frag(bc="6295648972367", vendor=PS, title="Pendora Scents Sublime Elements Poppy Pulse Eau de Parfum 100ml", gender="Women",
     size="100", price="24.49", qty=5,
     pyr=[("Top", "Ambrette, Orris"), ("Heart", "Fig, Tonka Bean"), ("Base", "Poppy, Heliotrope")],
     family="Floral · Powdery", best_for="Everyday wear and the office, spring and autumn",
     hook="A soft, powdery floral – musky ambrette and orris, creamy fig and almond-like heliotrope.",
     opening="Pendora Scents Sublime Elements Poppy Pulse Eau de Parfum 100ml is a powdery floral fragrance for women from the Sublime Elements collection." + PSN + " "
             "It opens softly with musky ambrette and the powdery elegance of orris. "
             "Milky fig and warm tonka bean give the heart a smooth, slightly sweet creaminess, "
             "while poppy and heliotrope bring the floral note of the name, settling into a gentle, powdery finish that sits close to the skin.",
     love=[("Soft and cosy", "a powdery floral that feels comforting and easy to wear."),
           ("Quietly elegant", "orris and heliotrope give it a polished, refined feel."),
           ("Everyday friendly", "gentle enough for the office and daytime."),
           ("Great value", "a 100ml Eau de Parfum at an accessible price.")],
     faqs=[("What does Poppy Pulse smell like?", "Like soft face powder and petals with a creamy touch of fig – gentle, musky and comforting rather than loud."),
           ("Is it like Jo Malone Scarlet Poppy?", "Some retailers describe it as being in the style of Jo Malone's Scarlet Poppy. Pendora Scents does not present it as a copy, so think of it as a similar mood at a very different price."),
           ("Can men wear it?", "We list it for women, and some retailers also describe it as unisex, so anyone who enjoys soft, powdery scents can wear it.")],
     note="EAN 6295648972367 = Tripletraders ('Poppy Pulse Sublime Elements By Pendora Scents Paris Corner 100ml'). Notes ambrette, orris, fig, tonka, poppy, heliotrope = 5 sources; tier layout = Emirates Oud + Scentverdict (+ Orioudh summary) – Orioudh detail and Tripletraders place them differently. "
          "Parfumo lists an older, different Poppy Pulse – ignored. Powdery floral = Ferwer + Emirates Oud. EDP 100ml = Emirates Oud + Ferwer + Orioudh. Women = supplier + Ferwer + Scentverdict (Emirates Oud, Orioudh: unisex). Scarlet Poppy comparison = Emirates Oud + Scentverdict. Bottle not confirmed.",
     seo_t="Pendora Scents Poppy Pulse Eau de Parfum 100ml – Women's Floral",
     seo_d="Shop Pendora Scents Sublime Elements Poppy Pulse 100ml Eau de Parfum for women. A soft, powdery floral with ambrette, orris, fig and heliotrope.",
     of=["Floral", "Powdery"], fr=["Floral"], pname="Sublime Elements Poppy Pulse", **EDP)

# ---------------------------------------------------------------- 7 Bobbi Brown Skin Foundation Stick 9g Walnut
item("Makeup", "0716170124360", "Bobbi Brown Skin Foundation Stick 9g – Walnut", BB, "Unisex", "24.49", 2,
     "Foundation", "9", "g", "foundation", GPC["makeup"], {"product-form": ["Cream"]},
     [BB, "Unisex", "Makeup", "Foundation", "Stick Foundation", "Cream Foundation", "Walnut", "Dark Skin"],
     ("Bobbi Brown Skin Foundation Stick 9g – Walnut Cream Foundation",
      "Shop Bobbi Brown Skin Foundation Stick 9g in Walnut, a golden rich brown. A creamy stick foundation with buildable coverage and a natural skin-like finish."),
     "A creamy swivel-up foundation with buildable coverage and a natural, skin-like finish – in Walnut, a golden rich brown for dark skin.",
     "Bobbi Brown Skin Foundation Stick 9g in Walnut (W-098) is a cream foundation in a portable swivel-up stick, in a golden rich brown with yellow and brown undertones for dark skin. "
     "It evens out skin tone with buildable medium-to-full coverage, yet the finish stays natural and skin-like rather than heavy. "
     "The creamy formula glides on easily and is long-wearing and resistant to water, sweat and humidity, so it holds up through busy days. "
     "Shea butter and squalane keep it smooth and comfortable on the skin, and it is paraben-free.",
     [keys(("Shea butter", "a rich emollient that keeps skin feeling soft and helps the stick glide."),
           ("Squalane", "a lightweight emollient that adds comfort without greasiness."),
           ("Silica", "a powder that helps soften shine for a natural finish.")),
      how("Start with moisturised skin.",
          "Glide the stick across the forehead, cheeks, nose and chin.",
          "Blend with your fingertips, a sponge or a foundation brush.",
          "Build up extra layers only where you want more coverage.")],
     [("Brand", BB), ("Product Name", "Skin Foundation Stick"), ("Shade", "Walnut (W-098) – golden rich brown, yellow and brown undertones"),
      ("Size", "9g / 0.31 oz"), ("Gender", "Unisex"), ("Coverage", "Medium to full, buildable"), ("Finish", "Natural, skin-like"),
      ("Skin Type", "All skin types"), ("Best For", "Everyday base and on-the-go touch-ups, all year round")],
     [("Rich, true-to-skin colour", "a golden brown shade made for dark skin tones."),
      ("Coverage your way", "sheer it with fingertips or build it up for fuller coverage."),
      ("Holds up all day", "long-wearing and resistant to water, sweat and humidity."),
      ("Bag-friendly", "a compact stick that makes touch-ups quick and mess-free.")],
     [("What skin tone is Walnut?", "Walnut (W-098) is a golden rich brown with yellow and brown undertones, designed for dark skin. It is different from Warm Walnut, Neutral Walnut and Cool Walnut, so check the shade code if you are matching."),
      ("Will it look heavy on my skin?", "No. The coverage is buildable, and the finish is natural and skin-like, so a light layer simply evens tone while more layers add coverage where you need it."),
      ("Can I use it for touch-ups during the day?", "Yes. The swivel-up stick is made for that – glide it on where needed and blend with a fingertip.")],
     "done",
     "EAN 0716170124360 = two eBay listings ('Skin Foundation Stick Walnut W-098 9g') – weaker sources, plus supplier. Walnut W-098 golden rich brown, yellow/brown undertones, dark skin = Bobbi Brown CA + Bobbi Brown m.site. "
     "Coverage medium-full = Bobbi Brown + Sephora CA (John Lewis says medium); natural finish = Bobbi Brown + Sephora CA + Ulta; water/sweat/humidity = Bobbi Brown + Sephora CA; shea, squalane, silica = Bobbi Brown CA + Ulta; paraben-free = John Lewis + Sephora CA + Ulta; how-to = 4 sources. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 8 Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml Almond
item("Makeup", "0716170184050", "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml – Almond", BB, "Unisex", "23.49", 2,
     "Foundation", "30", "ml", "foundation", GPC["makeup"], {"product-form": ["Liquid"]},
     [BB, "Unisex", "Makeup", "Foundation", "Liquid Foundation", "Long-Wear", "Matte", "SPF15", "Almond"],
     ("Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml – Almond",
      "Shop Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Almond. A matte, oil-controlling liquid foundation with up to 16 hours of wear."),
     "A weightless, long-wearing liquid foundation with a breathable matte finish and SPF15 – in Almond, a dark brown with a red undertone.",
     "Bobbi Brown Skin Long-Wear Weightless Foundation SPF15 30ml in Almond (C-084, formerly 7) is a liquid foundation in a dark brown shade with a red undertone, for dark skin. "
     "It gives buildable medium-to-full coverage with a breathable, matte finish, and Bobbi Brown says it lasts up to 16 hours. "
     "Mineral powders help control oil and shine and minimise the look of pores, while the formula resists sweat and humidity and is made not to crease or streak. "
     "Shea butter and glycerin help keep the skin comfortable, and SPF15 adds everyday sun protection.",
     [keys(("Mineral powders", "help absorb oil and keep shine under control."),
           ("Shea butter", "a nourishing emollient for comfortable wear."),
           ("Glycerin", "a humectant that helps hold moisture in the skin."),
           ("SPF15", "everyday protection from octinoxate and titanium dioxide.")),
      how("Apply to clean, moisturised skin.",
          "Use a sponge, brush or your fingertips, working outwards from the centre of the face.",
          "Add a second thin layer where you want more coverage.")],
     [("Brand", BB), ("Product Name", "Skin Long-Wear Weightless Foundation SPF15"), ("Shade", "Almond (C-084, formerly 7) – dark brown, red undertone"),
      ("Volume", "30ml / 1 fl oz"), ("Gender", "Unisex"), ("Coverage", "Medium to full, buildable"), ("Finish", "Matte"),
      ("Wear", "Up to 16 hours (brand claim)"), ("Skin Type", "Normal to oily"), ("Best For", "Long days, warm weather and shine control, all year round")],
     [("Shine under control", "a matte finish with mineral powders for normal to oily skin."),
      ("Lasts the distance", "up to 16 hours of wear that resists sweat and humidity."),
      ("Feels weightless", "a breathable texture that does not feel heavy or masky."),
      ("Built-in SPF15", "a little everyday sun protection in your base.")],
     [("What skin tone is Almond?", "Almond (C-084) is a dark brown with a red, cool undertone, made for dark skin. It is a different shade from Golden Almond (W-088), so check the code if you are matching."),
      ("Is it good for oily skin?", "Yes. It is designed for normal to oily skin: mineral powders help control oil and shine and give a long-lasting matte finish."),
      ("Is this the newer Weightless Skin Foundation?", "No. This is the Skin Long-Wear Weightless Foundation SPF15 with a matte finish and up to 16 hours of wear; Bobbi Brown's newer Weightless Skin Foundation is a different formula.")],
     "needs-review",
     "needs-review: EAN 0716170184050 not found online (shade/name from supplier only) – please check the box shows Almond C-084 / 7, not Golden Almond W-088. "
     "Almond = C-084 (formerly 7) = Net-a-porter + Lyko; dark brown with red undertone = Bobbi Brown UK + Net-a-porter. Up to 16h, sweat/humidity resistant, oil control/pores, matte = Boots + Lyko + Harrods + Net-a-porter. Coverage medium-full = Boots (Lyko full, ModeSens medium). "
     "Normal to oily = Net-a-porter + Lyko + Harrods. Shea, glycerin = Boots + Zalando INCI; SPF actives = Boots. Older formula – newer 'Weightless Skin Foundation' claims (24h, hyaluronic) not used. 'Oil-free' single eBay source – not used. Supplier gender Unisex kept.")

# ---------------------------------------------------------------- 9 Yardley Scentz 4 Me Passionate Pear Body Mist 100ml
item("Bath & Body", "5056179305236", "Yardley Scentz 4 Me Passionate Pear Fragranced Body Mist 100ml", YL, "Unisex", "13.99", 5,
     "Body Mist", "100", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Fruity"], "fragrance": ["Fruity"]},
     [YL, "Unisex", "Bath & Body", "Body Mist", "Scentz 4 Me", "Passionate Pear", "Fruity", "Vegan"],
     ("Yardley Scentz 4 Me Passionate Pear Body Mist 100ml – Fruity Body Mist",
      "Shop Yardley Scentz 4 Me Passionate Pear Fragranced Body Mist 100ml. A juicy pear body mist with apple, soft florals and musk. Free UK delivery over £40."),
     "A juicy, fruity body mist – ripe pear and crisp apple over soft florals and clean musk.",
     "Yardley Scentz 4 Me Passionate Pear Fragranced Body Mist 100ml is a light, fruity body mist from Yardley's playful Scentz 4 Me range. "
     "Juicy pear leads the scent, brightened by a touch of apple, before soft floral undertones and a clean musk round it off. "
     "The result is fresh and sweet without being heavy – the kind of fruity scent you can spray generously and top up whenever you like. "
     "It is vegan and cruelty-free, made with 97% natural-origin ingredients, and designed to be worn alone or layered with other Scentz 4 Me mists.",
     [("Scent", kd([("Character", "Juicy, fruity and fresh"), ("Signature", "Pear, Apple, soft florals, Musk")])),
      how("Spray from about 15–20cm onto pulse points – wrists, neck and behind the ears – or all over the body.",
          "Reapply whenever you want a refresh, or layer with another Scentz 4 Me mist.",
          "Flammable – for external use only. Avoid the eyes.")],
     [("Brand", YL), ("Product Name", "Scentz 4 Me Fragranced Body Mist – Passionate Pear"), ("Product Type", "Fragranced body mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Fruity · Floral · Musky"),
      ("Good to Know", "Vegan, cruelty-free, 97% natural-origin ingredients"),
      ("Best For", "Everyday wear, gym bags and holidays, spring and summer")],
     [("Juicy and uplifting", "a bright pear scent that feels fresh and cheerful."),
      ("Kinder choice", "vegan, cruelty-free and made with 97% natural-origin ingredients."),
      ("Layer it up", "wear it alone or mix it with other Scentz 4 Me mists."),
      ("Fun little gift", "an affordable treat or stocking filler for fruity-scent fans.")],
     [("What does Passionate Pear smell like?", "Like biting into a ripe, juicy pear – sweet and fresh, with a crisp hint of apple and a soft, clean musky finish."),
      ("Is it vegan?", "Yes. Retailers describe Passionate Pear as vegan and cruelty-free, made with 97% natural-origin ingredients."),
      ("What can I layer it with?", "It is made to mix with the other Scentz 4 Me mists – try it with a sweeter scent from the range for a fruity-gourmand combination.")],
     "done",
     "EAN 5056179305236 = Notino UK image path + Online Pound Store SKU 305236 (moderate). Pear = all sources; apple, soft florals, musk = Tesco + Glow Empire (Tesco-only frozen pear/raspberry frappé not used). "
     "Vegan, cruelty-free, 97% natural = Tesco + McGrocer + Online Pound Store. Light, layering = McGrocer + Afro Hair Boutique/Online Pound Store. Spray 15–20cm = Afro Hair Boutique; flammable = Tesco. Bottle colour not found. Supplier gender Unisex kept (retailers market the range for women).")

# ---------------------------------------------------------------- 10 Yardley Scentz 4 Me Very Berry Body Mist 100ml
item("Bath & Body", "5056179305229", "Yardley Scentz 4 Me Very Berry Fragranced Body Mist 100ml", YL, "Unisex", "13.99", 5,
     "Body Mist", "100", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Fruity"], "fragrance": ["Fruity", "Vanilla"]},
     [YL, "Unisex", "Bath & Body", "Body Mist", "Scentz 4 Me", "Very Berry", "Fruity"],
     ("Yardley Scentz 4 Me Very Berry Body Mist 100ml – Fruity Body Mist",
      "Shop Yardley Scentz 4 Me Very Berry Fragranced Body Mist 100ml. A sweet, fruity berry body mist with a soft vanilla touch. Free UK delivery over £40."),
     "A sweet, fruity berry mist with a soft, creamy touch of vanilla.",
     "Yardley Scentz 4 Me Very Berry Fragranced Body Mist 100ml is a light, fruity body mist from Yardley's Scentz 4 Me range, in a pink bottle. "
     "Exactly as the name promises, it is packed with juicy berries, softened by a creamy hint of vanilla for a sweet, playful finish. "
     "The lightweight mist is easy to spritz on throughout the day, giving a quick burst of fruity sweetness whenever you want it. "
     "Wear it on its own or layer it with other Scentz 4 Me mists to create your own scent combination.",
     [("Scent", kd([("Character", "Sweet, juicy and fruity"), ("Signature", "Berries, Vanilla")])),
      how("Shake well before use.",
          "Spray from about 15–20cm onto pulse points – wrists, neck and behind the ears.",
          "Reapply as needed. For external use only; keep out of reach of children.")],
     [("Brand", YL), ("Product Name", "Scentz 4 Me Fragranced Body Mist – Very Berry"), ("Product Type", "Fragranced body mist"),
      ("Volume", "100ml / 3.4 fl oz"), ("Gender", "Unisex"), ("Fragrance Family", "Fruity · Sweet"),
      ("Best For", "Everyday wear, sleepovers and summer days, all year round")],
     [("Berry burst", "a sweet, juicy fruit scent that feels fun and cheerful."),
      ("Light and easy", "a lightweight mist you can reapply as often as you like."),
      ("Mix and match", "layer it with the other Scentz 4 Me mists for your own blend."),
      ("Pretty in pink", "a bright pink bottle that makes a fun little gift.")],
     [("What does Very Berry smell like?", "Like a bowl of mixed berries with a swirl of vanilla cream – fruity, sweet and playful."),
      ("Is it strong?", "No. As a body mist it is light and subtle, so it is ideal for spraying generously and topping up through the day."),
      ("Is it a good gift?", "Yes. The cheerful pink bottle and easy, fruity scent make it a great stocking filler or small treat.")],
     "done",
     "EAN 5056179305229 = Jomashop title + Notino UK/PL image paths. Pink bottle = Tesco + eBay images. Berries + vanilla = Tesco + Notino PL (detailed notes disagree – Tesco: wild berries, cranberry, jasmine, violet leaves, musk, vanilla; Notino: blackberry, raspberry – so only 'berries, vanilla' used). "
     "Light = Tesco + Notino PL + eBay. How to use/warnings = Tesco. Vegan not stated for this variant – not used. Supplier gender Unisex kept (Jomashop also unisex).")

import sys as _s
if "chk" in _s.argv:
    [print(len(p["seo"][0]), len(p["seo"][1]), p["status"], p["title"]) for p in P]; _s.exit()
write_outputs()
