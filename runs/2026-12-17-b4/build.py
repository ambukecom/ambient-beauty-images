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
ETR, ESC, BB, YL = "Ellen Tracy", "Escada", "Bobbi Brown", "Yardley"
EDP = dict(conc="Eau De Parfum", concl="Eau de Parfum", abbr="EDP")
EDT = dict(conc="Eau De Toilette", concl="Eau de Toilette", abbr="EDT")
SET = "100ml EDP + 100ml Body Lotion"

# ---------------------------------------------------------------- 1 Ellen Tracy Courageous Gift Set
frag(bc="0849017013890", vendor=ETR, title="Ellen Tracy Courageous Eau de Parfum 100ml Gift Set with 100ml Body Lotion", gender="Women",
     size="100", price="24.49", qty=5, pyr=[],
     family="Floral", best_for="Everyday wear and gifting – birthdays, Christmas and thank-yous, all year round",
     hook="A confident modern floral with a warm, soft finish – paired with a matching body lotion in a ready-to-give box.",
     opening="The Ellen Tracy Courageous Gift Set brings together a 100ml Eau de Parfum for women and a 100ml body lotion in the same scent, presented in a gift box. "
             "Courageous is a floral fragrance with a modern edge: it starts bright and fresh before settling into a warmer, softer finish on the skin. "
             "Smoothing on the lotion first and then spraying the perfume is an easy way to layer the scent and keep it close to you for longer. "
             "As the name suggests, it is designed to feel bold and self-assured rather than delicate – a floral for women who like their fragrance to make a statement.",
     love=[("A complete present", "perfume and matching lotion in one box, so there is nothing else to wrap."),
           ("Layer the scent", "the body lotion softens skin and builds a gentle base for the Eau de Parfum."),
           ("Confident and feminine", "a modern floral that suits work, weekends and evenings out."),
           ("Generous sizes", "a full 100ml perfume and a 100ml body lotion at a very giftable price.")],
     faqs=[("What is in the Ellen Tracy Courageous Gift Set?", "A 100ml Courageous Eau de Parfum spray and a 100ml Courageous body lotion, in a gift box."),
           ("What kind of scent is Courageous?", "A floral fragrance with a modern, confident feel – fresh and bright at first, then softer and warmer as it dries down."),
           ("Is it a good gift?", "Yes. With perfume and a matching lotion already boxed, it is an easy choice for birthdays, Christmas or a thank-you for someone who enjoys florals.")],
     note="needs-review: EAN 0849017013890 not found online. Contents 100ml EDP + 100ml body lotion, photobox = Superdrug + Cosmetify. Floral = Superdrug + Cosmetify. "
          "Pyramid NOT confirmed (Superdrug vs fraganty.ai differ; only bergamot/rose/musk/vanilla/sandalwood overlap, fraganty weak) – no notes listed. Women = supplier.",
     seo_t="Ellen Tracy Courageous Eau de Parfum 100ml Gift Set – Women's Floral",
     seo_d="Shop the Ellen Tracy Courageous Gift Set for women: 100ml Eau de Parfum + 100ml body lotion. A confident modern floral, ready to give as a present.",
     of=["Floral"], fr=["Floral"], pname="Courageous Gift Set", volume=SET, status="needs-review", **EDP)

# ---------------------------------------------------------------- 2 Ellen Tracy English Garden White Freesia EDP 100ml
frag(bc="0849017015481", vendor=ETR, title="Ellen Tracy English Garden White Freesia Eau de Parfum 100ml", gender="Women",
     size="100", price="21.99", qty=2, pyr=[],
     family="Floral · Fresh", best_for="Daytime, office and weekends, spring and summer",
     hook="A fresh, luminous bouquet built around delicate white freesia – light, clean and pretty.",
     opening="Ellen Tracy English Garden White Freesia Eau de Parfum 100ml is a fresh floral for women from the English Garden collection. "
             "It centres on white freesia, a flower known for its light, airy and slightly sweet character, wrapped in a luminous floral bouquet. "
             "The overall feel is clean and bright rather than heavy, making it easy to wear from morning to evening. "
             "True to the English Garden name, it captures the feeling of fresh-cut spring flowers – soft, airy and naturally pretty.",
     love=[("Fresh and easy", "a light floral that feels clean and uplifting, never overpowering."),
           ("Made for daytime", "perfect for the office, lunches and weekends in the warmer months."),
           ("Garden-fresh florals", "built around white freesia for a soft, natural prettiness."),
           ("Great value", "a 100ml Eau de Parfum at an affordable price, ideal as a treat or gift.")],
     faqs=[("What does White Freesia smell like?", "Like a bunch of freshly picked spring flowers – light, airy and softly sweet, with white freesia at its heart."),
           ("Is it suitable for everyday wear?", "Yes. Its fresh, luminous floral character is gentle enough for daily wear, including the office."),
           ("When is the best time to wear it?", "It shines in spring and summer and during the day, when a light, clean floral feels most natural.")],
     note="needs-review: EAN 849017015481 = The Perfume Spot (US) only. EDP 100ml = Superdrug + Flannels + TJ Hughes. Fresh/luminous floral = Superdrug + Flannels + TJ Hughes. "
          "Pyramid CONFLICT: Flannels + TJ Hughes (likely same supplier text) give mandarin/bergamot/green leaves – freesia/jasmine/lily – musk/cedar/amber; The Perfume Spot (EAN match) gives Nashi pear/citrus blossom – freesia/rose – patchouli/amberwood. Only freesia agreed – no pyramid listed. Women = supplier.",
     seo_t="Ellen Tracy English Garden White Freesia Eau de Parfum 100ml – Women's",
     seo_d="Shop Ellen Tracy English Garden White Freesia 100ml Eau de Parfum for women. A fresh, luminous floral centred on white freesia. Free UK delivery over £40.",
     of=["Floral", "Fresh"], fr=["Floral", "Fresh"], pname="English Garden White Freesia", status="needs-review", **EDP)

# ---------------------------------------------------------------- 3 Ellen Tracy Quilted Vanilla EDP 100ml
frag(bc="0849017014606", vendor=ETR, title="Ellen Tracy Quilted Vanilla Eau de Parfum 100ml", gender="Women",
     size="100", price="21.99", qty=5,
     pyr=[("Top", "Almond, Bergamot, Vanilla Orchid"), ("Heart", "Jasmine, Tonka Bean, Heliotrope"), ("Base", "Vanilla, Musk, Sandalwood")],
     family="Gourmand · Floral", best_for="Cosy days, evenings and date nights, autumn and winter",
     hook="Warm, creamy and comforting – sweet almond, powdery heliotrope and a soft blanket of vanilla.",
     opening="Ellen Tracy Quilted Vanilla Eau de Parfum 100ml is a warm gourmand fragrance for women. "
             "It opens with nutty almond and a lift of bergamot alongside vanilla orchid, then moves into a soft heart of jasmine, tonka bean and powdery heliotrope. "
             "The dry-down is creamy and enveloping, with vanilla, musk and sandalwood lingering close to the skin. "
             "The name says it all: vanilla runs from the first spray to the base, layered with almond and tonka so it feels plush and cocooning, like being wrapped in a quilt.",
     love=[("Pure comfort", "a soft, sweet vanilla that feels cosy and reassuring to wear."),
           ("More than just vanilla", "almond, jasmine and heliotrope add depth so it never smells one-note."),
           ("Perfect for colder months", "its creamy warmth comes into its own on chilly days and evenings."),
           ("An easy gift", "a crowd-pleasing gourmand scent in a generous 100ml bottle.")],
     faqs=[("What does Quilted Vanilla smell like?", "Like a warm vanilla dessert with a floral twist – sweet almond first, then soft, powdery flowers and tonka, settling into creamy vanilla, musk and sandalwood."),
           ("Is it very sweet?", "It is sweet and creamy, as you would expect from a vanilla gourmand, but bergamot and jasmine keep it soft rather than sugary."),
           ("When should I wear it?", "It is ideal for autumn and winter, cosy weekends and evenings, though a light spray works any time you want something comforting.")],
     note="EAN 0849017014606 not found online. EDP 100ml + pyramid + gourmand = TJ Hughes + Flannels (exact match; possibly shared supplier text). Bottle design not confirmed – not described. Women = supplier.",
     seo_t="Ellen Tracy Quilted Vanilla Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Ellen Tracy Quilted Vanilla 100ml Eau de Parfum for women. A warm gourmand of almond, heliotrope, vanilla and sandalwood. Free UK delivery over £40.",
     of=["Gourmand", "Floral"], fr=["Vanilla", "Jasmine", "Sandalwood"], pname="Quilted Vanilla", **EDP)

# ---------------------------------------------------------------- 4 Ellen Tracy Sparkling Gift Set
frag(bc="0849017013883", vendor=ETR, title="Ellen Tracy Sparkling Eau de Parfum 100ml Gift Set with 100ml Body Lotion", gender="Women",
     size="100", price="24.49", qty=5, pyr=[],
     family="Floral · Citrus · Woody", best_for="Daytime, celebrations and gifting, spring and summer",
     hook="A bright, citrus-kissed floral with a soft woody finish – boxed with a matching body lotion.",
     opening="The Ellen Tracy Sparkling Gift Set pairs a 100ml Eau de Parfum for women with a 100ml body lotion in the same scent, presented in a gift box. "
             "Sparkling is a cheerful floral fragrance: fresh citrus brightens the opening, flowers take over at the heart, and a light woody base keeps it smooth as it settles. "
             "Use the lotion after a bath or shower and follow with the perfume to layer the scent. "
             "Living up to its name, it has an effervescent, feel-good brightness that suits celebrations and sunny days alike.",
     love=[("Bright and uplifting", "a fizzy, citrus-led floral that lifts the mood."),
           ("Two-step layering", "matching lotion and perfume for a softer, longer-lasting scent trail."),
           ("Gift-boxed and ready", "a complete present with no extra wrapping needed."),
           ("Great value", "a full 100ml Eau de Parfum plus 100ml body lotion.")],
     faqs=[("What is in the Ellen Tracy Sparkling Gift Set?", "A 100ml Sparkling Eau de Parfum spray and a 100ml Sparkling body lotion, in a gift box."),
           ("What does Sparkling smell like?", "Fresh and bright – a citrusy floral that feels light and lively, settling onto a soft, woody base."),
           ("Who would it suit as a gift?", "Anyone who enjoys fresh, happy florals – it makes an easy birthday, Christmas or thank-you present.")],
     note="needs-review: EAN 0849017013883 not found online. Contents 100ml EDP + 100ml body lotion, photobox = Superdrug + Cosmetify. Citrus floral with woody base = Superdrug + Cosmetify. "
          "Pyramid single-source (Superdrug: pink grapefruit, pink pepper / rose, peony, jasmine / white musk, vanilla, light woods) – no notes listed. Not 'Sparkling Pear' (different scent). Women = supplier.",
     seo_t="Ellen Tracy Sparkling Eau de Parfum 100ml Gift Set – Women's Floral",
     seo_d="Shop the Ellen Tracy Sparkling Gift Set for women: 100ml Eau de Parfum + 100ml body lotion. A bright citrus floral with a soft woody finish, gift-boxed.",
     of=["Floral", "Citrus", "Woody"], fr=["Floral", "Citrus"], pname="Sparkling Gift Set", volume=SET, status="needs-review", **EDP)

# ---------------------------------------------------------------- 5 Ellen Tracy Sugar Kiss EDP 100ml
frag(bc="0849017016716", vendor=ETR, title="Ellen Tracy Sugar Kiss Eau de Parfum 100ml", gender="Women",
     size="100", price="21.99", qty=3, pyr=[],
     family="Gourmand", best_for="Casual days, parties and evenings, autumn and winter",
     hook="Playful and sweet – a sugary gourmand fragrance with a soft, cosy finish.",
     opening="Ellen Tracy Sugar Kiss Eau de Parfum 100ml is a sweet gourmand fragrance for women. "
             "It leans into dessert-like sweetness from the first spray, then softens into a warm, comforting finish that sits close to the skin. "
             "As the name promises, sugar is the star: it is a fun, flirty scent for anyone who loves sweet, edible-smelling perfumes rather than fresh or green ones. "
             "The Eau de Parfum strength gives it good presence for an everyday sweet scent.",
     love=[("Sweet tooth heaven", "a playful, sugary scent for lovers of gourmand perfumes."),
           ("Cosy and feminine", "a soft, warm finish that feels comforting on cooler days."),
           ("Fun to wear", "light-hearted and flirty – great for parties and nights out."),
           ("Affordable treat", "a full 100ml Eau de Parfum at a pocket-friendly price.")],
     faqs=[("What does Sugar Kiss smell like?", "Like a sweet treat – sugary and playful, settling into a soft, warm, comforting finish."),
           ("Is Sugar Kiss very sweet?", "Yes, it is a gourmand fragrance, so sweetness is its main character. If you prefer fresh or citrus scents, it may feel too sweet for you."),
           ("Is it a good gift for a teenager or young adult?", "It is a popular style with anyone who loves sweet, fun fragrances, and the 100ml bottle makes it a generous present.")],
     note="needs-review: EAN 0849017016716 = Superdrug (EDP 100ml spray; now unavailable online). Gourmand + pyramid (cotton candy, marshmallow / whipped vanilla / vanilla, amber, musk) single-source (Superdrug) – no notes listed. "
          "Parfumo page is corrupted (shows another brand's tobacco scent, unisex) – ignored. Cosmetify page not readable. Women = supplier.",
     seo_t="Ellen Tracy Sugar Kiss Eau de Parfum 100ml – Women's Gourmand",
     seo_d="Shop Ellen Tracy Sugar Kiss 100ml Eau de Parfum for women. A playful, sweet gourmand fragrance with a soft, cosy finish. Free UK delivery over £40.",
     of=["Gourmand"], fr=["Vanilla"], pname="Sugar Kiss", status="needs-review", **EDP)

# ---------------------------------------------------------------- 6 Escada Bali Paradise EDT 100ml
frag(bc="3616305187932", vendor=ESC, title="Escada Bali Paradise Eau de Toilette 100ml", gender="Women",
     size="100", price="31.99", qty=5,
     pyr=[("Top", "Dragon Fruit Accord"), ("Heart", "Bird of Paradise Flower Accord"), ("Base", "Sandalwood")],
     family="Fruity · Floral", best_for="Holidays, sunny days and summer weekends, spring and summer",
     hook="A tropical holiday in a bottle – juicy dragon fruit, exotic bird of paradise flower and creamy sandalwood.",
     opening="Escada Bali Paradise Eau de Toilette 100ml is a limited-edition fruity floral for women from Escada's series of colourful summer escapes, created by perfumer Nathalie Lorson. "
             "It opens with a vivid, juicy dragon fruit accord, then blooms into the exotic floral heart of a bird of paradise flower accord. "
             "Smooth, creamy sandalwood warms the dry-down and keeps the brightness soft on the skin. "
             "As the name suggests, it is inspired by Bali: the scent and the orange sunset-gradient bottle with its bold red Escada monogram both evoke a tropical island sunset.",
     love=[("Instant holiday mood", "bright tropical fruit and flowers that feel like sunshine."),
           ("Collectable limited edition", "part of Escada's much-loved series of summer limited editions."),
           ("Sunset-inspired bottle", "radiant orange gradients and a red Escada monogram that brighten any shelf."),
           ("Light and wearable", "a fresh Eau de Toilette that is easy to wear all day in warm weather.")],
     faqs=[("What does Bali Paradise smell like?", "Like a tropical fruit cocktail on a beach at sunset – juicy and exotic at first, then floral, finishing soft and creamy with sandalwood."),
           ("Is Escada Bali Paradise a limited edition?", "Yes. It is one of Escada's limited-edition summer fragrances, so it is only available while stocks last."),
           ("Is it good for summer?", "Very much so. Its juicy fruit and bright florals are made for holidays, hot days and sunny weekends.")],
     note="EAN 3616305187932 = The Perfume Spot (3.3oz EDT) + UnderYours + Galaxus CH (100ml EDT). Pyramid (dragon fruit / bird of paradise flower / sandalwood) = Notino UK + NST + Chemist Warehouse + Perfume Spot + Tendance Parfums (Notino's kiwi left out). "
          "Fruity floral = Notino + Tendance + Perfume Spot. Limited edition = NST + Tendance + Chemist Warehouse; launched end 2024 (NST, UnderYours). Nathalie Lorson = NST + Tendance (NST also names Coralie Spicher). Bottle = Notino + Chemist Warehouse. Women = supplier.",
     seo_t="Escada Bali Paradise Eau de Toilette 100ml – Women's Fruity Floral",
     seo_d="Shop Escada Bali Paradise 100ml Eau de Toilette for women. A limited-edition fruity floral with dragon fruit, bird of paradise flower and sandalwood.",
     of=["Fruity", "Floral"], fr=["Fruity", "Floral", "Sandalwood"], pname="Bali Paradise", **EDT)

# ---------------------------------------------------------------- 7 Bobbi Brown Proud To Be Pink Gloss Duo
item("Makeup", "0716170292380", "Bobbi Brown Proud To Be Pink Crushed Oil-Infused Gloss Duo 2 x 6ml – Bellini + Free Spirit", BB, "Unisex", "26.99", 2,
     "Lip Gloss", "6", "ml", "lip-gloss", GPC["lipstick"], {},
     [BB, "Unisex", "Makeup", "Lip Gloss", "Crushed Oil-Infused Gloss", "Proud To Be Pink", "Limited Edition", "Gift Set"],
     ("Bobbi Brown Proud To Be Pink Crushed Oil-Infused Gloss Duo – Lip Gloss",
      "Shop the Bobbi Brown Proud To Be Pink Crushed Oil-Infused Gloss Duo: Bellini and Free Spirit, two 6ml high-shine, non-sticky glosses in a limited edition."),
     "Two high-shine, oil-infused glosses in flattering pinks – shimmering Bellini and pink-beige Free Spirit.",
     "The Bobbi Brown Proud To Be Pink Crushed Oil-Infused Gloss Duo is a limited-edition set of two 6ml lip glosses, released in power-pink packaging for Breast Cancer Awareness Month. "
     "Bellini is a pearlescent neutral pink with gold and subtle red pearl, while Free Spirit is a soft pink beige – an easy pair for everyday wear or a little extra shine. "
     "The formula is infused with nourishing botanical oils, so lips feel cushiony and comfortable while the glosses deliver ultra-high shine without stickiness. "
     "Wear each on its own for a glossy wash of colour, or layer over lipstick or liner.",
     [("What's Inside", kd([("Bellini", "Crushed Oil-Infused Gloss 6ml – pearlescent neutral pink with gold and subtle red pearl"),
                            ("Free Spirit", "Crushed Oil-Infused Gloss 6ml – soft pink beige")])),
      how("Swipe the applicator across bare lips for a sheer, glossy finish.",
          "Or layer over lipstick or lip liner to add shine and moisture.")],
     [("Brand", BB), ("Product Name", "Proud To Be Pink Crushed Oil-Infused Gloss Duo"), ("Shades", "Bellini + Free Spirit"),
      ("Size", "2 x 6ml"), ("Gender", "Unisex"), ("Finish", "High shine, non-sticky"),
      ("Edition", "Limited edition (Breast Cancer Awareness collection)"), ("Best For", "Everyday glossy lips and gifting, all year round")],
     [("Two shades, endless looks", "a shimmering pink and a soft pink beige to wear alone or together."),
      ("Comfortable shine", "botanical oils give a cushiony, non-sticky feel with high-shine results."),
      ("Lovely to give", "a limited-edition pink duo that makes a thoughtful present."),
      ("Works with your lipstick", "layer over colour for extra shine and comfort.")],
     [("What shades are in the Proud To Be Pink Gloss Duo?", "Bellini, a pearlescent neutral pink with gold and subtle red pearl, and Free Spirit, a soft pink beige – each a full 6ml gloss."),
      ("Is the gloss sticky?", "No. Crushed Oil-Infused Gloss is known for its high shine with a non-sticky, cushiony feel thanks to its botanical oils."),
      ("Can I wear it over lipstick?", "Yes. Each gloss can be worn on bare lips or layered over lipstick or lip liner for extra shine.")],
     "done",
     "EAN 0716170292380 not found online (0716170 = Bobbi Brown prefix). Limited-edition Breast Cancer Awareness set = Brown Thomas + ASOS + Cosmetify (this shade pair = 2022–23 BCRF edition; campaign ended 30/06/2023, so no current-donation claim made). "
     "Shades Bellini + Free Spirit and descriptions = ASOS + Cosmetify. 2 x 6ml = ASOS (+ other editions at 6ml). High shine, non-sticky, botanical oils, cushiony = Brown Thomas + ASOS + Cosmetify. Individual oils single-source – not listed. How to use = Brown Thomas + ASOS. Supplier gender Unisex kept. Taxonomy Lip Gloss (no target-gender).")

# ---------------------------------------------------------------- 8 Bobbi Brown Sheer Finish Loose Powder 03 Golden Orange
item("Makeup", "0716170012551", "Bobbi Brown Sheer Finish Loose Powder 12g – 03 Golden Orange", BB, "Unisex", "25.99", 2,
     "Face Powder", "12", "g", "face-powder", GPC["makeup"], {},
     [BB, "Unisex", "Makeup", "Face Powder", "Loose Powder", "Setting Powder", "Golden Orange", "Oil Control"],
     ("Bobbi Brown Sheer Finish Loose Powder 12g – 03 Golden Orange",
      "Shop Bobbi Brown Sheer Finish Loose Powder 12g in 03 Golden Orange. A loose setting powder for a sheer, natural matte finish that helps control shine."),
     "A silky loose setting powder that locks in foundation with a sheer, natural matte finish.",
     "Bobbi Brown Sheer Finish Loose Powder 12g in shade 03 Golden Orange is a loose setting powder that sets foundation and concealer while controlling shine. "
     "It gives a sheer, natural matte finish, so skin looks smooth and polished rather than powdery or heavy. "
     "Oil-free and enriched with vitamin E, it is a good choice for anyone who wants make-up to stay in place through the day, especially those with oily skin. "
     "Dust it on lightly for a natural look or press it in for a more finished result.",
     [keys(("Vitamin E", "included in the formula (as tocopheryl acetate)"), ("Oil-free formula", "helps keep shine under control")),
      how("For a natural finish, dust lightly over foundation with a powder brush.",
          "For a more polished look, press the powder on with a powder puff, then brush away any excess.")],
     [("Brand", BB), ("Product Name", "Sheer Finish Loose Powder"), ("Shade", "03 Golden Orange"), ("Size", "12g"),
      ("Gender", "Unisex"), ("Finish", "Sheer, natural matte"), ("Skin Type", "Especially good for oily skin"),
      ("Best For", "Setting make-up and controlling shine, every day, all year round")],
     [("Make-up that stays put", "sets foundation and concealer so your base lasts."),
      ("Shine under control", "an oil-free powder that keeps T-zone shine in check."),
      ("Natural, not powdery", "a sheer matte finish that still looks like skin."),
      ("Brush or puff", "go light and natural, or press in for a more polished finish.")],
     [("What is Sheer Finish Loose Powder used for?", "It is a setting powder: apply it over foundation and concealer to set your make-up, reduce shine and give a smooth, natural matte finish."),
      ("Is it suitable for oily skin?", "Yes. It is oil-free and designed to control shine, which makes it a popular choice for oily and combination skin."),
      ("How do I apply it without looking cakey?", "Use a powder brush and dust on a light layer for a natural look; if you want more coverage, press it on with a puff and brush away any excess.")],
     "needs-review",
     "needs-review: EAN 0716170012551 not found online; no page shows 03 Golden Orange at 12g (6g Golden Orange has UPC 716170101378; current 12g range has no Golden Orange – shade likely discontinued/older packaging). "
     "No source describes the Golden Orange shade – shade not described. Loose setting powder, sheer natural matte, oil-free, shine control, vitamin E = brand site + Liberty + Lookfantastic + Cosmetify (Cosmetify names shade 03 Golden Orange). "
     "Oily skin = brand + Liberty. How to use = brand + Liberty + Lookfantastic. Free-from claims are for the current formula – not used. Supplier gender Unisex kept. Taxonomy Face Powder hb-3-2-6-4-2 (no target-gender) added to lib.")

# ---------------------------------------------------------------- 9 Yardley Blossom & Peach Body Spray 75ml
item("Bath & Body", "5056179301528", "Yardley Blossom & Peach Body Spray 75ml", YL, "Women", "12.99", 5,
     "Body Spray", "75", "ml", "body-mist", GPC["fragrance"],
     {"product-form": ["Spray"], "dispenser-type": ["Spray"], "olfactory-family": ["Floral", "Fruity"], "fragrance": ["Floral", "Fruity", "Rose"]},
     [YL, "Women", "Bath & Body", "Body Spray", "Blossom & Peach", "Fruity Floral", "Vegan"],
     ("Yardley Blossom & Peach Body Spray 75ml – Women's Fruity Floral",
      "Shop Yardley Blossom & Peach Body Spray 75ml for women: a vegan deodorising body spray with a fruity floral scent of citrus, cassis, rose and musk."),
     "A fruity floral lift in a can – zesty citrus and cassis, soft rose and a warm, musky finish.",
     "Yardley Blossom & Peach Body Spray 75ml is a fragranced deodorising body spray for women from Yardley London. "
     "It opens with fresh citrus and juicy cassis, moves into a soft floral heart with rose, and settles onto a warm base of woods, patchouli and musk. "
     "As the name promises, it pairs pretty blossom with soft fruit for a light, feminine scent that keeps you feeling fresh. "
     "The handy 75ml can slips easily into a handbag or gym bag for top-ups through the day.",
     [("Scent", kd([("Fruity", "Citrus, Cassis"), ("Floral", "Rose"), ("Warm finish", "Woods, Patchouli, Musk")])),
      how("Spray onto the body from at least 15cm away.",
          "Flammable – for external use only. Avoid the face and eyes.")],
     [("Brand", YL), ("Product Name", "Blossom & Peach Body Spray"), ("Product Type", "Fragranced deodorising body spray"),
      ("Volume", "75ml"), ("Gender", "Women"), ("Fragrance Family", "Fruity · Floral"),
      ("Best For", "Everyday freshness and top-ups on the go, spring and summer")],
     [("Fresh and fruity", "a pretty blossom-and-fruit scent that feels light and cheerful."),
      ("Long-lasting fragrance", "keeps you smelling fresh for longer."),
      ("Vegan and cruelty free", "a body spray you can feel good about."),
      ("Bag-sized", "a 75ml can that is easy to carry everywhere.")],
     [("What does Blossom & Peach smell like?", "A soft, fruity floral – bright citrus and blackcurrant first, then rose, finishing warm with woods, patchouli and musk."),
      ("Is it a deodorant?", "It is a fragranced deodorising body spray, so it keeps you feeling and smelling fresh. It is not described as an antiperspirant."),
      ("Is it vegan?", "Yes. Yardley describes Blossom & Peach Body Spray as vegan and cruelty free.")],
     "done",
     "EAN 5056179301528 = Superdrug + Welzo. Fragranced deodorising body spray 75ml = Yardley official + Superdrug; aerosol (official ingredients list propellants). Long-lasting = Yardley + Superdrug + Welzo. Vegan/cruelty free = Yardley + Welzo + PriceSpy. "
     "Notes: Yardley official and Superdrug pyramids differ – only shared notes used (citrus, cassis, rose, woods, patchouli, musk); peach/cherry blossom only on brand page (named in title only). 'Spray 15cm away; flammable' = Yardley + Superdrug. Supplier tab says Body Mist; listed as Body Spray like earlier Yardley body sprays. Women = supplier.")

# ---------------------------------------------------------------- 10 Yardley Royal Bouquet Body Lotion 400ml
item("Bath & Body", "6297000669250", "Yardley Royal Bouquet Body Lotion 400ml", YL, "Women", "16.99", 3,
     "Body Lotion", "400", "ml", "body-lotion", GPC["skin-care"], {"age-group": ["Adults"]},
     [YL, "Women", "Bath & Body", "Body Lotion", "Royal Bouquet", "Shea Butter", "Moisturising"],
     ("Yardley Royal Bouquet Body Lotion 400ml – Women's Floral Body Lotion",
      "Shop Yardley Royal Bouquet Body Lotion 400ml for women. A floral body lotion with shea butter and hyaluronic acid for soft, moisturised skin."),
     "A delicately floral body lotion with shea butter and hyaluronic acid for soft, glowing skin.",
     "Yardley Royal Bouquet Body Lotion 400ml is a moisturising body lotion for women with a delicate floral fragrance. "
     "Its formula combines nourishing shea butter, hydrating hyaluronic acid and cotton flower extract to leave skin feeling soft, smooth and comfortable. "
     "The light floral scent lingers gently after application, making it a pleasant everyday ritual after a bath or shower. "
     "The large 400ml bottle gives plenty of use for the whole body.",
     [keys(("Shea Butter", "nourishes and softens dry skin"), ("Hyaluronic Acid", "helps skin hold on to moisture"),
           ("Cotton Flower Extract", "a soft botanical extract included in the formula")),
      how("Apply to clean, dry skin after bathing or showering.", "Massage in until absorbed, paying extra attention to drier areas.")],
     [("Brand", YL), ("Product Name", "Royal Bouquet Body Lotion"), ("Product Type", "Body lotion"), ("Volume", "400ml"),
      ("Gender", "Women"), ("Scent", "Delicate floral"), ("Best For", "Daily body moisturising, all year round")],
     [("Soft, smooth skin", "shea butter and hyaluronic acid help skin feel moisturised and comfortable."),
      ("A delicate floral scent", "a gentle bouquet that leaves skin lightly fragranced."),
      ("Big 400ml bottle", "plenty of lotion for everyday, all-over use."),
      ("Easy daily ritual", "a quick, pleasant step after every bath or shower.")],
     [("What does Royal Bouquet Body Lotion smell like?", "It has a delicate floral fragrance – soft and pretty rather than strong – that stays lightly on the skin."),
      ("What are the key ingredients?", "Shea butter, hyaluronic acid and cotton flower extract, which work together to moisturise and soften skin."),
      ("How often should I use it?", "It is designed for everyday use – apply after bathing or showering, or whenever skin feels dry.")],
     "done",
     "EAN 6297000669250 not found online (629 = UAE prefix; Middle East/South Asia range). Royal Bouquet Body Lotion 400ml = Cosmetify + Amazon.de/.sa titles (+ UTC Kuwait). Floral = Cosmetify + Arogga. Shea butter, hyaluronic acid = Cosmetify + Arogga + Magpiely; cotton flower extract = Cosmetify + Arogga. "
     "Vitamin E not claimed (no source). '10,000 floral cells' and 24h hydration claims not used (weak sources). How to use kept generic. Women = supplier.")

write_outputs()
